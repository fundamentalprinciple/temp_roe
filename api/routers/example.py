"""Template solver endpoint.

Copy this module to create a new solver.  Set ``PREFIX`` to the URL
you want (any path works, not just ``/solve/...``) and add routes to
``router``.  The app picks it up automatically on startup/reload.
"""

from fastapi import APIRouter

PREFIX = "/solve/example"
TAGS = ["example"]

router = APIRouter()


@router.get("")
def solve_example() -> dict:
    return {
        "ok": True,
        "message": "Replace this module with a real ROE exam solver.",
    }
