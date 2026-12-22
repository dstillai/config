---
name: 3d-realism
description: Create, reconstruct or refine realistic 3D objects, scenes and environments, from photos or video or from a written brief, for stills, editable assets, games or real-time viewers. Use for realism reviews, matched renders, design variations, and diagnosing visual differences between an authored scene, its export and the real-time result. Skip ordinary 2D image edits, deliberately stylised work with no realism goal, and unrelated engine questions.
---

# 3D realism

Start from the requested deliverable. A still, an editable asset and a scene people move through expose different defects. Spend effort on the one the user will open. Preserve existing controls, accepted features and the last usable version. Before auditing or changing anything, look up earlier choices with `assistant search` and in the project's own notes and defect list. Keep project-specific choices in the project, not in this skill.

Read what the task needs:

- Something real must be matched from photos, video or measurements: [reconstruction](references/reconstruction.md).
- The result is exported or runs in a game engine or viewer: [export and viewer checks](references/export-and-viewer.md).

## Set the target

Realism needs something to compare with. For a real subject, use the user's own material. For an invented one, agree on a few reference images for shape, material and light before detailing, and treat those as the target. Separate what is given, what is estimated and what is invented.

## Keep one defect list

General impressions miss wrong objects. For anything beyond a small fix, list the main objects and surfaces before the first realism pass. For each, note its best reference, what that shows, what the model shows, and a status: open, fixed, estimated, approved or left out on request. Keep the list in the project and reuse it in later passes and briefs.

- Add every user correction and reviewer finding to the same list. Close an item only when a fresh view of the deliverable itself shows it fixed. A partial fix stays open. Finish each pass with what is still open.
- Check approved and left-out items before calling something wrong or missing. If a reviewer objects to an approved item, ask the user before changing it.
- When asked what limits realism, compare again and answer from the list. Wrong objects, patterns and materials come before wear, microtexture and engine changes. Give scores only when something was scored.
- Blame the engine only after the same view is right in the offline render and export losses are ruled out.

## Work in this order

1. **Camera and scale.** Fix the views used for comparison and save their settings. Keep some views aside for the final check.
2. **Shape.** Layout, proportions, silhouette, thickness, joints and support. Move attachments with their object.
3. **Light.** Main direction, bounced light, contact shadows, exposure. Replace stacked fill lights before tuning colours around them.
4. **Material.** Colour, pattern, grain direction and scale, roughness, edge highlights.
5. **Irregularity.** Wear, folds, small misalignments and natural variation.

A change to an earlier step can invalidate later tuning. After changing light, check colours again. Reuse the same camera and light for before-and-after views unless light is what changed.

## Measure without fooling yourself

- When sampling colours or regions, draw the sample areas on the image and look at them. Compare materials only under the same light. If the number improves while the picture looks wrong, fix the measure.
- Passing tests, valid files and frame rate show that the scene works. They say nothing about how real it looks, so report them separately.
- Judge at delivery size against the target, including the views kept aside. For a choice between versions, use judges who don't know which is which and include the current version.
- Check by script for unintended floating, intersecting and coplanar parts after geometry changes. Then inspect close-ups of what changed from several sides, especially thin parts and points of contact.
- For moving parts, test the full range of motion. Check clearance, stops and collisions.

## Iterate cheaply and safely

- Use drafts and small proofs until shape and light are settled. Make full-quality renders at the end, and only of what was requested.
- Build separately and replace the user's file once the result passes. A half-finished build must never sit where the user opens it, and a running job must not overwrite files being compared.
- On a shared or modest machine, run one heavy job at a time. Time performance with nothing else using the GPU.
- Use suitably licensed scans and models where they fit better than building from scratch. Record source and licence.

## Design variations

Work in a copy and keep the original. Make only the requested changes, in a restrained version, and leave everything else alone. Show a quick draft before refining. If style matters and the brief is open, ask for a picture or example first. State when something doesn't fit or gets in the way.

## Hand over

Offer matched comparisons, the visible improvements, the open items and the estimates. Keep private reference imagery out of portable skills and shared exports unless requested, and say when the deliverable contains it.
