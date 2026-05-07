#
# IM920ライブラリの使い方
#
# Create 2023/06/22
# Author Takuya Saito
#
from machine import Pin, UART
import time
from im920 import IM920
from param      import Param

# IM920をUARTに接続
IM920.connect( uartNum=1, baudrate=19200, txPin=Pin(8), rxPin=Pin(9), busyPin=7 )
IM920.set_ch( Param.IM920_CH )
i = 0
while True:
    IM920.send( "Data from Noah's Ark " + str(i) )
    print( i )
    i = i + 1
    time.sleep_ms(1000)

