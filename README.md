# Does standing closer spread a cold faster?

**CS II: Analyzing Data with Python, Capstone. Junxian Lin, Green School South Africa (teacher: Mr Koolmees)**

![cover](capstone_cover_600x400.png)

## My question
If students stand closer together, does a cold reach the whole class faster?

## What the simulation does
- 50 cells (students) move in straight lines and bounce off the walls of their area.
- 1 cell (or 5) starts red, which means sick. The rest are green.
- If a red cell touches a green cell, the green one turns red.
- When all 50 are red, the time gets saved. 60 frames = 1 second.
- In round 2 the cells stay inside their area the whole time. There are 4 areas (sizes in pixels, the window is 800x600):

| area | size | cells per 10,000 px² |
|---|---|---|
| hallway | 300 x 240 | 6.9 |
| classroom | 450 x 340 | 3.3 |
| cafeteria | 600 x 450 | 1.9 |
| park | 800 x 600 | 1.0 |

## How to run it
- `pip install pgzero bokeh`
- Watch it: change `area` and `start_sick` at the top of `spread.py`, then `python spread.py`. Each finished trial is added to `spread_data.csv`.
- Run lots of trials fast (no window): `python spread_runs.py`. It does 100 trials for each test and adds them to `spread_data.csv`. It uses `random.seed(17)` so you get the same numbers every time.
- Charts: `python spreadviz.py` (Bokeh histograms and bar charts, opens in the browser).

## Files
- `cells.py`: the Point, Vector and Cell classes, the areas, and the rules (move, spread, save)
- `spread.py`: the Pygame Zero version you can watch
- `spread_runs.py`: the fast version with no window
- `spreadviz.py`: the Bokeh charts
- `spread_data.csv`: round 2 data (columns: version, area, width, height, start_sick, seconds)
- `close_data.txt`, `far_data.txt`: round 1 data (100 trials each, I did not change these)

## Findings
Round 1 (Nov 18): close average 6.9 s, far average 8.6 s (from my progress report). But in round 1 the close cells only started close and then moved all over the window, so it was not a fair test.

Round 2 (Dec 1), 100 trials for each test:

| test | average (s) | median (s) | fastest (s) | slowest (s) |
|---|---|---|---|---|
| hallway, 1 sick | 1.48 | 1.42 | 0.82 | 2.90 |
| classroom, 1 sick | 3.08 | 2.99 | 1.92 | 4.72 |
| cafeteria, 1 sick | 5.04 | 5.03 | 3.07 | 8.17 |
| park, 1 sick | 8.24 | 8.07 | 4.80 | 16.10 |
| hallway, 5 sick | 0.93 | 0.88 | 0.37 | 1.70 |
| park, 5 sick | 6.05 | 5.81 | 3.97 | 11.42 |

- Every time the area got bigger, the average time got slower. The park took about 5.6 times as long as the hallway.
- Areas next to each other overlap a bit on the histogram, but the hallway and the park never overlap: the slowest hallway run (2.90 s) was faster than the fastest park run (4.80 s).
- Starting with 5 sick cells made it faster, but the size of the area made a bigger difference.
- So my answer is **yes**, in my simulation a cold reaches everyone faster when they are closer together.

Limits: cells are not people. They never stop or avoid each other, every touch makes you sick right away, and there is no air, masks or staying home. The times are simulation seconds, not real days.

## Sources
- Centers for Disease Control and Prevention. "About Common Cold." *CDC*, 19 Feb. 2026, www.cdc.gov/common-cold/about/index.html. Accessed 1 Dec. 2026.
- Chu, Derek K., et al. "Physical Distancing, Face Masks, and Eye Protection to Prevent Person-to-Person Transmission of SARS-CoV-2 and COVID-19: A Systematic Review and Meta-Analysis." *The Lancet*, vol. 395, no. 10242, 2020, pp. 1973-87, https://doi.org/10.1016/S0140-6736(20)31142-9.

The CDC says most cold viruses spread through droplets from coughs and sneezes and through close contact. Chu and others looked at 44 studies and found less spread when people were 1 m or more apart, and more protection the further apart they were.

## Timeline
- Nov 7: picked my question
- Nov 16: research plan
- Nov 18: made the simulation and got round 1 data
- Nov 26: got feedback from Mr Koolmees
- Dec 1: round 2 (areas, start_sick, CSV, histograms) and presentation
