import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))

pygame.display.set_caption("Simple Pygame")

clock = pygame.time.Clock()


ORANGE = (245, 160, 0)
BLUE = (0, 150, 245)
YELLOW = (230, 245, 0)
WHITE = (245, 245, 245)
RED = (245, 50, 0)
GREEN = (0, 245, 20)
PINK = (230, 75, 95)
BG = (30, 30, 30)
player_x = 375
player_y = 275
player = pygame.Rect(player_x, player_y, 15, 15)
speed = 9
active = BG


screen.fill(BG)

running = True
while running:
    
    # Handle events (closing the window)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    player = pygame.Rect(player_x, player_y, 15, 15)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x -= speed
    if keys[pygame.K_RIGHT]:
        player_x += speed
    if keys[pygame.K_UP]:
        player_y -= speed
    if keys[pygame.K_DOWN]:
        player_y += speed
        

    if player_y > 600:
        player_y = 0
    if player_y < 0:
        player_y = 600
        
    if player_x > 800:
        player_x = 0
    if player_x < 0:
        player_x = 800
        
        
    if keys[pygame.K_SPACE]:
        screen.fill(BG)


    if keys[pygame.K_b]:
        active = BLUE
    if keys[pygame.K_r]:
        active = RED
    if keys[pygame.K_g]:
        active = GREEN
    if keys[pygame.K_p]:
        active = PINK
    if keys[pygame.K_w]:
        active = WHITE
    if keys[pygame.K_y]:
        active = YELLOW
    if keys[pygame.K_o]:
        active = ORANGE

    if keys[pygame.K_q]:
        active = BG
       

    pygame.draw.rect(screen, active, player)  

    pygame.display.flip()
    clock.tick(60)

pygame.quit()



