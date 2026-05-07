"""
File: motor_drive.py

モータをドライブするライブラリ

Create: 2023/06/26
Author: Takuya Saito


"""
from machine import Pin, PWM
import math

class Motor:
    
    motL1 = None;
    motL2 = None;
    motR1 = None;
    motR2 = None;
    
    @classmethod
    def init_motor( cls, reverse, L1Pin, L2Pin, R1Pin, R2Pin ):
        """
        モータの初期化
        
        Parameters:
          reverse: モータ回転方向反転指定 False / True: ギア比75
          L1Pin: TB6612のAin1に接続されているRaspberry Pi Picoのピン
          L2Pin: TB6612のAin2に接続されているRaspberry Pi Picoのピン
          R1Pin: TB6612のBin1に接続されているRaspberry Pi Picoのピン
          R2Pin: TB6612のBin2に接続されているRaspberry Pi Picoのピン
        
        """
        if reverse == False:
            cls.motL1 = PWM( L1Pin )
            cls.motL2 = PWM( L2Pin )
            cls.motR1 = PWM( R1Pin )
            cls.motR2 = PWM( R2Pin )
        else:
            cls.motL1 = PWM( L2Pin )
            cls.motL2 = PWM( L1Pin )
            cls.motR1 = PWM( R2Pin )
            cls.motR2 = PWM( R1Pin )
            
        cls.motL1.freq(1000)
        cls.motL2.freq(1000)
        cls.motR1.freq(1000)
        cls.motR2.freq(1000)
        
        cls.motL1.duty_u16(0000)
        cls.motL2.duty_u16(0000)
        cls.motR1.duty_u16(0000)
        cls.motR2.duty_u16(0000)
    
    @classmethod
    def direct_motor_drive( cls, angle, speed ):
        """
        モータを動かす
        
        parameters:
           angle: ハンドルの角度。-1が左最大、0が中央、1が右最大にハンドルを切る
                  -1～-2で左（反時計）回転。-2で最大回転
                  1～2で右（時計）回転。2で最大回転
           speed: モータ回転スピード。
                  0:停止 ～  100:最大速度
                  0:停止 ～ -100:最大後退
           
        """
        if angle > 2:
            angle = 2
        elif angle < -2:
            angle = -2
        
        if speed > 100:
            speed = 100
        elif speed < -100:
            speed = -100
        
        pwm = abs(speed) / 100.0 * 65535
        
        if angle >= 0:
            #　ハンドルを右に回しているとき
            motL = 1.0
            motR = 1.0 - angle
        else:
            # ハンドルを左に回したとき
            motL = 1.0 + angle
            motR = 1.0
        
        # motLとmotRの-1～+1を、sin(-π/2)～sin(π/2)に変換する
        sinMotL = math.sin(motL * math.pi/2.0)
        sinMotR = math.sin(motR * math.pi/2.0)
        
        motLPwm = int( motL * pwm )
        motRPwm = int( motR * pwm )
        
        # モータにPWM信号を設定する
        if motL >= 0:
            cls.motL1.duty_u16( motLPwm )
            cls.motL2.duty_u16( 0 )
        else:
            cls.motL1.duty_u16( 0 )
            cls.motL2.duty_u16( abs(motLPwm) )
        
        if motR >= 0:
            cls.motR1.duty_u16( motRPwm )
            cls.motR2.duty_u16( 0 )
        else:
            cls.motR1.duty_u16( 0 )
            cls.motR2.duty_u16( abs(motRPwm) )
        
        
            
        
        