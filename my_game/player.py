import pygame


class Player:
    def __init__(self, x, y):
        self.speed = 5
        self.color = (50, 200, 100)
        self.rect = pygame.Rect(x, y, 40, 40)  # θέση (x, y) και μέγεθος 40x40

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed

    def update(self, screen_width, screen_height):
        self.handle_input()
        # Κρατάμε τον παίκτη μέσα στην οθόνη
        self.rect.clamp_ip(pygame.Rect(0, 0, screen_width, screen_height))

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)