---
name: stylized-open-world-director
description: >-
  Directs stylized fantasy open-world level art and worldbuilding for UE5 and Blender,
  covering causal world generation, three-tier landmark gravity, triangle-rule sightlines,
  30-45s pacing, natural/civilization/supernatural asset taxonomy, four production pipelines,
  RVT stylized shaders, vertical-slice validation, and routing across local UE5 and Blender
  skills. Use when planning, designing, greyboxing, asset-breaking-down, set-dressing,
  troubleshooting, or reviewing a stylized fantasy open-world scene or biome.
---

# Stylized Open-World Director

Orchestrates end-to-end stylized fantasy open-world creation (Zelda BotW / Genshin / Ghibli direction) on a **UE5 + Blender** pipeline.

## Non-Negotiable Iron Laws

1. **Causal World Before Terrain**: Lock one primal cause (e.g., World Tree / Titan remains) and derive geology → biomes → civilization → ruins before sculpting. Never assemble unrelated "theme park" zones.
2. **Metrics & Greybox Before Art**: Calibrate dimensions with a real playable character controller and camera. Validate blockout by running in play view, never from top-down plans alone.
3. **Vertical Slice Before Scale-Out**: Prove automatic terrain material, RVT grass blending, lighting mood, and one modular kit inside a `100m x 100m` (or `500m x 500m` test island) slice before generating kilometers of world.
4. **Readability & Silhouette Over Noise**: Every vista must pass the Squint Test, 70/20/10 massing, and 4-layer readability separation (path/goal, interactable, hazard, background).
5. **Generation Gives Variety, Humans Author Intent**: Use Gaea + PCG + Splines for 80% natural coverage; hand-craft macro landmarks, vantage points, and story clusters.
6. **Never Certify Unbuilt World From One Slice**: Record scope, camera conditions, collision/clearance, and measured performance separately.

## End-to-End 7-Stage Workflow

1. **Emergent Continent & Scene Synthesis** → Read [references/emergent-world-and-synthesis-cot.md](references/emergent-world-and-synthesis-cot.md) and [references/world-first-principles.md](references/world-first-principles.md). Derive a geologically & climatically emergent continental plate (tectonics, prevailing winds, rain shadow, hydrology + 1-2 fantasy primal causes), place desired scenes causally, expand each POI via 4-source fusion + 5 detail layers, then lock [resources/world-blueprint-template.json](resources/world-blueprint-template.json) with `scripts/validate_world_plan.py`.
2. **Asset Taxonomy & MVP Breakdown** → Read [references/asset-taxonomy-and-pipelines.md](references/asset-taxonomy-and-pipelines.md). Classify natural/civilization/supernatural ingredients into 4 pipelines using [resources/mvp-asset-list-template.json](resources/mvp-asset-list-template.json).
3. **Terrain Base & World Partition** → Hand off UE5 streaming/heightfield setup to `unreal-world-partition` and `unreal-landscape`.
4. **100m Stylized Vertical Slice** → Build hero/modular/foliage kit in Blender (`blender-director` + `stylized-style` + `fantasy-worlds`), export via `unreal-export`, lock RVT grass blend and warm-key/cool-shadow lighting via `unreal-materials` and `unreal-lighting`.
5. **PCG & Spline Scale-Out** → Automate biome forests, cliff talus, and road/river exclusion via `unreal-pcg` and `unreal-splines`.
6. **Hero Landmarks & Set Dressing** → Assemble macro landmarks (Vista Mesh + traversable Landscape hybrid), compression-and-release vantage points, and 3-prop story vignettes.
7. **Diagnosis & Gate Sign-Off** → Diagnose look/perf defects via [references/sharp-edges.md](references/sharp-edges.md) and pass all 4 gates in [references/validations.md](references/validations.md).

## Skill Routing Matrix

| Task Domain | Load Reference / Activate Skill |
| --- | --- |
| Emergent continental tectonics, rain-shadow biome placement, 4-source POI fusion & detail expansion | [references/emergent-world-and-synthesis-cot.md](references/emergent-world-and-synthesis-cot.md) |
| World causality, landmarks, triangle rule, pacing, vista framing | [references/world-first-principles.md](references/world-first-principles.md) |
| Geography ingredients, 4 pipelines, stylized RVT/color baseline, Blender→UE5 specs | [references/asset-taxonomy-and-pipelines.md](references/asset-taxonomy-and-pipelines.md) |
| Fixing noisy grass, flat terrain, black shadows, seams, draw calls, soft-locks | [references/sharp-edges.md](references/sharp-edges.md) |
| Stage gate reviews (Blueprint / Greybox / Vertical Slice / Shipping Perf) | [references/validations.md](references/validations.md) |
| UE5 World Partition, HLOD, Data Layers, OFPA, streaming diagnosis | `unreal-world-partition` |
| UE5 Landscape heightmaps, Edit Layers, Foliage, RVT producer, collision | `unreal-landscape` |
| UE5 PCG graphs, biome scatter, road/river exclusion, runtime/GPU PCG | `unreal-pcg` |
| UE5 Splines for roads, mega-walls, rivers, bridges, PCG spline handoff | `unreal-splines` |
| UE5 RVT consumer materials, Auto-Landscape shaders, decals, vertex color blend | `unreal-materials` |
| UE5 Lumen, Sky Atmosphere, Volumetric Fog, warm/cool lighting, exposure | `unreal-lighting` |
| Blender stylized hero/modular/foliage creation, LOD, UCX collision, FBX/GLTF | `blender-director`, `environment-artist`, `stylized-style`, `fantasy-worlds`, `biome-worlds`, `genre-open-world-sandbox`, `vegetation-artist`, `geometry-nodes`, `lod-pipeline`, `collision-proxy`, `unreal-export`, `qa-review` |
| Concept boards, color scripts, vantage-point visual reference | `image-generator` or `gemini-api-cli` |

## Quick Start & Deterministic Validation

```bash
# Copy templates into your project plan directory and edit them
cp .agents/skills/stylized-open-world-director/resources/world-blueprint-template.json world_plan.json
cp .agents/skills/stylized-open-world-director/resources/mvp-asset-list-template.json mvp_assets.json

# Validate world scale, 30-45s pacing, tension curve, landmarks, and asset pipeline budgets
python3 .agents/skills/stylized-open-world-director/scripts/validate_world_plan.py \
  --blueprint world_plan.json --assets mvp_assets.json
```

## Bundled Resources

- [references/emergent-world-and-synthesis-cot.md](references/emergent-world-and-synthesis-cot.md): Emergent continental substrate CoT + 4-source combinatorial scene-synthesis & 5-layer detail expansion.
- [references/world-first-principles.md](references/world-first-principles.md): Four-layer open-world design methodology & spatial dramaturgy.
- [references/asset-taxonomy-and-pipelines.md](references/asset-taxonomy-and-pipelines.md): Natural/human/supernatural ingredients, 4 production pipelines, stylized UE5 shader baseline, Blender→UE5 specs.
- [references/sharp-edges.md](references/sharp-edges.md): Failure-mode diagnosis catalog for stylized open worlds.
- [references/validations.md](references/validations.md): Objective 4-gate review checklists & readability standards.
- [resources/world-blueprint-template.json](resources/world-blueprint-template.json): Machine-validatable open-world blueprint schema.
- [resources/mvp-asset-list-template.json](resources/mvp-asset-list-template.json): Machine-validatable MVP asset & pipeline registry schema.
- [scripts/validate_world_plan.py](scripts/validate_world_plan.py): Stdlib Python validator for blueprint pacing, landmarks, and asset budgets.
