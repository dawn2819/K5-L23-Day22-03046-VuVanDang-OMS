# Báo cáo nhóm Day 22 OMS — Nhóm `vtv24h`

## Seat map và bộ dữ liệu

- **Level và ca**: L2 — Ca sáng (`class-a`)
- **Mã gói đề**: `class-a-student` (`d22_wa01.jpg`–`d22_wa20.jpg`, gồm 20 ảnh OMS và 8 ảnh Pose `w01, w03, w04, w05, w08, w09, w13, w20`).
- **Công cụ gán nhãn**: CVAT local (CVAT for images 1.1).
- **Seat map áp dụng**: `config/seat_maps/zoe_rear.json` (`id: zoe_rear_v1`, camera hàng sau Renault Zoe; `S1`, `S2` là `not_present`; `S3` trái ảnh, `S4` giữa, `S5` phải ảnh là `observable`).
- **Giấy phép dữ liệu**: SVIRO (`CC BY-NC-SA 4.0`, DFKI, ảnh render tổng hợp `capture_kind=synthetic`; chi tiết trong `data/licenses/SVIRO.md`).

## Before/after và ca khó

`<Điền sau CP3: tổng hợp số liệu before vs after từ reports/compare/compare.json, các bất đồng ở 5 ảnh OMS (w08, w11, w13, w15, w17) & 3 ảnh Pose (w08, w13, w20), cách reviewer xử lý và các ca pose chưa đủ scope (UNCERTAIN_SCOPE) kèm tên ảnh/mã annotation>`

## QC và quyết định bàn giao

- **Phiếu QC 4**: [qc/qc_form.csv](../../qc/qc_form.csv)
- **Review log**: [qc/review_log.csv](../../qc/review_log.csv)
- **Quyết định đề xuất**: `<Chọn Release / Hold / Rework kèm căn cứ từ kết quả check sau review, tỷ lệ lỗi và bằng chứng đối chiếu ảnh>`

## Phân công và lệnh chạy lại

- **Bảng phân công**: [TEAM.md](../../TEAM.md)
- **Lệnh chuẩn hóa, kiểm tra và kiểm bài nộp** (chạy từ gốc repo trong `.venv`):

```powershell
python -m pytest -q
python -m oms_lab preflight --config config/lab.yaml
python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml --fail-on-confirmed-errors
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare
python -m oms_lab strip-metadata
python -m oms_lab verify-submission
python -m src.qc_assist link-check --oms exports/after/oms.xml --pose exports/after/pose.xml --manifest work/images.jsonl --config config/lab.yaml --out reports/bonus_links
python -m src.qc_assist compare-passes --pass1 exports/before --pass2 exports/after --manifest work/images.jsonl --config config/lab.yaml --out reports/bonus_compare
```

## Công cụ Bonus (`src/qc_assist.py`)

- Nhóm bổ sung công cụ kiểm tra tự động trong [src/qc_assist.py](../../src/qc_assist.py) kèm 4 unit test trong [tests/test_qc_assist.py](../../tests/test_qc_assist.py) (xem chi tiết lệnh chạy tại [src/README.md](../../src/README.md)).
- `link-check` kiểm tra khóa liên kết `(image_uid, seat)` giữa `person` box và Pose 17 skeleton cùng độ phủ `pose_required=true` của manifest; `compare-passes` đối chiếu hai bản XML (ví dụ lượt 1 vs lượt 2 ở CP3 hoặc `before` vs `after`) về lệch nhãn, thuộc tính, ngưỡng IoU và PCK/scope để xuất CSV hỗ trợ đối chiếu nhanh vào `qc/review_log.csv`.
