# Singleton Pattern - Configuration Manager

This exercise refactors a configuration system that loaded the config file multiple times.

## Goal
Use the Singleton Pattern so the configuration file is loaded only once and shared across the application.

## Class
- `ConfigManager`: singleton class that loads configuration once and provides access through a `get()` method

## Why Singleton Pattern
The original version had several problems:
- repeated file reads
- duplicated configuration state
- harder testing and maintenance

With Singleton, all parts of the application use the same configuration instance.

## Example
```python
config = ConfigManager.get_instance()
db_host = config.get("database.host")
debug = config.get("app.debug")