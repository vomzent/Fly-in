from ..parsing import Configuration
from ..drone import Drone
import pygame as pg
from .objects import BaseObject, ImageObject, DroneObject, DroneShape
from .background import Background


class Visualizer:
    def __init__(self, config: Configuration, drones: list[Drone],
                 resolution: tuple[int, int] = (1280, 720)) -> None:
        self._config = config
        self.resolution = resolution
        self._drones = drones

    def start_visualization(self) -> None:
        pg.init()
        screen = pg.display.set_mode(self.resolution)
        pg.display.set_caption("Fly-in")
        clock = pg.time.Clock()
        dt: float = 0.0
        bg = Background(self._config, self.resolution)
        bg.hub_screenpositon
        root = BaseObject()
        for drone in self._drones:
            drone_image: ImageObject | DroneShape
            try:
                drone_image = ImageObject("vcoevert.jpg", 0.5 / bg.scale)
            except Exception:
                drone_image = DroneShape("red", 0.5 / bg.scale)
            droneobj = DroneObject(drone, bg, [drone_image])
            root.add_child(droneobj)
        while True:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    return
            for child in root.children:
                if isinstance(child, DroneObject) and not child.done:
                    break
            else:
                return None
            screen.blit(bg.surface, (0, 0))
            root.process(dt)
            root.draw(screen)
            pg.display.flip()
            dt = clock.tick(60) / 1000
