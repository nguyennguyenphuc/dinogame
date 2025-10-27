import pygame
from game.dino import Dinosaur
import sys
import numpy as np
from game.config import BG, SMALL_CACTUS, LARGE_CACTUS, BIRD
import random
from game.obstacle import *
from game.utils import distance
import os
def score(SCREEN, dino_eval, points, game_speed, FONT):
    points += 1
    if points % 300 == 0:
        game_speed += 1
        game_speed = min(40, game_speed)
    text = FONT.render(f'Fitness:{dino_eval.score:.1f}', True, (0, 0, 0))
    text_2 = FONT.render(f'EVALUATE MODE!', True, (0, 0, 0))
    SCREEN.blit(text_2, (850, 20))
    SCREEN.blit(text, (850, 50))
    return points, game_speed

def background(SCREEN, x_pos_bg, y_pos_bg, game_speed):
    image_width = BG.get_width()
    SCREEN.blit(BG, (x_pos_bg, y_pos_bg))
    SCREEN.blit(BG, (image_width + x_pos_bg, y_pos_bg))
    if x_pos_bg <= -image_width:
        x_pos_bg = 0
    x_pos_bg -= game_speed
    return x_pos_bg

def eval(SCREEN,FONT,fps=30):
    
    clock = pygame.time.Clock()
    

    x_pos_bg = 0
    y_pos_bg = 380
    game_speed = 20

    game_speed = 20
    points = 0
    obstacles = []
    dino_eval = Dinosaur()
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if sys.argv[1]=='eval_best':
        w_best_path = os.path.join(base_dir, 'Data', 'w_best.npy')
        w2_best_path=os.path.join(base_dir, 'Data', 'w2_best.npy')
        dino_eval.W = np.load(w_best_path)
        dino_eval.W2 = np.load(w2_best_path)
        print(f'W1: {dino_eval.W}')
        print(f'W2: {dino_eval.W2}')
    elif sys.argv[1]=='eval':
        # print(f'W1: {dino_eval.W}')
        # print(f'W2: {dino_eval.W2}')
        
        w_best = os.path.join(base_dir, 'Data', 'w.npy')
        w2_best=os.path.join(base_dir, 'Data', 'w2.npy')
        with open(w_best,'rb') as f:
            dino_eval.W = np.load(f)
        with open(w2_best,'rb') as f2:
            dino_eval.W2 = np.load(f2)
        print(f'W1: {dino_eval.W}')
        print(f'W2: {dino_eval.W2}')
    dinosaurs = [dino_eval]

    

    run = True
    text1 = FONT.render(f'Jump!', True, (0, 0, 0))
    text2 = FONT.render(f'Duck!', True, (0, 0, 0))
    text3 = FONT.render(f'Run!', True, (0, 0, 0))
    mode = -1
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        SCREEN.fill((255, 255, 255))

        dino_eval.update()
        dino_eval.draw(SCREEN,obstacles)

        if len(dinosaurs) == 0:
            print(f'Dino final score: {dino_eval.score}')
            break
        if dino_eval.dino_run==False:
            dino_eval.score+=0.1
        else:
            dino_eval.score+=1

        if len(obstacles) == 0:
            rand_int = random.randint(0, 2)
            if rand_int == 0:
                obstacles.append(SmallCactus(SMALL_CACTUS, random.randint(0, 2),game_speed))
            elif rand_int == 1:
                obstacles.append(LargeCactus(LARGE_CACTUS, random.randint(0, 2),game_speed))
            elif rand_int == 2:
                if np.random.rand()<0.5:
                        obstacles.append(Bird(BIRD, random.randint(0, 1),game_speed))
                else:
                    obstacles.append(HighBird(BIRD,2,game_speed))
        for obstacle in obstacles:
            obstacle.draw(SCREEN)
            obstacle.update(obstacles, game_speed)
            if dino_eval.rect.colliderect(obstacle.rect):
                dino_eval.score = points
                dinosaurs = []
            else:
                if dino_eval.rect.y == dino_eval.Y_POS or dino_eval.rect.y == dino_eval.Y_POS+40:
                    # output = dino_eval.W @ np.array([dino_eval.rect.y,distance((dino_eval.rect.x, dino_eval.rect.y),obstacle.rect.midtop)],dtype=float).reshape(-1,1)
                    output = dino_eval.W @ np.array([dino_eval.rect.y,obstacle.rect.x,obstacle.rect.y,distance((dino_eval.rect.x, dino_eval.rect.y),obstacle.rect.midtop),game_speed],dtype=float).reshape(-1,1)
                    output   = np.maximum(output,0)
                    output = dino_eval.W2 @ output
                    
                    output = output.reshape(-1)
                    
                    if np.argmax(output)==0 :
                        dino_eval.dino_jump = True
                        dino_eval.dino_run = False
                        dino_eval.dino_duck = False
                    
                        mode = 1
                    elif np.argmax(output)==1 :
                        dino_eval.dino_jump = False
                        dino_eval.dino_run = False
                        dino_eval.dino_duck = True
                        mode = 2   
                    else:
                        dino_eval.dino_jump = False
                        dino_eval.dino_run = True
                        dino_eval.dino_duck = False
                        mode = 3
                # SCREEN.blit(text3, (400, 50))
        if mode==1:
            SCREEN.blit(text1, (400, 50))
        elif mode==2:
            SCREEN.blit(text2, (400, 50))
        elif mode==3:
            SCREEN.blit(text3, (400, 50))
        points, game_speed = score(SCREEN, dino_eval, points, game_speed, FONT)
        x_pos_bg = background(SCREEN, x_pos_bg, y_pos_bg, game_speed)
        clock.tick(int(fps))
        pygame.display.update()