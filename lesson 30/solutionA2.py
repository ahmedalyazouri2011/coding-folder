import pygame

pygame.init()

screen = pygame.display.set_mode((400,300))
done  = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    screen.fill((255,255,255))

    pygame.draw.circle(screen, (0, 255, 0), (100,150),50)

    pygame.draw.circle(screen, (0,255,0), (300,300), 50,3)

    pygame.display.flip()


