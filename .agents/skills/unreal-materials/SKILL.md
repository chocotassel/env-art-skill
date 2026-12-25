---
name: unreal-materials
description: UE 5.8 Materials, PBR, blend and shading models, instances, functions, layers, Substrate, decals, RVT, Custom Primitive Data and shader cost.
---

# Unreal 5.8 Materials

## Scope

Owns surface/shader graph architecture and material parameter behavior. Route artistic
light/exposure/atmosphere setup to [`unreal-lighting`](../unreal-lighting/SKILL.md). If material cost is
only suspected, start with [`unreal-insights-profiling`](../unreal-insights-profiling/SKILL.md); route a
measured render/GPU optimization to
[`unreal-rendering-performance`](../unreal-rendering-performance/SKILL.md).

## Select the architecture first

Details: [architecture selector](references/architecture-selector.md).

- Shared surface family -> parent Material + Material Instances.
- Reusable graph behavior -> Material Function.
- Artist-reorderable surface stack -> Material Layers.
- Global world state -> Material Parameter Collection.
- Per-object variation without unique dynamic instances -> Custom Primitive Data.
- Large static terrain shading cache -> Runtime Virtual Texture.
- Local projected breakup/damage -> decal.

Do not begin from a universal master material. Begin from a bounded surface family and measured
platform needs.

## Execute

1. State the target look, geometry, lighting path, platform, and performance constraints.
2. Choose Material Domain, Blend Mode, Shading Model, and Two Sided behavior before graph work.
3. Build a physically coherent minimum surface and validate texture import/sampler assumptions.
4. Expose only parameters that represent intentional art controls.
5. Extract reused logic into documented functions; use static branching sparingly.
6. Add layers, decals, RVT, WPO, or translucency only when the use case requires them.
7. For fill cost, inspect worst-case screen coverage on the affected instance.
8. Inspect compile stats, permutations, Shader Complexity/overdraw, and target hardware.

By task:

- [pbr and properties](references/pbr-and-properties.md)
- [instances functions and data](references/instances-functions-and-data.md)
- [layers substrate and decals](references/layers-substrate-and-decals.md)
- [rvt and world effects](references/rvt-and-world-effects.md)
- [effect recipes](references/effect-recipes.md)
- [profiling and debugging](references/profiling-and-debugging.md)

Tie each material parameter to its units, visual effect and cost on the target renderer.

## Constraints

- Choose blend mode and shading model intentionally; they control available inputs and passes.
- Treat Base Color, Metallic, Roughness, and Specular as physically related inputs, not arbitrary style sliders.
- Use instances for variations and functions for reusable logic; document function inputs/outputs.
- Static parameters create compile-time variants. Audit them; do not expose every feature as a switch.
- Prefer masked over translucent when the look allows it; measure overlapping transparency.
- WPO changes vertices and bounds, not collision. Expand bounds only as much as required.
- Use RVT for suitable mostly static large-area shading; not as a continuously refreshed animation buffer.
- Validate decals on the actual rendering path and receiving material settings.
- Shader instruction count is a clue, not complete timing; profile target hardware and screen coverage.
- Keep lighting diagnosis in `unreal-lighting`; this skill owns surface response.

[UE 5.8 sources](references/sources.md).
