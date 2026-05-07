"""
File: pot_bme280.py

Require: bme280.py

Potentia用のBME280を簡単に使えるようにするためのクラス

description:
このクラスを使うにはは、micropython-bme280クラスを使うため、以下の方法でBME280クラスを
インストールする必要がある。

[BME280のライブラリをインストールする]
   
   1.ThonnyのTools->Manage Packages...を選ぶ
   
   2.bme280を検索に入れて[Search on PyPI]を押す
   
   3.micropython-bme280をクリックし、インストールをクリックする
     （ここではVersion 2.1.3で動作をチェックしている）
   
   以上でmicropython-bme280ライブラリがインストールされる。

Create: 2023/06/26
Author: Takuya Saito

"""
from machine import I2C
from bme280 import BME280
import time

class PotBME280 (BME280):
    
    # BME280と接続するi2cオブジェクト
    bmeI2C = None
    
    # BME280オブジェクト
    bme = None
    
    # 基準高度の気圧
    p0 = 1000.0
    
    # 初期化
    @classmethod
    def initialize( cls, i2cNum, sdaPin, sclPin ):
        
        # BME280と接続するi2cオブジェクトを生成する
        cls.bmeI2c = I2C( i2cNum, sda=sdaPin, scl=sclPin )
        
        # BME280オブジェクトを生成する
        cls.bme = BME280( i2c = cls.bmeI2c )
        
        # 基準高度の気圧
        cls.p0 = 1000.0
    
    
    #
    # bme280からデータを取り出す関数
    #
    # returns:
    #   temperature, pressure, humidity
    #
    @classmethod
    def get_values( cls ):
        
        # BME280から各種データを文字列で取り出す
        temp, press, hum = cls.bme.values
        
        # BME280から取得した気圧などの文字列をfloat型の値に変換する
        temperature = float( temp [:-1] )
        pressure    = float( press[:-3] )
        humidity    = float( hum  [:-1] )
        
        return temperature, pressure, humidity


#
    # bme280からデータを取り出す（高度付き）
    #
    # returns:
    #   temperature, pressure, humidity, altitude
    #
    @classmethod
    def get_values_with_alt( cls ):
        
        # BME280から各種データを文字列で取り出す
        temp, press, hum = cls.get_values()
        
        # 基準気圧から現在の気圧での高度を求める
        altitude = cls.press_to_height( p=press, p0=cls.p0, temp=temp )
        
        return temp, press, hum, altitude
    
            
    #
    # 気圧と温度から高度を計算する
    #
    # Parameters:
    #   p  現在の気圧
    #   p0 気圧の基準値（通常は高度0の気圧）
    #   temp 温度（度）
    #
    # return
    #   基準値からの高度(m)
    #
    @classmethod
    def press_to_height( cls, p, p0, temp ):
        
        height = ( (pow( (p0/p), 1.0/5.257 ) - 1.0) * (temp + 273.15) ) / 0.0065
        
        return height
    
    #
    # 基準気圧を測定する
    #
    # description:
    #   100msごとに10回気圧を測定して、平均気圧を返す
    #   測定に約1秒かかる
    #
    @classmethod
    def measure_ref_press( cls ):
        
        print( "Measureing reference pressure" )
        
        p0 = 0.0
        for i in range(0,10):
            
            temp, press, hum = cls.get_values()
            print( "Temp=", temp, ", Press=", press,", Humidity=", hum )
            
            p0 = p0 + press
            
            time.sleep_ms(100)

        # 平均の気圧を求める
        p0 = p0 / 10.0
        print( "p0=", p0 )
        
        cls.p0 = p0
        
        return p0


#
# このライブラリの使用例用main関数
#

#from pot_bme280 import PotBME280
from machine import Pin
import time

def main():
    # BME280を接続したRaspberry Pi picoのI2C接続に合わせて初期化する
    PotBME280.initialize( i2cNum=0, sdaPin=Pin(20), sclPin=Pin(21) )


    # 現在高度での基準となる気圧を求める
    # ローバを地上に置いて、プログラム起動時に最初に1回だけやる
    # 実行に約1秒かかる
    PotBME280.measure_ref_press()


    # １秒に１回BME280からデータを取り出し表示する
    while True:

        # bme280からデータを取り出す。
        # 温度、気圧、湿度、高度
        temp, press, hum, altitude = PotBME280.get_values_with_alt()
        
        # 温度、気圧、湿度、高度を表示する
        print( "Temp=", temp, ", Press=", press,", Humidity=", hum, ", Altitude=", altitude )
        
        # ちょっと待つ
        time.sleep_ms(1000)


# メイン関数を実行する
if __name__ == "__main__":
    main()

