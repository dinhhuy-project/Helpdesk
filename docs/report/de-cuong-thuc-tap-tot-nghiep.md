# ĐỀ CƯƠNG THỰC TẬP TỐT NGHIỆP

## 1. Tên đề tài

**Xây dựng hệ thống tiếp nhận và xử lý yêu cầu hỗ trợ trên nền tảng Web.**

## 2. Sinh viên thực hiện

- Họ và tên: Bùi Đình Huy
- MSSV: 22810310350
- Số điện thoại: 0825952228
- Email: buidinhhuy900@gmail.com
- Vị trí thực tập: Nhân viên phát triển phần mềm

## 3. Giảng viên hướng dẫn

- Họ và tên: Lê Cường
- Học vị: Tiến sĩ (TS.)
- Số điện thoại: 0983580064
- Email: cuongle@epu.edu.vn
- Đơn vị công tác: Khoa Công nghệ thông tin, Trường Đại học Điện lực

## 4. Mô tả tóm tắt đề tài

Đề tài tập trung xây dựng hệ thống Helpdesk trên nền tảng Web, phục vụ tiếp nhận và xử lý yêu cầu hỗ trợ trong một tổ chức có nhiều phòng ban và nhóm hỗ trợ. Người dùng tạo yêu cầu, bổ sung thông tin, theo dõi tiến độ và xác nhận kết quả. Bộ phận hỗ trợ phân công nhân viên, cập nhật trạng thái, trao đổi thông tin và ghi nhận kết quả giải quyết trên cùng hệ thống.

Các chức năng chính gồm quản lý tài khoản và phân quyền, quản lý phòng ban, nhóm hỗ trợ, danh mục yêu cầu, xử lý Ticket, bình luận công khai, ghi chú nội bộ, tệp đính kèm, theo dõi thời hạn SLA, thông báo và báo cáo thống kê. Hệ thống còn cung cấp kho tri thức và thông tin sự cố chung để người dùng tra cứu nội dung đã được xuất bản trước khi gửi yêu cầu hỗ trợ.

Giao diện được xây dựng bằng React và TypeScript; backend sử dụng ASP.NET Core Web API; PostgreSQL lưu dữ liệu nghiệp vụ, MinIO lưu nội dung tệp và SignalR hỗ trợ cập nhật thời gian thực. Docker được sử dụng để tổ chức môi trường chạy và phục vụ triển khai demo. Đề tài hướng đến việc quản lý yêu cầu tập trung, làm rõ trách nhiệm xử lý và cung cấp thông tin theo dõi công việc trong phạm vi phân quyền.

## 5. Nội dung báo cáo thực tập

### Chương 1. Tổng quan đề tài và cơ sở công nghệ

- Giới thiệu bài toán tiếp nhận, xử lý yêu cầu hỗ trợ và lý do lựa chọn đề tài.
- Xác định mục tiêu, đối tượng sử dụng, phạm vi và phương pháp thực hiện.
- Trình bày các khái niệm được sử dụng trong hệ thống: Ticket, quy trình xử lý yêu cầu, SLA và phân quyền truy cập.
- Giới thiệu các công nghệ chính: React, TypeScript, ASP.NET Core, PostgreSQL, MinIO, SignalR và Docker.

### Chương 2. Phân tích và thiết kế hệ thống

- Phân tích yêu cầu chức năng, phi chức năng và các tác nhân của hệ thống.
- Xây dựng mô hình Use Case và đặc tả các chức năng tiêu biểu.
- Thiết kế quy trình tiếp nhận, phân công, xử lý, xác nhận kết quả và theo dõi thời hạn yêu cầu.
- Trình bày kiến trúc hệ thống, thiết kế cơ sở dữ liệu và các quan hệ dữ liệu chính.
- Thiết kế phân quyền theo vai trò, phạm vi truy cập tài nguyên và giao diện các màn hình chính.

### Chương 3. Cài đặt, kiểm thử và đánh giá hệ thống

- Trình bày môi trường cài đặt, cấu hình, khởi chạy và triển khai demo hệ thống.
- Giới thiệu kết quả xây dựng các chức năng chính, kèm hình ảnh minh họa từ hệ thống thực tế.
- Trình bày phương pháp, dữ liệu, kịch bản và kết quả kiểm thử đã được ghi nhận trong phạm vi thực hiện.
- Đánh giá kết quả đạt được, những hạn chế và các nội dung cần hoàn thiện.

### Kết luận và hướng phát triển

- Tổng hợp những kết quả đạt được so với mục tiêu đề tài và kinh nghiệm thu nhận trong quá trình thực hiện.
- Nêu những hạn chế còn tồn tại và đề xuất hướng phát triển phù hợp với nhu cầu sử dụng thực tế.
