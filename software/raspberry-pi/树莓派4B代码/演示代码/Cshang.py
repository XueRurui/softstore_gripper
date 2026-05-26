import RPi.GPIO as GPIO
import time

# ------------------ 硬件配置 ------------------
SERVO_PINS = [15, 16, 17, 18]  # BCM编号（物理引脚10/36/11/12）
PWM_FREQ = 50                   # SG90标准PWM频率
TARGET_ANGLE = -60              # 目标角度(-90°~90°)

# ------------------ 角度转脉冲宽度 ------------------
def angle_to_pulse(angle):
    """将角度转换为脉冲宽度（单位：ms）"""
    return 1.5 + (angle / 90) * 1.0  # -90°=0.5ms, 0°=1.5ms, +90°=2.5ms

# ------------------ GPIO初始化 ------------------
GPIO.setmode(GPIO.BCM)
GPIO.setup(SERVO_PINS, GPIO.OUT)

# 初始化四个PWM通道
pwms = [GPIO.PWM(pin, PWM_FREQ) for pin in SERVO_PINS]
for pwm in pwms:
    pwm.start(0)

try:
    # ------------------ 同步控制 ------------------
    pulse = angle_to_pulse(TARGET_ANGLE)
    duty_cycle = (pulse / 20) * 100  # 占空比计算
    
    print(f"同步转动至{TARGET_ANGLE}°")
    print(f"脉冲宽度：{pulse:.2f}ms，占空比：{duty_cycle:.2f}%")
    
    # 同时设置所有PWM通道
    for pwm in pwms:
        pwm.ChangeDutyCycle(duty_cycle)
    
    time.sleep(1)  # 保持1秒确保转动完成

    # ------------------ 接线验证 ------------------
    print("""
[物理引脚对应]
舵机1 → GPIO15 (物理引脚10)
舵机2 → GPIO16 (物理引脚36)
舵机3 → GPIO17 (物理引脚11)
舵机4 → GPIO18 (物理引脚12)
确保所有舵机：
  - 橙色信号线 → 对应GPIO引脚
  - 红色电源线 → 独立5V电源
  - 棕色地线 → 共接GND
    """)

finally:
    # ------------------ 安全关闭 ------------------
    for pwm in pwms:
        pwm.stop()
    GPIO.cleanup()
    print("所有PWM通道已停止，GPIO资源已释放")