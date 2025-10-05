import pygame
import random
from constants import *
from circleshape import CircleShape

class Asteroid(CircleShape):
    containers = None  # will be set in main.py

    def __init__(self, x, y, radius, velocity):
        super().__init__(x, y, radius)
        self.velocity = velocity  # give each asteroid a direction + speed

    def draw(self, screen):
        # Draw the asteroid as a circle outline
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        # Move in a straight line at constant speed
        self.position += self.velocity * dt

    def split(self):
        # Always destroy the current asteroid
        self.kill()

        # If this asteroid is already the smallest size, stop here
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # Pick a random angle between 20 and 50 degrees
        random_angle = random.uniform(20, 50)

        # Create two new velocity vectors rotated in opposite directions
        vel1 = self.velocity.rotate(random_angle) * 1.2
        vel2 = self.velocity.rotate(-random_angle) * 1.2

        # New radius is reduced by ASTEROID_MIN_RADIUS
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Spawn two smaller asteroids at the same position
        Asteroid(self.position.x, self.position.y, new_radius, vel1)
        Asteroid(self.position.x, self.position.y, new_radius, vel2)
    
