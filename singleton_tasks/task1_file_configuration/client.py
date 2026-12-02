from singleton_config_manager import FileBasedConfigurationManager


def main():
    config1 = FileBasedConfigurationManager.get_instance()

    config1.set_configuration("app.name", "MyApplication")
    config1.set_configuration("max.connections", 100)
    config1.set_configuration("timeout", 30.5)

    print("App Name:", config1.get_configuration("app.name"))
    print("Max Connections:", config1.get_configuration("max.connections", int))
    print("Timeout:", config1.get_configuration("timeout", float))

    config2 = FileBasedConfigurationManager.get_instance()
    print("Same instance:", config1 is config2)

    config1.remove_configuration("timeout")
    print("Timeout after removal:", config1.get_configuration("timeout"))

    config1.clear()
    print("App Name after clear:", config1.get_configuration("app.name"))

    FileBasedConfigurationManager.reset_instance()
    config3 = FileBasedConfigurationManager.get_instance()
    print("New instance after reset:", config1 is config3)


if __name__ == "__main__":
    main()
