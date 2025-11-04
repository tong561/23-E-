# Untitled - By: ton - Wed Apr 16 2025

from bujindianji import BuJinDianJi_Run_X_And_Y_1
import utime
SDD=[[0,0],[0,0],[0,0],[0,0]]#四周点，记录逆时针
OR=[0,0]#四周点，记录逆时针
runflag=0

def T1_2_error(x,y,key):
    print("T1_2_error1",SDD)
    error_SDD=[[0,0],[0,0]]
    error_SDD[0][0]=(x.BuJinDianJi_Read_LOC()/360*6400)#读
    error_SDD[0][1]=(y.BuJinDianJi_Read_LOC()/360*6400)
    error_SDD[1][1]=round(error_SDD[0][1]-SDD[3][1])
    error_SDD[1][0]=round(error_SDD[0][0]-SDD[3][0])
    print("T1_2_error2",error_SDD)
    BuJinDianJi_Run_X_And_Y_1(x,y,error_SDD[1][0],error_SDD[1][1],key)

def T1_2_error1(x,y,key):
    utime.sleep_ms(20)
    error_SDD=[[0,0],[0,0]]
    error_SDD[0][0]=(x.BuJinDianJi_Read_LOC()/360*6400)#读
    error_SDD[0][1]=(y.BuJinDianJi_Read_LOC()/360*6400)
    error_SDD[1][1]=round(error_SDD[0][1]-OR[1])
    error_SDD[1][0]=round(error_SDD[0][0]-OR[0])
    print("T1_2_error2",error_SDD)
    BuJinDianJi_Run_X_And_Y_1(x,y,error_SDD[1][0],error_SDD[1][1],key)


def T1_2(x,y,key):

    dianji_X_flag=0
    RUNSDD=[[0,0],[0,0],[0,0],[0,0]]#运行四周点pwm个数
    i=0
    while runflag==2:#题二
        if key.keynum==1:#复位
            key.keynum=0
            T1_2_error1(x,y,key)

        if key.keynum==2 and dianji_X_flag==0:
            print("失能")
            x.BuJinDianJi_Disable()
            y.BuJinDianJi_Disable()
            key.keynum=0
            print("11111:",key.keynum)
            dianji_X_flag=1
        elif key.keynum==2 and dianji_X_flag==1:
            print("使能")
            x.BuJinDianJi_Enable()
            y.BuJinDianJi_Enable()
            key.keynum=0
            dianji_X_flag=0
        if  key.keynum==3:
            print("第 %d 个",i)
            print("电机x",x.BuJinDianJi_Read_LOC())
            print("电机y",y.BuJinDianJi_Read_LOC())
            SDD[i][0]=(x.BuJinDianJi_Read_LOC()/360*6400)#读
            SDD[i][1]=(y.BuJinDianJi_Read_LOC()/360*6400)
            i+=1
            if i==4:
                i=0
            key.keynum=0
        if  key.keynum==4:

            T1_2_error(x,y,key)
            utime.sleep_ms(300)
            for i in range(3):
                RUNSDD[i][0]=round(SDD[3-i][0]-SDD[2-i][0])#目标减起始
                RUNSDD[i][1]=round(SDD[3-i][1]-SDD[2-i][1])
            RUNSDD[3][1]=round(SDD[0][1]-SDD[3][1])
            RUNSDD[3][0]=round(SDD[0][0]-SDD[3][0])

            print(SDD)
            print(RUNSDD)
            for i in range(4):
                if BuJinDianJi_Run_X_And_Y_1(x,y,RUNSDD[i][0],RUNSDD[i][1],key)==5:
                    T1_2_error1(x,y,key)#运动过程回零
                    break
                print("i",i)
                if i==3:
                    utime.sleep_ms(300)
                    T1_2_error(x,y,key)
            key.keynum=0


        if key.keynum==6:#校准
            T1_2_error(x,y,key)
            key.keynum=0
        if key.keynum==7:
            RUNSDD[0][0]=round(SDD[1][0]-SDD[0][0])#目标减起始
            RUNSDD[0][1]=round(SDD[1][1]-SDD[0][1])
            BuJinDianJi_Run_X_And_Y_1(x,y,RUNSDD[0][0],RUNSDD[0][1],key)
            key.keynum=0
        if key.keynum==10:
            global runflag
            runflag=0
            break



def T1_1(x,y,key):

    dianji_X_flag=0
    while runflag==1:
        if key.keynum==2 and dianji_X_flag==0:
            print("失能")
            x.BuJinDianJi_Disable()
            y.BuJinDianJi_Disable()
            key.keynum=0
            print("11111:",key.keynum)
            dianji_X_flag=1
        elif key.keynum==2 and dianji_X_flag==1:
            print("使能")
            x.BuJinDianJi_Enable()
            y.BuJinDianJi_Enable()
            key.keynum=0
            dianji_X_flag=0
        if  key.keynum==3:
            y.BuJinDianJi_Set_OR()#设置0点
            x.BuJinDianJi_Set_OR()
            key.keynum=0
        if  key.keynum==4:
            y.BuJinDianJi_Run_OR()#回零
            x.BuJinDianJi_Run_OR()
            key.keynum=0
        if key.keynum==10:
            global runflag
            runflag=0
            break






def T1_1f(x,y,key):

    dianji_X_flag=0
    while runflag==1:
        if key.keynum==2 and dianji_X_flag==0:
            print("失能")
            x.BuJinDianJi_Disable()
            y.BuJinDianJi_Disable()
            key.keynum=0
            print("11111:",key.keynum)
            dianji_X_flag=1
        elif key.keynum==2 and dianji_X_flag==1:
            print("使能")
            x.BuJinDianJi_Enable()
            y.BuJinDianJi_Enable()
            key.keynum=0
            dianji_X_flag=0
        if  key.keynum==3:
            OR[0]=(x.BuJinDianJi_Read_LOC()/360*6400)#读
            OR[1]=(y.BuJinDianJi_Read_LOC()/360*6400)
            key.keynum=0
        if  key.keynum==4:
            key.keynum=0
            T1_2_error1(x,y,key)
        if key.keynum==10:
            global runflag
            runflag=0
            break






