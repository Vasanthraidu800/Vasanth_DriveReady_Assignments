# Task 2 - Notification System

## 1. Problem Statement

The initial notification service handles Email, SMS and Push Notification using conditional logic. The new requirements add WhatsApp, Slack, different configurations, attachments for some channels, retry support for some channels, provider switching and extension without modifying existing notification implementations.

## 2. Step 1 - Brute Force Design

`NotificationBruteForce` keeps notification-channel logic in one method using `if/else` conditions. It demonstrates why adding another channel requires modifying the existing class.

Supported channels in the implementation:
- Email
- SMS
- Push
- WhatsApp
- Slack

## 3. Problems Identified

### SRP
One class contains the behavior for several channels, so changes to one channel can require changes to the same class.

### OCP
A new channel requires another conditional branch in the brute-force implementation.

### LSP
Not every channel has the same capabilities. Attachments and retry are optional capabilities, so one universal contract should not force unsupported behavior.

### ISP
Large interfaces containing `send`, `sendAttachment` and `retry` would force channels to implement methods they do not need. The solution uses small interfaces.

### DIP
`NotificationService` should depend on `NotificationChannel` and `NotificationProvider` abstractions rather than concrete notification classes.

### Dependency Injection
`NotificationService` receives the channel and provider through its constructor.

## 4. Final Design

### NotificationChannel
Responsible for normal notification sending.

### AttachmentSupport
Contains only attachment behavior for channels that support it.

### RetrySupport
Contains only retry behavior for channels that support it.

### NotificationProvider
Abstracts the provider used to deliver a notification channel.

### NotificationService
Coordinates a channel with a provider. It does not contain channel-specific `if/else` logic.

## 5. Channel Capabilities

- Email: normal sending, attachments, retry
- SMS: normal sending, retry
- Push: normal sending, retry
- WhatsApp: normal sending, attachments
- Slack: normal sending, attachments, retry

This demonstrates ISP because channels implement only the capabilities they support.

## 6. Configuration Requirement

The assignment states that notification channels can have different configuration requirements. In this simple exercise, configuration is represented by the concrete channel implementation/provider boundary rather than a shared configuration interface. A production system could inject channel-specific configuration objects without changing the core `NotificationService` abstraction.

## 7. Provider Switching

`DefaultNotificationProvider` and `BackupNotificationProvider` both implement `NotificationProvider`. The client can switch providers by passing a different provider to the `NotificationService` constructor.

## 8. Testing

`NotificationSOLID.main()` demonstrates all five notification channels and provider switching. Attachment and retry capabilities are represented by their focused interfaces and concrete implementations.
