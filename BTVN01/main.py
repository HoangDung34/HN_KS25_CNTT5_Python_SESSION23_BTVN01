'''
1. Phân tích và Tái cấu trúc thư mục (Architecture Review)
    1.1. Tại sao việc lạm dụng from math import * lại được coi là một "Anti-pattern" (thực hành xấu) trong Python? Hãy đề xuất cách import an toàn và tường minh hơn.
        Do from math import * sẽ import toàn bộ hàm của thư viên vào chương trình dễ gây trùng tên hàm và biến
        cách import an toàn và tường minh hơn:
            import math
            print(math.sqrt(16))

            from math import sqrt

    1.2. Để biến một thư mục thông thường thành một Package trong Python, chúng ta cần tệp cấu hình đặc biệt nào? Vai trò của tệp đó là gì?
        Để biến một thư mục thông thường thành một Package cần tạo 1 file: __init__.py
        vai trò:
            đánh dấu thư mục đó là package
            Cho phép import module bên trong thư mục
'''

from datetime import datetime
from utils.file_helper import create_log_dir
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta

shipments = [
    {"id": "TRK-001", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 10.8231, "to_lon": 106.6297, "depart": "2026-06-10 08:00:00", "deadline": "2026-06-11 12:00:00"}, # Đúng chuẩn
    {"id": "TRK-002", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 16.0544, "to_lon": 108.2022, "depart": "2026-06-10 09:30:00", "deadline": "2026-06-10 15:00:00"}, # Quá hạn ETA
]

def main():

    print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS ======")

    create_log_dir()
    print("[INFO] Tạo thư mục log thành công")

    for s in shipments:
        distance = calculate_distance(s["from_lat"], s["from_lon"], s["to_lat"], s["to_lon"])
        eta = predict_eta(s["depart"], distance)
        deadline = datetime.strptime(s["deadline"], "%Y-%m-%d %H:%M:%S")

        print("----------------------------")
        print(f"Xe: {s['id']}")
        print(f"Khoảng cách: {distance:.2f} km")
        print(f"Khởi hành: {s['depart']}")
        print(f"ETA: {eta}")

        if eta <= deadline:
            print("Trạng thái: 🟢  AN TOÀN (Kịp tiến độ trước deadline)")
        else:
            print(f"Trạng thái:  🔴  Trễ CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {deadline.strftime('%H:%M:%S')})")

if __name__ == "__main__":
    main()