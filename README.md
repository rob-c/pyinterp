# pyinterp

Pure-Python, NumPy-backed interpolation, smoothing, and 2-D Delaunay triangulation with zero SciPy or Fortran dependencies:

- **Splines (`pyinterp.spline`)**: Cubic (`CUBIC = 3`) and quintic (`QUINTIC = 5`) splines with full boundary-condition control, exact derivatives, weighted least-squares spline fitting (`fit_spline`, `design_matrix`, `knot_positions`), and standalone C code export (`save_text`).
- **Smoothing (`pyinterp.smooth`, `pyinterp.supsmu`)**: Linear/constant interpolation with tie collapsing (`approx1`, `collapse_ties`), kernel regression (`ksmooth`), Cleveland's `lowess`, and Friedman's adaptive SuperSmoother (`supsmu`).
- **2-D Delaunay (`pyinterp.delaunay`)**: Bowyer–Watson triangulation and piecewise-linear surface interpolation over scattered `(x, y, z)` points (`Delaunay`).

## Quick start

```python
import numpy as np
from pyinterp import CUBIC, Delaunay, Spline, fit_spline, lowess, supsmu

x = np.linspace(0.0, 2.0 * np.pi, 30)
y = np.sin(x)
sp = Spline(CUBIC, x, y)
val = sp.Eval(1.0)

smoothed = supsmu(x, y + 0.1 * np.cos(7 * x), np.ones_like(x), 1, 0.0, 0.0)
surface = Delaunay([0, 1, 0, 1], [0, 0, 1, 1], [0, 1, 1, 2])
assert abs(float(surface.interpolate(0.5, 0.25)) - 0.75) < 1e-12
```
