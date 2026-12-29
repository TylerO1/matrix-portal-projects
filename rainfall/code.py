# Matrix-style green rainfall for a 64x64 RGB LED matrix.

import random
import time

import board
import displayio
import framebufferio
import rgbmatrix


# If code.py is re-run manually in the REPL, release displays created by
# the previous run so the RGB matrix bus can be initialized again.
displayio.release_displays()


# HARDWARE BOILERPLATE
# Configure the RGB LED matrix connected to the Matrix Portal M4.
matrix = rgbmatrix.RGBMatrix(
    width=64,
    height=64,
    bit_depth=4,

    rgb_pins=[
        board.MTX_R1, board.MTX_G1, board.MTX_B1,
        board.MTX_R2, board.MTX_G2, board.MTX_B2,
    ],

    addr_pins=[
        board.MTX_ADDRA,
        board.MTX_ADDRB,
        board.MTX_ADDRC,
        board.MTX_ADDRD,
        board.MTX_ADDRE,
    ],

    clock_pin=board.MTX_CLK,
    latch_pin=board.MTX_LAT,
    output_enable_pin=board.MTX_OE,
)

# Wrap the RGB matrix in a CircuitPython display object.
display = framebufferio.FramebufferDisplay(matrix)


# DISPLAY BOILERPLATE
# Pixel index 0 is black, and indices 1-3 are progressively brighter green.
palette = displayio.Palette(4)
palette[0] = 0x000000
palette[1] = 0x002B00
palette[2] = 0x008000
palette[3] = 0x00FF66

pixels = displayio.Bitmap(display.width, display.height, len(palette))
tile = displayio.TileGrid(pixels, pixel_shader=palette)

main_group = displayio.Group()
main_group.append(tile)
display.root_group = main_group


# RAIN SETTINGS
# FILLER: Change these values to adjust the rain density and speed.
spawn_chance = 0.14       # Chance per column per frame that a new drop begins
min_drop_length = 4
max_drop_length = 18
frame_delay = 0.05        # Seconds between animation frames

# One active head position and trail length for each column.
heads = [-1] * display.width
lengths = [0] * display.width


# STARTUP TIMER
# FILLER: Give the serial terminal time to connect before initializing the
# matrix. Set this to 0 for a normal immediate startup.
startup_delay = 10
print("Rainfall starts in", startup_delay, "seconds", flush=True)
time.sleep(startup_delay)

while True:
    # Fade old light and leave a dim trail behind moving drops.
    for y in range(display.height):
        for x in range(display.width):
            value = pixels[x, y]
            if value > 0:
                pixels[x, y] = value - 1

    # Update each falling column independently.
    for x in range(display.width):
        # Start a new drop when this column is inactive.
        if heads[x] < 0:
            if random.random() < spawn_chance:
                heads[x] = -random.randint(1, 5)
                lengths[x] = random.randint(min_drop_length, max_drop_length)

        elif heads[x] >= display.height:
            # The drop has passed the bottom; make this column inactive.
            heads[x] = -1

        else:
            # Draw a bright head and a dimmer green trail.
            head_y = heads[x]

            if 0 <= head_y < display.height:
                pixels[x, head_y] = 3

            for trail in range(1, lengths[x]):
                trail_y = head_y - trail
                if 0 <= trail_y < display.height:
                    if trail < lengths[x] // 3:
                        pixels[x, trail_y] = 2
                    else:
                        pixels[x, trail_y] = 1

            heads[x] += 1

    time.sleep(frame_delay)
