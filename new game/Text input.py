import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))

pygame.display.set_caption("Simple Pygame")

clock = pygame.time.Clock()


ORANGE = (245, 160, 0)
BLUE = (0, 150, 245)
YELLOW = (230, 245, 0)
WHITE = (245, 245, 245)
GREY = (100, 100, 100)
RED = (245, 50, 0)
GREEN = (0, 245, 20)
PINK = (230, 75, 95)
BG = (30, 30, 30)





input_rect = pygame.Rect(100, 100, 140, 32)
user_text = 'hi'

base_font = pygame.font.Font(None, 32)


screen.fill(BG)  

text_selected = False
running = True

    
def type_text():
    global user_text, text_selected, box_color    
    if text_selected:       
        box_color = ORANGE
    else:
        box_color = GREY
    
    screen.fill(BG) #reset screen

    pygame.draw.rect(screen, box_color, input_rect) #draw rectangle for text input     add number at end for border

    # Handle events (closing the window)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


        if event.type == pygame.MOUSEBUTTONDOWN: #check if the user clicked on the input box
            if input_rect.collidepoint(event.pos): #if the user clicked on the input box
                text_selected = True #set the text_selected variable to True
            else:
                text_selected = False #set the text_selected variable to False
                
                
                
        if text_selected: #if the user clicked on the input box        
            if event.type == pygame.KEYDOWN: #Type something
                pygame.draw.rect(screen, ORANGE, input_rect, 5) #draw rectangle for text input

                if event.key == pygame.K_BACKSPACE: 
                    user_text = user_text[:-1]    #delete last character
                else:
                    user_text += event.unicode  #add character to the typing string



    text_surface = base_font.render(user_text, True, WHITE) #text
    
    


   

    screen.blit(text_surface, (input_rect.x + 5, input_rect.y + 5)) #print text

    input_rect.w = max(50, text_surface.get_width() + 10) #resize the box and the max function is used to set a minimum width of 50 pixels for the input box. 







running = True
while running:
    
    type_text()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()



