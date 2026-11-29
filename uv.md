# Python with uv

This project uses a [uv](https://docs.astral.sh/uv/)-managed virtual environment at `.venv/`
(Python 3.12, created with `uv venv --python 3.12`). `.venv/` is already git-ignored.

uv does not need the venv to be "activated" — commands run from this directory pick up `.venv`
automatically.

## Everyday usage

```bash
# Run any Python command or script in the venv
uv run python script.py
uv run python -c "import sys; print(sys.executable)"

# Install / remove packages into .venv (no activation needed)
uv pip install requests pandas
uv pip uninstall requests

# Inspect what is installed
uv pip list
uv pip freeze          # pinned requirements-style output
```

## If you prefer classic activation

```bash
source .venv/bin/activate     # bash/zsh
.venv/bin/activate.fish       # fish
.venv\Scripts\activate        # Windows
deactivate                    # leave it
```

After activation, plain `python` / `pip` point at the venv.

## Optional: make it a proper uv project

`uv add` / `uv sync` need a `pyproject.toml`, which this directory does not have yet.
If you want lockfile-based dependency management:

```bash
uv init --bare                # creates pyproject.toml only
uv add requests               # adds to pyproject.toml + uv.lock, installs into .venv
uv sync                       # restore the exact locked environment later
```

## Rebuilding the environment

```bash
rm -rf .venv
uv venv --python 3.12
# then reinstall dependencies (or `uv sync` if you have a pyproject.toml)
```

Check the uv version with `uv --version`; upgrade with `uv self update`.
