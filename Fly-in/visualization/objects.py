import pygame as pg
from ..classes import FlyInException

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
    
    # @global_position.setter
    # def global_position(self, pos) -> None:
    #     my_pos = self.global_position
    #     diff = pos - my_pos
    #     self.relative_position = self.relative_position + diff

    def add_child(self, child: "BaseObject") -> None:
        if child not in self.children:
            child.parent = self
            self.children.append(child)
        else:
            raise FlyInException("The child is already yours")

    def process(self) -> None:
        for child in self.children:
            child.process()
    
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

    # def draw(self) -> tuple[pg.Surface, pg.Rect]:
    #     image_rect = self.image.get_rect()
    #     image_rect.center = self.global_position
    #     return (self.image, image_rect)

    def draw(self, screen: pg.Surface) -> None:
        image_rect = self.image.get_rect()
        image_rect.center = self.global_position
        screen.blit(self.image, image_rect)
        super().draw(screen)
