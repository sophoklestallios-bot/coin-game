import random
import pygame


class Enemy:
    def __init__(self, x, y):
        self.color = (220, 50, 50)
        self.rect = pygame.Rect(x, y, 40, 40)
        
        self.speed_x = random.choice([-3, 3])
        self.speed_y = random.choice([-3, 3])

    def update(self, screen_width, screen_height):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        
        if self.rect.left <= 0 or self.rect.right >= screen_width:
            self.speed_x *= -1
        if self.rect.top <= 0 or self.rect.bottom >= screen_height:
            self.speed_y *= -1

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)