import pygame
from game.config import SCREEN_HEIGHT, SCREEN_WIDTH
import sys
from core.train_mode import train
from core.eval_mode import eval
if __name__ == '__main__':
    pygame.init()
    SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    FONT = pygame.font.Font('Fonts/PressStart2P.ttf', 16)
    if sys.argv[1]=='train':
        train(SCREEN,FONT,num_gen=int(sys.argv[2]),num_dino=int(sys.argv[3]),fps=int(sys.argv[4]))
    elif sys.argv[1]=='eval' or sys.argv[1]=='eval_best' :
        eval(SCREEN,FONT,fps=sys.argv[2])