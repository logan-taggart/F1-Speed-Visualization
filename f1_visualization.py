# Imports
import matplotlib
import numpy
import fastf1

from matplotlib import pyplot
from matplotlib.collections import LineCollection

# Specify race details and driver
year = 2025 # Change to desired year
weekend = 4 # Change to desired race weekend number
driver = 'VER' # Change to desired driver code (ex. 'VER' for Max Verstappen)
type = 'R' # R for official race data
colormap = matplotlib.cm.plasma

# Load session data
session = fastf1.get_session(year, weekend, type)
session.load()
weekend = session.event

# Get fastest lap telemetry for the specified driver
lap = session.laps.pick_drivers(driver).pick_fastest()
telemetry = lap.get_telemetry()
x = telemetry['X']
y = telemetry['Y']
speed = telemetry['Speed']

# Prepare data for line segments
points = numpy.array([x, y]).T.reshape(-1, 1, 2)
segments = numpy.concatenate([points[:-1], points[1:]], axis=1)

# Create plot
fig, ax = pyplot.subplots(figsize = (12, 6.75))
fig.suptitle(f'| {year} {weekend.EventName} | {driver} | Speed Map |', size = 24, y = 0.97)

# Plot track outline
ax.plot(x, y, color = 'black', linestyle = '-', linewidth = 16, zorder = 0)

# Create collection of lines for speed visualization
norm = pyplot.Normalize(speed.min(), speed.max())
lc = LineCollection(segments, cmap = colormap, norm = norm, linestyle = '-', linewidth = 5)
lc.set_array(speed)
ax.add_collection(lc)

# Add color bar
cbaxes = fig.add_axes([0.25, 0.08, 0.5, 0.05])
normlegend = matplotlib.colors.Normalize(vmin = speed.min(), vmax = speed.max())
matplotlib.colorbar.ColorbarBase(cbaxes, cmap = colormap, norm = normlegend, orientation = 'horizontal', label = 'Speed (km/h)')

# Final plot adjustments and display
ax.axis('off')
pyplot.subplots_adjust(left = 0.1, right = 0.9, top = 0.9, bottom = 0.12)
pyplot.show()