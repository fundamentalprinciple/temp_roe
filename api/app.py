"""FastAPI application for the ROE exam solvers.

Every solver lives in ``api/routers`` as its own module.  The app
auto-discovers any module that exposes an :class:`fastapi.APIRouter`
instance named ``router``, so new endpoints can be added without
touching this file.
"""

from fastapi import FastAPI

from .routers import discover_routers


def create_app() -> FastAPI:
    app = FastAPI(
        title="ROE Exam Solver API",
        version="0.1.0",
        description=(
            "Endpoints for solving questions in the ROE exam "
            "(TDS course, IIT Madras BS in Data Science)."
        ),
    )

    for router, prefix, tags in discover_routers():
        app.include_router(router, prefix=prefix, tags=tags)

    @app.get("/health", tags=["meta"])
    def health() -> dict:
        return {"status": "ok"}

    @app.get("/", tags=["meta"])
    def index() -> dict:
        endpoints = []
        for path, operations in app.openapi()["paths"].items():
            if path in {"/", "/health"}:
                continue
            methods = sorted(operation for operation in operations if operation in {"get", "post", "put", "patch", "delete", "options", "head", "trace"})
            operation = operations.get(methods[0], {}) if methods else {}
            endpoints.append(
                {
                    "path": path,
                    "methods": methods,
                    "name": operation.get("operationId") or operation.get("summary"),
                }
            )

        return {
            "name": "ROE Exam Solver API",
            "status": "ok",
            "solver_endpoints": endpoints,
            "docs": "/docs",
        }

    return app


app = create_app()
