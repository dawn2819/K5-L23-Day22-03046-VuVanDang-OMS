# Báo cáo nhóm Day 22 OMS — Nhóm `vtv24h`

## Seat map và bộ dữ liệu

- **Level và ca học:** **`L2` — Ca sáng (`class-a`)**, mã gói đề **`class-a-student`** (20 ảnh bài làm `d22_wa01.jpg`–`d22_wa20.jpg`, kích thước `960×640`, SHA-256 lưu và xác thực trong [qc/pack_manifest.jsonl](../../qc/pack_manifest.jsonl)).
- **Quy trình phối hợp & phạm vi xử lý (CVAT local riêng trên từng máy):**
  - **Calibration (không nộp):** 4 ảnh `d22_c01.jpg`–`d22_c04.jpg` dùng để thống nhất quy tắc lớp, ghế, dây an toàn và Pose 17 trước khi gán.
  - **OMS (20 ảnh):** Đằng gán Pass 1 nửa ảnh `w01`–`w05` (ảnh trống) và `w11`–`w15` (sửa `work_noisy.xml`) trên CVAT `#47`; Hải gán Pass 1 nửa ảnh `w06`–`w10` (ảnh trống) và `w16`–`w20` (sửa `work_noisy.xml`) trên CVAT `#27`.
  - **Pose 17 (8 ảnh có `pose_required=true`):** Đằng gán `d22_wa01, d22_wa03, d22_wa04, d22_wa05` (`#48`); Hải gán `d22_wa08, d22_wa09, d22_wa13, d22_wa20` (`#28`).
  - **Gán độc lập lần 2 (task riêng không nạp nhãn chéo):** Đằng gán OMS `w08, w17` (`#49`) & Pose `w08, w13, w20` (`#50`, lưu tại `exports/dang_pass2/`); Hải gán OMS `w11, w13, w15` (`#29`).
- **Seat map áp dụng (`config/seat_maps/zoe_rear.json`, `id=zoe_rear_v1`):**
  - Camera hàng ghế sau Renault Zoe (`sviro_zoe_rear`): `S1` (ghế lái) và `S2` (ghế phụ) là **`not_present`** (tuyệt đối không gán).
  - Hàng sau có 3 chỗ **`observable`**: `S3` (trái ảnh), `S4` (giữa băng sau — trống trong toàn bộ 20 ảnh nhưng hợp lệ nếu hông nằm giữa), `S5` (phải ảnh). Vị trí ghế xác định theo vị trí hông trên bệ ghế.
- **Nguồn & giấy phép dữ liệu:** Tập **SVIRO** (*Synthetic Vehicle Interior Rear Seat Occupancy Dataset*, Renault Zoe RGB train, DFKI, `capture_kind=synthetic`), giấy phép **CC BY-NC-SA 4.0** (chi tiết tại [data/licenses/SVIRO.md](../../data/licenses/SVIRO.md) và [docs/DATA_USAGE.md](../../docs/DATA_USAGE.md)). Ảnh `.jpg` và prelabel chỉ giữ cục bộ, không commit/push lên repo.

## Before/after và ca khó

### 1. Kết quả trước/sau review (`reports/before/` → `reports/after/` & `reports/compare/compare.json`)

| Chỉ số | Prelabel gốc (`work_noisy.xml`, 10 ảnh) | Bản gộp `before` (CP2, 20 OMS / 8 Pose) | Bản chốt `after` (CP3, 20 OMS / 8 Pose) |
|---|---:|---:|---:|
| Số ảnh | 10 | 20 | 20 |
| Tổng số box OMS | 19 | 42 | 42 (`20 person`, `15 child_seat`, `7 item`) |
| Tổng số skeleton Pose 17 | 0 | 10 | 10 (`8 IN_SCOPE`, `2 UNCERTAIN_SCOPE`) |
| Số lỗi `ERROR` | **3** (`E_SEAT_LAYOUT`, 2× `E_SCHEMA`) | **0** | **0** |
| Số cảnh báo `REVIEW` | 1 (`R_DUP_SEAT`) | 10 (`4× R_CHILD_REVIEW_FLAG`, `4× R_PENDING`, `2× R_SCOPE`) | 10 (`8× R_PENDING`, `2× R_SCOPE`; **0 `R_CHILD_REVIEW_FLAG`**) |

> **Ghi chú đối chiếu tự động (`src.qc_assist compare-passes` giữa `exports/before` và `exports/after`):** So khớp `20` ảnh OMS (`42/42` box, tỷ lệ đồng thuận chính xác ban đầu `34/42 = 0.8095`) và `8` ảnh Pose (`10/10` skeleton), ghi nhận `13` sai khác đã được rà soát và chốt về `exports/after/` (`4` cờ `can_review` trẻ em, `2` ca `belt=unknown`, `2` tinh chỉnh box `w03 S5`/`w05 S3`, và `5` tinh chỉnh Pose).

### 2. Các lỗi nghiêm trọng đã xử lý từ `work_noisy.xml` (`w11`–`w20`)

- **Lỗi schema & layout (`ERROR`):**
  - `d22_wa11.jpg` (`865da63d190cf090-b1`): sửa `seat=S1` (`E_SEAT_LAYOUT`) về `seat=S3` và bổ sung box `person` (`adult`, `S5`) bị thiếu hoàn toàn.
  - `d22_wa12.jpg` (`aa8c7f45444d6f79-b2`) và `d22_wa19.jpg` (`d040befb22eec86a-b2`): bổ sung thuộc tính `belt` bị thiếu (`E_SCHEMA`).
- **Lỗi sai lớp (gắn vật thể thành `person` với `belt=fastened`):**
  - `d22_wa12.jpg` (`S5` thùng carton), `d22_wa16.jpg` (`S3` túi xách tối màu), `d22_wa19.jpg` (`S3` balo đỏ) → chuyển sang lớp `item`.
- **Lỗi trùng lặp (`R_DUP_SEAT`):**
  - `d22_wa14.jpg` (`S3`): xóa box `person` trùng bên trong `[4, 85, 420, 635]`, giữ box chuẩn `[0, 81, 424, 639]`.
- **Lỗi thiếu trẻ em / sai tuổi / thiếu `child_seat` (nguy cơ Rework nếu bỏ sót):**
  - Bổ sung 4 box trẻ em (`person`, `age=child`, `can_review=true`) bị thiếu: `d22_wa13.jpg` (`S3`), `d22_wa17.jpg` (`S3`), `d22_wa18.jpg` (`S3`), `d22_wa20.jpg` (`S5`).
  - `d22_wa15.jpg` (`S5`): sửa `age=adult` → `age=child`, bật `can_review=true`, và bổ sung box `child_seat` bị thiếu trên `S5`.

### 3. Bất đồng kiểm chéo khi gộp 2 nhánh (`dang/pass1` + `feat/day22-oms-hai`) và ca `UNCERTAIN_SCOPE`

- **Khôi phục đối tượng bị sót & xử lý lệch Pose khi tích hợp 2 nhánh:**
  - `d22_wa13.jpg` (`S5` — đối chiếu trực quan với ghế trống `wa14`): phát hiện nhánh `feat/day22-oms-hai` bỏ sót **túi đen thứ 2** nằm khuất phía sau túi trắng (`a227a59d85cedf62-b4`, `[495, 332, 588, 474]`, `occluded=1`), nên khôi phục đủ **2 box `item`** trên `S5` (nâng tổng lên `42` box và `7` `item`). Ngược lại, dùng skeleton `a227a59d85cedf62-p1` của Hải cho `d22_wa13.jpg` (`S3`) vì 4 mốc chân (`ID 14–17`) bám đúng hai chân trẻ.
  - `d22_wa08.jpg` (`S5` Pose): ở nhánh Hải, khuỷu tay phải ảnh (`ID 8` tại `802, 412`) bị lệch khỏi tay áo đỏ ~55 px; đã lấy skeleton `2e0451039b057f52-p2` từ Pass 2 của Đằng (`ID 8 = 859, 384`, `ID 10 = 890, 504`) bám đúng tay áo và cổ tay.
  - `d22_wa01.jpg` & `d22_wa04.jpg` (Pose `S3`): giữ skeleton của Đằng (`4dd4babc76e23466-p1` giữ 2 gối `ID 14–15` nhìn thấy; `7fceb871ac636a18-p1` giữ đúng cổ chân `ID 16–17` và mắt `ID 1–2`).
- **Thống nhất `belt`, biên box & `can_review`:**
  - `d22_wa03.jpg` (`S3`) & `d22_wa11.jpg` (`S5`): chốt `belt=unknown` (tổng toàn bộ `after`: `15 not_fastened`, `5 unknown`) vì người `wa03 S3` cúi gập mặt che ngực và người `wa11 S5` quay ngang hướng cửa phải che vùng ngực.
  - `d22_wa03.jpg` (`S5`): giữ `xbr=912` để ôm đủ ống quần ở góc phải dưới; `d22_wa05.jpg` (`S3`): siết box trẻ về `[196, 380, 345, 578]`, `occluded=0` khớp đầu và tất trắng trong nôi; `d22_wa09.jpg` (`S5`): siết `ytl=265`; `d22_wa10.jpg` (`S5`): siết `ybr=550`.
  - Bật `can_review=true` cho toàn bộ **8/8** box `child` (`w04, w05, w08, w13, w15, w17, w18, w20`), khử toàn bộ `4` cảnh báo `R_CHILD_REVIEW_FLAG` từ bản `before`.
- **2 ca Pose `UNCERTAIN_SCOPE` (`R_SCOPE`) có bằng chứng xác nhận:**
  1. **`d22_wa03.jpg` (`9a8d59567e9aa209-p1`, ghế `S3`):** Người lớn cúi gập sâu sát mép trái ảnh (`5 visible`, `8 occluded`, `4 outside`, có mốc đầu `occluded`); `visible = 5 < 6`.
  2. **`d22_wa05.jpg` (`ccd364e53932983f-p1`, ghế `S3`):** Ảnh rất tối (`mean=0.038`), trẻ sơ sinh nằm ngửa quay ngược trong nôi chỉ thấy rõ **4/17 mốc `visible`** (hai gối `ID 14–15` và hai cổ chân tất trắng `ID 16–17`) cùng 13 mốc thân/đầu ước lượng `occluded` (`head_ok=True`, `visible = 4 < 6`). Theo [docs/GUIDELINE.md](../../docs/GUIDELINE.md), giữ nguyên cả hai box OMS và ghi `confirmed` trong `qc/review_log.csv`.

## QC và quyết định bàn giao

- **Liên kết hồ sơ QC:**
  - Phiếu QC 4 (8 mục `yes` kèm bằng chứng cụ thể): [qc/qc_form.csv](../../qc/qc_form.csv)
  - Nhật ký review (20 dòng bao phủ toàn bộ 20 ảnh `d22_wa01`–`d22_wa20`): [qc/review_log.csv](../../qc/review_log.csv)
- **Đề xuất quyết định bàn giao:** **`Release`** *(kèm lưu ý hành chính 3 thành viên bên dưới)*.
  - **Căn cứ kỹ thuật đạt `Release`:**
    1. Toàn bộ `20` ảnh OMS (`42` box: `12 adult`, `8 child`, `15 child_seat`, `7 item`) và `8` ảnh Pose (`10` skeleton đủ 17 ID theo quy ước chẵn=phải ảnh / lẻ=trái ảnh) đạt **`0 ERROR`** ở `oms_lab check --fail-on-confirmed-errors` và **`10 LINKED_OK`** (`has_blocking_errors=false`) ở `src.qc_assist link-check`.
    2. Toàn bộ `8/8` trẻ em có box chính xác, `age=child`, `can_review=true`; `0` lỗi bỏ sót trẻ, `0` lỗi nhầm lớp vật thể hay `S1/S2`.
    3. `8/8` mục `qc/qc_form.csv` đạt `yes`, `0` thẻ `<meta>` trong cả 4 XML nộp, mọi bất đồng giữa 2 nhánh và `2` ca `R_SCOPE` đều có bằng chứng trực quan rõ ràng.
  - **Lưu ý trình Lab Coach:** Nhóm `vtv24h` có **3 thành viên** theo xác nhận của lớp (xem [TEAM.md](../../TEAM.md)), trong khi `oms_lab/submission.py` mặc định kiểm `len(roster) in {4, 5}` nên `verify-submission` sẽ dừng ở bước kiểm số dòng `TEAM.md` (nhóm giữ nguyên mã nguồn `oms_lab/submission.py`, không chỉnh sửa).

## Phân công, công cụ Bonus và lệnh chạy lại

- **Phân công chi tiết:** Xem [TEAM.md](../../TEAM.md) và 3 báo cáo cá nhân:
  - [2A202603046_VuVanDang.md](2A202603046_VuVanDang.md)
  - [2A202603096_DinhHongHai.md](2A202603096_DinhHongHai.md)
  - [2A202603093_BuiThaoLinh.md](2A202603093_BuiThaoLinh.md)
- **Công cụ Bonus (`src/qc_assist.py`):** Bổ sung tại [src/qc_assist.py](../../src/qc_assist.py) và 4 unit test trong [tests/test_qc_assist.py](../../tests/test_qc_assist.py) (hướng dẫn chạy ở [src/README.md](../../src/README.md)): hỗ trợ `link-check` liên kết OMS ↔ Pose qua `(image_uid, seat)` và `compare-passes` xuất `disagreements.csv` + báo cáo HTML đối chiếu hai lượt/hai nhánh.
- **Lệnh chạy lại kiểm tra (PowerShell, tại gốc repo trong `.venv`, sau khi đặt thư mục gói `class-a-student` cạnh repo hoặc chỉ định đường dẫn `--pack` tương ứng):**

```powershell
.\.venv\Scripts\Activate.ps1
python -m pytest -v
python -m oms_lab preflight --config config/lab.yaml
python -m oms_lab install-pack --pack "..\class-a-student"
python -m oms_lab normalize --input data/prelabels/work_noisy.xml --manifest work/images.jsonl --out work/noisy
python -m oms_lab check --input work/noisy --out reports/noisy --config config/lab.yaml
python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml --fail-on-confirmed-errors
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare
python -m src.qc_assist link-check --oms exports/after/oms.xml --pose exports/after/pose.xml --manifest work/images.jsonl --config config/lab.yaml --out reports/link_after
python -m src.qc_assist compare-passes --pass1 exports/before --pass2 exports/after --manifest work/images.jsonl --config config/lab.yaml --out reports/pass1_vs_after
python -m oms_lab strip-metadata --root .
python -m oms_lab verify-submission --root . --config config/lab.yaml
```
