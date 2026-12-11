class Platform:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
    

def overlaps_x(a, b):
    if a.x > b.x:
        long = a
        short = b
    else:
        long = b
        short = a
    return long.x - (long.x + short.width) < 0 

def overlaps_y(a,b):
    if a.y > b.y :
            long = a
            short = b
        else:
            long = b
            short = a
    return long.y - (short.y + short.height) < 0

def overlaps(a,b):
     return overlaps_x(a,b) and overlaps_y(a,b)

        