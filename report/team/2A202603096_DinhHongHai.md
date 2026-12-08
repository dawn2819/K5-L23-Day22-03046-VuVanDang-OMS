# Báo cáo cá nhân Day 22 OMS — Đinh Hồng Hải (`2A202603096`)

## Phần việc phụ trách

- **Vai trò:** Annotator 2, Kiểm chéo & Sửa nhãn trên CVAT local (`vtv24h`, `L2` — Ca sáng `class-a`).
- **Calibration & CVAT local (máy Hải):** Tham gia calibration 4 ảnh `d22_c01.jpg`–`d22_c04.jpg` và thao tác trên workspace CVAT cục bộ (`http://localhost:8080`, tài khoản `hai`) với 4 task `#27`–`#30`.
- **Gán nhãn lượt 1:**
  - OMS Job 2 (`d22_wa06.jpg`–`d22_wa10.jpg`, ảnh trống) và Job 4 (`d22_wa16.jpg`–`d22_wa20.jpg`, sửa `work_noisy.xml`).
  - Pose 17 Job 2 (`d22_wa08.jpg`, `d22_wa09.jpg`, `d22_wa13.jpg`, `d22_wa20.jpg`).
- **Gán độc lập lần 2:** OMS (`d22_wa11.jpg`, `d22_wa13.jpg`, `d22_wa15.jpg`) tại Task `#29`.
- **Kiểm chéo & tinh chỉnh:** Đối chiếu toàn bộ 20 ảnh trên nhánh `feat/day22-oms-hai`, bổ sung cờ `can_review=true`, siết mép box và rà soát Pose trước khi tích hợp vào `exports/after/` trên `main`.

## Đóng góp và kiểm chéo

- Hoàn thiện gán mới OMS cho `w06`–`w10` (bao gồm `child_seat` trống ở `w06`, `w07`, `w09` và hai vật thể `item` trên `w10`) và sửa lỗi prelabel nhóm `w16`–`w20`: đổi túi xách `d22_wa16.jpg` (`S3`) và balo đỏ `d22_wa19.jpg` (`S3`) từ `person` sang `item`; bổ sung `belt=not_fastened` ở `d22_wa19.jpg` (`S5`); bổ sung 3 box trẻ em (`age=child`, `can_review=true`) bị thiếu trên `d22_wa17.jpg` (`S3`), `d22_wa18.jpg` (`S3`) và `d22_wa20.jpg` (`S5`).
- Phát hiện và sửa đúng hướng nhiều lỗi ở phần gán chéo: mở rộng mép trái `person` `S3` trên `d22_wa01.jpg` (`xtl -> 96`), mở rộng `xbr=912` cho `person` `S5` trên `d22_wa03.jpg` ôm hết ống quần, đề xuất `belt=unknown` cho 2 ca khuất ngực (`d22_wa03.jpg` `S3` và `d22_wa11.jpg` `S5`), siết gọn box trẻ `d22_wa05.jpg` (`[196, 380, 345, 578]`, `occluded=0`), và gán chính xác khớp chân Pose `d22_wa13.jpg` (`S3`), Pose `d22_wa09.jpg` (`S5`) và Pose `d22_wa20.jpg` (`S5`).
- **Ca tiêu biểu đã giải quyết:** Trên `d22_wa16.jpg` (ảnh tối, độ sáng trung bình `0.057`), prelabel gắn sai đối tượng tối màu trên `S3` thành `person` (`age=adult`, `belt=fastened`). Qua kiểm tra tăng sáng nhận diện rõ quai túi xách độc lập nên chuyển về `item` (`seat=S3`) và giữ nguyên `child_seat` trống ở `S5`.

## Bằng chứng

- Ảnh & annotation liên quan: `d22_wa06.jpg`–`d22_wa10.jpg`, `d22_wa13.jpg` (`a227a59d85cedf62-p1`), `d22_wa16.jpg`, `d22_wa17.jpg` (`1de5b86e08166adf-b3`), `d22_wa18.jpg` (`a9386ad6dd959ee4-b3`), `d22_wa19.jpg`, `d22_wa20.jpg` (`693a2f20979fcd5f-p1`).
- Tệp kết quả & log: `exports/before/{oms,pose}.xml`, `exports/after/{oms,pose}.xml`, `qc/review_log.csv`, nhánh `origin/feat/day22-oms-hai` (`a423785`) và báo cáo nhóm `report/team/group_report.md`.
