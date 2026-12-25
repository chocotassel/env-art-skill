#!/usr/bin/env python3
"""Parse docs/inspiration-library/01..08 Markdown files into library-data.json and offline explorer.html.

Pure Python standard library only.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

LIB_DIR = Path(__file__).resolve().parent

ENTRY_RE = re.compile(
    r"^-\s+\*\*`([A-Z]+-\d+)`\s+(.+?)\*\*｜(.+?)｜`标签:\s*(.+?)`\s*$"
)

DIM_COLORS = {
    "01": "#22c55e",
    "02": "#f59e0b",
    "03": "#a855f7",
    "04": "#0ea5e9",
    "05": "#ec4899",
    "06": "#eab308",
    "07": "#14b8a6",
    "08": "#6366f1",
}


def parse_library() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    dimensions: list[dict[str, Any]] = []
    entries: list[dict[str, Any]] = []

    md_files = sorted(LIB_DIR.glob("[0-9][0-9]-*.md"))
    for fp in md_files:
        prefix = fp.name[:2]
        if prefix == "00":
            continue
        dim_title = fp.stem
        current_sub = "未分类"
        subcategories: list[str] = []
        dim_count = 0

        for raw_line in fp.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if line.startswith("# "):
                dim_title = line[2:].strip()
            elif line.startswith("## "):
                current_sub = line[3:].strip()
                if current_sub not in subcategories:
                    subcategories.append(current_sub)
            elif line.startswith("- **`"):
                m = ENTRY_RE.match(line)
                if not m:
                    raise ValueError(f"Malformed entry in {fp.name}: {line}")
                eid, title, desc, raw_tags = m.groups()
                tags = [t.strip() for t in re.split(r"[,，]", raw_tags) if t.strip()]
                entries.append(
                    {
                        "id": eid,
                        "dim": prefix,
                        "dim_title": dim_title,
                        "sub": current_sub,
                        "title": title.strip(),
                        "desc": desc.strip(),
                        "tags": tags,
                        "file": fp.name,
                    }
                )
                dim_count += 1

        dimensions.append(
            {
                "id": prefix,
                "title": dim_title,
                "short": dim_title.split("·", 1)[-1].strip(),
                "file": fp.name,
                "color": DIM_COLORS.get(prefix, "#94a3b8"),
                "count": dim_count,
                "subcategories": subcategories,
            }
        )

    # Check unique IDs
    ids = [e["id"] for e in entries]
    dups = {i for i in ids if ids.count(i) > 1}
    if dups:
        raise ValueError(f"Duplicate entry IDs found: {sorted(dups)}")

    return dimensions, entries


def build_html(dimensions: list[dict[str, Any]], entries: list[dict[str, Any]]) -> str:
    total = len(entries)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>大世界多维度灵感大典 · Interactive Inspiration Explorer ({total} 条)</title>
<style>
  :root {{
    --bg: #0e1015;
    --surface: #161a23;
    --surface-2: #1d2330;
    --border: #2a3244;
    --text: #e9edf5;
    --muted: #939eb5;
    --accent: #e5b567;
    --accent-soft: rgba(229, 181, 103, 0.16);
    --star: #facc15;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "PingFang SC", "Hiragino Sans GB", sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.55;
  }}
  header {{
    position: sticky;
    top: 0;
    z-index: 30;
    background: rgba(14, 16, 21, 0.94);
    backdrop-filter: blur(12px);
    border-bottom: 1px solid var(--border);
    padding: 14px 22px;
  }}
  .header-top {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    margin-bottom: 10px;
  }}
  h1 {{ margin: 0; font-size: 18px; font-weight: 650; }}
  .subtitle {{ color: var(--muted); font-size: 12.5px; margin-top: 2px; }}
  .header-actions {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }}
  input[type="search"] {{
    background: var(--surface);
    border: 1px solid var(--border);
    color: var(--text);
    padding: 7px 12px;
    border-radius: 8px;
    font-size: 13px;
    min-width: 260px;
    outline: none;
  }}
  input[type="search"]:focus {{ border-color: var(--accent); }}
  .btn {{
    background: var(--surface);
    border: 1px solid var(--border);
    color: var(--text);
    padding: 7px 12px;
    border-radius: 8px;
    font-size: 12.5px;
    cursor: pointer;
    transition: all 0.15s ease;
    font-family: inherit;
  }}
  .btn:hover {{ background: var(--surface-2); border-color: #4a5772; }}
  .btn-primary {{
    background: var(--accent);
    border-color: var(--accent);
    color: #14110b;
    font-weight: 600;
  }}
  .btn-primary:hover {{ filter: brightness(1.08); background: var(--accent); }}
  .tabs {{ display: flex; flex-wrap: wrap; gap: 6px; }}
  .tab {{
    background: var(--surface);
    border: 1px solid var(--border);
    color: var(--text);
    padding: 5px 11px;
    border-radius: 999px;
    font-size: 12.5px;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 6px;
  }}
  .tab:hover {{ background: var(--surface-2); }}
  .tab.active {{
    border-color: var(--accent);
    background: var(--accent-soft);
    color: var(--accent);
    font-weight: 600;
  }}
  .dot {{ width: 8px; height: 8px; border-radius: 50%; display: inline-block; }}
  .sub-bar {{
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-top: 8px;
    padding-top: 8px;
    border-top: 1px dashed var(--border);
  }}
  .sub-pill {{
    background: transparent;
    border: 1px solid var(--border);
    color: var(--muted);
    padding: 3px 9px;
    border-radius: 6px;
    font-size: 12px;
    cursor: pointer;
  }}
  .sub-pill.active, .sub-pill:hover {{ color: var(--text); border-color: var(--accent); background: var(--surface); }}
  main {{ max-width: 1720px; margin: 0 auto; padding: 18px 22px 72px; }}

  /* Mixer Panel */
  .mixer {{
    background: linear-gradient(145deg, #171c27, #131720);
    border: 1px solid #3c3424;
    border-radius: 14px;
    padding: 16px 18px;
    margin-bottom: 18px;
    display: none;
  }}
  .mixer.open {{ display: block; }}
  .mixer-head {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    margin-bottom: 12px;
  }}
  .mixer-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 10px;
  }}
  .slot {{
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px 12px;
    display: flex;
    flex-direction: column;
    gap: 5px;
  }}
  .slot.locked {{ border-color: var(--accent); }}
  .slot-top {{ display: flex; justify-content: space-between; align-items: center; font-size: 11.5px; color: var(--muted); }}
  .slot-title {{ font-size: 13.5px; font-weight: 600; color: var(--text); }}
  .slot-desc {{ font-size: 12px; color: var(--muted); }}
  .lock-btn {{
    background: transparent; border: 1px solid var(--border); color: var(--muted);
    border-radius: 5px; padding: 2px 6px; font-size: 11px; cursor: pointer;
  }}
  .slot.locked .lock-btn {{ color: var(--accent); border-color: var(--accent); }}
  .mixer-details {{
    margin-top: 10px;
    padding-top: 10px;
    border-top: 1px dashed var(--border);
    font-size: 12.5px;
    color: var(--muted);
  }}

  /* Cards Grid */
  .grid {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(330px, 1fr));
    gap: 12px;
  }}
  .card {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 11px;
    padding: 13px 14px;
    display: flex;
    flex-direction: column;
    gap: 7px;
    transition: border-color 0.15s ease, transform 0.12s ease;
  }}
  .card:hover {{ border-color: #46536e; transform: translateY(-1px); }}
  .card.starred {{ border-color: rgba(250, 204, 21, 0.65); background: #1b1d24; }}
  .card-head {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; }}
  .eid {{
    font-family: ui-monospace, SFMono-Regular, monospace;
    font-size: 11px;
    padding: 2px 6px;
    border-radius: 5px;
    background: var(--bg);
    border: 1px solid var(--border);
    color: var(--muted);
    white-space: nowrap;
  }}
  .title {{ font-size: 14.5px; font-weight: 650; margin: 0; line-height: 1.35; }}
  .sub-meta {{ font-size: 11.5px; color: var(--muted); }}
  .desc {{ font-size: 12.8px; color: #cbd3e3; margin: 0; }}
  .tags {{ display: flex; flex-wrap: wrap; gap: 5px; margin-top: auto; padding-top: 4px; }}
  .tag {{
    font-size: 11.5px;
    color: var(--muted);
    background: var(--bg);
    border: 1px solid var(--border);
    padding: 1px 7px;
    border-radius: 999px;
    cursor: pointer;
  }}
  .tag:hover {{ color: var(--accent); border-color: var(--accent); }}
  .star-btn {{
    background: transparent;
    border: 1px solid var(--border);
    color: var(--muted);
    border-radius: 7px;
    padding: 3px 8px;
    font-size: 12px;
    cursor: pointer;
    white-space: nowrap;
  }}
  .star-btn.on {{ color: var(--star); border-color: rgba(250, 204, 21, 0.65); background: rgba(250, 204, 21, 0.1); font-weight: 600; }}
  .toast {{
    position: fixed; bottom: 22px; right: 22px; z-index: 90;
    background: #1f2937; color: #f9fafb; border: 1px solid var(--accent);
    padding: 10px 14px; border-radius: 10px; font-size: 13px;
    display: none; box-shadow: 0 12px 30px rgba(0,0,0,0.45);
  }}
  .toast.show {{ display: block; }}
</style>
</head>
<body>
<header>
  <div class="header-top">
    <div>
      <h1>大世界多维度灵感大典 · Interactive Inspiration Explorer</h1>
      <div class="subtitle" id="stats">共 8 大维度 · {total} 条灵感词条 · 支持搜索、打星收藏、一键导出必选清单与四源灵感碰撞</div>
    </div>
    <div class="header-actions">
      <input type="search" id="search" placeholder="搜任意关键词/标签（庄园、哥特、科莫湖、飘带、龙骨...）" />
      <button class="btn btn-primary" id="toggleMixerBtn">🎲 四源灵感碰撞台</button>
      <button class="btn" id="copyStarredBtn">📋 复制已星标 (<span id="starCount">0</span>)</button>
      <button class="btn" id="exportStarredBtn">⬇ 导出清单 .md</button>
    </div>
  </div>
  <div class="tabs" id="dimTabs"></div>
  <div class="sub-bar" id="subBar" style="display:none;"></div>
</header>

<main>
  <!-- Four-Source Combinatorial Scene Mixer -->
  <section class="mixer" id="mixerPanel">
    <div class="mixer-head">
      <div>
        <strong style="color:var(--accent);font-size:14.5px;">四源基因碰撞台（按“现实地理 + 建筑风格 + 虚拟气质 + 奇幻变奏 + 天象”一键生成场景种子）</strong>
        <div class="subtitle">点击卡片右上角「锁定」可固定你最爱的核心基因，只重摇其余槽位！</div>
      </div>
      <div class="header-actions">
        <button class="btn btn-primary" id="rollAllBtn">🎲 重新碰撞</button>
        <button class="btn" id="copyMixBtn">📋 复制这组配方</button>
      </div>
    </div>
    <div class="mixer-grid" id="mixerSlots"></div>
    <div class="mixer-details" id="mixerDetails"></div>
  </section>

  <section class="grid" id="cardGrid"></section>
</main>

<div class="toast" id="toast"></div>

<script>
const DIMENSIONS = {json.dumps(dimensions, ensure_ascii=False)};
const ENTRIES = {json.dumps(entries, ensure_ascii=False)};
const DIM_MAP = Object.fromEntries(DIMENSIONS.map(d => [d.id, d]));

const STORAGE_KEY = "aetheria_starred_inspirations_v1";
let starred = new Set(JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]"));
let activeDim = "all";
let activeSub = "all";
let query = "";

function saveStars() {{
  localStorage.setItem(STORAGE_KEY, JSON.stringify([...starred]));
  document.getElementById("starCount").textContent = starred.size;
}}

function toast(msg) {{
  const t = document.getElementById("toast");
  t.textContent = msg;
  t.classList.add("show");
  clearTimeout(window._toastTimer);
  window._toastTimer = setTimeout(() => t.classList.remove("show"), 2400);
}}

function renderTabs() {{
  const el = document.getElementById("dimTabs");
  el.innerHTML = "";
  const tabs = [
    {{ id: "all", label: `全部 (${{ENTRIES.length}})`, color: "#e5b567" }},
    {{ id: "starred", label: `★ 我的已选 (${{starred.size}})`, color: "#facc15" }},
    ...DIMENSIONS.map(d => ({{ id: d.id, label: `${{d.id}} ${{d.short}} (${{d.count}})`, color: d.color }})),
  ];
  tabs.forEach(t => {{
    const btn = document.createElement("button");
    btn.className = "tab" + (activeDim === t.id ? " active" : "");
    btn.innerHTML = `<span class="dot" style="background:${{t.color}}"></span>${{t.label}}`;
    btn.onclick = () => {{ activeDim = t.id; activeSub = "all"; renderTabs(); renderSubBar(); renderGrid(); }};
    el.appendChild(btn);
  }});
}}

function renderSubBar() {{
  const bar = document.getElementById("subBar");
  const dim = DIM_MAP[activeDim];
  if (!dim || !dim.subcategories.length) {{
    bar.style.display = "none";
    return;
  }}
  bar.style.display = "flex";
  bar.innerHTML = "";
  const subs = ["all", ...dim.subcategories];
  subs.forEach(s => {{
    const btn = document.createElement("button");
    btn.className = "sub-pill" + (activeSub === s ? " active" : "");
    btn.textContent = s === "all" ? "全部子类" : s;
    btn.onclick = () => {{ activeSub = s; renderSubBar(); renderGrid(); }};
    bar.appendChild(btn);
  }});
}}

function renderGrid() {{
  const q = query.trim().toLowerCase();
  const list = ENTRIES.filter(e => {{
    if (activeDim === "starred" && !starred.has(e.id)) return false;
    if (activeDim !== "all" && activeDim !== "starred" && e.dim !== activeDim) return false;
    if (activeSub !== "all" && e.sub !== activeSub) return false;
    if (!q) return true;
    return (e.id + " " + e.title + " " + e.desc + " " + e.sub + " " + e.tags.join(" ")).toLowerCase().includes(q);
  }});
  document.getElementById("stats").textContent =
    `当前显示 ${{list.length}} / ${{ENTRIES.length}} 条灵感词条 · 已星标 ${{starred.size}} 条 · 点击任意标签可瞬间联动检索`;

  const grid = document.getElementById("cardGrid");
  grid.innerHTML = "";
  if (!list.length) {{
    grid.innerHTML = `<div style="grid-column:1/-1;color:var(--muted);padding:40px;text-align:center;">没有匹配的词条，试试换个关键词或切换维度。</div>`;
    return;
  }}
  list.forEach(e => {{
    const isOn = starred.has(e.id);
    const dimColor = (DIM_MAP[e.dim] || {{}}).color || "#94a3b8";
    const card = document.createElement("article");
    card.className = "card" + (isOn ? " starred" : "");
    const tagsHtml = e.tags.map(t => `<span class="tag" data-tag="${{t}}">#${{t}}</span>`).join("");
    card.innerHTML = `
      <div class="card-head">
        <div>
          <div style="display:flex;align-items:center;gap:6px;margin-bottom:4px;">
            <span class="dot" style="background:${{dimColor}}"></span>
            <span class="eid">${{e.id}}</span>
            <span class="sub-meta">${{e.sub}}</span>
          </div>
          <h3 class="title">${{e.title}}</h3>
        </div>
        <button class="star-btn ${{isOn ? "on" : ""}}" data-id="${{e.id}}">${{isOn ? "★ 已选" : "☆ 收藏"}}</button>
      </div>
      <p class="desc">${{e.desc}}</p>
      <div class="tags">${{tagsHtml}}</div>
    `;
    card.querySelector(".star-btn").onclick = () => {{
      if (starred.has(e.id)) starred.delete(e.id); else starred.add(e.id);
      saveStars();
      renderTabs();
      renderGrid();
    }};
    card.querySelectorAll(".tag").forEach(el => {{
      el.onclick = () => {{
        query = el.dataset.tag;
        document.getElementById("search").value = query;
        activeDim = "all";
        activeSub = "all";
        renderTabs();
        renderSubBar();
        renderGrid();
      }};
    }});
    grid.appendChild(card);
  }});
}}

function formatStarredMarkdown() {{
  const picked = ENTRIES.filter(e => starred.has(e.id));
  if (!picked.length) return "";
  const byDim = {{}};
  picked.forEach(e => (byDim[e.dim_title] = byDim[e.dim_title] || []).push(e));
  let out = `# 我的大世界已选灵感清单（共 ${{picked.length}} 条）\\n\\n`;
  for (const [dt, items] of Object.entries(byDim)) {{
    out += `## ${{dt}}（${{items.length}} 条）\\n\\n`;
    items.forEach(e => {{
      out += `- **\\`${{e.id}}\\` ${{e.title}}**｜${{e.desc}}｜\\`标签: ${{e.tags.join(", ")}}\\`\\n`;
    }});
    out += `\\n`;
  }}
  return out;
}}

document.getElementById("copyStarredBtn").onclick = async () => {{
  const md = formatStarredMarkdown();
  if (!md) return toast("你还没有星标收藏任何词条哦，点卡片右上角「☆ 收藏」即可！");
  try {{ await navigator.clipboard.writeText(md); toast(`已复制 ${{starred.size}} 条星标灵感 Markdown！`); }}
  catch {{ toast("浏览器限制剪贴板，请改用「导出清单 .md」按钮。"); }}
}};

document.getElementById("exportStarredBtn").onclick = () => {{
  const md = formatStarredMarkdown();
  if (!md) return toast("请先星标至少 1 条灵感后再导出。");
  const blob = new Blob([md], {{ type: "text/markdown;charset=utf-8" }});
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "my-selected-inspirations.md";
  a.click();
  toast(`已导出 ${{starred.size}} 条星标灵感到 my-selected-inspirations.md`);
}};

// Four-Source Combinatorial Mixer
const MIXER_SLOTS = [
  {{ key: "geo", label: "① 现实地理 / 自然基底", dims: ["01", "04"], locked: false, item: null }},
  {{ key: "civ", label: "② 建筑聚落 / 历史风格", dims: ["02", "06"], locked: false, item: null }},
  {{ key: "fic", label: "③ 虚拟作品气质锚点", dims: ["05"], locked: false, item: null }},
  {{ key: "fan", label: "④ 奇幻超自然变奏", dims: ["03"], locked: false, item: null }},
  {{ key: "atm", label: "⑤ 天象气候与动态活感", dims: ["08"], locked: false, item: null }},
];
let mixerDetails = [];

function pickRandom(dims) {{
  const pool = ENTRIES.filter(e => dims.includes(e.dim));
  return pool[Math.floor(Math.random() * pool.length)];
}}

function rollMixer() {{
  MIXER_SLOTS.forEach(s => {{ if (!s.locked) s.item = pickRandom(s.dims); }});
  const detPool = ENTRIES.filter(e => e.dim === "07");
  const chosen = [];
  const used = new Set();
  while (chosen.length < 4 && used.size < detPool.length) {{
    const x = detPool[Math.floor(Math.random() * detPool.length)];
    if (!used.has(x.id)) {{ used.add(x.id); chosen.push(x); }}
  }}
  mixerDetails = chosen;
  renderMixer();
}}

function renderMixer() {{
  const el = document.getElementById("mixerSlots");
  el.innerHTML = "";
  MIXER_SLOTS.forEach(s => {{
    const box = document.createElement("div");
    box.className = "slot" + (s.locked ? " locked" : "");
    box.innerHTML = `
      <div class="slot-top">
        <span>${{s.label}}</span>
        <button class="lock-btn">${{s.locked ? "🔒 已锁定" : "🔓 锁定"}}</button>
      </div>
      <div class="slot-title">${{s.item ? `${{s.item.id}} ${{s.item.title}}` : "-"}}</div>
      <div class="slot-desc">${{s.item ? s.item.desc : ""}}</div>
    `;
    box.querySelector(".lock-btn").onclick = () => {{ s.locked = !s.locked; renderMixer(); }};
    el.appendChild(box);
  }});
  document.getElementById("mixerDetails").innerHTML =
    `<strong style="color:var(--text);">随机附赠微观细节原子（可替换）：</strong>` +
    mixerDetails.map(d => `<span style="color:var(--accent);">[${{d.id}}]</span> ${{d.title}}`).join(" · ");
}}

document.getElementById("toggleMixerBtn").onclick = () => {{
  const p = document.getElementById("mixerPanel");
  p.classList.toggle("open");
  if (p.classList.contains("open") && !MIXER_SLOTS[0].item) rollMixer();
}};
document.getElementById("rollAllBtn").onclick = rollMixer;
document.getElementById("copyMixBtn").onclick = async () => {{
  const lines = [
    "### 四源灵感碰撞配方",
    ...MIXER_SLOTS.map(s => `- **${{s.label}}**：\\`${{s.item.id}}\\` ${{s.item.title}}（${{s.item.desc}}）`),
    "- **微观细节原子**：" + mixerDetails.map(d => `\\`${{d.id}}\\` ${{d.title}}`).join("、"),
  ].join("\\n");
  try {{ await navigator.clipboard.writeText(lines); toast("已复制这组四源碰撞配方！"); }}
  catch {{ toast("复制失败，请手动选中复制。"); }}
}};

document.getElementById("search").oninput = (e) => {{ query = e.target.value; renderGrid(); }};

saveStars();
renderTabs();
renderGrid();
</script>
</body>
</html>
"""


def main() -> None:
    dimensions, entries = parse_library()
    (LIB_DIR / "library-data.json").write_text(
        json.dumps({"total": len(entries), "dimensions": dimensions, "entries": entries}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (LIB_DIR / "explorer.html").write_text(build_html(dimensions, entries), encoding="utf-8")
    print(f"Built library-data.json & explorer.html cleanly: {len(dimensions)} dimensions, {len(entries)} entries!")
    for d in dimensions:
        print(f"  - {d['id']} {d['short']}: {d['count']} entries ({len(d['subcategories'])} subcategories)")


if __name__ == "__main__":
    main()
