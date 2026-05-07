"""
File: rover_calc.py

ローバ関連の計算用ライブラリ

Create: 2023/06/23
Author: Takuya Saito
"""
import math

class RoverCalc:
    
    EARTH_R = 6378137 # 地球の半径(m)
    
    @classmethod
    def naisekiCalc( cls, ax, ay, bx, by ):
        """
        内積を計算する
        
        Parameters:
         ax: ベクトルAのx
         ay: ベクトルAのy
         bx: ベクトルBのx
         by: ベクトルBのy
        """
        naiseki = ax * bx + ay * by
        
        return naiseki
    
    
    @classmethod
    def gaisekiCalc( cls, ax, ay, bx, by ):
        """
        外積を計算する
        
        Parameters:
         ax: ベクトルAのx
         ay: ベクトルAのy
         bx: ベクトルBのx
         by: ベクトルBのy
        """
        gaiseki = ax * by - ay * bx
        
        return gaiseki
    
    
    @classmethod
    def calcDistance( cls, lat1, lon1, lat2, lon2 ):
        """
        ２つの座標（緯度・経度）の距離を計算する
        
        Parameters:
         lat1: 座標1の緯度
         lon1: 座標1の経度
         lat2: 座標2の緯度
         lon2: 座標2の経度
        
        Return:
         2つの座標間の距離(m)
        """
        
        # 2つの座標間の角度差をradで計算する
        angLat = math.radians( lat1 - lat2 )
        angLon = math.radians( lon1 - lon2 )
        
        # 緯度・経度方向の距離(m)を計算する
        distLat = cls.EARTH_R * angLat;
        distLon = cls.EARTH_R * angLon * math.cos( math.radians( lat1 ) )
        
        # 2つの座標間の距離を計算する
        distance = math.sqrt( (distLat * distLat) + (distLon * distLon) )
        
        return distance
    
    
    @classmethod
    def calcDirectionGPS( cls, desLat, desLon, nowLat, nowLon, prevLat, prevLon ):
        """
        ローバの進行方向と目的地との角度を計算する
        
        Parameters:
         destLat: 目的地の緯度（度）
         destLon: 目的地の経度（度）
         nowLat:  ローバ現在地の緯度（度）
         nowLon:  ローバ現在地の経度（度）
         prevLat: ローバ前回位置の緯度（度）
         prevLon: ローバ前回位置の経度（度）
        
        Return:
         ローバの進行方向ベクトルと、ローバの現在地から目的地へのベクトルとの角度(rad)
        """
        # ローバの進行方向角度ベクトルを計算する(rad)
        rovAngVecLat = math.radians( nowLat - prevLat )
        rovAngVecLon = math.radians( nowLon - prevLon )
        
        # ローバの進行方向距離ベクトル(m単位)に変更する
        rovDistVecLat = cls.EARTH_R * rovAngVecLat
        rovDistVecLon = cls.EARTH_R * math.cos( math.radians( nowLat ) ) * rovAngVecLon
        
        # ローバの目的地方向角度ベクトルを計算する(rad)
        desAngVecLat = math.radians( desLat - nowLat )
        desAngVecLon = math.radians( desLon - nowLon )
        
        # ローバの目的地方向距離ベクトル(m単位)に変換する
        desDistVecLat = cls.EARTH_R * desAngVecLat
        desDistVecLon = cls.EARTH_R * math.cos( math.radians( nowLat ) ) * desAngVecLon
        
        # 2つのベクトルの内積と外積を計算する
        naiseki = cls.naisekiCalc( rovDistVecLat, rovDistVecLon, desDistVecLat, desDistVecLon )
        gaiseki = cls.gaisekiCalc( rovDistVecLat, rovDistVecLon, desDistVecLat, desDistVecLon )
        
        # 2つのベクトルの角度を計算する
        angle = math.atan2( gaiseki, naiseki )
        
        return angle

    @classmethod
    def calculate_angle( cls, x1, y1, z1, x2, y2, z2 ):
        """
        ２つの３次元ベクトルのなす角を計算する
        
        Parameters:
         x1, y1, z1: 1つ目のベクトルの成分
         x2, y2, z2: 2つ目のベクトルの成分
        
        Return:
         theta_rad: 2つのベクトルのなす角(rad)
         theta_deg: 2つのベクトルのなす角(degree)
        """
        # ベクトルの内積を計算
        dot_product = x1*x2 + y1*y2 + z1*z2

        # 各ベクトルのノルム（大きさ）を計算
        norm1 = math.sqrt( x1*x1 + y1*y1 + z1*z1 )
        norm2 = math.sqrt( x2*x2 + y2*y2 + z2*z2 )

        # cosθを計算
        cos_theta = dot_product / (norm1 * norm2)

        # acos関数を使ってθをラジアンで計算
        theta_rad = math.acos(cos_theta)

        # ラジアンを度に変換
        theta_deg = math.degrees(theta_rad)

        return theta_rad, theta_deg
    
