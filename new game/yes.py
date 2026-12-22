import pygame

pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()


walk_up_frames = [
    pygame.image.load("stand_up.png").convert_alpha(),
    pygame.image.load("walk_up_1.png").convert_alpha(),
    pygame.image.load("stand_up.png").convert_alpha(),
    pygame.image.load("walk_up_2.png").convert_alpha(),

]
walk_down_frames = [
    pygame.image.load("stand_1.png").convert_alpha(),
    pygame.image.load("walk_down_1.png").convert_alpha(),
    pygame.image.load("stand_1.png").convert_alpha(),
    pygame.image.load("walk_down_2.png").convert_alpha(),

]

walk_l_frames = [
    pygame.image.load("stand_l.png").convert_alpha(),
    pygame.image.load("walk_l.png").convert_alpha(),
]
walk_r_frames = [
    pygame.image.load("stand_r.png").convert_alpha(),
    pygame.image.load("walk_r.png").convert_alpha(),
]
idle_frames = [
    pygame.image.load("stand_1.png").convert_alpha(),
    pygame.image.load("stand_2.png").convert_alpha(),
]



def walk():
    global walk_frames, keys
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        walk_frames = walk_l_frames
        
    elif keys[pygame.K_RIGHT]:
        walk_frames = walk_r_frames
        
    elif keys[pygame.K_UP]:
        walk_frames = walk_up_frames
        
    elif keys[pygame.K_DOWN]:
        walk_frames = walk_down_frames


    else:
        walk_frames = idle_frames


#current Animation state variables
c_frame = 0
last_upd = pygame.time.get_ticks()
ani_cd = 250  # Change frame every 250ms



running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update animation frame 
    walk()
    
    
    #cooldown between frames
    c_time = pygame.time.get_ticks()
    if c_time - last_upd >= ani_cd:
        c_frame = (c_frame + 1) % len(walk_frames)
        last_upd = c_time
    


    # 4. Draw current frame
    screen.fill((200, 200, 200))
    screen.blit(walk_frames[c_frame % len(walk_frames)], (275, 175))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
