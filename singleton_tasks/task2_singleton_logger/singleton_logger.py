from datetime import datetime
import threading

from logger import Logger, LogLevel


class LoggerImpl(Logger):

    _instance = None
    _instance_lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._instance_lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if not self._initialized:
            self._log_file_path = None
            self._file = None
            self._log_lock = threading.Lock()
            self._initialized = True

    @classmethod
    def get_instance(cls):
        return cls()

    @classmethod
    def reset_instance(cls):
        with cls._instance_lock:
            if cls._instance is not None:
                cls._instance.close()
            cls._instance = None

    def set_log_file(self, file_path):
        with self._log_lock:
            if self._file is not None and not self._file.closed:
                self._file.close()
            self._file = open(file_path, "a", encoding="utf-8")
            self._log_file_path = file_path

    def log(self, level, message):
        with self._log_lock:
            if self._file is None or self._file.closed:
                raise RuntimeError("Logger has not been initialized with a log file")
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self._file.write(f"{timestamp} [{level.value}] {message}\n")

    def get_log_file(self):
        return self._log_file_path

    def flush(self):
        with self._log_lock:
            if self._file is not None and not self._file.closed:
                self._file.flush()

    def close(self):
        with self._log_lock:
            if self._file is not None and not self._file.closed:
                self._file.flush()
                self._file.close()
