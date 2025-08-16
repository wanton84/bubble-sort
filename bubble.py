import pygame
import random

# Initialize pygame
pygame.init()

# Window settings
win_width, win_height = 500, 400
win = pygame.display.set_mode((win_width, win_height))
pygame.display.set_caption("Bubble Sort Visualizer")

# Bar settings
x = 40
y = 40
width = 20
height = [200, 50, 130, 90, 250, 61, 110, 88, 33, 80, 70, 159, 180, 20]

# Colors
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

clock = pygame.time.Clock()

# Draw bars
def show(height, curr_index=None):
    for i in range(len(height)):
        if curr_index is not None and (i == curr_index or i == curr_index + 1):
            color = GREEN
        else:
            color = RED
        bar_x = x + 30 * i
        bar_y = win_height - height[i]  # Draw from bottom
        pygame.draw.rect(win, color, (bar_x, bar_y, width, height[i]))

# Generator function for bubble sort
def bubble_sort(height):
    n = len(height)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if height[j] > height[j + 1]:
                height[j], height[j + 1] = height[j + 1], height[j]
            yield j  # Yield index for highlighting comparison

# Main loop
run = True
sorting = False
sort_generator = None

while run:
    clock.tick(5)  # Slow down sorting speed (5 FPS)

    win.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE] and not sorting:
        sorting = True
        sort_generator = bubble_sort(height)

    if sorting:
        try:
            current = next(sort_generator)
            show(height, current)
        except StopIteration:
            sorting = False
            show(height)
    else:
        show(height)

    pygame.display.update()

pygame.quit()
