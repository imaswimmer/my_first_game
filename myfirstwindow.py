import pygame
pygame.init()
screen=pygame.display.set_mode((600,400))
pygame.display.set_caption("my first pygame")
red=(92, 6, 11)

running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    screen.fill(red)
    pygame.display.update()

pygame.quit()
