# Assignment 3: Transaction & Concurrency Control

## Overview
Implements transaction coordination, deadlock detection, and Two-Phase Commit protocol.

## Files
- `TransactionNode.java` - Transaction-aware node implementation
- `DeadlockDetector.java` - Wait-for graph and cycle detection
- `TwoPhaseCommit.java` - 2PC protocol implementation
- `TransactionSystem.java` - Main system with simulations
- `analysis.md` - Bottleneck analysis and protocol design

## How to Run

```bash
cd src
javac *.java
java TransactionSystem
```

## Expected Output
- Transaction bottleneck identification (Edge2: 100 trans/sec)
- Two-Phase Commit execution for 5 transactions
- Deadlock detection and resolution demonstration
- Lock contention analysis (Cloud1: 15%)

## Key Features
1. **Bottleneck Analysis**: Identifies Edge2 as primary throughput bottleneck
2. **2PC Protocol**: Prepare and Commit phases with voting
3. **Deadlock Detection**: Wait-for graph with cycle detection
4. **Victim Selection**: Age-based strategy for deadlock resolution

## Protocol Details

### Two-Phase Commit
- **Phase 1 (Prepare)**: Coordinator requests votes
- **Phase 2 (Commit/Abort)**: Based on unanimous votes

### Deadlock Detection
- Maintains wait-for graph in real-time
- Uses Tarjan's algorithm for cycle detection
- Selects youngest transaction as victim
- O(V+E) complexity

## Results
- Edge2 bottleneck: Limits system to 100 trans/sec (3x underutilization)
- Cloud1 lock contention: 15% (45 blocked trans/sec)
- 2PC success rate: 80-90% (depending on lock contention)
- Deadlock resolution: <10ms average