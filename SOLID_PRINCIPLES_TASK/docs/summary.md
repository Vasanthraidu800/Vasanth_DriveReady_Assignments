# SOLID Principles Summary

This project applies SOLID principles to two independent systems: a Payment Processing System and a Notification System. Each starts with a brute-force design and then separates responsibilities only where a real design problem exists.

## Payment Processing System

### Brute-force problems
`PaymentBruteForce` combines payment processing, validation, refunds and payment-type conditionals in one class. Adding a payment method requires modifying the class.

### Final abstractions
- `PaymentMethod` - payment processing
- `PaymentValidator` - validation
- `Refundable` - refund capability
- `PaymentProvider` - provider abstraction
- `PaymentProcessor` - coordinates the injected abstractions
- `RefundProcessor` - handles refundable payments

`CashPayment` does not implement `Refundable`, demonstrating interface segregation and safe capability modeling.

## Notification System

### Brute-force problems
`NotificationBruteForce` combines all channel logic in a conditional method. Adding a channel requires modifying the existing implementation.

### Final abstractions
- `NotificationChannel` - normal sending
- `AttachmentSupport` - optional attachment capability
- `RetrySupport` - optional retry capability
- `NotificationProvider` - provider abstraction
- `NotificationService` - coordinates injected abstractions

Email, SMS, Push, WhatsApp and Slack are separate implementations. Optional capabilities are represented by small interfaces instead of one large interface.

## Main SOLID Lessons

- SRP: separate responsibilities that have different reasons to change.
- OCP: add new implementations instead of extending a large conditional class.
- LSP: model capabilities so unsupported operations are not required.
- ISP: prefer focused interfaces over large interfaces.
- DIP: high-level services depend on abstractions.
- Dependency Injection: supply concrete dependencies from outside the service.
