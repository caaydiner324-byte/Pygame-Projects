import pygame
pygame.init()

screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption("Spaceship in Space")

running = True

# Spaceship Sprite Setup
Spaceship_image = pygame.image.load("C:\\Users\\caayd\\OneDrive\\Desktop\\Python\\spaceship.png")
Spaceship_image = pygame.transform.scale(Spaceship_image, (120, 120))
spaceship_sprite = Spaceship_image.get_rect()
spaceship_sprite.center = (400, 400)

# Space Background Setup
Space_image = pygame.image.load("C:\\Users\\caayd\\OneDrive\\Desktop\\Python\\space.jpg")
Space_image = pygame.transform.scale(Space_image, (800, 800))

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        spaceship_sprite.x = spaceship_sprite.x-5

    if keys[pygame.K_RIGHT]:
        spaceship_sprite.x = spaceship_sprite.x+5

    if keys[pygame.K_UP]:
        spaceship_sprite.y = spaceship_sprite.y-5

    if keys[pygame.K_DOWN]:
        spaceship_sprite.y = spaceship_sprite.y+5
 

    screen.blit(Space_image, (0, 0))
    screen.blit(Spaceship_image, spaceship_sprite)

    pygame.display.update()

pygame.quit()
