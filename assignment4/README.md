# Assignment 4: Fault Tolerance & Carrier-Grade System

## Overview
Complete carrier-grade distributed system with fault tolerance, replication, and end-to-end integration.

## Files
- `fault_tolerance.py` - Node failure detection and analysis
- `replication_manager.py` - Quorum-based replication and access control
- `failover_system.py` - Automated failover and BFT implementation
- `integrated_system.py` - Complete integrated system
- `analysis.md` - Comprehensive failure analysis and design

## How to Run

```bash
# Run integrated system (recommended)
python integrated_system.py

# Or run individual components
python fault_tolerance.py
python failover_system.py
```

## Requirements
- Python 3.7+
- No external dependencies

## Expected Output
- Failure risk identification (Core1 Byzantine: CRITICAL)
- Redundancy setup and failover demonstrations
- Quorum-based replication operations
- Access control validation
- End-to-end request flow simulation
- Performance metrics and statistics

## Key Features

### Part (a): Failure Identification
- Byzantine failure (Core1): CRITICAL risk - 5/5 severity
- Crash failures: HIGH-MEDIUM risk
- Omission failures: LOW-MEDIUM risk
- Mathematical failure probability calculations

### Part (b): Redundancy & Failover
- **Hot Standby**: For crash failures (<1s failover)
- **Byzantine Fault Tolerance**: PBFT for Core1 (4 replicas, f=1)
- **Active-Active**: Edge nodes for zero-downtime
- **Retry Logic**: Exponential backoff for omission failures

### Part (c): Replication & Access Control
- **Replication Factor**: 3 (tolerates 2 failures)
- **Quorum**: R=2, W=2, N=3 (strong consistency)
- **RBAC**: Admin, Operator, Analyst, User roles
- **Encryption**: AES-256 (rest), TLS 1.3 (transit)

### Part (d): Integrated System
- End-to-end request flow (Edge→Core→Cloud)
- Concurrent failure handling
- Data consistency under failures
- 99.999% availability target

## Architecture

```
┌─────────────── Carrier-Grade System ───────────────┐
│  Edge Layer    Core Layer (BFT)    Cloud Layer     │
│  Edge1+Rep  →  Core1(4 replicas) → Cloud1+Rep      │
│  Edge2+Rep  →  Core2+Standby                       │
└─────────────────────────────────────────────────────┘
```

## Performance Targets
- **Availability**: 99.999% (5.26 min downtime/year)
- **Failover**: <1 second
- **Byzantine Tolerance**: f=1 (tolerates 1 Byzantine fault)
- **Data Durability**: 99.999999999% (11 nines)
- **Consistency**: Strong (quorum-based)

## Results
- Core1 identified as critical failure point (Byzantine)
- BFT with 4 replicas successfully handles Byzantine faults
- Quorum replication maintains consistency during failures
- System survives concurrent Edge1+Cloud1 failures
- Zero data loss with automated failover