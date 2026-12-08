# Báo cáo nhóm Day 22 OMS — Nhóm `vtv24h`

## Seat map và bộ dữ liệu

- **Ca học & mã gói:** Ca sáng **`class-a`**, mã gói **`class-a-student`** (20 ảnh bài làm `d22_wa01.jpg`–`d22_wa20.jpg`, kích thước `960×640`, SHA-256 đã xác thực và lưu trong `qc/pack_manifest.jsonl`).
- **Phạm vi xử lý:**
  - **Calibration (không nộp):** 4 ảnh `d22_c01.jpg`–`d22_c04.jpg` dùng để thống nhất quy tắc lớp, ghế, dây an toàn và pose 17 điểm trong nhóm.
  - **OMS (20 ảnh):** 10 ảnh trống (`w01`–`w10`, `prelabel=none`) vẽ mới hoàn toàn; 10 ảnh prelabel lỗi (`w11`–`w20`, `prelabel=noisy` từ `work_noisy.xml`) được kiểm ảnh và sửa toàn diện.
  - **Pose 17 (8 ảnh có `pose_required=true`):** `d22_wa01.jpg`, `d22_wa03.jpg`, `d22_wa04.jpg`, `d22_wa05.jpg`, `d22_wa08.jpg`, `d22_wa09.jpg`, `d22_wa13.jpg`, `d22_wa20.jpg`.
  - **Gán độc lập lần 2 (task riêng trên CVAT):** 5 ảnh OMS (`w08`, `w11`, `w13`, `w15`, `w17`) tại Task `#29` và 3 ảnh Pose (`w08`, `w13`, `w20`) tại Task `#30`.
- **Seat map áp dụng (`config/seat_maps/zoe_rear.json`, `id=zoe_rear_v1`):**
  - Camera hàng ghế sau Renault Zoe (`sviro_zoe_rear`): `S1` (ghế lái) và `S2` (ghế phụ) có trạng thái **`not_present`** (không quan sát được, tuyệt đối không gán).
  - Hàng sau có 3 chỗ **`observable`**: `S3` (trái ảnh), `S4` (giữa băng sau — trống trong toàn bộ 20 ảnh nhưng vẫn là ghế hợp lệ), `S5` (phải ảnh). Vị trí ghế xác định theo vị trí hông trên bệ ghế.
- **Nguồn & giấy phép dữ liệu:** Tập dữ liệu **SVIRO** (*Synthetic Vehicle Interior Rear Seat Occupancy Dataset*, Renault Zoe RGB train, DFKI, `capture_kind=synthetic`), giấy phép **CC BY-NC-SA 4.0** (chi tiết tại `data/licenses/SVIRO.md` và `docs/DATA_USAGE.md`). Ảnh lớp và prelabel chỉ lưu cục bộ trên máy làm bài, không đưa lên fork public.

## Before/after và ca khó

### 1. Kết quả trước/sau review (`reports/before/` → `reports/after/` & `reports/compare/compare.json`)

| Chỉ số | Prelabel gốc (`work_noisy.xml`, 10 ảnh) | Bản `before` (20 OMS / 8 Pose) | Bản `after` (20 OMS / 8 Pose) |
|---|---:|---:|---:|
| Số ảnh | 10 | 20 | 20 |
| Tổng số box OMS | 19 | 41 | 41 |
| Tổng số skeleton Pose 17 | 0 | 10 | 10 |
| Số lỗi `ERROR` | **3** (`E_SEAT_LAYOUT`, 2× `E_SCHEMA`) | **0** | **0** |
| Số cảnh báo `REVIEW` | 1 (`R_DUP_SEAT`) | 9 (8× `R_CHILD_REVIEW_FLAG`, 1× `R_SCOPE`) | 9 (8× `R_PENDING`, 1× `R_SCOPE`) |

### 2. Các lỗi nghiêm trọng đã xử lý từ `work_noisy.xml` (`w11`–`w20`)

- **Lỗi schema & layout (`ERROR`):**
  - `d22_wa11.jpg` (`865da63d190cf090-b1`): sửa `seat=S1` (`E_SEAT_LAYOUT`) về `seat=S3` và bổ sung box `person` (`adult`, `S5`) bị thiếu hoàn toàn.
  - `d22_wa12.jpg` (`aa8c7f45444d6f79-b2`) và `d22_wa19.jpg` (`d040befb22eec86a-b2`): bổ sung thuộc tính `belt` bị thiếu (`E_SCHEMA`).
- **Lỗi sai lớp (gắn vật thể thành `person` với `belt=fastened`):**
  - `d22_wa12.jpg` (`S5` thùng carton), `d22_wa16.jpg` (`S3` túi xách tối màu), `d22_wa19.jpg` (`S3` balo đỏ) → chuyển toàn bộ sang lớp `item`.
- **Lỗi trùng lặp (`R_DUP_SEAT`):**
  - `d22_wa14.jpg` (`S3`): xóa box `person` trùng bên trong `[4, 85, 420, 635]`, giữ box chuẩn `[0, 81, 424, 639]`.
- **Lỗi thiếu trẻ em / sai tuổi / thiếu `child_seat` (nguy cơ Rework nếu bỏ sót):**
  - Bổ sung 4 box trẻ em (`person`, `age=child`, `can_review=true`) bị thiếu trong prelabel: `d22_wa13.jpg` (`S3`), `d22_wa17.jpg` (`S3`), `d22_wa18.jpg` (`S3`), `d22_wa20.jpg` (`S5`).
  - `d22_wa15.jpg` (`S5`): sửa `age=adult` → `age=child`, bật `can_review=true`, và bổ sung box `child_seat` bị thiếu trên `S5`.

### 3. Bất đồng 2 lượt, tinh chỉnh trực quan và ca Pose chưa đủ scope

- **Điều chỉnh từ đối chiếu 2 lượt (`w08, w11, w13, w15, w17` OMS; `w08, w13, w20` Pose) và kiểm chéo overlay:**
  - `d22_wa01.jpg`: mở rộng mép trái box `S3` (`xtl`: `100 → 96`) ôm hết ngón tay; chỉnh 4 mốc pose `S3` (`ID 1, 2, 10, 11`).
  - `d22_wa05.jpg`: ảnh rất tối (`mean=0.038`), tăng sáng kiểm tra xác nhận trẻ sơ sinh nằm trong nôi quay ngược trên `S3`; siết box trẻ về `[196, 380, 345, 578]`.
  - `d22_wa08.jpg`: chỉnh mốc khuỷu/cổ tay phải ảnh (`ID 8, 10`) trên pose `S5` về đúng trục tay áo đỏ và chỉnh cổ tay/cổ chân (`ID 10, 16`) trên pose `S3`.
  - `d22_wa09.jpg`: xác nhận có `child_seat` trống trong vùng tối `S3`; siết `ytl` box `person` `S5` (`246 → 265`) và chỉnh `ID 11` cổ tay trái ảnh pose `S5` về `(550, 595)`.
  - `d22_wa10.jpg`: siết `ybr` balo `S5` (`574 → 550`) tránh ôm bóng sàn.
  - `d22_wa13.jpg` & `d22_wa20.jpg`: chỉnh các mốc mắt/mũi/cổ chân (`w13`: `ID 1, 2, 3, 16, 17`; `w20`: `ID 17`) về đúng tâm khớp trong ngưỡng `±5 px`.
  - Bật `can_review=true` cho toàn bộ 8/8 box `child` xác nhận (`w04, w05, w08, w13, w15, w17, w18, w20`) để khử toàn bộ `R_CHILD_REVIEW_FLAG` từ bản `before`.
- **Ca Pose `UNCERTAIN_SCOPE` có bằng chứng (`R_SCOPE`):**
  - **`d22_wa05.jpg` (`ccd364e53932983f-p1`, ghế `S3`):** Trẻ sơ sinh nằm trong nôi quay ngược ở bối cảnh rất tối (`mean=0.038`). Chỉ có **4/17 mốc `visible`** (hai gối `ID 14, 15` và hai cổ chân tất trắng `ID 16, 17`); đầu có căn cứ viền tối trong khung (`ID 1` đánh dấu `occluded` tại `(232, 545)`), vai/hông `occluded`, tay và mắt/tai không suy được nên đặt `outside=1`. Theo `docs/GUIDELINE.md`, ca này thuộc **`UNCERTAIN_SCOPE`** (`head_ok=True`, `visible=4 < 6`): giữ nguyên box OMS của trẻ và ghi nhận `confirmed` trong `qc/review_log.csv` để Coach đối chiếu tay.

## QC và quyết định bàn giao

- **Liên kết hồ sơ QC:**
  - Phiếu QC 4 (8 mục, đầy đủ `yes` + bằng chứng ảnh/ID + người kiểm): [qc/qc_form.csv](../../qc/qc_form.csv)
  - Nhật ký review (17 dòng ghi nhận đầy đủ lỗi prelabel, `R_CHILD_REVIEW_FLAG`, bất đồng 2 lượt và `R_SCOPE`): [qc/review_log.csv](../../qc/review_log.csv)
- **Đề xuất quyết định bàn giao:** **`Release`** *(lưu ý điều kiện hành chính bên dưới)*.
  - **Căn cứ kỹ thuật đạt `Release`:**
    1. Toàn bộ 20 ảnh OMS (41 box gồm 12 `adult`, 8 `child`, 15 `child_seat`, 6 `item`) và 8 ảnh Pose (10 skeleton, đủ 17 ID/skeleton, đúng quy ước chẵn=phải ảnh / lẻ=trái ảnh) đều đạt **0 `ERROR`** trên `oms_lab check --fail-on-confirmed-errors`.
    2. Toàn bộ 8/8 trường hợp trẻ em (kể cả trẻ trong ảnh tối `w05` và 4 trẻ thiếu ở prelabel `w13, w17, w18, w20`) đều có box sát vật thể, `age=child`, `can_review=true`; 0 trường hợp trẻ bị bỏ sót hoặc gán nhầm thành `adult`.
    3. 8/8 mục trong `qc/qc_form.csv` đạt `yes` có bằng chứng; mọi bất đồng từ 2 lượt gán độc lập đã được chốt về bản `exports/after/`; ca duy nhất `R_SCOPE` (`d22_wa05.jpg`) đã có bằng chứng trực quan và lý do rõ ràng.
  - **Lưu ý trình Lab Coach:** Nhóm `vtv24h` gồm **3 thành viên** theo xác nhận của lớp (xem `TEAM.md`), trong khi `oms_lab/submission.py` mặc định kiểm `len(roster) in {4, 5}` (nhóm không sửa mã checker).

## Phân công và lệnh chạy lại

- **Phân công chi tiết:** Xem [TEAM.md](../../TEAM.md) và 3 báo cáo cá nhân:
  - [2A202603046_VuVanDang.md](2A202603046_VuVanDang.md)
  - [2A202603096_DinhHongHai.md](2A202603096_DinhHongHai.md)
  - [2A202603093_BuiThaoLinh.md](2A202603093_BuiThaoLinh.md)
- **Các task đã đồng bộ trên CVAT cục bộ (`http://localhost:8080`):**
  - Task `#27` (`class-a-vtv24h-OMS`, 20 ảnh, 4 jobs `#27`–`#30`)
  - Task `#28` (`class-a-vtv24h-Pose`, 8 ảnh, 2 jobs `#31`–`#32`)
  - Task `#29` (`class-a-vtv24h-OMS-Indep`, 5 ảnh, 1 job `#33`)
  - Task `#30` (`class-a-vtv24h-Pose-Indep`, 3 ảnh, 1 job `#34`)
- **Lệnh chạy lại kiểm tra (PowerShell, tại gốc repo trong `.venv`):**

```powershell
.\.venv\Scripts\Activate.ps1
python -m oms_lab preflight --config config/lab.yaml
python -m oms_lab install-pack --pack ".."
python -m oms_lab normalize --input data/prelabels/work_noisy.xml --manifest work/images.jsonl --out work/noisy
python -m oms_lab check --input work/noisy --out reports/noisy --config config/lab.yaml
python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml --fail-on-confirmed-errors
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare
python -m oms_lab strip-metadata
python -m oms_lab verify-submission
```
