from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.3
count = 0

while True:
    if cpx.button_a:
        count += 1
        time.sleep(0.2)
    if cpx.button_b and count > 0:
        count -= 1
        time.sleep(0.2)
    ones = count % 10
    tens = (count // 10) % 10
    hundreds = (count // 100) % 10
    cpx.pixels.fill((0, 0, 0))

    if ones > 0:
        cpx.pixels[0] = (255, 255, 0)
    if tens > 0:
        cpx.pixels[1] = (255, 0, 0)
    if hundreds > 0:
        cpx.pixels[2] = (0, 0, 255)
    if ones > 0 and tens > 0 and hundreds > 0:
        cpx.pixels[0] = (255, 255, 255)
