from .classes import Hub, Connection, FlyInException
from pydantic import ValidationError
from typing import Any


class ConfigurationError(FlyInException):
    """Exception class that can be caught for all errors related to parsing"""
    pass


class Configuration:
    """The class that parses the configuration file and contains the config

    Attributes:
        nb_drones: The amount of drones in the simulation
        hubs: A list of Hubs as configured by the configuration file
        start_hub: The Hub from which drones will start
        end_hub: The Hub to which drones will navigate
    """
    def __init__(self, file: str) -> None:
        """Initializes the configuration class

        Args:
            file: The file that will be parsed as configuration file
        Raises:
            ConfigurationError: If the configuration file is invalid
        """
        self._valid_config = False
        self._nb_drones: int
        self._hubs: list[Hub]
        self._start_hub: Hub
        self._end_hub: Hub

        self.update_configuration_from_file(file)

    @property
    def nb_drones(self) -> int:
        """Returns the number of drones as a property

        Returns:
            int: The number of drones
        Raises:
            ConfigurationError: If the configuration is invalid
        """
        if not self._valid_config:
            raise ConfigurationError("Configuration Object has no valid "
                                     "configuration yet")
        return self._nb_drones

    @property
    def hubs(self) -> list[Hub]:
        """Returns the Hubs as a list

        Returns:
            list[Hub]: A list of hubs needed for the simulation
        Raises:
            ConfigurationError: If the configuration is invalid
        """
        if not self._valid_config:
            raise ConfigurationError("Configuration Object has no valid "
                                     "configuration yet")
        return self._hubs

    @property
    def start_hub(self) -> Hub:
        """Returns the start Hub

        Returns:
            Hub: The start hub
        Raises:
            ConfigurationError: If the configuration is invalid
        """
        if not self._valid_config:
            raise ConfigurationError("Configuration Object has no valid "
                                     "configuration yet")
        return self._start_hub

    @property
    def end_hub(self) -> Hub:
        """Returns the end hub

        Returns:
            Hub: The end hub
        Raises:
            ConfigurationError: If the configuration is invalid
        """
        if not self._valid_config:
            raise ConfigurationError("Configuration Object has no valid "
                                     "configuration yet")
        return self._end_hub

    @staticmethod
    def _remove_comments_from_config_file(raw_config: str) -> str:
        """Removes comments from a configuration file

        Args:
            raw_config: The configuration file with comments
        Returns:
            str: The configuration file with comments removed
        """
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
        """Parses the number of drones from a clean config line

        Args:
            line: The line to be parsed
        Returns:
            int: The number of drones
        Raises:
            ConfigurationError: if the line is invalid
        """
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

    @staticmethod
    def _parse_hub_metadata(metadata: list[str]
                            ) -> dict[str, str] | None:
        """Parses the metadata from a hub definition

        Args:
            metadata: a list of strings split by _create_hub_from_configline
        Returns:
            dict[str, str] | None: The metadata in key, value pairs if any
        Raises:
            ConfigurationError: If invalid metadata is detected
        """
        if not len(metadata):
            return None
        if metadata[0][0] != '[' or metadata[-1][-1] != ']':
            raise ConfigurationError("Metadata must be enclosed in brackets")
        metadata[0] = metadata[0][1:]
        metadata[-1] = metadata[-1][:-1]
        ret: dict[str, str] = {}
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
        """Prevalidates the hub definition before sending it to pydantic

        Args:
            parameters: A list of strings split by _create_hub_from_configline
        Raises:
            ConfigurationError: If invalid values are found
        """
        if parameters[1].find('-') != -1:
            raise ConfigurationError("Hub name cannot contain dash")
        if parameters[1] in [hub.name for hub in self._hubs]:
            raise ConfigurationError("Multiple hubs with name "
                                     f"{parameters[1]}")
        try:
            x = int(parameters[2])
            y = int(parameters[3])
        except ValueError:
            raise ConfigurationError("Could not convert location to int"
                                     f"{(parameters[2], parameters[3])}")
        if (x, y) in [hub.pos for hub in self._hubs]:
            raise ConfigurationError("There is already a hub on location"
                                     f"{(x, y)}")

    def _create_hub_from_configline(self, line: str) -> Hub:
        """Creates a Hub from a configuration line

        Args:
            line: The line to be parsed
        Returns:
            Hub: The created Hub object from the configuration line
        Raises:
            ConfigurationError: If the configuration line is invalid
        """
        parameters = line.split()
        hub_type = parameters[0].rstrip(":")
        if (hub_type != "hub" and hub_type in [hub.hub_type.value
                                               for hub in self._hubs]):
            raise ConfigurationError(f"Multiple {hub_type.rstrip("_hub")} "
                                     f"hubs\nOn line: {line}")
        if len(parameters) < 4:
            raise ConfigurationError("Hub definition is invalid\nExpected "
                                     f"{parameters[0]} <name> <x> <y> "
                                     f"[metadata]\nRecieved {line}")
        metadata = parameters[4:]
        try:
            self._hub_definition_prevalidation(parameters)
        except ConfigurationError as e:
            raise ConfigurationError("Hub definition is invalid on line: "
                                     f"{line}\n{e}")
        config_dict: dict[str, Any] = {
            "hub_type": hub_type,
            "name": parameters[1],
            "pos": (parameters[2], parameters[3])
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
            msg += "\nRecieved the following ValidationErrors:"
            for err in e.errors():
                msg += f"\nOn argument {err['loc']}: {err['msg']}"
            raise ConfigurationError(msg)

    @staticmethod
    def _parse_connection_metadata(metadata: list[str]
                                   ) -> dict[str, str] | None:
        """Parses the metadata from a connection definition

        Args:
            metadata: A list as split by _create_connection_from_configline
        Returns:
            dict[str, str] | None: The metadata in key, value pairs if any
        Raises:
            ConfigurationError: If metadata is invalid
        """
        if not len(metadata):
            return None
        if metadata[0][0] != '[' or metadata[-1][-1] != ']':
            raise ConfigurationError("Metadata must be enclosed in brackets")
        metadata[0] = metadata[0][1:]
        metadata[-1] = metadata[-1][:-1]
        ret: dict[str, str] = {}
        for data in [meta for meta in metadata if len(meta)]:
            try:
                key, value = data.split('=')
                if key != 'max_link_capacity':
                    raise ConfigurationError(f"Invalid option: {key}")
                if key in ret.keys():
                    raise ConfigurationError("Duplicate key in metadata: "
                                             f"{key}")
                ret[key] = value
            except ValueError:
                raise ConfigurationError("Metadata must be: key=<value>\n"
                                         f"Recieved: {data}")
        return ret

    def _create_connection_from_configline(self, line: str) -> None:
        """Creates a connection and adds it to the Hub Objects

        Args:
            line: The configuration line to parse as connection definition
        Raises:
            ConfigurationError: If the configuration line is invalid
        """
        parameters = line.split()
        if len(parameters) < 2:
            raise ConfigurationError("Connection definition is invalid\n"
                                     "Expected connection: <name1>-<name2> "
                                     f"[metadata]\nRecieved {line}")
        metadata = parameters[2:]
        try:
            name1, name2 = parameters[1].split("-")
        except ValueError:
            raise ConfigurationError("Connection definition is invalid\n"
                                     "Expected <name1>-<name2>\nRecieved: "
                                     f"{parameters[1]}")
        if name1 == name2:
            raise ConfigurationError("Connection definition is invalid\n"
                                     f"Hub {name1} cannot connect to itself"
                                     f"\nOn line: {line}")
        connected = [name1, name2]
        hubs = [hub for hub in self._hubs if hub.name in connected]
        if len(hubs) != 2:
            try:
                connected.remove(hubs[0].name)
            except IndexError:
                pass
            raise ConfigurationError(f"Hub name {connected[0]} not found in "
                                     "defined hubs\nFor connection definition"
                                     f"on line: {line}")
        if hubs[0] in [con.other_hub for con in hubs[1].connections]:
            raise ConfigurationError(f"Hub {hubs[0].name} is already "
                                     f"connected to {hubs[1].name}")
        config_dict1: dict[str, Any] = {
            "other_hub": hubs[1]
        }
        config_dict2: dict[str, Any] = {
            "other_hub": hubs[0]
        }
        try:
            metadata_dict = self._parse_connection_metadata(metadata)
        except ConfigurationError as e:
            raise ConfigurationError(f"{e}\nOn line: {line}")
        if metadata_dict is not None:
            config_dict1 = {**config_dict1, **metadata_dict}
            config_dict2 = {**config_dict2, **metadata_dict}
        try:
            hubs[0].connections.append(Connection(**config_dict1))
            hubs[1].connections.append(Connection(**config_dict2))
        except ValidationError as e:
            msg = f"Hub definition is invalid on line: {line}"
            msg += "\nRecieved the following ValidationErrors:"
            for err in e.errors():
                msg += f"\nOn argument {err['loc']}: {err['msg']}"
            raise ConfigurationError(msg)

    def update_configuration_from_file(self, file: str) -> None:
        """Updates the configuration inside the Configuration Object

        Args:
            file: The file to use as confiuration file
        Raises:
            ConfigurationError: If the configuration file is invalid
        """
        self._valid_config = False
        with open(file) as f:
            raw_config = f.read()
        cleaned_config = self._remove_comments_from_config_file(raw_config)
        config_lines = [line.rstrip() for line in cleaned_config.split("\n")
                        if len(line.rstrip()) > 0]
        if len(config_lines) == 0:
            raise ConfigurationError("Configuration file is empty")
        self._nb_drones = self._get_number_of_drones(config_lines[0])
        self._hubs = []
        start_hub: Hub | None = None
        end_hub: Hub | None = None
        for line in config_lines[1:]:
            obj_type = line.split()[0]
            match obj_type:
                case "hub:":
                    self._hubs.append(self._create_hub_from_configline(line))
                case "start_hub:":
                    self._start_hub = self._create_hub_from_configline(line)
                    self._hubs.append(self._start_hub)
                    start_hub = self._start_hub
                case "end_hub:":
                    self._end_hub = self._create_hub_from_configline(line)
                    self._hubs.append(self._end_hub)
                    end_hub = self._end_hub
                case "connection:":
                    self._create_connection_from_configline(line)
                case _:
                    raise ConfigurationError(f"Unknown parameter {obj_type}"
                                             f"\nOn line: {line}")
        if not start_hub:
            raise ConfigurationError("No start hub has been defined")
        if not end_hub:
            raise ConfigurationError("No end hub has been defined")
        self._valid_config = True
