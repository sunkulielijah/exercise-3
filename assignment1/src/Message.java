public class Message {
    private Node source;
    private Node destination;
    private String content;
    private String eventType;
    private long timestamp;
    private int sequenceNumber;
    private static int messageCounter = 0;
    
    public Message(Node source, Node destination, String content, String eventType) {
        this.source = source;
        this.destination = destination;
        this.content = content;
        this.eventType = eventType;
        this.timestamp = System.currentTimeMillis();
        this.sequenceNumber = messageCounter++;
    }
    
    public int calculateTransitTime() {
        return source.getLatency() + destination.getLatency();
    }
    
    public double getDeliveryProbability() {
        double sourceLoss = source.getPacketLoss() / 100.0;
        double destLoss = destination.getPacketLoss() / 100.0;
        return (1 - sourceLoss) * (1 - destLoss);
    }
    
    public void displayMessageInfo() {
        System.out.println("\n--- Message Details ---");
        System.out.println("Seq#: " + sequenceNumber);
        System.out.println("From: " + source.getName());
        System.out.println("To: " + destination.getName());
        System.out.println("Content: " + content);
        System.out.println("Event Type: " + eventType);
        System.out.println("Transit Time: " + calculateTransitTime() + " ms");
        System.out.printf("Delivery Probability: %.2f%%%n", getDeliveryProbability() * 100);
    }
    
    // Getters
    public Node getSource() { return source; }
    public Node getDestination() { return destination; }
    public String getContent() { return content; }
    public String getEventType() { return eventType; }
    public long getTimestamp() { return timestamp; }
    public int getSequenceNumber() { return sequenceNumber; }
}