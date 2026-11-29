"""Router auto-discovery for solver endpoints."""

from __future__ import annotations

import importlib
import pkgutil
from pathlib import Path

from fastapi import APIRouter


def discover_routers() -> list[tuple[APIRouter, str, list[str]]]:
    """Import every module in this package and collect its ``router``.

    Each solver module must expose an ``APIRouter`` instance named
    ``router``.  It may optionally set ``PREFIX`` (defaults to
    ``/solve/<module name>``) and ``TAGS`` (defaults to ``[<module
    name>]``).  Underscore-prefixed modules are ignored.
    """

    package_dir = Path(__file__).resolve().parent
    discovered: list[tuple[APIRouter, str, list[str]]] = []

    for module_info in pkgutil.iter_modules([str(package_dir)]):
        if module_info.name.startswith("_"):
            continue

        module = importlib.import_module(f"{__name__}.{module_info.name}")
        router = getattr(module, "router", None)
        if not isinstance(router, APIRouter):
            continue

        prefix = getattr(module, "PREFIX", f"/solve/{module_info.name}")
        tags = getattr(module, "TAGS", [module_info.name])
        discovered.append((router, prefix, tags))

    return discovered
