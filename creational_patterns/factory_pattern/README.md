# Factory Pattern - Payment System

This exercise refactors a legacy payment system that used a long `if/elif` structure.

## Goal
Use the Factory Pattern to make the system easier to extend and maintain.

## Classes
- `PaymentProcessor`: abstract base class
- `CreditCardProcessor`: handles credit card payments
- `BankTransferProcessor`: handles bank transfer payments
- `PayPalProcessor`: handles PayPal payments
- `PaymentFactory`: returns the correct processor based on payment type

## How it works
The factory receives a payment type string and returns the matching processor object.

## Example
```python
factory = PaymentFactory()
processor = factory.get_processor("credit_card")
result = processor.process(100.0, {"card_number": "1234567890123456", "cvv": "123"})
print(result)