import math
import pygame
from physics_of_ball import coordinates
import textbox_detection

#image space 
frame_image= pygame.image.load("basketball.jpeg")
frame_image= pygame.transform.scale(frame_image, (160,160))
background = pygame.image.load("back.png")
width= background.get_width()
height= background.get_height()
scale=0.56
new_width=width*scale
new_height = height*scale
background= pygame.transform.smoothscale(background,(new_width, new_height))


#initial settings 
pygame.init()
screen= pygame.display.set_mode((800,600))
clock=pygame.time.Clock()
t=0

#user input 
font=pygame.font.Font("PressStart2P-Regular.ttf",20)
font2=pygame.font.Font("PressStart2P-Regular.ttf", 10)
input_text=""
input_text2=""
speed=50
angle=45
input_active=False
input_active2=False
label = font.render("speed:", False, (169, 169, 169))
label2= font.render("angle:", False, (169, 169, 169))
#textbox

input_box= pygame.Rect(550,50,180,40)
input_box2= pygame.Rect(550,100,180,40)

#game loop
running=True
starting=False 

while running:
    events = pygame.event.get()
    for event in events:
            if event.type ==pygame.QUIT:
                running=False

   
    input_text, input_active, speed=textbox_detection.handling(events,input_box, input_text, input_active, speed)
    input_text2, input_active2, angle=textbox_detection.handling(events,input_box2, input_text2, input_active2, angle)


    if any(event.type == pygame. KEYDOWN and event.key == pygame.K_RETURN
           for event in events)and input_text.strip() !=""  and input_text2.strip()!="":
         starting=True
         t=0

    screen.fill((20,20,30))
    screen.blit(frame_image,(320,200))
    screen.blit(background,(0,0))
    
    from textbox_style import draw_textbox
    draw_textbox(input_active, screen, input_box, input_text, font, label)
    draw_textbox(input_active2, screen, input_box2, input_text2, font, label2)

    intro=font2.render("(press enter before moving on to the next textbox.)", True,(0,0,0))
    screen.blit(intro, (3,580))

    if starting:
         
        x,y=coordinates(speed,angle,9.81,t)
        screen_x = 50+x*5
        screen_y = 550-y*5
        if screen_x > 800 or screen_y >600 or screen_y<0:
             starting = False
             t=0
             input_text=""
             input_text2=""
             input_active=False
             input_active2=False
             speed=50
             angle=45
        pygame.draw.circle(screen, (100,200,255),(int(screen_x), (int(screen_y))), 15)
        t+=0.02

    


    pygame.display.flip()
    clock.tick(60)


pygame.quit