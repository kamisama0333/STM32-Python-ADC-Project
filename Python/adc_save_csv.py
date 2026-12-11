import serial
import csv
from datetime import datetime
from pathlib import Path

# 串口配置
PORT = "COM3"
BAUDRATE = 115200

# 创建CSV保存文件夹
save_dir = Path(__file__).parent / "data"
save_dir.mkdir(exist_ok=True)

# 生成CSV文件名
filename = "ADC_Record_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".csv"
csv_path = save_dir / filename

# 解析STM32发送的串口数据
def parse_adc_line(line):
    try:
        adc_part, mv_part = line.split(",")

        adc_name, adc_text = adc_part.split("=", 1)
        mv_name, mv_text = mv_part.split("=", 1)

        if adc_name.strip() != "ADC" or mv_name.strip() != "mV":
            return None

        adc = int(adc_text)
        mv = int(mv_text)

        if not (0 <= adc <= 4095 and 0 <= mv <= 3300):
            return None

        return adc, mv

    except ValueError:
        return None

# 打开串口并创建CSV
try:
    with serial.Serial(PORT, BAUDRATE, timeout=1) as ser:

        with open(csv_path, "w", newline="", encoding="utf-8-sig") as file:

            writer = csv.writer(file)
            writer.writerow(["Timestamp", "ADC", "Voltage_mV"])

            print("串口连接成功！")
            print("开始记录ADC数据...")
            print("CSV保存位置:", csv_path)
            print("按 Ctrl+C 停止记录")

            try:
                while True:

                    # 读取串口数据
                    data = ser.readline()
                    # 解码为字符串
                    line = data.decode(
                        "utf-8",
                        errors="ignore"
                    ).strip()

                    if not line:
                        continue

                    # 解析数据
                    result = parse_adc_line(line)

                    if result is None:
                        continue

                    adc, mv = result

                    # 获取当前时间
                    timestamp = datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S.%f"
                    )[:-3]

                    # 写入CSV
                    writer.writerow([timestamp, adc, mv])

                    # 实时保存
                    file.flush()

                    print(f"ADC={adc}, 电压={mv}mV")

            except KeyboardInterrupt:
                print("\n停止记录!")


finally:
    print(f"CSV文件保存位置: {csv_path}")
    print("记录结束！")
