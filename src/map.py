import math
import pygame

import vars
import utils.sprites
import utils.physics

class GameObject:
  x = 0
  y = 0
  box = 0, 0, 0, 0
  solid = False
  damage = False
  
  def __init__(self, pos: tuple[float, float], box: tuple[float, float, float, float], solid, damage):
    self.x = pos[0]
    self.y = pos[1]
    self.box = box
    self.solid = solid
    self.damage = damage
    
  def update():
    return
  
  def draw():
    return

class Ground(GameObject):  
  def __init__(self):
    super().__init__(
      (0, vars.groundHeight), 
      (-10, 0, 20, 10),
      True,
      False
    )
  
  def update(self):
    self.x = vars.pl.x
  
  def draw(self):
    mx = math.floor(vars.pl.x / vars.sprites["ground"].get_width())
    for i in range(mx - 1, mx + 2):
      utils.sprites.draw("ground", (vars.sprites["ground"].get_width() * i, self.y - 10))
    utils.physics.drawDebugBox(self)

class Cactus(GameObject):
  sprName: str
  spr: pygame.Surface = None
  xScale = 1
  yScale = 1
  bounceSpeed = 0.17
  
  def __init__(self, x: float, sprName = "cactus_small_triple"):
    super().__init__(
      (x, vars.groundHeight), 
      (0, 0, 0, 0),
      False,
      True
    )
    self.sprName = sprName
    
  def update(self):
    if not self.spr and self.sprName in vars.sprites:
      self.spr = vars.sprites[self.sprName]
      sw = self.spr.get_width()
      sh = self.spr.get_height()
      inset = 12
      self.box = (-sw * 0.5 + inset, -sh + inset + 10, sw - inset * 2, sh - inset * 2)
      
    self.xScale += (1 - self.xScale) * self.bounceSpeed
    self.yScale += (1 - self.yScale) * self.bounceSpeed

  def draw(self):
    if not self.spr:
      return
    
    utils.sprites.drawSprite(
      self.spr, 
      (
        self.x - self.spr.get_width() * 0.5, 
        self.y - self.spr.get_height() + 10 + self.spr.get_height() * (1 - self.yScale) * 0.5
      ),
      False,
      (self.xScale, self.yScale)
    )
    utils.physics.drawDebugBox(self)
