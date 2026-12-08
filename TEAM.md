# Nhóm Day 22 OMS

## Thông tin nhóm

- Tên nhóm: vtv24h
- Level và ca: L2 — Ca sáng (`class-a`)
- Mã gói đề: `class-a-student` (`d22_wa01.jpg`–`d22_wa20.jpg`)
- URL fork: https://github.com/dawn2819/K5-L23-Day22-03046-VuVanDang-OMS

## Thành viên

| STT | Họ tên | MSSV | Vai trò và phần việc |
|---:|---|---|---|
| 1 | Vũ Văn Đằng | 2A202603046 | Trưởng nhóm, Kỹ thuật/Repo & Annotator 1: Setup fork/venv/pack & CVAT local cá nhân; gán lần 1 OMS nhóm `w01`–`w05` & `w11`–`w15` + Pose `w01, w03, w04, w05`; gán độc lập lần 2 OMS (`w08, w17`) & Pose (`w08, w13, w20`); kiểm chéo phần Hải; gộp XML của Đằng + Hải vào `exports/before/` và `exports/after/`, chạy `normalize`/`check`/`compare`/`strip-metadata`/`verify-submission`; báo cáo cá nhân `2A202603046_VuVanDang.md` & gắn tag `day22-submission`. |
| 2 | Đinh Hồng Hải | 2A202603096 | Annotator 2 & Kiểm chéo/Sửa nhãn: Calibration `d22_c01`–`d22_c04`; tự tạo task trên CVAT local cá nhân, gán lần 1 OMS nhóm `w06`–`w10` & `w16`–`w20` + Pose `w08, w09, w13, w20`; gán độc lập lần 2 OMS (`w11, w13, w15`); xuất XML gửi Đằng gộp; kiểm chéo phần Đằng; phối hợp đối chiếu 2 bản & sửa lại các ca lỗi trên CVAT local trước khi xuất `exports/after/`; báo cáo cá nhân `2A202603096_DinhHongHai.md`. |
| 3 | Bùi Thảo Linh | 2A202603093 | Phụ trách Report, QC 4 & Tổng hợp hồ sơ: Tham gia calibration nắm chuẩn seat map & guideline; chủ trì đối chiếu 2 lượt gán độc lập (5 OMS, 3 Pose) cùng kết quả checker; lập `qc/qc_form.csv` (8 mục) & `qc/review_log.csv`; biên soạn chính `report/team/group_report.md` (4 mục, kèm quyết định Release/Hold/Rework); kiểm tra nhất quán hồ sơ nộp & viết báo cáo cá nhân `2A202603093_BuiThaoLinh.md`. |
| 4 | | | |
| 5 | | | |

Giữ các cột của bảng để lệnh tự kiểm đối chiếu MSSV. Nhóm 4 người để trống hàng số 5. Mỗi thành viên nộp một [báo cáo cá nhân](report/team/MSSV_HoTen.md). Trưởng nhóm kiểm danh sách thành viên, báo cáo và tag trước khi nộp.

## Lưu ý quan trọng cho nhóm 3 người

> **Lưu ý từ `oms_lab/submission.py` (`_check_reports`) và `SUBMISSION.md`:**
> - Nhóm **3–5 người** được phép làm bài theo xác nhận của lớp (bảng trên gồm 3 thành viên; giữ trống hàng 4 và 5).
> - Tuy nhiên, mã kiểm tra cục bộ `python -m oms_lab verify-submission` (`oms_lab/submission.py`, dòng 63) mặc định vẫn kiểm điều kiện `len(roster) in {4, 5}`, nên sẽ báo lỗi số lượng thành viên khi chạy với 3 dòng. Không tự ý sửa `oms_lab/submission.py`; khi nộp bài cần lưu ý điểm này với Lab Coach hoặc dùng bản kiểm của ca nếu có.
> - Tên repo fork chuẩn theo [SUBMISSION.md](SUBMISSION.md#tên-repo-nộp) có dạng `K5-L2-DAY22-vtv24h-OMS` (hiện fork đang dùng tên `K5-L23-Day22-03046-VuVanDang-OMS` — kiểm tra lại với Coach xem có cần đổi tên repo hay giữ nguyên).
> - Nhóm sử dụng **CVAT local riêng trên máy từng người** (Đằng và Hải tự gán trên CVAT local của mình rồi xuất XML định dạng `CVAT for images 1.1` để gộp đủ 20 ảnh OMS và 8 ảnh Pose vào `exports/before/` và `exports/after/`). Luôn chạy `python -m oms_lab strip-metadata` trước khi stage/commit để xóa thẻ `<meta>` khỏi 4 XML nộp.
> - Tên tệp báo cáo cá nhân phải viết **không dấu, không khoảng trắng** đúng theo regex kiểm tra của `submission.py`: `2A202603046_VuVanDang.md`, `2A202603096_DinhHongHai.md`, `2A202603093_BuiThaoLinh.md`.

## Phân công chi tiết theo Checkpoint và CVAT

Cả 3 thành viên đọc kỹ [STUDENT_LAB.md](STUDENT_LAB.md), [docs/GUIDELINE.md](docs/GUIDELINE.md), [docs/DATA_USAGE.md](docs/DATA_USAGE.md) và [CHECKPOINTS.md](CHECKPOINTS.md) trước khi bắt đầu. Mã ảnh `w01`–`w20` của ca sáng (`class-a`) tương ứng `d22_wa01.jpg`–`d22_wa20.jpg`.

### 1. Tổng hợp phạm vi ảnh & Hồ sơ (CVAT local riêng từng người: 20 OMS + 8 Pose + Gán độc lập + Report/QC)

| Thành viên | OMS lần 1 trên CVAT local riêng (20 ảnh) | Pose 17 lần 1 trên CVAT local riêng (8 ảnh) | Gán độc lập lần 2 trên CVAT local riêng | QC, Gộp XML, Script & Báo cáo |
|---|---|---|---|---|
| **Vũ Văn Đằng** (`2A202603046`) | **Nhóm 1** (`w01`–`w05`, trống) + **Nhóm 3** (`w11`–`w15`, sửa `work_noisy.xml`) — *10 ảnh* | `w01, w03, w04, w05` — *4 ảnh* | **OMS**: `w08, w17` (*2 ảnh*)<br>**Pose**: `w08, w13, w20` (*3 ảnh*) | Setup fork/venv/pack & CVAT local cá nhân; **gộp XML của Đằng + Hải** vào `exports/before/` và `exports/after/`; chạy CLI (`normalize`, `check`, `compare`, `strip-metadata`, `verify-submission`); kiểm chéo phần Hải; tag `day22-submission`. |
| **Đinh Hồng Hải** (`2A202603096`) | **Nhóm 2** (`w06`–`w10`, trống) + **Nhóm 4** (`w16`–`w20`, sửa `work_noisy.xml`) — *10 ảnh* | `w08, w09, w13, w20` — *4 ảnh* | **OMS**: `w11, w13, w15` (*3 ảnh*) | Calibration cùng nhóm; tự tạo task & gán trên CVAT local cá nhân; xuất XML gửi Đằng gộp; kiểm chéo phần Đằng; sửa các box/pose lỗi thuộc phần mình trên CVAT local cho bản `exports/after/`; cung cấp ghi chú ca khó cho Linh. |
| **Bùi Thảo Linh** (`2A202603093`) | Không gán lượt 1 (giữ góc nhìn độc lập khi đối chiếu QC) | Không gán lượt 1 | — | Tham gia calibration thống nhất guideline; **đối chiếu độc lập 2 lượt gán** (5 OMS `w08, w11, w13, w15, w17` & 3 Pose `w08, w13, w20`); điền `qc/qc_form.csv` (8 mục) & `qc/review_log.csv`; **chủ trì viết `report/team/group_report.md`** (4 mục + quyết định Release/Hold/Rework) và rà soát toàn bộ bằng chứng nộp. |

*Nguyên tắc cân bằng, độc lập & gộp XML từ CVAT local riêng:*
- Hai thành viên gán nhãn chính (Đằng và Hải) chạy **CVAT local độc lập trên máy riêng**, mỗi người gán lần 1 đúng **5 ảnh trống + 5 ảnh sửa prelabel** và **4 ảnh Pose**.
- Vì làm trên CVAT local riêng nên bản gán lần 1 và lần 2 tự nhiên tách biệt, tuyệt đối không gửi/xem XML của nhau cho đến khi cả hai cùng xuất xong bản lượt 1 và lượt 2.
- Khi gộp ra `exports/before/oms.xml` và `exports/after/oms.xml`, **chỉ lấy đúng 10 `<image>` của Đằng (`w01`–`w05`, `w11`–`w15`) ghép với 10 `<image>` của Hải (`w06`–`w10`, `w16`–`w20`)** (không lấy nhầm ảnh prelabel chưa sửa ở nửa bên kia); tương tự gộp `4 + 4 = 8` `<image>` cho `pose.xml`.
- Thành viên phụ trách báo cáo & QC (Linh) giữ vai trò reviewer độc lập khi đối chiếu bản gộp và bản lượt 2, kiểm tra bằng chứng ảnh gốc và tổng hợp `qc_form.csv`, `review_log.csv`, `group_report.md`.

### 2. Kế hoạch phối hợp theo 4 Checkpoint (3–4 giờ)

| Mốc | Thời gian | Vũ Văn Đằng (`2A202603046`) | Đinh Hồng Hải (`2A202603096`) | Bùi Thảo Linh (`2A202603093`) | Sản phẩm đạt mốc |
|---|---|---|---|---|---|
| **CP1 — Setup & Calibration** | 0–45 phút | Fork/clone, tạo `.venv`, cài `requirements.txt`, chạy `pytest` & `preflight`, cài gói ảnh (`install-pack`), kiểm tra prelabel; mở CVAT local cá nhân, nạp `cvat_oms_labels.json` & `cvat_pose_labels.json`, upload ảnh phần Đằng (nếu upload đủ 20 ảnh để nạp `work_noisy.xml` thì chỉ làm `w01`–`w05`, `w11`–`w15`); làm calibration `d22_c01`–`d22_c04` cùng nhóm. | Mở CVAT local trên máy cá nhân, cài gói ảnh `class-a-student` để lấy đúng JPEG + `work_noisy.xml`, nạp `cvat_oms_labels.json` & `cvat_pose_labels.json`, upload ảnh phần Hải (`w06`–`w10`, `w16`–`w20` và Pose `w08, w09, w13, w20`); làm calibration `d22_c01`–`d22_c04` cùng nhóm. | Tham gia calibration 4 ảnh `d22_c01`–`d22_c04`, ghi chép biên bản thống nhất quy tắc nhóm, chuẩn bị khung tài liệu `qc/qc_form.csv`, `qc/review_log.csv` và `report/team/group_report.md` (điền trước mục *Seat map và bộ dữ liệu*). | Ghi chú calibration nhóm; `work/images.jsonl`, `qc/pack_manifest.jsonl`; CVAT local của Đằng và Hải sẵn sàng. |
| **CP2 — Gán lần đầu & Độc lập** | 45–150 phút | Trên CVAT local của Đằng: gán OMS `w01`–`w05` + sửa `w11`–`w15`, Pose `w01, w03, w04, w05`; tạo task riêng gán lần 2 OMS (`w08, w17`) & Pose (`w08, w13, w20`). Export XML phần Đằng, nhận XML phần Hải để **gộp thành `exports/before/oms.xml` (20 ảnh) & `exports/before/pose.xml` (8 ảnh)** và gửi bộ lượt 2 cho Linh. | Trên CVAT local của Hải: gán OMS `w06`–`w10` + sửa `w16`–`w20`, Pose `w08, w09, w13, w20`; tạo task riêng gán lần 2 OMS (`w11, w13, w15`). Export XML định dạng `CVAT for images 1.1` (cả lượt 1 và lượt 2) gửi cho Đằng & Linh sau khi cả hai bên gán xong. | Theo dõi tiến độ CP2, chuẩn bị bảng tổng hợp 5 ảnh OMS + 3 ảnh Pose gán 2 lần để đối chiếu ngay khi nhận đủ XML lượt 1 và lượt 2 từ Đằng và Hải. | `exports/before/oms.xml` (20 ảnh đã gộp), `exports/before/pose.xml` (8 ảnh đã gộp, đủ 17 ID/skeleton) và bộ XML lượt 2. |
| **CP3 — Review & Xuất bản cuối** | 150–210 phút | Chạy `normalize` + `check` trên `exports/before/`; kiểm chéo phần của Hải (`w06`–`w10`, `w16`–`w20`, Pose `w08, w09, w13, w20`); sửa phần của Đằng trên CVAT local, nhận XML đã sửa từ Hải để **gộp thành `exports/after/oms.xml` & `exports/after/pose.xml`**; chạy `normalize`, `check`, `compare`. | Kiểm chéo phần của Đằng (`w01`–`w05`, `w11`–`w15`, Pose `w01, w03, w04, w05`); mở ảnh gốc đối chiếu lỗi `ERROR` & cảnh báo `REVIEW` (`R_CHILD_REVIEW_FLAG`, `R_DUP_SEAT`, `R_BELT_OCC`, `R_SMALL_ITEM`, `R_SCOPE`/`UNCERTAIN_SCOPE`), sửa trên CVAT local phần của Hải rồi export lại XML gửi Đằng gộp bản `after`. | Chủ trì đối chiếu 2 bản gán độc lập (5 OMS, 3 Pose) và đầu ra `reports/before/` -> `reports/after/`; điền đủ 8 mục `qc/qc_form.csv` kèm bằng chứng ảnh/ID; ghi nhận mọi vấn đề, bất đồng & trạng thái vào `qc/review_log.csv`. | `exports/after/oms.xml`, `exports/after/pose.xml` qua schema (`0 ERROR`), `qc/qc_form.csv` (8 mục), `qc/review_log.csv`. |
| **CP4 — Báo cáo & Bàn giao** | 210–240 phút | Chạy `strip-metadata` & `verify-submission`; gửi log/lệnh chạy lại cho Linh; viết báo cáo cá nhân `report/team/2A202603046_VuVanDang.md`; kiểm tra `git status`, commit, tạo tag `day22-submission`, push và kiểm tra link fork public khi chưa đăng nhập. | Rà soát đối chiếu danh sách ca khó/bất đồng mình đã xử lý trong báo cáo nhóm; viết báo cáo cá nhân `report/team/2A202603096_DinhHongHai.md`; kiểm tra tên tệp và phần việc trên nhánh chuẩn bị nộp. | Hoàn thiện toàn bộ 4 mục trong `report/team/group_report.md` (Seat map & dữ liệu, Before/after & ca khó, QC & quyết định Release/Hold/Rework, Phân công & lệnh chạy lại); viết báo cáo cá nhân `report/team/2A202603093_BuiThaoLinh.md`; rà soát chéo toàn bộ bằng chứng giữa `qc_form.csv`, `review_log.csv`, `TEAM.md` và `group_report.md`. | `TEAM.md`, `report/team/group_report.md`, 3 báo cáo cá nhân, commit gắn tag `day22-submission` trên fork public và nộp URL lên LMS. |
