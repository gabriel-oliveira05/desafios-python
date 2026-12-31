# TOCANDO UM MP3 EM PYTHON

import pygame
import time

pygame.init() # tem que iniciar o pygame
pygame.mixer.music.load('desafio021.mp3')

pygame.mixer.music.play()
pygame.event.wait()

while pygame.mixer.music.get_busy():
    time.sleep(0.1)