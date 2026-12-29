# Scroll a longer message across a 64x64 RGB LED matrix.

# CircuitPython board and display modules.
import time
import board
import displayio
import framebufferio
import rgbmatrix
import terminalio

# The Label class is used to draw text in a display group.
from adafruit_display_text.label import Label


# HARDWARE BOILERPLATE
# Configure the RGB LED matrix connected to the Matrix Portal M4.
matrix = rgbmatrix.RGBMatrix(
    width=64,
    height=64,
    bit_depth=1,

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
# Add a text label to the display's root group.
main_group = displayio.Group()
display.root_group = main_group


# MESSAGE CONTENT
# FILLER: Replace this text with another message if desired.
message = "KIDS CREW WORK SITE. ADULTS KEEP OUT."

label = Label(
    terminalio.FONT,
    text=message,
    color=0xFF69B4,  # FILLER: hot pink; try 0xFF1493 or 0xFFFFFF
)

# Start with the text just outside the right edge, so it enters smoothly.
label.x = display.width

# A small built-in font is typically around 8 pixels tall. Position it near
# the vertical center, while allowing for the font's baseline behavior.
label.y = 28

main_group.append(label)


# SCROLL SETTINGS
# FILLER: Lower these values for slower scrolling, or raise them for faster scrolling.
scroll_step = -1
scroll_delay = 0.02


# Keep moving the label left until its complete width has passed off-screen.
while True:
    label.x += scroll_step

    # When the right edge of the label has passed the left edge of the panel,
    # reset it to the right edge for another pass.
    if label.x + label.width < 0:
        label.x = display.width

    time.sleep(scroll_delay)
