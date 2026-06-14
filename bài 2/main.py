from storage.manager import calculate_disk_blocks
from storage.helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

raw_files = [
    {
        "filename": "pod_ep1.mp3",
        "size_bytes": 4500, 
        "duration_sec": 180, 
        "upload_at": "2026-06-10"
    },
    {
        "filename": "movie_trailer.mp4",
        "size_bytes": 105000,
        "duration_sec": 145, 
        "upload_at": "2026-06-31"
    },
    {
        "filename": "clip_short.mp4",
        "size_bytes": 8200, 
        "duration_sec": 15, 
        "upload_at": "2026-05-15"
    }
]

print("===== RIKKEI MEDIA =====")

safe_create_dir("media_vault")

success = 0

for f in raw_files:
    upload_date = parse_and_inspect_date(f["upload_at"])

    print("\nTệp:", f["filename"])

    if upload_date is None:
        print("❌ Ngày upload không hợp lệ")
        continue

    blocks = calculate_disk_blocks(f["size_bytes"])

    print("Dung lượng:", f["size_bytes"], "Bytes")
    print("Số block:", blocks)

    if f["filename"].endswith(".mp3"):
        folder = "audio"
    else:
        folder = "video"

    safe_create_dir("media_vault/" + folder)

    print("lưu vào thư mục", folder)
    success += 1

print("\nHoàn thành", success, "/", len(raw_files), "tệp")