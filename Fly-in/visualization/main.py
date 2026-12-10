from ..classes import FlyInException, Hub, Connection
from ..parsing import Configuration
import pygame as pg
from .objects import BaseObject, ImageObject

class Visualizer:
    def __init__(self, config: Configuration) -> None:
        if not isinstance(config, Configuration):
            raise FlyInException("Visualizer should be initialized with a"
                                 "valid Configuration object")
        self._config = config
        self.resolution = (1280, 720)

    def start_visualization(self):
        pg.init()
        screen = pg.display.set_mode(self.resolution)
        pg.display.set_caption("Fly-in")
        clock = pg.time.Clock()
        running = True
        nodes = []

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
        background = ImageObject("background.jpg", 0.5,
                                 (self.resolution[0] / 2,
                                  self.resolution[1] / 2))
        root = BaseObject()
        nodes.append(background)
        nodes.append(root)
        for hub in self._config.hubs:
            hub_obj = ImageObject("vcoevert.jpg", 0.25, (hub.pos[0] * 500,
                                                         hub.pos[1] * 500))
            root.add_child(hub_obj)
        while True:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    return
            what, where = background.draw()
            screen.blit(what, where)
            keys = pg.key.get_pressed()
            if keys[pg.K_w]:
                root.relative_position.y -= 300
            if keys[pg.K_s]:
                root.relative_position.y += 300
            if keys[pg.K_a]:
                root.relative_position.x -= 300
            if keys[pg.K_d]:
                root.relative_position.x += 300
            for node in [node for node in nodes]:
                for n in node.children:
                    if isinstance(n, ImageObject):
                        what, where = n.draw()
                        screen.blit(what, where)
            pg.display.flip()
            clock.tick()
