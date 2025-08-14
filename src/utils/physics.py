import math
import pygame

import vars
import utils.camera

Box = tuple[float, float, float, float]
ValidObject = dict["x": float, "y": float, "box": Box]

def center(box: Box):
  return box[0] + box[2] * 0.5, box[1] + box[3] * 0.5

def angle(a: ValidObject, b: ValidObject):
  ax, ay = center(getArea(a))
  bx, by = center(getArea(b))
  return math.atan2(by - ay, bx - ax)

def getArea(obj: ValidObject):
  return obj.x + obj.box[0], obj.y + obj.box[1], obj.box[2], obj.box[3]

def isColliding(a: tuple[float, float, float, float], 
                b: tuple[float, float, float, float]):
  ax, ay, aw, ah = a
  bx, by, bw, bh = b
  
  # Check for separation on the x-axis or y-axis
  return not (
    ax + aw < bx or  # a is to the left of b
    bx + bw < ax or  # a is to the right of b
    ay + ah < by or  # a is above b
    by + bh < ay     # a is below b
  )
  
cache: list[ValidObject] = []

def drawDebugBox(obj: ValidObject):
  if not vars.debug:
    return
  cache.append(obj)

def iPostRender():
  for obj in cache:
    pygame.draw.rect(
      vars.screen, 
      "red", 
      utils.camera.offsetArea(getArea(obj)), 
      1
    )
    pygame.draw.circle(
      vars.screen,
      "blue",
      utils.camera.offset((obj.x, obj.y)),
      2
    )
  
  cache.clear()
