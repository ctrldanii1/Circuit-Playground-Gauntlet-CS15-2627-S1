from adafruit_circuitplayground.express import cpx
import time

notes = ["E4", "D4", "C4", "D4", "E4", "E4", "E4", "D4", "D4", "D4", "E4", "G4", "G4", "E4", "D4", "C4", "D4", "E4", "E4", "E4", "E4", "D4", "D4", "E4", "D4", "C4"]
frequency = [330, 294, 262, 294, 330, 330, 330,294, 294, 294, 330, 392, 392,330, 294, 262, 294, 330, 330, 330, 330,294, 294, 330, 294, 262]
duration = [0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.7, 0.35, 0.35, 0.7, 0.35, 0.35, 0.7, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.7, 0.35, 0.35, 0.35, 0.35, 0.7]



while True:
    if cpx.button_a or cpx.button_b:
        for i in range(len(frequency)):
            cpx.play_tone(frequency[i], duration[i])
            time.sleep(0.1)



