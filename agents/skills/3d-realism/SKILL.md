---
name: 3d-realism
description: Reconstruct or refine 3D rooms, furniture, and environments from photos or video. Use for realism reviews, matched Blender renders, walkable interiors, and diagnosing visual differences between an authored scene, GLB export, and real-time viewer. Skip ordinary 2D image edits and unrelated engine questions.
---

# Reference-based 3D realism

Start from the requested deliverable. A still, an editable asset and a free-roaming scene expose different defects. Preserve existing project controls, accepted features and the last usable version during experiments. Keep project-specific choices in the project's own context. For personal projects with an Ideas vault, check the relevant heading of `knowledge/Assistant preferences.md` for approved choices. Retrieve only the project section and use existing project references for implementation state.

## Establish what is real

- Use the reference set to identify stable features across views, temporary objects, and deliberate omissions. Follow the user's cleanup choices. Avoid inventing props to make a sparse space feel lived in.
- Separate measured dimensions, owner corrections, visual estimates and guesses. Use shared edges, repeated fixtures, doorway views and video frames to reconcile adjacent spaces. An area estimate alone leaves multiple plausible layouts.
- If a decision affects the silhouette, layout or use of an object and the evidence is ambiguous, ask for the smallest decisive observation. A front view resolves proportions, a side view resolves depth, and a short sweep shows which surfaces connect. Continue independent work.

## Find the largest mismatch

Choose a useful reference frame. Align eye height, horizon, lens, aspect ratio and crop using fixed architectural landmarks before changing geometry. Record camera settings in the scene or build. Keep a second angle or motion sequence for verification. A photo match can be approximate. A before-and-after comparison should reuse the same camera and light unless lighting is the variable under test.

| What you see | Check first |
| --- | --- |
| The whole room feels cramped or stretched | Compare near and far edges, perspective convergence, wall openings and camera position. |
| A piece looks wrong from multiple angles | Fix its footprint, proportions, silhouette, thickness, joinery and points of support. Move attachments with it. |
| Shapes match but surfaces look manufactured | Check grain direction and physical scale, roughness, edge highlights, fabric tension and natural variation against the reference. Prefer a suitable licensed scan when useful. |
| Objects float or the room looks flat | Trace the window and sky directions, contact shadows, occlusion, indirect fill, reflections and exposure. Compare light and dark regions before adding more lights. |
| The still looks convincing but the viewer does not | Match camera, sun direction and exposure. Then isolate geometry reduction, lost UVs, missing texture factors, glass, indirect lighting and resolution while moving. |

Use small proofs to isolate consequential changes. Inspect the result at delivery size before extending an approach across a scene. Keep a comparable baseline. Avoid attributing an improvement to one change if several varied together.

## Verify the intended experience

- For moving parts, sweep from closed through partially open to fully open. Check clearance, intended stops, sightlines and collisions. Check thin objects, leaf tips, cloth, cables and replaced placeholders from the reverse side.
- For real-time delivery, compare a stationary frame with movement on the target hardware. Check the actual collision geometry, reachable destinations, controls and applicable daylight extremes. Keep dynamic elements live when precomputing lighting. Separate interactive performance from offline render time.
- For transfer, reopen the saved scene and import the exported asset into a clean scene. Check units, bounds, cameras, material assignments, embedded textures, colour factors and normal maps. A texture can survive while the multiplier that gives it colour disappears. Validate in the destination engine when available and state which application actually ran.
- Offer a matched comparison and a short account of visible improvements, remaining discrepancies and estimates. Keep private reference imagery out of portable skills and shared exports unless specifically requested.
