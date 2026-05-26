import RPi.GPIO as GPIO
import time

# 树莓派GPIO模式设置（BCM编号）
GPIO.setmode(GPIO.BCM)
S2_PIN = 13  # 对应BCM GPIO13
S3_PIN = 14  # 对应BCM GPIO14

# 初始化两个PWM对象
GPIO.setup(S2_PIN, GPIO.OUT)
GPIO.setup(S3_PIN, GPIO.OUT)
pwm2 = GPIO.PWM(S2_PIN, 50)  # 频率50Hz
pwm3 = GPIO.PWM(S3_PIN, 50)
pwm2.start(0)
pwm3.start(0)

def servo_angle(pwm_channel, angle):
    """控制指定舵机角度（支持-90~90度输入）"""
    pulse_width = 1.5 + angle / 90  # 计算脉冲宽度（ms）
    duty_cycle = (pulse_width / 20) * 100  # 转换为0-100%占空比
    pwm_channel.ChangeDutyCycle(duty_cycle)

#------------------------ 时间轴控制 ------------------------#
try:
    # 0-1秒：舵机初始化
    servo_angle(pwm2, 0)   # 舵机2中位
    servo_angle(pwm3, 0)   # 舵机3中位
    time.sleep(1)
    
    # 舵机2和3同步动作
    servo_angle(pwm2, -90)  # 同时转到-90度
    servo_angle(pwm3, -90)
    time.sleep(1)           # 等待1秒
    
    servo_angle(pwm2, 90)   # 同时转到90度
    servo_angle(pwm3, 90)
    time.sleep(1)
    
    # 可选：增加往复运动
    servo_angle(pwm2, -90)
    servo_angle(pwm3, -90)
    time.sleep(1)
    
    servo_angle(pwm2, 90)
    servo_angle(pwm3, 90)
    time.sleep(1)

finally:
    pwm2.stop()
    pwm3.stop()
    GPIO.cleanup()