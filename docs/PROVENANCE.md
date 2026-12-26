# Provenance

This document records the provenance that can be established from the contents of this repository snapshot. It is intentionally factual.

## Repository nature

- This repository is a **monolithic collected snapshot**: multiple upstream codebases are bundled into one repository for a manufacturing-simulation integration concept.
- There is **no top-level orchestration implementation** in the repository root in this snapshot (top-level contents are the component directories plus repository documentation/files such as `README.md`, `LICENSE`, `.gitignore`, and `docs/`).
- The **exact upstream revision, commit hash, tag, or export date for each bundled directory is not recorded** in this repository's metadata.

## Bundled components

### ERPNext (`erpnext/`)

- **Observed identity:** ERPNext (Frappe/ERPNext application tree). `erpnext/pyproject.toml` declares project name `erpnext` and author "Frappe Technologies Pvt Ltd".
- **Local README:** `erpnext/README.md` (ERPNext project README; describes ERPNext and links to Frappe/ERPNext resources).
- **Local license/notice:** `erpnext/license.txt` contains GPL-3.0 license text (`GNU GENERAL PUBLIC LICENSE`, Version 3).
- **Notable repository-local files observed in this directory:** `docker-compose.yml`, `cyberpunk-theme.css`, `demo_full.py`, `demo_fix.py`, `nologin.py` (present alongside the ERPNext source tree).
- **Upstream revision recorded in this repo:** not recorded.

### JaamSim (`jaamsim/`)

- **Observed identity:** JaamSim discrete-event simulation environment (Java/Ant project). `jaamsim/README.md` describes JaamSim and points to http://jaamsim.com.
- **Local README:** `jaamsim/README.md`.
- **Local license/notice:** `jaamsim/LICENSE` contains Apache License 2.0 text.
- **Build/source indicators observed:** `build.xml`, `src/main/`, `src/test/`, `jar/`, `make/`.
- **Upstream revision recorded in this repo:** not recorded.

### SimPROCESD (`simprocesd/`)

- **Observed identity:** SimPROCESD (Simulated-Production Resource for Operations & Conditions Evaluations to Support Decision-making), a Python discrete-event simulation package. `simprocesd/setup.py` declares name `simprocesd`, version `0.3.0`, and source URL `https://github.com/usnistgov/simprocesd`.
- **Local README:** `simprocesd/README.md` (includes NIST project/contact information and DOI reference as included in the snapshot).
- **Local license/notice:** `simprocesd/LICENSE.md` contains the NIST Software Licensing Statement / public-domain notice as included.
- **Package/source indicators observed:** `setup.py`, `simprocesd/` package directory, `examples/`, `CODEMETA.yaml`, `CODEOWNERS`.
- **Upstream revision recorded in this repo:** not recorded.

## Repository-level files

- **`README.md`:** repository-level overview describing the integration concept and snapshot nature.
- **`LICENSE`:** Apache License 2.0 text at repository root. This file is present at the root but does **not** by itself establish the license for all bundled upstream code; component license/notice files apply to their respective components.
- **`docs/OVERVIEW.md`:** factual overview of top-level component layout.
- **`docs/PROVENANCE.md`:** this file.

## Licensing summary (convenience only)

| Scope | Local file | Observed notice |
|---|---|---|
| Repository root | `LICENSE` | Apache-2.0 text |
| `erpnext/` | `erpnext/license.txt` | GPL-3.0 text |
| `jaamsim/` | `jaamsim/LICENSE` | Apache-2.0 |
| `simprocesd/` | `simprocesd/LICENSE.md` | NIST software licensing statement / public-domain notice (as included) |

When using or redistributing this repository, comply with the applicable license(s) for the specific components/files you use. The component-local license/notice files are the relevant references for bundled upstream code.
