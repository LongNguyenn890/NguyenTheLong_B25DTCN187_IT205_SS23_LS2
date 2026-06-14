# Tác hại của việc sử dụng from datetime import * dễ gây xung đột tên biến và khiến đoạn code khó đọc 
# Nếu 1 biến global tên time thì biến đó sẽ bị ghì đè
# Hàm tối ưu hơn os.mkdir() trong thư viện os: os.makedirs()

from storage.disk_management import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date 

raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"}, # Hợp lệ
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"}, # Sai ngày (Tháng 6 chỉ có 30 ngày -> ValueError)
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"} # Hợp lệ
]

success_count = 0

for file in raw_files:

    print(f"[TỆP TIN: {file['filename']}]")

    safe_create_dir("media_vault")

    blocks = calculate_disk_blocks(file['size_bytes'])

    upload_time = parse_and_inspect_date(file['upload_at'])

    if upload_time is None:
        print(f"Trạng thái phân loại: THẤT BẠI (Lỗi: Định dạng ngày upload '{file['upload_at']}' không tồn tại))\n")
        continue

    if file["filename"].endswith(".mp3"):
        type = "audio"
    else:
        type = "video"

    success_count += 1


    print(f"+ Dung lượng thực tế: {file['size_bytes']:,}")
    print(f"+ Số khối phân vùng (4KB Block): {blocks} Blocks")
    print(f"Trạng thái phân loại: HỢP LỆ (Lưu trữ vào thư mục '{type}')")


    print()

print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{len(raw_files)} tệp tin thành công. Hệ thống ổn định."
)