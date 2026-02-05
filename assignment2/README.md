# Assignment 2: Load Balancing and Process Allocation

## Overview
Implements process allocation and load balancing across distributed nodes with mathematical analysis.

## Files
- `node.py` - Node class with resource management
- `load_balancer.py` - Load analysis and balancing logic
- `process_allocator.py` - Main allocation algorithm
- `analysis.md` - Detailed latency and allocation analysis

## How to Run

```bash
python process_allocator.py
```

## Requirements
- Python 3.7+
- No external dependencies

## Expected Output
- Maximum latency node identification (CloudZ: 22ms)
- End-to-end path latency analysis
- Process allocation with load balancing
- Final resource utilization metrics

## Key Features
1. **Latency Analysis**: Mathematical identification of bottlenecks
2. **Balanced Allocation**: Greedy algorithm with best-fit strategy
3. **Load Metrics**: CPU and memory imbalance factors
4. **Visual Statistics**: Comprehensive load distribution reports

## Algorithm
- Sorts processes by resource requirements (largest first)
- Calculates efficiency scores for each node
- Allocates to node with best balance score
- Handles allocation failures gracefully

## Results
- CloudZ identified as maximum latency node (22ms, 77% above average)
- 14 processes allocated successfully
- Load imbalance factor: <1.5 (optimal)
- Resource utilization: >75%