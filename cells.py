import math
import random

WIDTH = 800
HEIGHT = 600

# each area is a box in the middle of the window, width and height
# hallway is the old close box, park is the whole window like the old far
AREAS = {
	"hallway": [300, 240],
	"classroom": [450, 340],
	"cafeteria": [600, 450],
	"park": [800, 600]
}

# a place on the screen
class Point:
	def __init__(self, x, y):
		self.x = float(x)
		self.y = float(y)
	def move(self, vector):
		self.x = self.x + vector.h
		self.y = self.y + vector.v
	def distance(self, other):
		dx = self.x - other.x
		dy = self.y - other.y
		return math.sqrt(dx * dx + dy * dy)

# h is left and right, v is up and down
class Vector:
	def __init__(self, h, v):
		self.h = float(h)
		self.v = float(v)
	def add(self, otherVector):
		self.h = self.h + otherVector.h
		self.v = self.v + otherVector.v
	def divide(self, scalar):
		if scalar != 0:
			self.h = self.h / scalar
			self.v = self.v / scalar

# the walls of an area
def walls(area):
	w = AREAS[area][0]
	h = AREAS[area][1]
	left = (WIDTH - w) / 2
	top = (HEIGHT - h) / 2
	return [left, top, left + w, top + h]

# each cell has its own place, speed and color
class Cell:
	def __init__(self, infected, area):
		self.r = 12
		self.infected = infected
		if infected:
			self.color = "red"
		else:
			self.color = "green"
		# the cell stays inside these walls the whole time
		self.walls = walls(area)
		left = int(self.walls[0])
		top = int(self.walls[1])
		right = int(self.walls[2])
		bottom = int(self.walls[3])
		self.pos = Point(random.randint(left + self.r, right - self.r), random.randint(top + self.r, bottom - self.r))
		self.vel = Vector(random.randint(-3, 3), random.randint(-3, 3))
		# a speed of 0 would just sit there
		if self.vel.h == 0:
			self.vel.h = 2
		if self.vel.v == 0:
			self.vel.v = 2
	def update(self):
		self.pos.move(self.vel)
		left = self.walls[0]
		top = self.walls[1]
		right = self.walls[2]
		bottom = self.walls[3]
		# bounce off the walls of the area, not the window
		if self.pos.x - self.r <= left:
			self.pos.x = left + self.r
			self.vel.h = -self.vel.h
		if self.pos.x + self.r >= right:
			self.pos.x = right - self.r
			self.vel.h = -self.vel.h
		if self.pos.y - self.r <= top:
			self.pos.y = top + self.r
			self.vel.v = -self.vel.v
		if self.pos.y + self.r >= bottom:
			self.pos.y = bottom - self.r
			self.vel.v = -self.vel.v
	def hits(self, other):
		return self.pos.distance(other.pos) <= self.r + other.r

def make_cells(area, start_sick):
	cells = []
	for i in range(50):
		# the first cells start infected
		cells.append(Cell(i < start_sick, area))
	return cells

# one frame: move everyone, then spread, then count red
def step(cells):
	for cell in cells:
		cell.update()
	for i in range(len(cells)):
		for j in range(i + 1, len(cells)):
			a = cells[i]
			b = cells[j]
			# touch an infected cell and this one gets infected too
			if a.hits(b) and (a.infected or b.infected):
				a.infected = True
				b.infected = True
				a.color = "red"
				b.color = "red"
	red = 0
	for cell in cells:
		if cell.infected:
			red = red + 1
	return red

# save one trial to the csv, the first line is the names
def save(area, start_sick, seconds):
	new_file = True
	try:
		f = open("spread_data.csv")
		if f.read().strip() != "":
			new_file = False
		f.close()
	except FileNotFoundError:
		new_file = True
	f = open("spread_data.csv", "a")
	if new_file:
		f.write("version,area,width,height,start_sick,seconds\n")
	w = AREAS[area][0]
	h = AREAS[area][1]
	f.write("2," + area + "," + str(w) + "," + str(h) + "," + str(start_sick) + "," + str(seconds) + "\n")
	f.close()
