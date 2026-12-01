# **************************************************************************** #
#                                                                              #
#                                                                              #
#    classes.py                                                                #
#                                                                              #
#    By: vcoevert <vcoevert@student.codam.nl>                                  #
#                                                                              #
#    Created: 2026/12/01 00:39:48 by vcoevert                           404    #
#    Updated: 2026/12/01 16:53:16 by vcoevert            asciiart not found    #
#                                                                              #
# **************************************************************************** #

from enum import Enum, IntEnum
from pydantic import BaseModel, Field

class HubOption(Enum):
    START_HUB = 1
    END_HUB = 2
    HUB = 3

class ZoneOption(Enum):
    NORMAL = 1
    BLOCKED = 2
    RESTRICTED = 3
    PRIORITY = 4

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

class Position(BaseModel):
    x:int
    y:int

class Hub(BaseModel):
    hub_type: HubOption = HubOption.HUB
    name: str
    position: Position
    zone: ZoneOption = ZoneOption.NORMAL
    color: ColorOption = ColorOption.WHITE
    max_drones: int = Field(ge=1, default=1)

class Connection(BaseModel):
    hub: str
    other_hub: str
    max_link_capacity: int = Field(ge=1, default=1)
