import pygame

import map
import player

debug = False
groundHeight = 500

screenW: int
screenH: int

running: bool
tickCount: int

clock: pygame.time.Clock
screen: pygame.Surface
sprites: dict[str, pygame.Surface] = {}
objects: list[map.GameObject] = []
pl: player.Player
