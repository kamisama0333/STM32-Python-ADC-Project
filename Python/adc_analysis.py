import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from datetime import datetime


# 获取文件路径
file_path = input("请输入ADC CSV文件路径:").strip().strip('"')

# 创建Path对象
csv_path = Path(file_path)

df = pd.read_csv(csv_path)

# 转换数据类型
df["ADC"] = pd.to_numeric(df["ADC"])
df["Voltage_mV"] = pd.to_numeric(df["Voltage_mV"])



# 对ADC和电压进行数据统计
adc = df["ADC"]
voltage = df["Voltage_mV"]

print("========== ADC数据分析 ==========")

print("数据总量:", len(df))

print("ADC统计:")
print(f"最大值：{adc.max()}")
print(f"最小值：{adc.min()}")
print(f"平均值：{adc.mean()}")
print(f"标准差：{adc.std()}")

print("电压统计:")
print(f"最大值：{voltage.max()}mV")
print(f"最小值：{voltage.min()}mV")
print(f"平均值：{voltage.mean()}mV")
print(f"标准差：{voltage.std()}mV")



sample_index = range(len(df))

# 创建画布，三条曲线+三个坐标轴
fig, axes = plt.subplots(
    3, 1,
    figsize=(12, 10)
)

# 画布总标题
fig.suptitle("STM32 ADC Historical Data Analysis")


# ADC原始值曲线
axes[0].plot(
    sample_index,
    adc,
    label="ADC Value"
)

axes[0].set_title("ADC Historical Data")
axes[0].set_ylabel("ADC Value")
axes[0].grid(True)
axes[0].legend()


# 电压变化曲线
axes[1].plot(
    sample_index,
    voltage,
    label="Voltage (mV)"
)

axes[1].set_title("Voltage Historical Data")
axes[1].set_ylabel("Voltage (mV)")
axes[1].grid(True)
axes[1].legend()


# 电压分布直方图
axes[2].hist(
    voltage,
    bins=20,
    edgecolor="black"
)

axes[2].set_title("Voltage Distribution")
axes[2].set_xlabel("Voltage (mV)")
axes[2].set_ylabel("Frequency")
axes[2].grid(True)


plt.tight_layout()


# 保存分析图像
output_path = csv_path.parent / (
    "ADC_Analysis_" +
    datetime.now().strftime("%Y%m%d_%H%M%S") +
    ".png"
)

plt.savefig(output_path, dpi=200)

print(f"分析图像已保存: {output_path}")

plt.show()
