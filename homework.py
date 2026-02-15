import pygame
pygame.init()
screen = pygame.display.set_mode((640,480))
screen.fill(white)
done = False
while not done :
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    pygame.draw.circle(screen,(34,12,56),(300,301),(200),(60))
    pygame.display.flip()