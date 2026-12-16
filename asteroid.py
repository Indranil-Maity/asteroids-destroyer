import pygame
import random 

from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS 

class Asteroid(CircleShape):
    
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen:pygame.display) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt) -> None:
        self.position += self.velocity * dt

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            return 
        else:
            log_event("asteroid_split")
            
            rand_ang = random.uniform(20, 50)
            
            vel_1 = self.velocity.rotate(rand_ang) * 1.2
            vel_2 = self.velocity.rotate(-rand_ang) * 1.2

            new_radius = self.radius - ASTEROID_MIN_RADIUS

            astr_1 = Asteroid(self.position.x, self.position.y, new_radius)
            astr_2 = Asteroid(self.position.x, self.position.y, new_radius)

            astr_1.velocity = vel_1
            astr_2.velocity = vel_2


