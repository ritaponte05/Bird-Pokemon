#Buttons

# pygame setup
pygame.init()
screen = pygame.display.set_mode((720, 1200))
clock = pygame.time.Clock()
font = pygame.font.SysFont('Arial', 20)
pygame.display.set_caption('Buttons!')


class Button:
    def __init__(self, text, x_pos, y_pos, enabled):
        self.text = text
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.enabled = enabled
        self.draw()

    def draw(self):
        button_text = font.render(self.text, True, 'black')
        button_rect = pygame.rect.Rect(self.x_pos, self.y_pos, 150, 25)

        if self.check_click():
            pygame.draw.rect(screen, 'dark gray', button_rect, 0, 5)
        else:
            pygame.draw.rect(screen, 'light gray', button_rect, 0, 5)

        pygame.draw.rect(screen, 'black', button_rect, 2, 5)
        screen.blit(button_text, (self.x_pos + 3, self.y_pos + 3))

    def check_click(self):
        mouse_pos = pygame.mouse.get_pos()
        left_click = pygame.mouse.get_pressed()[0]
        button_rect = pygame.rect.Rect(self.x_pos, self.y_pos, 150, 25)

        if left_click and button_rect.collidepoint(mouse_pos) and self.enabled:
            return True
        else:
            return False

class Bird:
    def __init__(self, name, x_pos, y_pos):
        self.name = name
        self.x_pos = x_pos
        self.y_pos = y_pos

    def image(self):
        bird = self
        bird = pygame.image.load('Birds/' + self.name + '.png').convert()

        bird_rect = bird.get_rect()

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
    my_button = Button('Click me', x_pos=50, y_pos=50, enabled=True)

    # print(my_button.check_click()) para garantir se quando se clica no botão aparece True

    # flip() the display to put work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()  # exits loop
