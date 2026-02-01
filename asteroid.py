import random
from circleshape import CircleShape
from constants import LINE_WIDTH
import pygame
from logger import log_event
from constants import ASTEROID_MIN_RADIUS
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, (200, 200, 200), self.position, self.radius, width=LINE_WIDTH)
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        a = random.uniform(20, 50)
        vela = self.velocity.rotate(a)
        velb = self.velocity.rotate(-a)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        new_asteroid_a = Asteroid(self.position.x, self.position.y, new_radius)
        new_asteroid_a.velocity = vela * 1.2
        new_asteroid_b = Asteroid(self.position.x, self.position.y, new_radius)
        new_asteroid_b.velocity = velb
    
    def update(self, dt):
        self.position += self.velocity * dt
        