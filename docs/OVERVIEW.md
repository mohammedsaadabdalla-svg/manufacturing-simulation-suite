# Overview

This document describes the top-level component folders in this repository based on their actual contents.

## Repository layout (top level)

- `erpnext/` — ERPNext codebase (large directory; ~5,600 files in this snapshot)
- `jaamsim/` — JaamSim codebase (~1,200 files in this snapshot)
- `simprocesd/` — SimPROCESD codebase (~80 files in this snapshot)
- `README.md` — repository-level description / integration concept
- `.gitignore` — ignore patterns
- `LICENSE` — Apache-2.0 license file added at repository root (see license notes below / in README)
- `docs/` — repository-level documentation

No top-level orchestration/application code was observed in the repository root at the time of this tidy.

## `erpnext/`

**What it is (based on contents):** A full ERPNext application tree (Frappe/ERPNext project structure), including `erpnext/` Python package subdirectories, assets, tests/configuration files, and project metadata.

**Notable files/folders observed (examples):**
- `README.md`, `license.txt` (GPL-3.0 text), `pyproject.toml`, `package.json`
- `docker-compose.yml` (Docker Compose configuration present in this directory)
- `cyberpunk-theme.css` (custom theme file present in this directory)
- `demo_full.py`, `demo_fix.py`, `nologin.py` (Python scripts present in this directory)
- Standard project/config files such as `.github`-related configs, lint/test config, `erpnext/` package directory, etc.

**Notes:** This directory appears to contain an ERPNext codebase snapshot/copy plus a few repository-specific files. The exact upstream provenance/revision is not recorded in repository metadata.

## `jaamsim/`

**What it is (based on contents):** JaamSim source/build project.

**Notable files/folders observed:**
- `README.md`, `LICENSE` (Apache-2.0)
- `build.xml` (Ant build)
- `src/main/` and `src/test/` (Java source/test trees)
- `jar/` (dependency jars referenced by project; present in repository)
- `make/` (build-related files)

**Notes:** The component README describes JaamSim as a Java discrete-event simulation environment with GUI/3D capabilities. Build/run instructions should be taken from `jaamsim/README.md`.

## `simprocesd/`

**What it is (based on contents):** SimPROCESD Python package/source with examples.

**Notable files/folders observed:**
- `README.md`, `LICENSE.md` (NIST license/public-domain notice as included)
- `setup.py`, `CODEMETA.yaml`, `CODEOWNERS`
- `simprocesd/` (Python package: `model/`, `utils/`, `tests/`, `__init__.py`)
- `examples/` (example scripts such as `SingleProcessor.py`, `MaintenanceOptimization.py`, etc.)

**Notes:** The component README describes SimPROCESD as a discrete-event simulation package for manufacturing systems (Python, NumPy/Matplotlib dependencies). Usage/install details should be taken from `simprocesd/README.md`.

## Cross-component integration

The top-level `README.md` describes an intended integration concept (ERPNext data feeding simulations in SimPROCESD/JaamSim). This repository snapshot does not include a top-level integration/orchestration implementation; integration would need to be implemented separately.
