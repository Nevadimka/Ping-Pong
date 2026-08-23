from pygame import *


class Gamesprite(sprite.Sprite):
    def __init__(self, speed, player_image, player_x, player_y, size_x, size_y):
        super().__init__()
        self.speed = speed
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(Gamesprite):
    def update_l(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < window_size[1] - 80:
            self.rect.y += self.speed

    def update_r(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < window_size[1] - 80:
            self.rect.y += self.speed

FPS = 60
game = True
finish = False

window_size = (700, 500)
window = display.set_mode(window_size)
display.set_caption('Пинг-Понг')
window_color = (255, 255, 0)

window.fill(window_color)

clock = time.Clock()

racket1 = Player(5, 'racket.png', 30, 200, 50, 150)
racket2 = Player(5, 'racket.png', 620, 200, 50, 150)
ball = Gamesprite(5, 'tenis_ball.png', 325, 225, 50, 50)

speed_x = 2
speed_y = 2

font.init()
font = font.Font(None, 35)
lose1 = font.render('Player 1 lose!', True, (0, 0, 0))
lose2 = font.render('Player 2 lose!', True, (0, 0, 0))

while game:
    for events in event.get():
        if events.type == QUIT:
            game = False

    if not finish:
        window.fill(window_color)
        racket2.update_l()
        racket1.update_r()
        ball.rect.x += speed_x
        ball.rect.y += speed_y
        if ball.rect.y > window_size[1] - 50 or ball.rect.y < 0:
            speed_y *= -1
        if sprite.collide_rect(racket1, ball) or sprite.collide_rect(racket2, ball):
            speed_x *= -1

        if ball.rect.x > window_size[0]:
            window.blit(lose1, (350, 250))
            finish = True
        if ball.rect.x < -50:
            window.blit(lose2, (350, 250))
            finish = True

        ball.reset()
        racket1.reset()
        racket2.reset()




    display.update()
    clock.tick(FPS)