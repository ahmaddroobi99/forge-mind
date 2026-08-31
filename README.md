# forge-mind

Early **geometry-vs-observation** core for a CAD-aware inspection idea. Not a CAD kernel, not a vision stack, not a workbench you can launch.

What is actually in this repo:

- `src/forgemind/core.py` — compare a 2D `GeometryReference` to an `Observation` in the same frame; flag an anomaly if hypot(dx, dy) exceeds tolerance; keep the evidence tuple
- `examples/inspection_demo.py` + `tests/test_core.py`

The package has **no runtime dependencies**. Adapters that would load real CAD or sensors are not implemented.

```bash
pip install -e ".[dev]"
pytest
```
