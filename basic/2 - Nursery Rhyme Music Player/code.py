from adafruit_circuitplayground.express import cpx
import time

notes = ["C4", "D4", "E4", "F4", "G4", "A4"]
frequency = [262, 294, 330, 349, 392, 440]



while True:
    if cpx.button_a or cpx.button_b:
        for i in frequency:
            cpx.play_tone(i,0.4)
            time.sleep(0.1)
        while cpx.button_a or cpx.button_b:
            pass


