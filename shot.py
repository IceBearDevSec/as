import pygame
from constants import LINE_WIDTH
from circleshape import CircleShape
class Shot(CircleShape):
    def draw(self, screen):
        pygame.draw.circle(screen, (200, 200, 200), self.position, self.radius, width=LINE_WIDTH)
    def update(self, dt):
        self.position += self.velocity * dt