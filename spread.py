import math
import random
import pgzrun

WIDTH = 800
HEIGHT = 600

# close is a hallway, far is a park
mode = "close"
# how many cells start red
start_sick = 1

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

# each cell has its own place, speed and color
class Cell:
	def __init__(self, infected):
		self.r = 12
		self.infected = infected
		if infected:
			self.color = "red"
		else:
				self.color = "green"
		if mode == "close":
			self.pos = Point(random.randint(250, 550), random.randint(180, 420))
		else:
			self.pos = Point(random.randint(self.r, WIDTH - self.r), random.randint(self.r, HEIGHT - self.r))
		self.vel = Vector(random.randint(-3, 3), random.randint(-3, 3))
		# a speed of 0 would just sit there
		if self.vel.h == 0:
			self.vel.h = 2
		if self.vel.v == 0:
				self.vel.v = 2
	def update(self):
		self.pos.move(self.vel)
		if self.pos.x - self.r <= 0:
			self.pos.x = self.r
			self.vel.h = -self.vel.h
		if self.pos.x + self.r >= WIDTH:
				self.pos.x = WIDTH - self.r
				self.vel.h = -self.vel.h
		if self.pos.y - self.r <= 0:
				self.pos.y = self.r
				self.vel.v = -self.vel.v
		if self.pos.y + self.r >= HEIGHT:
			self.pos.y = HEIGHT - self.r
			self.vel.v = -self.vel.v
	def hits(self, other):
		return self.pos.distance(other.pos) <= self.r + other.r
	def draw(self):
		screen.draw.filled_circle((int(self.pos.x), int(self.pos.y)), self.r, self.color)

cells = []
frames = 0

def make_cells():
	global cells
	cells = []
	for i in range(50):
		# the first cells start infected
			cells.append(Cell(i < start_sick))

make_cells()

def draw():
	screen.fill("white")
	for cell in cells:
			cell.draw()

def update():
	global frames
	frames = frames + 1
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
	# everyone is red, save the time and start again
	# 60 frames is 1 second
	if red == len(cells):
		f = open(mode + "_data.txt", "a")
		f.write(str(frames / 60) + "\n")
		f.close()
		frames = 0
		make_cells()

pgzrun.go()
