# Manufacturing Simulation Suite

Integration concept and collected codebases for **ERPNext** (ERP), **JaamSim** (discrete-event / 3D simulation), and **SimPROCESD** (manufacturing simulation) for manufacturing planning and analysis.

## Status

- **Status:** early / integration concept (repository snapshot)
- This repository currently contains the three component directories (`erpnext/`, `jaamsim/`, `simprocesd/`) plus top-level documentation.
- No top-level orchestration scripts are present in the repository root. The integration architecture described below is a concept documented by this repository; implementation details/TODOs are not specified here.

## Purpose / Integration Concept

The stated goal of this repository is to bring together:

- **ERPNext** for manufacturing ERP data and workflows (BOMs, work orders, inventory, etc.)
- **SimPROCESD** for programmatic, Python-based manufacturing/discrete-event simulation
- **JaamSim** for visual/discrete-event 3D simulation scenarios

The intended integration concept (as documented in this repo) is: read ERP data, feed simulation models, and collect/compare results for planning and analysis.

## Repository Contents

| Path | What it contains (factual) | Upstream/project notes |
|---|---|---|
| `erpnext/` | ERPNext codebase (Frappe/ERPNext app tree) plus repository-specific files such as `docker-compose.yml`, `cyberpunk-theme.css`, `demo_full.py`, `demo_fix.py`, and `nologin.py`. | ERPNext is a Frappe-based ERP project. See `erpnext/README.md` and `erpnext/license.txt`. |
| `jaamsim/` | JaamSim source/build files (`src/`, `build.xml`, `jar/` dependencies referenced by project docs, etc.). | JaamSim is a Java discrete-event simulation environment. See `jaamsim/README.md` and `jaamsim/LICENSE`. |
| `simprocesd/` | SimPROCESD Python package (`simprocesd/`), examples (`examples/`), and packaging metadata (`setup.py`, etc.). | SimPROCESD is a Python discrete-event simulation package from NIST. See `simprocesd/README.md` and `simprocesd/LICENSE.md`. |
| `docs/` | Repository-level documentation added for this suite (overview). |  |
| `README.md` | This file. |  |
| `.gitignore` | Local ignore patterns for common build/OS/IDE artifacts. |  |

## Integration Architecture (Concept)

```
┌─────────────────────────────────────────────────┐
│           ORCHESTRATION LAYER (Python)           │
│  Reads ERP → Feeds sims → Collects results      │
└────────┬──────────────┬──────────────┬──────────┘
         │              │              │
         ▼              ▼              ▼
┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│   ERPNext   │ │ SimPROCESD  │ │   JaamSim   │
│  REST API   │ │ Python API  │ │ Java API    │
│ BOMs, WOs,  │ │ Auto-build  │ │ Visual 3D   │
│ Inventory   │ │ models      │ │ scenarios   │
└─────────────┘ └─────────────┘ └─────────────┘
```

*Note:* The diagram above reflects the integration concept described by this repository. A concrete orchestration layer is not included in this repository snapshot.

## Requirements

Requirements depend on which component you use. The repository does not define a single unified runtime/environment; use the component documentation for authoritative details.

- **ERPNext:** Docker/Docker Compose setup is referenced by included files (`erpnext/docker-compose.yml`). ERPNext itself is a Frappe-based application; see `erpnext/README.md` for full setup options.
- **JaamSim:** Java-based project built with Ant (`jaamsim/build.xml`). The component README notes building with Ant and running the produced JAR; JDK version requirements should be confirmed from `jaamsim/README.md` / build configuration (README mentions JDK 21+).
- **SimPROCESD:** Python package (`simprocesd/setup.py`, package under `simprocesd/simprocesd/`). The component README notes Python 3 (≥ 3.7) and dependencies such as numpy/matplotlib; install details should be confirmed from `simprocesd/README.md`.
- **OS/tools (TBD / environment-specific):** Git, Docker, Java JDK + Ant, Python/pip as applicable.

## How to Use / Quick Start

The commands below are the basic entry points reflected by the repository contents. They may require environment-specific setup; consult each component's own README for details.

### ERPNext

```bash
cd erpnext
docker compose -f docker-compose.yml up -d
# Access at http://localhost:8080 (see ERPNext/Frappe Docker docs for credentials/setup details)
```

### JaamSim

```bash
cd jaamsim
# Build with Ant (requires JDK 21+ per this repo's README note)
ant jar
# Run (JAR name may vary by build/version)
java -jar build/jars/JaamSim2026-05.jar
```

### SimPROCESD

```bash
cd simprocesd
pip install -e .
# Run example
python examples/SingleProcessor.py
```

### Integration workflow

TBD / not implemented in this repository. The intended flow is described in the concept and scenarios below; any glue code, data mappings, or API adapters would need to be added.

## Integration Scenarios (Concept)

1. **Production Capacity Validation** - Pull work orders from ERPNext, simulate in SimPROCESD, validate feasibility.
2. **What-If Analysis** - Export ERP data, run scenarios in JaamSim, compare results.
3. **Digital Twin Loop** - Continuous simulation feeding back optimized schedules to ERP.
4. **Maintenance Optimization** - Simulate maintenance policies using SimPROCESD degradation models.

## Provenance / Notes

- This repository appears to combine copies/snapshots of upstream project codebases (ERPNext, JaamSim, SimPROCESD) together with a top-level integration-oriented README and a few ERPNext-side files.
- The exact upstream revision/source for each bundled directory is **not recorded** in this repository metadata (beyond the component contents themselves). Treat component directories as the source of truth for their included code and license notices.
- The ERPNext directory also contains repository-specific files visible at `erpnext/docker-compose.yml`, `erpnext/cyberpunk-theme.css`, `erpnext/demo_full.py`, `erpnext/demo_fix.py`, and `erpnext/nologin.py`; review them before use.

## License

- **Top-level LICENSE file:** Apache-2.0 (`LICENSE`) is included at the repository root as requested for this repository. It may not represent the license of bundled upstream component code.
- **ERPNext (`erpnext/`):** GPL-3.0 license text included (`erpnext/license.txt`); see ERPNext project for full licensing details.
- **JaamSim (`jaamsim/`):** Apache-2.0 (`jaamsim/LICENSE`).
- **SimPROCESD (`simprocesd/`):** NIST software license/public-domain notice as included (`simprocesd/LICENSE.md`).

When using or redistributing this repository, comply with the applicable license(s) for the specific components/files you use.
