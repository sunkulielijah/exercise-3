import java.util.*;

public class DistributedSystem {
    private List<Node> nodes;
    
    public DistributedSystem() {
        nodes = new ArrayList<>();
        initializeNetwork();
    }
    
    private void initializeNetwork() {
        // Create nodes from dataset
        Node edge1 = new Node("Edge1", 12, 500, 0.2, 40, 4.0, 
                             Arrays.asList("RPCCall", "TransactionCommit"));
        Node edge2 = new Node("Edge2", 15, 480, 0.5, 45, 4.5, 
                             Arrays.asList("RPCCall", "NodeFailure"));
        Node core1 = new Node("Core1", 8, 1000, 0.1, 60, 8.0, 
                             Arrays.asList("TransactionCommit"));
        Node core2 = new Node("Core2", 10, 950, 0.2, 55, 7.5, 
                             Arrays.asList("NodeFailure", "Recovery"));
        Node cloud1 = new Node("Cloud1", 20, 1200, 0.3, 70, 16.0, 
                              Arrays.asList("RPCCall", "NodeFailure"));
        
        // Build hierarchical topology
        edge1.addNeighbor(core1);
        edge1.addNeighbor(core2);
        edge2.addNeighbor(core1);
        edge2.addNeighbor(core2);
        core1.addNeighbor(cloud1);
        core2.addNeighbor(cloud1);
        core1.addNeighbor(core2);  // Redundant path
        
        nodes.addAll(Arrays.asList(edge1, edge2, core1, core2, cloud1));
    }
    
    public void analyzeBottlenecks() {
        System.out.println("\n" + "=".repeat(60));
        System.out.println("PERFORMANCE BOTTLENECK ANALYSIS");
        System.out.println("=".repeat(60));
        
        // Latency Analysis
        System.out.println("\n1. LATENCY ANALYSIS:");
        int totalLatency = 0;
        Node maxLatencyNode = null;
        int maxLatency = 0;
        
        for (Node node : nodes) {
            totalLatency += node.getLatency();
            if (node.getLatency() > maxLatency) {
                maxLatency = node.getLatency();
                maxLatencyNode = node;
            }
        }
        
        double avgLatency = totalLatency / (double) nodes.size();
        System.out.printf("Average Latency: %.2f ms%n", avgLatency);
        System.out.printf("BOTTLENECK: %s with %d ms (%.1f%% above average)%n", 
                         maxLatencyNode.getName(), maxLatency, 
                         ((maxLatency - avgLatency) / avgLatency * 100));
        
        // Throughput Analysis
        System.out.println("\n2. THROUGHPUT ANALYSIS:");
        int minThroughput = Integer.MAX_VALUE;
        Node minThroughputNode = null;
        
        for (Node node : nodes) {
            if (node.getThroughput() < minThroughput) {
                minThroughput = node.getThroughput();
                minThroughputNode = node;
            }
        }
        
        System.out.printf("System Throughput Limited to: %d Mbps%n", minThroughput);
        System.out.printf("BOTTLENECK: %s (%.1f%% of max capacity)%n", 
                         minThroughputNode.getName(), 
                         (minThroughput / 1200.0 * 100));
        
        // Packet Loss Analysis
        System.out.println("\n3. PACKET LOSS ANALYSIS:");
        double maxLoss = 0;
        Node maxLossNode = null;
        
        for (Node node : nodes) {
            if (node.getPacketLoss() > maxLoss) {
                maxLoss = node.getPacketLoss();
                maxLossNode = node;
            }
        }
        
        System.out.printf("BOTTLENECK: %s with %.1f%% packet loss%n", 
                         maxLossNode.getName(), maxLoss);
        
        // CPU Analysis
        System.out.println("\n4. CPU UTILIZATION ANALYSIS:");
        int totalCPU = 0;
        Node maxCPUNode = null;
        int maxCPU = 0;
        
        for (Node node : nodes) {
            totalCPU += node.getCpu();
            if (node.getCpu() > maxCPU) {
                maxCPU = node.getCpu();
                maxCPUNode = node;
            }
        }
        
        System.out.printf("Average CPU: %.1f%%%n", totalCPU / (double) nodes.size());
        System.out.printf("BOTTLENECK: %s at %d%% (Risk of saturation)%n", 
                         maxCPUNode.getName(), maxCPU);
        
        System.out.println("\n" + "=".repeat(60));
    }
    
    public void simulateMessagePassing() {
        System.out.println("\n" + "=".repeat(60));
        System.out.println("MESSAGE PASSING SIMULATION");
        System.out.println("=".repeat(60) + "\n");
        
        Node edge1 = nodes.get(0);
        Node core1 = nodes.get(2);
        Node cloud1 = nodes.get(4);
        
        // Simulate RPC Call from Edge to Cloud through Core
        System.out.println("Scenario 1: RPC Call (Edge1 -> Core1 -> Cloud1)");
        edge1.sendMessage(core1, "RPC Request: getData()", "RPCCall");
        try { Thread.sleep(100); } catch (InterruptedException e) {}
        
        core1.sendMessage(cloud1, "Forwarded RPC Request", "RPCCall");
        try { Thread.sleep(100); } catch (InterruptedException e) {}
        
        System.out.println("\nScenario 2: Transaction Commit");
        core1.sendMessage(edge1, "Prepare to Commit Transaction #12345", "TransactionCommit");
        try { Thread.sleep(100); } catch (InterruptedException e) {}
        
        System.out.println("\nScenario 3: Node Failure Detection");
        Node edge2 = nodes.get(1);
        edge2.sendMessage(core1, "Health Check Failed", "NodeFailure");
        try { Thread.sleep(100); } catch (InterruptedException e) {}
        
        System.out.println("\n" + "=".repeat(60));
    }
    
    public void displayNetworkTopology() {
        System.out.println("\n" + "=".repeat(60));
        System.out.println("NETWORK TOPOLOGY");
        System.out.println("=".repeat(60));
        
        for (Node node : nodes) {
            node.displayMetrics();
        }
    }
    
    public static void main(String[] args) {
        System.out.println("╔" + "═".repeat(58) + "╗");
        System.out.println("║  DISTRIBUTED SYSTEM SIMULATION - ASSIGNMENT 1          ║");
        System.out.println("╚" + "═".repeat(58) + "╝");
        
        DistributedSystem system = new DistributedSystem();
        
        // Display network topology
        system.displayNetworkTopology();
        
        // Analyze bottlenecks
        system.analyzeBottlenecks();
        
        // Simulate message passing
        system.simulateMessagePassing();
        
        System.out.println("\nSimulation completed successfully!");
    }
}