# Báo cáo cá nhân Day 22 OMS — Bùi Thảo Linh (`2A202603093`)

## Phần việc phụ trách

- **Vai trò:** Phụ trách QC 4, Reviewer độc lập & Tổng hợp hồ sơ báo cáo nhóm (`vtv24h`, `L2` — Ca sáng `class-a`).
- **Calibration & quy ước:** Tham gia calibration `d22_c01.jpg`–`d22_c04.jpg`, tổng hợp quy tắc seat map `zoe_rear_v1`, quy ước `belt` (`not_fastened` vs `unknown`), cờ `can_review` cho `age=child` và tiêu chí scope Pose 17 (`UNCERTAIN_SCOPE`).
- **Đối chiếu & QC:** Chủ trì đối chiếu kết quả 2 nhánh (`dang/pass1` và `feat/day22-oms-hai`) cùng đầu ra `oms_lab` (`reports/before/` → `reports/after/`) và `src.qc_assist`; hoàn thiện `qc/qc_form.csv` (8 mục) và `qc/review_log.csv` (20 dòng).
- **Báo cáo nhóm:** Biên soạn [report/team/group_report.md](group_report.md) (4 mục, bảng so sánh `work_noisy` / `before` / `after`, phân tích sai khác 2 nhánh, 2 ca `UNCERTAIN_SCOPE` và đề xuất quyết định `Release`).

## Đóng góp và kiểm chéo

- Rà soát chéo toàn bộ 20 ảnh OMS (42 box) và 8 ảnh Pose (10 skeleton) giữa bản `before` và bản `after`, bảo đảm `0` lỗi `ERROR`, xử lý dứt điểm toàn bộ `4` cảnh báo `R_CHILD_REVIEW_FLAG` (chuyển đủ `8/8` box `child` sang `can_review=true`) và xác thực `10/10` liên kết `(image_uid, seat)` giữa `pose.xml` và `oms.xml`.
- Kiểm tra tính nhất quán bằng chứng giữa `qc/qc_form.csv`, `qc/review_log.csv`, `TEAM.md` và `report/team/group_report.md`, xác nhận các ca xử lý bất đồng khi tích hợp 2 nhánh (khôi phục túi đen thứ 2 trên `w13 S5`, giữ Pose chuẩn `w01`/`w04`/`w08 S5`, thống nhất `belt=unknown` trên `w03 S3` & `w11 S5`).
- **Ca tiêu biểu đã giải quyết:** Đối chiếu 2 ca `R_SCOPE` (`UNCERTAIN_SCOPE`) trên `d22_wa03.jpg` (`S3`, `5 visible`) và `d22_wa05.jpg` (`S3`, trẻ sơ sinh trong nôi tối `4 visible` + `13 occluded`), giữ trung thực box OMS và ghi đầy đủ bằng chứng vào `qc/review_log.csv` cùng `group_report.md`.

## Bằng chứng

- Tệp QC & báo cáo: `qc/qc_form.csv` (8/8 mục `yes`), `qc/review_log.csv` (20 dòng trạng thái `fixed`/`confirmed`), `report/team/group_report.md`, `TEAM.md`.
- Ảnh kiểm chéo tiêu biểu: `d22_wa01.jpg`, `d22_wa03.jpg`, `d22_wa05.jpg`, `d22_wa08.jpg`, `d22_wa09.jpg`, `d22_wa11.jpg`, `d22_wa13.jpg`, `d22_wa20.jpg`.

## Ghi chú nộp bài

- Đã rà soát lần cuối hồ sơ nộp (TEAM.md, QC, báo cáo nhóm, exports); lưu ý nhóm 3 thành viên nên `verify-submission` báo yêu cầu 4–5 người, đã ghi trong TEAM.md để báo Lab Coach.
