# 多物体抓取变刚度软体机械手

面向协作机器人末端执行的四指变爪距软体机械手项目。项目基于 Sawyer 单臂协作机器人，结合气动软体手指、颗粒阻塞变刚度模块、可调爪距机构、存储传送带和树莓派舵机控制，实现对多个目标物体的连续抓取、暂存和释放。

原始论文 PDF 已用于整理本仓库说明，但因包含姓名、学号等个人信息，默认通过 `.gitignore` 排除，不上传至公开仓库。

## 仓库结构

```text
cad/
  4指（变爪距多物体抓取）/        SolidWorks 装配体、零件、模具和支架

software/
  raspberry-pi/                   树莓派 4B 舵机控制脚本和 GPIO 引脚图

docs/
  project-summary.md              论文内容整理后的项目概要
  mechanical-design.md            机械结构与 CAD 文件说明
  control-system.md               气路控制与舵机电控说明
  experiment-results.md           关键实验数据与结论
```

## 系统组成

机械手采用模块化设计，主要由以下部分组成：

| 模块 | 功能 |
| --- | --- |
| 变刚度手指 | 气动弯曲抓取，颗粒阻塞调节刚度 |
| 变爪距机构 | 通过转盘、连杆、滑块和滑轨改变四指间距 |
| 存储机构 | 通过带传动和柔性凸起传送带暂存已抓取物体 |
| 手指平移机构 | 通过齿轮齿条带动手指沿竖直方向移动 |
| 气路控制系统 | 正压控制手指弯曲，负压控制变刚度模块 |
| 舵机电控系统 | 树莓派 4B + Python 控制变爪距、存储和平移动作 |

## 关键参数与结果

| 指标 | 结果 |
| --- | ---: |
| 变刚度模块最大刚度 | 2.19 N/mm at -80 kPa |
| 变刚度手指最大弯曲角度 | 137.652 deg at 120 kPa |
| 变刚度手指最大指尖力 | 5.17 N |
| 指尖力提升 | +140.47% compared with flexible finger |
| 最大存储重量 | 128.58 g |
| 指尖抓取最大重量 | 393.78 g |
| 环抱抓取最大重量 | 688.45 g |
| 抓取直径范围 | 106.0 mm to 155.4 mm |
| 多物体抓取耗时降低 | 35.4% compared with single-object mode |

## 硬件与材料

- 机械平台：Sawyer 单臂协作机器人
- 主控：Raspberry Pi 4B
- 舵机：MG90S / SG90 类 50 Hz PWM 舵机
- 气动驱动：空气压缩机、两位两通电磁阀、调压阀、真空发生器
- 软体手指材料：E630 成型硅胶
- 变刚度模块：TPU 外膜、玻璃颗粒、TPU 变刚度骨架
- 结构件：SolidWorks 建模，3D 打印制备

## 运行树莓派控制脚本

在 Raspberry Pi OS 上安装依赖：

```bash
sudo apt update
sudo apt install -y python3-rpi.gpio
```

或使用仓库中的 Python 依赖文件：

```bash
python3 -m pip install -r requirements.txt
```

运行示例：

```bash
cd software/raspberry-pi/树莓派4B代码
sudo python3 A.py
sudo python3 B.py
sudo python3 C.py
```

控制脚本需要在树莓派硬件上运行，并需要正确连接舵机独立 5 V 电源和公共地线。详细说明见 [software/raspberry-pi/README.md](software/raspberry-pi/README.md)。

## 文档入口

- [项目概要](docs/project-summary.md)
- [机械设计与 CAD 文件说明](docs/mechanical-design.md)
- [控制系统说明](docs/control-system.md)
- [实验结果整理](docs/experiment-results.md)

## 上传说明

CAD 文件为二进制文件，已在 `.gitattributes` 中标记为 binary，避免 Git 生成无意义文本 diff。当前仓库体积适合直接上传 GitHub；如果后续增加大量 CAD 版本或高分辨率实验视频，建议再引入 Git LFS。
