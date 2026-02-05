import time
import random
from enum import Enum
from typing import Dict, List, Optional

class FailureType(Enum):
    CRASH = "Crash"
    OMISSION = "Omission"
    BYZANTINE = "Byzantine"
    NONE = "None"

class NodeState(Enum):
    ACTIVE = "Active"
    FAILED = "Failed"
    RECOVERING = "Recovering"
    SUSPECTED = "Suspected"

class FaultTolerantNode:
    def __init__(self, name, cpu, memory, latency, throughput, failure_type, services):
        self.name = name
        self.cpu = cpu
        self.memory = memory
        self.latency = latency
        self.throughput = throughput
        self.failure_type = FailureType[failure_type.upper()]
        self.services = services
        self.state = NodeState.ACTIVE
        self.last_heartbeat = time.time()
        self.failure_count = 0
        self.replicas = []
        
    def is_critical(self):
        """Determine if this node's failure would be critical"""
        criticality_score = 0
        
        # Byzantine failures are most critical
        if self.failure_type == FailureType.BYZANTINE:
            criticality_score += 5
        elif self.failure_type == FailureType.CRASH:
            criticality_score += 3
        elif self.failure_type == FailureType.OMISSION:
            criticality_score += 1
            
        # Core nodes are more critical
        if "Core" in self.name:
            criticality_score += 2
            
        # High CPU indicates stress
        if self.cpu > 60:
            criticality_score += 1
            
        return criticality_score
    
    def calculate_failure_probability(self):
        """Calculate probability of failure based on load and failure type"""
        base_probability = {
            FailureType.BYZANTINE: 0.05,
            FailureType.CRASH: 0.10,
            FailureType.OMISSION: 0.15,
            FailureType.NONE: 0.01
        }
        
        prob = base_probability[self.failure_type]
        
        # Increase probability with CPU load
        cpu_factor = (self.cpu / 100.0) ** 2
        prob *= (1 + cpu_factor)
        
        # Increase with previous failures
        prob *= (1 + 0.1 * self.failure_count)
        
        return min(prob, 0.5)  # Cap at 50%
    
    def simulate_failure(self):
        """Simulate a failure based on the node's failure type"""
        if random.random() < self.calculate_failure_probability():
            self.state = NodeState.FAILED
            self.failure_count += 1
            return True
        return False
    
    def add_replica(self, replica):
        """Add a replica for this node"""
        self.replicas.append(replica)
        
    def heartbeat(self):
        """Send heartbeat signal"""
        if self.state == NodeState.ACTIVE:
            self.last_heartbeat = time.time()
            return True
        return False
    
    def recover(self):
        """Recover from failure"""
        self.state = NodeState.RECOVERING
        print(f"[{self.name}] Starting recovery process...")
        time.sleep(0.1)  # Simulate recovery time
        self.state = NodeState.ACTIVE
        print(f"[{self.name}] Recovery complete")
        
    def display_status(self):
        print(f"\n{'='*50}")
        print(f"Node: {self.name}")
        print(f"{'='*50}")
        print(f"State: {self.state.value}")
        print(f"Failure Type: {self.failure_type.value}")
        print(f"CPU: {self.cpu}%")
        print(f"Memory: {self.memory} GB")
        print(f"Latency: {self.latency} ms")
        print(f"Throughput: {self.throughput} Mbps")
        print(f"Services: {', '.join(self.services)}")
        print(f"Criticality Score: {self.is_critical()}/10")
        print(f"Failure Probability: {self.calculate_failure_probability():.1%}")
        print(f"Failure Count: {self.failure_count}")
        print(f"Replicas: {len(self.replicas)}")
        
    def __repr__(self):
        return f"Node({self.name}, {self.failure_type.value}, {self.state.value})"


class FailureDetector:
    def __init__(self, heartbeat_timeout=0.5):
        self.heartbeat_timeout = heartbeat_timeout
        self.suspected_nodes = set()
        
    def check_heartbeat(self, node):
        """Check if node heartbeat is recent"""
        time_since_heartbeat = time.time() - node.last_heartbeat
        
        if time_since_heartbeat > self.heartbeat_timeout:
            if node not in self.suspected_nodes:
                print(f"⚠️  Node {node.name} suspected of failure "
                      f"(no heartbeat for {time_since_heartbeat:.2f}s)")
                self.suspected_nodes.add(node)
            return False
        else:
            if node in self.suspected_nodes:
                print(f"✓ Node {node.name} recovered, removing from suspected list")
                self.suspected_nodes.remove(node)
            return True
    
    def check_all_nodes(self, nodes):
        """Check heartbeats for all nodes"""
        active_count = 0
        failed_count = 0
        
        for node in nodes:
            if node.state == NodeState.ACTIVE:
                if self.check_heartbeat(node):
                    active_count += 1
                else:
                    failed_count += 1
                    
        return active_count, failed_count


def analyze_failure_impact(nodes):
    """Analyze which nodes are most likely to cause system failure"""
    print("\n" + "="*60)
    print("FAILURE IMPACT ANALYSIS")
    print("="*60)
    
    # Sort by criticality
    sorted_nodes = sorted(nodes, key=lambda n: n.is_critical(), reverse=True)
    
    print(f"\n{'Node':<10} {'Type':<12} {'Critical':<10} {'Failure %':<12} {'Impact'}")
    print("-" * 60)
    
    for node in sorted_nodes:
        criticality = node.is_critical()
        prob = node.calculate_failure_probability()
        
        if criticality >= 7:
            impact = "CRITICAL 🔴"
        elif criticality >= 5:
            impact = "HIGH 🟠"
        elif criticality >= 3:
            impact = "MEDIUM 🟡"
        else:
            impact = "LOW 🟢"
            
        print(f"{node.name:<10} {node.failure_type.value:<12} "
              f"{criticality:<10} {prob:<12.1%} {impact}")
    
    print("\n" + "="*60)
    print("RECOMMENDATIONS:")
    print("="*60)
    
    most_critical = sorted_nodes[0]
    print(f"\n🔴 HIGHEST RISK: {most_critical.name}")
    print(f"   Failure Type: {most_critical.failure_type.value}")
    print(f"   Criticality: {most_critical.is_critical()}/10")
    
    if most_critical.failure_type == FailureType.BYZANTINE:
        print(f"   Mitigation: Deploy Byzantine Fault Tolerance (BFT)")
        print(f"              - Requires 3f+1 replicas (minimum 4 nodes)")
        print(f"              - Implement PBFT or similar consensus")
    elif most_critical.failure_type == FailureType.CRASH:
        print(f"   Mitigation: Deploy hot standby with heartbeat monitoring")
        print(f"              - Failover time: <1 second")
        print(f"              - Synchronous state replication")
    else:
        print(f"   Mitigation: Implement retry logic with exponential backoff")
        print(f"              - Max retries: 5")
        print(f"              - Timeout: {most_critical.latency * 3}ms")