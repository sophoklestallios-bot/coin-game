import random
import pygame


class Coin:
    def __init__(self, screen_width, screen_height):
        self.radius = 12
        self.color = (255, 215, 0)
        
        x = random.randint(self.radius, screen_width - self.radius)
        y = random.randint(self.radius, screen_height - self.radius)
        self.rect = pygame.Rect(x - self.radius, y - self.radius,
                                self.radius * 2, self.radius * 2)

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.rect.center, self.radius)