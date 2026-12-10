import base64
import sys


def decode_file(file_path):
    """逐行读取文本文件，对每一行做 base64 解码并输出"""
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    for index, line in enumerate(lines, start=1):
        # 去掉首尾空白（换行、空格）
        line = line.strip()
        if not line:
            continue

        try:
            decoded = base64.b64decode(line).decode("utf-8", errors="replace")
            print(f"第{index}行: {decoded}")
        except Exception as e:
            print(f"第{index}行解码失败: {e}")


if __name__ == "__main__":
    # 命令行传入文件路径，不传就默认读 base64.txt
    if len(sys.argv) >= 2:
        path = sys.argv[1]
    else:
        path = "base64.txt"

    decode_file(path)
#（注：内容由AI生成）
