import pygame
from ..parsing import Configuration
from ..classes import Hub

class Background:
    def __init__(self, config: Configuration,
                 resolution: tuple[int, int]) -> None:
        if not isinstance(config, Configuration):
            raise FlyInException("Visualizer should be initialized with a"
                                 "valid Configuration object")
        self._config = config
        self.resolution = resolution
    
    def generate_background(self) -> pygame.Surface:
        surface = pygame.Surface(self.resolution)
        x_range = [hub.pos[0] for hub in self._config.hubs]
        y_range = [hub.pos[1] for hub in self._config.hubs]
        x_range.sort()
        y_range.sort()
        x_scale = x_range[-1] - x_range[0]
        y_scale = y_range[-1] - y_range[0]
        scale = x_scale if x_scale > y_scale else y_scale
        print(f"{x_scale}, {y_scale}")
        for hub in self._config.hubs:
            screen_x = self.resolution[0] / 2
            screen_x += (hub.pos[0] - x_scale / 2) * (self.resolution[0] *
                                                       0.9 / scale)
            screen_y = self.resolution[1] / 2
            screen_y += (hub.pos[1] - y_scale / 2) * (self.resolution[1] * 
                                                       0.9 / scale)
            pygame.draw.circle(surface, hub.color, (screen_x, screen_y), 300 /
                               scale * 0.5)
        return surface
