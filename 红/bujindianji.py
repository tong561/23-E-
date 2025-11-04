# Untitled - By: ton - Mon Apr 14 2025

import utime
from machine import UART

uart = UART(3, 115200)#构建串口对象
class BuJinDianJi:
    def __init__(self,id,velocity=200,ACC=0,run_mode=0,SYNC_flag=0x00):
        self.id=id
        self.velocity=velocity#速度1500(RPM)0~65535
        self.ACC=ACC#0~255
        self.run_mode=run_mode#0相对1绝对
        self.SYNC_flag=SYNC_flag#同步模式

    def BuJinDianJi_ReadInit(self):#读配置参数
        i=0
        uart.write(bytearray([self.id,0x42,0x6c,0x6b]))
        utime.sleep_ms(3)
        while True :
            i+=1
            if i>10000:
                return 1
            x=uart.any()
            if x:
                print(uart.read(x))
                break

    def BuJinDianJi_ReadConfig(self):#读配置参数
        i=0
        uart.write(bytearray([self.id,0x42,0x7a,0x6b]))
        utime.sleep_ms(3)
        while True :
            i+=1
            if i>10000:
                return 1
            x=uart.any()
            if x:
                print(uart.read(x))
                break

    def BuJinDianJi_Enable(self):#使能电机（默认）
        i=0
        uart.write(bytearray([self.id,0xf3,0xab,0X01,self.SYNC_flag,0x6b]))
        utime.sleep_ms(3)
        while True :
            i+=1
            if i>10000:
                return 1
            x=uart.any()
            if x:
                print(uart.read(x))
                return 0

    def BuJinDianJi_Disable(self):
        i=0
        uart.write(bytearray([self.id,0xf3,0xab,0x00,0x00,0x6b]))
        utime.sleep_ms(3)
        while True :
            i+=1
            if i>10000:
                print("tuicu")
                return 1
            x=uart.any()
            if x:
                print(uart.read(x))
                return 0

    def BuJinDianJi_Run(self,run_mode=0x00,DIR=0,PWM_PCS=2,runSYNC_flag=0x00):#DIR方向 run_mode 1绝对运动0相对PWM_PCS脉冲（6400一圈）
        print("BuJinDianJi_Run")
        velocity_NUM1=(self.velocity>>8)&0xff
        velocity_NUM2=(self.velocity   )&0xff
        PWM_NUM1=(PWM_PCS>>24)&0xff
        PWM_NUM2=(PWM_PCS>>16)&0xff
        PWM_NUM3=(PWM_PCS>>8)&0xff
        PWM_NUM4=(PWM_PCS   )&0xff
        uart.write(bytearray([self.id,0xfd,DIR,velocity_NUM1,velocity_NUM2,self.ACC,PWM_NUM1,PWM_NUM2,PWM_NUM3,PWM_NUM4,run_mode,runSYNC_flag,0x6b]))
        utime.sleep_ms(3)
        i=0
        while True :
            i+=1
            if i>10000:
                return 1
            x=uart.any()
            if x:
                print(uart.read(x))
                break
    def BuJinDianJi_Stop(self):
        uart.write(bytearray([self.id,0xfe,0x98,self.SYNC_flag,0x6b]))
        utime.sleep_ms(3)
        i=0
        while True :
            i+=1
            if i>10000:
                return 1
            x=uart.any()
            if x:
                print(uart.read(x))
                break

    def BuJinDianJi_Set_OR(self):#设置当前位置为原点
        uart.write(bytearray([self.id,0x93,0x88,0x01,0x6b]))
        utime.sleep_ms(3)
        i=0
        while True :
            i+=1
            if i>10000:
                return 1
            x=uart.any()
            if x:
                print(uart.read(x))
                break
    def BuJinDianJi_Run_OR(self):#回零
        uart.write(bytearray([self.id,0x9a,0x00,self.SYNC_flag,0x6b]))
        utime.sleep_ms(3)
        i=0
        while True :
            i+=1
            if i>10000:
                return 1
            x=uart.any()
            if x:
                print(uart.read(x))
                break
    def BuJinDianJi_Read_LOC(self):#读取位置
        arr=[]
        LOC=0
        uart.any()#清空
        uart.write(bytearray([self.id,0x36,0x6b]))
        utime.sleep_ms(3)
        while True :
            leng=0
            x=uart.any()
            if x:
                read_arr=uart.read(x)
                for byte in read_arr:
                    leng+=1
                    arr.append(byte)
                if leng==8:
                    if arr[leng-1]==0x6b:
                        LOC+=arr[3]<<24
                        LOC+=arr[4]<<16
                        LOC+=arr[5]<<8
                        LOC+=arr[6]
                        if arr[2]==1:
                            LOC=-LOC

                print("OK")
                print(arr)
                break
        return LOC*360.000/0xffff
    def BuJinDianJi_SYNC(self):
        uart.write(bytearray([0x00,0xff,0x66,0x6b]))
        utime.sleep_ms(3)
        i=0
        while True :
            i+=1
            if i>10000:
                return 1
            x=uart.any()
            if x:
                print(uart.read(x))
                break
def BuJinDianJi_Run_X_And_Y(x,y,PWM_PCSX,PWM_PCSY,key):#键值=5时回原点
    stop_flag=0
    print("BuJinDianJi_Run_X_And_Y")
    x_flag=0.000
    y_flag=0.000
    x_data=0.000
    y_data=0.000
    if PWM_PCSX>0:
        DIRX=1
    else :
        DIRX=0

    if PWM_PCSY>0:
        DIRY=1
    else :
        DIRY=0
    if  abs(PWM_PCSX)>=abs(PWM_PCSY):
        print("PWM_PCSY小")
        for i in range (abs(PWM_PCSX//2)):
            utime.sleep_ms(1)
            if key.keynum2==20:
                stop_flag=1
                key.keynum2=0
            elif key.keynum==5:

                key.keynum=0
                return 5
            while stop_flag:
                if key.keynum2==20:
                    stop_flag=0
                    key.keynum2=0
                elif key.keynum==5:

                    key.keynum=0
                    return 5
                pass
            x.BuJinDianJi_Run(DIR=DIRX)
            if PWM_PCSY!=0:
                y_flag=y_flag+abs(float(PWM_PCSY)/float(PWM_PCSX))*2
                y_data+=abs(float(PWM_PCSY)/float(PWM_PCSX))*2
            while y_flag>=1:
                y.BuJinDianJi_Run(DIR=DIRY,PWM_PCS=1)
                y_flag-=1
        print("PWM_PCSY小round(abs(PWM_PCSY-y_data)),PWM_PCSY,y_data",round(abs(PWM_PCSY-y_data)),PWM_PCSY,y_data)
        if PWM_PCSX%2:
            x.BuJinDianJi_Run(DIR=DIRX,PWM_PCS=1)
        if  abs(round(abs(PWM_PCSY)-abs(y_data)))>=1:
            y.BuJinDianJi_Run(DIR=DIRY,PWM_PCS=abs(round(abs(PWM_PCSY)-abs(y_data))))

    elif  abs(PWM_PCSX)<abs(PWM_PCSY):
        print("PWM_PCSY大")
        for i in range (abs(PWM_PCSY//2)):
            print("for",i)
            utime.sleep_ms(1)
            if key.keynum==1:
                stop_flag=1
                key.keynum=0
            elif key.keynum==5:
                print("1retuen:",key.keynum)
                key.keynum=0

                return 5
            while stop_flag:
                if key.keynum==1:
                    stop_flag=0
                    key.keynum=0
                elif key.keynum==5:
                    key.keynum=0
                    return 5
                pass

            print("PWM_PCSY大1")
            y.BuJinDianJi_Run(DIR=DIRY)
            if PWM_PCSY!=0:
                x_flag=x_flag+abs(float(PWM_PCSX)/float(PWM_PCSY))*2
                x_data+=abs(float(PWM_PCSX)/float(PWM_PCSY))*2
            while x_flag>=1:
                x.BuJinDianJi_Run(DIR=DIRX,PWM_PCS=1)
                x_flag-=1
        if PWM_PCSY%2:
            y.BuJinDianJi_Run(DIR=DIRY,PWM_PCS=1)
        if  abs(round(abs(PWM_PCSX)-abs(x_data)))>=1:
            x.BuJinDianJi_Run(DIR=DIRX,PWM_PCS=abs(round(abs(PWM_PCSX)-abs(x_data))))



def BuJinDianJi_Run_X_And_Y_1(x,y,PWM_PCSX,PWM_PCSY,key):#键值=5时回原点
    stop_flag=0
    print("BuJinDianJi_Run_X_And_Y")
    x_flag=0.000
    y_flag=0.000
    x_data=0.000
    y_data=0.000
    if PWM_PCSX>0:
        DIRX=1
    else :
        DIRX=0

    if PWM_PCSY>0:
        DIRY=1
    else :
        DIRY=0
    if  abs(PWM_PCSX)>=abs(PWM_PCSY):
        print("PWM_PCSY小")
        for i in range (abs(PWM_PCSX)):
            utime.sleep_us(3000)#速度延时
            utime.sleep_ms(1)
            if key.keynum2==20:
                stop_flag=1
                key.keynum2=0
            elif key.keynum==5:

                key.keynum=0
                return 5
            while stop_flag:
                if key.keynum2==20:
                    stop_flag=0
                    key.keynum2=0
                elif key.keynum==5:

                    key.keynum=0
                    return 5
                pass
            x.BuJinDianJi_Run(DIR=DIRX,PWM_PCS=1)
            if PWM_PCSY!=0:
                y_flag=y_flag+abs(float(PWM_PCSY)/float(PWM_PCSX))
                y_data+=abs(float(PWM_PCSY)/float(PWM_PCSX))
            while y_flag>=1:
                y.BuJinDianJi_Run(DIR=DIRY,PWM_PCS=1)
                y_flag-=1
        print("PWM_PCSY小round(abs(PWM_PCSY-y_data)),PWM_PCSY,y_data",round(abs(PWM_PCSY-y_data)),PWM_PCSY,y_data)

    elif  abs(PWM_PCSX)<abs(PWM_PCSY):
        print("PWM_PCSY大")
        for i in range (abs(PWM_PCSY)):
            utime.sleep_us(3000)
            print("for",i)
            utime.sleep_ms(1)
            if key.keynum==1:
                stop_flag=1
                key.keynum=0
            elif key.keynum==5:
                print("1retuen:",key.keynum)
                key.keynum=0

                return 5
            while stop_flag:
                if key.keynum==1:
                    stop_flag=0
                    key.keynum=0
                elif key.keynum==5:
                    key.keynum=0
                    return 5
                pass

            print("PWM_PCSY大1")
            y.BuJinDianJi_Run(DIR=DIRY,PWM_PCS=1)
            if PWM_PCSY!=0:
                x_flag=x_flag+abs(float(PWM_PCSX)/float(PWM_PCSY))
                x_data+=abs(float(PWM_PCSX)/float(PWM_PCSY))
            while x_flag>=1:
                x.BuJinDianJi_Run(DIR=DIRX,PWM_PCS=1)
                x_flag-=1


addx=0
addy=0

def BuJinDianJi_Run_Dian(x,y,guan_dian,mubioa_dian):#键值=5时回原点#单位点
    global addy
    global addx
    error_x=guan_dian[0]-mubioa_dian[0]
    error_y=guan_dian[1]-mubioa_dian[1]
    if error_x>0:
        DIRX=0
    else :
        DIRX=1

    if error_y>0:
        DIRY=0
    else :
        DIRY=1
    print("BuJinDianJi_Run_Dian DIRx y",guan_dian,mubioa_dian,DIRX,DIRY)
    if  abs(error_x)>abs(error_y):

       # print("abs(error_x)>2")
        if error_y:
            addy=addy+abs(abs(error_y)/abs(error_x))
        x.BuJinDianJi_Run(DIR=DIRX,PWM_PCS=1,runSYNC_flag=0x01)
        while addy>1:
            y.BuJinDianJi_Run(DIR=DIRY,PWM_PCS=1,runSYNC_flag=0x01)
            addy-=1

    if  abs(error_x)<abs(error_y):

       # print("abs(error_x)>2")
        if error_x:
            addx=addx+abs(abs(error_x)/abs(error_y))
        y.BuJinDianJi_Run(DIR=DIRY,PWM_PCS=1,runSYNC_flag=0x01)
        while addx>1:
            x.BuJinDianJi_Run(DIR=DIRX,PWM_PCS=1,runSYNC_flag=0x01)
            addx-=1

    x.BuJinDianJi_SYNC()
    if abs(error_x)<2 and abs(error_y)<2:
        return 1
    return 0

def BuJinDianJi_Run_error(x,y,guan_dian):#键值=5时回原点#单位点

    if guan_dian[0]>0:
        DIRX=0
    else :
        DIRX=1
    if guan_dian[1]>0:
        DIRY=0
    else :
        DIRY=1
    print("BuJinDianJi_Run_error ",DIRX,DIRY)
    if abs(guan_dian[0])>1:
        print("BuJinDianJi_Run_error1")
        x_x=abs(guan_dian[0])
        while x_x>1:
            x.BuJinDianJi_Run(DIR=DIRX,PWM_PCS=1,runSYNC_flag=0x01)
            x_x-=1
    if abs(guan_dian[1])>1:
        y_y=abs(guan_dian[1])
        while y_y>1:
            y.BuJinDianJi_Run(DIR=DIRY,PWM_PCS=1,runSYNC_flag=0x01)
            y_y-=1
        print("BuJinDianJi_Run_error2")
    x.BuJinDianJi_SYNC()
