#given x and y coordinates, find distances from (0,0) and put them in a dict
import math

x_coords = (-2,-1,-0,1,2)
y_coords = (-2,-1,-0,1,2)

grid = [(x,y) for x in x_coords for y in y_coords]

extended_grid = {(x,y): math.hypot(x,y) for x,y in grid}

print(extended_grid)



