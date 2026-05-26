# Raspberry Pi 舵机控制

本目录包含树莓派 4B 上运行的舵机控制脚本和 GPIO 引脚图。脚本基于 `RPi.GPIO`，需要在 Raspberry Pi OS 上以具备 GPIO 权限的方式运行。

## 目录

```text
树莓派4B引脚.png
树莓派4B代码/
  A.py              S1 舵机，控制变爪距动作
  A0.py             S1 舵机单角度调试
  B.py              S2/S3 双舵机同步动作
  C.py              S4-S7 四指同步动作
  CC.py             S6 单舵机调试
  演示代码/          固定角度演示脚本
```

## GPIO 分配

| 舵机 | BCM GPIO | 物理引脚 | 作用 |
| --- | ---: | ---: | --- |
| S1 | 12 | 32 | 变爪距 |
| S2 | 13 | 33 | 同步动作 |
| S3 | 14 | 8 | 同步动作 |
| S4 | 15 | 10 | 四指同步 |
| S5 | 16 | 36 | 四指同步 |
| S6 | 17 | 11 | 四指同步 / 单舵机调试 |
| S7 | 18 | 12 | 四指同步 |

## 安装依赖

```bash
sudo apt update
sudo apt install -y python3-rpi.gpio
```

或在项目根目录运行：

```bash
python3 -m pip install -r requirements.txt
```

## 运行

```bash
cd software/raspberry-pi/树莓派4B代码
sudo python3 A.py
sudo python3 B.py
sudo python3 C.py
```

## 注意事项

- 多个舵机应使用独立 5 V 电源供电，不能直接依赖树莓派 5 V 引脚。
- 舵机电源 GND 必须与树莓派 GND 共地。
- 首次运行前先拆开机械负载，确认舵机方向和角度范围。
- 当前脚本为实验控制脚本，不包含闭环反馈、急停保护或异常恢复逻辑。
