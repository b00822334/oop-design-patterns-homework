# Strategy Pattern - Report Generator

This exercise refactors a report generation system that used a long `if/elif` chain for different output formats.

## Problems in the original code
- Long `if/elif` chains
- Violates the Open/Closed Principle
- Hard to extend with new formats
- Hard to test each format independently
- Difficult to switch formats dynamically

## Goal
Use the Strategy Pattern so that each report format is implemented in its own class and can be changed at runtime.

## Classes
- `ReportFormatStrategy`: strategy interface
- `PDFFormatStrategy`: PDF report generation
- `ExcelFormatStrategy`: Excel report generation
- `CSVFormatStrategy`: CSV report generation
- `JSONFormatStrategy`: JSON report generation
- `HTMLFormatStrategy`: new format added without modifying existing strategies
- `ReportGenerator`: context class using a selected strategy

## Example
```python
generator = ReportGenerator(data)

generator.set_strategy(PDFFormatStrategy())
print(generator.generate_report())

generator.set_strategy(CSVFormatStrategy())
print(generator.generate_report())