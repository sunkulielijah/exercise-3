from node import Node
from load_balancer import LoadBalancer

class ProcessAllocator:
    def __init__(self, nodes):
        self.nodes = nodes
        self.unallocated_processes = []
    
    def create_processes(self):
        """Generate sample processes with varying resource requirements"""
        processes = [
            {'name': 'RPC_Handler_1', 'cpu': 5, 'memory': 0.5, 'priority': 1},
            {'name': 'RPC_Handler_2', 'cpu': 5, 'memory': 0.5, 'priority': 1},
            {'name': 'RPC_Handler_3', 'cpu': 5, 'memory': 0.5, 'priority': 1},
            {'name': 'RPC_Handler_4', 'cpu': 5, 'memory': 0.5, 'priority': 1},
            {'name': 'DataReplication_1', 'cpu': 10, 'memory': 2.0, 'priority': 2},
            {'name': 'DataReplication_2', 'cpu': 10, 'memory': 2.0, 'priority': 2},
            {'name': 'Migration_Service', 'cpu': 8, 'memory': 1.5, 'priority': 2},
            {'name': 'TransactionCommit_1', 'cpu': 12, 'memory': 1.8, 'priority': 3},
            {'name': 'TransactionCommit_2', 'cpu': 12, 'memory': 1.8, 'priority': 3},
            {'name': 'Recovery_Service', 'cpu': 7, 'memory': 1.2, 'priority': 2},
            {'name': 'LoadBalancing_Service', 'cpu': 6, 'memory': 1.0, 'priority': 2},
            {'name': 'Analytics_Pipeline_1', 'cpu': 15, 'memory': 3.5, 'priority': 3},
            {'name': 'Analytics_Pipeline_2', 'cpu': 15, 'memory': 3.5, 'priority': 3},
            {'name': 'Analytics_Pipeline_3', 'cpu': 12, 'memory': 3.0, 'priority': 3},
        ]
        return processes
    
    def allocate_balanced(self, processes):
        """Allocate processes using a balanced greedy algorithm"""
        # Sort processes by resource requirements (largest first)
        sorted_processes = sorted(processes, 
                                 key=lambda p: p['cpu'] + p['memory'] * 10, 
                                 reverse=True)
        
        print("\n" + "="*60)
        print("PROCESS ALLOCATION ALGORITHM")
        print("="*60)
        print("\nStrategy: Balanced Greedy with Best-Fit")
        print("Sorting: Largest processes first")
        
        allocated_count = 0
        
        for process in sorted_processes:
            # Find best node for this process
            best_node = self._find_best_node(process)
            
            if best_node and best_node.allocate_process(process):
                print(f"\n✓ Allocated: {process['name']}")
                print(f"  → Node: {best_node.name}")
                print(f"  → CPU: {process['cpu']}%, Memory: {process['memory']:.2f} GB")
                print(f"  → Node Load: CPU={best_node.cpu_used:.1f}%, "
                      f"Memory={best_node.memory_used:.2f}GB")
                allocated_count += 1
            else:
                print(f"\n✗ Failed to allocate: {process['name']}")
                print(f"  → Reason: Insufficient resources on all nodes")
                self.unallocated_processes.append(process)
        
        print(f"\n{'='*60}")
        print(f"Allocation Summary: {allocated_count}/{len(sorted_processes)} processes allocated")
        if self.unallocated_processes:
            print(f"⚠️  {len(self.unallocated_processes)} processes unallocated")
        else:
            print("✓ All processes successfully allocated")
        
        return allocated_count
    
    def _find_best_node(self, process):
        """Find the best node for a process based on efficiency and load"""
        eligible_nodes = [n for n in self.nodes 
                         if n.can_allocate(process['cpu'], process['memory'])]
        
        if not eligible_nodes:
            return None
        
        # Score nodes based on efficiency and balance
        scored_nodes = []
        for node in eligible_nodes:
            # Calculate score (higher is better)
            efficiency = node.get_efficiency_score()
            load_factor = node.get_load_factor()
            balance_score = 1 - load_factor  # Prefer less loaded nodes
            
            score = (efficiency * 0.4) + (balance_score * 0.6)
            scored_nodes.append((node, score))
        
        # Return node with highest score
        best_node = max(scored_nodes, key=lambda x: x[1])[0]
        return best_node
    
    def display_allocation_results(self):
        print("\n" + "="*60)
        print("FINAL ALLOCATION RESULTS")
        print("="*60)
        
        for node in self.nodes:
            node.display_status()
        
        if self.unallocated_processes:
            print("\n" + "="*60)
            print("UNALLOCATED PROCESSES")
            print("="*60)
            for proc in self.unallocated_processes:
                print(f"  • {proc['name']} (CPU: {proc['cpu']}%, "
                      f"Memory: {proc['memory']:.2f} GB)")


def main():
    print("╔" + "="*58 + "╗")
    print("║  DISTRIBUTED LOAD BALANCING - ASSIGNMENT 2            ║")
    print("╚" + "="*58 + "╝")
    
    # Initialize nodes from dataset
    nodes = [
        Node("EdgeA", 10, 520, 0.3, 40, 4, ["RPCCall", "DataReplication"]),
        Node("EdgeB", 14, 470, 0.5, 48, 5, ["RPCCall", "Migration"]),
        Node("CoreX", 7, 980, 0.1, 65, 8, ["TransactionCommit"]),
        Node("CoreY", 9, 950, 0.2, 58, 7, ["Recovery", "LoadBalancing"]),
        Node("CloudZ", 22, 1250, 0.4, 72, 16, ["Analytics", "RPCCall"]),
    ]
    
    # (a) Identify maximum latency node
    balancer = LoadBalancer(nodes)
    max_latency_node = balancer.identify_max_latency_node()
    balancer.calculate_end_to_end_latency()
    
    # Display initial load statistics
    print("\n" + "="*60)
    print("INITIAL NODE STATE")
    print("="*60)
    for node in nodes:
        node.display_status()
    
    balancer.display_load_statistics()
    
    # (b) & (c) Allocate processes with load balancing
    allocator = ProcessAllocator(nodes)
    processes = allocator.create_processes()
    
    print(f"\nGenerated {len(processes)} processes for allocation")
    allocated = allocator.allocate_balanced(processes)
    
    # Display results
    allocator.display_allocation_results()
    
    # Final load statistics
    print("\n" + "="*60)
    print("POST-ALLOCATION LOAD STATISTICS")
    print("="*60)
    balancer.display_load_statistics()
    
    # Performance metrics
    total_cpu = sum(n.cpu_used for n in nodes)
    total_memory = sum(n.memory_used for n in nodes)
    avg_cpu = total_cpu / len(nodes)
    avg_memory = total_memory / len(nodes)
    
    print("\n" + "="*60)
    print("PERFORMANCE METRICS")
    print("="*60)
    print(f"Total CPU Utilization: {total_cpu:.1f}%")
    print(f"Average CPU per Node: {avg_cpu:.1f}%")
    print(f"Total Memory Usage: {total_memory:.2f} GB")
    print(f"Average Memory per Node: {avg_memory:.2f} GB")
    print(f"Allocation Success Rate: {(allocated/len(processes))*100:.1f}%")
    
    print("\n✓ Simulation completed successfully!")


if __name__ == "__main__":
    main()