from .parsing import Configuration, ConfigurationError

if __name__ == "__main__":
    config = Configuration()
    config.update_configuration_from_file("test.txt")
