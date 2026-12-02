# Singleton Task 2 — Logger

Implements the DriveReady8.0 Logger task with:
- `LogLevel` values from TRACE through FATAL
- timestamped file logging
- one Singleton Logger instance
- thread-safe Singleton creation
- thread-safe file writes/flush/close
- `set_log_file()`, `get_log_file()`, `flush()`, `close()`
- `reset_instance()` for lifecycle/testing

Calling `log()` before configuring a log file raises a `RuntimeError`, as required by the task.
