import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS, PLAYER_TURN_RATE, PLAYER_SPEED, SHOT_RADIUS, PLAYER_SHOT_SPEED, PLAYER_SHOOT_COOLDOWN
from shots import Shot


class Player(CircleShape):
    containers=None
    def __init__(self, x, y):
        # Call parent constructor with PLAYER_RADIUS
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0  # start facing "up"
        self.velocity = pygame.Vector2(0, 0)
        self.shoot_cooldown = 0  # time until next shot can be fired

    def triangle(self):
        # Calculate the three points of the ship’s triangle
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        # Draw the triangle in white with line width 2
        pygame.draw.polygon(screen, "white", self.triangle(), 2)

    def update(self, dt):
        # Move the player according to velocity and delta time
        self.position += self.velocity * dt
        # Handle shooting cooldown
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= dt
        # Handle input
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt) 
        if keys[pygame.K_SPACE]:
            self.shoot()


    def rotate(self, dt):
        self.rotation += PLAYER_TURN_RATE * dt
    
    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt
    
    def shoot(self):
        if self.shoot_cooldown > 0:
            return  # still cooling down

        self.shoot_cooldown = PLAYER_SHOOT_COOLDOWN

        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        velocity = forward * PLAYER_SHOT_SPEED
        Shot(self.position.x, self.position.y, velocity)

        
