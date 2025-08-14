cam: tuple[float, float] = None
camTarget = 0, 0
smooth = True
speed = 0.26

def get():
  return cam

def set(pos: tuple[float, float]):
  global cam, camTarget, smooth
  if smooth and cam:
    camTarget = pos
  else:
    cam = pos
    
def iPreTick():
  global cam, camTarget, smooth, speed
  if not smooth or not cam:
    return
  
  offsetX = camTarget[0] - cam[0]
  offsetY = camTarget[1] - cam[1]
  cam = cam[0] + offsetX * speed, cam[1] + offsetY * speed

def offset(pos: tuple[float, float]):
  global cam
  return pos if not cam else pos[0] - cam[0], pos[1] - cam[1]

def offsetArea(area: tuple[float, float, float, float]):
  global cam
  return area if not cam else area[0] - cam[0], area[1] - cam[1], area[2], area[3]
