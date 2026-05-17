import random

import pygame
import time

pygame.init()
font_big = pygame.font.SysFont(None, 80)

sprite_sheet = pygame.image.load("img.png")

bird_up = sprite_sheet.subsurface((0, 10, 180, 200))

bird_down = sprite_sheet.subsurface((0, 170, 180, 200))

bird_up = pygame.transform.scale(bird_up, (60, 60))
bird_down = pygame.transform.scale(bird_down, (60, 60))

pipe_img = pygame.image.load("pipe.png")
pipe_img = pygame.transform.scale(pipe_img, (80, 500))

top_pipe_img = pygame.transform.flip(pipe_img, False, True)


screen = pygame.display.set_mode((500, 700))

pipe_height = random.randint(100, 400)
pipe_gap = 180


BLUE = (100, 200, 255)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)

clock = pygame.time.Clock()

bird_x = 100
bird_y = 300

pipe_x = 400
bird_speed = 0

score = 0
font = pygame.font.SysFont(None, 40)

game = True

frame = 0

arr = [3, 2, 1]

for i in arr:
    screen.fill(BLUE)

    text = font_big.render(str(i), True, (255, 255, 255))
    screen.blit(text, (240, 300))

    pygame.display.update()
    time.sleep(1)

while game:
    frame += 1

    if frame % 20 < 10:
        bird_img = bird_up
    else:
        bird_img = bird_down
    clock.tick(60)

    screen.fill(BLUE)

    bird_speed += 0.3
    bird_y += bird_speed

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            game = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:
                bird_speed = -8

    screen.blit(font.render(str(score), True, (0, 0, 0)), (20, 20))

    if pipe_x < -80:
        pipe_x = 500
        pipe_height = random.randint(100, 400)
        score += 1

    pipe_x = pipe_x - 5

    bird = pygame.Rect(bird_x, bird_y, 50, 50)
    top_pipe = pygame.Rect(pipe_x, 0, 80, pipe_height)

    bottom_pipe = pygame.Rect(pipe_x, pipe_height + pipe_gap, 80, 700)


    if bird.colliderect(top_pipe) or bird.colliderect(bottom_pipe):
        game = False

    if bird_y < 0 or bird_y > 700:
        game = False

    screen.blit(top_pipe_img, (pipe_x, pipe_height - 500))
    screen.blit(pipe_img, (pipe_x, pipe_height + pipe_gap))

    screen.blit(bird_img, (bird_x, bird_y))

    pygame.display.update()

pygame.quit()


#  ДОБАВЬ В НАЧАЛО
# pipe_height = random.randint(100, 400)
# pipe_gap = 180
# ОБНОВЛЕНИЕ ТРУБЫ
#
# ЗАМЕНИ
#
# if pipe_x < -80:
#     pipe_x = 500
#     pipe_height = random.randint(100, 400)
#     score += 1
#  ПРАВИЛЬНЫЕ RECT
# top_pipe  = pygame.Rect(pipe_x, 0, 70, pipe_height)
#
# bottom_pipe = pygame.Rect(pipe_x, pipe_height + pipe_gap, 70, 500)
# ПРАВИЛЬНАЯ РИСОВКА
# top_pipe_img = pygame.transform.flip(pipe_img, False, True)
#
# screen.blit(top_pipe_img, (pipe_x, pipe_height - 500))
# screen.blit(pipe_img, (pipe_x, pipe_height + pipe_gap))