# Manufacturing Simulation Suite

Integration of **ERPNext** (ERP), **JaamSim** (3D Simulation), and **SimPROCESD** (Manufacturing Simulation) for end-to-end manufacturing planning and analysis.

## Applications

### ERPNext (Open-Source ERP)
- Full manufacturing ERP: BOMs, Work Orders, Job Cards, Inventory, Purchasing
- REST API for data extraction
- Running on Docker (port 8080)
- Custom cyberpunk dark theme included

### JaamSim (Discrete-Event Simulation)
- Drag-and-drop 3D simulation environment
- Visual scenario analysis for manufacturing systems
- Java-based, built from source
- Supports headless batch mode and Java API

### SimPROCESD (NIST Manufacturing Simulator)
- Python-based discrete-event simulation
- Models production lines, machines, buffers, maintenance
- Built-in degradation and condition monitoring
- Programmatic model construction from ERP data

## Integration Architecture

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

## Quick Start

### ERPNext
```bash
cd erpnext
docker compose -f docker-compose.yml up -d
# Access at http://localhost:8080
```

### JaamSim
```bash
cd jaamsim
# Build with Ant (requires JDK 21+)
ant jar
# Run
java -jar build/jars/JaamSim2026-05.jar
```

### SimPROCESD
```bash
cd simprocesd
pip install -e .
# Run example
python examples/SingleProcessor.py
```

## Directory Structure

```
manufacturing-simulation-suite/
├── erpnext/                 # ERP system + customizations
│   ├── docker-compose.yml   # Docker configuration
│   ├── cyberpunk-theme.css  # Custom dark theme
│   ├── demo_full.py         # Demo data generator
│   └── demo_fix.py          # Data fix scripts
├── jaamsim/                 # 3D simulation tool
│   ├── src/                 # Java source code
│   ├── jar/                 # Dependencies
│   └── build.xml            # Ant build file
├── simprocesd/              # NIST manufacturing simulator
│   ├── simprocesd/          # Python package
│   └── examples/            # Example simulations
└── README.md
```

## Integration Scenarios

1. **Production Capacity Validation** - Pull work orders from ERPNext, simulate in SimPROCESD, validate feasibility
2. **What-If Analysis** - Export ERP data, run scenarios in JaamSim, compare results
3. **Digital Twin Loop** - Continuous simulation feeding back optimized schedules to ERP
4. **Maintenance Optimization** - Simulate maintenance policies using SimPROCESD degradation models

## License

- ERPNext: GPL v3
- JaamSim: Apache 2.0
- SimPROCESD: NIST Open Source
