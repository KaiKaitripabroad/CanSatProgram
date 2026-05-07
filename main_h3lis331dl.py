#
# H3LIS331DLのデータ取得プログラム例
#
# Create: 20230610
# Author: Takuya Saito
#
from h3lis331dl import H3LIS331DL # 使用するにはこのimportが必要
import time
from machine import Pin

   
# h3lis331dlライブラリのインスタンスを生成する
# H3LIS331DLのI2Cには、I2C 0, SDAはPin(20)に、SCLはPin(21)に接続する。
# データレートを100Hz
# 加速度測定レンジを±200Gに設定する
H3LIS331DL.initialize( i2cNum=0, sdaPin=Pin(20), sclPin=Pin(21) )

# データレートを100Hzに設定する
H3LIS331DL.setDataRate(1)

# 加速度測定レンジを±200Gに設定する
H3LIS331DL.setFullScale( 200 )

while True:
    
    # lis331インスタンスから３軸の加速度データを取得する
    gx, gy, gz = H3LIS331DL.readAxis()
    
    gx = gx - (-1.45)
    gy = gy - (-1.5)
    gz = gz - 2.1
    
    # 表示する
    print( "GX=", gx, ", GY=", gy, ", GZ=", gz )
    
    # ちょっと待つ
    time.sleep_ms(200)

