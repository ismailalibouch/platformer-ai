class Platform:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
    

def overlaps_x(a, b):
    if a.x > b.x:
        right_obj = a
        left_obj = b
    else:
        right_obj = b
        left_obj = a
    return right_obj.x - (left_obj.x + left_obj.width) < 0 

def overlaps_y(a,b):
    if a.y > b.y :
        upper = a
        lower = b
    else:
        upper = b
        lower = a
    return upper.y - (lower.y + lower.height) < 0

def overlaps(a,b):
     return overlaps_x(a,b) and overlaps_y(a,b)

        