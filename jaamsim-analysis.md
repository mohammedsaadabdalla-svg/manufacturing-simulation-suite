# JaamSim Project Analysis

## Overview

JaamSim is a discrete-event simulation engine written in Java with a Swing/OpenGL 3D GUI. It's designed for manufacturing, logistics, and process flow modeling.

- **Language**: Java 8 baseline + Java 25 multi-release
- **Build**: Apache Ant
- **License**: Apache 2.0
- **Main JAR**: `build/jars/JaamSim2026-05.jar`

---

## Project Structure

```
jaamsim-master/
├── src/main/java/com/jaamsim/
│   ├── basicsim/          # Core: Entity, Simulation, JaamSimModel
│   ├── events/            # Event engine: EventManager, EventTree, Process
│   ├── ProcessFlow/       # Flow objects: EntityGenerator, Server, Queue, Branch, Assign
│   ├── BasicObjects/      # DowntimeEntity, EventSchedule, ExpressionLogger
│   ├── resourceObjects/   # ResourcePool, ResourceUnit, Resource
│   ├── states/            # StateEntity, StateRecord, DowntimeUser
│   ├── ProbabilityDistributions/  # 23 distribution types
│   ├── Graphics/          # DisplayEntity, View, Graph, Text
│   ├── SubModels/         # SubModel, CompoundEntity
│   ├── input/             # Config parser, expressions, keywords
│   ├── math/              # Vec3d, Mat4d, Quaternion
│   ├── Samples/           # Sample providers
│   ├── Thresholds/        # ExpressionThreshold, SignalThreshold
│   └── CalculationObjects/ # WeightedSum, Integrator, PID
├── src/main/resources/resources/
│   ├── examples/          # 50+ example .cfg files
│   ├── inputs/            # default.cfg, autoload.cfg
│   ├── shapes/            # 3D models (.dae, .obj)
│   └── shaders/           # OpenGL shaders
├── build.xml              # Ant build file
└── jar/                   # Third-party JARs (JOGL2)
```

---

## Core Simulation Engine

**File**: `events/EventManager.java` (1091 lines)

- **Time model**: Discrete ticks (default 1e-6 seconds per tick)
- **Event queue**: Binary tree (`EventTree`) for O(log n) insertion, O(1) pop
- **Main loop** (`execute()` method):
  1. Get next event from tree
  2. Check termination (no events or currentTick >= targetTick)
  3. Execute event at current tick
  4. Evaluate conditional events (`waitUntil`)
  5. Advance time to next event
- **Threading**: Cooperative scheduling via `Process` (extends Thread), `ReentrantLock` + `Condition`

---

## Key Flow Classes

### EntityGenerator (Source)
**File**: `ProcessFlow/EntityGenerator.java`

| Keyword | Description |
|---|---|
| `InterArrivalTime` | Delay between entities |
| `FirstArrivalTime` | Delay for first entity |
| `EntitiesPerArrival` | Batch size per arrival |
| `PrototypeEntity` (required) | Template entity to clone |
| `MaxNumber` | Maximum entities to generate |
| `InitialNumber` | Entities generated at time 0 |

**Flow**: Clones prototype → assigns attributes → `sendToNextComponent()`

### Server (Processor)
**File**: `ProcessFlow/Server.java`

| Keyword | Description |
|---|---|
| `ServiceTime` (required) | Processing duration |
| `WaitQueue` | Queue to pull from |
| `NextComponent` | Where to send processed entity |
| `RequiredResources` | Resources to seize |

**Flow**: `restart()` → `startProcessing()` → `removeNextEntity()` → `processStep()` → `sendToNextComponent()`

### Queue (Buffer)
**File**: `ProcessFlow/Queue.java`

| Keyword | Description |
|---|---|
| `MaxValidLength` | Maximum queue capacity |
| `FIFO` | TRUE for FIFO, FALSE for LIFO |
| `Priority` | Entity priority (lower = higher priority) |
| `Match` | Categorization for match-based selection |

**Outputs**: `QueueLength`, `QueueLengthAverage`, `MaximumQueueLength`

### EntitySink (Sink)
**File**: `ProcessFlow/EntitySink.java`

Destroys entities and tracks count via `NumberDestroyed` output.

### Branch (Routing)
**File**: `ProcessFlow/Branch.java`

| Keyword | Description |
|---|---|
| `NextComponentList` (required) | List of possible destinations |
| `Choice` (required) | 1-based index into the list |

Evaluates `Choice` expression, routes entity to `NextComponentList[index-1]`.

### Assign (Attributes)
**File**: `ProcessFlow/Assign.java`

| Keyword | Description |
|---|---|
| `AttributeAssignmentList` (required) | List of assignment expressions |

**Syntax**: `{ 'this.obj.AttributeName = expression' }`

### ResourcePool (Resources)
**File**: `resourceObjects/ResourcePool.java`

| Keyword | Description |
|---|---|
| `Capacity` | Number of units |

**Usage**: `Server.RequiredResources { ResourcePool1 }`

### DowntimeEntity (Maintenance)
**File**: `BasicObjects/DowntimeEntity.java`

| Keyword | Description |
|---|---|
| `DowntimeIATDistribution` | Time between downtimes |
| `DowntimeDurationDistribution` | Downtime duration |
| `Interval` | Fixed interval (alternative to distribution) |
| `Duration` | Fixed duration |
| `ResourceList` | Resources needed for maintenance |

---

## Entity Flow Pattern

```
EntityGenerator → Queue → Server → Queue → Server → EntitySink
```

1. **EntityGenerator** clones prototype, calls `sendToNextComponent()` → `Queue.addEntity()`
2. **Queue** stores entity, notifies Server via `userUpdate` event → `Server.queueChanged()` → `Server.restart()`
3. **Server** pulls from Queue, processes for ServiceTime, calls `sendToNextComponent()`
4. **EntitySink** destroys entity via `dispose()`

---

## Configuration Syntax (.cfg)

```
# Define entities
Define EntityGenerator { Generator }
Define Queue { Queue1 }
Define Server { Server1 }
Define EntitySink { Sink1 }

# Set keyword values
Generator InterArrivalTime { 1.0 s }
Generator PrototypeEntity { Part1 }
Generator NextComponent { Queue1 }

Queue1 MaxValidLength { 10 }

Server1 ServiceTime { 0.85 s }
Server1 WaitQueue { Queue1 }
Server1 NextComponent { Sink1 }

# Expressions
Server1 ServiceTime { '[InputValue1].Value' }

# Attribute assignments
Assign1 AttributeAssignmentList {
  { 'this.obj.Quality = this.obj.Quality * 0.95' }
}
```

---

## Key Java Packages

| Package | Purpose |
|---|---|
| `basicsim/` | Core framework (Entity, Simulation, JaamSimModel) |
| `events/` | Discrete event engine (EventManager, Process, EventTree) |
| `ProcessFlow/` | All flow objects (45 files) |
| `BasicObjects/` | DowntimeEntity, EventSchedule, ExpressionLogger |
| `resourceObjects/` | ResourcePool, ResourceUnit, Resource |
| `states/` | State tracking and reporting |
| `ProbabilityDistributions/` | 23 distribution types |
| `Graphics/` | 3D/2D display entities |
| `SubModels/` | Hierarchical modeling |
| `input/` | Config parser, expression evaluator |
| `math/` | 3D math library |
| `Samples/` | Sample providers |
| `Thresholds/` | Threshold/trigger objects |
| `CalculationObjects/` | Mathematical computation |

---

## Entity Class Hierarchy

```
Entity (basicsim)
  └─ DisplayEntity (Graphics)
       └─ StateEntity (states)
            └─ Device (ProcessFlow) -- time-step processing
                 └─ LinkedDevice -- adds NextComponent
                      └─ LinkedService -- adds WaitQueue
                           ├─ Server
                           ├─ EntityGenerator
                           └─ EntityProcessor
            └─ LinkedComponent -- simplified linkable
                 ├─ Queue
                 ├─ EntitySink
                 ├─ Assign
                 ├─ Branch
                 ├─ EntityConveyor
                 ├─ Seize
                 └─ Release
```

---

## Example .cfg Files

Located in `src/main/resources/resources/examples/`:

1. **Server and Queue Example.cfg** -- Generator → Conveyor → Queue → Server → Sink
2. **Branch Example.cfg** -- Generator → Branch (3-way) → 3 Conveyors → Sink
3. **Assign Example.cfg** -- Generator → Assign → Sink (attribute manipulation)
4. **Seize, Release, and Resource Example.cfg** -- Resource management demo
5. **DowntimeEntity Example - Server.cfg** -- Maintenance scheduling demo

---

## Build System

```bash
# Build with Ant
ant compile    # Compile Java sources
ant jar        # Build fat JAR with JOGL natives
ant clean      # Clean build directory

# Run
java -jar build/jars/JaamSim2026-05.jar
```

---

*Generated: 2026-09-17*
