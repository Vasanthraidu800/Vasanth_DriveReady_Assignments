# Singleton Task 3 — Connection Pool

Implements the DriveReady8.0 Singleton Connection Pool task with:
- fixed-size dummy database connections
- Singleton pool instance
- `initialize_pool()`
- acquire/release operations
- available and total connection counts
- thread-safe pool operations using `threading.Lock`
- protection against handing out the same connection twice
- `reset_instance()` for testing/lifecycle management

If no connection is available, `get_connection()` raises a clear `RuntimeError` rather than returning a duplicate or invalid connection.
