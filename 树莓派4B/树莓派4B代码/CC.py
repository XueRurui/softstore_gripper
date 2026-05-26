import RPi.GPIO as GPIO
import time

# ---- 硬件配置常量 ----
SERVO_PIN = 17    # BCM17 (物理引脚11)
PWM_FREQ = 50     # 舵机PWM频率(Hz)
PULSE_MIN = 0.5   # 0度脉冲宽度(ms)
PULSE_MAX = 2.5   # 180度脉冲宽度(ms)
NEUTRAL = 1.5     # 中位脉冲宽度(ms)

# ---- GPIO初始化 ----
GPIO.setmode(GPIO.BCM)
GPIO.setup(SERVO_PIN, GPIO.OUT)
pwm = GPIO.PWM(SERVO_PIN, PWM_FREQ)
pwm.start(0)

# ---- 核心功能函数 ----
def set_servo_angle(angle):
    """控制舵机角度(-90° ~ 90°)"""
    # 计算有效角度范围
    clamped_angle = max(-90, min(90, angle))
    
    # 计算对应脉冲宽度
    pulse_width = NEUTRAL + (clamped_angle / 90) * (NEUTRAL - PULSE_MIN)
    
    # 转换为占空比(0-100%)
    duty_cycle = (pulse_width / 20) * 100
    
    # 应用PWM信号
    pwm.ChangeDutyCycle(duty_cycle)

def execute_movement(angle, hold_time):
    """执行舵机运动并保持"""
    set_servo_angle(angle)
    time.sleep(hold_time)

# ---- 主程序逻辑 ----
try:
    # 初始化归中
    execute_movement(0, 3)

    # 运动序列
    movement_sequence = [
        (-60, 3),   # 左转60度保持3秒
        (70, 3),    # 右转70度保持3秒
        (-60, 3),
        (70, 3),
        (0, 3)      # 最终复位
    ]

    for angle, duration in movement_sequence:
        execute_movement(angle, duration)

finally:
    # 安全清理
    pwm.stop()
    GPIO.cleanup()
    print("GPIO资源已释放")