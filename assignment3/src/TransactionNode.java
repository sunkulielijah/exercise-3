import java.util.*;

public class TransactionNode {
    private String name;
    private int cpu;
    private double memory;
    private int latency;
    private int transactionsPerSec;
    private int lockPercentage;
    private List<String> services;
    private Map<Integer, Transaction> activeTransactions;
    private Set<String> heldLocks;
    
    public TransactionNode(String name, int cpu, double memory, int latency,
                          int transactionsPerSec, int lockPercentage, List<String> services) {
        this.name = name;
        this.cpu = cpu;
        this.memory = memory;
        this.latency = latency;
        this.transactionsPerSec = transactionsPerSec;
        this.lockPercentage = lockPercentage;
        this.services = services;
        this.activeTransactions = new HashMap<>();
        this.heldLocks = new HashSet<>();
    }
    
    public boolean acquireLock(String resourceId, Transaction txn) {
        // Simulate lock contention based on lock percentage
        if (Math.random() * 100 < lockPercentage) {
            System.out.printf("[%s] Lock contention on resource: %s (txn %d)%n",
                            name, resourceId, txn.getId());
            return false;
        }
        
        if (heldLocks.contains(resourceId)) {
            return false;
        }
        
        heldLocks.add(resourceId);
        System.out.printf("[%s] Lock acquired: %s by txn %d%n", 
                         name, resourceId, txn.getId());
        return true;
    }
    
    public void releaseLock(String resourceId, Transaction txn) {
        if (heldLocks.remove(resourceId)) {
            System.out.printf("[%s] Lock released: %s by txn %d%n",
                            name, resourceId, txn.getId());
        }
    }
    
    public void releaseAllLocks(Transaction txn) {
        System.out.printf("[%s] Releasing all locks for txn %d%n", name, txn.getId());
        heldLocks.clear();
    }
    
    public boolean executeTransaction(Transaction txn) {
        activeTransactions.put(txn.getId(), txn);
        
        System.out.printf("[%s] Executing transaction %d...%n", name, txn.getId());
        
        // Simulate transaction processing time
        try {
            Thread.sleep(latency);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            return false;
        }
        
        // Check if transaction can proceed (simulate lock availability)
        if (Math.random() * 100 < lockPercentage) {
            System.out.printf("[%s] Transaction %d blocked by locks%n", name, txn.getId());
            return false;
        }
        
        activeTransactions.remove(txn.getId());
        return true;
    }
    
    public int getTransactionLoad() {
        return activeTransactions.size();
    }
    
    public double getEffectiveThroughput() {
        // Account for lock contention reducing throughput
        return transactionsPerSec * (1 - lockPercentage / 100.0);
    }
    
    public void displayMetrics() {
        System.out.println("\n=== Node: " + name + " ===");
        System.out.println("CPU: " + cpu + "%");
        System.out.println("Memory: " + memory + " GB");
        System.out.println("Latency: " + latency + " ms");
        System.out.println("Transactions/sec: " + transactionsPerSec);
        System.out.println("Lock Contention: " + lockPercentage + "%");
        System.out.printf("Effective Throughput: %.1f trans/sec%n", getEffectiveThroughput());
        System.out.println("Services: " + services);
        System.out.println("Active Transactions: " + activeTransactions.size());
        System.out.println("Held Locks: " + heldLocks.size());
    }
    
    // Getters
    public String getName() { return name; }
    public int getCpu() { return cpu; }
    public double getMemory() { return memory; }
    public int getLatency() { return latency; }
    public int getTransactionsPerSec() { return transactionsPerSec; }
    public int getLockPercentage() { return lockPercentage; }
    public List<String> getServices() { return services; }
    public Map<Integer, Transaction> getActiveTransactions() { return activeTransactions; }
}

class Transaction {
    private static int counter = 0;
    private int id;
    private String state;
    private List<String> requiredResources;
    private Set<String> waitingFor;
    private long startTime;
    
    public Transaction(List<String> resources) {
        this.id = counter++;
        this.state = "INIT";
        this.requiredResources = new ArrayList<>(resources);
        this.waitingFor = new HashSet<>();
        this.startTime = System.currentTimeMillis();
    }
    
    public void setState(String state) {
        this.state = state;
        System.out.printf("Transaction %d: %s%n", id, state);
    }
    
    public long getAge() {
        return System.currentTimeMillis() - startTime;
    }
    
    public void addWaitingFor(String resource) {
        waitingFor.add(resource);
    }
    
    public void clearWaitingFor() {
        waitingFor.clear();
    }
    
    // Getters
    public int getId() { return id; }
    public String getState() { return state; }
    public List<String> getRequiredResources() { return requiredResources; }
    public Set<String> getWaitingFor() { return waitingFor; }
}