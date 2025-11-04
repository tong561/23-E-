# Untitled - By: ton - Fri Apr 18 2025

import sensor
import time

from bujindianji import BuJinDianJi_Run_Dian
from bujindianji import BuJinDianJi
from bujindianji import BuJinDianJi_Run_error
import utime
import LCD
from key import KEYNUM
#改5.7.10.06
from T1 import T1_2_error1
#end
sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.VGA)
sensor.set_auto_gain(False) # 颜色跟踪必须关闭自动增益
sensor.set_auto_whitebal(False) # 颜色跟踪必须关闭白平衡
sensor.set_auto_exposure(False, exposure_us = int(15000))
sensor.skip_frames(time = 2000)

clock = time.clock()

dianji_x=BuJinDianJi(id=1)
dianji_y=BuJinDianJi(id=2)


int_thresholds1=[55, 100, 11, 127, -19, 127]#红
int_thresholds=[28, 100, 15, 127, -19, 127]

g_a_thresholds=(76, 100, -128, -17, -128, 127)#绿
g_l_thresholds=(5, 100, 11, 127, -26, 127)


def zishiying(blob,threshold):#自适应算法 0 亮 1暗
    rethes=threshold[0]

    THS=threshold[0][0]-threshold[1][0]//5
    THS=threshold[0][1]-threshold[1][1]//5
    THS=threshold[0][2]-threshold[1][2]//5
    THS=threshold[0][3]-threshold[1][3]//5
    THS=threshold[0][4]-threshold[1][4]//5
    THS=threshold[0][5]-threshold[1][5]//5

    if blob.area()<5:
        if rethes[0]>threshold[1][0]:
            rethes[0]-=THS[0]
        if rethes[1]>threshold[1][1]:
            rethes[1]-=THS[1]
        if rethes[2]>threshold[1][2]:
            rethes[2]-=THS[2]
        if rethes[3]>threshold[1][3]:
            rethes[3]-=THS[3]
        if rethes[4]>threshold[1][4]:
            rethes[4]-=THS[4]
        if rethes[5]>threshold[1][5]:
            rethes[5]-=THS[5]
    if blob.area()>40:
        if rethes[0]<threshold[0][0]:
            rethes[0]+=THS[0]
        if rethes[1]<threshold[0][1]:
            rethes[1]+=THS[1]
        if rethes[2]<threshold[0][2]:
            rethes[2]+=THS[2]
        if rethes[3]<threshold[0][3]:
            rethes[3]+=THS[3]
        if rethes[4]<threshold[0][4]:
            rethes[4]+=THS[4]
        if rethes[5]<threshold[0][5]:
            rethes[5]+=THS[5]

    return rethes

def scale_rectangle_vertices(arr, scale_factor):

    # 计算中心点（取对角顶点坐标平均值）
    cx = (arr[0][0] + arr[2][0]) / 2.0
    cy = (arr[0][1] + arr[2][1]) / 2.0

    # 缩放每个顶点
    new_vertices = []
    for (x, y) in arr:
        # 平移 -> 缩放 -> 还原
        new_x = cx + (x - cx) * scale_factor
        new_y = cy + (y - cy) * scale_factor
        new_vertices.append([new_x, new_y])

    return new_vertices


def get_fankuan(roi):
    #初始化
    zfx_sdian=[[0,0],[0,0],[0,0],[0,0]]
    sensor.reset()
    sensor.set_pixformat(sensor.GRAYSCALE)
    sensor.set_framesize(sensor.VGA)
    sensor.skip_frames(time = 500)
    flag=0
    while True:
        img = sensor.snapshot()
        img.binary([(0, 125)])
        img.erode(1, threshold = 1)

        img.draw_rectangle(roi)
        rects = img.find_rects(roi=roi,threshold=80000)
        for rect in rects:
            print("11111111111")
            img.draw_rectangle(rect.rect())

            print(rect.magnitude())
            if rect.magnitude()>80000:
                xx=rect.corners()
                for i in range(4):
                    img.draw_circle(xx[i][0], xx[i][1], 2)
                if flag==0:
                    zfx_sdian=list(scale_rectangle_vertices(xx,1))
                    zfx_list=list(zfx_sdian)
                    flag+=1
                elif flag<10:
                    diiii=list(scale_rectangle_vertices(xx,1))
                    print(diiii)
                    print(zfx_list)
                    zfx_sdian[0][0]=(zfx_sdian[0][0]+diiii[0][0])/2
                    zfx_sdian[0][1]=(zfx_sdian[0][1]+diiii[0][1])/2
                    zfx_sdian[1][0]=(zfx_sdian[1][0]+diiii[1][0])/2
                    zfx_sdian[1][1]=(zfx_sdian[1][1]+diiii[1][1])/2
                    zfx_sdian[2][0]=(zfx_sdian[2][0]+diiii[2][0])/2
                    zfx_sdian[2][1]=(zfx_sdian[2][1]+diiii[2][1])/2
                    zfx_sdian[3][0]=(zfx_sdian[3][0]+diiii[3][0])/2
                    zfx_sdian[3][1]=(zfx_sdian[3][1]+diiii[3][1])/2
                    flag+=1
                    print(zfx_sdian)
                else  :
                    sensor.reset()
                    sensor.set_pixformat(sensor.RGB565)
                    sensor.set_framesize(sensor.VGA)
                    sensor.set_auto_gain(False) # 颜色跟踪必须关闭自动增益
                    sensor.set_auto_whitebal(False) # 颜色跟踪必须关闭白平衡
                    sensor.set_auto_exposure(False, exposure_us = int(15000))
                    sensor.skip_frames(time = 2000)
                    return zfx_sdian

def calculate_xy_compensation(dian1, dian2, Cdian):
    """
    计算云台X/Y轴需补偿的误差（Δx, Δy）
    参数：dian1/dian2/Cdian为列表 [x, y]
    返回：(Δx, Δy)，即云台在X轴和Y轴的移动量
    """
    x1, y1 = dian1
    x2, y2 = dian2
    x0, y0 = Cdian

    dx = x2 - x1
    dy = y2 - y1
    if dx == 0 and dy == 0:
        return 0, 0  # 两点重合，无需补偿

    # 计算投影系数t（限制在0-1，确保投影点在线段内）
    t = ((x0 - x1) * dx + (y0 - y1) * dy) / (dx**2 + dy**2)
    t = max(0, min(1, t))  # 如需允许延长线投影，去掉max/min

    # 计算投影点坐标
    x_proj = x1 + t * dx
    y_proj = y1 + t * dy

    # 计算X/Y方向误差
    delta_x = x0 - x_proj  # X轴：正值需右移，负值左移
    delta_y = y0 - y_proj  # Y轴：正值需上移，负值下移

    return delta_x*2, delta_y*2



#zfx_sdian=get_fankuan([156,30,350,350])



def T3_4(key,roi=[156,30,350,350]):
    last_rad=[0,0]
    stop_flag=1
    red=[0,0]
    zfx_sdian=[[0,0],[0,0],[0,0],[0,0]]
    run_flag=0
    funkuan_flag=0
    while True:
        print("题3",key.keynum2)
        clock.tick()
        #改5.7.10.06
        if key.keynum==1:#复位
            key.keynum=0
            T1_2_error1(dianji_x,dianji_y,key)

        #end
        if key.keynum==2:
            zfx_sdian=get_fankuan(roi)
            run_flag=0
            funkuan_flag=1
            key.keynum=0
        elif key.keynum==10:
            key.keynum=0
            break
        if key.keynum2==20:
            if stop_flag==0:
                stop_flag=1

            elif stop_flag:
                stop_flag=0
            key.keynum2=0

        img = sensor.snapshot()
        if funkuan_flag==1 and stop_flag==1:
            if key.keynum==3:
                key.keynum=0
                zfx_sdian=scale_rectangle_vertices(zfx_sdian,0.92)
            elif key.keynum==4:
                key.keynum=0
                zfx_sdian=scale_rectangle_vertices(zfx_sdian,1.08)
            img.draw_line(int(zfx_sdian[0][0]),int(zfx_sdian[0][1]),int(zfx_sdian[1][0]),int(zfx_sdian[1][1]),thickness=1)
            img.draw_line(int(zfx_sdian[1][0]),int(zfx_sdian[1][1]),int(zfx_sdian[2][0]),int(zfx_sdian[2][1]),thickness=1)
            img.draw_line(int(zfx_sdian[2][0]),int(zfx_sdian[2][1]),int(zfx_sdian[3][0]),int(zfx_sdian[3][1]),thickness=1)
            img.draw_line(int(zfx_sdian[3][0]),int(zfx_sdian[3][1]),int(zfx_sdian[0][0]),int(zfx_sdian[0][1]),thickness=1)

            imgcp=img.crop(x_scale=0.333,y_scale=0.333,roi=[139,13,384,384])
            LCD.lcd.write(imgcp)
        elif funkuan_flag==1 and stop_flag==0:
            blobs=img.find_blobs([int_thresholds],roi=roi,x_stride=1, y_stride=1, area_threshold=1, pixels_threshold=5, merge=True, margin=2)
            if blobs:
                for blob in blobs:
                    img.draw_rectangle(blob.rect())
                    red[0]=blob.cx()
                    red[1]=blob.cy()
                    #zishiying(blob,LCD.threshold)
            if  last_rad[0]==red[0] and last_rad[1]==red[1]:
                print("加")
                img = sensor.snapshot()
                blobs=img.find_blobs([int_thresholds],roi=roi,x_stride=1, y_stride=1, area_threshold=1, pixels_threshold=5, merge=True, margin=2)
                if blobs:
                    for blob in blobs:
                        img.draw_rectangle(blob.rect())
                        red[0]=blob.cx()
                        red[1]=blob.cy()
                        #zishiying(blob,LCD.threshold)

            img.draw_rectangle(roi)

            last_rad[0]=red[0]
            last_rad[1]=red[1]
            if run_flag==0:
                print("run1")
                if BuJinDianJi_Run_Dian(dianji_x,dianji_y,red,zfx_sdian[0]):
                    run_flag=1
            elif run_flag==1:
                print("run2")
                img.draw_line(red[0],red[1],int(zfx_sdian[0][0]),int(zfx_sdian[0][1]),[255,255,0])
                BuJinDianJi_Run_error(dianji_x,dianji_y,calculate_xy_compensation(zfx_sdian[0],zfx_sdian[3],red))

                if BuJinDianJi_Run_Dian(dianji_x,dianji_y,red,zfx_sdian[3]):
                    run_flag=2
            elif run_flag==2:
                print("run3")
                BuJinDianJi_Run_error(dianji_x,dianji_y,calculate_xy_compensation(zfx_sdian[3],zfx_sdian[2],red))
                if BuJinDianJi_Run_Dian(dianji_x,dianji_y,red,zfx_sdian[2]):
                    run_flag=3
            elif run_flag==3:
                print("run4")
                BuJinDianJi_Run_error(dianji_x,dianji_y,calculate_xy_compensation(zfx_sdian[2],zfx_sdian[1],red))
                if BuJinDianJi_Run_Dian(dianji_x,dianji_y,red,zfx_sdian[1]):
                    run_flag=4
            elif run_flag==4:
                print("run5")
                BuJinDianJi_Run_error(dianji_x,dianji_y,calculate_xy_compensation(zfx_sdian[1],zfx_sdian[0],red))
                if BuJinDianJi_Run_Dian(dianji_x,dianji_y,red,zfx_sdian[0]):
                    run_flag=0
            print(clock.fps())





