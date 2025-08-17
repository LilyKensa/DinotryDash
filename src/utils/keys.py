import pygame

onceKeys: dict[int, bool] = {}
keys: dict[int, bool] = {}

def iOnKeyDown(ev: pygame.event.Event):
  keys[ev.key] = True
  onceKeys[ev.key] = True

def iOnKeyUp(ev: pygame.event.Event):
  del keys[ev.key]
  
def iPreTick():
  onceKeys.clear()

def isPressed(*q: tuple[int]):
  return any(k in keys for k in q)

def isPressedOnce(k: int):
  return k in onceKeys
