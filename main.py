import pygame
pygame.init()
screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("My first game screen")
screen.fill((255, 255, 255))
pygame.draw.rect(screen, (255, 0, 0), (220, 140, 200, 200))
font = pygame.font.Font(None, 36)
text = font.render("My First Game", True, (0, 0, 0))
screen.blit(text, (240, 230))
pygame.display.update()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()
