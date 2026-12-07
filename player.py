class Player:
    def __init__(self,x, y):
        self.x = x
        self.y = y

    def move(self, dt, direction, speed):
        self.x += direction*dt*speed


    