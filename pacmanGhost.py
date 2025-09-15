import pygame
import math
from math import pi as PI
import copy
from board import borders
import random
import time


class Ghost:
    def __init__(self, x_coord, y_coord, target, speed, img, direct, dead, box, id):
        self.x_pos, self.y_pos = x_coord, y_coord
        self.center_x, self.center_y = self.x_pos + 22, self.y_pos + 22
        self.target = target
        self.speed = speed
        self.img = img
        self.direction = direct
        self.dead = dead
        self.in_box = box
        self.id = id
        self.turns, self.in_box = self.check_collisions()
        self.rect = self.draw()

    def draw(self):
        if (not powerup and not self.dead) or (eaten_ghost[self.id] and powerup and not self.dead):
            screen.blit(self.img, (self.x_pos, self.y_pos))
        elif powerup and not self.dead and not eaten_ghost[self.id]:
            screen.blit(spooked_img, (self.x_pos, self.y_pos))
        else:
            screen.blit(dead_img, (self.x_pos, self.y_pos))
        ghost_rect = pygame.rect.Rect(
            (self.center_x - 18, self.center_y - 18), (36, 36))
        return ghost_rect

    def check_collisions(self):
        num1 = ((HEIGHT - 50) // 32)
        num2 = (WIDTH // 30)
        num3 = 15
        self.turns = [False, False, False, False]
        if 0 < self.center_x // 30 < 29:
            if level[(self.center_y - num3) // num1][self.center_x // num2] == 9:
                self.turns[2] = True
            if level[self.center_y // num1][(self.center_x - num3) // num2] < 3 \
                    or (level[self.center_y // num1][(self.center_x - num3) // num2] == 9 and (
                    self.in_box or self.dead)):
                self.turns[1] = True
            if level[self.center_y //
                     num1][(self.center_x + num3) // num2] < 3 \
                    or (level[self.center_y // num1][(self.center_x + num3) // num2] == 9 and (
                    self.in_box or self.dead)):
                self.turns[0] = True
            if level[(self.center_y + num3) //
                     num1][self.center_x // num2] < 3 \
                    or (level[(self.center_y + num3) // num1][self.center_x // num2] == 9 and (
                    self.in_box or self.dead)):
                self.turns[3] = True
            if level[(self.center_y - num3) //
                     num1][self.center_x // num2] < 3 \
                    or (level[(self.center_y - num3) // num1][self.center_x // num2] == 9 and (
                    self.in_box or self.dead)):
                self.turns[2] = True

            if self.direction == 2 or self.direction == 3:
                if 12 <= self.center_x % num2 <= 18:
                    if level[(self.center_y + num3) // num1][self.center_x // num2] < 3 \
                            or (level[(self.center_y + num3) // num1][self.center_x // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[3] = True
                    if level[(self.center_y - num3) // num1][self.center_x // num2] < 3 \
                            or (level[(self.center_y - num3) // num1][self.center_x // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[2] = True
                if 12 <= self.center_y % num1 <= 18:
                    if level[self.center_y // num1][(self.center_x - num2) // num2] < 3 \
                            or (level[self.center_y // num1][(self.center_x - num2) // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[1] = True
                    if (level[self.center_y // num1][(self.center_x + num2) // num2] < 3
                            or (level[self.center_y // num1][(self.center_x + num2) // num2] == 9 and (
                                    self.in_box or self.dead))):
                        self.turns[0] = True

            if self.direction == 0 or self.direction == 1:
                if 12 <= self.center_x % num2 <= 18:
                    if level[(self.center_y + num3) // num1][self.center_x // num2] < 3 \
                            or (level[(self.center_y + num3) // num1][self.center_x // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[3] = True
                    if level[(self.center_y - num3) // num1][self.center_x // num2] < 3 \
                            or (level[(self.center_y - num3) // num1][self.center_x // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[2] = True
                if 12 <= self.center_y % num1 <= 18:
                    if level[self.center_y // num1][(self.center_x - num3) // num2] < 3 \
                            or (level[self.center_y // num1][(self.center_x - num3) // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[1] = True
                    if level[self.center_y // num1][(
                                                            self.center_x + num3) // num2] < 3 \
                            or (level[self.center_y // num1][(self.center_x + num3) // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[0] = True
        else:
            self.turns[0] = True
            self.turns[1] = True
        if 350 < self.x_pos < 550 and 370 < self.y_pos < 480:
            self.in_box = True
        else:
            self.in_box = False
        return self.turns, self.in_box

    def move_yellow(self):
        if self.direction == 0:
            if self.target[0] > self.x_pos and self.turns[0]:
                self.x_pos += self.speed
            elif not self.turns[0]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
            elif self.turns[0]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                if self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                else:
                    self.x_pos += self.speed
        elif self.direction == 1:
            if self.target[1] > self.y_pos and self.turns[3]:
                self.direction = 3
            elif self.target[0] < self.x_pos and self.turns[1]:
                self.x_pos -= self.speed
            elif not self.turns[1]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
            elif self.turns[1]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                if self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                else:
                    self.x_pos -= self.speed
        elif self.direction == 2:
            if self.target[0] < self.x_pos and self.turns[1]:
                self.direction = 1
                self.x_pos -= self.speed
            elif self.target[1] < self.y_pos and self.turns[2]:
                self.direction = 2
                self.y_pos -= self.speed
            elif not self.turns[2]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
            elif self.turns[2]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                else:
                    self.y_pos -= self.speed
        elif self.direction == 3:
            if self.target[1] > self.y_pos and self.turns[3]:
                self.y_pos += self.speed
            elif not self.turns[3]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
            elif self.turns[3]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                else:
                    self.y_pos += self.speed
        if self.x_pos < -30:
            self.x_pos = 900
        elif self.x_pos > 900:
            self.x_pos -= 30
        return self.x_pos, self.y_pos, self.direction

    def move_red(self):
        if self.direction == 0:
            if self.target[0] > self.x_pos and self.turns[0]:
                self.x_pos += self.speed
            elif not self.turns[0]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
            elif self.turns[0]:
                self.x_pos += self.speed
        elif self.direction == 1:
            if self.target[0] < self.x_pos and self.turns[1]:
                self.x_pos -= self.speed
            elif not self.turns[1]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
            elif self.turns[1]:
                self.x_pos -= self.speed
        elif self.direction == 2:
            if self.target[1] < self.y_pos and self.turns[2]:
                self.direction = 2
                self.y_pos -= self.speed
            elif not self.turns[2]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
            elif self.turns[2]:
                self.y_pos -= self.speed
        elif self.direction == 3:
            if self.target[1] > self.y_pos and self.turns[3]:
                self.y_pos += self.speed
            elif not self.turns[3]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
            elif self.turns[3]:
                self.y_pos += self.speed
        if self.x_pos < -30:
            self.x_pos = 900
        elif self.x_pos > 900:
            self.x_pos -= 30
        return self.x_pos, self.y_pos, self.direction

    def move_blue(self):
        if self.direction == 0:
            if self.target[0] > self.x_pos and self.turns[0]:
                self.x_pos += self.speed
            elif not self.turns[0]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
            elif self.turns[0]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                if self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                else:
                    self.x_pos += self.speed
        elif self.direction == 1:
            if self.target[1] > self.y_pos and self.turns[3]:
                self.direction = 3
            elif self.target[0] < self.x_pos and self.turns[1]:
                self.x_pos -= self.speed
            elif not self.turns[1]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
            elif self.turns[1]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                if self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                else:
                    self.x_pos -= self.speed
        elif self.direction == 2:
            if self.target[1] < self.y_pos and self.turns[2]:
                self.direction = 2
                self.y_pos -= self.speed
            elif not self.turns[2]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
            elif self.turns[2]:
                self.y_pos -= self.speed
        elif self.direction == 3:
            if self.target[1] > self.y_pos and self.turns[3]:
                self.y_pos += self.speed
            elif not self.turns[3]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
            elif self.turns[3]:
                self.y_pos += self.speed
        if self.x_pos < -30:
            self.x_pos = 900
        elif self.x_pos > 900:
            self.x_pos -= 30
        return self.x_pos, self.y_pos, self.direction

    def move_green(self):
        if self.direction == 0:
            if self.target[0] > self.x_pos and self.turns[0]:
                self.x_pos += self.speed
            elif not self.turns[0]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
            elif self.turns[0]:
                self.x_pos += self.speed
        elif self.direction == 1:
            if self.target[1] > self.y_pos and self.turns[3]:
                self.direction = 3
            elif self.target[0] < self.x_pos and self.turns[1]:
                self.x_pos -= self.speed
            elif not self.turns[1]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
            elif self.turns[1]:
                self.x_pos -= self.speed
        elif self.direction == 2:
            if self.target[0] < self.x_pos and self.turns[1]:
                self.direction = 1
                self.x_pos -= self.speed
            elif self.target[1] < self.y_pos and self.turns[2]:
                self.direction = 2
                self.y_pos -= self.speed
            elif not self.turns[2]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
            elif self.turns[2]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                else:
                    self.y_pos -= self.speed
        elif self.direction == 3:
            if self.target[1] > self.y_pos and self.turns[3]:
                self.y_pos += self.speed
            elif not self.turns[3]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
            elif self.turns[3]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                else:
                    self.y_pos += self.speed
        if self.x_pos < -30:
            self.x_pos = 900
        elif self.x_pos > 900:
            self.x_pos -= 30
        return self.x_pos, self.y_pos, self.direction


def draw_misc():
    global powerup
    global remaining_time
    global last_update_time
    global moving
    if powerup:
        current_time = pygame.time.get_ticks()

        if current_time - last_update_time >= 1000:
            last_update_time = current_time
            remaining_time -= 1

        if remaining_time <= 0:
            remaining_time = 10
            powerup = False

        blink = (pygame.time.get_ticks() // 100) % 2 == 0
        if blink:
            powerup_text = font.render("POWER UP!", True, (255, 255, 0))
            screen.blit(powerup_text, (WIDTH + 20, (HEIGHT / 2) + 50))

        countdown_text = font.render(f"{remaining_time}s", True, (255, 255, 255))
        screen.blit(countdown_text, (WIDTH + 20, (HEIGHT / 2) + 80))

    for i in range(lives):
        screen.blit(
            pygame.transform.scale(player_images[0], (30, 30)),
            (WIDTH + 20 + i * 40, (HEIGHT / 2))
        )
    if game_over:
        pygame.draw.rect(screen, '#00e6fc', [265, 215, 370, 120], 0, 10)
        pygame.draw.rect(screen, "#0d1117", [270, 220, 360, 110], 0, 10)
        gameover_text = font.render('Game over! Space bar to restart!', True, '#d52b1e')
        screen.blit(gameover_text, (290, 265))
        moving = False
    if game_won:
        pygame.draw.rect(screen, '#00e6fc', [265, 215, 370, 120], 0, 10)
        pygame.draw.rect(screen, '#151515', [270, 220, 360, 110], 0, 10)
        gameover_text = font.render('Victory! Space bar to restart!', True, '#00ff00')
        screen.blit(gameover_text, (307, 265))
        moving = False


def check_collisions(scor, power, power_count, eaten_ghosts):
    num1 = (HEIGHT - 50) // 32
    num2 = WIDTH // 30
    global IsFruitAppear, current_fruit_position
    if 0 < player_x < 870:
        if level[center_y // num1][center_x // num2] == 1:
            if current_fruit_position is not None and (center_y // num1, center_x // num2) == current_fruit_position:
                scor += 150
                IsFruitAppear = False
                current_fruit_position = None
            else:
                scor += 10
            level[center_y // num1][center_x // num2] = 0
        if level[center_y // num1][center_x // num2] == 2:
            level[center_y // num1][center_x // num2] = 0
            scor += 50
            power = True
            power_count = 0
            eaten_ghosts = [False, False, False, False]
    return scor, power, power_count, eaten_ghosts


def draw_borders():
    num1 = ((HEIGHT - 50) // 32)
    num2 = (WIDTH // 30)
    global IsFruitAppear, current_fruit_position
    for i in range(len(level)):
        for j in range(len(level[i])):
            if level[i][j] == 1:
                if current_fruit_position == (i, j):
                    fruit_image = pygame.image.load('img/apple.png')
                    fruit_image = pygame.transform.scale(fruit_image, (32, 32))
                    fruit_rect = fruit_image.get_rect(center=(
                        j * num2 + (0.5 * num2),
                        i * num1 + (0.5 * num1)
                    ))
                    screen.blit(fruit_image, fruit_rect)
                else:
                    if not IsFruitAppear and random.randint(1, 200) == 1:
                        fruit_image = pygame.image.load('img/apple.png')
                        fruit_image = pygame.transform.scale(fruit_image, (32, 32))
                        fruit_rect = fruit_image.get_rect(center=(
                            j * num2 + (0.5 * num2) - fruit_image.get_width() // 2,
                            i * num1 + (0.5 * num1) - fruit_image.get_height() // 2
                        ))
                        screen.blit(fruit_image, fruit_rect)
                        current_fruit_position = (i, j)
                        IsFruitAppear = True
                    else:
                        pygame.draw.circle(screen, '#faeb7f',
                                           (j * num2 + (0.5 * num2), i * num1 + (0.5 * num1)), 4)
            if level[i][j] == 2 and not flicker:
                pygame.draw.circle(screen, '#faeb7f', (j * num2 + (0.5 * num2),
                                                       i * num1 + (0.5 * num1)), 10)
            if level[i][j] == 3:
                pygame.draw.line(screen, color, (j * num2 + (0.5 * num2), i * num1),
                                 (j * num2 + (0.5 * num2), i * num1 + num1), 3)
            if level[i][j] == 4:
                pygame.draw.line(screen, color, (j * num2, i * num1 + (0.5 * num1)),
                                 (j * num2 + num2, i * num1 + (0.5 * num1)), 3)
            if level[i][j] == 5:
                pygame.draw.arc(screen, color, [(j * num2 - (num2 * 0.4)) - 2,
                                                (i * num1 + (0.5 * num1)), num2, num1], 0, PI / 2, 3)
            if level[i][j] == 6:
                pygame.draw.arc(screen, color, [(j * num2 + (num2 * 0.5)),
                                                (i * num1 + (0.5 * num1)), num2, num1], PI / 2, PI, 3)
            if level[i][j] == 7:
                pygame.draw.arc(screen, color, [(j * num2 + (num2 * 0.5)), (i * num1 - (0.4 * num1)),
                                                num2, num1], PI, 3 * PI / 2, 3)
            if level[i][j] == 8:
                pygame.draw.arc(screen, color, [(j * num2 - (num2 * 0.4)) - 2, (i * num1 - (0.4 * num1)),
                                                num2, num1], 3 * PI / 2, 2 * PI, 3)
            if level[i][j] == 9:
                pygame.draw.line(screen, '#faeb7f', (j * num2, i * num1 + (0.5 * num1)),
                                 (j * num2 + num2, i * num1 + (0.5 * num1)), 3)


def draw_player():
    if direction == 0:
        screen.blit(player_images[counter // 5], (player_x, player_y))
    elif direction == 1:
        screen.blit(pygame.transform.flip(
            player_images[counter // 5], True, False), (player_x, player_y))
    elif direction == 2:
        screen.blit(pygame.transform.rotate(
            player_images[counter // 5], 90), (player_x, player_y))
    elif direction == 3:
        screen.blit(pygame.transform.rotate(
            player_images[counter // 5], 270), (player_x, player_y))


def check_position(centerx, centery):
    turns = [False, False, False, False]
    num1 = (HEIGHT - 50) // 32
    num2 = (WIDTH // 30)
    num3 = 15
    if centerx // 30 < 29:
        if direction == 0:
            if level[centery // num1][(centerx - num3) // num2] < 3:
                turns[1] = True
        if direction == 1:
            if level[centery // num1][(centerx + num3) // num2] < 3:
                turns[0] = True
        if direction == 2:
            if level[(centery + num3) // num1][centerx // num2] < 3:
                turns[3] = True
        if direction == 3:
            if level[(centery - num3) // num1][centerx // num2] < 3:
                turns[2] = True

        if direction == 2 or direction == 3:
            if 12 <= centerx % num2 <= 18:
                if level[(centery + num3) // num1][centerx // num2] < 3:
                    turns[3] = True
                if level[(centery - num3) // num1][centerx // num2] < 3:
                    turns[2] = True
            if 12 <= centery % num1 <= 18:
                if level[centery // num1][(centerx - num2) // num2] < 3:
                    turns[1] = True
                if level[centery // num1][(centerx + num2) // num2] < 3:
                    turns[0] = True
        if direction == 0 or direction == 1:
            if 12 <= centerx % num2 <= 18:
                if level[(centery + num1) // num1][centerx // num2] < 3:
                    turns[3] = True
                if level[(centery - num1) // num1][centerx // num2] < 3:
                    turns[2] = True
            if 12 <= centery % num1 <= 18:
                if level[centery // num1][(centerx - num3) // num2] < 3:
                    turns[1] = True
                if level[centery // num1][(centerx + num3) // num2] < 3:
                    turns[0] = True
    else:
        turns[0] = True
        turns[1] = True

    return turns


def move_player(play_x, play_y):
    if direction == 0 and turns_allowed[0]:
        play_x += player_speed
    elif direction == 1 and turns_allowed[1]:
        play_x -= player_speed
    if direction == 2 and turns_allowed[2]:
        play_y -= player_speed
    elif direction == 3 and turns_allowed[3]:
        play_y += player_speed
    return play_x, play_y


def get_targets(red_x, red_y, blue_x, blue_y,
                green_x, green_y, yellow_x, yellow_y):
    if player_x < 350:
        runaway_x = 700
    else:
        runaway_x = 0
    if player_y < 350:
        runaway_y = 700
    else:
        runaway_y = 0
    return_target = (380, 400)
    if powerup:
        if not red.dead and not eaten_ghost[0]:
            red_target = (runaway_x, runaway_y)
        elif not red.dead and eaten_ghost[0]:
            if 340 < red_x < 560 and 340 < red_y < 500:
                red_target = (400, 100)
            else:
                red_target = (player_x, player_y)
        else:
            red_target = return_target
        if not blue.dead and not eaten_ghost[1]:
            blue_target = (runaway_x, player_y)
        elif not blue.dead and eaten_ghost[1]:
            if 340 < blue_x < 560 and 340 < blue_y < 500:
                blue_target = (400, 100)
            else:
                blue_target = (player_x, player_y)
        else:
            blue_target = return_target
        if not green.dead:
            green_target = (player_x, runaway_y)
        elif not green.dead and eaten_ghost[2]:
            if 340 < green_x < 560 and 340 < green_y < 500:
                green_target = (400, 100)
            else:
                green_target = (player_x, player_y)
        else:
            green_target = return_target
        if not yellow.dead and not eaten_ghost[3]:
            yellow_target = (450, 450)
        elif not yellow.dead and eaten_ghost[3]:
            if 340 < yellow_x < 560 and 340 < yellow_y < 500:
                yellow_target = (400, 100)
            else:
                yellow_target = (player_x, player_y)
        else:
            yellow_target = return_target
    else:
        if not red.dead:
            if 340 < red_x < 560 and 340 < red_y < 500:
                red_target = (400, 100)
            else:
                red_target = (player_x, player_y)
        else:
            red_target = return_target
        if not blue.dead:
            if 340 < blue_x < 560 and 340 < blue_y < 500:
                blue_target = (400, 100)
            else:
                blue_target = (player_x, player_y)
        else:
            blue_target = return_target
        if not green.dead:
            if 340 < green_x < 560 and 340 < green_y < 500:
                green_target = (400, 100)
            else:
                green_target = (player_x, player_y)
        else:
            green_target = return_target
        if not yellow.dead:
            if 340 < yellow_x < 560 and 340 < yellow_y < 500:
                yellow_target = (400, 100)
            else:
                yellow_target = (player_x, player_y)
        else:
            yellow_target = return_target
    return [red_target, blue_target,
            green_target, yellow_target]


class Fruit:
    def __init__(self, x, y, image):
        self.x = x
        self.y = y
        self.image = image
        self.rect = pygame.Rect(self.x, self.y, self.image.get_width(), self.image.get_height())
        self.eaten = False

    def draw(self, screen):
        if not self.eaten:
            screen.blit(self.image, (self.x, self.y))

    def check_collision(self, player_rect):
        if self.rect.colliderect(player_rect):
            self.eaten = True
            return True
        return False


if __name__ == '__main__':
    pygame.init()

    fruit_positions = 0
    current_fruit_position = None
    WIDTH, HEIGHT = 900, 950
    remaining_time = 10
    last_update_time = pygame.time.get_ticks()
    IsFruitAppear = False
    InfoWidth = 200
    InfoHeight = HEIGHT
    screen = pygame.display.set_mode([WIDTH + InfoWidth, HEIGHT])
    timer = pygame.time.Clock()
    fps = 60
    font = pygame.font.Font('freesansbold.ttf', 20)

    level = copy.deepcopy(borders)
    color = '#0000cc'
    PI = math.pi
    player_images = []

    for i in range(1, 5):
        player_images.append(pygame.transform.scale(pygame.image.load(f'img/{i}.png'), (45, 45)))
        red_img = pygame.transform.scale(pygame.image.load(f'img/red.png'), (45, 45))
        green_img = pygame.transform.scale(pygame.image.load(f'img/green.png'), (45, 45))
        blue_img = pygame.transform.scale(pygame.image.load(f'img/blue.png'), (45, 45))
        yellow_img = pygame.transform.scale(pygame.image.load(f'img/yellow.png'), (45, 45))
        spooked_img = pygame.transform.scale(pygame.image.load(f'img/powerup.png'), (45, 45))
        dead_img = pygame.transform.scale(pygame.image.load(f'img/dead.png'), (45, 45))
        apple_img = pygame.transform.scale(pygame.image.load('img/apple.png'), (45, 45))

    player_x, player_y = 375, 663
    player_rect = pygame.Rect(player_x, player_y, 45, 45)
    direction = 0

    red_x, red_y, red_direction = 56, 58, 0
    blue_x, blue_y, blue_direction = 440, 388, 2
    green_x, green_y, green_direction = 440, 400, 2
    yellow_x, yellow_y, yellow_direction = 440, 438, 2

    counter = 0
    flicker = False

    turns_allowed = [False, False, False, False]
    direction_command, power_counter = 0, 0
    player_speed = 2
    score = 0
    powerup = False
    eaten_ghost = [False, False, False, False]
    targets = [(player_x, player_y),
               (player_x, player_y),
               (player_x, player_y),
               (player_x, player_y)]
    red_dead, blue_dead, yellow_dead, green_dead = False, False, False, False
    red_box, blue_box, yellow_box, green_box = False, False, False, False

    moving = False
    ghost_speeds = [2, 2, 2, 2]
    startup_counter = 0
    lives = 3
    game_over, game_won = False, False

    run = True
    while run:
        timer.tick(fps)
        if counter < 19:
            counter += 1
            if counter > 3:
                flicker = False
        else:
            counter = 0
            flicker = True

        if powerup and power_counter < 600:
            power_counter += 1
        elif powerup and power_counter >= 600:
            power_counter = 0
            powerup = False
            eaten_ghost = [False, False, False, False]
        if startup_counter < 90 and not game_over and not game_won:
            moving = False
            startup_counter += 1
        else:
            moving = True

        screen.fill('#151515')

        game_area = pygame.Rect(0, 0, WIDTH, HEIGHT)
        pygame.draw.rect(screen, '#202020', game_area)

        info_panel = pygame.Rect(WIDTH + InfoWidth, 0, InfoWidth, HEIGHT)
        pygame.draw.rect(screen, '#333333', info_panel)

        info_text = font.render(f"Your Info:", True, (255, 255, 255))
        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        lives_text = font.render(f"Lives: {lives}", True, (255, 255, 255))
        screen.blit(info_text, (WIDTH + 20, (HEIGHT / 2) - 100))
        screen.blit(score_text, (WIDTH + 20, (HEIGHT / 2) - 70))
        screen.blit(lives_text, (WIDTH + 20, (HEIGHT / 2) - 40))

        draw_borders()
        center_x = player_x + 23
        center_y = player_y + 24
        if powerup:
            ghost_speeds = [1, 1, 1, 1]
        else:
            ghost_speeds = [2, 2, 2, 2]
        if eaten_ghost[0]:
            ghost_speeds[0] = 2
        if eaten_ghost[1]:
            ghost_speeds[1] = 2
        if eaten_ghost[2]:
            ghost_speeds[2] = 2
        if eaten_ghost[3]:
            ghost_speeds[3] = 2
        if red_dead:
            ghost_speeds[0] = 4
        if blue_dead:
            ghost_speeds[1] = 4
        if green_dead:
            ghost_speeds[2] = 4
        if yellow_dead:
            ghost_speeds[3] = 4

        game_won = True
        for i in range(len(level)):
            if 1 in level[i] or 2 in level[i]:
                game_won = False

        player_circle = pygame.draw.circle(screen, '#0d1117',
                                           (center_x, center_y), 20, 2)
        draw_player()
        red = Ghost(red_x, red_y, targets[0],
                    ghost_speeds[0], red_img,
                    red_direction, red_dead,
                    red_box, 0)
        blue = Ghost(blue_x, blue_y, targets[1],
                     ghost_speeds[1], blue_img,
                     blue_direction, blue_dead,
                     blue_box, 1)
        green = Ghost(green_x, green_y, targets[2],
                      ghost_speeds[2], green_img,
                      green_direction, green_dead,
                      green_box, 2)
        yellow = Ghost(yellow_x, yellow_y, targets[3],
                       ghost_speeds[3], yellow_img,
                       yellow_direction, yellow_dead,
                       yellow_box, 3)

        draw_misc()
        targets = get_targets(red_x, red_y, blue_x, blue_y,
                              green_x, green_y, yellow_x, yellow_y)

        turns_allowed = check_position(center_x, center_y)
        if moving:
            player_x, player_y = move_player(player_x, player_y)
            if not red_dead and not red.in_box:
                red_x, red_y, red_direction = red.move_red()
            else:
                red_x, red_y, red_direction = red.move_yellow()
            if not green_dead and not green.in_box:
                green_x, green_y, green_direction = green.move_green()
            else:
                green_x, green_y, green_direction = green.move_yellow()
            if not blue_dead and not blue.in_box:
                blue_x, blue_y, blue_direction = blue.move_blue()
            else:
                blue_x, blue_y, blue_direction = blue.move_yellow()
            yellow_x, yellow_y, yellow_direction = yellow.move_yellow()
        score, powerup, power_counter, eaten_ghost = check_collisions(
            score, powerup,
            power_counter, eaten_ghost)

        if not powerup:
            if (player_circle.colliderect(
                    red.rect) and not red.dead) or \
                    (player_circle.colliderect(blue.rect) and not blue.dead) or \
                    (player_circle.colliderect(green.rect) and not green.dead) or \
                    (player_circle.colliderect(yellow.rect) and not yellow.dead):
                if lives > 0:
                    lives -= 1
                    startup_counter = 0
                    powerup = False
                    power_counter = 0
                    player_x, player_y = 450, 663
                    direction, direction_command = 0, 0
                    red_x, red_y, red_direction = 56, 58, 0
                    blue_x, blue_y, blue_direction = 440, 388, 2
                    green_x, green_y, green_direction = 440, 438, 2
                    yellow_x, yellow_y, yellow_direction = 440, 438, 2
                    eaten_ghost = [False, False, False, False]
                    red_dead, blue_dead, yellow_dead, green_dead = False, False, False, False
                else:
                    game_over = True
                    moving = False
                    startup_counter = 0
        if powerup and player_circle.colliderect(red.rect) and \
                eaten_ghost[0] and not red.dead:
            if lives > 0:
                powerup = False
                power_counter, startup_counter = 0, 0
                lives -= 1
                player_x, player_y = 450, 663
                direction, direction_command = 0, 0
                red_x, red_y, red_direction = 56, 58, 0
                blue_x, blue_y, blue_direction = 440, 388, 2
                green_x, green_y, green_direction = 440, 438, 2
                yellow_x, yellow_y, yellow_direction = 440, 438, 2
                eaten_ghost = [False, False, False, False]
                red_dead, blue_dead, yellow_dead, green_dead = False, False, False, False
            else:
                game_over = True
                moving = False
                startup_counter = 0
        if powerup and player_circle.colliderect(blue.rect) and \
                eaten_ghost[1] and not blue.dead:
            if lives > 0:
                powerup = False
                power_counter = 0
                lives -= 1
                startup_counter = 0
                player_x, player_y = 450, 663
                direction, direction_command = 0, 0
                red_x, red_y, red_direction = 56, 58, 0
                blue_x, blue_y, blue_direction = 440, 388, 2
                green_x, green_y, green_direction = 440, 438, 2
                yellow_x, yellow_y, yellow_direction = 440, 438, 2

                eaten_ghost = [False, False, False, False]
                red_dead, blue_dead, yellow_dead, green_dead = False, False, False, False
            else:
                game_over = True
                moving = False
                startup_counter = 0
        if powerup and player_circle.colliderect(green.rect) and \
                eaten_ghost[2] and not green.dead:
            if lives > 0:
                powerup = False
                power_counter, startup_counter = 0, 0
                lives -= 1
                player_x, player_y = 450, 663
                direction, direction_command = 0, 0
                red_x, red_y, red_direction = 56, 58, 0
                blue_x, blue_y, blue_direction = 440, 388, 2
                green_x, green_y, green_direction = 440, 438, 2
                yellow_x, yellow_y, yellow_direction = 440, 438, 2

                eaten_ghost = [False, False, False, False]
                red_dead, blue_dead, yellow_dead, green_dead = False, False, False, False
            else:
                game_over = True
                moving = False
                startup_counter = 0
        if powerup and player_circle.colliderect(yellow.rect) and \
                eaten_ghost[3] and not yellow.dead:
            if lives > 0:
                powerup = False
                power_counter, startup_counter = 0, 0
                lives -= 1
                player_x, player_y = 450, 663
                direction, direction_command = 0, 0
                red_x, red_y, red_direction = 56, 58, 0
                blue_x, blue_y, blue_direction = 440, 388, 2
                green_x, green_y, green_direction = 440, 438, 2
                yellow_x, yellow_y, yellow_direction = 440, 438, 2

                eaten_ghost = [False, False, False, False]
                red_dead, blue_dead, yellow_dead, green_dead = False, False, False, False
            else:
                game_over = True
                moving = False
                startup_counter = 0
        if powerup and player_circle.colliderect(red.rect) and not \
                red.dead and not eaten_ghost[0]:
            red_dead = True
            eaten_ghost[0] = True
            score += (2 ** eaten_ghost.count(True)) * 100
        if powerup and player_circle.colliderect(blue.rect) and not \
                blue.dead and not eaten_ghost[1]:
            blue_dead = True
            eaten_ghost[1] = True
            score += (2 ** eaten_ghost.count(True)) * 100
        if powerup and player_circle.colliderect(green.rect) and not \
                green.dead and not eaten_ghost[2]:
            green_dead = True
            eaten_ghost[2] = True
            score += (2 ** eaten_ghost.count(True)) * 100
        if powerup and player_circle.colliderect(yellow.rect) and not \
                yellow.dead and not eaten_ghost[3]:
            yellow_dead = True
            eaten_ghost[3] = True
            score += (2 ** eaten_ghost.count(True)) * 100

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    direction_command = 0
                if event.key == pygame.K_LEFT:
                    direction_command = 1
                if event.key == pygame.K_UP:
                    direction_command = 2
                if event.key == pygame.K_DOWN:
                    direction_command = 3
                if event.key == pygame.K_SPACE and \
                        (game_over or game_won):
                    powerup = False
                    power_counter, startup_counter = 0, 0
                    lives -= 1
                    player_x, player_y = 450, 663
                    direction, direction_command = 0, 0

                    red_x, red_y, red_direction = 56, 58, 0
                    blue_x, blue_y, blue_direction = 440, 388, 2
                    green_x, green_y, green_direction = 440, 438, 2
                    yellow_x, yellow_y, yellow_direction = 440, 438, 2

                    eaten_ghost = [False, False, False, False]
                    red_dead, blue_dead, yellow_dead, green_dead = False, False, False, False

                    score = 0
                    lives = 3
                    level = copy.deepcopy(borders)
                    game_over = False
                    game_won = False

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_RIGHT and \
                    direction_command == 0:  # MOVE UP
                direction_command = direction
            if event.key == pygame.K_LEFT and \
                    direction_command == 1:  # MOVE LEFT
                direction_command = direction
            if event.key == pygame.K_UP and \
                    direction_command == 2:  # MOVE DOWN
                direction_command = direction
            if event.key == pygame.K_DOWN and \
                    direction_command == 3:  # MOVE RIGHT
                direction_command = direction

        if direction_command == 0 and turns_allowed[0]:
            direction = 0
        if direction_command == 1 and turns_allowed[1]:
            direction = 1
        if direction_command == 2 and turns_allowed[2]:
            direction = 2
        if direction_command == 3 and turns_allowed[3]:
            direction = 3

        if player_x > 900:
            player_x = -47
        elif player_x < -50:
            player_x = 897

        if red.in_box and red_dead:
            red_dead = False
        if blue.in_box and blue_dead:
            blue_dead = False
        if green.in_box and green_dead:
            green_dead = False
        if yellow.in_box and yellow_dead:
            yellow_dead = False

        # Display the score
        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        # Adjust position to top-right corner
        margin = 10
        text_width, text_height = score_text.get_size()
        x_position = WIDTH - text_width - margin  # Align to the right with margin
        y_position = margin  # Align to the top with margin

        # Render the text in the correct position
        screen.blit(score_text, (x_position, y_position))

        pygame.display.flip()
    pygame.quit()