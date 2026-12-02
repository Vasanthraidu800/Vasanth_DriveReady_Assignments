from singleton_logger import LoggerImpl
from logger import LogLevel


def main():
    logger1 = LoggerImpl.get_instance()
    logger1.set_log_file("application.log")

    logger1.log(LogLevel.INFO, "Application started")
    logger1.log(LogLevel.DEBUG, "User service initialized")
    logger1.log(LogLevel.WARN, "Payment service is slow")
    logger1.log(LogLevel.ERROR, "Payment failed")

    print("Log file:", logger1.get_log_file())
    logger1.flush()

    logger2 = LoggerImpl.get_instance()
    print("Same instance:", logger1 is logger2)

    logger1.close()
    LoggerImpl.reset_instance()

    logger3 = LoggerImpl.get_instance()
    print("New instance after reset:", logger1 is logger3)
    logger3.close()


if __name__ == "__main__":
    main()
