from .classes import Hub, Connection, ColorOption, HubOption
from .classes import ZoneOption, FlyInException
from pydantic import ValidationError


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
            raise ConfigurationError("First line must be the drone count\n"
                                     "Expected: nb_drones: <number>\nRecieved"
                                     f": {line}")
        except FlyInException:
            raise ConfigurationError("Drone count must be greater than zero\n"
                                     f"Recieved: {line}")

    def _parse_hub_metadata(self, metadata: list[str]
                            ) -> dict[str, str] | None:
        if not len(metadata):
            print("None")
            return None
        if metadata[0][0] != '[' or metadata[-1][-1] != ']':
            raise ConfigurationError("Metadata must be enclosed in brackets")
        metadata[0] = metadata[0][1:]
        metadata[-1] = metadata[-1][:-1]
        ret = {}
        for data in [meta for meta in metadata if len(meta)]:
            try:
                key, value = data.split('=')
                if key not in ['zone', 'color', 'max_drones']:
                    raise ConfigurationError(f"Invalid option: {key}")
                if key in ret.keys():
                    raise ConfigurationError("Duplicate key in metadata: "
                                             f"{key}")
                ret[key] = value
            except ValueError:
                raise ConfigurationError("Metadata must be: key=<value>\n"
                                         f"Recieved: {data}")
        return ret

    def _hub_definition_prevalidation(self, parameters: list[str]) -> None:
        if parameters[1].find('-') != -1:
            raise ConfigurationError("Hub name cannot contain dash")
        if parameters[1] in [hub.name for hub in self._hubs]:
            raise ConfigurationError("Multiple hubs with name "
                                     f"{parameters[1]}")

    def _create_hub_from_configline(self, line: str) -> Hub:
        parameters = line.split()
        if len(parameters) < 4:
            raise ConfigurationError("Hub definition is invalid\nExpected "
                                     f"{parameters[0]} <name> <x> <y> "
                                     "[metadata]\n"
                                     f"Recieved {" ".join(parameters)}")
        metadata = parameters[4:]
        try:
            self._hub_definition_prevalidation(parameters)
        except ConfigurationError as e:
            raise ConfigurationError("Hub definition is invalid on line: "
                                     f"{line}\n{e}")
        config_dict = {
            "hub_type": parameters[0].rstrip(":"),
            "name": parameters[1],
            "x": parameters[2],
            "y": parameters[3]
        }
        try:
            metadata_dict = self._parse_hub_metadata(metadata)
        except ConfigurationError as e:
            raise ConfigurationError(f"{e}\nOn line: {line}")
        if metadata_dict is not None:
            config_dict = {**config_dict, **metadata_dict}
        try:
            return Hub(**config_dict)
        except ValidationError as e:
            msg = f"Hub definition is invalid on line: {line}"
            msg += "\nRecieved the following ValidationErrors:\n"
            for err in e.errors():
                msg += f"On argument {err['loc']}: {err['msg']}\n"
            raise ConfigurationError(msg)

    def update_configuration_from_file(self, file: str) -> None:
        self._valid_config = False
        drones: int
        with open(file) as f:
            raw_config = f.read()
        cleaned_config = self._remove_comments_from_config_file(raw_config)
        config_lines = [line.rstrip() for line in cleaned_config.split("\n")
                        if len(line.rstrip()) > 0]
        if len(config_lines) == 0:
            raise ConfigurationError("Configuration file is empty")
        self._nb_drones = self._get_number_of_drones(config_lines[0])
        self._hubs = []
        for line in config_lines[1:]:
            obj_type = line.split()[0]
            match obj_type:
                case "hub:" | "start_hub:" | "end_hub:":
                    self._hubs.append(self._create_hub_from_configline(line))
                    print(f"{self._hubs[-1].name}")
                case "connection:":
                    print("connection")
                case _:
                    raise ConfigurationError(f"Unknown parameter {obj_type}")
