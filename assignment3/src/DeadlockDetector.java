import java.util.*;

public class DeadlockDetector {
    private Map<Integer, Set<Integer>> waitForGraph;
    private Map<Integer, Transaction> transactions;
    
    public DeadlockDetector() {
        this.waitForGraph = new HashMap<>();
        this.transactions = new HashMap<>();
    }
    
    public void addTransaction(Transaction txn) {
        transactions.put(txn.getId(), txn);
        waitForGraph.putIfAbsent(txn.getId(), new HashSet<>());
    }
    
    public void addWaitEdge(int waitingTxn, int holdingTxn) {
        waitForGraph.computeIfAbsent(waitingTxn, k -> new HashSet<>()).add(holdingTxn);
        System.out.printf("Wait-For Edge: T%d → T%d%n", waitingTxn, holdingTxn);
    }
    
    public void removeWaitEdge(int waitingTxn, int holdingTxn) {
        Set<Integer> edges = waitForGraph.get(waitingTxn);
        if (edges != null) {
            edges.remove(holdingTxn);
        }
    }
    
    public List<List<Integer>> detectDeadlocks() {
        List<List<Integer>> cycles = new ArrayList<>();
        Set<Integer> visited = new HashSet<>();
        Set<Integer> recStack = new HashSet<>();
        List<Integer> path = new ArrayList<>();
        
        for (Integer txnId : waitForGraph.keySet()) {
            if (!visited.contains(txnId)) {
                detectCyclesUtil(txnId, visited, recStack, path, cycles);
            }
        }
        
        return cycles;
    }
    
    private boolean detectCyclesUtil(Integer txnId, Set<Integer> visited,
                                     Set<Integer> recStack, List<Integer> path,
                                     List<List<Integer>> cycles) {
        visited.add(txnId);
        recStack.add(txnId);
        path.add(txnId);
        
        Set<Integer> neighbors = waitForGraph.getOrDefault(txnId, new HashSet<>());
        
        for (Integer neighbor : neighbors) {
            if (!visited.contains(neighbor)) {
                if (detectCyclesUtil(neighbor, visited, recStack, path, cycles)) {
                    return true;
                }
            } else if (recStack.contains(neighbor)) {
                // Cycle detected
                int cycleStart = path.indexOf(neighbor);
                List<Integer> cycle = new ArrayList<>(path.subList(cycleStart, path.size()));
                cycle.add(neighbor);
                cycles.add(cycle);
                return true;
            }
        }
        
        recStack.remove(txnId);
        path.remove(path.size() - 1);
        return false;
    }
    
    public Transaction selectVictim(List<Integer> cycle) {
        // Victim selection strategy: Choose youngest transaction (lowest cost)
        Transaction victim = null;
        long minAge = Long.MAX_VALUE;
        
        for (Integer txnId : cycle) {
            Transaction txn = transactions.get(txnId);
            if (txn != null && txn.getAge() < minAge) {
                minAge = txn.getAge();
                victim = txn;
            }
        }
        
        return victim;
    }
    
    public void resolveDeadlock(List<Integer> cycle) {
        System.out.println("\n⚠️  DEADLOCK DETECTED!");
        System.out.print("Cycle: ");
        for (int i = 0; i < cycle.size(); i++) {
            System.out.print("T" + cycle.get(i));
            if (i < cycle.size() - 1) System.out.print(" → ");
        }
        System.out.println();
        
        Transaction victim = selectVictim(cycle);
        if (victim != null) {
            System.out.printf("Selected victim: T%d (age: %dms)%n", 
                            victim.getId(), victim.getAge());
            
            // Abort victim transaction
            abortTransaction(victim);
            
            // Remove all wait edges for victim
            waitForGraph.remove(victim.getId());
            for (Set<Integer> edges : waitForGraph.values()) {
                edges.remove(victim.getId());
            }
            
            System.out.println("✓ Deadlock resolved");
        }
    }
    
    private void abortTransaction(Transaction txn) {
        System.out.printf("Aborting transaction T%d...%n", txn.getId());
        txn.setState("ABORTED");
        txn.clearWaitingFor();
        transactions.remove(txn.getId());
    }
    
    public void displayWaitForGraph() {
        System.out.println("\n=== Wait-For Graph ===");
        if (waitForGraph.isEmpty()) {
            System.out.println("(empty)");
            return;
        }
        
        for (Map.Entry<Integer, Set<Integer>> entry : waitForGraph.entrySet()) {
            if (!entry.getValue().isEmpty()) {
                System.out.printf("T%d waits for: ", entry.getKey());
                for (Integer waiting : entry.getValue()) {
                    System.out.printf("T%d ", waiting);
                }
                System.out.println();
            }
        }
    }
    
    public int getGraphSize() {
        return waitForGraph.size();
    }
    
    public int getEdgeCount() {
        return waitForGraph.values().stream()
                          .mapToInt(Set::size)
                          .sum();
    }
}