from .classes import ColorOption, HubOption
from .parsing import Configuration, ConfigurationError
from .visualization import Visualizer
from .drone import Drone
import sys


class FlyIn:
    def __init__(self, config: Configuration,
                 visual: bool = True) -> None:
        self._nb_drones = config.nb_drones
        self._drones = []
        self._hubs = config.hubs
        self._start_hub = [hub for hub in self._hubs
                           if hub.hub_type == HubOption.START_HUB][0]
        self._end_hub = [hub for hub in self._hubs
                         if hub.hub_type == HubOption.END_HUB][0]
        self._visual = visual

    def start(self) -> None:
        all_moves = []
        for i in range(1, self._nb_drones + 1):
            self._drones.append(Drone(i, self._start_hub,
                                      self._end_hub, self._hubs))
            all_moves += self._drones[i - 1].taken_path_printable
        turn = 1
        while len(all_moves):
            movements = [move[1] for move in all_moves if move[0] == turn]
            print(f"Turn {turn} {" ".join(movements)}")
            all_moves = [move for move in all_moves if move[0] != turn]
            turn += 1

        if self._visual:
            visual = Visualizer(config, self._drones)
            visual.start_visualization()


if __name__ == "__main__":
    config = Configuration()
    try:
        config.update_configuration_from_file(sys.argv[1])
    except ConfigurationError as e:
        print(f"{ColorOption.color_to_ansi("red")}{e}", file=sys.stderr)
        sys.exit()
    except IndexError:
        print(f"{ColorOption.color_to_ansi("red")}Usage: uv run python -m "
              f"Fly-in <file>", file=sys.stderr)
        sys.exit()
    fi = FlyIn(config)
    fi.start()
