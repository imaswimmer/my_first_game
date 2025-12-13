import pygame
import time
pygame.init()
screen=pygame.display.set_mode((600,400))
pygame.display.set_caption("the Xmas card")

red=(84, 13, 13)
green=(6, 33, 6)
white=(247, 246, 245)

#font setup
font=pygame.font.Font(None,50)

#load image
tree=pygame.image.load("christmas tree.png")
tree=pygame.transform.scale(tree,(100,100))


#draw function
def draw_message(text,y):
    message=font.render(text,True,green)
    screen.blit(message,(100,y))

#game loop
running=True
start_time=time.time()
while running:
    screen.fill(white)

    #show tree
    screen.blit(tree,(300,50))

    #countdown
    seconds=int(time.time()-start_time)
    if seconds < 3:
        draw_message("get ready...",200)
    elif seconds < 6:
        draw_message("3...2...1...",200)
    else:
        draw_message("merry christmas",200)


    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            runnning=False
    pygame.display.flip()

pygame.quit()
