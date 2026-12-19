try:
    from .classes import ColorOption, HubOption, FlyInException
    from .parsing import Configuration, ConfigurationError
    from .visualization import Visualizer
    from .drone import Drone
    import sys
    import os
except ModuleNotFoundError:
    print("Please ensure you run the project as specified by the README.md",
          sys.stderr)
    exit(-1)


class FlyIn:
    def __init__(self, config: Configuration,
                 visual: bool = True) -> None:
        self._nb_drones = config.nb_drones
        self._drones: list[Drone] = []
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
            visual = Visualizer(config, self._drones, (1920, 1080))
            visual.start_visualization()


if __name__ == "__main__":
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
                        raise ValueError("Visualization can only be set once")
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
        print(red.text_to_colored('ERROR: Map configuation file was not set'
                                  'or found in maps folder'), file=sys.stderr)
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
        print(ColorOption.RED.text_to_colored(f"ERROR: {e}"), file=sys.stderr)
        sys.exit(-1)
    except KeyboardInterrupt:
        msg = "Now that's very rude and uncalled for >:(\nNever do that again"
        print(ColorOption.RAINBOW.text_to_colored(msg))
