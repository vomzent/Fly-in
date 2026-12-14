from .classes import ColorOption
from .parsing import Configuration, ConfigurationError
from .visualization import Visualizer
import sys


if __name__ == "__main__":
    config = Configuration()
    try:
        config.update_configuration_from_file(sys.argv[1])
    except ConfigurationError as e:
        print(f"{ColorOption.color_to_ansi("red")}{e}", file=sys.stderr)
        sys.exit()
    except IndexError as e:
        print(f"{ColorOption.color_to_ansi("red")}Usage: uv run python -m "
              f"Fly-in <file>", file=sys.stderr)
        sys.exit()
    visual = Visualizer(config=config)
    visual.start_visualization()
