import pygame as pg
from ..parsing import Configuration
from ..classes import Hub

class Background:
    def __init__(self, config: Configuration,
                 resolution: tuple[int, int]) -> None:
        if not isinstance(config, Configuration):
            raise FlyInException("Visualizer should be initialized with a"
                                 "valid Configuration object")
        self._config = config
        self._resolution = resolution
    
    def generate_background(self) -> pg.Surface:
        surface = pg.Surface(self._resolution)
        x_range = [hub.pos[0] for hub in self._config.hubs]
        y_range = [hub.pos[1] for hub in self._config.hubs]
        x_range.sort()
        y_range.sort()
        x_delta = -x_range[0]
        y_delta = -y_range[0]
        x_scale = x_range[-1] - x_range[0]
        y_scale = y_range[-1] - y_range[0]
        scale = x_scale if x_scale > y_scale else y_scale
        radius = (250 / scale)
        bordered_window = (self._resolution[0] - 100 - radius * 2,
                           self._resolution[1] - 100 - radius * 2)
        print(f"{x_scale}, {y_scale}")
        screen_pos = {}
        for hub in self._config.hubs:
            x_pos = self._resolution[0] / 2
            x_pos += ((hub.pos[0] + x_delta - x_scale / 2) *
                      (bordered_window[0]) / x_scale if x_scale > 0 else 1)
            y_pos = self._resolution[1] / 2
            y_pos += ((hub.pos[1] + y_delta - y_scale / 2) *
                      (bordered_window[1] / y_scale if y_scale > 0 else 1))
            screen_pos[hub.name] = (x_pos, y_pos)
        for hub in self._config.hubs:
            for con in hub.connections:
                pg.draw.line(surface, "white", screen_pos[hub.name],
                             screen_pos[con.other_hub.name], 4)
        for hub in self._config.hubs:
            pg.draw.circle(surface, hub.color, screen_pos[hub.name], radius)
        return surface
