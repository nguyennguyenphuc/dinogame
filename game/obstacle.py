from game.config import SCREEN_WIDTH
import random
class Obstacle:
    def __init__(self, image, num_ob, game_speed):
        self.image = image
        self.type = num_ob
        self.rect = self.image[self.type].get_rect()
        self.rect.x = SCREEN_WIDTH * game_speed / 20

    def update(self,obstacles,game_speed):
        self.rect.x -= game_speed*0.9
        if self.rect.x < -self.rect.width:
            obstacles.pop()

    def draw(self, SCREEN):
        SCREEN.blit(self.image[self.type], self.rect)


class SmallCactus(Obstacle):
    def __init__(self, image, num_ob,game_speed):
        super().__init__(image, num_ob,game_speed)
        self.rect.y = 325
        self.id = 'sc'


class LargeCactus(Obstacle):
    def __init__(self, image, num_ob,game_speed):
        super().__init__(image, num_ob,game_speed)
        self.rect.y = 300
        self.id = 'lc'

class Bird(Obstacle):
    def __init__(self, image, num_ob,game_speed):
        super().__init__(image, num_ob,game_speed)
        # self.image = image[self.step//5]
        self.rect.y = 250 + random.choice([-50,50,15,-75])
        self.id = 'b'
class HighBird(Obstacle):
    def __init__(self, image, typex,game_speed):
        super().__init__(image, typex,game_speed)
        self.rect.y = 250 - 50
class LowBird(Obstacle):
    def __init__(self, image, typex,game_speed):
        super().__init__(image, typex,game_speed)
        self.rect.y = 250 +10


