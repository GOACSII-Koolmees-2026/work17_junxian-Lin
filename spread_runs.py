import random
from cells import *

# same rules as spread.py but with no window, so it runs fast
# 60 frames is still 1 second
# same seed every time so the numbers can be checked
random.seed(17)

trials = 100

def run_one(area, start_sick):
	cells = make_cells(area, start_sick)
	frames = 0
	red = start_sick
	while red < len(cells):
		frames = frames + 1
		red = step(cells)
	return frames / 60

# every area with 1 sick cell, then 5 sick cells in the smallest and biggest
tests = [
	["hallway", 1],
	["classroom", 1],
	["cafeteria", 1],
	["park", 1],
	["hallway", 5],
	["park", 5]
]

for test in tests:
	area = test[0]
	start_sick = test[1]
	total = 0
	for i in range(trials):
		seconds = run_one(area, start_sick)
		save(area, start_sick, seconds)
		total = total + seconds
	print(area, start_sick, "average", total / trials)
