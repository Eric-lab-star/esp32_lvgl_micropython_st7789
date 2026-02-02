import lcd_bus
from micropython import const
import machine

_WIDTH  = const(240)
_HEIGHT = const(320)
_BL = const(15)
_SCK  = const(18)
_MOSI = const(23)
_MISO = const(19)
_CS  = const(5)
_DC  = const(2)
_RST = const(4)
_HOST = const(1)
_LCD_FREQ = const(40_000_000)


spi_bus = machine.SPI.Bus(
    host=_HOST,
    mosi=_MOSI,
    miso=_MISO,
    sck=_SCK
)

display_bus = lcd_bus.SPIBus(
    spi_bus=spi_bus,
    freq=_LCD_FREQ,
    dc=_DC,
    cs=_CS,
)

import lvgl as lv
import st7789
import task_handler

lv.init()

display = st7789.ST7789(
    data_bus=display_bus,
    display_width=_WIDTH,
    display_height=_HEIGHT,
    reset_pin=_RST,
    reset_state=st7789.STATE_LOW,   # 필요하면 사용 (모듈에 따라 다름)
    backlight_pin=_BL,               # BL을 GPIO15로 제어할 때
    color_space=lv.COLOR_FORMAT.RGB565,
    color_byte_order=st7789.BYTE_ORDER_RGB,  # 색이 이상하면 BGR로 바꿔봐
    rgb565_byte_swap=True,           # 색/바이트가 어긋나면 False도 시도
)

display.set_power(True)
display.init()
display.set_backlight(100)

th = task_handler.TaskHandler()

scr = lv.screen_active()
scr.set_style_bg_color(lv.color_hex(0x000000), 0)

label = lv.label(scr)
label.set_text("HELLO WORLD!")
label.center()
