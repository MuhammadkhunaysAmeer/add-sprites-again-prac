
import pygame


pygame.init()


WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Two Sprites Example")


WHITE = (255, 255, 255)
BLUE = (50, 100, 255)
RED = (255, 80, 80)

clock = pygame.time.Clock()


player = pygame.Rect(100, 100, 50, 50)   
enemy = pygame.Rect(400, 300, 50, 50)   

speed = 5


running = True
while running:
    clock.tick(60)  
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

 
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        player.y -= speed
    if keys[pygame.K_DOWN]:
        player.y += speed
    if keys[pygame.K_LEFT]:
        player.x -= speed
    if keys[pygame.K_RIGHT]:
        player.x += speed


    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, player)
    pygame.draw.rect(screen, RED, enemy)

    pygame.display.flip()

pygame.quit()
