# STM32 + Python ADC Data Acquisition System

## 1. 项目简介

本项目基于 STM32F103C8T6，实现 ADC 模拟电压采集，并通过 USART 串口将数据传输至 PC 端，使用 Python 完成实时数据可视化、CSV 数据记录及历史数据分析。

项目主要用于学习 STM32 外设驱动开发、串口通信以及 Python 数据处理与可视化。

## 2. 项目功能

- **ADC 数据采集**：使用 STM32 ADC 外设采集模拟电压信号。
- **USART 串口通信**：将 ADC 原始数据及转换后的电压值发送至 PC。
- **实时数据可视化**：使用 Python 和 Matplotlib 实现 ADC 数据动态绘图。
- **CSV 数据记录**：自动记录采集时间、ADC 数值和电压值。
- **历史数据分析**：使用 Pandas 读取 CSV 文件，完成数据统计和可视化分析。

## 3. 系统架构

整个系统分为 STM32 和 Python 。

数据处理流程：

```text
模拟电压输入
     ↓
STM32 ADC 采集
     ↓
ADC 数值转换
     ↓
USART 串口发送
     ↓
Python 接收与解析
     ↓
实时数据可视化
     ↓
CSV 数据记录
     ↓
历史数据分析
```

## 4. 硬件平台

| 硬件 | 用途 |
|---|---|
| STM32F103C8T6 | 主控芯片 |
| 10kΩ 电位器 | 模拟电压输入 |
| USB-TTL | 串口通信 |
| 杜邦线 | 硬件连接 |

ADC 输入引脚：PA0

串口通信：USART1，115200 baud。

## 5. 软件环境

### STM32

- Keil MDK 5
- STM32F10x Standard Peripheral Library
- C Language

### Python

- Python 
- PySerial
- Matplotlib
- Pandas

## 6. 项目目录

```text
STM32_Python_ADC_Project/
│
├── STM32/          # STM32 嵌入式程序
│
├── Python/         # Python 上位机程序
│
├── 运行效果/        # 项目运行截图
│
└── README.md       # 项目说明文档
```

## 7. 运行方法

1. 使用 Keil MDK 打开 STM32 工程，编译并下载程序。
2. 将电位器中间引脚连在 PA0 口，用将 STM32 连在 PC 上，设置好串口号和波特率。 
3. 安装 Python 所需依赖库。
4. 运行 Python 串口采集程序。
5. 根据需要进行实时绘图、CSV 数据记录和历史数据分析。

安装依赖：

```bash
python -m pip install pyserial/ matplotlib/ pandas
```

## 8. python代码解释

1. serialport_receive.py: 用来简单测试串口数据接收情况，在终端输出 ADC 和对应电压值
2. adc_save_csv.py: 用来保存串口数据接收情况到 csv 文件中，格式为 时间 ADC 电压值
3. adc_realtime.py: 用来实时记录电压图像，同时仅保存 100 个数据
4. adc_realtime_2images.py: 用来实时记录 ADC 和电压图像，同时仅保存 100 个数据
5. adc_analysis.py: 上传保存数据记录的 csv 文件，自动分析数据并生成 ADC 电压 直方图，可保存历史数据

## 9. 项目运行效果

项目实现了 ADC 数据实时采集、动态曲线显示、CSV 数据保存及历史数据分析。

相关运行截图见 `运行效果/` 文件夹。

## 10. 后续改进方向

- 优化 ADC 采样与数据传输效率。
- 增加 DMA 数据采集方式。
- 探索多通道 ADC 数据采集。
- 优化 Python 上位机的数据处理功能。

