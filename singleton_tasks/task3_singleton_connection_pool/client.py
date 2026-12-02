from singleton_connection_pool import ConnectionPoolImpl


def main():
    pool1 = ConnectionPoolImpl.get_instance(5)
    pool1.initialize_pool()

    print("Total connections:", pool1.get_total_connections_count())
    print("Available connections:", pool1.get_available_connections_count())

    connection = pool1.get_connection()
    print("Available connections after get:", pool1.get_available_connections_count())

    pool1.release_connection(connection)
    print("Available connections after release:", pool1.get_available_connections_count())

    pool2 = ConnectionPoolImpl.get_instance(5)
    print("Same instance:", pool1 is pool2)

    ConnectionPoolImpl.reset_instance()
    pool3 = ConnectionPoolImpl.get_instance(5)
    print("New instance after reset:", pool1 is pool3)


if __name__ == "__main__":
    main()
