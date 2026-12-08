# Báo cáo cá nhân Day 22 OMS — Đinh Hồng Hải (`2A202603096`)

## Phần việc phụ trách

- **Vai trò:** Annotator 2, Kiểm chéo & Sửa nhãn trên CVAT.
- **Calibration & CVAT:** Tham gia calibration 4 ảnh `d22_c01.jpg`–`d22_c04.jpg` và thao tác trên workspace CVAT cục bộ (`http://localhost:8080`, tài khoản `hai`) với 4 task `#27`–`#30`.
- **Gán nhãn lượt 1:**
  - OMS Job 2 (`d22_wa06.jpg`–`d22_wa10.jpg`, ảnh trống) và Job 4 (`d22_wa16.jpg`–`d22_wa20.jpg`, sửa `work_noisy.xml`).
  - Pose 17 Job 2 (`d22_wa08.jpg`, `d22_wa09.jpg`, `d22_wa13.jpg`, `d22_wa20.jpg`).
- **Gán độc lập lần 2:** OMS (`d22_wa11.jpg`, `d22_wa13.jpg`, `d22_wa15.jpg`) tại Task `#29`.
- **Sửa nhãn sau review:** Cập nhật các box/thuộc tính/khớp pose trên CVAT sau khi đối chiếu với reviewer trước khi chốt `exports/after/`.

## Đóng góp và kiểm chéo

- Hoàn thiện gán mới OMS cho `w06`–`w10` (bao gồm các `child_seat` trống ở `w06`, `w07`, `w09` và hai vật thể `item` trên `w10`) và sửa lỗi prelabel nhóm `w16`–`w20`: đổi túi xách `d22_wa16.jpg` (`S3`) và balo đỏ `d22_wa19.jpg` (`S3`) từ `person` sang `item`; bổ sung `belt=not_fastened` ở `d22_wa19.jpg` (`S5`); bổ sung 3 box trẻ em (`age=child`, `can_review=true`) bị thiếu trên `d22_wa17.jpg` (`S3`), `d22_wa18.jpg` (`S3`) và `d22_wa20.jpg` (`S5`).
- Kiểm chéo phần việc của Vũ Văn Đằng (OMS Job 1, Job 3 và Pose Job 1): kiểm lại biên tay trái của `person` `S3` trên `d22_wa01.jpg` (`xtl: 100 → 96`), rà soát khớp cổ tay/mũi trên `d22_wa01.jpg`, `d22_wa03.jpg` (`S3`, `S5`) và `d22_wa04.jpg` (`S3`), đồng thời đối chiếu độc lập 3 ảnh `w11, w13, w15`.
- **Ca tiêu biểu đã giải quyết:** Trên `d22_wa16.jpg` (ảnh tối, độ sáng trung bình `0.057`), prelabel gắn sai đối tượng tối màu trên `S3` thành `person` (`age=adult`, `belt=fastened`). Qua kiểm tra tăng sáng nhận diện rõ quai túi xách độc lập nên chuyển về `item` (`seat=S3`) và giữ nguyên `child_seat` trống ở `S5`.

## Bằng chứng

- Ảnh & annotation liên quan: `d22_wa06.jpg`–`d22_wa10.jpg`, `d22_wa13.jpg`, `d22_wa16.jpg`, `d22_wa17.jpg` (`1de5b86e08166adf-b3`), `d22_wa18.jpg` (`a9386ad6dd959ee4-b3`), `d22_wa19.jpg`, `d22_wa20.jpg` (`693a2f20979fcd5f-b3`).
- Tệp kết quả & log: `exports/after/oms.xml`, `exports/after/pose.xml`, `qc/review_log.csv`, CVAT Tasks `#27`–`#30`.
