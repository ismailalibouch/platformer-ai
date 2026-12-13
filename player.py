class Player:
    def __init__(self,x, y, height, width):
        self.x = x
        self.y = y
        self.v_y = 0
        self.height = height
        self.width = width
        self.on_ground = False

    def move(self, dt, direction, speed):
        self.x += direction*dt*speed

    def gravity(self, dt, g):
            self.v_y += g*dt
            self.y += self.v_y*dt
            self.on_ground = False
    
    def jump(self, jump_power):
        if self.on_ground:
            self.v_y = jump_power




    