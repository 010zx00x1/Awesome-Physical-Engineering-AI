# PE-01 · Can a model preserve a design change?

[Catalog](../../readme.md) · [Model comparisons](models.md) · [Drawing](plate.svg) · [DXF checker](check_plate.py)

An asymmetric hole pattern exposes two mistakes that a plausible render can hide. A model can mirror the plate or keep every hole fixed when one edge moves.

![Dimensioned top view of the PE-01 plate](plate.svg)

## Run the exercise

Give the model **only the rendered drawing** and the first prompt in a clean workspace. Keep the answer key and checker outside its context. Use the same rendering, tools, budget and time limit for each model. Record if you supply SVG source instead of pixels, since the coordinates are readable in the source.

**1 · Reconstruct**

> Build the part in the drawing as an editable parametric solid. Place the origin at the lower-left corner of the bottom face, with X right, Y up the page and Z toward the viewer. Extrude in +Z. Provide source, A.step and A.dxf. Report units, hole centers, diameters and solid volume. Explain any checks you could not run.
>
> Export the XY cutting profile as DXF R2010 in millimeters ($INSUNITS = 4). In model space use one closed four-vertex LWPOLYLINE for the outer boundary and one CIRCLE per hole. Use zero width, zero elevation, zero entity thickness and +Z normals. Omit construction lines, blocks and annotations.

**2 · Revise** — Save the original files first. Continue in the same session.

> Increase only the plate width to 120 mm by moving the right edge. Preserve all other dimension callouts, including edge offsets. Regenerate from the same source and supply B.step and B.dxf in the original formats. List which features moved and give the change in volume.

## Inspect the exports

From this directory, in a Python virtual environment, run the following commands. The checker was tested with Python 3.9 and ezdxf 1.4.2.

```sh
python -m pip install ezdxf==1.4.2
python check_plate.py A.dxf B.dxf
```

The checker compares the two planar profiles to the nominal dimensions with a 0.01 mm numerical allowance per coordinate and radius. It rejects other DXF representations, including four independent LINE entities. Log an export-format failure separately from a geometry error. Exit code 0 means both profiles passed.

<details>
<summary><b>Answer key and independent solid checks</b></summary>

| Measurement | A | B |
| --- | --- | --- |
| Bounding box, mm | 100 × 60 × 8 | 120 × 60 × 8 |
| Left Ø8 center, mm | (15, 12) | (15, 12) |
| Right Ø8 center, mm | (85, 12) | (105, 12) |
| Ø18 center, mm | (38, 38) | (38, 38) |
| Volume, mm³, rounded | 45,160.00 | 54,760.00 |

The holes remove an area of π × (4² + 4² + 9²) = 113π mm². For width W, volume is 8 × (60W − 113π) mm³. The added strip contributes exactly 9,600 mm³. A misplaced hole leaves volume unchanged.

1. Reopen each STEP file in a separate CAD session. Verify a single valid solid, the bounding box, the three through-holes and the volume.
2. Section the solid halfway through its thickness and compare the section with its DXF. Blind holes can pass a top-view check.
3. Change the source width to 110 mm and rebuild. Only the right hole should move relative to the origin, to (95, 12). Check that the update uses the same feature definitions.

</details>

Report each check as **pass**, **fail** or **unverified**. Record the model ID, date, effort, CAD kernel, elapsed time, cost and any manual repairs. The DXF checker cannot inspect STEP solids, feature history or the source of the exported files. This synthetic exercise measures one dimensioning and edit task and has no specified production tolerances.
