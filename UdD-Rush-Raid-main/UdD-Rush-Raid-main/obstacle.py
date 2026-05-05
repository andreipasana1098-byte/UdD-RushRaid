import pygame
import random


class Obstacle:
    def __init__(self, width, height):
        super().__init__()
        # List of your images
        pics = ['assets/pics/obstacle.png', 'assets/pics/cane.png']
        chosen_pic = random.choice(pics)
        
        try:
            self.image = pygame.image.load(chosen_pic).convert_alpha()
        except:
            # If cane is missing, use the book so it doesn't crash
            self.image = pygame.image.load('assets/pics/obstacle.png').convert_alpha()
            
        self.image = pygame.transform.scale(self.image, (width, height))
        self.rect = self.image.get_rect()
        
        # Set the speed here (Lower is slower)
        self.speed = 7 

    def update(self):
        # This moves the book/cane to the left
        self.rect.x -= self.speed
        if self.rect.right < 0:
            self.kill() # Remove it once it leaves the screen

    def update(self):
        self.rect.x -= self.speed

    def draw(self, surface):
        surface.blit(self.image, self.rect)


class Spawner:
    def __init__(self, x, y):
        self.x = x  # spawn X (usually screen width)
        self.y = y  # spawn Y

        self.obstacles = []
        self.max_objects = 3

        self.gap = random.randint(500, 800)

    def update(self):
        # spawn logic
        if len(self.obstacles) < self.max_objects:
            if not self.obstacles:
                self.spawn()
            else:
                last = self.obstacles[-1]

                # distance check
                if self.x - last.rect.x >= self.gap:
                    self.spawn()

        # move obstacles
        for obstacle in self.obstacles:
            obstacle.update()

        # remove off-screen
        self.obstacles = [o for o in self.obstacles if o.rect.right > 0]

    def spawn(self):
        obstacle = Obstacle(100, 100)

        # IMPORTANT: set position here
        obstacle.rect.topleft = (self.x, self.y)

        self.obstacles.append(obstacle)

        # new gap for next spawn
        self.gap = random.randint(500, 800)

    def draw(self, surface):
        for obstacle in self.obstacles:
            obstacle.draw(surface)