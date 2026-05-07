from machine import Pin, UART
import time
import sys
from machine import RTC
from param import Param
from rover_calc import RoverCalc
import math
from motor import Motor



USB_POWER = Pin(24, Pin.IN)
if USB_POWER.value() == 1:
    pass
    #sys.exit()

# モーターオブジェクトを作る
Motor.init_motor( reverse=True, L1Pin=Pin(16), L2Pin=Pin(18), R1Pin=Pin(17), R2Pin=Pin(19) )
# モータを止める
Motor.direct_motor_drive( angle=0.0, speed=0 )



try:
    while True:
        Motor.direct_motor_drive( angle=0, speed=80 )
        time.sleep(5)
        Motor.direct_motor_drive( angle=0, speed=00 )
        

 
 
except KeyboardInterrupt:
    print( "KeyboardInterrupt!")
    sys.exit()

except Exception as e:
    print("An exception occurred: ", e)
    sys.exit()
 
        



       
