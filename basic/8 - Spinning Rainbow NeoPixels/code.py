
from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.3

#colors
colors = [
    (255, 0, 0),      # Red
    (255, 127, 0),    # Orange
    (255, 255, 0),    # Yellow
    (0, 255, 0),      # Green
    (0, 0, 255),      # Blue
    (75, 0, 130),     # Indigo
    (148, 0, 211),    # Violet
    (255, 0, 255),    # Magenta
    (255, 255, 255),  # White
    (0, 255, 255)     # Cyan
]

while True:
    for i in range(10):
        cpx.pixels[i] = colors[i]
    if cpx.switch:
        colors.insert(0, colors.pop())
    else:
        colors.append(colors.pop(0))
    time.sleep(0.25)
