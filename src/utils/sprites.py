import pygame

import vars
import utils.camera

sheet: pygame.Surface

def iInit():
  global sheet, sprites
  sheet = pygame.image.load("static/sprites.png").convert_alpha()
  vars.sprites = {
    # Title & Misc
    "dino_idle": getSprite(76, 6, 88, 90),
    "restart_0": getSprite(2 + 72 * 0, 129, 72, 64),
    "restart_1": getSprite(2 + 72 * 1, 129, 72, 64),
    "restart_2": getSprite(2 + 72 * 2, 129, 72, 64),
    "restart_3": getSprite(2 + 72 * 3, 129, 72, 64),
    "restart_4": getSprite(2 + 72 * 4, 129, 72, 64),
    "restart_5": getSprite(2 + 72 * 5, 129, 72, 64),
    "restart_6": getSprite(2 + 72 * 6, 129, 72, 64),
    "restart_7": getSprite(2 + 72 * 7, 129, 72, 64),
    "letter_0": getSprite(1294 + 20 * 0, 2, 18, 21),
    "letter_1": getSprite(1294 + 20 * 1, 2, 18, 21),
    "letter_2": getSprite(1294 + 20 * 2, 2, 18, 21),
    "letter_3": getSprite(1294 + 20 * 3, 2, 18, 21),
    "letter_4": getSprite(1294 + 20 * 4, 2, 18, 21),
    "letter_5": getSprite(1294 + 20 * 5, 2, 18, 21),
    "letter_6": getSprite(1294 + 20 * 6, 2, 18, 21),
    "letter_7": getSprite(1294 + 20 * 7, 2, 18, 21),
    "letter_8": getSprite(1294 + 20 * 8, 2, 18, 21),
    "letter_9": getSprite(1294 + 20 * 9, 2, 18, 21),
    "letter_h": getSprite(1294 + 20 * 10, 2, 18, 21),
    "letter_i": getSprite(1294 + 20 * 11, 2, 18, 21),
    "game_over": getSprite(1294, 29, 381, 21),
    # Ambient
    "cloud": getSprite(166, 2, 92, 27),
    "ground": getSprite(2, 104, 2400, 24),
    "moon_0": getSprite(954 + 40 * 0, 2, 40, 80),
    "moon_1": getSprite(954 + 40 * 1, 2, 40, 80),
    "moon_2": getSprite(954 + 40 * 2, 2, 40, 80),
    "moon_3": getSprite(954 + 40 * 3, 2, 40, 80),
    "moon_4": getSprite(954 + 40 * 4, 2, 40, 80),
    "moon_5": getSprite(954 + 40 * 5, 2, 40, 80),
    "moon_6": getSprite(954 + 40 * 6, 2, 40, 80),
    "moon_7": getSprite(954 + 40 * 7, 2, 40, 80),
    "star_0": getSprite(1274, 2 + 18 * 0, 18, 16),
    "star_1": getSprite(1274, 2 + 18 * 1, 18, 16),
    "star_2": getSprite(1274, 2 + 18 * 2, 18, 16),
    # Enemies & Obstacles
    "bird_0": getSprite(260, 2, 92, 80),
    "bird_1": getSprite(352, 2, 92, 80),
    "cactus_small_single": getSprite(446, 2, 34, 70),
    "cactus_small_double": getSprite(480, 2, 68, 70),
    "cactus_small_triple": getSprite(548, 2, 102, 70),
    "cactus_big_single": getSprite(652, 2, 50, 100),
    "cactus_big_double": getSprite(702, 2, 100, 100),
    "cactus_big_triple": getSprite(802, 2, 150, 100),
    # Dino
    "dino_idle":             getSprite(1678 + 88 * 0, 2, 88, 94),
    "dino_eyeless":          getSprite(1678 + 88 * 1, 2, 88, 94),
    "dino_run_0":            getSprite(1678 + 88 * 2, 2, 88, 94),
    "dino_run_1":            getSprite(1678 + 88 * 3, 2, 88, 94),
    "dino_dead":             getSprite(1678 + 88 * 4, 2, 88, 94),
    "dino_dead_outlineless": getSprite(1678 + 88 * 5, 2, 88, 94),
    "dino_crouch_0": getSprite(2206, 2, 118, 94),
    "dino_crouch_1": getSprite(2324, 2, 118, 94)
  }

def getSprite(x: int, y: int, w: int, h: int):
  sprite = pygame.Surface((w, h), pygame.SRCALPHA)
  sprite.blit(sheet, (0, 0), (x, y, w, h))
  return sprite

def drawSprite(spr: pygame.Surface, pos: tuple[float, float], mirror = False, scale = (1, 1)):
  sw, sh = spr.get_width(), spr.get_height()
  pos = pos[0] + sw * (1 - scale[0]) * 0.5, pos[1] + sh * (1 - scale[1]) * 0.5
  vars.screen.blit(pygame.transform.flip(pygame.transform.scale_by(spr, scale), mirror, False), utils.camera.offset(pos))
  
def draw(name: str, pos: tuple[float, float], mirror = False, scale = (1, 1)):
  drawSprite(vars.sprites[name], pos, mirror, scale)
