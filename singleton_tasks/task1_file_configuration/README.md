# Singleton Task 1 — File-Based Configuration Manager

Implements the exact operations requested by the DriveReady8.0 task using a Singleton `FileBasedConfigurationManager`.

## Demonstrated
- One shared configuration manager instance
- `set_configuration()`
- `get_configuration()` with `str`, `int`, and `float` conversion
- `remove_configuration()`
- `clear()`
- `get_instance()`
- `reset_instance()`
- Shared configuration state between references

The supplied task does not require actual file I/O; the configuration manager stores the configuration data in its `properties` dictionary as specified by the provided starter interface.
