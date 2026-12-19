from enum import Enum, StrEnum
from pydantic import BaseModel, Field
import math


class HubOption(Enum):
    START_HUB = "start_hub"
    END_HUB = "end_hub"
    HUB = "hub"


class ZoneOption(Enum):
    NORMAL = "normal"
    BLOCKED = "blocked"
    RESTRICTED = "restricted"
    PRIORITY = "priority"


class ColorOption(StrEnum):
    DARKRED = "darkred"
    MAROON = "maroon"
    CRIMSON = "crimson"
    RED = "red"
    ORANGE = "orange"
    BROWN = "brown"
    GOLD = "gold"
    YELLOW = "yellow"
    GREEN = "green"
    BLUE = "blue"
    CYAN = "cyan"
    VIOLET = "violet"
    PURPLE = "purple"
    WHITE = "white"
    GRAY = "gray"
    BLACK = "black"
    RAINBOW = "rainbow"
    LIME = "lime"
    MAGENTA = "magenta"

    def _make_rainbow(self, text: str) -> str:
        ret = ""
        i = 0
        rainbow_list = ["\033[38;2;255;0;0m", "\033[38;2;255;127;0m",
                        "\033[38;2;255;255;120m", "\033[38;2;0;255;143m",
                        "\033[38;2;0;230;255m", "\033[38;2;90;156;255m",
                        "\033[38;2;127;0;255m"]
        for c in text:
            ret += f"{rainbow_list[i]}{c}\033[0m"
            i = (i + 1) % 7
        return ret

    def text_to_colored(self, text: str, color: str | None = None) -> str:
        _color = self.value
        if color is not None:
            _color = color
        if _color == "rainbow":
            return self._make_rainbow(text)
        else:
            return f"{self.color_to_ansi(_color)}{text}\033[0m"

    def color_to_ansi(self, color: str | None = None) -> str:
        ansi_dict = {
            "darkred": "\033[38;2;50;0;0m",
            "maroon": "\033[38;2;85;0;0m",
            "crimson": "\033[38;2;220;20;60m",
            "red": "\033[38;2;255;0;0m",
            "orange": "\033[38;2;255;127;0m",
            "brown": "\033[38;2;210;105;30m",
            "gold": "\033[38;2;225;193;110m",
            "yellow": "\033[38;2;255;255;120m",
            "green": "\033[38;2;0;255;143m",
            "blue": "\033[38;2;90;156;255m",
            "cyan": "\033[38;2;0;230;255m",
            "violet": "\033[38;2;127;0;255m",
            "purple": "\033[38;2;128;0;128m",
            "white": "\033[38;2;255;255;255m",
            "gray": "\033[38;2;90;90;90m",
            "black": "\033[38;2;0;0;0m",
            "lime": "\033[38;2;137;243;54m",
            "magenta": "\033[38;2;255;0;255m"
        }
        if color is not None:
            return ansi_dict[color]
        return ansi_dict[self]


class Connection(BaseModel):
    other_hub: "Hub"
    max_link_capacity: int = Field(ge=1, default=1)
    drone_allocation: dict[int, int] = {}

    def isfull(self, turn: int | float) -> bool:
        capacity = 0
        turn = int(turn)
        try:
            capacity = self.drone_allocation[turn]
        except KeyError:
            pass
        previous_capacity = 0
        if self.other_hub.zone == ZoneOption.RESTRICTED:
            try:
                previous_capacity = self.drone_allocation[turn - 1]
            except KeyError:
                pass
        return (capacity == self.max_link_capacity or
                previous_capacity == self.max_link_capacity)


class Hub(BaseModel):
    hub_type: HubOption = HubOption.HUB
    name: str
    pos: tuple[int, int]
    zone: ZoneOption = ZoneOption.NORMAL
    color: ColorOption = ColorOption.WHITE
    max_drones: int = Field(ge=1, default=1)
    drone_allocation: dict[int, int] = {}
    connections: list[Connection] = []
    distance: float = math.inf
    visited: bool = False

    def __lt__(self, other: "Hub | int | float") -> bool:
        if isinstance(other, Hub):
            return self.distance < other.distance
        else:
            return self.distance < other

    def __gt__(self, other: "Hub | int | float") -> bool:
        if isinstance(other, Hub):
            return self.distance < other.distance
        else:
            return self.distance < other

    def __add__(self, other: int | float) -> int | float:
        return self.distance + other

    def isfull(self, turn: int | float) -> bool:
        capacity = 0
        turn = int(turn)
        try:
            capacity = self.drone_allocation[turn]
        except KeyError:
            pass
        if self.hub_type == HubOption.END_HUB:
            capacity = 0
        return capacity == self.max_drones


class FlyInException(Exception):
    pass
