import RPi.GPIO as GPIO
import time

# ---- 硬件配置 ----
SERVO_PIN = 12      # BCM编号12（物理引脚32）
PWM_FREQ = 50       # SG90标准PWM频率(Hz)
TARGET_ANGLE = -35  # 目标角度(-90°~90°)

# ---- GPIO初始化 ----
GPIO.setmode(GPIO.BCM)  # 使用BCM编号模式
GPIO.setup(SERVO_PIN, GPIO.OUT)
pwm = GPIO.PWM(SERVO_PIN, PWM_FREQ)
pwm.start(0)

try:
    # ---- 计算占空比 ----
    # 脉冲宽度范围：0.5ms(-90°) ~ 2.5ms(+90°)
    pulse_width = 1.5 + (TARGET_ANGLE / 90) * 1.0  # 线性映射公式
    duty_cycle = (pulse_width / 20) * 100          # 占空比转换
    
    # ---- 执行转动 ----
    pwm.ChangeDutyCycle(duty_cycle)
    time.sleep(1)  # 保持1秒确保转动到位
    
    print(f"舵机已转动至{TARGET_ANGLE}°，脉冲宽度：{pulse_width:.3f}ms，占空比：{duty_cycle:.2f}%")

finally:
    # ---- 安全清理 ----
    pwm.stop()
    GPIO.cleanup()
    print("GPIO资源已释放")