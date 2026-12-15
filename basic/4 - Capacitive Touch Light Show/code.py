
from adafruit_circuitplayground.express import cpx

cpx.pixels.brightness = 0.3

a1_state = False
a2_state = False
a3_state = False
a4_state = False
a5_state = False
a6_state = False
a7_state = False
#---------------------
a1_previous = False
a2_previous = False
a3_previous = False
a4_previous = False
a5_previous = False
a6_previous = False
a7_previous = False

while True:

    # A1 - Pixels 5 and 6
    if cpx.touch_A1 and not a1_previous:
        a1_state = not a1_state
        if a1_state:
            cpx.pixels[5] = (255, 0, 0)
            cpx.pixels[6] = (255, 0, 0)
        else:
            cpx.pixels[5] = (0, 0, 0)
            cpx.pixels[6] = (0, 0, 0)

    a1_previous = cpx.touch_A1

    # A2 - Pixels 7 and 8
    if cpx.touch_A2 and not a2_previous:
        a2_state = not a2_state
        if a2_state:
            cpx.pixels[7] = (255, 0, 0)
            cpx.pixels[8] = (255, 0, 0)
        else:
            cpx.pixels[7] = (0, 0, 0)
            cpx.pixels[8] = (0, 0, 0)

    a2_previous = cpx.touch_A2

    # A3 - Pixel 9
    if cpx.touch_A3 and not a3_previous:
        a3_state = not a3_state
        if a3_state:
            cpx.pixels[9] = (255, 0, 0)
        else:
            cpx.pixels[9] = (0, 0, 0)

    a3_previous = cpx.touch_A3

    # A4 - Pixel 0
    if cpx.touch_A4 and not a4_previous:
        a4_state = not a4_state
        if a4_state:
            cpx.pixels[0] = (255, 0, 0)
        else:
            cpx.pixels[0] = (0, 0, 0)

    a4_previous = cpx.touch_A4

    # A5 - Pixels 1 and 2
    if cpx.touch_A5 and not a5_previous:
        a5_state = not a5_state
        if a5_state:
            cpx.pixels[1] = (255, 0, 0)
            cpx.pixels[2] = (255, 0, 0)
        else:
            cpx.pixels[1] = (0, 0, 0)
            cpx.pixels[2] = (0, 0, 0)

    a5_previous = cpx.touch_A5

    # A6 - Pixel 3
    if cpx.touch_A6 and not a6_previous:
        a6_state = not a6_state
        if a6_state:
            cpx.pixels[3] = (255, 0, 0)
        else:
            cpx.pixels[3] = (0, 0, 0)

    a6_previous = cpx.touch_A6

    # A7 - Pixel 4
    if cpx.touch_A7 and not a7_previous:
        a7_state = not a7_state
        if a7_state:
            cpx.pixels[4] = (255, 0, 0)
        else:
            cpx.pixels[4] = (0, 0, 0)

    a7_previous = cpx.touch_A7
