# CHRISTUS Stairwell Installation

Shane Allbritton’s *Tessellation* runs along a fourteen-story stair at CHRISTUS Health headquarters in Irving, Texas. Each landing takes its colors from a landscape associated with a city served by CHRISTUS. Numbered acrylic panels preserve the order of the image across the stair.

![Section through the panel, standoff, and wall from the installation model.](images/rhino-fixing-section.svg)

The project page follows two landings from print artwork through panel layout and mounting. It documents how the nesting model and numbered drawings informed installation. [Artist’s project record](https://www.allbrittonstudio.com/tessellation)

**Credits** · Shane Allbritton, artwork. Protolab, design optimization. Rodrigo Gallardo, installation coordination. Mike Healey, photographs of the completed installation.

[Illustrated project on Rodrigo Gallardo’s portfolio](https://www.rodrigogallardo.com/projects?project=tessellation)

## Panel fabrication

The shop workflow started with the Illustrator panel outlines. In Grasshopper, the corner geometry located mounting holes on each panel. The inset was recalled as approximately one inch. Use the issued panel drawing and selected hardware for actual hole centers and bore diameters.

| Material or hardware | Where it appears |
| --- | --- |
| Translucent printed acrylic | Numbered face panels on each landing |
| Panel standoffs and wall fixings | The mounting section above shows the panel-to-wall assembly |

The [layout drawing](images/rhino-wall-layout.svg) carries the installation dimensions from the Rhino model.

## Reconstructed Grasshopper component

One rectangular panel in the archived Rhino elevation measures 9.0 × 15.5 inches. Its four hole centers are 1 inch from both adjacent edges, and its drawn hole diameter is 0.25 inches. The [measured example](grasshopper/drawing-example.json) expresses the centers relative to the panel’s lower-left corner. Other panels and fixings require their own drawing dimensions.

Paste [corner_holes.py](grasshopper/corner_holes.py) into a Rhino 8 Grasshopper Python 3 component. Use item inputs named `Panel` (Curve), `Inset` (float), and `Diameter` (float), and an output named `Holes`. Reference a closed rectangular outline from Illustrator or Rhino. Enter dimensions in the current model units. This component reconstructs the corner operation from the drawing; the original Grasshopper definition has not been located.
