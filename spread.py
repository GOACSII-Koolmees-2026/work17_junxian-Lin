import pgzrun
from cells import *

# pick one: hallway, classroom, cafeteria, park
area = "hallway"
# how many cells start red
start_sick = 1

cells = make_cells(area, start_sick)
frames = 0

def draw():
	screen.fill("white")
	# gray box shows the walls of the area
	box = walls(area)
	screen.draw.rect(Rect((box[0], box[1]), (box[2] - box[0], box[3] - box[1])), "gray")
	for cell in cells:
		screen.draw.filled_circle((int(cell.pos.x), int(cell.pos.y)), cell.r, cell.color)

def update():
	global frames, cells
	frames = frames + 1
	red = step(cells)
	# everyone is red, save the time and start again
	# 60 frames is 1 second
	if red == len(cells):
		save(area, start_sick, frames / 60)
		frames = 0
		cells = make_cells(area, start_sick)

pgzrun.go()
