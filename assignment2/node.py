class Node:
    def __init__(self, name, latency, throughput, packet_loss, cpu, memory, services):
        self.name = name
        self.latency = latency
        self.throughput = throughput
        self.packet_loss = packet_loss
        self.cpu_capacity = 100
        self.cpu_used = cpu
        self.memory_capacity = memory
        self.memory_used = memory * 0.6  # Initial usage
        self.services = services
        self.processes = []
    
    def get_available_cpu(self):
        return self.cpu_capacity - self.cpu_used
    
    def get_available_memory(self):
        return self.memory_capacity - self.memory_used
    
    def can_allocate(self, cpu_required, memory_required):
        return (self.get_available_cpu() >= cpu_required and 
                self.get_available_memory() >= memory_required)
    
    def allocate_process(self, process):
        if self.can_allocate(process['cpu'], process['memory']):
            self.cpu_used += process['cpu']
            self.memory_used += process['memory']
            self.processes.append(process)
            return True
        return False
    
    def get_efficiency_score(self):
        cpu_efficiency = (self.cpu_capacity - self.cpu_used) / self.cpu_capacity
        memory_efficiency = (self.memory_capacity - self.memory_used) / self.memory_capacity
        return (cpu_efficiency + memory_efficiency) / 2
    
    def get_load_factor(self):
        cpu_load = self.cpu_used / self.cpu_capacity
        memory_load = self.memory_used / self.memory_capacity
        return max(cpu_load, memory_load)
    
    def display_status(self):
        print(f"\n{'='*50}")
        print(f"Node: {self.name}")
        print(f"{'='*50}")
        print(f"Latency: {self.latency} ms")
        print(f"Throughput: {self.throughput} Mbps")
        print(f"Packet Loss: {self.packet_loss}%")
        print(f"CPU: {self.cpu_used:.1f}% / {self.cpu_capacity}% "
              f"({self.get_available_cpu():.1f}% available)")
        print(f"Memory: {self.memory_used:.2f} GB / {self.memory_capacity} GB "
              f"({self.get_available_memory():.2f} GB available)")
        print(f"Services: {', '.join(self.services)}")
        print(f"Processes Allocated: {len(self.processes)}")
        print(f"Load Factor: {self.get_load_factor():.2%}")
        
        if self.processes:
            print(f"\nAllocated Processes:")
            for i, proc in enumerate(self.processes, 1):
                print(f"  {i}. {proc['name']} - CPU: {proc['cpu']}%, "
                      f"Memory: {proc['memory']:.2f} GB")
    
    def __repr__(self):
        return f"Node({self.name}, Latency={self.latency}ms, CPU={self.cpu_used:.1f}%)"