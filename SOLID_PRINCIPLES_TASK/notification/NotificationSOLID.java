interface NotificationChannel {
    void send(String message);
}

interface AttachmentSupport {
    void sendAttachment(String message, String file);
}

interface RetrySupport {
    void retry(String message);
}

class EmailNotification implements NotificationChannel, AttachmentSupport, RetrySupport {

    public void send(String message) {
        System.out.println("Sending Email: " + message);
    }

    public void sendAttachment(String message, String file) {
        System.out.println("Sending Email with attachment: " + file);
    }

    public void retry(String message) {
        System.out.println("Retrying Email: " + message);
    }
}

class SMSNotification implements NotificationChannel, RetrySupport {

    public void send(String message) {
        System.out.println("Sending SMS: " + message);
    }

    public void retry(String message) {
        System.out.println("Retrying SMS: " + message);
    }
}

class PushNotification implements NotificationChannel, RetrySupport {

    public void send(String message) {
        System.out.println("Sending Push Notification: " + message);
    }

    public void retry(String message) {
        System.out.println("Retrying Push Notification: " + message);
    }
}

class WhatsAppNotification implements NotificationChannel, AttachmentSupport {

    public void send(String message) {
        System.out.println("Sending WhatsApp: " + message);
    }

    public void sendAttachment(String message, String file) {
        System.out.println("Sending WhatsApp attachment: " + file);
    }
}

class SlackNotification implements NotificationChannel, AttachmentSupport, RetrySupport {

    public void send(String message) {
        System.out.println("Sending Slack: " + message);
    }

    public void sendAttachment(String message, String file) {
        System.out.println("Sending Slack attachment: " + file);
    }

    public void retry(String message) {
        System.out.println("Retrying Slack: " + message);
    }
}

interface NotificationProvider {
    void send(NotificationChannel channel, String message);
}

class DefaultNotificationProvider implements NotificationProvider {

    public void send(NotificationChannel channel, String message) {
        System.out.println("Default provider");
        channel.send(message);
    }
}

class BackupNotificationProvider implements NotificationProvider {

    public void send(NotificationChannel channel, String message) {
        System.out.println("Backup provider");
        channel.send(message);
    }
}

class NotificationService {

    private NotificationChannel channel;
    private NotificationProvider provider;

    NotificationService(
            NotificationChannel channel,
            NotificationProvider provider) {
        this.channel = channel;
        this.provider = provider;
    }

    void sendNotification(String message) {
        provider.send(channel, message);
    }
}

public class NotificationSOLID {

    public static void main(String[] args) {

        NotificationService email = new NotificationService(
                new EmailNotification(),
                new DefaultNotificationProvider());

        email.sendNotification("Welcome to our application");

        NotificationService sms = new NotificationService(
                new SMSNotification(),
                new DefaultNotificationProvider());

        sms.sendNotification("Your OTP is 1234");

        NotificationService push = new NotificationService(
                new PushNotification(),
                new DefaultNotificationProvider());

        push.sendNotification("You have a new message");

        NotificationService whatsapp = new NotificationService(
                new WhatsAppNotification(),
                new BackupNotificationProvider());

        whatsapp.sendNotification("Hello from WhatsApp");

        NotificationService slack = new NotificationService(
                new SlackNotification(),
                new DefaultNotificationProvider());

        slack.sendNotification("Build completed successfully");

        System.out.println();
        System.out.println("Switching provider...");

        NotificationService switched = new NotificationService(
                new EmailNotification(),
                new BackupNotificationProvider());

        switched.sendNotification("Provider switched successfully");
    }
}