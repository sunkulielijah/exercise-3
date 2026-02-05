# Assignment 1 - Analysis

## (a) Distributed System Architecture

### Architecture Design: Hierarchical Edge-Core-Cloud

```
                    Cloud1 (Analytics Hub)
                    Latency: 20ms
                    Throughput: 1200 Mbps
                          |
                +---------+---------+
                |                   |
            Core1                Core2
        (Primary)            (Backup)
        Latency: 8ms        Latency: 10ms
        Throughput: 1000    Throughput: 950
                |                   |
         +------+------+     +------+------+
         |             |     |             |
      Edge1         Edge2  Edge1         Edge2
   (Zone A)      (Zone A) (Zone B)    (Zone B)

```

### Node Connections:
- **Edge Nodes → Core Nodes**: Direct connections for low-latency operations
- **Core Nodes → Cloud Node**: Aggregated data and analytics
- **Core1 ↔ Core2**: Redundant path for failover
- **Edge1 ↔ Edge2**: Peer-to-peer for load distribution

## (b) Java Implementation
See src/ directory for complete code implementation

## (c) Performance Bottleneck Analysis

### Mathematical Justification

#### 1. **Latency Analysis**
Average End-to-End Latency = Edge Latency + Core Latency + Cloud Latency

**Best Case Path (Edge1 → Core1 → Cloud1)**:
- Total Latency = 12 + 8 + 20 = **40ms**

**Worst Case Path (Edge2 → Core2 → Cloud1)**:
- Total Latency = 15 + 10 + 20 = **45ms**

**Bottleneck**: Cloud1 contributes 44-50% of total latency

#### 2. **Throughput Analysis**
System throughput limited by minimum capacity node in path.

Effective Throughput = min(Edge_Throughput, Core_Throughput, Cloud_Throughput)

**Path 1**: min(500, 1000, 1200) = **500 Mbps** (limited by Edge1)
**Path 2**: min(480, 950, 1200) = **480 Mbps** (limited by Edge2)

**Bottleneck**: Edge nodes limit system throughput by 60%

#### 3. **Packet Loss Impact**
Cumulative Packet Loss = 1 - ∏(1 - loss_rate_i)

**Path through Edge1→Core1→Cloud1**:
- Loss = 1 - (1-0.002)(1-0.001)(1-0.003)
- Loss = 1 - (0.998)(0.999)(0.997)
- Loss = **0.594%**

**Bottleneck**: Cloud1 has highest individual packet loss (0.3%)

#### 4. **CPU Utilization**
Average CPU: (40 + 45 + 60 + 55 + 70) / 5 = **54%**

**Critical Node**: Cloud1 at 70% CPU (highest load)

#### 5. **Memory Pressure**
Total Memory: 4 + 4.5 + 8 + 7.5 + 16 = **40 GB**

**Memory per Mbps**:
- Edge1: 4/500 = 0.008 GB/Mbps
- Core1: 8/1000 = 0.008 GB/Mbps
- Cloud1: 16/1200 = **0.0133 GB/Mbps** (least efficient)

### Priority Ranking of Bottlenecks:

1. **CRITICAL - Latency (Cloud1)**: 20ms represents 40-50% of end-to-end delay
   - **Impact**: High latency affects all transactions
   - **Solution**: Edge caching, CDN implementation

2. **HIGH - Throughput (Edge Nodes)**: Limited to 480-500 Mbps
   - **Impact**: System capacity capped at edge
   - **Solution**: Upgrade edge infrastructure, add more edge nodes

3. **MEDIUM - Packet Loss (Cloud1)**: 0.3% loss rate
   - **Impact**: Retransmissions increase effective latency
   - **Solution**: Improve network quality, implement FEC

4. **MEDIUM - CPU (Cloud1)**: 70% utilization
   - **Impact**: Risk of saturation during peak load
   - **Solution**: Horizontal scaling, load distribution

5. **LOW - Memory efficiency**: Adequate for current load
   - **Impact**: No immediate concern
   - **Solution**: Monitor for future growth

### Optimization Recommendations:

1. **Implement Edge Caching**: Reduce Cloud1 latency impact by 60-80%
2. **Upgrade Edge Throughput**: Increase to 1000 Mbps minimum
3. **Add Core3 Node**: Distribute CPU load below 60% threshold
4. **QoS Implementation**: Prioritize critical traffic to reduce effective packet loss
5. **Asynchronous Processing**: Decouple request-response for non-critical operations