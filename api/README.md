# ROE Exam Solver API

FastAPI app that hosts one endpoint per ROE exam question.

## Run

From the repository root:

```bash
uv run uvicorn api.app:app --reload
```

Interactive docs: <http://127.0.0.1:8000/docs>

## Add a solver

Create `api/routers/<anything>.py` with an `APIRouter` named `router`:

```python
from fastapi import APIRouter

PREFIX = "/solve/q1"
TAGS = ["q1"]
router = APIRouter()

@router.get("")
def solve_q1() -> dict:
    return {"answer": 42}
```

The app auto-discovers every module in `api/routers/` on startup, so no
registration in `api/app.py` is needed. `PREFIX` and `TAGS` are optional;
the defaults are `/solve/<module name>` and `[<module name>]`.
