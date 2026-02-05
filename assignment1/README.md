# Assignment 1: Distributed System Architecture

## Overview
This assignment implements a distributed system architecture with message passing and performance bottleneck analysis.

## Files
- `Node.java` - Node representation with metrics
- `Event.java` - Event handling (RPC, Transaction, Failure)
- `Message.java` - Message passing implementation
- `DistributedSystem.java` - Main simulation system
- `analysis.md` - Detailed bottleneck analysis

## How to Run

```bash
cd src
javac *.java
java DistributedSystem
```

## Expected Output
- Network topology display
- Performance bottleneck analysis
- Message passing simulation
- Latency, throughput, and CPU metrics

## Key Features
1. **Hierarchical Architecture**: Edge-Core-Cloud topology
2. **Message Passing**: Simulates latency and packet loss
3. **Bottleneck Analysis**: Mathematical identification of performance issues
4. **Event Processing**: RPC calls, transactions, and failure handling

## Results
- Cloud1 identified as primary latency bottleneck (20ms)
- Edge nodes limit system throughput (480-500 Mbps)
- Comprehensive mathematical justification provided