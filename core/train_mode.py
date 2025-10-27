import pygame
from core.genetic_algorithm import Genetic
from game.config import BG, SMALL_CACTUS, LARGE_CACTUS, BIRD
import sys
import numpy as np
import random
from game.obstacle import SmallCactus, LargeCactus, LowBird, HighBird, Bird
from game.utils import distance
import os

def score(SCREEN,FONT, points, game_speed, genetic):
    points += 1
    if points % 300 == 0:
        game_speed += 1
        game_speed = min(40, game_speed)
    text_1 = FONT.render(f'Score: {str(points)}', True, (0, 0, 0))
    text_2 = FONT.render(f'Hi Fitness:{genetic.best_score:.1f}', True, (0, 0, 0))
    text_3 = FONT.render(f'TRAINING MODE!', True, (0, 0, 0))
    # SCREEN.blit(text_1, (850, 50))
    SCREEN.blit(text_2, (800, 80))
    SCREEN.blit(text_3, (795, 50))
    return points, game_speed

def statistics(SCREEN,FONT, dinosaurs, game_speed, genetic):
    text_1 = FONT.render(f'Dinosaurs Alive:{str(len(dinosaurs))}', True, (0, 0, 0))
    text_2 = FONT.render(f'Generation:{genetic.gen_count}', True, (0, 0, 0))
    text_3 = FONT.render(f'Game Speed:{str(game_speed)}', True, (0, 0, 0))

    SCREEN.blit(text_1, (50, 450))
    SCREEN.blit(text_2, (50, 480))
    SCREEN.blit(text_3, (50, 510))

def background(SCREEN, x_pos_bg, y_pos_bg, game_speed):
    image_width = BG.get_width()
    SCREEN.blit(BG, (x_pos_bg, y_pos_bg))
    SCREEN.blit(BG, (image_width + x_pos_bg, y_pos_bg))
    if x_pos_bg <= -image_width:
        x_pos_bg = 0
    x_pos_bg -= game_speed
    return x_pos_bg



def train(SCREEN,FONT, num_gen=10, num_dino=100, fps=30):
    clock = pygame.time.Clock()
    
    x_pos_bg = 0
    y_pos_bg = 380
    game_speed = 20

    genetic = Genetic(num_pop=num_dino)
    for num in range(num_gen):
        game_speed = 20
        genetic.gen_count += 1
        if num != 0:
            genetic.next_gen()

        points = 0
        obstacles = []
        dinosaurs = []
        for dino in genetic.gen:
            dinosaurs.append(dino)

        run = True
        while run:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            SCREEN.fill((255, 255, 255))

            for dinosaur in dinosaurs:
                dinosaur.update()
                dinosaur.draw(SCREEN,obstacles)

            if points >= 7000:
                base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
                w_path = os.path.join(base_dir, 'Data', 'w.npy')
                w2_path=os.path.join(base_dir, 'Data', 'w2.npy')
                with open(w_path, 'wb') as f:
                    np.save(f, dinosaurs[0].W)
                with open(w2_path, 'wb') as f2:
                    np.save(f2, dinosaurs[0].W2)
                print('Saved!')
                genetic.best_score = 100000
                pygame.quit()

            if len(dinosaurs) == 0:
                break

            if len(obstacles) == 0:
                rand_int = random.randint(0, 2)
                if rand_int == 0:
                    obstacles.append(SmallCactus(SMALL_CACTUS, random.randint(0, 2),game_speed))
                elif rand_int == 1:
                    obstacles.append(LargeCactus(LARGE_CACTUS, random.randint(0, 2),game_speed))
                elif rand_int == 2:
                    if np.random.rand() < 0.5:
                        obstacles.append(Bird(BIRD, random.randint(0, 1),game_speed))
                    else:
                        obstacles.append(HighBird(BIRD, 2,game_speed),)

            for obstacle in obstacles:
                obstacle.draw(SCREEN)       
                obstacle.update(obstacles,game_speed)
                for i, dinosaur in enumerate(dinosaurs):
                    if dinosaur.rect.colliderect(obstacle.rect):
                        # dinosaur.score = points
                        dinosaurs.pop(i)
                    else:
                        if dinosaur.dino_run == False:
                            dinosaur.score += 0.1
                        else:
                            dinosaur.score += 1
                        if dinosaur.rect.y == dinosaur.Y_POS or dinosaur.rect.y == dinosaur.Y_POS + 40:
                            output = dinosaur.W @ np.array([dinosaur.rect.y, obstacle.rect.x, obstacle.rect.y,
                                    distance((dinosaur.rect.x, dinosaur.rect.y), obstacle.rect.midtop), game_speed],
                                    dtype=float).reshape(-1, 1)
                            output = np.maximum(output, 0)
                            output = dinosaur.W2 @ output
                            output = output.reshape(-1)

                            if np.argmax(output) == 0:
                                dinosaur.dino_jump = True
                                dinosaur.dino_run = False
                                dinosaur.dino_duck = False
                            elif np.argmax(output) == 1:
                                dinosaur.dino_jump = False
                                dinosaur.dino_run = False
                                dinosaur.dino_duck = True
                            else:
                                dinosaur.dino_jump = False
                                dinosaur.dino_run = True
                                dinosaur.dino_duck = False

            points, game_speed = score(SCREEN,FONT, points, game_speed, genetic)
            statistics(SCREEN,FONT, dinosaurs, game_speed, genetic)
            x_pos_bg = background(SCREEN, x_pos_bg, y_pos_bg, game_speed)
            clock.tick(fps)
            pygame.display.update()
        
        genetic.evaluate()
