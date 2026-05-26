import RPi.GPIO as GPIO
import time

# ---- 硬件配置 ----
GPIO.setmode(GPIO.BCM)
SERVO_PINS = {
    'S4': 15,  # BCM15 (物理引脚10)
    'S5': 16,  # BCM16 (物理引脚36)
    'S6': 17,  # BCM17 (物理引脚11) <-- 问题舵机
    'S7': 18   # BCM18 (物理引脚12)
}

# ---- PWM初始化 ----
GPIO.setup(list(SERVO_PINS.values()), GPIO.OUT)
pwms = {
    pin: GPIO.PWM(pin, 50)  # 所有舵机使用50Hz频率
    for pin in SERVO_PINS.values()
}
for pwm in pwms.values():
    pwm.start(0)

# ---- 核心逻辑优化 ----
def set_servo_angle(pwm_obj, angle):
    """带信号稳定化的舵机控制"""
    # 角度限幅
    angle = max(-90, min(90, angle))
    
    # 脉冲计算（修正公式）
    pulse_width = 1.5 + (angle / 90) * 1.0  # 1.5±1ms脉冲
    
    # 占空比转换（20ms周期）
    duty_cycle = (pulse_width / 20) * 100
    
    # 应用PWM前停止冲突
    pwm_obj.ChangeDutyCycle(0)
    time.sleep(0.02)  # 允许PWM重置
    
    pwm_obj.ChangeDutyCycle(duty_cycle)
    time.sleep(0.02)  # 确保信号稳定

def sync_move(angle, duration):
    """带同步补偿的舵机控制"""
    # 分步设置各舵机
    for pwm in pwms.values():
        set_servo_angle(pwm, angle)
    
    # 保持时间扣除信号稳定时间
    time.sleep(max(0, duration - 0.04))

# ---- 执行序列 ----
try:
    sync_move(0, 3)  # 初始化
    
    movement_sequence = [
        (-60, 3), 
        (70, 3),
        (-60, 3),
        (70, 3),
        (0, 3)
    ]
    
    for angle, duration in movement_sequence:
        print(f"Moving to {angle}°")
        sync_move(angle, duration)

finally:
    for pwm in pwms.values():
        pwm.stop()
    GPIO.cleanup()
    print("所有舵机已安全停止")