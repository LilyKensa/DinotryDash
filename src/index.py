import pygame

import utils.physics
import vars
import lifecycle
import utils.keys
import utils.sprites
import utils.camera

pygame.init()

pygame.display.set_caption("Dinotry Dash")

vars.screen = pygame.display.set_mode((
  pygame.display.Info().current_w / 2, 
  pygame.display.Info().current_h / 2
))
vars.clock = pygame.time.Clock()

vars.running = True
vars.tickCount = 0

utils.sprites.iInit()

while vars.running:
  utils.keys.iPreTick()
  utils.camera.iPreTick()
  
  for ev in pygame.event.get():
    if ev.type == pygame.QUIT:
      vars.running = False
    if ev.type == pygame.KEYDOWN:
      utils.keys.iOnKeyDown(ev)
    if ev.type == pygame.KEYUP:
      utils.keys.iOnKeyUp(ev)
  
  vars.tickCount += 1
  lifecycle.tick()
  lifecycle.render()
  
  utils.physics.iPostRender()
  
  pygame.display.flip()
  vars.clock.tick(60)

pygame.quit()
