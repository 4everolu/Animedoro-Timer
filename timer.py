import pygame 
import sys # allows us to exit program w/o getting errors
from button import Button

pygame.init()

WIDTH, HEIGHT = 900, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Animedoro Timer")

BACKROUND = pygame.image.load("assets/sky.png")
BACKDROP = pygame.image.load("assets/video_player.png")
BUTTON = pygame.image.load("assets/button.png")

TIMER = pygame.font.Font("assets/CHERI___.ttf", 120)

START_AND_STOP_BUTTON = Button(BUTTON, (WIDTH/2, HEIGHT/2+100), 150, 49, "STaRT", pygame.font.Font("assets/IndieFlower.ttf", 25), "white", "#DEB2D3")
ANIMEDORO_BUTTON = Button(None, (410, 190), 99, 26, "animedoro", pygame.font.Font("assets/InternetFriends.ttf", 22), "white", "#DEB2D3")
BREAK_BUTTON = Button(None, (500, 190), 55, 26, "break", pygame.font.Font("assets/InternetFriends.ttf", 22), "white", "#DEB2D3")

ANIMEDORO_LENGTH = 2700 # 2700 secs / 45 mins
BREAK_LENGTH = 1200 # 1200 secs / 20 mins

current_seconds = ANIMEDORO_LENGTH
pygame.time.set_timer(pygame.USEREVENT, 1000) # create timer (name: USEREVENT) to occur every 1000ms (1 second)
started = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if START_AND_STOP_BUTTON.check_for_input(pygame.mouse.get_pos()):
                if started:
                    started = False
                else:
                    started = True
            if ANIMEDORO_BUTTON.check_for_input(pygame.mouse.get_pos()):
                started = False
                current_seconds = ANIMEDORO_LENGTH
            if BREAK_BUTTON.check_for_input(pygame.mouse.get_pos()):
                started = False
                current_seconds = BREAK_LENGTH
            if started:
                START_AND_STOP_BUTTON.text_input = "SToP ~"
                START_AND_STOP_BUTTON.text = pygame.font.Font("assets/IndieFlower.ttf", 25).render(START_AND_STOP_BUTTON.text_input, True, START_AND_STOP_BUTTON.base_color)
            else:
                START_AND_STOP_BUTTON.text_input = "STaRT"
                START_AND_STOP_BUTTON.text = pygame.font.Font("assets/IndieFlower.ttf", 25).render(START_AND_STOP_BUTTON.text_input, True, START_AND_STOP_BUTTON.base_color)

        if event.type == pygame.USEREVENT and started:
            current_seconds -= 1
    
    SCREEN.blit(BACKROUND, (0, 0))
    SCREEN.blit(BACKDROP, (0, 0))

    ANIMEDORO_BUTTON.update(SCREEN)
    ANIMEDORO_BUTTON.change_color(pygame.mouse.get_pos())
    START_AND_STOP_BUTTON.update(SCREEN)
    START_AND_STOP_BUTTON.change_color(pygame.mouse.get_pos())
    BREAK_BUTTON.update(SCREEN)
    BREAK_BUTTON.change_color(pygame.mouse.get_pos())

    if current_seconds >= 0:
        display_seconds = current_seconds % 60
        display_mins = int(current_seconds / 60) 
    TIMER_TEXT = TIMER.render(f"{display_mins:02}:{display_seconds:02}", True, "#FFC53F")
    SCREEN.blit(TIMER_TEXT, TIMER_TEXT.get_rect(center=(WIDTH/2, 290)))

    pygame.display.update()