import pygame


class Player():
    def __init__(self, x, y, width, height):
        pygame.init()
        self.x = x
        self.y = y  
        self.width = width
        self.height = height
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        self.image = pygame.image.load('assets/pics/owl.png').convert_alpha()  # Load the image
        self.image = pygame.transform.scale(self.image, (self.width, self.height))  
        self.gravity = 1.3
        self.jump_power = 30
        self.velocity_y = 0.5       
        self.ground_y = y
        
    def draw(self, surface):
        image_rect = self.image.get_rect(center=self.rect.center)
        surface.blit(self.image, image_rect)
        
    def update(self):
        # Apply gravity
        self.velocity_y += self.gravity
        self.rect.y += self.velocity_y

        # Stop at ground
        if self.rect.y >= self.ground_y:
            self.rect.y = self.ground_y
            self.velocity_y = 0

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event        .key == pygame.K_SPACE and self.rect.y == self.ground_y:
                self.velocity_y -= self.jump_power