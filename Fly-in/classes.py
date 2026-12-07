from enum import Enum, IntEnum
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

class ColorOption(IntEnum):
    BLACK = 30
    RED = 31
    GREEN = 32
    YELLOW = 33
    BLUE = 34
    MAGENTA = 35
    CYAN = 36
    WHITE = 37
    BRIGHTBLACK = 90
    BRIGHTRED = 91
    BRIGHTGREEN = 92
    BRIGHTYELLOW = 93
    BRIGHTBLUE = 94
    BRIGHTMAGENTA = 95
    BRIGHTCYAN = 96
    BRIGHTWHITE = 97

class Hub(BaseModel):
    hub_type: HubOption = HubOption.HUB
    name: str
    x: int
    y: int
    zone: ZoneOption = ZoneOption.NORMAL
    color: ColorOption = ColorOption.WHITE
    max_drones: int = Field(ge=1, default=1)

class Connection(BaseModel):
    hub: str
    other_hub: str
    max_link_capacity: int = Field(ge=1, default=1)

class FlyInException(Exception):
    pass
