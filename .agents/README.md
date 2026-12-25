# Stylized Fantasy Open-World Skill Stack

本项目（`UE5 + Blender` 风格化奇幻开放世界管线）采用**三层分层 Skill 架构**，兼顾方法论、工程落地与上下文精简（Progressive Disclosure）。

## 1. 项目本地专属与 UE5 核心 Skills（`.agents/skills/`）

| Skill | 角色定位 | 核心职责 | 来源 |
| --- | --- | --- | --- |
| `stylized-open-world-director` | **总控大脑与设计方法论（自建）** | 创世因果推演、三级引力锚点、三角遮挡、30–45s 心流配速、压缩释放机位、自然/人文/超自然双轴原料拆解、风格化 RVT/光影基线、四门禁验收与跨 Skill 路由 | 本地原创 + 吸收多家开源精华 |
| `unreal-world-partition` | UE5 大世界流式骨架 | World Partition 网格、Streaming Sources、Data Layers、HLOD、OFPA、Level Instances、PCG 集成 | `game-development-constitution` (CC BY 4.0) |
| `unreal-landscape` | UE5 大地形与地表基底 | 高度图导入、拓扑尺度、Edit Layers、自动地形材质、Foliage、Landscape Splines、RVT 写入、Nanite 与碰撞 | `game-development-constitution` (CC BY 4.0) |
| `unreal-pcg` | UE5 程序化生态铺量 | PCG 图表、采样/过滤、分层生态散布、道路/据点排除、分区/GPU 执行与排错 | `game-development-constitution` (CC BY 4.0) |
| `unreal-splines` | UE5 道路/城墙/河流样条 | Spline Mesh 变形、道路/城墙/河流/桥缆铺设及与 Landscape/PCG 交接 | `game-development-constitution` (CC BY 4.0) |
| `unreal-materials` | UE5 风格化材质与 RVT | RVT 采样融合、材质函数/分层、Decal 贴花、顶点色混合、Custom Primitive Data 与 Shader 复杂度剖析 | `game-development-constitution` (CC BY 4.0) |
| `unreal-lighting` | UE5 光影与大气氛围 | Lumen、曝光锁定、Sky Atmosphere/Sky Light 冷暖补光、Exponential/Volumetric Fog、昼夜调校 | `game-development-constitution` (CC BY 4.0) |

## 2. 复用的本机全局 Skills（已安装，无需重复引入）

- **Blender 资产制作与风格定调（`blender-skills` 插件 + Blender MCP）**
  - 总控与装配：`blender-director`、`environment-artist`、`scene-assembly`、`set-dressing`
  - 风格与世界观：`stylized-style`、`fantasy-worlds`、`biome-worlds`、`genre-open-world-sandbox`
  - 资产与程序化：`procedural-modeling`、`geometry-nodes`、`vegetation-artist`、`prop-artist`、`meshy-3d`
  - 材质、LookDev 与验收：`materials`、`texture-workflow`、`uv-workflow`、`lighting`、`lookdev`、`qa-review`
  - 性能与 UE5 导出：`asset-optimization`、`lod-pipeline`、`collision-proxy`、`unreal-export`
- **概念参考与情绪色板**
  - `image-generator` / `gemini-api-cli`：生成情绪色彩脚本（Color Script）、生态参考与观景台构图草图。

## 3. 未来按需扩展（当前刻意不装以防冗余）

- 需要写 UE5 编辑器 Python 自动化批量生成 PCG/资产时：再按需引入 `game-development-constitution/skills/unreal-editor-automation` 或 `quodsoler/unreal-engine-skills`。
- 进入性能深度剖析与打包发布阶段时：再按需引入 `unreal-rendering-performance`、`unreal-insights-profiling`、`unreal-memory-streaming`。
- 需要复杂环境特效（落叶、火星、瀑布水雾、魔法粒子）时：再按需引入 `unreal-niagara`。

## 4. 开源归属与许可声明

- `unreal-world-partition`、`unreal-landscape`、`unreal-pcg`、`unreal-splines`、`unreal-materials`、`unreal-lighting` 源自 **The Game Development Constitution** by Sontlux Sukhavachana（<https://github.com/adventuresincausality/game-development-constitution>），遵循 **CC BY 4.0** 许可协议；完整许可与 Unreal Engine 商标独立声明见 [licenses/UPSTREAM_GDC_LICENSE.txt](./licenses/UPSTREAM_GDC_LICENSE.txt) 与 [licenses/UPSTREAM_UNREAL_NOTICE.md](./licenses/UPSTREAM_UNREAL_NOTICE.md)。
- `stylized-open-world-director` 的部分通用地编规范、验收思想与节拍检查灵感参考并改写自：
  - `adventuresincausality/game-development-constitution`（`GDC-L1-LEVEL-0001..0011`，CC BY 4.0）
  - `omer-metin/skills-for-antigravity`（`environment-art`，Apache 2.0）
  - `openaigames/OpenAIGamesDesigner`（`game-environment-art` / `game-level-design`）
  - `gamedev-skills/awesome-gamedev-agent-skills`（`level-design`）
