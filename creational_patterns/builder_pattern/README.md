# Builder Pattern - Employee Onboarding System

This exercise refactors a legacy employee creation function with too many parameters.

## Goal
Use the Builder Pattern to create employee objects step by step with a fluent and readable API.

## Classes
- `Employee`: data class that stores employee information
- `EmployeeBuilder`: fluent builder used to create employees step by step
- `DeveloperBuilder`: preset builder for developer employees

## Why Builder Pattern
The original function had too many parameters, which made it:
- hard to read
- easy to misuse
- difficult to maintain

The new builder approach makes object creation clearer and safer.

## Example
```python
employee = (
    EmployeeBuilder()
    .with_name("John", "Doe")
    .with_email("john.doe@company.com")
    .with_job("Engineering", "Senior Developer", 75000)
    .with_equipment(laptop=True, parking=False)
    .with_access(vpn=True, admin=True)
    .build()
)