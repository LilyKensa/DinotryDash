import math
import pygame

import vars
import utils.camera
import utils.physics
import utils.sprites
import utils.keys

class Player:
  x = 50
  y = 50
  xv = 0
  yv = 0
  xScale = 1
  yScale = 1
  bounceSpeed = 0.17
  spr = "dino_idle"
  mirror = False
  alive = True
  noMove = 0
  
  speed = 2.47
  crouchSpeed = 1.32
  fraction = 0.184
  gravity = 0.78
  jumpStrength = -12.39
  jumpFraction = 0.071
  coyote = 3
  
  moving = False
  crouching = False
  groundTick = -9999
  jumpCounter = 0
  box: tuple[float, float, float, float]
  box_default = -32, -82, 64, 68
  box_crouch = -32, -48, 64, 34
  
  def __init__(self, pos: tuple[float, float] = None):
    if pos:
      self.x = pos[0]
      self.y = pos[1]
    else:
      self.x = 50
      self.y = vars.groundHeight
    self.box = self.box_default
  
  def update(self):
    if self.alive:
      if self.noMove:
        self.noMove -= 1
      
      # Update velocity      
      direction = 0
      if utils.keys.isPressed(pygame.K_LEFT):
        direction -= 1
      if utils.keys.isPressed(pygame.K_RIGHT):
        direction += 1
      
      if not self.noMove:
        self.xv += direction * self.speed * (self.crouchSpeed if self.crouching else 1)
        
      if (vars.tickCount - self.groundTick <= self.coyote or 0 < self.jumpCounter < 10)\
      and utils.keys.isPressed(pygame.K_UP, pygame.K_SPACE) and not self.noMove:
        self.groundTick = -9999
        self.jumpCounter += 1
      else:
        self.jumpCounter = 0
        
      if 0 < self.jumpCounter < 10:
        self.yv += self.jumpStrength * ((1 - self.jumpCounter * 0.1) ** 2)
        self.xScale = 0.8
        self.yScale = 1.5
            
      self.xv *= 1 - self.fraction
      
      self.yv += self.gravity
      if self.yv < 0:
        self.yv *= 1 - self.jumpFraction
        
      # Move and collide
      cullSteps = 20
      for _ in range(cullSteps):
        oldX = self.x
        self.x += self.xv / cullSteps
      
        for obj in vars.objects:
          if not obj.solid:
            continue
          
          if utils.physics.isColliding(
            utils.physics.getArea(self),
            utils.physics.getArea(obj)
          ):
            self.x = oldX
            self.xv = 0
            
        oldY = self.y
        self.y += self.yv / cullSteps
      
        for obj in vars.objects:
          if not obj.solid:
            continue
          
          if utils.physics.isColliding(
            utils.physics.getArea(self),
            utils.physics.getArea(obj)
          ):
            if self.yv > 0:
              if vars.tickCount - self.groundTick > self.coyote:
                self.xScale = 1.2
                self.yScale = 0.8
              self.groundTick = vars.tickCount
            self.y = oldY
            self.yv = 0
            
      # Other collisions
      for obj in vars.objects:   
        if not obj.damage:
          continue
        
        if utils.physics.isColliding(
          utils.physics.getArea(self),
          utils.physics.getArea(obj)
        ):
          # self.alive = False
          # break
          kb = 19.38
          angle = utils.physics.angle(obj, self)
          self.xv = math.cos(angle) * kb
          self.yv = min(math.sin(angle) * kb, -12)
          self.noMove = 20
          self.xScale = 1.2
          self.yScale = 1.2
          obj.xScale = 1.2
          obj.yScale = 1.2
            
      running = self.moving and vars.tickCount == self.groundTick and not self.noMove
      
      self.moving = direction != 0
      self.mirror = True if direction < 0 else False if direction > 0 else self.mirror 
      self.crouching = running and utils.keys.isPressed(pygame.K_DOWN)
    else:
      self.xv = 0
      self.yv = 0  
                
    self.spr = "dino_idle"
    if not self.alive:
      self.spr = "dino_dead_outlineless"
    elif self.noMove:
      self.spr = "dino_dead"
    elif running:
      self.spr = f"dino_{"crouch" if self.crouching else "run"}_{(vars.tickCount // 6) % 2}"
    
    self.xScale += (1 - self.xScale) * self.bounceSpeed
    self.yScale += (1 - self.yScale) * self.bounceSpeed
      
    self.box = self.box_default
    if self.crouching:
      self.box = self.box_crouch
    
    utils.camera.set((self.x - vars.screen.get_width() * 0.5, 0))
        
  def draw(self):
    utils.sprites.draw(
      self.spr, 
      (
        round(self.x - vars.sprites[self.spr].get_width() / 2), 
        round(self.y - 92)
      ), 
      self.mirror,
      (self.xScale, self.yScale)
    )
    utils.physics.drawDebugBox(self)
