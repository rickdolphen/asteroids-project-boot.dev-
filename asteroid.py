from circleshape import CircleShape
from constants import LINE_WIDTH
import pygame


class Asteroid(CircleShape):
    def __init(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        position = self.position
        radius = self.radius
        width = LINE_WIDTH
        pygame.draw.circle(screen, "white", position, radius, width)


    def update(self, dt):
        self.position += (self.velocity * dt)

