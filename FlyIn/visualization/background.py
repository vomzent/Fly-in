import pygame as pg
from ..parsing import Configuration


class Background:
    """Class that creates the visualization Background

    Supports scaling and makes sure everything fits on screen. Also keeps
    track of the Hub screen positions so Drones can move to the Hubs on screen

    Attributes:
        hub_screenpositon: A dictionary containing the onscreen Hub positions
        surface: A pygame surface that can be rendered on the screen
    """
    def __init__(self, config: Configuration,
                 resolution: tuple[int, int]) -> None:
        """Initializes the background

        Args:
            config: The same Configuration object used by the simulation
            resolution: The resolution the background needs to draw on"""
        self._config = config
        self._resolution = resolution
        self._surface: pg.Surface | None = None
        self._hub_screenpos: dict[str, tuple[int | float,
                                             int | float]] | None = None
        x_range = [hub.pos[0] for hub in self._config.hubs]
        y_range = [hub.pos[1] for hub in self._config.hubs]
        x_range.sort()
        y_range.sort()
        self.x_delta, self.y_delta = -x_range[0], -y_range[0]
        self.x_scale = x_range[-1] - x_range[0]
        self.y_scale = y_range[-1] - y_range[0]
        x_scale, y_scale = self.x_scale, self. y_scale
        self.scale = x_scale if x_scale > y_scale else y_scale
        self.radius = (250 / self.scale)

    @property
    def hub_screenpositon(self) -> dict[str, tuple[int | float, int | float]]:
        """Returns a dictionary with the onscreen positions of all Hubs

        Returns:
            dict[str, tuple[int | float, int | float]]: The screenpositions
        """
        if self._hub_screenpos is not None:
            return self._hub_screenpos
        bordered_window = (self._resolution[0] - 100 - self.radius * 2,
                           self._resolution[1] - 100 - self.radius * 2)
        x_scale, y_scale = self.x_scale, self.y_scale
        x_delta, y_delta = self.x_delta, self.y_delta
        self._hub_screenpos = {}
        for hub in self._config.hubs:
            x_pos = self._resolution[0] / 2
            x_pos += ((hub.pos[0] + x_delta - x_scale / 2) *
                      (bordered_window[0]) / x_scale if x_scale > 0 else 1)
            y_pos = self._resolution[1] / 2
            y_pos += ((hub.pos[1] + y_delta - y_scale / 2) *
                      (bordered_window[1] / y_scale if y_scale > 0 else 1))
            self._hub_screenpos[hub.name] = (x_pos, y_pos)
        return self._hub_screenpos

    @property
    def surface(self) -> pg.Surface:
        """Returns a surface with all the Hubs for the visualization

        Returns:
            pygame.Surface: A surface containing the background visuals
        """
        if self._surface is not None:
            return self._surface
        surface = pg.Surface(self._resolution)
        surface.fill("darkblue")
        screen_pos = self.hub_screenpositon
        for hub in self._config.hubs:
            for con in hub.connections:
                pg.draw.line(surface, "white", screen_pos[hub.name],
                             screen_pos[con.other_hub.name], 4)
        for hub in self._config.hubs:
            if hub.color != "rainbow":
                pg.draw.circle(surface, hub.color,
                               screen_pos[hub.name], self.radius)
            else:
                pg.draw.circle(surface, "white",
                               screen_pos[hub.name], self.radius)
        self._surface = surface
        return self._surface
