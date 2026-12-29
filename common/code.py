# Common Matrix Portal setup and text display template.
# This file is a copy of hello-world/code.py with extra comments so the
# hardware-specific and user-customizable parts are easier to distinguish.

# CircuitPython board and display modules.
import board
import displayio
import framebufferio
import rgbmatrix
import terminalio

# The Label class is used to draw text in a display group.
from adafruit_display_text.label import Label


# HARDWARE BOILERPLATE
# --------------------
# Configure the RGB LED matrix connected to the Matrix Portal M4.
# For a standard 64x64 Matrix Portal setup, this section usually stays as-is.
matrix = rgbmatrix.RGBMatrix(
    # Change these dimensions if the connected physical panel has a different size.
    width=64,
    height=64,

    # 1-bit color is simple on/off RGB output. Higher values can provide more
    # intensity levels, but require more memory and processing time.
    bit_depth=1,

    # Standard Matrix Portal pin mapping for the upper and lower RGB row signals.
    rgb_pins=[
        board.MTX_R1, board.MTX_G1, board.MTX_B1,
        board.MTX_R2, board.MTX_G2, board.MTX_B2,
    ],

    # Standard address pins used to select the panel rows.
    addr_pins=[
        board.MTX_ADDRA,
        board.MTX_ADDRB,
        board.MTX_ADDRC,
        board.MTX_ADDRD,
        board.MTX_ADDRE,
    ],

    # Standard Matrix Portal timing and control pins.
    clock_pin=board.MTX_CLK,
    latch_pin=board.MTX_LAT,
    output_enable_pin=board.MTX_OE,
)

# Wrap the raw RGB matrix in a CircuitPython display object.
display = framebufferio.FramebufferDisplay(matrix)


# DISPLAY BOILERPLATE
# -------------------
# A display group acts as a container for graphics objects such as text labels,
# shapes, and images. display.root_group determines what is shown on-screen.
main_group = displayio.Group()
display.root_group = main_group


# CONTENT / FILLER
# ----------------
# This label is example content. Replace the text and color to customize the
# message. Hex colors are written as 0xRRGGBB.
label = Label(
    terminalio.FONT,
    text="Hello!",       # FILLER: replace with the desired message
    color=0xFF0000,      # FILLER: red; try 0x00FF00 or 0xFFFFFF
)

# Position is measured in pixels from the top-left corner of the matrix.
label.x = 2              # FILLER: horizontal position
label.y = 16             # FILLER: vertical position

# Add the label to the group so it is included in the rendered display.
main_group.append(label)


# KEEP-ALIVE LOOP
# ---------------
# CircuitPython should generally keep a main loop running while the program
# needs to remain active. The pass statement does no work, so this loop also
# intentionally keeps the example's static display alive.
while True:
    pass
