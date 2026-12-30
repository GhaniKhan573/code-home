import random
import pygame

pygame.init()
screen = pygame.display.set_mode((1100, 600))

pygame.display.set_caption("Attack Pygame")

clock = pygame.time.Clock()


ORANGE = (245, 160, 0)
BLUE = (0, 150, 245)
YELLOW = (230, 245, 0)
WHITE = (245, 245, 245)
GREY = (100, 100, 100)
RESET = (200, 200, 200)
BLACK = (0, 0, 0)
RED = (245, 50, 0)
GREEN = (0, 245, 20)
PINK = (230, 75, 95)
BG = (30, 30, 30)
hp_shard = 0
rocks = 0

input_rect_2 = pygame.Rect(20, 505, 140, 32) #moved to bottom left (x=20, y=500)
input_rect = pygame.Rect(20, 535, 140, 32) 


game_text = "A wild golemite has appeared! Press F to attack or H to heal yourself!"
game_text_2 = "Player HP: 100 | Enemy HP: 70"
base_font = pygame.font.Font(None, 28)

# Set up battle stats and music once before the loop starts
p_hp = 100
e_hp = 70
p_atk = 0
e_atk = 0
flag = False
battle_over = False

pygame.mixer.music.load("old game/battle_1.mp3")
pygame.mixer.music.play()

idle_frames = [
    pygame.transform.scale(pygame.image.load("battle_1a.png").convert_alpha(), (1100, 600)),
    pygame.transform.scale(pygame.image.load("battle_1b.png").convert_alpha(), (1100, 600)),
]

#current Animation state variables
c_frame = 0
last_upd = pygame.time.get_ticks()
ani_cd = 250  # Change frame every 250ms


def type_battle():
    global rocks, game_text, game_text_2, running, p_hp, e_hp, p_atk, e_atk, battle_over

    # Handle events (closing the window and key presses) - ONLY event loop in the game!
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and not battle_over:
            if event.key == pygame.K_f:
                game_text = "You have chosen to attack the enemy!"
                p_atk = random.randint(20,50)
                e_atk = random.randint(9,37)

                p_hp -= e_atk
                e_hp -= p_atk


                print  (f"{GREEN}Player attacks for {p_atk} {RESET}\n {RED} Enemy attacks for {e_atk}\n{GREEN} Player has {p_hp:.0f} left. \n {RED}Enemy has {e_hp:.0f} left. {RESET}")

            elif event.key == pygame.K_h:
                game_text = "You have chosen to heal yourself!"
                p_d = random.uniform(1.2,1.2)
                e_d = random.uniform(1.1,1.3)

                print  (f"{GREEN}Player attacks for 0 {RESET}\n {RED} Enemy attacks for 0 {RESET}")
                p_hp = p_hp * p_d
                e_hp = e_hp * e_d

                if p_hp > 120 + hp_shard:
                    p_hp = 120 + hp_shard
                if e_hp > 100:
                    e_hp = 100



                print(f"{GREEN} Player has {p_hp:.0f} left. \n {RED}Enemy has {e_hp:.0f} left. {RESET}")
                
       
            if p_hp <= 0 and e_hp > 0:
                battle_over = True
                game_text = "Game over, you LOSE."
                game_text_2 = "Restart the game."
                
            elif e_hp <= 0 and p_hp > 0:
                battle_over = True
                game_text = "You WIN!  You earned 50 rocks!."
                game_text_2 = "Time to continue your adventure."
                
                p_position = "deep_forest_2"
                rocks = rocks + 50
                
            elif e_hp <= 0 and p_hp <= 0:
                battle_over = True
                game_text = "Game over, double knock out."
                game_text_2 = "Restart the game."
                
            else:
                game_text_2 = f"Player HP: {p_hp:.0f} | Enemy HP: {e_hp:.0f}"


    #draw text         
    text_surface_2 = base_font.render(game_text_2, True, WHITE) #text
    input_rect_2.w = max(50, text_surface_2.get_width() + 10)

    # Draw the box and text on every frame (outside the event loop)
    text_surface = base_font.render(game_text, True, WHITE) #text
    input_rect.w = max(50, text_surface.get_width() + 10) #resize the box and the max function is used to set a minimum width of 50 pixels for the input box.

    pygame.draw.rect(screen, BLACK, input_rect) #draw rectangle for text input     add number at end for border
    pygame.draw.rect(screen, BLACK, input_rect_2 )

    screen.blit(text_surface, (input_rect.x + 5, input_rect.y + 5)) #print text
    screen.blit(text_surface_2, (input_rect_2.x + 5, input_rect_2.y + 5))


running = True
while running:
    # Update animation frame 
    walk_frames = idle_frames  # Set the current animation frames to idle_frames    
    
    #cooldown between frames
    c_time = pygame.time.get_ticks()
    if c_time - last_upd >= ani_cd:
        c_frame = (c_frame + 1) % len(walk_frames)
        last_upd = c_time

    # 4. Draw current frame
    screen.fill((200, 200, 200))
    screen.blit(walk_frames[c_frame % len(walk_frames)], (0,0))
    
    type_battle()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
