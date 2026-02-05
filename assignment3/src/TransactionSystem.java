import java.util.*;

public class TransactionSystem {
    private List<TransactionNode> nodes;
    private DeadlockDetector deadlockDetector;
    private TwoPhaseCommit twoPC;
    
    public TransactionSystem() {
        nodes = new ArrayList<>();
        deadlockDetector = new DeadlockDetector();
        initializeNodes();
    }
    
    private void initializeNodes() {
        nodes.add(new TransactionNode("Edge1", 45, 4, 12, 120, 5,
                Arrays.asList("RPC", "EventOrdering")));
        nodes.add(new TransactionNode("Edge2", 50, 4.5, 15, 100, 8,
                Arrays.asList("RPC", "NodeFailureRecovery")));
        nodes.add(new TransactionNode("Core1", 60, 8, 8, 250, 12,
                Arrays.asList("2PC/3PC", "TransactionCommit")));
        nodes.add(new TransactionNode("Core2", 55, 7.5, 10, 230, 10,
                Arrays.asList("DeadlockDetection", "LoadBalancing")));
        nodes.add(new TransactionNode("Cloud1", 70, 16, 20, 300, 15,
                Arrays.asList("DistributedSharedMemory", "Analytics")));
    }
    
    public void analyzeBottlenecks() {
        System.out.println("\n" + "=".repeat(60));
        System.out.println("TRANSACTION BOTTLENECK ANALYSIS");
        System.out.println("=".repeat(60));
        
        // Find minimum throughput
        TransactionNode minThroughputNode = nodes.stream()
            .min(Comparator.comparingInt(TransactionNode::getTransactionsPerSec))
            .orElse(null);
        
        // Find maximum lock contention
        TransactionNode maxLockNode = nodes.stream()
            .max(Comparator.comparingInt(TransactionNode::getLockPercentage))
            .orElse(null);
        
        // Find highest latency
        TransactionNode maxLatencyNode = nodes.stream()
            .max(Comparator.comparingInt(TransactionNode::getLatency))
            .orElse(null);
        
        System.out.println("\n1. THROUGHPUT BOTTLENECK:");
        double avgThroughput = nodes.stream()
            .mapToInt(TransactionNode::getTransactionsPerSec)
            .average()
            .orElse(0);
        
        for (TransactionNode node : nodes) {
            int throughput = node.getTransactionsPerSec();
            double variance = ((throughput - avgThroughput) / avgThroughput) * 100;
            String indicator = (node == minThroughputNode) ? " ← BOTTLENECK" : "";
            System.out.printf("%s: %d trans/sec (%.1f%% vs avg)%s%n",
                            node.getName(), throughput, variance, indicator);
        }
        
        System.out.printf("\n🔴 PRIMARY BOTTLENECK: %s%n", minThroughputNode.getName());
        System.out.printf("   System throughput limited to: %d trans/sec%n",
                        minThroughputNode.getTransactionsPerSec());
        System.out.printf("   Utilization: %.1f%%%n",
                        (minThroughputNode.getTransactionsPerSec() / 
                         (double) Collections.max(nodes, 
                         Comparator.comparingInt(TransactionNode::getTransactionsPerSec))
                         .getTransactionsPerSec()) * 100);
        
        System.out.println("\n2. LOCK CONTENTION ANALYSIS:");
        for (TransactionNode node : nodes) {
            int locks = node.getLockPercentage();
            String indicator = (node == maxLockNode) ? " ← HIGHEST" : "";
            System.out.printf("%s: %d%% lock contention%s%n",
                            node.getName(), locks, indicator);
        }
        
        System.out.printf("\n🟡 LOCK CONTENTION ISSUE: %s%n", maxLockNode.getName());
        System.out.printf("   Lock contention: %d%%%n", maxLockNode.getLockPercentage());
        System.out.printf("   Blocked transactions: %.1f trans/sec%n",
                        maxLockNode.getTransactionsPerSec() * 
                        maxLockNode.getLockPercentage() / 100.0);
        
        System.out.println("\n3. LATENCY IMPACT:");
        for (TransactionNode node : nodes) {
            double effectiveThroughput = node.getEffectiveThroughput();
            System.out.printf("%s: %d ms latency, effective throughput: %.1f trans/sec%n",
                            node.getName(), node.getLatency(), effectiveThroughput);
        }
        
        System.out.println("\n" + "=".repeat(60));
    }
    
    public void simulateDeadlock() {
        System.out.println("\n" + "=".repeat(60));
        System.out.println("DEADLOCK SIMULATION");
        System.out.println("=".repeat(60));
        
        // Create transactions with conflicting resource requirements
        Transaction t1 = new Transaction(Arrays.asList("R1", "R2"));
        Transaction t2 = new Transaction(Arrays.asList("R2", "R3"));
        Transaction t3 = new Transaction(Arrays.asList("R3", "R1"));
        
        deadlockDetector.addTransaction(t1);
        deadlockDetector.addTransaction(t2);
        deadlockDetector.addTransaction(t3);
        
        System.out.println("\nCreating circular wait condition...");
        System.out.println("T1 holds R1, waits for R2");
        System.out.println("T2 holds R2, waits for R3");
        System.out.println("T3 holds R3, waits for R1");
        
        // Build wait-for graph to create deadlock
        deadlockDetector.addWaitEdge(1, 2);  // T1 waits for T2
        deadlockDetector.addWaitEdge(2, 3);  // T2 waits for T3
        deadlockDetector.addWaitEdge(3, 1);  // T3 waits for T1 (creates cycle)
        
        deadlockDetector.displayWaitForGraph();
        
        // Detect deadlocks
        System.out.println("\nRunning deadlock detection...");
        List<List<Integer>> deadlocks = deadlockDetector.detectDeadlocks();
        
        if (!deadlocks.isEmpty()) {
            for (List<Integer> cycle : deadlocks) {
                deadlockDetector.resolveDeadlock(cycle);
            }
        } else {
            System.out.println("No deadlocks detected");
        }
        
        System.out.println("\n" + "=".repeat(60));
    }
    
    public void simulate2PC() {
        System.out.println("\n" + "=".repeat(60));
        System.out.println("TWO-PHASE COMMIT PROTOCOL SIMULATION");
        System.out.println("=".repeat(60));
        
        // Use Core1 as coordinator, others as participants
        TransactionNode coordinator = nodes.get(2);  // Core1
        List<TransactionNode> participants = Arrays.asList(
            nodes.get(0),  // Edge1
            nodes.get(1),  // Edge2
            nodes.get(3)   // Core2
        );
        
        twoPC = new TwoPhaseCommit(coordinator, participants);
        
        // Simulate multiple transactions
        int numTransactions = 5;
        System.out.printf("\nSimulating %d transactions using 2PC...%n", numTransactions);
        
        for (int i = 0; i < numTransactions; i++) {
            Transaction txn = new Transaction(Arrays.asList("R" + i, "R" + (i+1)));
            boolean success = twoPC.executeTransaction(txn);
            
            try {
                Thread.sleep(200);  // Delay between transactions
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
        }
        
        twoPC.displayStatistics();
    }
    
    public void displayNodeMetrics() {
        System.out.println("\n" + "=".repeat(60));
        System.out.println("NODE METRICS");
        System.out.println("=".repeat(60));
        
        for (TransactionNode node : nodes) {
            node.displayMetrics();
        }
    }
    
    public static void main(String[] args) {
        System.out.println("╔" + "=".repeat(58) + "╗");
        System.out.println("║  TRANSACTION & CONCURRENCY CONTROL - ASSIGNMENT 3     ║");
        System.out.println("╚" + "=".repeat(58) + "╝");
        
        TransactionSystem system = new TransactionSystem();
        
        // Display node metrics
        system.displayNodeMetrics();
        
        // (a) Analyze bottlenecks
        system.analyzeBottlenecks();
        
        // (b) Simulate 2PC protocol
        system.simulate2PC();
        
        // (c) Demonstrate deadlock detection and resolution
        system.simulateDeadlock();
        
        System.out.println("\n✓ All simulations completed successfully!");
    }
}