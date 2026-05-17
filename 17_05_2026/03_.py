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
bird_speed = 0

score = 0
font = pygame.font.SysFont(None, 40)

game = True


while game:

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

    bird = pygame.Rect(bird_x, bird_y, 40, 40)


    top_pipe = pygame.Rect(pipe_x, 0, 70, 250)

    bottom_pipe = pygame.Rect(pipe_x, 450, 70, 700)

    if bird.colliderect(top_pipe):
        print('asdfkashfjasghasgh')

    if bird.colliderect(bottom_pipe):
        print('asdfkashfjasghasgh')


    pygame.draw.rect(screen, YELLOW, bird)

    pygame.draw.rect(screen, GREEN, top_pipe)

    pygame.draw.rect(screen, GREEN, bottom_pipe)

    pygame.display.update()

pygame.quit()


# bird_img = pygame.image.load("img.png")
# bird_img = pygame.transform.scale(bird_img, (40, 40))


# замени
# pygame.draw.rect(screen, YELLOW, bird)
# на
# screen.blit(bird_img, (bird_x, bird_y))



