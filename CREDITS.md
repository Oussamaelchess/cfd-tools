# Credits & Third-Party Acknowledgements

This project would not exist without the foundational work of the following open-source contributors.  
Their code, equations, and ideas were studied, adapted, and built upon — full credit is given here.

---

## 1. Miroslav Kabát

| | |
|---|---|
| **GitHub** | [MiroslavKabat/pythonNacaProfileGeneratorSTL](https://github.com/MiroslavKabat/pythonNacaProfileGeneratorSTL) |
| **Website** | [www.miroslavkabat.cz](http://www.miroslavkabat.cz) |
| **Email** | kabat@keng.cz |
| **License** | MIT |

### What was adapted from this project

- **`CVertex` class** — 3D point representation (x, y, z)
- **`CTriangle` class** — Triangle mesh face with automatic surface normal calculation via cross product
- **`CNACA` class** — Core NACA profile coordinate generation: half-cosine spacing, thickness distribution formula, camber line equations, upper/lower surface coordinate computation, chord scaling (`transSize`), and angle-of-attack rotation (`transRot`)
- **`triangleGenerator` function** — Connects front/back face vertices into a closed triangulated solid mesh
- **ASCII STL export format** — The `solid ... facet normal ... outer loop ... vertex ... endloop endfacet ... endsolid` structure

Miroslav's original project generates 4-digit NACA profiles as solid 3D STL files via a command-line argument interface.  
This tool adapts that approach into an interactive guided menu.

---

## 2. Dirk Gorissen

| | |
|---|---|
| **GitHub** | [dgorissen/naca](https://github.com/dgorissen/naca) |
| **Email** | dgorissen@gmail.com |
| **License** | MIT-compatible |

### What was referenced from this project

- **NACA 4-digit mathematical formulas** — The standard equations for:
  - Thickness distribution: `yt = 5t(0.2969√x − 0.1260x − 0.3516x² + 0.2843x³ − 0.1015x⁴)`
  - Camber line: piecewise formula for `yc` and slope `dyc/dx`
  - Surface coordinate transformation using `arctan(dyc/dx)`
- **Support for both symmetric (m=0, p=0) and cambered profiles**
- **Python 3 compatible implementation patterns**

Dirk's library supports both 4-digit and 5-digit NACA profiles and provides a reference implementation of these equations in clean Python.

---

## Summary Table

| Feature | Source |
|---------|--------|
| NACA math equations | Dirk Gorissen |
| 3D vertex + triangle mesh | Miroslav Kabát |
| STL export | Miroslav Kabát |
| Half-cosine point spacing | Miroslav Kabát |
| Interactive CLI interface | This project |
| DAT export for CFD | This project |
| Parameter validation & retry | This project |
| Summary table & confirmation loop | This project |
