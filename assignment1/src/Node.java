import java.util.*;

public class Node {
    private String name;
    private int latency;
    private int throughput;
    private double packetLoss;
    private int cpu;
    private double memory;
    private List<String> events;
    private List<Node> neighbors;
    private Queue<Message> messageQueue;
    
    public Node(String name, int latency, int throughput, double packetLoss, 
                int cpu, double memory, List<String> events) {
        this.name = name;
        this.latency = latency;
        this.throughput = throughput;
        this.packetLoss = packetLoss;
        this.cpu = cpu;
        this.memory = memory;
        this.events = events;
        this.neighbors = new ArrayList<>();
        this.messageQueue = new LinkedList<>();
    }
    
    public void addNeighbor(Node neighbor) {
        neighbors.add(neighbor);
    }
    
    public void sendMessage(Node destination, String content, String eventType) {
        Message msg = new Message(this, destination, content, eventType);
        System.out.printf("[%s] Sending message to [%s]: %s (Type: %s)%n", 
                         name, destination.getName(), content, eventType);
        
        // Simulate latency and packet loss
        if (Math.random() > packetLoss / 100.0) {
            simulateLatency();
            destination.receiveMessage(msg);
        } else {
            System.out.printf("  -> Message LOST (%.1f%% packet loss)%n", packetLoss);
        }
    }
    
    public void receiveMessage(Message msg) {
        messageQueue.add(msg);
        System.out.printf("[%s] Received message from [%s]%n", 
                         name, msg.getSource().getName());
        processMessage(msg);
    }
    
    private void processMessage(Message msg) {
        Event event = new Event(msg.getEventType(), this, System.currentTimeMillis());
        System.out.printf("[%s] Processing event: %s%n", name, event.getType());
        
        // Simulate CPU and memory usage
        double cpuLoad = cpu + (Math.random() * 10);
        double memLoad = memory * (0.8 + Math.random() * 0.4);
        System.out.printf("  -> CPU: %.1f%%, Memory: %.2f GB%n", cpuLoad, memLoad);
    }
    
    public void broadcastToNeighbors(String content, String eventType) {
        for (Node neighbor : neighbors) {
            sendMessage(neighbor, content, eventType);
        }
    }
    
    private void simulateLatency() {
        try {
            Thread.sleep(latency);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }
    
    public void displayMetrics() {
        System.out.println("\n=== Node Metrics: " + name + " ===");
        System.out.println("Latency: " + latency + " ms");
        System.out.println("Throughput: " + throughput + " Mbps");
        System.out.println("Packet Loss: " + packetLoss + "%");
        System.out.println("CPU: " + cpu + "%");
        System.out.println("Memory: " + memory + " GB");
        System.out.println("Events: " + events);
        System.out.println("Connected to " + neighbors.size() + " neighbors");
    }
    
    // Getters
    public String getName() { return name; }
    public int getLatency() { return latency; }
    public int getThroughput() { return throughput; }
    public double getPacketLoss() { return packetLoss; }
    public int getCpu() { return cpu; }
    public double getMemory() { return memory; }
    public List<String> getEvents() { return events; }
    public List<Node> getNeighbors() { return neighbors; }
}