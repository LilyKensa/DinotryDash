import random
import pygame

import vars
import player
import map
import utils.keys

vars.pl = player.Player()

vars.objects.append(map.Ground())
plantX = 500
for i in range(50):
  vars.objects.append(map.Cactus(plantX, random.choice([
    "cactus_small_single", "cactus_big_single",
    "cactus_small_double", "cactus_big_double",
    "cactus_small_triple", "cactus_big_triple",
  ])))
  plantX += random.randrange(400, 800)
  
quitting = 0
fullscreen = False

def tick():
  global quitting, fullscreen
  
  if utils.keys.isPressed(pygame.K_ESCAPE):
    quitting += 9999 if vars.debug else 1
  else:
    quitting = 0
    
  if quitting > 30:
    vars.running = False
    
  # if utils.keys.isPressedOnce(pygame.K_F11):
  #   pygame.display.toggle_fullscreen()
    
  for obj in vars.objects:
    obj.update()
  vars.pl.update()

def render():
  vars.screen.fill("#f7f7f7")
  for obj in vars.objects:
    obj.draw()
  vars.pl.draw()
