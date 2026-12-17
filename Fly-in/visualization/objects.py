import pygame as pg
from ..classes import FlyInException, Hub
from ..drone import Drone
from .background import Background
import math

class BaseObject:
    def __init__(self, position: tuple[int, int] = (0, 0), 
                 parent: "BaseObject | None" = None,
                 children: list["BaseObject"] | None = None) -> None:
        self._relative_pos = pg.Vector2(position)
        self.parent = parent
        self.children: list["BaseObject"] = []
        if children is not None:
            for child in children:
                self.add_child(child)

    @property
    def relative_position(self) -> pg.Vector2:
        return self._relative_pos

    @relative_position.setter
    def relative_position(self, pos: pg.Vector2) -> None:
        self._relative_pos = pos

    @property
    def global_position(self) -> pg.Vector2:
        if self.parent is not None:
            parent_pos = self.parent.global_position
        else:
            parent_pos = pg.Vector2(0, 0)
        return (parent_pos + self._relative_pos)

    def add_child(self, child: "BaseObject") -> None:
        if child not in self.children:
            child.parent = self
            self.children.append(child)
        else:
            raise FlyInException("The child is already yours")

    def process(self, dt: int) -> None:
        for child in self.children:
            child.process(dt)
    
    def draw(self, screen: pg.Surface) -> None:
        for child in self.children:
            child.draw(screen)

class ImageObject(BaseObject):
    def __init__(self, image: str, scale: float = 1,
                 position: tuple[int, int] = (0, 0),
                 parent: BaseObject | None = None,
                 children: list[BaseObject] | None = None,
                 colorkey: pg.typing.ColorLike | None = None) -> None:
        super().__init__(position, parent, children)
        self.image: pg.Surface = self._load_image(f"assets/{image}", scale, colorkey)
   
    @staticmethod
    def _load_image(filepath: str, scale: float,
                    colorkey: pg.typing.ColorLike | None) -> pg.Surface:
        image = pg.image.load(filepath)
        size = image.get_size()
        size = (size[0] * scale, size[1] * scale)
        image = pg.transform.scale(image, size)
        image.convert()
        if colorkey is not None:
            image.set_colorkey(colorkey, pg.RLEACCEL)
        return image

    def draw(self, screen: pg.Surface) -> None:
        image_rect = self.image.get_rect()
        image_rect.center = self.global_position
        screen.blit(self.image, image_rect)
        super().draw(screen)


class DroneObject(BaseObject):
    def __init__(self, drone: Drone, bg: Background,
                 parent: "BaseObject | None" = None,
                 children: list["BaseObject"] | None = None) -> None:
        pos = bg.hub_screenpositon[drone.start_hub.name]
        super().__init__(pos, parent, children)
        self._drone = drone
        self._bg = bg
        self._turn = 0

    def _get_interpolation_positions(self) -> tuple[tuple[int | float,
                                                          int | float],
                                                    tuple[int | float,
                                                          int | float]]:
        prev_turn = math.floor(self._turn)
        next_turn = math.ceil(self._turn)
        # path = [self._drone.start_hub] + self._drone.taken_path
        turn_list = self._drone.taken_path_pygame
        turn = [turn for turn in turn_list if turn[0][0] <= prev_turn and
                turn[0][1] >= next_turn][0]
        return (self._bg.hub_screenpositon[turn[1][0]],
                self._bg.hub_screenpositon[turn[1][1]])
        # print((prev_turn, next_turn))
        # print([hub.name for hub in prev_hubs])
        # print([hub.name for hub in next_hubs])
        # print([hub.name for hub in path])
        # print([hub.distance for hub in path])
        # print(prev_hubs[-1].name, next_hubs[-1].name)
        # print(self._drone.taken_path_printable)
        # return (self._bg.hub_screenpositon[prev_hubs[-1].name],
        #         self._bg.hub_screenpositon[next_hubs[-1].name])

        

    def process(self, dt: int) -> None:
        super().process(dt)
        self._turn += dt
        print(self._turn)
        weight = self._turn - math.floor(self._turn)
        a, b = self._get_interpolation_positions()
        self.relative_position.x = pg.math.lerp(a[0], b[0], weight, True)
        self.relative_position.y = pg.math.lerp(a[1], b[1], weight, True)
