from pygame import *

window_size = (700, 500)
window = display.set_mode(window_size)
display.set_caption('Пинг-Понг')
window_color = (255, 255, 0)

window.fill(window_color)

clock = time.Clock()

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
        if keys[K_DOWN] and self.rect.y < window_size[0] - 80:
            self.rect.y += self.speed

    def update_r(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < window_size[0] - 80:
            self.rect.y += self.speed

FPS = 60
game = True
finish = False
while game:
    for events in event.get():
        if events.type == QUIT:
            game = False





    display.update()
    clock.tick(FPS)