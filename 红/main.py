from T1 import T1_2,T1_1f
import T1
from T3_4 import T3_4
from bujindianji import BuJinDianJi
from key import KEYNUM
import utime
from LCD import LCD_look

key=KEYNUM(GPIO='P6')
key.key_run()
dianji_x=BuJinDianJi(id=1)
dianji_y=BuJinDianJi(id=2)



yuandian=[[0,0]]
utime.sleep_us(1000)
print("失能")
while True :
    YD_Y=0
    YD_Y=0
    LCD_look(key)#12345


    #678
    if key.keynum==6:
        print("题1")
        T1.runflag=1
        key.keynum=0
    elif key.keynum==7:
        print("题2")
        T1.runflag=2
        key.keynum=0
    elif key.keynum==8:
        T1.runflag=3
        key.keynum=0




    if T1.runflag==1:
        T1_1f(dianji_x,dianji_y,key)
        T1.runflag=0

    if T1.runflag==2:
        T1_2(dianji_x,dianji_y,key)
        T1.runflag=0
    if T1.runflag==3:
        T3_4(key,roi=[174,12,280,280])
        T1.runflag=0
