# Installation

A reproducible environment, where `hermeneia` runs deterministically, is set up by the steps below. This page covers the setup of the environment and of the package only, and the workflow of the commands is described in [Usage](usage.md).

## Prerequisites

- Python `3.12` or later
- `conda` (recommended for this repository)

## Recommended Setup (From Source)

Run these steps in order:

1. Clone the repository.

   ```sh
   git clone https://github.com/esther-poniatowski/hermeneia.git
   cd hermeneia
   ```

2. Create and activate the project environment.

   ```sh
   conda env create -f environment.yml
   conda activate hermeneia
   ```

3. Install hermeneia in editable mode.

   ```sh
   pip install -e .
   ```

4. Verify that the CLI is available.

   ```sh
   hermeneia info
   ```

## Optional: Semantic Extras

Install optional embedding dependencies when embedding-backed heuristics are required:

```sh
pip install -e ".[semantic]"
```

## Notes

- The version of the spaCy model is pinned in the environment, so that the tests behave deterministically.
- Without installation of the package, the commands can still be run from the root of the repository as `PYTHONPATH=src python -m hermeneia`.

After setup, continue with [Usage](usage.md). Then use [Configuration](configuration.md) to tune policy defaults and overrides.
