interface PaymentMethod {
    void processPayment(double amount);
}

interface PaymentValidator {
    void validatePayment(double amount);
}

interface Refundable {
    void refundPayment(double amount);
}

class CreditCardPayment implements PaymentMethod, PaymentValidator, Refundable {

    public void processPayment(double amount) {
        System.out.println("Processing Credit Card payment of " + amount);
    }

    public void validatePayment(double amount) {
        System.out.println("Validating Credit Card payment of " + amount);
    }

    public void refundPayment(double amount) {
        System.out.println("Refunding Credit Card payment of " + amount);
    }
}

class UPIPayment implements PaymentMethod, PaymentValidator, Refundable {

    public void processPayment(double amount) {
        System.out.println("Processing UPI payment of " + amount);
    }

    public void validatePayment(double amount) {
        System.out.println("Validating UPI payment of " + amount);
    }

    public void refundPayment(double amount) {
        System.out.println("Refunding UPI payment of " + amount);
    }
}

class CashPayment implements PaymentMethod, PaymentValidator {

    public void processPayment(double amount) {
        System.out.println("Processing Cash payment of " + amount);
    }

    public void validatePayment(double amount) {
        System.out.println("Validating Cash payment of " + amount);
    }
}

class PayPalPayment implements PaymentMethod, PaymentValidator, Refundable {

    public void processPayment(double amount) {
        System.out.println("Processing PayPal payment of " + amount);
    }

    public void validatePayment(double amount) {
        System.out.println("Validating PayPal payment of " + amount);
    }

    public void refundPayment(double amount) {
        System.out.println("Refunding PayPal payment of " + amount);
    }
}

class WalletPayment implements PaymentMethod, PaymentValidator, Refundable {

    public void processPayment(double amount) {
        System.out.println("Processing Wallet payment of " + amount);
    }

    public void validatePayment(double amount) {
        System.out.println("Validating Wallet payment of " + amount);
    }

    public void refundPayment(double amount) {
        System.out.println("Refunding Wallet payment of " + amount);
    }
}

interface PaymentProvider {
    void process(PaymentMethod paymentMethod, double amount);
}

class DefaultPaymentProvider implements PaymentProvider {

    public void process(PaymentMethod paymentMethod, double amount) {
        paymentMethod.processPayment(amount);
    }
}

class FastPaymentProvider implements PaymentProvider {

    public void process(PaymentMethod paymentMethod, double amount) {
        System.out.println("Fast provider selected");
        paymentMethod.processPayment(amount);
    }
}

class PaymentProcessor {

    private PaymentMethod paymentMethod;
    private PaymentValidator validator;
    private PaymentProvider provider;

    PaymentProcessor(
            PaymentMethod paymentMethod,
            PaymentValidator validator,
            PaymentProvider provider) {

        this.paymentMethod = paymentMethod;
        this.validator = validator;
        this.provider = provider;
    }

    void makePayment(double amount) {
        validator.validatePayment(amount);
        provider.process(paymentMethod, amount);
    }
}

class RefundProcessor {

    void refund(Refundable payment, double amount) {
        payment.refundPayment(amount);
    }
}

public class PaymentSOLID {

    public static void main(String[] args) {

        UPIPayment upi = new UPIPayment();

        PaymentProcessor upiProcessor = new PaymentProcessor(
                upi,
                upi,
                new DefaultPaymentProvider());

        upiProcessor.makePayment(1000);

        RefundProcessor refundProcessor = new RefundProcessor();

        refundProcessor.refund(upi, 1000);

        CashPayment cash = new CashPayment();

        PaymentProcessor cashProcessor = new PaymentProcessor(
                cash,
                cash,
                new DefaultPaymentProvider());

        cashProcessor.makePayment(500);

        PayPalPayment paypal = new PayPalPayment();

        PaymentProcessor paypalProcessor = new PaymentProcessor(
                paypal,
                paypal,
                new FastPaymentProvider());

        paypalProcessor.makePayment(2000);

        WalletPayment wallet = new WalletPayment();

        PaymentProcessor walletProcessor = new PaymentProcessor(
                wallet,
                wallet,
                new DefaultPaymentProvider());

        walletProcessor.makePayment(1500);
    }
}