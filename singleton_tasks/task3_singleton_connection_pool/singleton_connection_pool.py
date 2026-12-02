import threading

from connection_pool import ConnectionPool, DatabaseConnection


class ConnectionPoolImpl(ConnectionPool):

    _instance = None
    _instance_lock = threading.Lock()

    def __new__(cls, max_connections):
        if cls._instance is None:
            with cls._instance_lock:
                if cls._instance is None:
                    if max_connections <= 0:
                        raise ValueError("max_connections must be greater than zero")
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance

    def __init__(self, max_connections):
        if not self._initialized:
            if max_connections <= 0:
                raise ValueError("max_connections must be greater than zero")
            self.max_connections = max_connections
            self.available_connections = []
            self.in_use_connections = set()
            self._pool_lock = threading.Lock()
            self._initialized = True

    @classmethod
    def get_instance(cls, max_connections):
        return cls(max_connections)

    @classmethod
    def reset_instance(cls):
        with cls._instance_lock:
            cls._instance = None

    def initialize_pool(self):
        with self._pool_lock:
            if self.available_connections or self.in_use_connections:
                return
            for i in range(1, self.max_connections + 1):
                self.available_connections.append(DatabaseConnection(i))

    def get_connection(self):
        with self._pool_lock:
            if not self.available_connections:
                raise RuntimeError("No available connections in the pool")
            connection = self.available_connections.pop(0)
            self.in_use_connections.add(connection)
            return connection

    def release_connection(self, connection):
        with self._pool_lock:
            if connection not in self.in_use_connections:
                raise ValueError("Connection is not currently in use by this pool")
            self.in_use_connections.remove(connection)
            self.available_connections.append(connection)

    def get_available_connections_count(self):
        with self._pool_lock:
            return len(self.available_connections)

    def get_total_connections_count(self):
        with self._pool_lock:
            return len(self.available_connections) + len(self.in_use_connections)
