from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
from logger import log_event, log_state
import random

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

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20,50)
            vector_1 = self.velocity.rotate(random_angle)
            vector_2 = self.velocity.rotate(-(random_angle))
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid_1.velocity = vector_1 * 1.2
            new_asteroid_2.velocity = vector_2 * 1.2
