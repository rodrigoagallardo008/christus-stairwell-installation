# Grasshopper Python 3 component for a rectangular panel.
# Inputs: Panel (closed rectangular Curve), Inset and Diameter (float, model units).
# Output: Holes (list of Circle).
import Rhino
import Rhino.Geometry as rg

def panel_holes(panel, inset, diameter):
    if panel is None or inset is None or diameter is None:
        raise ValueError("Supply a rectangular panel, inset, and hole diameter.")
    tol = Rhino.RhinoDoc.ActiveDoc.ModelAbsoluteTolerance
    valid, line = panel.TryGetPolyline()
    if not valid or not line.IsClosed or line.Count != 5:
        raise ValueError("Use a closed four-sided polyline.")
    pts = list(line)[:4]
    edges = [pts[(i + 1) % 4] - pts[i] for i in range(4)]
    shortest = min(e.Length for e in edges)
    if diameter <= 0 or inset <= diameter / 2 or shortest <= 2 * inset + diameter:
        raise ValueError("Holes must fit inside the panel with room between adjacent holes.")
    for edge in edges:
        edge.Unitize()
    normal = rg.Vector3d.CrossProduct(edges[0], edges[1])
    if not normal.Unitize() or abs(rg.Vector3d.Multiply(pts[3] - pts[0], normal)) > tol:
        raise ValueError("Panel must be planar.")
    if any(abs(rg.Vector3d.Multiply(edges[i], edges[(i + 1) % 4])) > tol / shortest for i in range(4)):
        raise ValueError("This example requires four right-angle corners.")
    circles = []
    for i, corner in enumerate(pts):
        center = corner + (edges[i] - edges[i - 1]) * inset
        circles.append(rg.Circle(rg.Plane(center, normal), diameter / 2))
    return circles

Holes = panel_holes(Panel, Inset, Diameter)
