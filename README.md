# Manufacturing Simulation Suite

**This repository is a monolithic collected snapshot** of three separate codebases bundled together for a manufacturing-simulation integration concept:

- **ERPNext** (`erpnext/`) — ERP / manufacturing workflows
- **JaamSim** (`jaamsim/`) — discrete-event / 3D simulation
- **SimPROCESD** (`simprocesd/`) — Python manufacturing/discrete-event simulation

It is **not** a single unified application. There is **no top-level orchestration implementation in the repository root** at this time; the integration layer described here is a concept only.

## Status

- **Status:** early / integration concept (repository snapshot)
- **Contents:** the three component directories above plus top-level documentation.
- **Top-level orchestration:** none currently present in the root (no root build system or integration runner was observed).

## Purpose / integration concept

The stated goal of this repository is to bring together:

- **ERPNext** for manufacturing ERP data and workflows (BOMs, work orders, inventory, etc.)
- **SimPROCESD** for programmatic, Python-based manufacturing/discrete-event simulation
- **JaamSim** for visual/discrete-event 3D simulation scenarios

The intended integration concept (as documented in this repo) is: read ERP data, feed simulation models, and collect/compare results for planning and analysis. Any glue code, data mappings, or API adapters would need to be added.

## Repository organization

| Path | What it is (observed) | Local docs / license |
|---|---|---|
| `erpnext/` | ERPNext codebase (Frappe/ERPNext app tree). Includes project files such as `docker-compose.yml`, `cyberpunk-theme.css`, `demo_full.py`, `demo_fix.py`, and `nologin.py`. | `erpnext/README.md`, `erpnext/license.txt` (GPL-3.0) |
| `jaamsim/` | JaamSim source/build project (`src/`, `build.xml`, `jar/`, `make/`, etc.). | `jaamsim/README.md`, `jaamsim/LICENSE` (Apache-2.0) |
| `simprocesd/` | SimPROCESD Python package (`simprocesd/`), examples (`examples/`), and packaging metadata (`setup.py`, etc.). | `simprocesd/README.md`, `simprocesd/LICENSE.md` (NIST notice) |
| `docs/` | Repository-level documentation for this snapshot. | `docs/OVERVIEW.md`, `docs/PROVENANCE.md` |
| `README.md` | This file (repository-level overview). | — |
| `LICENSE` | Apache-2.0 license file present at the repository root (see Provenance / License notes). | — |
| `.gitignore` | Local ignore patterns for common build/OS/IDE artifacts. | — |

For per-component details, see [`docs/OVERVIEW.md`](docs/OVERVIEW.md).

## Integration architecture (concept)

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

*Note:* The diagram above reflects the integration concept described by this repository. A concrete orchestration layer is **not included** in this repository snapshot.

## Requirements

Requirements depend on which component you use. This repository does not define a single unified runtime/environment; use the component documentation for authoritative details.

- **ERPNext:** Docker/Docker Compose setup is referenced by included files (`erpnext/docker-compose.yml`). ERPNext itself is a Frappe-based application; see `erpnext/README.md` for full setup options.
- **JaamSim:** Java-based project built with Ant (`jaamsim/build.xml`). The component README notes building with Ant and a JDK (the bundled README mentions JDK 21+); confirm from `jaamsim/README.md` / build configuration.
- **SimPROCESD:** Python package (`simprocesd/setup.py`, package under `simprocesd/simprocesd/`). The component README notes Python 3 (≥ 3.7) and dependencies such as numpy/matplotlib; see `simprocesd/README.md`.
- **Common tools (environment-specific):** Git, Docker, Java JDK + Ant, Python/pip as applicable.

## Quick start (per component)

The commands below are basic entry points reflected by the repository contents. They may require environment-specific setup; consult each component's own README for details.

### ERPNext

```bash
cd erpnext
docker compose -f docker-compose.yml up -d
# Access at http://localhost:8080 (see ERPNext/Frappe Docker docs for credentials/setup details)
```

### JaamSim

```bash
cd jaamsim
# Build with Ant (see jaamsim/README.md for JDK/build details)
ant jar
# Run (JAR name may vary by build/version)
java -jar build/jars/JaamSim2026-05.jar
```

### SimPROCESD

```bash
cd simprocesd
pip install -e .
# Run an example
python examples/SingleProcessor.py
```

### Integration workflow

**TBD / not implemented in this repository.** The intended flow is described by the concept and scenarios below; integration code would need to be created.

## Integration scenarios (concept)

1. **Production Capacity Validation** — Pull work orders from ERPNext, simulate in SimPROCESD, validate feasibility.
2. **What-If Analysis** — Export ERP data, run scenarios in JaamSim, compare results.
3. **Digital Twin Loop** — Continuous simulation feeding back optimized schedules to ERP.
4. **Maintenance Optimization** — Simulate maintenance policies using SimPROCESD degradation models.

## Provenance

This repository is a **collected snapshot**: it bundles copies of upstream component codebases together with top-level integration-oriented documentation. The **exact upstream revision/source for each bundled directory is not recorded** in this repository's metadata.

| Component | Upstream project (as identified by local files) | Local license/notice file | Observed license |
|---|---|---|---|
| `erpnext/` | ERPNext (Frappe ERP) — see `erpnext/README.md` | `erpnext/license.txt` | GPL-3.0 license text |
| `jaamsim/` | JaamSim discrete-event simulation — see `jaamsim/README.md` | `jaamsim/LICENSE` | Apache-2.0 |
| `simprocesd/` | SimPROCESD (NIST) — see `simprocesd/README.md` | `simprocesd/LICENSE.md` | NIST software licensing statement / public-domain notice (as included) |

Additional notes:
- The `erpnext/` directory also contains repository-specific files visible in this snapshot (for example `docker-compose.yml`, `cyberpunk-theme.css`, `demo_full.py`, `demo_fix.py`, `nologin.py`); review them before use.
- Component directories contain their own READMEs, licenses/notices, and source trees; treat those as the source of truth for component details.
- See [`docs/PROVENANCE.md`](docs/PROVENANCE.md) for the full provenance record.

## License

- **Top-level `LICENSE`:** Apache-2.0 text is included at the repository root. It may **not** represent the license of bundled upstream component code.
- **ERPNext (`erpnext/`):** GPL-3.0 (`erpnext/license.txt`).
- **JaamSim (`jaamsim/`):** Apache-2.0 (`jaamsim/LICENSE`).
- **SimPROCESD (`simprocesd/`):** NIST software license/public-domain notice as included (`simprocesd/LICENSE.md`).

When using or redistributing this repository, comply with the applicable license(s) for the specific components/files you use.
