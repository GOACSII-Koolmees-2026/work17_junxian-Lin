import os
from bokeh.plotting import figure, show, output_file
from bokeh.layouts import gridplot

areas = ["hallway", "classroom", "cafeteria", "park"]
colors = ["red", "orange", "blue", "green"]

# round 1 files, one time on each line
def read_times(name):
	times = []
	# only if the file is there
	if not os.path.exists(name):
		return times
	f = open(name)
	text = f.read().strip()
	f.close()
	for line in text.splitlines():
		times.append(float(line))
	return times

# round 2 csv, keep the rows for one area and one start_sick
def read_csv(area, start_sick):
	f = open("spread_data.csv")
	lines = f.read().strip().splitlines()
	f.close()
	times = []
	# skip the first line, it is the names
	for line in lines[1:]:
		parts = line.split(",")
		if parts[1] == area and int(parts[4]) == start_sick:
			times.append(float(parts[5]))
	return times

def average(times):
	if len(times) == 0:
		return 0
	return sum(times) / len(times)

# count how many times land in each 0.5 second bin
def histogram(fig, times, color, name):
	size = 0.5
	counts = {}
	for t in times:
		b = int(t / size)
		if b in counts:
			counts[b] = counts[b] + 1
		else:
			counts[b] = 1
	lefts = []
	rights = []
	tops = []
	for b in counts:
		lefts.append(b * size)
		rights.append(b * size + size)
		tops.append(counts[b])
	# see through so you can tell where they overlap
	fig.quad(left=lefts, right=rights, top=tops, bottom=0, color=color, alpha=0.4, legend_label=name)

output_file("spreadviz.html")

# round 2, one histogram for each area
hist = figure(title="Round 2: seconds until all 50 cells are red (1 sick at start)", width=800, height=400, x_axis_label="Seconds", y_axis_label="Number of trials")
averages = []
for i in range(len(areas)):
	times = read_csv(areas[i], 1)
	histogram(hist, times, colors[i], areas[i])
	averages.append(average(times))
	print(areas[i], "average", average(times))

# average for each area
bar = figure(x_range=areas, width=800, height=350, title="Round 2: average seconds (1 sick at start)", y_axis_label="Seconds")
bar.vbar(x=areas, top=averages, width=0.5, color=colors)

# 1 sick vs 5 sick in the smallest and biggest area
names = ["hallway 1", "hallway 5", "park 1", "park 5"]
sick = [average(read_csv("hallway", 1)), average(read_csv("hallway", 5)), average(read_csv("park", 1)), average(read_csv("park", 5))]
for i in range(len(names)):
	print(names[i], "sick average", sick[i])
sickbar = figure(x_range=names, width=800, height=350, title="Round 2: 1 vs 5 sick cells at start", y_axis_label="Seconds")
sickbar.vbar(x=names, top=sick, width=0.5, color=["red", "pink", "green", "lightgreen"])

plots = [[hist], [bar], [sickbar]]

# round 1, close and far
close = read_times("close_data.txt")
far = read_times("far_data.txt")
if len(close) > 0 and len(far) > 0:
	old = figure(title="Round 1: close vs far", width=800, height=400, x_axis_label="Seconds", y_axis_label="Number of trials")
	histogram(old, close, "red", "close")
	histogram(old, far, "green", "far")
	print("round 1 close average", average(close))
	print("round 1 far average", average(far))
	plots.append([old])

show(gridplot(plots))
