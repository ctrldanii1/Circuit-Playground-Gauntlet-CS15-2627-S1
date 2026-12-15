"""Task Overview:
Create a reaction game that can be played with 2 players. One player will be "Red" and the other "Blue". Red will have the Button A and Blue will have Button B. When the NeoPixels all turn white, the player who presses their button first wins. If a player presses early, they lose. The events in the game should carry out as below:
    - At the start of the game, NeoPixels 0-4 will be red and NeoPixels 5-9 should be blue.
    - The game should wait for a random number of seconds and then turn the NeoPixels all white (do not use sleep as it will not catch if someone pressed early)
    - If someone pressed early, they lose and their opponent wins.
    - If nobody pressed early, the person who pressed first after the lights turned white wins.
    - Display the color of the winner on all the NeoPixels
    - Include a sound when showing the winner.
"""


from adafruit_circuitplayground.express import cpx
import random
import time
cpx.pixels.brightness = 0.3

while True:

    # Starting colors
    for i in range(5):
        cpx.pixels[i] = (255, 0, 0)
    for i in range(5, 10):
        cpx.pixels[i] = (0, 0, 255)
    # Random waiting time
    wait_time = random.randint(2, 6)
    start = time.monotonic()
    winner = ""
    # Check for early presses
    while time.monotonic() - start < wait_time:
        if cpx.button_a:
            winner = "Blue"
            break
        elif cpx.button_b:
            winner = "Red"
            break

    # If nobody pressed early
    if winner == "":
        cpx.pixels.fill((255, 255, 255))

        while True:
            if cpx.button_a:
                winner = "Red"
                break

            elif cpx.button_b:
                winner = "Blue"
                break

    # Show winner
    if winner == "Red":
        cpx.pixels.fill((255, 0, 0))
    else:
        cpx.pixels.fill((0, 0, 255))

    # Winner sound
    cpx.play_tone(440, 0.5)

    time.sleep(2)
