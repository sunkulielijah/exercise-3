import java.util.*;

public class TwoPhaseCommit {
    private TransactionNode coordinator;
    private List<TransactionNode> participants;
    private int successfulCommits;
    private int failedCommits;
    
    public TwoPhaseCommit(TransactionNode coordinator, List<TransactionNode> participants) {
        this.coordinator = coordinator;
        this.participants = participants;
        this.successfulCommits = 0;
        this.failedCommits = 0;
    }
    
    public boolean executeTransaction(Transaction txn) {
        System.out.println("\n" + "=".repeat(60));
        System.out.printf("Starting 2PC for Transaction %d%n", txn.getId());
        System.out.println("=".repeat(60));
        
        // Phase 1: Prepare
        txn.setState("PREPARE");
        boolean phase1Result = preparePhase(txn);
        
        if (!phase1Result) {
            // Abort transaction
            abortTransaction(txn);
            failedCommits++;
            return false;
        }
        
        // Phase 2: Commit
        txn.setState("COMMIT");
        boolean phase2Result = commitPhase(txn);
        
        if (phase2Result) {
            txn.setState("COMMITTED");
            successfulCommits++;
            System.out.println("✓ Transaction committed successfully");
        } else {
            abortTransaction(txn);
            failedCommits++;
        }
        
        return phase2Result;
    }
    
    private boolean preparePhase(Transaction txn) {
        System.out.println("\n--- Phase 1: PREPARE ---");
        
        Map<TransactionNode, Boolean> votes = new HashMap<>();
        
        // Coordinator prepares
        System.out.printf("[%s] Coordinator preparing...%n", coordinator.getName());
        boolean coordVote = coordinator.executeTransaction(txn);
        votes.put(coordinator, coordVote);
        
        // Request votes from all participants
        for (TransactionNode participant : participants) {
            System.out.printf("[%s] Requesting vote...%n", participant.getName());
            boolean vote = participant.executeTransaction(txn);
            votes.put(participant, vote);
            
            if (vote) {
                System.out.printf("[%s] → VOTE_YES%n", participant.getName());
            } else {
                System.out.printf("[%s] → VOTE_NO (Lock contention)%n", 
                                participant.getName());
            }
        }
        
        // Check if all voted YES
        boolean allYes = votes.values().stream().allMatch(v -> v);
        
        if (allYes) {
            System.out.println("\n✓ All participants voted YES");
        } else {
            System.out.println("\n✗ Not all participants voted YES - ABORT");
        }
        
        return allYes;
    }
    
    private boolean commitPhase(Transaction txn) {
        System.out.println("\n--- Phase 2: COMMIT ---");
        
        try {
            // Coordinator commits
            System.out.printf("[%s] Coordinator committing...%n", coordinator.getName());
            Thread.sleep(coordinator.getLatency() / 2);
            
            // Instruct all participants to commit
            for (TransactionNode participant : participants) {
                System.out.printf("[%s] Sending COMMIT command...%n", 
                                participant.getName());
                Thread.sleep(participant.getLatency() / 2);
                System.out.printf("[%s] → ACK_COMMIT%n", participant.getName());
            }
            
            return true;
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            return false;
        }
    }
    
    private void abortTransaction(Transaction txn) {
        System.out.println("\n--- ABORT Transaction ---");
        txn.setState("ABORTED");
        
        System.out.printf("[%s] Coordinator aborting...%n", coordinator.getName());
        coordinator.releaseAllLocks(txn);
        
        for (TransactionNode participant : participants) {
            System.out.printf("[%s] Sending ABORT command...%n", participant.getName());
            participant.releaseAllLocks(txn);
        }
    }
    
    public void displayStatistics() {
        System.out.println("\n" + "=".repeat(60));
        System.out.println("2PC STATISTICS");
        System.out.println("=".repeat(60));
        System.out.println("Successful Commits: " + successfulCommits);
        System.out.println("Failed Commits: " + failedCommits);
        
        int total = successfulCommits + failedCommits;
        if (total > 0) {
            double successRate = (successfulCommits / (double) total) * 100;
            System.out.printf("Success Rate: %.1f%%%n", successRate);
        }
    }
    
    // Getters
    public int getSuccessfulCommits() { return successfulCommits; }
    public int getFailedCommits() { return failedCommits; }
}