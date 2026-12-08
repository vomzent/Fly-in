from .classes import ColorOption
from .parsing import Configuration, ConfigurationError

if __name__ == "__main__":
    config = Configuration()
    try:
        config.update_configuration_from_file("test.txt")
    except ConfigurationError as e:
        print(f"{ColorOption.color_to_ansi("red")}{e}")
