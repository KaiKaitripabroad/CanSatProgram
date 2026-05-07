#
# SDカードの使い方説明用プログラム
#
# requirement:
# URL:https://github.com/micropython/micropython-lib/blob/master/micropython/drivers/storage/sdcard/sdcard.py
#
# URL2:https://github.com/micropython/micropython-lib/tree/master/micropython
# で、drivers/storage/sdcard/と選んでいく中から、sdcard.pyを表示させ、ソースコードをコピーして
# Raspberry Pi Picoに sdcard.py のファイル名で書き込む
# このライブラリを使用するには、上記で説明したsdcard.pyファイルが必要になる。
#
# 次に、SDカードライブラリ sd_card_writer.py ファイルをRaspberry Pi Picoに書き込んでおく。
#
# Create 20230614
# Author Takuya Saito
#

# このライブライを使用するには、以下のimport文が必要になる
from sd_card_writer import SdCardWriter


# 最初にSDカードライブラリを生成する
sdCard = SdCardWriter()

# SDカードが使用可能かを調べる
print( "Available SD Card = ", sdCard.availableSDCard() )

# Raspberry Pi Pico内蔵RTCの日時と時刻から
# ファイル名を生成し、Logファイルを作る
sdCard.openFileByRTC()

# Logファイルに1行Logを追加する
sdCard.appendTextLine("Log Data for First Line")

# LogファイルにLogを追加する（改行しない）
sdCard.appendText("Log Data 1,")

# Logファイルに1行追加する
sdCard.appendTextLine("Log Data 2")

# もうSDカードは必要なくなったらSDカードをアンマウントする
sdCard.umountSDCard()
