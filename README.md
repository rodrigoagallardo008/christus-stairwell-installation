# CHRISTUS Stairwell Installation

Shane Allbritton’s *Tessellation* follows fourteen floors of the CHRISTUS Health stairwell in Irving, Texas. Each landing uses numbered acrylic panels colored for a city served by CHRISTUS.

![Section through the panel, standoff, and wall from the installation model.](images/rhino-fixing-section.svg)

## Panel holes

The Illustrator outlines set the acrylic profile. On a 9 × 15.5-inch panel, the Rhino drawing shows four ¼-inch holes, each centered 1 inch from both adjacent edges. [Panel layout](images/rhino-wall-layout.svg) · [Measured hole centers](grasshopper/drawing-example.json)

[Corner-hole script](grasshopper/corner_holes.py) · reconstruction from the drawing. In a Rhino 8 Grasshopper Python 3 component, use `Panel` (closed rectangular curve), `Inset`, and `Diameter` (numbers in model units). The output `Holes` contains four circles. Check each panel against its issued drawing and fixing hardware.

**Materials** · Printed translucent acrylic, panel standoffs, and wall fixings. [Artist’s project record](https://www.allbrittonstudio.com/tessellation)

[Portfolio](https://www.rodrigogallardo.com/projects?project=tessellation)

**Credits** · Shane Allbritton, artwork. Protolab, design optimization. Rodrigo Gallardo, installation coordination. Mike Healey, photographs of the completed installation.
