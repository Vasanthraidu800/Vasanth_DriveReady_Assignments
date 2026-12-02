# SOLID Principles Task

This project demonstrates the application of SOLID principles to two software systems:

1. Payment Processing System
2. Notification System

---

## 1. Payment Processing System

The Payment Processing System demonstrates the redesign of a simple payment system using SOLID principles.

### Supported Payment Methods

- Credit Card
- UPI
- Cash
- PayPal
- Wallet

### Features

- Payment processing
- Payment validation
- Refund handling
- Multiple payment providers
- Replaceable processing logic

### Source Code

- `payment/PaymentBruteForce.java`
- `payment/PaymentSOLID.java`

### Documentation

- [Payment Processing Documentation](docs/task1.md)

---

## 2. Notification System

The Notification System demonstrates the redesign of a simple notification service using SOLID principles.

### Supported Notification Channels

- Email
- SMS
- Push Notification
- WhatsApp
- Slack

### Features

- Notification sending
- Attachment support
- Retry support
- Multiple notification providers
- Provider switching

### Source Code

- `notification/NotificationBruteForce.java`
- `notification/NotificationSOLID.java`

### Documentation

- [Notification System Documentation](docs/task2.md)

---

## SOLID Principles

The project demonstrates:

- **S - Single Responsibility Principle**
- **O - Open/Closed Principle**
- **L - Liskov Substitution Principle**
- **I - Interface Segregation Principle**
- **D - Dependency Inversion Principle**
- **Dependency Injection**

---

## Documentation

- [Payment Processing](docs/task1.md)
- [Notification System](docs/task2.md)
- [UML / Class Diagrams](docs/uml-diagrams.md)
- [SOLID Summary](docs/summary.md)

---

## Project Structure

```text
SOLID_PRINCIPLES_TASK
│
├── payment
│   ├── PaymentBruteForce.java
│   └── PaymentSOLID.java
│
├── notification
│   ├── NotificationBruteForce.java
│   └── NotificationSOLID.java
│
├── docs
│   ├── task1.md
│   ├── task2.md
│   ├── uml-diagrams.md
│   └── summary.md
│
└── README.md
```
