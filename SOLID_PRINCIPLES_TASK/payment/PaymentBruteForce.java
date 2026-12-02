class PaymentBruteForce {

    void processPayment(String type, double amount) {

        if (type.equals("CreditCard")) {
            System.out.println("Processing Credit Card payment of " + amount);
        } else if (type.equals("UPI")) {
            System.out.println("Processing UPI payment of " + amount);
        } else if (type.equals("Cash")) {
            System.out.println("Processing Cash payment of " + amount);
        } else if (type.equals("PayPal")) {
            System.out.println("Processing PayPal payment of " + amount);
        } else if (type.equals("Wallet")) {
            System.out.println("Processing Wallet payment of " + amount);
        } else {
            System.out.println("Invalid payment type");
        }
    }

    void validatePayment(String type) {

        if (type.equals("CreditCard")) {
            System.out.println("Validating Credit Card");
        } else if (type.equals("UPI")) {
            System.out.println("Validating UPI");
        } else if (type.equals("Cash")) {
            System.out.println("Validating Cash");
        } else if (type.equals("PayPal")) {
            System.out.println("Validating PayPal");
        } else if (type.equals("Wallet")) {
            System.out.println("Validating Wallet");
        }
    }

    void refundPayment(String type, double amount) {

        if (type.equals("CreditCard")) {
            System.out.println("Refunding Credit Card payment of " + amount);
        } else if (type.equals("UPI")) {
            System.out.println("Refunding UPI payment of " + amount);
        } else if (type.equals("Cash")) {
            System.out.println("Cash refund of " + amount);
        } else if (type.equals("PayPal")) {
            System.out.println("Refunding PayPal payment of " + amount);
        } else if (type.equals("Wallet")) {
            System.out.println("Refunding Wallet payment of " + amount);
        }
    }

    public static void main(String[] args) {

        PaymentBruteForce p = new PaymentBruteForce();

        p.validatePayment("UPI");
        p.processPayment("UPI", 1000);
        p.refundPayment("UPI", 1000);
    }
}