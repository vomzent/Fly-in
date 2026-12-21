try:
    from .classes import ColorOption, HubOption, FlyInException
    from .parsing import Configuration, ConfigurationError
    from .visualization import Visualizer, VisualizationException
    from .drone import Drone
    import sys
    import os
except ModuleNotFoundError:
    print("Please ensure you run the project as specified by the README.md",
          sys.stderr)
    exit(-1)


class FlyIn:
    """Class that runs the Fly-In simulation

    It takes a configuation object and reads the valid configuation from it.
    Then it instantiates the amount of drones and makes them all pick a path.
    Once all drones have picked a path the result is printed to the terminal,
    as specified by the subject. And optionally a pygame visualization is
    started (on by default)."""
    def __init__(self, config: Configuration,
                 visual: bool = True) -> None:
        """Initializes the FlyIn class

        Attributes:
            config: A Configuration object with a valid configuation
            visual: A boolean indicating if the visualization should run
        Raises:
            ConfigurationError: An invalid configuation object was given"""
        self._nb_drones = config.nb_drones
        self._drones: list[Drone] = []
        self._hubs = config.hubs
        self._config = config
        self._start_hub = [hub for hub in self._hubs
                           if hub.hub_type == HubOption.START_HUB][0]
        self._end_hub = [hub for hub in self._hubs
                         if hub.hub_type == HubOption.END_HUB][0]
        self._visual = visual

    def start(self) -> None:
        """Starts the FlyIn simulation

        Raises:
            FlyInException: Raises when a drone cant reach the end hub
            VisualizationException: When the visualizer fails"""
        all_moves = []
        for i in range(1, self._nb_drones + 1):
            self._drones.append(Drone(i, self._start_hub,
                                      self._end_hub, self._hubs))
            all_moves += self._drones[i - 1].taken_path_printable
        turn = 1
        while len(all_moves):
            movements = [move[1] for move in all_moves if move[0] == turn]
            print(f"{" ".join(movements)}")
            all_moves = [move for move in all_moves if move[0] != turn]
            turn += 1

        if self._visual:
            visual = Visualizer(self._config, self._drones, (1920, 1080))
            visual.start_visualization()

    @staticmethod
    def main() -> None:
        """A provided main that can be used as it's own program"""
        config = Configuration()
        args = sys.argv[1:]
        map_config = ""
        for root, dirs, files in os.walk("maps"):
            txt_files = [file for file in files
                         if len(file) > 4 and file[-4:] == ".txt"]
            if len(txt_files):
                map_config = root + '/' + txt_files[0]
                break
        visual = True
        try:
            while args:
                match args[0]:
                    case "--map" | "-m":
                        _ = args.pop(0)
                        map_config = args.pop(0)
                        if "--map" in args or "-m" in args:
                            raise ValueError("Multiple maps are unsupported")
                    case "--visual" | "-v" | "-nv" | "--non-visual":
                        text = args.pop(0)
                        visual = True if (text == "--visual" or
                                          text == "-v") else False
                        if "--visual" in args or ("-v" in args or "-nv" in args
                                                  or "--non-visual" in args):
                            msg = "Visualization can only be set once"
                            raise ValueError(msg)
                    case _:
                        raise ValueError(f"Unsupported flag \'{args[0]}\'")
        except ValueError as e:
            print(ColorOption.text_to_colored(ColorOption.RED, f"ERROR: {e}"),
                  file=sys.stderr)
            sys.exit(-1)
        except IndexError:
            red = ColorOption.RED
            print(red.text_to_colored("ERROR: Last argument has no parameter"),
                  file=sys.stderr)
            sys.exit(-1)
        if map_config == "":
            red = ColorOption.RED
            msg = 'ERROR: Map configuation file was not set or found'
            print(red.text_to_colored(msg), file=sys.stderr)
            sys.exit(-1)
        try:
            config.update_configuration_from_file(map_config)
        except (ConfigurationError, FileNotFoundError,
                IsADirectoryError, PermissionError) as e:
            print(ColorOption.text_to_colored(ColorOption.RED, f"ERROR: {e}"),
                  file=sys.stderr)
            sys.exit(-1)
        fi = FlyIn(config, visual)
        try:
            fi.start()
        except FlyInException as e:
            print(ColorOption.RED.text_to_colored(f"ERROR: {e}"),
                  file=sys.stderr)
            sys.exit(-1)
        except KeyboardInterrupt:
            msg = ("Now that's very rude and uncalled for >:(\n" +
                   "Never do that again")
            print(ColorOption.RAINBOW.text_to_colored(msg))


if __name__ == "__main__":
    FlyIn.main()
