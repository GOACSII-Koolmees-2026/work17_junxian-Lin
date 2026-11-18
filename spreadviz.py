from bokeh.plotting import figure, show
from bokeh.layouts import gridplot

def read_times(name):
	f = open(name)
	text = f.read().strip()
	f.close()
	times = []
	for line in text.splitlines():
		times.append(float(line))
	return times

close = read_times("close_data.txt")
far = read_times("far_data.txt")
trials = []
for i in range(len(close)):
	trials.append(i + 1)

# one line for each trial
line = figure(title="Seconds until all 50 cells are infected", width=700, height=350, x_axis_label="Trial", y_axis_label="Seconds")
line.line(trials, close, color="red", line_width=2, legend_label="close")
line.line(trials, far, color="green", line_width=2, legend_label="far")

# average of the 100 trials
close_avg = sum(close) / len(close)
far_avg = sum(far) / len(far)
bar = figure(x_range=["close", "far"], width=700, height=350, title="Average seconds", y_axis_label="Seconds")
bar.vbar(x=["close", "far"], top=[close_avg, far_avg], width=0.5, color=["red", "green"])

print("close average", close_avg)
print("far average", far_avg)
show(gridplot([[line], [bar]]))
