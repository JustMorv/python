
import random

import pygame

pygame.init()

screen = pygame.display.set_mode((500, 700))

BLUE = (100, 200, 255)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)

clock = pygame.time.Clock()

bird_x = 100
bird_y = 300

pipe_x = 400

game = True

score = 0
font = pygame.font.SysFont(None, 40)

while game:

    clock.tick(60)

    screen.fill(BLUE)

    bird_y = bird_y + 5

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            game = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:
                bird_y = bird_y - 80

    pipe_x = pipe_x - 5

    bird = pygame.Rect(bird_x, bird_y, 40, 40)

    top_pipe = pygame.Rect(pipe_x, 0, 70, 250)

    bottom_pipe = pygame.Rect(pipe_x, 450, 70, 700)

    if bird.colliderect(top_pipe):
        print('asdfkashfjasghasgh')



    if bird.colliderect(bottom_pipe):
        print('asdfkashfjasghasgh')

    screen.blit(font.render(str(score), True, (0, 0, 0)), (20, 20))

    if pipe_x < -80:
        pipe_x = 500
        pipe_height = random.randint(100, 400)
        score += 1


    pygame.draw.rect(screen, YELLOW, bird)

    pygame.draw.rect(screen, GREEN, top_pipe)

    pygame.draw.rect(screen, GREEN, bottom_pipe)

    pygame.display.update()

pygame.quit()



# 1)  убрать bird_y += 5
# 2)  поставить bird_speed = 0
# 3) и bird_speed += 0.5
# bird_y += bird_speed
#
# 4)  прыжок
# bird_speed = -8


# сделать “лёгкую игру” (0.3 гравитация)
# сделать “хард” (1.0 гравитация)
# изменить силу прыжка

