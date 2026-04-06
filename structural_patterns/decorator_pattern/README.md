# Decorator Pattern - Order Pricing System

This exercise refactors an order pricing system that used many boolean flags and one large calculation method.

## Goal
Use the Decorator Pattern to add pricing features dynamically without changing the base order class.

## Classes
- `OrderComponent`: common interface
- `BaseOrder`: basic order with initial price
- `OrderDecorator`: base decorator class
- `ExpressShippingDecorator`: adds express shipping cost
- `InsuranceDecorator`: adds insurance cost
- `GiftWrapDecorator`: adds gift wrap cost
- `DiscountDecorator`: applies percentage discount
- `PremiumMemberDecorator`: applies premium member discount

## Why Decorator Pattern
The original version had:
- too many boolean flags
- poor extensibility
- mixed responsibilities
- unclear order of operations

With decorators, features can be added step by step in a flexible and readable way.

## Example
```python
order = BaseOrder(100.00)
order = ExpressShippingDecorator(order)
order = InsuranceDecorator(order)
order = GiftWrapDecorator(order)
order = DiscountDecorator(order, percent=15)
order = PremiumMemberDecorator(order)

print(order.get_description())
print(f"Total: {order.get_cost()}€")