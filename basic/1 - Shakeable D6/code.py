from adafruit_circuitplayground.express import cpx
import random
import time
cpx.pixels.brightness = 0.5


while True:
    if cpx.shake():
        print("Shake")
        roll = random.randint(1,6)
        cpx.pixels.fill((0,0,0))
        for i in range(roll):
            cpx.pixels[i] = (250,0,0)
        time.sleep(0.5)