# SimPROCESD Project Analysis

## Overview

SimPROCESD is a Python-based discrete-event simulation framework for manufacturing systems, developed by NIST. It provides a simple API for modeling production lines, buffers, quality control, maintenance, and resource management.

- **Language**: Python 3.7+
- **Dependencies**: numpy, matplotlib, dill
- **License**: NIST
- **Version**: 0.3.0

---

## Project Structure

```
simprocesd-master/
├── simprocesd/
│   ├── model/
│   │   ├── simulation.py           # Event, Environment, EventType
│   │   ├── system.py               # System (top-level controller)
│   │   ├── resource_manager.py     # ResourceManager
│   │   └── factory_floor/
│   │       ├── asset.py            # Asset (base class)
│   │       ├── part.py             # Part, PartGenerator
│   │       ├── batch.py            # Batch
│   │       ├── part_flow_controller.py  # PartFlowController (base device)
│   │       ├── part_handler.py     # PartHandler (holds Part)
│   │       ├── source.py           # Source (entity generator)
│   │       ├── part_processor.py   # PartProcessor (machine)
│   │       ├── buffer.py           # Buffer (storage)
│   │       ├── sink.py             # Sink (end of line)
│   │       ├── decision_gate.py    # DecisionGate (routing)
│   │       ├── maintainer.py       # Maintainer, Maintainable
│   │       ├── action_scheduler.py # ActionScheduler (timed states)
│   │       ├── group.py            # Group, GroupPath (reentrant flow)
│   │       └── part_batcher.py     # PartBatcher
│   ├── sensors/
│   │   ├── sensor.py               # Probe, Sensor, PeriodicSensor
│   │   └── part_sensor.py          # OutputPartSensor
│   ├── cms/
│   │   └── cms.py                  # Cms (condition monitoring)
│   └── utils/
│       ├── utils.py                # Assert, save/load, CSV
│       ├── math_utils.py           # geometric_distribution_sample
│       └── simulation_info_utils.py # Plotting, printing
├── examples/                       # 22 example scripts
└── setup.py
```

---

## Core Simulation Engine

**File**: `simprocesd/model/simulation.py`

### Event (line 40)
- Fields: `time`, `asset_id`, `action`, `event_type`, `message`, `status`, `random_weight`
- Priority order: `(time ASC, event_type DESC, random_weight ASC, asset_id ASC)`
- Lower event_type value = higher priority

### EventType (line 11)
```python
TERMINATE < OTHER_LOW_PRIORITY < START_WORK < SENSOR < FAIL
< RELEASE_RESERVED_RESOURCES < PASS_PART < FINISH_PROCESSING
< RESTORE < FINISH_WORK < OTHER_HIGH_PRIORITY
```

### Environment (line 111)
- **`now`**: Current simulation time
- **`run(duration)`**: Main loop — pops events, advances time, executes
- **`schedule_event(time, asset_id, action, event_type, msg)`**: Schedule future event
- **`cancel_matching_events(asset_id)`**: Cancel events for an asset
- **`pause/unpause_matching_events(asset_id)`**: Pause/resume events

### Simulation Loop
```
1. Schedule TERMINATE event at now + duration
2. While events exist and not terminated:
   a. Pop first event (highest priority)
   b. Set _now = event.time
   c. Execute event.action()
```

Time **jumps** directly between events — classic discrete-event simulation.

---

## Key Flow Classes

### System
**File**: `simprocesd/model/system.py`

| Method | Description |
|---|---|
| `System()` | Create system, set as active singleton |
| `system.simulate(duration)` | Run simulation |
| `system.find_assets(name, id_, type_)` | Search assets |
| `system.get_net_value_of_assets()` | Sum asset values |
| `system.simulation_data` | Access recorded data |
| `System.simulate_multiple_times(sim, n, procs)` | Parallel multi-run |

### Source (Entity Generator)
**File**: `simprocesd/model/factory_floor/source.py`

| Parameter | Description |
|---|---|
| `name` | Source name |
| `part_generator` | PartGenerator for creating Parts |
| `cycle_time` | Time between parts |
| `starting_parts` | Total parts to produce (default: inf) |

| Property | Description |
|---|---|
| `remaining_parts` | Parts left to produce |
| `produced_parts` | Count produced |
| `cost_of_produced_parts` | Total cost |

### PartProcessor (Machine)
**File**: `simprocesd/model/factory_floor/part_processor.py`

| Parameter | Description |
|---|---|
| `name` | Processor name |
| `upstream` | Upstream device(s) |
| `cycle_time` | Processing duration |
| `value` | Value added per part |
| `resources_for_processing` | Required resources dict |

| Method | Description |
|---|---|
| `schedule_failure(time, msg)` | Schedule failure event |
| `shutdown()` | Pause operation |
| `restore_functionality()` | Resume operation |
| `uptime` | Total operational time |
| `utilization_time` | Total processing time |

**Callbacks**:
- `add_finish_processing_callback(cb)` — after processing: `cb(part_processor, part)`
- `add_shutdown_callback(cb)` — on shutdown: `cb(machine, is_failure, lost_part)`
- `add_restored_callback(cb)` — on restore: `cb(machine)`

### Buffer (Storage)
**File**: `simprocesd/model/factory_floor/buffer.py`

| Parameter | Description |
|---|---|
| `name` | Buffer name |
| `upstream` | Upstream device(s) |
| `minimum_delay` | Min time a Part stays |
| `capacity` | Max storage (default: inf) |

| Property | Description |
|---|---|
| `level()` | Current part count |
| `stored_parts` | List of stored Parts |
| `capacity` | Max capacity |

### Sink (End of Line)
**File**: `simprocesd/model/factory_floor/sink.py`

| Parameter | Description |
|---|---|
| `name` | Sink name |
| `upstream` | Upstream device(s) |
| `cycle_time` | Time to process |
| `collect_parts` | Store Parts in memory |

| Property | Description |
|---|---|
| `received_parts_count` | Total received |
| `value_of_received_parts` | Total value |
| `collected_parts` | List of Parts (if collect_parts=True) |

### DecisionGate (Routing/Filtering)
**File**: `simprocesd/model/factory_floor/decision_gate.py`

| Parameter | Description |
|---|---|
| `name` | Gate name |
| `upstream` | Upstream device(s) |
| `decider_override` | Function: `decider(gate, part) -> bool` |

Routes Parts based on decision function. If False, Part is rejected (stays upstream).

### Maintainer (Maintenance)
**File**: `simprocesd/model/factory_floor/maintainer.py`

| Parameter | Description |
|---|---|
| `name` | Maintainer name |
| `capacity` | Max concurrent work orders |

| Method | Description |
|---|---|
| `create_work_order(target, tag, info)` | Queue work order |
| `try_working_requests()` | Process queue |
| `total_capacity` / `available_capacity` | Capacity info |

**Maintainable Interface**:
- `get_work_order_duration(tag)` — duration of work
- `get_work_order_capacity(tag)` — capacity needed
- `get_work_order_cost(tag)` — cost to maintainer
- `start_work(tag)` / `end_work(tag)` — lifecycle hooks

### ActionScheduler (Timed States)
**File**: `simprocesd/model/factory_floor/action_scheduler.py`

| Parameter | Description |
|---|---|
| `schedule` | List of `(duration, state)` tuples |
| `is_cyclical` | Repeat schedule |

| Method | Description |
|---|---|
| `register_object(obj, override_action)` | Register for actions |
| `unregister_object(obj)` | Unregister |
| `current_state` | Active state |

### ResourceManager (Resources)
**File**: `simprocesd/model/resource_manager.py`

| Method | Description |
|---|---|
| `add_resources(name, amount)` | Add/reduce capacity |
| `reserve_resources(request)` | Reserve resources |
| `reserve_resources_with_callback(req, cb)` | Async reservation |
| `get_resource_usage(name)` | Current usage |
| `get_resource_capacity(name)` | Total capacity |

### Group (Reentrant Flow)
**File**: `simprocesd/model/factory_floor/group.py`

Enables reentrant flow — same physical device used in multiple process steps.

| Method | Description |
|---|---|
| `Group(group_name, devices)` | Create group |
| `get_new_group_path(name, upstream)` | Create GroupPath for routing |

---

## Entity Flow Model

Push-based via `upstream`/`downstream` links:

1. **Source** generates Part, calls `_schedule_pass_part_downstream()`
2. **PartHandler._pass_part_downstream()** iterates sorted downstreams, calls `dwn.give_part(part)`
3. **PartFlowController.give_part(part)** recursively passes Part through to downstreams
4. **PartHandler.give_part(part)** accepts if not holding Part and is operational
5. **Buffer** stores Parts, respects capacity and minimum_delay
6. **Sink** destroys Parts, increments count
7. **DecisionGate** calls decider function, rejects if False

**Notification chain**: When Part passes, `notify_upstream_of_available_space()` propagates upstream, triggering cascading pass attempts.

---

## Sensors and CMS

### Probe
- `Probe(get_data, target)` — generic measurement
- `AttributeProbe(attribute_name, target)` — reads attribute

### Sensor
- `Sensor(probes, name)` — collects data from probes
- `PeriodicSensor(interval, probes)` — periodic measurements
- `OutputPartSensor(pp, probes)` — measures Parts after processing

### Cms (Condition Monitoring System)
- `Cms(maintainer)` — links to Maintainer
- `add_sensor(sensor)` — registers Sensor
- `on_sense(sensor, time, data)` — override for measurement handling

---

## Callbacks Summary

| Callback | Signature | When |
|---|---|---|
| `finish_processing` | `cb(part_processor, part)` | After processing |
| `shutdown` | `cb(machine, is_failure, lost_part)` | On shutdown |
| `restored` | `cb(machine)` | On restore |
| `receive_part` | `cb(part_handler, part)` | When Part received |
| `on_degrade` | `cb(this_machine)` | On damage increment |
| `on_sense` | `cb(sensor, time, sense_data)` | On measurement |

---

## Utilities

**File**: `simprocesd/utils/`

| Function | Description |
|---|---|
| `geometric_distribution_sample(prob, target)` | Geometric random |
| `print_produced_parts_and_average_quality(sys, machines)` | Print summary |
| `plot_throughput(sys, machines)` | Throughput graph |
| `plot_damage(sys, machines)` | Damage graph |
| `plot_value(assets)` | Value graph |
| `plot_resources(sys, resources)` | Resource usage graph |
| `plot_buffer_levels(sys, buffers)` | Buffer level graph |
| `save_object(obj, path)` | Serialize & save |
| `load_object(path)` | Load serialized object |

---

## All 22 Examples

| # | File | Model | Duration | Expected Output |
|---|---|---|---|---|
| 1 | SingleProcessor.py | Source → Processor → Sink | 100 | 99 parts |
| 2 | BufferExample.py | Source → Proc → Buffer(5) → Proc → Sink | 10080 min | 10079 parts |
| 3 | VariousFlows.py | Source → M1 → [M2,M5] → M3 → Gates → [M4,M6] → Sink | 1000 | Complex routing |
| 4 | PartQuality.py | Source → M1 → Buffer(10) → [M2,M3] → Sink | 1440 min | 1438 parts, quality stats |
| 5 | FilterParts.py | Source → M1 → Gates → Fixer → Sink | 1000 | ~1000 parts, quality filtering |
| 6 | ParallelStations.py | Source → [M1,M2] → [M3,M4,M5] → [M6,M7] → Sink | 10080 min | 10074 parts |
| 7 | ReentrantFlow.py | Source → Group(M1) → M2 → Group(M1) → Sink | 1000 | 249 parts |
| 8 | BatchProcessing.py | Source → [Unbatch/Rebatch, Batch Process] → Sink | 10080 min | 10075 parts |
| 9 | SingleMachineWithFaults.py | Source → MachineWithFaults → Sink | 10080 min | ~4000 parts |
| 10 | machine_with_faults.py | Helper class: MachineWithFaults, CmsEmulator | — | Library |
| 11 | machine_with_damage.py | Helper class: MachineWithDamage | — | Library |
| 12 | ConditionBasedMaintenance.py | Source → M1(Damage) → Buffer → M2(Damage) → Sink | 10080 min | ~4400 parts |
| 13 | SharedResources.py | Source → [M1,M2] → Buffer → [M3,M4] → Sink | 10080 min | 6046 parts |
| 14 | SharedResourcesComplex.py | Two lines sharing M2, schedules, quality routing | 10080 min | Complex |
| 15 | MaintenanceOptimization.py | 5 parallel machines, threshold optimization | 5040 min × 10 | Optimization data |
| 16 | SimulateMultipleTimes.py | Source → M1 → Sink (10 iterations) | 100 × 10 | Statistics |
| 17 | DataExploration.py | Source → Buffer → [M1-M5] → Sink + sensors | 10080 min | Plots, analysis |
| 18 | SaveSimulationToFile.py | Source → Processor → Sink (serialization test) | 100 | Serialized System |
| 19 | OperatingSchedule.py | Source → M1 → Sink, with schedule (8h/day) | 720 h | 720 parts |
| 20 | ExtendingPartObject.py | Custom Part with weight attribute | 1440 min | 1439 parts |
| 21 | MachineFaultDetection.py | Multi-stage with damage, quality analysis | 2000 | Machine impact data |
| 22 | PaperMillCmsEvaluation.py | Paper mill CMS evaluation | 5.21M s | ~750K parts |

---

## Key Differences from JaamSim

| Aspect | SimPROCESD | JaamSim |
|---|---|---|
| Language | Python | Java |
| Queue | Built into PartHandler | Separate Queue object |
| Routing | DecisionGate (Python callback) | Branch (expression) |
| Attributes | Python callbacks on part.quality | Assign objects with expressions |
| Resources | ResourceManager.add_resources() | ResourcePool + ResourceUnit |
| Faults | Custom MachineWithFaults class | DowntimeEntity |
| Schedules | ActionScheduler | EventSchedule |
| Flow model | Push with notification chain | Push via NextComponent links |

---

*Generated: 2026-09-17*
