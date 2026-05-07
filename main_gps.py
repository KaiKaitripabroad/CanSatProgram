#
# BasicGPSライブラリ
#
#  GPSの解析に basic_gps.py が必要。
#
# Create 20230614
# Author Takuya Saito
#
from machine import Pin, UART
import time
from basic_gps import BasicGPS
import sys
from machine import RTC

#
# [Thonnyでのプログラム開発方法]
# 
# USB接続されている時は、main.pyが勝手に動かないようにしている。
# 下のif文がないと、USB接続時にThonnyのSTOPボタンが効かなくなるときがある
# また、すでにプログラムが停止中にSTOPボタンを押すと、無反応になるときがある
# その時はUSBを一度抜いて刺し直すと直るときがある
#
# 通常のプログラム開発では、プログラム実行ボタンで実行し、CTRL+Cでプログラムを停止させる、
# を繰り返して開発を行うと良い。
#
# Thonnyの実行→インタプリタ設定メニューのインタプリタタブで
# スクリプトを実行する前にインタープリターを再起動する、のチェックを外す
#
USB_POWER = Pin(24, Pin.IN)
if USB_POWER.value() == 1:
    pass
    #sys.exit()

# RTCオブジェクトを作る
rtc = RTC()

# GPSをUARTに接続
BasicGPS.connect_uart_to_gps( 0, 9600, Pin(0), Pin(1) )

# GPSライブラリのデバッグ用文字列(GPSから取得したNMEA文字列と解析結果)を表示する
# 通常使用時はFalseにして表示しない
BasicGPS.debug_print=False

# 2回分のデータをGPSから取り出す
# 1回目はうまく読めない時があるため、２回読んでいる
# これで、年月日、時分秒データはGPSから取り出せている
BasicGPS.get_gps_data()
valRtc = BasicGPS.get_gps_data()

if valRtc == 0:
    # GPSから正常にデータを解析できたら
    # GPS情報をRaspberry Pi Pico内臓RTCに日時時間を設定する
    BasicGPS.set_rtc_by_gps()
    
    # Raspberry Pi Picoの内臓RTC情報を表示
    #print( "Set Pico RTC =", rtc.datetime() )

#try:
while True:

    # GPSからデータを取得する
    # （取得するか、タイムアウトするまで戻ってこない）
    val = BasicGPS.get_gps_data()
    
    if val == 0:
        # 正常にGPSからデータを取得できたとき
        
        # GPSの年月日、時分秒を取得する（int型の値が取得される）
        year, month, day, hour, minute, second = BasicGPS.get_datetime()
        
        # GPSから取得した日付、時間を年は４桁、それ以外は２桁の文字列に変換する
        gpsDate = "Date:" + f"{year:04}" + "/" + f"{month:02}"  + "/" + f"{day:02}"
        gpsTime = "Time:" + f"{hour:02}" + ":" + f"{minute:02}" + ":" + f"{second:02}"
        
        # GPSの日付、時刻を表示する
        #print( gpsDate, gpsTime )
        
        # GPSから位置情報等を取得する
        latitude, longitude, altitude, fix, satellite, hdop  = BasicGPS.get_position()
        
        if fix == 0:
            # GPSが測位していないとき
            print( "No Fix!" )
        else:
            # GPSから取得した位置情報を表示する
            #print( "Fix=", fix )
            print( "Fix=, {}, Lat=, {} ,Lon=,{},".format(fix,latitude,longitude) )
            #print( "Lon=", longitude )
            #print( "Alt=", altitude )
            #print( "Sat=", satellite )
            #print( "HDOP=", hdop )
        
        # Raspberry Pi Picoの内臓RTC情報を表示
        #print("Pico RTC=", rtc.datetime())
        
    else:
        # GPSからデータを取得できなかったとき
        print( "get_gps_data() Error! val=", val )

    time.sleep_ms(100)
        
"""except KeyboardInterrupt:
    print( "KeyboardInterrupt!")
    sys.exit()

except Exception as e:
    print("An exception occurred: ", e)
    sys.exit()
"""

