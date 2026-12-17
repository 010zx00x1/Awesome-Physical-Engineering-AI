"""Check the two PE-01 model-space profiles. Requires ezdxf."""
import argparse
import math
import sys

import ezdxf

TOL = 0.01  # mm, absolute numerical tolerance for this exercise only


def close(actual, expected):
    return len(actual) == len(expected) and all(
        math.isfinite(a) and abs(a - b) <= TOL for a, b in zip(actual, expected)
    )


def inspect_profile(doc, width):
    if doc.units != 4:
        raise ValueError("Expected millimeters ($INSUNITS = 4)")
    outline = []
    holes = []
    for entity in doc.modelspace():
        if entity.dxftype() not in {"CIRCLE", "LWPOLYLINE"}:
            raise ValueError(f"Unsupported entity {entity.dxftype()}")
        if tuple(entity.dxf.extrusion) != (0, 0, 1) or entity.dxf.thickness != 0:
            raise ValueError("Expected flat geometry with +Z normals")
        if entity.dxftype() == "CIRCLE":
            holes.append((*entity.dxf.center, entity.dxf.radius))
        else:
            if outline or not entity.closed or len(entity) != 4:
                raise ValueError("Expected one closed four-vertex outline")
            if entity.has_arc or entity.has_width or entity.dxf.elevation != 0:
                raise ValueError("Expected straight zero-width segments at Z = 0")
            outline = entity.get_points("xy")

    corners = [(0, 0), (width, 0), (width, 60), (0, 60)]
    # Accept any starting corner and either winding, but reject crossed edges.
    if not any(
        all(close(outline[(start + step * i) % 4], corner)
            for i, corner in enumerate(corners))
        for start in range(len(outline)) for step in (1, -1)
    ):
        raise ValueError(f"Expected a {width} x 60 rectangle starting at (0, 0)")
    if len(holes) != 3:
        raise ValueError(f"Expected three circles, got {len(holes)}")
    for x, y, radius in [(15, 12, 4), (width - 15, 12, 4), (38, 38, 9)]:
        if not any(close(hole, (x, y, 0, radius)) for hole in holes):
            raise ValueError(f"Missing circle at ({x}, {y}) with radius {radius}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision_a")
    parser.add_argument("revision_b")
    args = parser.parse_args()
    failed = False
    for path, width in [(args.revision_a, 100), (args.revision_b, 120)]:
        try:
            inspect_profile(ezdxf.readfile(path), width)
        except (OSError, ezdxf.DXFError, ValueError) as exc:
            print(f"FAIL {path} | {exc}", file=sys.stderr)
            failed = True
        else:
            print(f"PASS {path} | {width} mm profile")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
