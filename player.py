from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, THRUST, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS
import pygame
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0

    
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotation -= PLAYER_TURN_SPEED * dt
        if keys[pygame.K_d]:
            self.rotation += PLAYER_TURN_SPEED * dt

        forward = pygame.Vector2(0, 1).rotate(self.rotation)

        if keys[pygame.K_w]:
            self.velocity += forward * THRUST * dt
        if keys[pygame.K_s]:
            self.velocity -= forward * THRUST * dt
        
        self.position += self.velocity * dt

        if self.shot_cooldown > 0:
            self.shot_cooldown -= dt

        if keys[pygame.K_SPACE] and self.shot_cooldown <= 0:
            self.shoot()

    def shoot(self):
        shot = Shot(self.position.x, self.position.y)

        forward = pygame.Vector2(0,1).rotate(self.rotation)
        shot.velocity = forward * PLAYER_SHOOT_SPEED

        self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS



    
