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

def isPressed(k: int):
  return k in keys

def isPressedOnce(k: int):
  return k in onceKeys
