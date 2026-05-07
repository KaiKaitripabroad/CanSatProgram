"""
Filename: h3lis331dl.py

H3LIS331DL Library for Raspberry Pi Pico

Version 1.0.0


Environment: Raspberry Pi Pico MicroPython

Create: 20230610
Author: Takuya Saito

Description:
  Raspberry Pi PicoでI2C接続されたH3LIS331DLから加速度データを取得する。


[Usage]

#
# H3LIS331DLのデータ取得プログラム例
#
# Create: 20230610
# Author: Takuya Saito
#
from h3lis331dl import H3LIS331DL # 使用するにはこのimportが必要
import time
from machine import Pin

   
# H3LIS331DLライブラリの初期化をする。
# H3LIS331DLのI2Cには、I2C 0, SDAはPin(20)に、SCLはPin(21)に接続する。
# データレートを100Hz
# 加速度測定レンジを±200Gに設定する
# 最初にこの初期化をする必要がある。
H3LIS331DL.initialize( 0, Pin(20), Pin(21) )

# データレートを100Hzに設定する
H3LIS331DL.setDataRate(1)

# 加速度測定レンジを±200Gに設定する
H3LIS331DL.setFullScale( 200 )


while True:
    
    # lis331インスタンスから３軸の加速度データを取得する
    gx, gy, gz = H3LIS331DL.readAxis()
    
    # 表示する
    print( "GX=", gx, ", GY=", gy, ", GZ=", gz )
    
    # ちょっと待つ
    time.sleep_ms(200)


"""

from machine import I2C

class H3LIS331DL:
    
    """
    クラス変数              
    """
    # H3LIS331DLのI2Cアドレス
    LIS_ADDR = 0x19
    
    G_SENSITIVITY = 0.049
    
    # I2Cに接続
    i2c = None
    

    #
    # H3LIS331DLを初期化する
    #
    # Output Data Rate = 100Hz
    # Full Scale = ±200g
    #
    #    引数:
    #   i2cNum: LISを接続したRaspberry Pi PicoのI2C番号 0 or 1を指定する
    #   sdaPin: LISを接続したRaspberry Pi PicoのSDAのPinを指定する
    #   sclPin: LISを接続したRaspberry Pi PicoのSCLのPinを指定する
    #   
    #   使用例：
    #      このオブジェクト使用時には、最初に以下のようにして初期化する必要がある
    #   
    #      H3lis331dl.initialize( i2cNum=0, sdaPin=Pin(16), sclPin=Pin(17) )
    #
    @classmethod
    def initialize( cls, i2cNum, sdaPin, sclPin ):

        # H3LIS331DLのI2Cアドレス
        cls.LIS_ADDR = 0x19
        
        cls.G_SENSITIVITY = 0.049
        
        # I2Cに接続する
        cls.i2c = I2C( i2cNum, sda=sdaPin, scl=sclPin, freq=400000 )
        
        # Set Power Mode to Normal mode
        cls.setPowerMode(1)
        
        # Set Data Rate 100Hz
        cls.setDataRate(1)
        
        # Enable all axis
        cls.setAllAxisEnable()
        
        # フルスケールを設定する
        cls.setFullScale( 200 )
        
        # その他レジスタの初期設定を行う
        for i in range(0x21, 0x25):
            cls.writeByteToLis( i, 0 )
        
        for i in range(0x30, 0x37):
            cls.writeByteToLis( i, 0 )
    
    
    #
    # Set Power Mode
    #
    # pm: Power mode
    #  0:Power-down  / Output data rate = --
    #  1:Normal mode / Output data rate = ODR
    #  2:Low-power   / Output data rate = 0.5
    #  3:Low-power   / Output data rate = 1
    #  4:Low-power   / Output data rate = 2
    #  5:Low-power   / Output data rate = 5
    #  6:Low-power   / Output data rate = 10
    #
    @classmethod
    def setPowerMode( cls, pm ):
        data = cls.readByteFromLis( 0x20 )
        data &= 0b00011111
        data |= pm << 5
        cls.writeByteToLis( 0x20, data )
    
    
    #
    # Set Data Rate
    #
    # dr:
    #    Output data rate[Hz} ODR / Low-pass filter cutoff frequency [Hz]
    #  0:            50           /            37
    #  1:           100           /            74
    #  2:           400           /           292
    #  3:          1000           /           780
    #
    @classmethod
    def setDataRate( cls, dr ):
        data = cls.readByteFromLis( 0x20 )
        data &= 0b11100111
        data |= dr << 3
        cls.writeByteToLis( 0x20, data )
    
    
    #
    # Set All Axis Enable
    #
    # Enable X, Y, and Z axis
    #
    @classmethod
    def setAllAxisEnable( cls ):
        data = cls.readByteFromLis( 0x20 )
        data |= 0b00000111
        cls.writeByteToLis( 0x20, data )
    
    
    #
    # フルスケールを設定する
    #
    # fullScale:
    #  100:±100g / 200:±200g / 400:±400g
    #
    @classmethod
    def setFullScale( cls, fullScale ):
        data = cls.readByteFromLis( 0x23 )
        
        if fullScale == 100:
            data = data & 0xCF
            cls.G_SENSITIVITY = 0.049
            
        elif fullScale == 200:
            data = data & 0xCF
            data |= 0b10000
            cls.G_SENSITIVITY = 0.098
            
        elif fullScale == 400:
            data = data & 0xCF
            data |= 0b110000
            cls.G_SENSITIVITY = 0.195
        
        cls.writeByteToLis( 0x23, data )
    
    
    #
    # Read 1 byte from LIS
    #
    # reg_addr:
    #   LIS register address
    #
    @classmethod
    def readByteFromLis( cls, reg_addr ):
        data = cls.i2c.readfrom_mem( cls.LIS_ADDR, reg_addr, 1 )
        data = int.from_bytes( data, 'little' )
        return data
    
    
    #
    # Write 1 byte from LIS
    #
    # reg_addr:
    #   LIS register address
    #
    # write_data:
    #   write data (1byte)
    #
    @classmethod
    def writeByteToLis( cls, reg_addr, write_data ):
        data_bytes = write_data.to_bytes(1, 'little')
        cls.i2c.writeto_mem( cls.LIS_ADDR, reg_addr, data_bytes )
    
    
    #
    # 加速度を読み出す
    #
    # return:
    #  (x, y, z)の加速度を返す
    #
    @classmethod
    def readAxis( cls ):
        
        # H3LIS331DLから加速度値を読み出す
        dataX1 = cls.i2c.readfrom_mem( cls.LIS_ADDR, 0x28, 1 )
        dataX2 = cls.i2c.readfrom_mem( cls.LIS_ADDR, 0x29, 1 )
        dataY1 = cls.i2c.readfrom_mem( cls.LIS_ADDR, 0x2A, 1 )
        dataY2 = cls.i2c.readfrom_mem( cls.LIS_ADDR, 0x2B, 1 )
        dataZ1 = cls.i2c.readfrom_mem( cls.LIS_ADDR, 0x2C, 1 )
        dataZ2 = cls.i2c.readfrom_mem( cls.LIS_ADDR, 0x2D, 1 )
        
        # バイト型変数を結合します
        # lsb + msb
        dataX = dataX1 + dataX2
        dataY = dataY1 + dataY2
        dataZ = dataZ1 + dataZ2
        #print(type(x1), type(y1), type(z1))
        
        # 結合したバイト型変数を符号付き整数に変換します
        # MicroPythonでは、キーワード引数を使用せず、位置引数として渡す必要があります
        x1 = int.from_bytes( dataX, 'little' )
        y1 = int.from_bytes( dataY, 'little' )
        z1 = int.from_bytes( dataZ, 'little' )
        
        # 符号を考慮して補正する
        if x1 >= 2**(8*len(dataX)-1):
            x1 -= 2**(8*len(dataX))
        
        if y1 >= 2**(8*len(dataY)-1):
            y1 -= 2**(8*len(dataY))
            
        if z1 >= 2**(8*len(dataZ)-1):
            z1 -= 2**(8*len(dataZ))
        
        x1 = x1 /16
        y1 = y1 /16
        z1 = z1 /16
        
        x = x1 * cls.G_SENSITIVITY
        y = y1 * cls.G_SENSITIVITY
        z = z1 * cls.G_SENSITIVITY
        
        return (x, y, z)

#
# 使用例テスト用main()関数
#
import time
from machine import Pin

def main():
    #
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
        
        # 表示する
        print( "GX=", gx, ", GY=", gy, ", GZ=", gz )
        
        # ちょっと待つ
        time.sleep_ms(200)


# メイン関数を実行する
if __name__ == "__main__":
    main()
