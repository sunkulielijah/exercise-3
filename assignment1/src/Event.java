public class Event {
    private String type;
    private Node node;
    private long timestamp;
    private String status;
    
    public Event(String type, Node node, long timestamp) {
        this.type = type;
        this.node = node;
        this.timestamp = timestamp;
        this.status = "PENDING";
    }
    
    public void execute() {
        System.out.printf("Executing event [%s] on node [%s]%n", type, node.getName());
        
        switch(type) {
            case "RPCCall":
                handleRPCCall();
                break;
            case "TransactionCommit":
                handleTransactionCommit();
                break;
            case "NodeFailure":
                handleNodeFailure();
                break;
            case "Recovery":
                handleRecovery();
                break;
            default:
                System.out.println("Unknown event type: " + type);
        }
        
        this.status = "COMPLETED";
    }
    
    private void handleRPCCall() {
        System.out.println("  -> RPC call initiated, waiting for response...");
        // Simulate RPC processing time
        try {
            Thread.sleep(10);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }
    
    private void handleTransactionCommit() {
        System.out.println("  -> Transaction commit in progress...");
        System.out.println("  -> Writing to distributed log...");
        System.out.println("  -> Transaction committed successfully");
    }
    
    private void handleNodeFailure() {
        System.out.println("  -> Node failure detected!");
        System.out.println("  -> Initiating failover protocol...");
    }
    
    private void handleRecovery() {
        System.out.println("  -> Node recovery initiated");
        System.out.println("  -> Restoring state from replicas...");
        System.out.println("  -> Recovery complete");
    }
    
    // Getters
    public String getType() { return type; }
    public Node getNode() { return node; }
    public long getTimestamp() { return timestamp; }
    public String getStatus() { return status; }
}