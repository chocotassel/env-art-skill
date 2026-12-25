---
name: unreal-lighting
description: UE 5.8 Lighting, Lumen, MegaLights, exposure, physical units, sky, atmosphere, fog, clouds, shadows, day/night tuning and diagnostics.
---

# Unreal 5.8 Lighting

## Scope

Owns artistic light, exposure, atmosphere, physical units, and target-look setup. If the
request is an unmeasured performance complaint, start with
[`unreal-insights-profiling`](../unreal-insights-profiling/SKILL.md); after a render/GPU bound is
measured, route optimization to
[`unreal-rendering-performance`](../unreal-rendering-performance/SKILL.md). Route shader/surface graph
architecture to [`unreal-materials`](../unreal-materials/SKILL.md).

## Establish constraints first

Record:

- target platforms and frame-rate budget;
- deferred/forward renderer and scalability target;
- dynamic versus baked lighting requirement;
- Lumen software or hardware ray tracing;
- MegaLights enabled or disabled;
- intended exposure behavior: fixed, bounded adaptation, or full adaptation;
- reference image and desired focal hierarchy.

Do not tune lighting before exposure behavior is deliberate. A changing camera exposure
can hide whether the light or the exposure is wrong.

## Execute

1. Choose the rendering path and mobility.
2. Establish exposure and physical units.
3. Build broad environment light before local accents.
4. Add local lights with the smallest useful bounds.
5. Tune shadow softness with emitter size, not arbitrary intensity changes.
6. Inspect Lumen, exposure, shadow, and light-complexity visualizations.
7. For cost questions, profile on target hardware.

Read:

- [parameter effects](references/parameter-effects.md) for control behavior.
- [recipes](references/recipes.md) for concrete target looks.
- [diagnostics](references/diagnostics.md) for failures and performance.

Never prescribe intensity without light type, units, exposure, distance, source size and platform. Use grounded values or a bounded adjustment with an observable result.

## Constraints

- Use Lux for Directional Light, cd/m² for Sky Light luminance, and Candela/Lumens for
  local lights when inverse-square falloff is enabled.
- Treat attenuation radius as an influence bound, not a brightness control.
- Treat exposure compensation in stops: `+1` doubles displayed brightness; `-1` halves it.
- Equal Min/Max EV100 disables auto exposure.
- With Lumen enabled, precomputed static lighting contributions are disabled/hidden.
- MegaLights handles local lights. Sky Light remains outside it. Directional Light support is
  opt-in with `r.MegaLights.DirectionalLights 1`, disabled by default, and has documented
  quality limitations; prefer Deferred Lighting with VSM for a strong sun unless target tests
  justify the MegaLights path.
- Narrow overlapping light bounds. MegaLights has fixed sampling; excessive local
  complexity reduces quality instead of scaling cost conventionally.
- Mark experimental features as experimental and provide a shippable fallback.
- Validate with visualizations and profiling, not the editor beauty view alone.

[UE 5.8 sources](references/sources.md).
