import pygame
pygame.init()
time_wasted = 0
screen = pygame.display.set_mode((800, 600))
font = pygame.font.Font(None, 36)
pygame.display.set_caption("Do Nothing Simulator")
caption = font.render("hi welcome to do nothing simulator!!!", True, (255, 255, 255))
caption2 = font.render("all you do is do nothing", True, (255, 255, 255))
running = True
clock = pygame.time.Clock()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    time_wasted += 1
    timewasted = font.render(f"seconds wasted: {time_wasted}",True,(255, 255, 255))
    screen.fill((255, 20, 150))
    screen.blit(caption, (100, 70))
    screen.blit(caption2, (100, 100))
    screen.blit(timewasted, (100, 130))
    pygame.display.flip()
    clock.tick(1)
