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
        x_delta = -x_range[0]
        # if x_range[0] < 0:
        #     x_temp = abs(x_range[0])
        # else:
        #     x_temp = -x_range[0]
        y_delta = -y_range[0]
        # if y_range[0] < 0:
        #     y_temp = abs(y_range[0])
        # else:
        #     y_temp = -y_range[0]
            # x_range = [x + x_temp for x in x_range]
        # if x_range[0] < 0:
        #     x_temp = x_range[0]
        #     x_range = [x + abs(x_temp) for x in x_range]
        x_scale = x_range[-1] - x_range[0]
        # if x_range[-1] > abs(x_range[0]):
        #     x_scale = x_range[-1]
        # else:
        #     x_scale = x_range[0]
        # if y_range[-1] > abs(y_range[0]):
        #     y_scale = y_range[-1]
        # else:
        #     y_scale = y_range[0]
        y_scale = y_range[-1] - y_range[0]
        scale = x_scale if x_scale > y_scale else y_scale
        radius = (250 / scale)
        bordered_window = (self.resolution[0] - 100 - radius * 2,
                           self.resolution[1] - 100 - radius * 2)
        print(f"{x_scale}, {y_scale}")
        for hub in self._config.hubs:
            x_pos = self.resolution[0] / 2
            x_pos += (hub.pos[0] + x_delta - x_scale / 2) * (bordered_window[0] / scale)
            y_pos = self.resolution[1] / 2
            y_pos += (hub.pos[1] + y_delta - y_scale / 2) * (bordered_window[1] / y_scale)
            pygame.draw.circle(surface, hub.color, (x_pos, y_pos), radius)
        return surface
