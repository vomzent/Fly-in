from ..classes import FlyInException, Hub, Connection
from ..parsing import Configuration
from ..drone import Drone
import pygame as pg
from .objects import BaseObject, ImageObject, DroneObject
from .background import Background

class Visualizer:
    def __init__(self, config: Configuration, drones: list[Drone]) -> None:
        if not isinstance(config, Configuration):
            raise FlyInException("Visualizer should be initialized with a"
                                 "valid Configuration object")
        self._config = config
        self.resolution = (1280, 720)
        self._drones = drones

    def start_visualization(self):
        pg.init()
        screen = pg.display.set_mode(self.resolution)
        pg.display.set_caption("Fly-in")
        clock = pg.time.Clock()
        dt = 0
        # running = True

        bg = Background(self._config, self.resolution)
        # vcoevert = pg.image.load("assets/vcoevert.jpg").convert()
        # background = pg.image.load("assets/background.jpg").convert()
        # print(vcoevert.get_rect())
        # screen.blit(background, (0, 0), (0,0,200,200))
        # child1 = BaseObject((10, 20), None, [])
        # child2 = BaseObject((30, 30), None, [child1])
        # obje = BaseObject((0, 0), None, [child2])
        # obje.relative_position.x = -50
        # print(f"{obje.global_position} {obje.relative_position}")
        # print(f"{child1.global_position} {child1.relative_position}")
        # print(f"{child2.global_position} {child2.relative_position}")
        # background = ImageObject("background.jpg", 0.4,
        #                          (self.resolution[0] / 2,
        #                           self.resolution[1] / 2))
        # root = BaseObject((0, self.resolution[1] / 2))
        # nodes.append(background)
        # nodes.append(root)
        # for hub in self._config.hubs:
        #     hub_obj = ImageObject("vcoevert.jpg", 0.1, (hub.pos[0] * 200,
        #                                                  hub.pos[1] * 200))
        #     root.add_child(hub_obj)
        bg.hub_screenpositon
        root = BaseObject()
        for drone in self._drones:
            drone_image = ImageObject("vcoevert.jpg", 0.5 / bg.scale)
            droneobj = DroneObject(drone, bg, None, [drone_image])
            root.add_child(droneobj)
        while True:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    return
            screen.blit(bg.surface, (0,0))
            root.process(dt)
            root.draw(screen)
        #     background.draw(screen)
        #     keys = pg.key.get_pressed()
        #     if keys[pg.K_w]:
        #         root.relative_position.y += 30
        #     if keys[pg.K_s]:
        #         root.relative_position.y -= 30
        #     if keys[pg.K_a]:
        #         root.relative_position.x += 30
        #     if keys[pg.K_d]:
        #         root.relative_position.x -= 30
        #     for node in [node for node in nodes]:
        #         node.draw(screen)
            pg.display.flip()
            dt = clock.tick(60) / 1000
