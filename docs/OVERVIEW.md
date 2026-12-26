# Overview

This repository is a **monolithic collected snapshot** of three separate codebases bundled together for a manufacturing-simulation integration concept. This document describes the top-level layout based on observed contents.

For license/upstream provenance details, see [`PROVENANCE.md`](PROVENANCE.md).

## Top-level layout

| Path | Description (observed) |
|---|---|
| `erpnext/` | ERPNext codebase (large directory; ~5,600 files in this snapshot) |
| `jaamsim/` | JaamSim codebase (~1,200 files in this snapshot) |
| `simprocesd/` | SimPROCESD codebase (~80 files in this snapshot) |
| `docs/` | Repository-level documentation (`OVERVIEW.md`, `PROVENANCE.md`) |
| `README.md` | Repository-level description / integration concept |
| `LICENSE` | Apache-2.0 license text present at repository root (see provenance/license notes) |
| `.gitignore` | Ignore patterns for common build/OS/IDE artifacts |

No top-level orchestration/application code was observed in the repository root at the time of this tidy.

## `erpnext/`

**What it is (based on contents):** A full ERPNext application tree (Frappe/ERPNext project structure), including the `erpnext/` Python package, assets, tests/configuration files, and project metadata.

**Notable files/folders observed (examples):**
- `README.md`, `license.txt` (GPL-3.0 text), `pyproject.toml`, `package.json`
- `docker-compose.yml` (Docker Compose configuration present in this directory)
- `cyberpunk-theme.css` (custom theme file present in this directory)
- `demo_full.py`, `demo_fix.py`, `nologin.py` (Python scripts present in this directory)
- Standard project/config files (e.g. `.pre-commit-config.yaml`, lint/test config, `erpnext/` package directory)

**Notes:** This directory appears to contain an ERPNext codebase snapshot/copy plus a few repository-specific files. The exact upstream provenance/revision is not recorded in repository metadata.

## `jaamsim/`

**What it is (based on contents):** JaamSim source/build project.

**Notable files/folders observed:**
- `README.md`, `LICENSE` (Apache-2.0)
- `build.xml` (Ant build)
- `src/main/` and `src/test/` (Java source/test trees)
- `jar/` (dependency jars present in repository)
- `make/` (build-related files)

**Notes:** The component README describes JaamSim as a Java discrete-event simulation environment with GUI/3D capabilities. Build/run instructions should be taken from `jaamsim/README.md`.

## `simprocesd/`

**What it is (based on contents):** SimPROCESD Python package/source with examples.

**Notable files/folders observed:**
- `README.md`, `LICENSE.md` (NIST license/public-domain notice as included)
- `setup.py`, `CODEMETA.yaml`, `CODEOWNERS`
- `simprocesd/` (Python package: `model/`, `utils/`, `tests/`, `__init__.py`)
- `examples/` (example scripts such as `SingleProcessor.py`, `MaintenanceOptimization.py`, etc.)

**Notes:** The component README describes SimPROCESD as a discrete-event simulation package for manufacturing systems (Python, NumPy/Matplotlib dependencies). `setup.py` identifies the package as `simprocesd` 0.3.0 with source URL https://github.com/usnistgov/simprocesd. Usage/install details should be taken from `simprocesd/README.md`.

## Cross-component integration

The top-level [`README.md`](../README.md) describes an intended integration concept (ERPNext data feeding simulations in SimPROCESD/JaamSim). This repository snapshot does not include a top-level integration/orchestration implementation; integration would need to be implemented separately.
