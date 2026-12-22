import pygame as pg
from ..drone import Drone
from .background import Background
from .exception import VisualizationException
import math


class BaseObject:
    """Class that represents an object in 2D space

    This object is designed to be placed in a 2D space, inheriting it's global
    position from it's parent + it's relative position. It can be inherited
    and extended with custom functionality whilst keeping these crucial
    functions. It is inspired by Godot's Node System.

    Attributes:
        parent: The object which's processing and position are inherited
        children: The objects which will inherit processing and position
        relative_position: A Vector2 with the object's relative position
        global_position: A Vector2 with the object's global position
    """
    def __init__(self, position: tuple[int | float, int | float] = (0, 0),
                 children: list["BaseObject"] | None = None) -> None:
        """Initializes the BaseObject

        Args:
            position: A tuple that will be converted into relative position
            children: A list of Objects that will become it's children
        """
        self._relative_pos = pg.Vector2(position)
        self.parent: "BaseObject | None" = None
        self.children: list["BaseObject"] = []
        if children is not None:
            for child in children:
                self.add_child(child)

    @property
    def relative_position(self) -> pg.Vector2:
        """Returns the relative position as property

        Returns:
            pygame.Vector2: The relative position
        """
        return self._relative_pos

    @relative_position.setter
    def relative_position(self, pos: pg.Vector2) -> None:
        """Sets the relative position

        Args:
            pos: A pygame.Vector2 with the new relative position
        """
        self._relative_pos = pos

    @property
    def global_position(self) -> pg.Vector2:
        """Returns the global position as property

        Returns:
            pygame.Vector2: The global position
        """
        if self.parent is not None:
            parent_pos = self.parent.global_position
        else:
            parent_pos = pg.Vector2(0, 0)
        return (parent_pos + self._relative_pos)

    def add_child(self, child: "BaseObject") -> None:
        """Adds another BaseObject as a child which inherits from this object

        Args:
            child: The object to add as child of this object
        """
        if child not in self.children:
            child.parent = self
            self.children.append(child)
        else:
            raise VisualizationException("The child is already yours")

    def process(self, dt: float) -> None:
        """A base method designed to be overwritten handling processing

        Args:
            dt: The delta time between this and the last frame
        """
        for child in self.children:
            child.process(dt)

    def draw(self, screen: pg.Surface) -> None:
        """A base method designed to be overwritten handling drawing to screen

        Args:
            screen: The screen surface pygame uses for displaying
        """
        for child in self.children:
            child.draw(screen)


class ImageObject(BaseObject):
    """"Class that extends BaseObject by adding image drawing support

    Attirbutes:
        image: The pygame surface containing an image
        parent: The object which's processing and position are inherited
        children: The objects which will inherit processing and position
        relative_position: A Vector2 with the object's relative position
        global_position: A Vector2 with the object's global position
    """
    def __init__(self, image: str, scale: float = 1,
                 position: tuple[int | float, int | float] = (0, 0),
                 children: list[BaseObject] | None = None,
                 colorkey: pg.typing.ColorLike | None = None) -> None:
        """Initializes the ImageObject

        Args:
            image: The filename of the image.
            scale: The scaling (if any) to appy to the image.
            position: The relative position that will be converted to Vector2
            children: The other objects to add as children
            colorkey: The color to be treated as background color
        """
        super().__init__(position, children)
        self.image: pg.Surface = self._load_image(f"assets/{image}", scale,
                                                  colorkey)

    @staticmethod
    def _load_image(filepath: str, scale: float,
                    colorkey: pg.typing.ColorLike | None) -> pg.Surface:
        """loads an image from a filepath, scales it and colorkey's it

        Args:
            filepath: the full path to the image file
            scale: The scaling to appy to the image
            colorkey: The color that should be treated as background
        """
        try:
            image = pg.image.load(filepath)
        except (FileNotFoundError, PermissionError, IsADirectoryError):
            raise VisualizationException("Could not load image "
                                         f"from {filepath}")
        size: tuple[float, float] = image.get_size()
        size = (size[0] * scale, size[1] * scale)
        image = pg.transform.scale(image, size)
        image.convert()
        if colorkey is not None:
            image.set_colorkey(colorkey, pg.RLEACCEL)
        return image

    def draw(self, screen: pg.Surface) -> None:
        """Draws the image onto the screen

        Args:
            screen: the screen to draw on
        """
        image_rect = self.image.get_rect()
        image_rect.center = self.global_position
        screen.blit(self.image, image_rect)
        super().draw(screen)


class DroneShape(BaseObject):
    """Class that extends BaseObject by adding the shape of a drone

    Attirbutes:
        shape: The pygame surface containing the drone shape
        parent: The object which's processing and position are inherited
        children: The objects which will inherit processing and position
        relative_position: A Vector2 with the object's relative position
        global_position: A Vector2 with the object's global position
    """
    def __init__(self, color: str, scale: float = 1,
                 position: tuple[int | float, int | float] = (0, 0),
                 children: list[BaseObject] | None = None) -> None:
        """Initializes the DroneShape

        Args:
            color: The color of the dot in the center of the drone.
            scale: The scaling (if any) to appy to the image.
            position: The relative position that will be converted to Vector2
            children: The other objects to add as children
        """
        super().__init__(position, children)
        self.shape: pg.Surface = self._create_shape(color, scale)

    def _create_shape(self, color: str, scale: float) -> pg.Surface:
        """Creates the Drone shape

        Args:
            color: The color of the dot in the center of the drone.
            scale: the scaling that should be applied to the shape
        """
        scale *= 100
        size = (10 * scale, 10 * scale)
        surface = pg.Surface(size)
        pg.draw.circle(surface, "white", (3 * scale, 3 * scale), (2 * scale))
        pg.draw.circle(surface, "white", (3 * scale, 7 * scale), (2 * scale))
        pg.draw.circle(surface, "white", (7 * scale, 3 * scale), (2 * scale))
        pg.draw.circle(surface, "white", (7 * scale, 7 * scale), (2 * scale))
        pg.draw.circle(surface, color, (5 * scale, 5 * scale), (1 * scale))
        surface.set_colorkey("black")
        return surface

    def draw(self, screen: pg.Surface) -> None:
        """Draws the shape onto the screen

        Args:
            screen: the screen to draw on
        """
        image_rect = self.shape.get_rect()
        image_rect.center = self.global_position
        screen.blit(self.shape, image_rect)


class DroneObject(BaseObject):
    """Class containing the logic for the visualization to show drones

    Attributes:
        parent: The object which's processing and position are inherited
        children: The objects which will inherit processing and position
        relative_position: A Vector2 with the object's relative position
        global_position: A Vector2 with the object's global position
        done: A boolean showcasing whether the drone is done navigating
    """
    def __init__(self, drone: Drone, bg: Background,
                 children: list["BaseObject"] | None = None) -> None:
        """Initializes the DroneObject

        Args:
            drone: The Drone to be visualized
            bg: The background object containing screenpositions
            children: A list of BaseObjects to be added as children
        """
        pos = bg.hub_screenpositon[drone.start_hub.name]
        super().__init__(pos, children)
        self._drone = drone
        self._bg = bg
        self._turn: float = 0
        self.done = False

    def _get_interpolation_positions(self) -> tuple[tuple[int | float,
                                                          int | float],
                                                    tuple[int | float,
                                                          int | float]]:
        """Gets the screen positions the drone must lerp between for the turn
        
        Returns:
            tuple[tuple[float, float], tuple[float, float]]: The positions
        """
        prev_turn = math.floor(self._turn)
        turn_list = self._drone.taken_path_pygame
        turn = [turn for turn in turn_list if turn[0][0] <= prev_turn][-1]
        restricted = 1 if turn[2] else 0
        prev_hub = self._bg.hub_screenpositon[turn[1][0]]
        next_hub = self._bg.hub_screenpositon[turn[1][1]]
        mid_x = pg.math.lerp(prev_hub[0], next_hub[0], 0.5)
        mid_y = pg.math.lerp(prev_hub[1], next_hub[1], 0.5)
        if turn[0][1] > prev_turn + 1 + restricted:
            return (prev_hub, prev_hub)
        if not restricted:
            return (prev_hub, next_hub)
        if prev_turn + 1 == turn[0][1]:
            return ((mid_x, mid_y), next_hub)
        return (prev_hub, (mid_x, mid_y))

    def process(self, dt: float) -> None:
        """Updates the drone's position based on the current turn

        Args:
            dt: The Delta time since the last frame
        """
        super().process(dt)
        self._turn += dt
        if self._turn >= self._drone.taken_path_pygame[-1][0][1]:
            self.children = []
            self.done = True
        weight = self._turn - math.floor(self._turn)
        a, b = self._get_interpolation_positions()
        self.relative_position.x = pg.math.lerp(a[0], b[0], weight)
        self.relative_position.y = pg.math.lerp(a[1], b[1], weight)
