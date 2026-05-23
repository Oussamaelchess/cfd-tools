# ✈️ NACA Airfoil Profile Generator — CFD Edition

> An **interactive** command-line tool to generate 4-digit NACA airfoil profiles.  
> Export to **DAT** (for CFD meshing) and/or **STL** (solid 3D model).  
> No dependencies — pure Python standard library only.

---

## 📖 Table of Contents

- [What is a NACA Profile?](#what-is-a-naca-profile)
- [Understanding the Parameters](#understanding-the-parameters)
- [Quick Start](#quick-start)
- [Usage Walkthrough](#usage-walkthrough)
- [Output Files](#output-files)
- [Examples](#examples)
- [Requirements](#requirements)
- [Credits & Acknowledgements](#credits--acknowledgements)
- [License](#license)

---

## 🛩️ What is a NACA Profile?

A **NACA airfoil** (National Advisory Committee for Aeronautics) is a standardized wing cross-section shape defined by a 4-digit code.  
These profiles are widely used in:
- **CFD simulations** (Computational Fluid Dynamics)
- **Wind tunnel testing**
- **Drone / RC aircraft wing design**
- **3D printing of wing models**

---

## 📐 Understanding the Parameters

When you run the script, it will ask you for the following inputs:

### 1️⃣ NACA Profile Number (4 digits, e.g. `2412`)

Each digit encodes a specific geometric property of the airfoil:

| Digit(s) | Meaning | Example (`2412`) |
|----------|---------|-----------------|
| 1st digit | **Maximum camber** as % of chord | `2` → 2% camber |
| 2nd digit | **Position of max camber** from leading edge, in tenths of chord | `4` → at 40% chord |
| 3rd & 4th digits | **Maximum thickness** as % of chord | `12` → 12% thick |

> **Camber** = the curvature of the mean line between upper and lower surfaces.  
> **Thickness** = the distance between upper and lower surfaces at any point.

**Common NACA profiles:**
| Code | Type | Common Use |
|------|------|-----------|
| `0012` | Symmetric, 12% thick | Tails, struts, symmetric fins |
| `2412` | Cambered, 12% thick | General aviation wings |
| `4415` | High camber, 15% thick | Slow-speed aircraft, UAVs |
| `6409` | High camber, 9% thin | Gliders, high lift |

---

### 2️⃣ Chord Length (meters)

The **chord** is the straight-line distance from the **leading edge** (front) to the **trailing edge** (back) of the wing.

```
Leading Edge ←——————— Chord ———————→ Trailing Edge
```

- Typical values: `0.1` m (small model) to `5.0` m (large aircraft wing section)
- All coordinates in the output are scaled to this length.

---

### 3️⃣ Angle of Attack (degrees)

The **angle of attack (AoA)** is the angle between the chord line and the incoming airflow direction.

```
         /
        / ← Airfoil
       /
______/______ → Wind direction
   AoA angle
```

- `0°` = chord is parallel to flow (no rotation)  
- Positive → nose pitches up  
- Negative → nose pitches down  
- Typical CFD test range: `-10°` to `+20°`

---

### 4️⃣ Number of Points Along Chord

Controls the **resolution / mesh density** of the profile.

| Value | Result |
|-------|--------|
| `50`  | Coarse — fast, low detail |
| `100` | Medium — good balance |
| `150` | Fine — recommended for CFD |
| `300` | Very fine — high accuracy |

> More points = smoother curves, larger file size.  
> The tool uses **half-cosine spacing** to cluster more points near the leading edge where curvature is highest — important for CFD accuracy.

---

### 5️⃣ Output Format

| Option | Format | Use Case |
|--------|--------|----------|
| `1` | `.dat` | CFD meshers (Gmsh, ANSYS, OpenFOAM, XFOIL) |
| `2` | `.stl` | 3D printing, CAD software, visualization |
| `3` | Both | Everything |

---

### 6️⃣ 3D Extrusion Length (meters) — STL only

When exporting STL, the 2D airfoil profile is **extruded** into a 3D solid wing section.

- This is the **span** (depth) of the 3D wing model.
- Example: `1.0` = 1 meter wingspan section
- Only asked when STL output is selected.

---

## 🚀 Quick Start

### Requirements

- Python **3.x** (no external libraries needed)

### Run

```bash
python naca.py
```

The interactive menu will guide you step by step.

---

## 🖥️ Usage Walkthrough

```
======================================================================
NACA AIRFOIL PROFILE GENERATOR - CFD EDITION
======================================================================

Enter NACA profile number (4 digits, e.g., 2412): 2412
Enter chord length (meters, e.g., 1.0): 1.0
Enter angle of attack (degrees, e.g., 5.0): 0.0
Enter number of points along chord (e.g., 150): 150

Output Format Options:
  1 = DAT (for CFD meshers like Gmsh, ANSYS)
  2 = STL (solid 3D model)
  3 = Both DAT and STL
Select output format (1, 2, or 3): 3

Enter 3D extrusion length (meters, e.g., 1.0): 1.0

======================================================================
CONFIGURATION SUMMARY
======================================================================
Parameter                      Value
----------------------------------------------------------------------
NACA Profile                   2412
Chord Length (m)               1.0000
Angle of Attack (°)            0.00
Number of Points               150
Output Format(s)               DAT, STL
3D Extrusion Length (m)        1.0000
======================================================================

✓ Confirm these settings? (yes/no): yes
✓ Settings confirmed! Proceeding with profile generation...

✓ DAT file exported: naca_profiles/NACA2412_AoA0.0_chord1.0.dat
✓ STL file exported: naca_profiles/NACA2412_AoA0.0_chord1.0.stl

======================================================================
✓ PROFILE GENERATION COMPLETE!
  Output directory: naca_profiles/
======================================================================
```

If you don't confirm, the script lets you **modify any parameter** before regenerating.

---

## 📁 Output Files

All files are saved to the `naca_profiles/` directory automatically.

### DAT Format (`.dat`)
Plain-text XY coordinate pairs for the airfoil outline.  
Compatible with: **Gmsh**, **ANSYS Fluent/Meshing**, **OpenFOAM**, **XFOIL**, **SU2**, etc.

```
NACA Profile - Chord 1.0m
0.0000000000 0.0000000000
0.0001231456 0.0023456789
...
```

### STL Format (`.stl`)
ASCII STL solid model of the extruded 3D wing section.  
Compatible with: **FreeCAD**, **Blender**, **Meshmixer**, **Slic3r**, **PrusaSlicer**, **MeshLab**, etc.

---

## 💡 Examples

| NACA | Chord | AoA | Points | Use Case |
|------|-------|-----|--------|----------|
| `0012` | `1.0` | `0.0` | `150` | Symmetric profile, baseline CFD |
| `2412` | `0.5` | `5.0` | `200` | Positive lift analysis |
| `4415` | `2.0` | `-3.0` | `100` | UAV wing, negative pitch |
| `6409` | `1.0` | `10.0` | `300` | High angle stall study |

---

## ⚙️ Requirements

```
Python >= 3.6
Standard library only: math, os, sys
```

No `pip install` required.

---

## 🙏 Credits & Acknowledgements

This tool is built upon the work of two open-source contributors:

### Miroslav Kabát — 3D STL Generation Approach
> **Repository:** [MiroslavKabat/pythonNacaProfileGeneratorSTL](https://github.com/MiroslavKabat/pythonNacaProfileGeneratorSTL)  
> **Website:** [www.miroslavkabat.cz](http://www.miroslavkabat.cz)  
> **License:** MIT

The `CNACA`, `CVertex`, `CTriangle`, and `triangleGenerator` classes — which handle 3D vertex generation, triangle mesh construction, and STL export — are adapted from Miroslav Kabát's approach for generating solid 4-digit NACA profiles directly into ASCII STL format.

---

### Dirk Gorissen — NACA Mathematics & Python Reference
> **Repository:** [dgorissen/naca](https://github.com/dgorissen/naca)  
> **Contact:** dgorissen@gmail.com

The NACA 4-digit airfoil mathematical equations (thickness distribution, camber line, and surface coordinate formulas) follow the established approach documented and implemented by Dirk Gorissen's Python library for generating 4 and 5-digit NACA airfoil sections.

---

## 📄 License

This project is licensed under the **MIT License**.  
See [LICENSE](LICENSE) for full details.

The original works by [Miroslav Kabát](https://github.com/MiroslavKabat/pythonNacaProfileGeneratorSTL) and [Dirk Gorissen](https://github.com/dgorissen/naca) are also distributed under MIT-compatible licenses.

---

*Made for aerospace engineers, CFD students, and hobbyist aircraft builders.*
