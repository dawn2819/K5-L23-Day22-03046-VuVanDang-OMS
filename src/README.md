# Mã bài làm (Bonus QC Tool — `src.qc_assist`)

Nhóm `vtv24h` xây dựng công cụ hỗ trợ kiểm tra chéo trong [src/qc_assist.py](qc_assist.py) kèm bộ kiểm thử ở [tests/test_qc_assist.py](../tests/test_qc_assist.py), tái sử dụng trực tiếp hàm ghép hộp, tính IoU, tính PCK và kiểm tra scope của `oms_lab`.

## Tính năng

1. `compare-passes`: Đối chiếu hai lượt gán độc lập (`exports/before` vs bản gán lần 2) trên cả OMS (phát hiện bỏ sót/thừa box, lệch `label`/`seat`/`age`/`belt`/`can_review`, lệch ngưỡng IoU 0,70/0,85) và Pose 17 (lệch `scope`, độ khớp trạng thái và PCK 5 px / 20 px), xuất `agreement_summary.json`, `disagreements.csv` và `agreement_report.html`.
2. `link-check`: Kiểm tra nhất quán liên kết giữa box `person` trong OMS và skeleton Pose 17 theo `(image_uid, seat)` cùng độ phủ `pose_required=true` trong manifest, phát hiện skeleton mồ côi (`ORPHAN_SKELETON`), trùng ghế (`AMBIGUOUS_DUP_SEAT`) và ca thiếu skeleton (`MISSING_SKELETON_CANDIDATE`), xuất `person_links.csv` và `link_summary.json`.

## Lệnh chạy lại và test

```powershell
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m src.qc_assist link-check --oms exports/before/oms.xml --pose exports/before/pose.xml --manifest work/images.jsonl --config config/lab.yaml --out reports/bonus_links
.\.venv\Scripts\python.exe -m src.qc_assist compare-passes --pass1 exports/before --pass2 exports/after --manifest work/images.jsonl --config config/lab.yaml --out reports/bonus_compare
```
