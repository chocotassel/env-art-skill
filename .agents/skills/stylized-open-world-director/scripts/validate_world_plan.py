#!/usr/bin/env python3
"""Deterministic validator for stylized open-world blueprints and MVP asset registries.

Uses Python standard library only.
Exit code: 0 if no ERRORs (WARNs allowed), 1 if any ERROR is found.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any


VALID_GEOGRAPHY_AXES = {"natural", "civilization", "supernatural"}
VALID_TIERS = {"hero", "unique", "modular", "dressing"}
VALID_PIPELINES = {"procedural_terrain", "pcg_spline", "modular_kit", "hero_asset"}


def is_power_of_two(value: int) -> bool:
    return isinstance(value, int) and value > 0 and (value & (value - 1)) == 0


def validate_blueprint(data: dict[str, Any]) -> tuple[list[str], list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    notes: list[str] = []

    # 1. Map scale & run-time sanity
    map_size = data.get("map_size_km")
    metrics = data.get("player_metrics", {})
    run_speed = metrics.get("run_speed_mps")
    if not (isinstance(map_size, list) and len(map_size) == 2 and all(isinstance(v, (int, float)) and v > 0 for v in map_size)):
        errors.append("map_size_km must be a 2-number array [width_km, height_km] > 0.")
    else:
        w_km, h_km = map_size
        if max(w_km, h_km) > 4.0:
            warnings.append(f"map_size_km={map_size} exceeds 4km x 4km indie/small-team recommendation; verify streaming & content budget.")
        if isinstance(run_speed, (int, float)) and run_speed > 0:
            cross_min = (max(w_km, h_km) * 1000.0) / run_speed / 60.0
            notes.append(f"Map {w_km}x{h_km} km @ {run_speed} m/s => ~{cross_min:.1f} min straight-line crossing.")
        else:
            errors.append("player_metrics.run_speed_mps must be > 0 to calibrate spatial scale.")

    for key in ("eye_height_m", "measured_jump_reach_m", "measured_jump_apex_m"):
        val = metrics.get(key)
        if not (isinstance(val, (int, float)) and val > 0):
            warnings.append(f"player_metrics.{key} missing or <= 0; measure from real character controller before greybox.")

    # 2. Primal cause (causal worldbuilding)
    primal = data.get("primal_cause", {})
    if not primal.get("name") or not primal.get("geological_effect"):
        errors.append("primal_cause must define both 'name' and 'geological_effect' to avoid theme-park biome soup.")

    # 3. Pacing targets (30-45s micro POI, 3-5min medium hub)
    pacing = data.get("pacing_targets", {})
    micro_sec = pacing.get("micro_poi_interval_sec")
    med_min = pacing.get("medium_hub_interval_min")
    if not isinstance(micro_sec, (int, float)):
        errors.append("pacing_targets.micro_poi_interval_sec is required.")
    elif not (25 <= micro_sec <= 50):
        warnings.append(f"micro_poi_interval_sec={micro_sec}s is outside the 30-45s open-world micro-beat sweet spot.")
    if not isinstance(med_min, (int, float)):
        errors.append("pacing_targets.medium_hub_interval_min is required.")
    elif not (2.5 <= med_min <= 6.0):
        warnings.append(f"medium_hub_interval_min={med_min}m is outside the 3-5 min medium-node sweet spot.")

    # 4. Macro weenie & biomes
    macro = data.get("macro_weenie", {})
    if not macro.get("name") or not macro.get("visible_from_biomes"):
        errors.append("macro_weenie must specify 'name' and 'visible_from_biomes'.")

    biomes = data.get("biomes", [])
    if not isinstance(biomes, list) or len(biomes) < 2:
        warnings.append("Expected 2-5 distinct biomes for a full open world (ignore if building a single-biome slice).")

    biome_ids = set()
    for b in biomes:
        bid = b.get("id", "<unnamed>")
        biome_ids.add(bid)
        palette = b.get("color_palette", {})
        dom = palette.get("dominant", [])
        sec = palette.get("secondary", [])
        acc = palette.get("accent", [])
        total_hues = len(dom) + len(sec) + len(acc)
        if not dom:
            errors.append(f"Biome '{bid}' missing color_palette.dominant.")
        elif total_hues > 5:
            warnings.append(f"Biome '{bid}' defines {total_hues} palette hues; keep to 3-4 dominant/supporting hues for color-script clarity.")
        if not b.get("physical_boundaries"):
            errors.append(f"Biome '{bid}' missing physical_boundaries (river/ridge/mega-wall) to prevent abrupt transitions.")
        hub = b.get("regional_hub", {})
        if not hub.get("name"):
            errors.append(f"Biome '{bid}' missing regional_hub landmark.")
        hist = b.get("historical_layers", [])
        if len(hist) < 2:
            warnings.append(f"Biome '{bid}' has fewer than 2 historical_layers; add multi-era ruins for temporal depth.")
        vp = b.get("vantage_point", {})
        if not vp.get("compression_entry"):
            errors.append(f"Biome '{bid}' vantage_point missing compression_entry (Compression & Release).")
        if not vp.get("scale_references"):
            warnings.append(f"Biome '{bid}' vantage_point missing scale_references (birds/roofs/statues/banners).")

    # Check macro weenie visibility references
    if biome_ids and macro.get("visible_from_biomes"):
        unseen = biome_ids - set(macro["visible_from_biomes"])
        if unseen:
            warnings.append(f"Biomes without macro_weenie visibility: {sorted(unseen)} (confirm intentional indoor/underground occlusion).")

    # 5. Sawtooth tension timeline check
    beats = data.get("main_route_beats", [])
    if not beats:
        warnings.append("main_route_beats is empty; add 0..1 intensity beats to validate sawtooth pacing.")
    else:
        if beats[0].get("type") != "teach":
            warnings.append(f"First beat '{beats[0].get('name')}' has type='{beats[0].get('type')}' (recommended: start with 'teach').")
        high_run = 0
        intensities: list[float] = []
        for idx, beat in enumerate(beats):
            bname = beat.get("name", f"beat_{idx}")
            btype = beat.get("type", "")
            val = beat.get("intensity")
            if not (isinstance(val, (int, float)) and 0.0 <= val <= 1.0):
                errors.append(f"Beat '{bname}' intensity must be in [0.0, 1.0].")
                continue
            intensities.append(float(val))
            high_run = high_run + 1 if val >= 0.7 else 0
            if high_run > 2:
                errors.append(f"Beat '{bname}': {high_run} consecutive high-intensity (>=0.7) beats without relief.")
            if btype == "climax" and (idx == 0 or beats[idx - 1].get("type") != "rest"):
                errors.append(f"Climax beat '{bname}' must be immediately preceded by a 'rest' breather beat.")
        if len(intensities) >= 3 and (max(intensities) - min(intensities)) < 0.35:
            warnings.append(f"Flat pacing detected (intensity range {min(intensities):.2f}..{max(intensities):.2f}); widen tension/release contrast.")

    return errors, warnings, notes


def validate_assets(data: dict[str, Any]) -> tuple[list[str], list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    notes: list[str] = []

    assets = data.get("assets", [])
    if not isinstance(assets, list) or not assets:
        return ["assets must be a non-empty list."], warnings, notes

    seen_ids: set[str] = set()
    tier_counts = {t: 0 for t in VALID_TIERS}
    pipe_counts = {p: 0 for p in VALID_PIPELINES}

    for a in assets:
        aid = a.get("id", "<missing-id>")
        if aid in seen_ids:
            errors.append(f"Duplicate asset id '{aid}'.")
        seen_ids.add(aid)

        geo = a.get("geography_axis")
        if geo not in VALID_GEOGRAPHY_AXES:
            errors.append(f"Asset '{aid}': geography_axis='{geo}' must be one of {sorted(VALID_GEOGRAPHY_AXES)}.")

        tier = a.get("tier")
        if tier not in VALID_TIERS:
            errors.append(f"Asset '{aid}': tier='{tier}' must be one of {sorted(VALID_TIERS)}.")
        else:
            tier_counts[tier] += 1

        pipe = a.get("pipeline")
        if pipe not in VALID_PIPELINES:
            errors.append(f"Asset '{aid}': pipeline='{pipe}' must be one of {sorted(VALID_PIPELINES)}.")
        else:
            pipe_counts[pipe] += 1

        tex = a.get("texture_res")
        if tex is not None:
            if not is_power_of_two(tex):
                errors.append(f"Asset '{aid}': texture_res={tex} is not power-of-2.")
            elif tex > 2048 and tier != "hero":
                warnings.append(f"Asset '{aid}' (tier={tier}): texture_res={tex} > 2048; reserve 4K for Hero assets or master Trim Sheets.")

        mats = a.get("material_slots")
        if isinstance(mats, int) and mats > 3:
            warnings.append(f"Asset '{aid}': material_slots={mats} (>3); consolidate via Trim Sheet/atlas to prevent draw-call bloat.")

        if not a.get("collision"):
            errors.append(f"Asset '{aid}': missing collision strategy.")

        if pipe == "modular_kit" and a.get("grid_cm"):
            grid = a["grid_cm"]
            if not (isinstance(grid, list) and all(is_power_of_two(int(x)) for x in grid)):
                warnings.append(f"Asset '{aid}': grid_cm={grid} is not power-of-2; verify snapping convention.")
            if a.get("pivot") not in ("bottom_corner", "bottom_center"):
                errors.append(f"Asset '{aid}': modular_kit pivot should be 'bottom_corner' (walls/arches) or 'bottom_center' (rocks/props).")

    total = len(assets)
    hero_ratio = tier_counts["hero"] / total
    notes.append(f"Assets total={total} | tiers={tier_counts} | pipelines={pipe_counts}")
    if total >= 8 and hero_ratio > 0.20:
        warnings.append(f"Hero assets are {hero_ratio*100:.0f}% of MVP registry (>20%); watch scope creep and push repetition into modular/PCG.")

    return errors, warnings, notes


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate stylized open-world blueprint and MVP asset registry.")
    parser.add_argument("--blueprint", type=Path, help="Path to world blueprint JSON.")
    parser.add_argument("--assets", type=Path, help="Path to MVP asset list JSON.")
    args = parser.parse_args()

    if not args.blueprint and not args.assets:
        parser.error("Provide at least one of --blueprint or --assets.")

    all_errors: list[str] = []
    all_warnings: list[str] = []

    if args.blueprint:
        data = json.loads(args.blueprint.read_text(encoding="utf-8"))
        errs, warns, notes = validate_blueprint(data)
        print(f"=== BLUEPRINT: {args.blueprint} ===")
        for n in notes:
            print(f"  [INFO]  {n}")
        for w in warns:
            print(f"  [WARN]  {w}")
        for e in errs:
            print(f"  [ERROR] {e}")
        all_errors.extend(errs)
        all_warnings.extend(warns)

    if args.assets:
        data = json.loads(args.assets.read_text(encoding="utf-8"))
        errs, warns, notes = validate_assets(data)
        print(f"=== ASSETS: {args.assets} ===")
        for n in notes:
            print(f"  [INFO]  {n}")
        for w in warns:
            print(f"  [WARN]  {w}")
        for e in errs:
            print(f"  [ERROR] {e}")
        all_errors.extend(errs)
        all_warnings.extend(warns)

    status = "FAIL" if all_errors else "PASS"
    print(f"\nRESULT: {status} ({len(all_errors)} errors, {len(all_warnings)} warnings)")
    return 1 if all_errors else 0


if __name__ == "__main__":
    sys.exit(main())
