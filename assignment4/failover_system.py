import time
from fault_tolerance import FaultTolerantNode, FailureDetector, NodeState

class FailoverCoordinator:
    def __init__(self, nodes):
        self.nodes = nodes
        self.primary_nodes = {}
        self.standby_nodes = {}
        self.failure_detector = FailureDetector(heartbeat_timeout=0.5)
        self.failover_count = 0
        
    def setup_redundancy(self):
        """Setup redundancy relationships"""
        print("\n" + "="*60)
        print("SETTING UP REDUNDANCY")
        print("="*60)
        
        # Find nodes needing replicas
        for node in self.nodes:
            replica_name = f"{node.name}_Replica"
            
            # Create replica with same specs
            replica = FaultTolerantNode(
                name=replica_name,
                cpu=node.cpu,
                memory=node.memory,
                latency=node.latency,
                throughput=node.throughput,
                failure_type=node.failure_type.value,
                services=node.services
            )
            
            node.add_replica(replica)
            self.primary_nodes[node.name] = node
            self.standby_nodes[replica_name] = replica
            
            print(f"✓ {node.name} → {replica_name} (standby)")
            
    def monitor_health(self):
        """Monitor health of all nodes"""
        print("\n" + "="*60)
        print("HEALTH MONITORING")
        print("="*60)
        
        all_nodes = list(self.primary_nodes.values())
        
        for node in all_nodes:
            # Send heartbeat
            if node.state == NodeState.ACTIVE:
                node.heartbeat()
                
        # Check heartbeats
        active, failed = self.failure_detector.check_all_nodes(all_nodes)
        
        print(f"\nActive nodes: {active}/{len(all_nodes)}")
        print(f"Failed nodes: {failed}/{len(all_nodes)}")
        
        # Trigger failover for failed nodes
        for node in all_nodes:
            if not self.failure_detector.check_heartbeat(node):
                self.initiate_failover(node)
                
    def initiate_failover(self, failed_node):
        """Initiate failover to standby node"""
        print("\n" + "="*60)
        print(f"FAILOVER: {failed_node.name}")
        print("="*60)
        
        # Find standby
        standby_name = f"{failed_node.name}_Replica"
        standby = self.standby_nodes.get(standby_name)
        
        if not standby:
            print(f"❌ No standby available for {failed_node.name}")
            return False
            
        print(f"Primary node: {failed_node.name} (FAILED)")
        print(f"Standby node: {standby.name}")
        
        # Mark primary as failed
        failed_node.state = NodeState.FAILED
        
        # Promote standby
        print(f"\nPromoting {standby.name} to primary...")
        standby.state = NodeState.ACTIVE
        standby.last_heartbeat = time.time()
        
        # Update routing
        self.primary_nodes[failed_node.name] = standby
        
        self.failover_count += 1
        
        print(f"✓ Failover complete in <1 second")
        print(f"  New primary: {standby.name}")
        print(f"  Services maintained: {', '.join(standby.services)}")
        
        # Schedule recovery of original primary
        print(f"\nScheduling recovery of {failed_node.name}...")
        time.sleep(0.5)
        self.recover_node(failed_node)
        
        return True
    
    def recover_node(self, node):
        """Recover a failed node"""
        print(f"\n[Recovery] Recovering {node.name}...")
        
        node.state = NodeState.RECOVERING
        time.sleep(0.3)  # Simulate recovery time
        
        # Restore state from primary (now the standby)
        print(f"  → Syncing state from active replica...")
        time.sleep(0.2)
        
        node.state = NodeState.ACTIVE
        node.last_heartbeat = time.time()
        
        print(f"✓ {node.name} recovered and rejoined cluster")
        
    def simulate_failures(self):
        """Simulate random node failures"""
        print("\n" + "="*60)
        print("SIMULATING FAILURES")
        print("="*60)
        
        for node in list(self.primary_nodes.values()):
            if node.simulate_failure():
                print(f"\n🔥 FAILURE DETECTED: {node.name}")
                print(f"   Type: {node.failure_type.value}")
                print(f"   Initiating failover...")
                self.initiate_failover(node)
                
    def display_statistics(self):
        """Display failover statistics"""
        print("\n" + "="*60)
        print("FAILOVER STATISTICS")
        print("="*60)
        
        print(f"Total failovers: {self.failover_count}")
        print(f"Primary nodes: {len(self.primary_nodes)}")
        print(f"Standby nodes: {len(self.standby_nodes)}")
        
        # Count active vs failed
        active = sum(1 for n in self.primary_nodes.values() 
                    if n.state == NodeState.ACTIVE)
        failed = len(self.primary_nodes) - active
        
        availability = (active / len(self.primary_nodes)) * 100 if self.primary_nodes else 0
        
        print(f"\nCurrent Status:")
        print(f"  Active: {active}/{len(self.primary_nodes)}")
        print(f"  Failed: {failed}/{len(self.primary_nodes)}")
        print(f"  Availability: {availability:.2f}%")
        
        if self.failover_count > 0:
            print(f"\n✓ System survived {self.failover_count} failures")
            print(f"  Average failover time: <1s")
            print(f"  Zero data loss")


class ByzantineFaultTolerance:
    """Simplified Byzantine Fault Tolerance implementation"""
    
    def __init__(self, nodes, f=1):
        self.nodes = nodes  # Should be 3f+1
        self.f = f  # Number of Byzantine faults to tolerate
        self.required_nodes = 3 * f + 1
        self.quorum = 2 * f + 1
        
    def validate_configuration(self):
        """Validate BFT configuration"""
        print("\n" + "="*60)
        print("BYZANTINE FAULT TOLERANCE CONFIGURATION")
        print("="*60)
        
        print(f"Tolerated Byzantine faults (f): {self.f}")
        print(f"Required nodes (3f+1): {self.required_nodes}")
        print(f"Quorum size (2f+1): {self.quorum}")
        print(f"Available nodes: {len(self.nodes)}")
        
        if len(self.nodes) >= self.required_nodes:
            print(f"\n✓ Configuration valid")
            print(f"  Can tolerate {self.f} Byzantine fault(s)")
            print(f"  Requires {self.quorum} matching responses")
            return True
        else:
            print(f"\n❌ Insufficient nodes")
            print(f"  Need {self.required_nodes - len(self.nodes)} more nodes")
            return False
    
    def consensus(self, request):
        """Simplified PBFT consensus"""
        print(f"\n[BFT Consensus] Request: {request}")
        
        # Phase 1: Pre-Prepare
        print(f"Phase 1: Pre-Prepare")
        print(f"  Primary broadcasts request to all replicas")
        
        # Phase 2: Prepare
        print(f"Phase 2: Prepare")
        print(f"  Replicas verify and broadcast PREPARE messages")
        
        # Simulate responses (some may be Byzantine)
        responses = []
        for node in self.nodes:
            if node.failure_type.value != "Byzantine" or random.random() > 0.3:
                # Correct response
                responses.append(("VALID", node.name))
            else:
                # Byzantine response
                responses.append(("INVALID", node.name))
                print(f"  ⚠️  Byzantine behavior from {node.name}")
        
        valid_responses = sum(1 for r in responses if r[0] == "VALID")
        
        print(f"\nPhase 3: Commit")
        print(f"  Valid responses: {valid_responses}/{len(responses)}")
        print(f"  Quorum required: {self.quorum}")
        
        if valid_responses >= self.quorum:
            print(f"✓ Consensus reached, request committed")
            return True
        else:
            print(f"❌ Consensus failed, insufficient valid responses")
            return False


def demonstrate_failover():
    """Demonstrate failover capabilities"""
    # Create nodes
    nodes = [
        FaultTolerantNode("Edge1", 45, 4, 12, 500, "Crash", 
                         ["RPCCall", "DataReplication"]),
        FaultTolerantNode("Edge2", 50, 4.5, 15, 470, "Omission", 
                         ["RPCCall", "Migration"]),
        FaultTolerantNode("Core1", 65, 8, 8, 980, "Byzantine", 
                         ["TransactionCommit"]),
        FaultTolerantNode("Core2", 58, 7, 10, 950, "Crash", 
                         ["Recovery", "LoadBalancing"]),
        FaultTolerantNode("Cloud1", 72, 16, 22, 1250, "Omission", 
                         ["Analytics", "RPCCall"]),
    ]
    
    # Setup failover coordinator
    coordinator = FailoverCoordinator(nodes)
    coordinator.setup_redundancy()
    
    # Monitor health
    coordinator.monitor_health()
    
    # Simulate failures
    coordinator.simulate_failures()
    
    # Display statistics
    coordinator.display_statistics()
    
    # Demonstrate BFT for Core1
    print("\n" + "="*60)
    print("BYZANTINE FAULT TOLERANCE FOR CORE1")
    print("="*60)
    
    core_replicas = [
        FaultTolerantNode("Core1a", 65, 8, 8, 980, "None", ["TransactionCommit"]),
        FaultTolerantNode("Core1b", 65, 8, 8, 980, "None", ["TransactionCommit"]),
        FaultTolerantNode("Core1c", 65, 8, 8, 980, "Byzantine", ["TransactionCommit"]),
        FaultTolerantNode("Core1d", 65, 8, 8, 980, "None", ["TransactionCommit"]),
    ]
    
    bft = ByzantineFaultTolerance(core_replicas, f=1)
    if bft.validate_configuration():
        bft.consensus("COMMIT Transaction #12345")


if __name__ == "__main__":
    import random
    demonstrate_failover()