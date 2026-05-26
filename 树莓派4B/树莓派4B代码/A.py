import RPi.GPIO as GPIO
import time

# 树莓派GPIO模式设置（BCM编号）
GPIO.setmode(GPIO.BCM)
S1_PIN = 12  # 对应BCM GPIO12

# 初始化PWM
GPIO.setup(S1_PIN, GPIO.OUT)
pwm = GPIO.PWM(S1_PIN, 50)  # 频率50Hz
pwm.start(0)  # 初始占空比

def servo_angle(angle):
    """控制舵机角度函数（支持-90~90度输入）"""
    pulse_width = 1.5 + angle / 90  # 计算脉冲宽度（ms）
    duty_cycle = (pulse_width / 20) * 100  # 转换为0-100范围的占空比
    pwm.ChangeDutyCycle(duty_cycle)

#------------------------ 时间轴控制 ------------------------#
try:
    # 0-1秒：舵机初始化
    servo_angle(0)
    time.sleep(1)
    
    servo_angle(-35)  # 最大爪距
    time.sleep(1)
    
    servo_angle(35)   # 最小爪距
    time.sleep(1)
    
    servo_angle(-35)
    time.sleep(1)
    
    servo_angle(35)
    time.sleep(1)
    
    servo_angle(0)
    time.sleep(1)

finally:
    pwm.stop()
    GPIO.cleanup()