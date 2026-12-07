from enum import Enum, StrEnum
from pydantic import BaseModel, Field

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
    BLACK = "black"
    RED = "red"
    GREEN = "green"
    YELLOW = "yellow"
    BLUE = "blue"
    MAGENTA = "magenta"
    CYAN = "cyan"
    WHITE = "white"
    BRIGHTBLACK = "brightblack"
    BRIGHTRED = "brightred"
    BRIGHTGREEN = "brightgreen"
    BRIGHTYELLOW = "brightyellow"
    BRIGHTBLUE = "brightblue"
    BRIGHTMAGENTA = "brightmagenta"
    BRIGHTCYAN = "brightcyan"
    BRIGHTWHITE = "brightwhite"

class Hub(BaseModel):
    hub_type: HubOption = HubOption.HUB
    name: str
    x: int
    y: int
    zone: ZoneOption = ZoneOption.NORMAL
    color: ColorOption = ColorOption.WHITE
    terminal_color: dict[str, int] = {
        "black": 30,
        "red": 31,
        "green": 32,
        "yellow": 33,
        "blue": 34,
        "magenta": 35,
        "cyan": 36,
        "white": 37,
        "brightblack": 90,
        "brightred": 91,
        "brightgreen": 92,
        "brightyellow": 93,
        "brightblue": 94,
        "brightmagenta": 95,
        "brightcyan": 96,
        "brightwhite": 97
    }
    max_drones: int = Field(ge=1, default=1)

class Connection(BaseModel):
    hub: str
    other_hub: str
    max_link_capacity: int = Field(ge=1, default=1)

class FlyInException(Exception):
    pass
