# Filename: sd_card_writer.py
#
# SDカードライブラリ
#
# description:
# SDカードにデータを書き込むためのライブラリ
#
# requirement:
# URL:https://github.com/micropython/micropython-lib/blob/master/micropython/drivers/storage/sdcard/sdcard.py
#
# URL2:https://github.com/micropython/micropython-lib/tree/master/micropython
# で、drivers/storage/sdcard/と選んでいく中から、sdcard.pyを表示させ、ソースコードをコピーして
# Raspberry Pi Picoに sdcard.py のファイル名で書き込む
# このライブラリを使用するには、上記で説明したsdcard.pyファイルが必要になる。
#
# Create 20230614
# Author Takuya Saito
#
from machine import Pin
from machine import SPI
from machine import RTC
import os
import sdcard

class SdCardWriter:
    """
    SD Card Writer Class
    """
    def __init__( self ):
        """
        コンストラクタ
        
        """
        # SDカード用のSPIインターフェースを用意する
        # SPIのSCKはPin(2), mosiはPin(3), misoはPin(4)を使用する
        self._sd_spi = SPI( 0 , baudrate=1000000, sck = Pin(2), mosi = Pin(3), miso = Pin(4) )
        
        # ファイル名
        self.filename = ""
        
        try:
            # SD CardのCSをPin(5)に接続している
            self._sd = sdcard.SDCard( self._sd_spi, Pin(5) )
            os.mount( self._sd, '/sd')
            os.chdir( 'sd' )
            
        except OSError:
            self._sd = None
            print("NO SD Card!")
    
    
    #
    # SDカードがスロットに入っていて使用可能かを調べる
    #
    # SDカードが使用可能ならTrue、使用不能ならFalseが返る
    #
    def availableSDCard( self ):
        if self._sd == None:
            return False
        else:
            return True

    #
    # 指定したファイル名でファイルをオープンし生成する
    #
    def openFile( self, openFileName ):

        if self.availableSDCard() == False:
            return
        
        # ファイル名をインスタンス変数に設定する
        self.filename = openFileName
        
        # 追記モードでファイルを開いて生成する
        with open( self.filename, 'a') as f:
            print( "Potentia Log File", file=f )

    #
    # RTCの日時と時刻からファイル名を生成し
    # ファイルをオープンし生成する
    #
    def openFileByRTC( self ):
        
        if self.availableSDCard() == False:
            return
        
        # RTCモジュールの作成
        rtc = RTC()
        
        # RTCの日付と時刻を取得
        # 形式: (year, month, day, weekday, hours, minutes, seconds, subseconds)
        current_datetime = rtc.datetime()

        # 年、月、日、時間、分、秒を取り出す
        year, month, day, _, hour, minute, second, _ = current_datetime

        # 年は4文字、それ以外はそれぞれ2文字にする
        formatted_datetime = "{:04d}{:02d}{:02d}_{:02d}{:02d}{:02d}".format(year, month, day, hour, minute, second)

        self.filename = "Log" + formatted_datetime + ".txt"
        print( self.filename )
        
        # 追記モードでファイルを開いて生成する
        with open( self.filename, 'a') as f:
            print( "Potentia Log File at " + formatted_datetime, file=f )

    
    #
    # Logファイルに1行のテキストを追記する（最後に改行する）
    #
    def appendTextLine( self, textString ):
        
        if self.availableSDCard() == False:
            # SDカードが入っていなければ何もしない
            return
        
        if self.filename == "":
            # ファイル名が付いていないなら何もしない
            return
        
        # 追記モードでファイルを開いて生成する
        with open( self.filename, 'a') as f:
            # textStringをLogファイルに追記する
            print( textString, file=f )
    
    #
    # Logファイルにテキストを追記する（改行しない）
    #
    def appendText( self, textString ):
        
        if self.availableSDCard() == False:
            # SDカードが入っていなければ何もしない
            return
        
        if self.filename == "":
            # ファイル名が付いていないなら何もしない
            return
        
        # 追記モードでファイルを開いて生成する
        with open( self.filename, 'a') as f:
            # textStringをLogファイルに追記する
            print( textString, file=f, end="" )


    #
    # SDカードをアンマウントする
    #
    def umountSDCard( self ):
        
        if self.availableSDCard() == False:
            # SDカードが入っていなければ何もしない
            return
        
        os.umount('/sd')

        