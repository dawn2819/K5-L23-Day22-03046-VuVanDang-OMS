# Báo cáo cá nhân Day 22 OMS — Bùi Thảo Linh (`2A202603093`)

## Phần việc phụ trách

- **Vai trò:** Phụ trách QC 4, Reviewer độc lập & Tổng hợp hồ sơ báo cáo nhóm.
- **Calibration & quy ước:** Tham gia calibration `d22_c01.jpg`–`d22_c04.jpg`, tổng hợp quy tắc seat map `zoe_rear_v1`, quy ước `belt`, cờ `can_review` cho `age=child` và tiêu chí scope Pose 17.
- **Đối chiếu & QC:** Chủ trì đối chiếu 2 lượt gán độc lập (5 ảnh OMS `w08, w11, w13, w15, w17` và 3 ảnh Pose `w08, w13, w20`) cùng đầu ra checker `reports/before/` → `reports/after/`; lập đầy đủ `qc/qc_form.csv` (8 mục) và `qc/review_log.csv` (17 mục).
- **Báo cáo nhóm:** Biên soạn chính `report/team/group_report.md` (4 mục, bảng so sánh before/after, phân tích ca khó/UNCERTAIN_SCOPE và đề xuất quyết định `Release`).

## Đóng góp và kiểm chéo

- Rà soát chéo toàn bộ 20 ảnh OMS (41 box) và 8 ảnh Pose (10 skeleton) giữa bản `before` và bản `after`, bảo đảm 0 lỗi `ERROR`, xử lý dứt điểm 8/8 cảnh báo `R_CHILD_REVIEW_FLAG` (chuyển sang bật `can_review=true` cho toàn bộ box `child` xác nhận) và kiểm khớp thuộc tính `seat` giữa `pose.xml` và `oms.xml`.
- Kiểm tra tính nhất quán bằng chứng giữa `qc/qc_form.csv`, `qc/review_log.csv`, `TEAM.md` và `report/team/group_report.md`, bảo đảm mọi quyết định về `belt` (`not_fastened` vs `unknown`) và `occluded` đều khớp ảnh gốc.
- **Ca tiêu biểu đã giải quyết:** Đối chiếu ca `d22_wa05.jpg` (`R_SCOPE` / `UNCERTAIN_SCOPE` trên trẻ sơ sinh trong nôi tối `S3`, 4/17 điểm `visible` + mốc đầu `occluded`) và đối chiếu 2 lượt Pose trên `d22_wa08.jpg` (`S5`), `d22_wa13.jpg` (`S3`), `d22_wa20.jpg` (`S5`), chốt tọa độ khớp chuẩn và ghi bằng chứng chi tiết trong `qc/review_log.csv` và `group_report.md`.

## Bằng chứng

- Tệp QC & báo cáo: `qc/qc_form.csv` (8/8 mục `yes`), `qc/review_log.csv` (17 dòng trạng thái `fixed`/`confirmed`), `report/team/group_report.md`, `TEAM.md`.
- Ảnh kiểm chéo tiêu biểu: `d22_wa05.jpg`, `d22_wa08.jpg`, `d22_wa09.jpg`, `d22_wa11.jpg`, `d22_wa13.jpg`, `d22_wa15.jpg`, `d22_wa17.jpg`, `d22_wa20.jpg`.
