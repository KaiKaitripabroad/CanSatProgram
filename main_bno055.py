#
# BNO055ライブラリの使い方プログラム
#
# Create: 2023/06/13
# Author: Takuya Saito
#
# このプログラムは、PotentiaでBNO055を、以下のURLのライブラリを使ってデータを取得する
# 使い方の説明用のプログラムである。
# https://github.com/micropython-IMU/micropython-bno055
#
# 上のURLのサンプルプログラムbno055_test.pyには
# Pico: hard I2C doesn't work without this patch
# https://github.com/micropython/micropython/issues/8167#issuecomment-1013696765
# と書いてあるが、2023/06/13現在のmicropythonでは問題なく動いているようである
#

from machine import Pin, I2C
import time
from bno055 import *


# Potentiaでは、picoのI2C0 Pin20のSDA, Pin21のSCLに接続するので
# 以下のようにして、BNO055用のI2Cオブジェクトを生成する
bno_i2c = I2C(0, sda=Pin(20), scl=Pin(21))  # EIO error almost immediately

# BNO055オブジェクトをbno_i2cで生成する
imu = BNO055( bno_i2c )

calibrated = False

while True:
    
    # 1秒待つ
    time.sleep_ms(1000)
    
    if not calibrated:
        calibrated = imu.calibrated()
        print('Calibration required: sys {} gyro {} accel {} mag {}'.format(*imu.cal_status()))
    
    # 温度を取得する
    temp = imu.temperature() 
    print('Temperature {}°C'.format( temp ))
    
    # 磁気を取得する
    magX, magY, magZ = imu.mag()
    print('Mag       x {:5.0f}    y {:5.0f}     z {:5.0f}'.format( magX, magY, magZ) )

    # ジャイロ値を取得する
    gyroX, gyroY, gyroZ = imu.gyro()
    print('Gyro      x {:5.0f}    y {:5.0f}     z {:5.0f}'.format( gyroX, gyroY, gyroZ ) )

    # 加速度を取得する
    accX, accY, accZ = imu.accel()
    print('Accel     x {:5.1f}    y {:5.1f}     z {:5.1f}'.format( accX, accY, accZ ))

    # 線形加速度を取得する(m/(s**2))
    linAccX, linAccY, linAccZ = imu.lin_acc()
    print('Lin acc.  x {:5.1f}    y {:5.1f}     z {:5.1f}'.format( linAccX, linAccY, linAccZ ) )
    
    # 重力加速度を取得する(m/(s**2))
    gravX, gravY, gravZ = imu.gravity()
    print('Gravity   x {:5.1f}    y {:5.1f}     z {:5.1f}'.format( gravX, gravY, gravZ ) )
    

    # 絶対方向（オイラーベクトル）を取得する(degrees)
    heading, roll, pitch = imu.euler()
    print('Heading     {:4.0f} roll {:4.0f} pitch {:4.0f}'.format( heading, roll, pitch ) )
    
    # クオータニオンを取得する
    qW, qX, qY, qZ = imu.quaternion()
    print("Quaternion w {:4.4f}    x {:4.4f}    y {:4.4f}    z {:4.4f}".format( qW, qX, qY, qZ ))
    

