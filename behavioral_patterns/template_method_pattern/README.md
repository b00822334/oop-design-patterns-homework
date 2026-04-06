# Template Method Pattern - Data ETL Pipeline

This exercise refactors duplicated ETL pipeline classes by using the Template Method Pattern.

## Problems in the original code
- Validation logic was repeated in multiple classes
- Cleanup logic was repeated in every pipeline
- Workflow order was duplicated
- Common changes would require editing all pipeline classes
- Consistency was hard to guarantee

## Goal
Use the Template Method Pattern so the workflow is defined once in an abstract base class, while each pipeline implements only its specific steps.

## Classes
- `DataPipeline`: abstract base class with the template method `run()`
- `CSVPipeline`: concrete CSV pipeline
- `APIPipeline`: concrete API pipeline
- `DatabasePipeline`: concrete database pipeline
- `XMLPipeline`: new pipeline added using the same workflow

## Example
```python
csv_pipeline = CSVPipeline("data/users.csv")
result = csv_pipeline.run()
print(result)