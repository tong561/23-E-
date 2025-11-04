import sensor
import image
import display
import time

# 初始化摄像头
sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.VGA)  # VGA: 640x480
sensor.skip_frames(time=2000)



def HuoQuiYuiZhi(roi):# R捕捉图像中心的范围。thresholdMiddle L, A, B values.

    threshold = [0,0,0,0,0,0] # Middle L, A, B values.
    for i in range(600):
        img = sensor.snapshot()
        hist = img.get_histogram(roi=roi)
        lo = hist.get_percentile(0.60) # 获取1％范围的直方图的CDF（根据需要调整）！
        hi = hist.get_percentile(0.99) # 获取99％范围的直方图的CDF（根据需要调整）！
        if i==0:
            threshold[0] =  lo.l_value()
            threshold[1] =  hi.l_value()
            threshold[2] =  lo.a_value()
            threshold[3] =  hi.a_value()
            threshold[4] =  lo.b_value()
            threshold[5] =  hi.b_value()
        # 平均百分位值。
        else :
            threshold[0] = (threshold[0] + lo.l_value()) // 2
            threshold[1] = (threshold[1] + hi.l_value()) // 2
            threshold[2] = (threshold[2] + lo.a_value()) // 2
            threshold[3] = (threshold[3] + hi.a_value()) // 2
            threshold[4] = (threshold[4] + lo.b_value()) // 2
            threshold[5] = (threshold[5] + hi.b_value()) // 2
    return threshold




# 定义目标尺寸（保持宽高比）
target_width = 128
# 计算目标高度以保持宽高比（640/480 = 128/target_height）
target_height = int(target_width * sensor.height() / sensor.width())
print("Target size:", target_width, "x", target_height)

lcd = display.SPIDisplay()
clock = time.clock()

# 预计算采样位置
x_step = sensor.width() / target_width  # 使用浮点数确保精确采样
y_step = sensor.height() / target_height
sample_positions = [(int(x * x_step), int(y * y_step))
                   for y in range(target_height)
                   for x in range(target_width)]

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

def get_fankuan(roi=[174,12,280,280]):
    #初始化
    zfx_sdian=[[0,0],[0,0],[0,0],[0,0]]
    sensor.reset()
    sensor.set_pixformat(sensor.GRAYSCALE)
    sensor.set_framesize(sensor.VGA)
    sensor.skip_frames(time = 500)
    img = sensor.snapshot()
    img.binary([(0, 100)])
    img.erode(1, threshold = 1)
    img.draw_rectangle(174,12,280,280)
    rects = img.find_rects(roi=roi,threshold=80000)
    for rect in rects:
        print("11111111111")
        print(rect.magnitude())
        if rect.magnitude()>80000:
            xx=rect.corners()
            zfx_sdian=list(scale_rectangle_vertices(xx,1))

    sensor.reset()
    sensor.set_pixformat(sensor.RGB565)
    sensor.set_framesize(sensor.VGA)
    sensor.set_auto_gain(False) # 颜色跟踪必须关闭自动增益
    sensor.set_auto_whitebal(False) # 颜色跟踪必须关闭白平衡
    sensor.set_auto_exposure(False, exposure_us = int(10000))
    sensor.skip_frames(time = 2000)
    return zfx_sdian


fankuan=None
runflag=0
addflag=0
threshold = [[0,0,0,0,0,0],[0,0,0,0,0,0]]
yuzhi_flag=0

# 1识别方框 2放大图像  4 y+-,3 y+-切换 k2获取阈值（亮，暗）

def LCD_look(key,roi=[174,12,280,280]):

    clock.tick()
    global fankuan
    global runflag
    global addflag
    global threshold
    global yuzhi_flag
    ss=" "
    if(key.keynum==1):
        key.keynum=0
        fankuan=None
        while not(fankuan):
            fankuan=get_fankuan()
    elif key.keynum==2 and runflag==0:
        runflag=1
        key.keynum=0
    elif key.keynum==2 and runflag==1:
        runflag=0
        key.keynum=0
    elif key.keynum==3 and addflag:
        addflag=0
        key.keynum=0
    elif key.keynum==3 and addflag==0:
        addflag=1
        key.keynum=0
    elif key.keynum==4 and addflag :
        key.keynum=0
        fankuan[0][1]+=2
    elif key.keynum==4 and addflag==0 :
        key.keynum=0
        fankuan[0][1]-=2


    img = sensor.snapshot()
    if fankuan:
        img.draw_rectangle(int(fankuan[0][0]),int(fankuan[0][1])-10,8,8,thickness=1)
        img.draw_rectangle(int(fankuan[0][0])-20,int(fankuan[0][1])-20,12,12,thickness=1)

    # 创建新图像

    img.draw_rectangle(roi[0],roi[1],roi[2],roi[3],thickness=3)
    if runflag:
        if fankuan:
            print ("key.keynum2",key.keynum2)

            if yuzhi_flag==0:
                imgcp=img.crop(x_scale=10,y_scale=10,roi=[int(fankuan[0][0])-20,int(fankuan[0][1])-20,20,20])
                imgcp.draw_string(0,100,"K2获取亮部",(255,255,255),scale=1)
            else:
                imgcp=img.crop(x_scale=5,y_scale=5,roi=[int(fankuan[0][0]),int(fankuan[0][1])-10,20,20])
                imgcp.draw_string(0,100,"K2获取暗部",(255,255,255),scale=1)

            if key.keynum2==20 and yuzhi_flag :#暗
                threshold[yuzhi_flag]=HuoQuiYuiZhi(roi=[int(fankuan[0][0]),int(fankuan[0][1])-10,7,7])
                print(threshold)
                key.keynum2=0
                yuzhi_flag=0
            elif  key.keynum2==20 and yuzhi_flag==0 :#亮
                threshold[yuzhi_flag]=HuoQuiYuiZhi(roi=[int(fankuan[0][0])-20,int(fankuan[0][1])-20,10,10])
                print(threshold)
                key.keynum2=0
                yuzhi_flag=1
        else:

            return
    else:
        ss="无矩形"
        imgcp=img.crop(x_scale=0.333,y_scale=0.333,roi=[139,13,384,384])

    #new_img = image.Image(target_width, target_height, sensor.RGB565)

    ## 使用预计算的位置采样像素
    #for i, (x, y) in enumerate(sample_positions):
    #    color = img.get_pixel(x, y)
    #    new_img.set_pixel(i % target_width, i // target_width, color)
    s=str(clock.fps())
    ## 显示图像
    imgcp.draw_string(0,0,"FPS:"+s+ss,(255,255,255),scale=1)
    print("FPS:", clock.fps())
    lcd.write(imgcp)
