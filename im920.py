"""
 File: IM920.py
 
 Environment: Raspberry Pi Pico MicroPython
 
 Description:
   IM920で文字列を送信するクラス
   
   クラス変数、クラスメソッドのみ使用のためインスタンスを生成しなくてよい

 Create 20230520
 Author Takuya Saito

"""
from machine import Pin, UART
from param      import Param
import utime

class IM920:
    
    """
    クラス変数
    
    """
    # IM920が接続されるUARTオブジェクトのインスタンス
    _im920_uart = None
    
    _im920_busy = None
    
    message_counter = 0 # IM920の出力メッセージ用カウンタ
    
        
    @classmethod
    def connect( cls, uartNum, baudrate, txPin, rxPin, busyPin ):
        """
        UARTをIM920に接続する
        
        Parameters:
         uartNum:  IM920に接続するRaspberry Pi PicoのUARTが0か1かを指定する。
         baudRate: IM920との通信速度を指定する。通常は19200bpsである。
         txPin:    IM920に接続するRaspberry Pi PicoのUARTのTX端子のGPの番号を、Pin(番号）で指定する。ex.Pin(0)
         rxPin:    IM920に接続するRaspberry Pi PicoのUARTのRX端子のGPの番号を、Pin(番号）で指定する。ex.Pin(1)
         busyPin:  IM920のBUSYに接続するRaspberry Pi Picoの端子をPin(番号)で指定する。ex.Pin(7)
        """
        cls._im920_uart = UART( uartNum, baudrate, timeout=700, tx=txPin, rx=rxPin )
        
        # IM920 BUSYピンに接続されているRaspberry Pi Picoの端子を入力に設定
        cls._im920_busy = Pin( busyPin, Pin.IN )
    
    @classmethod
    def wait_busy( cls ):
        """
        IM920のBUSYピンが0になるまでブロックする
        
        最大で300ms待つ。
        200ms以内にbusyが0なら0を返す
        200msを超えてもbusyが1のままなら-1を返す
        """
        # 測定開始時刻を取得
        start_time = utime.ticks_ms()

        while True:
            if cls._im920_busy.value() == 0:
                return 0;
            
            # 測定終了時刻を取得
            end_time = utime.ticks_ms()

            # 測定開始時刻と測定終了時刻の差を計算
            elapsed_time = utime.ticks_diff(end_time, start_time)
            
            if elapsed_time > 300:
                # 200msを超えたとき
                return -1;
            
            # 200us待つ
            utime.sleep_us(200)
            
    @classmethod
    def send_command( cls, command ):
        """
        コマンド（文字列）を送信する
        """
        busy = cls.wait_busy() # Busy Pinが0になるのを待つ
        
        if busy==0:
            command = command + "\r\n"
            cls._im920_uart.write( command.encode('utf-8') )
            """            
            res = cls._im920_uart.readline()
            if not res:
                print("IM920 readline error!")
                return -1
            res_str = res.decode('utf-8').strip()
            #print("res=",res_str)
            if res_str=="OK":
                return 0
            else:
                return -1
            """
            # 0.1sくらい待つ
            utime.sleep_ms(100)
            
            return 0
        else:
            return -1
            
    @classmethod
    def send( cls, strMessage ):
        """
        IM920からメッセージを送信する
        
        Parameter:
         strMessage: 送信する文字列（ASCII文字のみ最大32文字）
         32文字を超えた文字列は破棄される
        """
        
        command = "TXDA" + strMessage[:32]
        cls.send_command( command )
    
    @classmethod
    def send_message( cls, strMsg1, strMsg2 ):
        """
        IM920から２つのメッセージを順番通り送信する
        
        通信速度に応じて、２つのメッセージを交互に送信する
        
        
        Parameter:
         strMsg1: 送信する文字列１（ASCII文字のみ最大32文字）
         strMsg1: 送信する文字列２（ASCII文字のみ最大32文字）
         32文字を超えた文字列は破棄される
         
        """
       
        # IM920で送信する
        
        if Param.IM920_MODE == 1:
            # 高速モードのとき
            IM920.send( strMsg1 )
            IM920.send( strMsg2 ) 
        
        if Param.IM920_MODE == 2:
            # 中距離モードのとき
            if cls.message_counter % 2 == 0:
                IM920.send( strMsg1 )
            else:
                IM920.send( strMsg2 )    
            
        elif Param.IM920_MODE == 3:
            # 長距離モードのとき
            if cls.message_counter % 4 == 0:
                IM920.send( strMsg1 )
            elif cls.message_counter % 4 == 2:
                IM920.send( strMsg2 )
        
        # カウンタを＋１する
        cls.message_counter = cls.message_counter + 1
    
    
    @classmethod
    def set_ch( cls, channel ):
        """
        チャンネルを設定する
        
        parameter:
          channel:送信チャンネル 31〜45 (ARIB 24〜38)
        
        """
        cls.send_command( "ENWR" )
        
        # channelを送る
        cls.send_command( "STCH " + f"{channel:02}" )
    
    @classmethod
    def set_power( cls, power ):
        """
        送信電力を設定する
        
        parameter:
           power: 1:1mW / 2:10mW
        """
        cls.send_command( "ENWR" )
        
        # powerを送る
        cls.send_command( "STPO " + str(power) )
    
    @classmethod
    def set_mode( cls, mode ):
        """
        無線通信モードを設定する
        
        parameter:
           mode: 1:高速モード / 2:中距離モード / 3:長距離モード
        """
        cls.send_command( "ENWR" )
        
        # modeを送る
        cls.send_command( "STRT " + str(mode) )
    
    @classmethod
    def set_retry( cls, retry ):
        """
        送信リトライ回数設定
        
        parameter:
           retry: リトライ回数 0〜10 (default:0)
        """
        cls.send_command( "ENWR" )
        
        # retryを送る
        cls.send_command( "STTR " + f"{retry:02}" )

#
# このライブラリの使用例用main関数
#
from machine import Pin, UART
import time
#from im920 import IM920

def main():
    # IM920をUARTに接続
    IM920.connect( uartNum=1, baudrate=19200, txPin=Pin(8), rxPin=Pin(9), busyPin=7 )

    i = 0
    while True:
        IM920.send( "Data from Noah's Ark " + str(i) )
        print( i )
        i = i + 1
        time.sleep_ms(1000)


# メイン関数を実行する
if __name__ == "__main__":
    main()
