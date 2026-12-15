#draw a cute textbox 
import pygame 
def draw_textbox(input_active,screen, input_box, input_text, font, label):

    if input_active:
             colour=(100,200,255)
    else:
             colour=(0,0,0)
    
    pygame.draw.rect(screen, colour, input_box, 2)

    #render text
    text_surface= font.render (input_text, True, (169, 169, 169))
    screen.blit(text_surface, (input_box.x +10, input_box.y +8))

    #label
    screen.blit(label, (input_box.x -210,input_box.y +8))