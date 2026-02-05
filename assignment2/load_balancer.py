from node import Node
import statistics

class LoadBalancer:
    def __init__(self, nodes):
        self.nodes = nodes
    
    def identify_max_latency_node(self):
        max_node = max(self.nodes, key=lambda n: n.latency)
        avg_latency = statistics.mean([n.latency for n in self.nodes])
        
        print("\n" + "="*60)
        print("LATENCY ANALYSIS")
        print("="*60)
        
        for node in sorted(self.nodes, key=lambda n: n.latency, reverse=True):
            percentage = ((node.latency - avg_latency) / avg_latency) * 100
            print(f"{node.name}: {node.latency} ms "
                  f"({percentage:+.1f}% vs avg)")
        
        print(f"\n🔴 MAXIMUM LATENCY NODE: {max_node.name}")
        print(f"   Latency: {max_node.latency} ms")
        print(f"   Impact: {(max_node.latency / avg_latency - 1) * 100:.1f}% "
              f"above average")
        
        return max_node
    
    def calculate_end_to_end_latency(self):
        print("\n" + "="*60)
        print("END-TO-END PATH LATENCY")
        print("="*60)
        
        edge_nodes = [n for n in self.nodes if 'Edge' in n.name]
        core_nodes = [n for n in self.nodes if 'Core' in n.name]
        cloud_nodes = [n for n in self.nodes if 'Cloud' in n.name]
        
        paths = []
        for edge in edge_nodes:
            for core in core_nodes:
                for cloud in cloud_nodes:
                    total = edge.latency + core.latency + cloud.latency
                    paths.append({
                        'path': f"{edge.name} → {core.name} → {cloud.name}",
                        'latency': total,
                        'components': [edge.latency, core.latency, cloud.latency]
                    })
        
        paths.sort(key=lambda p: p['latency'])
        
        print("\nBest Path:")
        best = paths[0]
        print(f"  {best['path']}")
        print(f"  Total: {best['latency']} ms "
              f"({best['components'][0]} + {best['components'][1]} + "
              f"{best['components'][2]})")
        
        print("\nWorst Path:")
        worst = paths[-1]
        print(f"  {worst['path']}")
        print(f"  Total: {worst['latency']} ms "
              f"({worst['components'][0]} + {worst['components'][1]} + "
              f"{worst['components'][2]})")
        
        return paths
    
    def calculate_load_imbalance(self):
        cpu_loads = [n.cpu_used / n.cpu_capacity for n in self.nodes]
        memory_loads = [n.memory_used / n.memory_capacity for n in self.nodes]
        
        cpu_variance = statistics.variance(cpu_loads) if len(cpu_loads) > 1 else 0
        memory_variance = statistics.variance(memory_loads) if len(memory_loads) > 1 else 0
        
        cpu_imbalance = max(cpu_loads) / min(cpu_loads) if min(cpu_loads) > 0 else float('inf')
        memory_imbalance = max(memory_loads) / min(memory_loads) if min(memory_loads) > 0 else float('inf')
        
        return {
            'cpu_variance': cpu_variance,
            'memory_variance': memory_variance,
            'cpu_imbalance': cpu_imbalance,
            'memory_imbalance': memory_imbalance
        }
    
    def display_load_statistics(self):
        print("\n" + "="*60)
        print("LOAD BALANCING STATISTICS")
        print("="*60)
        
        imbalance = self.calculate_load_imbalance()
        
        print(f"\nCPU Statistics:")
        cpu_loads = [(n.name, n.cpu_used) for n in self.nodes]
        for name, load in sorted(cpu_loads, key=lambda x: x[1], reverse=True):
            print(f"  {name}: {load:.1f}%")
        
        print(f"\nMemory Statistics:")
        mem_loads = [(n.name, n.memory_used, n.memory_capacity) for n in self.nodes]
        for name, used, capacity in sorted(mem_loads, key=lambda x: x[1]/x[2], reverse=True):
            print(f"  {name}: {used:.2f} GB / {capacity} GB ({used/capacity:.1%})")
        
        print(f"\nImbalance Metrics:")
        print(f"  CPU Imbalance Factor: {imbalance['cpu_imbalance']:.2f}")
        print(f"  Memory Imbalance Factor: {imbalance['memory_imbalance']:.2f}")
        print(f"  CPU Variance: {imbalance['cpu_variance']:.4f}")
        print(f"  Memory Variance: {imbalance['memory_variance']:.4f}")
        
        if imbalance['cpu_imbalance'] > 1.5:
            print(f"\n⚠️  WARNING: High CPU imbalance detected!")
        if imbalance['memory_imbalance'] > 1.5:
            print(f"⚠️  WARNING: High memory imbalance detected!")