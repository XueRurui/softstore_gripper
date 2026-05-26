import RPi.GPIO as GPIO
import time

# ------------------ 硬件配置 ------------------
SERVO_PINS = {
    "servo1": 13,  # BCM13 (物理引脚33)
    "servo2": 14   # BCM14 (物理引脚8)
}
PWM_FREQ = 50      # SG90标准PWM频率(Hz)
TARGET_ANGLE = -90 # 目标角度

# ------------------ 角度转占空比 ------------------
def angle_to_duty(angle):
    """将角度(-90°~90°)转换为占空比"""
    pulse_min = 0.5   # -90度脉冲宽度(ms)
    pulse_max = 2.5   # +90度脉冲宽度(ms)
    pulse_width = pulse_min + (angle + 90) * (pulse_max - pulse_min) / 180.0
    return (pulse_width / 20) * 100  # 占空比计算

# ------------------ GPIO初始化 ------------------
GPIO.setmode(GPIO.BCM)
GPIO.setup(list(SERVO_PINS.values()), GPIO.OUT)

# 初始化PWM对象
pwms = {
    pin: GPIO.PWM(pin, PWM_FREQ)
    for pin in SERVO_PINS.values()
}
for pwm in pwms.values():
    pwm.start(0)

try:
    # ------------------ 同步控制逻辑 ------------------
    duty = angle_to_duty(TARGET_ANGLE)
    print(f"目标角度：{TARGET_ANGLE}°，占空比：{duty:.2f}%")

    # 同步设置两个舵机
    pwms[SERVO_PINS["servo1"]].ChangeDutyCycle(duty)
    pwms[SERVO_PINS["servo2"]].ChangeDutyCycle(duty)
    
    time.sleep(1)  # 保持1秒确保转动到位

    # ------------------ 调试信息 ------------------
    print("""
[接线验证]
舵机1信号线 → 物理引脚33 (BCM13)
舵机2信号线 → 物理引脚8 (BCM14)
电源线(红色) → 独立5V电源
地线(棕色) → 共接GND
    """)

finally:
    # ------------------ 安全清理 ------------------
    for pwm in pwms.values():
        pwm.stop()
    GPIO.cleanup()
    print("GPIO资源已释放")