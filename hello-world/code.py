import board
import displayio
import framebufferio
import rgbmatrix
import terminalio
from adafruit_display_text.label import Label

matrix = rgbmatrix.RGBMatrix(
    width=64, height=64, bit_depth=2,
    rgb_pins=[board.MTX_R1, board.MTX_G1, board.MTX_B1, 
              board.MTX_R2, board.MTX_G2, board.MTX_B2],
    addr_pins=[board.MTX_ADDRA, board.MTX_ADDRB, board.MTX_ADDRC, 
               board.MTX_ADDRD, board.MTX_ADDRE],
    clock_pin=board.MTX_CLK, latch_pin=board.MTX_LAT, 
    output_enable_pin=board.MTX_OE
)

display = framebufferio.FramebufferDisplay(matrix)

main_group = displayio.Group()
display.root_group = main_group

label = Label(terminalio.FONT, text="Hello!", color=0xFF0000)
label.x = 2
label.y = 16
main_group.append(label)

bottom_label = Label(terminalio.FONT, text="World!", color=0x00FF00)
bottom_label.x = 2
bottom_label.y = 32
main_group.append(bottom_label)

while True:
    pass