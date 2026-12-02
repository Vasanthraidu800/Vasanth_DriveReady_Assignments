# UML / Class Diagrams

## 1. Payment Processing System

The following class diagram represents the final SOLID design for the Payment Processing System.

```mermaid
classDiagram

class PaymentMethod {
    <<interface>>
    +processPayment(double amount)
}

class PaymentValidator {
    <<interface>>
    +validatePayment(double amount)
}

class Refundable {
    <<interface>>
    +refundPayment(double amount)
}

class PaymentProvider {
    <<interface>>
    +process(PaymentMethod paymentMethod, double amount)
}

class DefaultPaymentProvider {
    +process(PaymentMethod paymentMethod, double amount)
}

class FastPaymentProvider {
    +process(PaymentMethod paymentMethod, double amount)
}

class CreditCardPayment
class UPIPayment
class CashPayment
class PayPalPayment
class WalletPayment

class PaymentProcessor {
    -PaymentMethod paymentMethod
    -PaymentValidator validator
    -PaymentProvider provider
    +makePayment(double amount)
}

class RefundProcessor {
    +refund(Refundable payment, double amount)
}

PaymentMethod <|.. CreditCardPayment
PaymentValidator <|.. CreditCardPayment
Refundable <|.. CreditCardPayment

PaymentMethod <|.. UPIPayment
PaymentValidator <|.. UPIPayment
Refundable <|.. UPIPayment

PaymentMethod <|.. CashPayment
PaymentValidator <|.. CashPayment

PaymentMethod <|.. PayPalPayment
PaymentValidator <|.. PayPalPayment
Refundable <|.. PayPalPayment

PaymentMethod <|.. WalletPayment
PaymentValidator <|.. WalletPayment
Refundable <|.. WalletPayment

PaymentProvider <|.. DefaultPaymentProvider
PaymentProvider <|.. FastPaymentProvider

PaymentProcessor --> PaymentMethod
PaymentProcessor --> PaymentValidator
PaymentProcessor --> PaymentProvider

RefundProcessor --> Refundable
```


## 2. Notification System

The following class diagram represents the final SOLID design for the Notification System.

```mermaid
classDiagram

class NotificationChannel {
    <<interface>>
    +send(String message)
}

class AttachmentSupport {
    <<interface>>
    +sendAttachment(String message, String file)
}

class RetrySupport {
    <<interface>>
    +retry(String message)
}

class NotificationProvider {
    <<interface>>
    +send(NotificationChannel channel, String message)
}

class DefaultNotificationProvider {
    +send(NotificationChannel channel, String message)
}

class BackupNotificationProvider {
    +send(NotificationChannel channel, String message)
}

class EmailNotification
class SMSNotification
class PushNotification
class WhatsAppNotification
class SlackNotification

class NotificationService {
    -NotificationChannel channel
    -NotificationProvider provider
    +sendNotification(String message)
}

NotificationChannel <|.. EmailNotification
AttachmentSupport <|.. EmailNotification
RetrySupport <|.. EmailNotification

NotificationChannel <|.. SMSNotification
RetrySupport <|.. SMSNotification

NotificationChannel <|.. PushNotification
RetrySupport <|.. PushNotification

NotificationChannel <|.. WhatsAppNotification
AttachmentSupport <|.. WhatsAppNotification

NotificationChannel <|.. SlackNotification
AttachmentSupport <|.. SlackNotification
RetrySupport <|.. SlackNotification

NotificationProvider <|.. DefaultNotificationProvider
NotificationProvider <|.. BackupNotificationProvider

NotificationService --> NotificationChannel
NotificationService --> NotificationProvider
```
