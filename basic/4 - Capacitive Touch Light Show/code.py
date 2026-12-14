"""Task Overview:
Whenever user touches a capacitive touch pad:
    - The associated NeoPixel turns on or off, switching between its current state.
    - The associated NeoPixels are as follows:
        - A1 - 5, 6
        - A2 - 7, 8
        - A3 - 9
        - A4 - 0
        - A5 - 1, 2
        - A6 - 3
        - A7 - 4
"""


from adafruit_circuitplayground.express import cpx
cpx.pixels.brightness = 0.3

a1_state = False
a2_state = False
a3_state = False
a4_state = False
a5_state = False
a6_state = False
a7_state = False
#-----------------
a1_previous = False
a2_previous = False
a3_previous = False
a4_previous = False
a5_previous = False
a6_previous = False
a7_previous = False

while True:
    if cpx.touch_A1 and not a1_previous:
        a1_state = not a1_state
        if a1_state:
            cpx.pixels[5] = (255, 0, 0)
            cpx.pixels[6] = (255, 0, 0)
        else:
            cpx.pixels[5] = (0, 0, 0)
            cpx.pixels[6] = (0, 0, 0)
            a1_previous = cpx.touch_A1