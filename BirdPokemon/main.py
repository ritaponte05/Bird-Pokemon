from logging import disable

import pygame
import textwrap


# pygame setup
pygame.init()
screen = pygame.display.set_mode((414, 736))
clock = pygame.time.Clock()

# text
font = pygame.font.Font('Fonts/Pokemon_GB.ttf', 15)
text = 'Have you seen this bird?'
text_wrapped = textwrap.fill(text, 25)
text_surface = font.render(text_wrapped, False, 'black')
text_surface_rect = text_surface.get_rect()
text_surface_rect.center = ((screen.get_width() / 2), (screen.get_height() / 2) + 100)

# image
class Bird:
    def __init__(self, name, x_pos, y_pos):
        self.name = name
        self.x_pos = x_pos
        self.y_pos = y_pos

    def image(self):
        bird = self
        bird_card = pygame.image.load('Birds/' + bird + '.jpg').convert()

        bird_rect = bird_card.get_rect()
        bird_rect.center = ((screen.get_width() / 2), (screen.get_height() / 2) - 100)
        screen.blit(bird_card, bird_rect)

# buttons
class Button:
    def __init__(self, text, x_pos, y_pos, enabled):
        self.text = text
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.enabled = enabled

    def draw(self):
        button_rect = pygame.rect.Rect((self.x_pos, self.y_pos), (150, 30))

        button_font = pygame.font.Font('Fonts/Pokemon_GB.ttf', 15)
        button_text = button_font.render(self.text, False, self.enabled)
        button_text_rect = button_text.get_rect(center=button_rect.center)

        if self.check_click():
            pygame.draw.rect(screen, pygame.Color('dark grey'), button_rect)
        else:
            pygame.draw.rect(screen, pygame.Color('light grey'), button_rect)

        screen.blit(button_text, button_text_rect)

    def check_click(self):
        mouse_pos = pygame.mouse.get_pos()
        left_click = pygame.mouse.get_pressed()[0]
        number_clicks = pygame.event.get(left_click)
        button_rect = pygame.rect.Rect(self.x_pos, self.y_pos, 150, 25)


        if left_click and button_rect.collidepoint(mouse_pos) and self.enabled:
            return True

        else:
            return False


## Fiquei aqui, não consigo fazer com que passe de uma imagem para outra
def generate_bird_card():

    for i in range(len(bird)):
        i = 0
        Bird.image(str(bird[i]))

        if Button.check_click(button_yes) == False and Button.check_click(button_no) == False:
           i = i + 1
           Bird.image(str(bird[i]))



# variables
button_yes = Button('YES', 132, 500, True)
button_no = Button('NO', 132, 540, True)

bird = ['pigeon', 'crow', 'seagull']

running = True


while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill('white')

    # render game here

    screen.blit(text_surface, text_surface_rect)
    button_yes.draw()
    button_no.draw()
    generate_bird_card()

    # flip() the display to put work on screen
    pygame.display.flip()

    clock.tick(60)  #limits FPS to 60

pygame.quit() # exits loop
