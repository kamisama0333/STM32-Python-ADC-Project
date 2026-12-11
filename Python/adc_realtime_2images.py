import serial
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from collections import deque


# 1. 数据解析函数
def parse_adc_line(line):
    try:
        adc_part, mv_part = line.split(",")

        adc_name, adc_text = adc_part.split("=")
        mv_name, mv_text = mv_part.split("=")

        if adc_name.strip() != "ADC" or mv_name.strip() != "mV":
            return None

        adc = int(adc_text)
        mv = int(mv_text)

    except (ValueError, IndexError):
        return None

    if not (0 <= adc <= 4095 and 0 <= mv <= 3300):
        return None

    return {"ADC": adc, "mV": mv}


# 2. 打开串口
ser = serial.Serial(
    port="COM3",
    baudrate=115200,
    timeout=0.05
)


# 3. 创建数据缓存
adc_values = deque(maxlen=100)
mv_values = deque(maxlen=100)
sample_index = deque(maxlen=100)

count = 0


# 4. 创建绘图窗口
fig, (ax_adc, ax_mv) = plt.subplots(
    2, 1,
    figsize=(10, 7),
    sharex=True
)

# ADC原始值曲线
line_adc, = ax_adc.plot(
    [], [],
    label="ADC Value"
)

# 电压曲线
line_mv, = ax_mv.plot(
    [], [],
    label="Voltage (mV)"
)


ax_adc.set_title("STM32 Real-time ADC Monitoring")

ax_adc.set_ylabel("ADC Value")
ax_adc.set_ylim(0, 4095)
ax_adc.grid(True)
ax_adc.legend()

ax_mv.set_xlabel("Sample Index")
ax_mv.set_ylabel("Voltage (mV)")
ax_mv.set_ylim(0, 3300)
ax_mv.grid(True)
ax_mv.legend()


# 5. 动态更新函数
def update(frame):
    global count

    # 读取当前缓冲区中的数据
    while ser.in_waiting:
        data = ser.readline()

        text = data.decode(
            "utf-8",
            errors="ignore"
        ).strip()

        result = parse_adc_line(text)

        if result is None:
            continue

        adc_values.append(result["ADC"])
        mv_values.append(result["mV"])
        sample_index.append(count)

        count += 1

    # 更新曲线
    line_adc.set_data(sample_index, adc_values)

    line_mv.set_data(sample_index, mv_values)

    # 滑动横坐标窗口
    if count <= 100:
        ax_mv.set_xlim(0, 100)
    else:
        ax_mv.set_xlim(count - 100, count)

    return line_adc, line_mv


# 6. 启动动态绘图
ani = FuncAnimation(
    fig,
    update,
    interval=50,
    blit=False,
    cache_frame_data=False
)

try:
    plt.show()
finally:
    ser.close()
