# Untitled - By: ton - Wed Apr 16 2025

from pyb import Pin
from pyb import Timer

#tim.counter() # get counter valuem's





def key_read_click(self,t):
    if self.key2.value()==0:#按下
        print("kkkk")
        self.key2_XD_flag+=1
    if  self.key2_XD_flag>=4:#确认按下
        self.key2_XD_flag=0
        self.keynum2=100
        print("key2")

class KEYNUM:


    def __init__(self,GPIO='P6',GPIO1='P9'):
        self.GPIO=GPIO
        self.key = Pin(self.GPIO, Pin.IN, Pin.PULL_UP)
        self.keynum=0
        self.keynumtime=0
        self.key_XD_flag=0
        self.key_CS_flag=0
        self.key_AX_flag=0

        self.GPIO1=GPIO1
        self.key2 = Pin(self.GPIO1, Pin.IN, Pin.PULL_UP)
        self.keynum2=0
        self.key2_XD_flag=0

    def key_read_click(self,t):
        if self.key2.value()==0:#按下
            if  self.key2_XD_flag<6:
                print("kkkk")
                self.key2_XD_flag+=1
        if  self.key2_XD_flag>=5:#确认按下
            if self.key2.value()==1:#按下
                self.key2_XD_flag=0
                self.keynum2=20

        if self.key_XD_flag<4:
            if self.key.value()==0:#按下
                self.key_XD_flag+=1


        if  self.key_XD_flag>=4:#确认按下

            if self.key.value()==1:#松手
                print("anxia1")
                self.key_CS_flag=0
                self.key_AX_flag=1
                self.key_XD_flag=0
        if self.key_AX_flag==1:
            self.key_AX_flag=0
            self.keynumtime+=1
        if self.key_CS_flag<101:
            if self.key_AX_flag==0:
                self.key_CS_flag+=1
                if self.key_CS_flag>100:

                    self.keynum=self.keynumtime
                    self.keynumtime=0
                    print("kenum:%d",self.keynum)


    def key_run(self):
        tim = Timer(4, freq=100)
        tim.callback(self.key_read_click)

key=KEYNUM(GPIO='P6',GPIO1='P9')
key.key_run()
