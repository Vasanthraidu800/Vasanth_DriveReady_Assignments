class NotificationBruteForce {

    void sendNotification(String type, String message) {

        if (type.equals("EMAIL")) {
            System.out.println("Sending Email: " + message);
        } else if (type.equals("SMS")) {
            System.out.println("Sending SMS: " + message);
        } else if (type.equals("PUSH")) {
            System.out.println("Sending Push Notification: " + message);
        } else if (type.equals("WHATSAPP")) {
            System.out.println("Sending WhatsApp: " + message);
        } else if (type.equals("SLACK")) {
            System.out.println("Sending Slack: " + message);
        } else {
            System.out.println("Invalid notification type");
        }
    }

    public static void main(String[] args) {

        NotificationBruteForce n = new NotificationBruteForce();

        n.sendNotification("EMAIL", "Hello");
        n.sendNotification("SMS", "Your OTP is 1234");
        n.sendNotification("PUSH", "New message");
    }
}