# Export and viewer checks

Read when a scene is exported, or shown in a game engine or real-time viewer.

## What gets lost on the way

An edit in the authoring tool may never reach the viewer. For each changed object, confirm the change in the viewer itself.

- Find where the exporter maps materials to viewer finishes. Several authored materials may collapse into one, and a new look may need its own finish.
- Check for dropped colour factors and vertex colours, UVs, normal maps, glass, subdivision and small parts. Check that mesh reduction keeps small curved parts round.
- Check for exporter code that resets sizes or labels.
- In Blender, object-linked material slots ignore a material set on the mesh. Editing a mesh shared by several objects changes all of them. Update transforms before positioning from newly created parts.
- Reopen the saved scene and import the export into a clean scene. Check units, bounds, cameras and embedded textures. State which application actually ran.

## Matching viewer to render

Match camera, sun direction and exposure first. Then isolate geometry reduction, lost texture data, glass and reflections, indirect light, and resolution while moving. When baking light, keep moving parts and changing lights live, and look for dark lines where sample points fall inside geometry.

## Performance

- Find what limits each view before optimising: pixels, geometry or processor.
- Compare milliseconds per frame with the frame cap off. At a capped 60 fps, versions with very different headroom look equal.
- Test movement, interactions, changing light and reflections on the target hardware. Capture frames along a path that crosses hidden areas, because still views miss popping and culling errors.
- Compare images against a fixed baseline and open the worst pairs. Similarity to the previous build does not show likeness to the reference.
- Keep interactive performance separate from offline render time.
