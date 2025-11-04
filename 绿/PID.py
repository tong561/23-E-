# Untitled - By: LENOVO - Tue Apr 22 2025

import sensor
import time
class PID:
    def __init__(self,KP=0.000,KI=0.000,KD=0.000,fileter=0.7,KP2=0.000,KD2=0.000):
        self.KP=KP
        self.KI=KI
        self.KD=KD
        self.KP2=KP2
        self.KD2=KD2
        self.error_j=0#
        self.error_D=0
        self.error_last=0
        self.fileter=fileter

    def Get_ouput_PID(self,error):
        self.error_D=error-self.error_last#a
        PID_out=self.KP*error+self.KI*self.error_j+self.KD*self.error_D

        self.error_j=self.error_j*(1-self.fileter)+error*self.fileter
        if self.error_j>1000 :
            self.error_j=1000
        elif self.error_j<-1000:
            self.error_j=-1000
        self.error_last=error
        return round(PID_out)
    def Get_ouput_PID1(self,error):

        PID_out=self.KP*error+self.KI*self.error_j

        self.error_j=self.error_j*(1-self.fileter)+error*self.fileter
        if self.error_j>1000 :
            self.error_j=1000
        elif self.error_j<-1000:
            self.error_j=-1000
        return round(PID_out)
    def Get_ouput_PID2(self,error1):
        self.error_D=error1-self.error_last#a
        PID_out=self.KP2*error1+self.KD2*self.error_D
        self.error_last=error1
        return round(PID_out)
    def Get_runPID(self,error,error1):
        output=self.Get_ouput_PID1(error)+self.Get_ouput_PID2(error1)
        return output

def BuJinRun_PID(x,y,PID_Outx=0,PID_Outy=0):
    if PID_Outx>0:
        DIRX=0

    else :
        DIRX=1
    if PID_Outy>0:
        DIRY=0

    else :
        DIRY=1

    x.BuJinDianJi_Run(DIR=DIRX,PWM_PCS=abs(PID_Outx),runSYNC_flag=0x00)
    y.BuJinDianJi_Run(DIR=DIRY,PWM_PCS=abs(PID_Outy),runSYNC_flag=0x00)

    return
