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

base_font = pygame.font.Font(None, 32)


screen.fill(BG)

running = True
while running:
    
    # Handle events (closing the window)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False



    text_surface = base_font.render("Hello, World!", True, ORANGE)

    keys = pygame.key.get_pressed()
   

    screen.blit(text_surface, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()



