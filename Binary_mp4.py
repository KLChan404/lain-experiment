import pygame
import numpy as np
from pygame import mixer

width, height = 100, 75
pixel_size = 10
screen_width, screen_height = width * pixel_size, height * pixel_size
FPS = 24

pygame.init()
mixer.init()
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Lain Binary")

font = pygame.font.SysFont('consolas', pixel_size)
digit_surfaces = {
    '0': [None] * 32, 
    '1': [None] * 32
}

for hue in range(32):
    color_light = pygame.Color(0)
    color_light.hsva = (hue * 180 / 32, 100, 80, 100)
    digit_surfaces['0'][hue] = font.render('0', True, color_light)

    color_dark = pygame.Color(0)
    color_dark.hsva = (hue * 180 / 32, 100, 30, 100)
    digit_surfaces['1'][hue] = font.render('1', True, color_dark)

try:
    mixer.music.load('Duvet.mp3')
    mixer.music.set_volume(1.0)

    with open('lain_color.bin', 'rb') as f:
        frames_data = np.frombuffer(f.read(), dtype=np.uint8)

    frames = frames_data.reshape(-1, height, width)

    clock = pygame.time.Clock()
    current_frame = 0
    running = True

    mixer.music.play()
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((0, 0, 0))

        frame = frames[current_frame]
        for y in range(height):
            for x in range(width):
                combined = frame[y, x]
                hue = combined >> 1
                binary = combined & 1

                digit = '1' if binary else '0'
                screen.blit(digit_surfaces[digit][hue], (x * pixel_size, y * pixel_size))
        
        pygame.display.flip()
        current_frame = (current_frame + 1) % len(frames)
        clock.tick(FPS)

except Exception as e:
    print(f"Ошибка: {e}")
finally:
    mixer.music.stop()
    pygame.quit()