# Untitled - By: ton - Fri Apr 18 2025

import sensor
import time

from bujindianji import BuJinDianJi_Run_Dian
from bujindianji import BuJinDianJi
sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.VGA)
sensor.set_auto_gain(False) # 颜色跟踪必须关闭自动增益
sensor.set_auto_whitebal(False) # 颜色跟踪必须关闭白平衡
sensor.set_auto_exposure(False, exposure_us = int(10000))
sensor.skip_frames(time = 2000)

clock = time.clock()



int_thresholds1=[55, 100, 11, 127, -26, 127]#红
int_thresholds=[20, 100, 11, 127, -26, 127]

g_a_thresholds=(76, 100, -128, -17, -128, 127)#绿
g_l_thresholds=(5, 100, 11, 127, -26, 127)

def HuoQuiYuiZhi(r=[300-(10//2), 106-(10//2), 10, 10],threshold=[-300, 100, 7, 127, 0, 127]):# R捕捉图像中心的范围。thresholdMiddle L, A, B values.
    sensor.reset()
    sensor.set_pixformat(sensor.RGB565)
    sensor.set_framesize(sensor.VGA)
    sensor.skip_frames(time = 200)


    threshold = [60, 99, 9, 127, -13, 127] # Middle L, A, B values.
    for i in range(60):
        img = sensor.snapshot()
        hist = img.get_histogram(roi=r)
        img.draw_rectangle(r)
        lo = hist.get_percentile(0.70) # 获取1％范围的直方图的CDF（根据需要调整）！
        hi = hist.get_percentile(0.99) # 获取99％范围的直方图的CDF（根据需要调整）！
        # 平均百分位值。
        threshold[0] = (threshold[0] + lo.l_value()) // 2
        threshold[1] = (threshold[1] + hi.l_value()) // 2
        threshold[2] = (threshold[2] + lo.a_value()) // 2
        threshold[3] = (threshold[3] + hi.a_value()) // 2
        threshold[4] = (threshold[4] + lo.b_value()) // 2
        threshold[5] = (threshold[5] + hi.b_value()) // 2
        for blob in img.find_blobs([threshold],x_stride=1,y_stride=1, pixels_threshold=1, area_threshold=1, merge=True, margin=4):
            img.draw_rectangle(blob.rect())
            img.draw_cross(blob.cx(), blob.cy())
            img.draw_rectangle(r)
    return threshold

def zishiying(blob,threshold1):#自适应算法
    if blob.area()<8:
        if threshold1[0]>5:
            threshold1[0]-=1
    if blob.area()>40:
        if threshold1[0]<55:
            threshold1[0]+=1
    print("threshold1[0]",threshold1[0])
    return threshold1



def get_fankuan():
    #初始化
    zfx_sdian=[[0,0],[0,0],[0,0],[0,0]]
    sensor.reset()
    sensor.set_pixformat(sensor.GRAYSCALE)
    sensor.set_framesize(sensor.VGA)
    sensor.skip_frames(time = 500)
    while True:
        img = sensor.snapshot()
        for rect in img.find_rects(roi=[99,47,350,350],threshold=80000):
            img.draw_rectangle(rect.rect())
            print(rect.magnitude())
            if rect.magnitude()>80000:

                sensor.reset()
                sensor.set_pixformat(sensor.RGB565)
                sensor.set_framesize(sensor.VGA)
                sensor.set_auto_gain(False) # 颜色跟踪必须关闭自动增益
                sensor.set_auto_whitebal(False) # 颜色跟踪必须关闭白平衡
                sensor.set_auto_exposure(False, exposure_us = int(10000))
                sensor.skip_frames(time = 2000)

                xx=rect.corners()
                for i in range(4):
                    img.draw_circle(xx[i][0], xx[i][1], 2)
                zfx_sdian[0][0]=xx[0][0]+5
                zfx_sdian[0][1]=xx[0][1]-5

                zfx_sdian[1][0]=xx[1][0]-5
                zfx_sdian[1][1]=xx[1][1]-5

                zfx_sdian[2][0]=xx[2][0]-5
                zfx_sdian[2][1]=xx[2][1]+5

                zfx_sdian[3][0]=xx[3][0]+5
                zfx_sdian[3][1]=xx[3][1]+5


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

    return delta_x, delta_y







dianji_x=BuJinDianJi(id=1)
dianji_y=BuJinDianJi(id=2)
zfx_sdian=get_fankuan()
red=[0,0]
run_flag=0
while True:
    clock.tick()
    img = sensor.snapshot()


    blobs=img.find_blobs([int_thresholds],roi=[214,98,200,160],x_stride=1, y_stride=1, area_threshold=1, pixels_threshold=5, merge=True, margin=2)
    if blobs:
        for blob in blobs:
            #int_thresholds1=zishiying(blob,int_thresholds1)
            img.draw_rectangle(blob.rect())
            #print(blob)
            #print( blob.area())
            red[0]=blob.x()
            red[1]=blob.y()
            #zishiying(blob,g_a_thresholds)
    img.draw_rectangle(214,98,200,160)


    img.draw_line(zfx_sdian[0][0],zfx_sdian[0][1],zfx_sdian[1][0],zfx_sdian[1][1])
    img.draw_line(zfx_sdian[1][0],zfx_sdian[1][1],zfx_sdian[2][0],zfx_sdian[2][1])
    img.draw_line(zfx_sdian[2][0],zfx_sdian[2][1],zfx_sdian[3][0],zfx_sdian[3][1])
    img.draw_line(zfx_sdian[3][0],zfx_sdian[3][1],zfx_sdian[0][0],zfx_sdian[0][1])

    if run_flag==0:
        print("run1")
        if BuJinDianJi_Run_Dian(dianji_x,dianji_y,red,zfx_sdian[0]):

            run_flag=1
    elif run_flag==1:
        print("run2")
        print("run2",calculate_xy_compensation(zfx_sdian[0],zfx_sdian[1],red))
        if BuJinDianJi_Run_Dian(dianji_x,dianji_y,red,zfx_sdian[1]):

            run_flag=2
    elif run_flag==2:
        print("run3")
        print("run2",calculate_xy_compensation(zfx_sdian[1],zfx_sdian[2],red))
        if BuJinDianJi_Run_Dian(dianji_x,dianji_y,red,zfx_sdian[2]):

            run_flag=3
    elif run_flag==3:
        print("run4")
        print("run2",calculate_xy_compensation(zfx_sdian[2],zfx_sdian[3],red))
        if BuJinDianJi_Run_Dian(dianji_x,dianji_y,red,zfx_sdian[3]):
            run_flag=4
    elif run_flag==4:
        print("run4")
        print("run2",calculate_xy_compensation(zfx_sdian[3],zfx_sdian[0],red))
        if BuJinDianJi_Run_Dian(dianji_x,dianji_y,red,zfx_sdian[0]):
            run_flag=0

    print(clock.fps())
