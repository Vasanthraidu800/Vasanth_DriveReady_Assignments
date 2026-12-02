# Task 1 - Payment Processing System

## 1. Problem Statement

The system is an e-commerce payment processing system.

Initially, the system supports:

- Credit Card
- UPI
- Cash

The initial design uses a single Payment class that handles:

- Payment processing
- Payment validation
- Payment refunds

The system is later extended to support:

- PayPal
- Wallet
- Different refund requirements
- Different validation mechanisms
- Multiple payment providers
- Replaceable payment processing logic

The original design becomes difficult to maintain as new requirements are added.

---

## 2. Step 1 - Brute Force Implementation

The initial implementation uses a single class called `PaymentBruteForce`.

It uses if-else conditions to identify the payment type.

The class is responsible for:

- Processing payments
- Validating payments
- Processing refunds

Payment types supported:

- Credit Card
- UPI
- Cash
- PayPal
- Wallet

### Source File

`payment/PaymentBruteForce.java`

---

## 3. Step 2 - Problems Identified

### 3.1 Single Responsibility Principle - SRP

`PaymentBruteForce` handles multiple responsibilities:

- Payment processing
- Payment validation
- Payment refunds

Therefore, the class has more than one reason to change.

---

### 3.2 Open/Closed Principle - OCP

Whenever a new payment method is introduced, the existing `PaymentBruteForce` class must be modified.

For example, adding a new payment method requires adding another if-else condition.

Therefore, the class is not easily extendable without modification.

---

### 3.3 Liskov Substitution Principle - LSP

Not every payment method necessarily supports every operation.

For example, Cash may not support refunds.

Therefore, forcing every payment type to support refund operations can create an incorrect abstraction.

---

### 3.4 Interface Segregation Principle - ISP

A single large payment interface containing processing, validation and refund methods could force payment implementations to depend on methods they do not require.

For example, a payment method that does not support refunds should not be forced to implement a refund operation.

---

### 3.5 Dependency Inversion Principle - DIP

The main payment logic should depend on abstractions instead of directly depending on concrete implementations and conditional logic.

---

### 3.6 Dependency Injection

The payment processor should receive its required dependencies from outside instead of creating concrete implementations internally.

---

## 4. Step 3 - SRP Redesign

The responsibilities are separated into smaller abstractions.

### PaymentMethod

Responsible for payment processing.

### PaymentValidator

Responsible for payment validation.

### Refundable

Responsible for refund operations.

This gives each abstraction a focused responsibility.

---

## 5. Step 4 - OCP Redesign

Each payment method is implemented as a separate class.

The implementations include:

- `CreditCardPayment`
- `UPIPayment`
- `CashPayment`
- `PayPalPayment`
- `WalletPayment`

A new payment method can be added by creating a new implementation instead of modifying `PaymentProcessor`.

---

## 6. Step 5 - LSP Redesign

Refund functionality is separated using the `Refundable` interface.

Payment methods that support refunds implement `Refundable`.

The following payment methods support refunds:

- Credit Card
- UPI
- PayPal
- Wallet

`CashPayment` does not implement `Refundable`.

Therefore, `CashPayment` is not forced to provide an unsupported refund operation.

---

## 7. Step 6 - ISP Redesign

Instead of creating one large payment interface, smaller interfaces are used:

- `PaymentMethod`
- `PaymentValidator`
- `Refundable`

Each payment class implements only the interfaces it requires.

For example:

`CashPayment` implements:

- `PaymentMethod`
- `PaymentValidator`

It does not implement:

- `Refundable`

This prevents unsupported operations from being forced onto payment classes.

---

## 8. Step 7 - DIP Redesign

`PaymentProcessor` depends on abstractions instead of concrete payment implementations.

It depends on:

- `PaymentMethod`
- `PaymentValidator`
- `PaymentProvider`

This reduces coupling between the processor and individual payment implementations.

---

## 9. Step 8 - Dependency Injection

`PaymentProcessor` receives its dependencies through its constructor.

Example:

```java
PaymentProcessor processor =
        new PaymentProcessor(
                upi,
                upi,
                new DefaultPaymentProvider()
        );
```
