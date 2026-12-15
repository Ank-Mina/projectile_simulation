import pygame
def handling(events,input_box, input_text, input_active, speed):

        for event in events:
            if event.type==pygame.MOUSEBUTTONDOWN:
                
                if input_box.collidepoint(event.pos):
                    input_active=True
                    
                else:
                    input_active=False

            if event.type==pygame.KEYDOWN:
                if input_active:
                    if event.key == pygame.K_BACKSPACE:
                        input_text=input_text[:1]
                    elif event.key == pygame.K_RETURN:
                        try:
                            speed=float(input_text)

                        except ValueError:
                            speed=50

                        input_text=str(speed)

                    elif event.unicode.isdigit() or event.unicode == ".":
                        input_text += event.unicode

        return input_text, input_active, speed