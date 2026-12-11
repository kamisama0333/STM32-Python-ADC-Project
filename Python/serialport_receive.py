import serial

def parse_adc_line(line):
    try:
        # 按逗号将adc原始数据和电压值拆分
        adc_part, mv_part = line.split(",")

        # 将名称和数值拆分
        adc_name, adc_text = adc_part.split("=", 1)
        mv_name, mv_text = mv_part.split("=", 1)

        # 检查数据名称是否正确
        if adc_name.strip() != "ADC" or mv_name.strip() != "mV":
            return None

        # 将字符串转换为整数
        adc = int(adc_text)
        mv = int(mv_text)

    # 异常处理
    except ValueError:
        return None

    # 检查数据范围
    if not (0 <= adc <= 4095):
        return None

    if not (0 <= mv <= 3300):
        return None

    # 返回字典
    return {
        "ADC": adc,
        "mV": mv
    }

# 打开串口
ser = serial.Serial(
    port="COM3",
    baudrate=115200,
    timeout=1
)

print("串口连接成功,等待ADC数据...")

try:
    while True:

        # 读取一行数据
        data = ser.readline()

        # 解码为字符串
        line = data.decode("utf-8", errors="ignore").strip()

        # 跳过空数据
        if not line:
            continue

        result = parse_adc_line(line)

        if result is None:
            print(f"无效数据: {line}")
            continue

        print(f"ADC原始值: {result["ADC"]}",
              f"电压: {result["mV"]}mV")

        

# ctrl + c主动退出
except KeyboardInterrupt:
    print("停止接收数据")

# 关闭串口
finally:
    ser.close()
    print("串口已关闭")
