import pygame
import speech_recognition as sr
import threading

pygame.init()

WIDTH, HEIGHT = 900, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Voice Character Game")

clock = pygame.time.Clock()

player_x = 100
player_y = 350
velocity_y = 0
gravity = 0.8
jump_power = -15
on_ground = True

move_forward = False
recognizer = sr.Recognizer()

def listen():
    global move_forward, velocity_y, on_ground
    while True:
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.3)
                audio = recognizer.listen(source, phrase_time_limit=1)
                text = recognizer.recognize_google(audio).lower()

                if "radha" in text:
                    move_forward = True

                if "krishna" in text and on_ground:
                    move_forward = True
                    velocity_y = jump_power
                    on_ground = False
        except:
            pass

threading.Thread(target=listen, daemon=True).start()

running = True
while running:
    screen.fill((135, 206, 235))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if move_forward:
        player_x += 5

    velocity_y += gravity
    player_y += velocity_y

    if player_y >= 350:
        player_y = 350
        velocity_y = 0
        on_ground = True

    # Ground
    pygame.draw.rect(screen, (34, 177, 76), (0, 430, WIDTH, 70))

    # Cartoon Character (Head + Body)
    pygame.draw.circle(screen, (255, 220, 177), (player_x + 25, player_y - 20), 20)
    pygame.draw.rect(screen, (0, 0, 255), (player_x, player_y, 50, 50))

    pygame.display.update()
    clock.tick(30)

pygame.quit()