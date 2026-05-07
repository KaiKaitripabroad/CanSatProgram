"""
Require:
 bme280.py     # BME280のライブラリ
 pot_bme280.py # Potentia用のBME280ライブラリ


BME280の使い方を示すプログラム

[description]
秋月電子のAE-BME280をセンサとして使用する


[BME280のライブラリをインストールする]
   
   1.ThonnyのTools->Manage Packages...を選ぶ
   
   2.bme280を検索に入れて[Search on PyPI]を押す
   
   3.micropython-bme280をクリックし、インストールをクリックする
     （ここではVersion 2.1.3で動作をチェックしている）
   
   以上でmicropython-bme280ライブラリがインストールされる。

[上でインストールしたBME280を使うpotentia用ライブラリPotentiaBme280をRaspberry Pi Picoに保存する]

 PotBME280クラスは、BME280クラスを簡単に使えるようにするためのクラスである。

以下、PotBME280クラスの使い方のプログラム例を示す。

AE-BME280をJ3をショートしI2Cモードに設定し、
AE-BME280のSDIをPin(20)のSDAに接続し、SCKをPin(21)のSCLに接続する。

BME280のI2Cアドレスは0x76である。

Create: 2023/06/11
Author: Takuya Saito

"""
from pot_bme280 import PotBME280
from machine import Pin
import time

# BME280を接続したRaspberry Pi picoのI2C接続に合わせて初期化する
PotBME280.initialize( i2cNum=0, sdaPin=Pin(20), sclPin=Pin(21) )


# 現在高度での基準となる気圧を求める
# ローバを地上に置いて、プログラム起動時に最初に1回だけやる
# 実行に約1秒かかる
time.sleep_ms(1000)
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


