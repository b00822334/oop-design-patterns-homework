# Adapter Pattern - Payment Reporting System

This exercise refactors a reporting system where a legacy generator returns XML, but the new analytics dashboard expects JSON.

## Goal
Use the Adapter Pattern to make the legacy reporting system compatible with the analytics dashboard without changing the legacy code.

## Classes
- `ReportGeneratorInterface`: expected interface for report generation
- `LegacyReportGenerator`: existing legacy system that returns XML
- `LegacyReportAdapter`: adapter that converts XML output to JSON
- `AnalyticsDashboard`: client that displays JSON data

## Why Adapter Pattern
The original version had:
- incompatible interfaces
- repeated conversion logic
- tight coupling between business logic and data conversion

With the adapter, the dashboard can use the legacy system through a clean JSON-based interface.

## Example
```python
report_generator = LegacyReportAdapter(LegacyReportGenerator())
json_report = report_generator.generate({"total_sales": 150000, "orders": 1234})
dashboard.display(json_report)