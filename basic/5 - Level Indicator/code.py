from adafruit_circuitplayground.express import cpx
cpx.pixels.brightness = 0.3


while True:
    x, y, z = cpx.acceleration
    if -1 <= x <= 1 and -1 <= y <= 1:
        cpx.pixels.fill((0, 255, 0))
        cpx.stop_tone()
    else:
        cpx.pixels.fill((0, 0, 0))
        if x > 1:
            for i in range(5, 10):
                cpx.pixels[i] = (255, 0, 0)

        elif x < -1:
            for i in range(0, 5):
                cpx.pixels[i] = (255, 0, 0)
        if y > 1:
            for i in [0, 1, 2, 7, 8, 9]:
                cpx.pixels[i] = (255, 0, 0)

        elif y < -1:
            for i in range(2, 8):
                cpx.pixels[i] = (255, 0, 0)

        cpx.start_tone(440)

