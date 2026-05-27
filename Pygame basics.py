import pygame
pygame.init()
screen=pygame.display.set_mode((800,800))
pygame.display.set_caption("My First Screen")
running = True
# Rabbit Sprite Setup
Rabbit_image = pygame.image.load("C:\\Users\\caayd\\OneDrive\\Desktop\\Python\\Rabbit.png")
Rabbit_image = pygame.transform.scale(Rabbit_image,(100,100))
rabbitsprite = Rabbit_image.get_rect()
rabbitsprite.center = (400,400)
# Deer Sprite Setup
Deer_image = pygame.image.load("C:\\Users\\caayd\\OneDrive\\Desktop\\Python\\deer.png")
Deer_image = pygame.transform.scale(Deer_image,(100,100))
deersprite = Deer_image.get_rect()
deersprite.center = (500,600)

#Background Setup
Background_image = pygame.image.load("C:\\Users\\caayd\\OneDrive\\Desktop\\Python\\forest.jpg")
Background_image= pygame.transform.scale(Background_image,(800,800))

while running:
    for events in pygame.event.get():
        if events.type == pygame.QUIT:
            running = False

        if events.type == pygame.MOUSEBUTTONUP:
            rabbitsprite.center = events.pos

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        deersprite.x = deersprite.x-5
    if keys[pygame.K_d]:
        deersprite.x = deersprite.x+5
    if keys[pygame.K_w]:
        deersprite.y= deersprite.y-5
    if keys[pygame.K_s]:
        deersprite.y= deersprite.y+5
        
    
    

    screen.fill("blue") 
    screen.blit(Background_image,(0,0))
    screen.blit(Rabbit_image,rabbitsprite)
    screen.blit(Deer_image,deersprite)
    pygame.display.update()    
pygame.quit()

