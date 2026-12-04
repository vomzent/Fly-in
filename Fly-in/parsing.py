from .classes import Hub, Connection, ColorOption, HubOption
from .classes import ZoneOption, FlyInException


class ConfigurationError(FlyInException):
    pass

# because the subject forbids functional programming design
class Configuration:
    def __init__(self) -> None:
        self._valid_config = False
        self._nb_drones: int
        self._hubs: list[Hub]
        self._connections: list[Connection]
    
    @property
    def nb_drones(self):
        if not self._valid_config:
            raise ConfigurationError("Configuration Object has no valid "
                                     "configuration yet")
        return self._nb_drones

    @staticmethod
    def _remove_comments_from_config_file(raw_config: str) -> str:
        while raw_config.find("#") != -1:
            start_comment = raw_config.find("#")
            end_comment = raw_config.find("\n", start_comment)
            after_comment = ""
            if end_comment != -1:
                after_comment = raw_config[end_comment:]
            raw_config = raw_config[:start_comment] + after_comment
        return raw_config
    
    @staticmethod
    def _get_number_of_drones(line: str) -> int:
        try:
            dict = {}
            key, value = line.split()
            dict[key] = value
            drones = dict['nb_drones:']
            drone_int = int(drones)
            if drone_int < 1:
                raise FlyInException
            return drone_int
        except (ValueError, KeyError):
            raise ConfigurationError("First line must be the drone count")
        except FlyInException:
            raise ConfigurationError("Value must be greater than zero")
:quit
    def _create_hub()

    def update_configuration_from_file(self, file: str) -> None:
        self._valid_config = False
        drones: int
        raw_config: str
        with open(file) as f:
            raw_config = f.read()
        cleaned_config = self._remove_comments_from_config_file(raw_config)
        config_lines = [line for line in cleaned_config.split("\n")
                        if len(line.rstrip("\n")) > 0]
        if len(config_lines) == 0:
            raise ConfigurationError("Configuration file is empty")
        self._nb_drones = self._get_number_of_drones(config_lines[0])
        for line in config_lines[1:]:
            obj_type = line.split()[0]
            match obj_type:
                case "hub:" | "start_hub:" | "end_hub:":
                    print("hub")
                case "connection:":
                    print("connection")
                case _:
                    raise ConfigurationError(f"Unknown parameter {obj_type}")
