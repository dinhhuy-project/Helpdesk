# 2.6. Tổng kết chương

Chương 2 đã trình bày quá trình phân tích yêu cầu và thiết kế hệ thống Helpdesk trong phạm vi một tổ chức có nhiều phòng ban, nhóm hỗ trợ. Các tác nhân, yêu cầu chức năng, yêu cầu phi chức năng và ràng buộc nghiệp vụ được xác định làm cơ sở xây dựng mô hình Use Case. Những đặc tả tiêu biểu đã làm rõ điều kiện thực hiện, luồng xử lý và kết quả của các chức năng chính.

Quy trình xử lý yêu cầu được mô tả từ khi tạo Ticket, phân công, thực hiện xử lý đến xác nhận hoàn tất hoặc mở lại trong điều kiện cho phép. Sơ đồ trạng thái xác định các bước chuyển hợp lệ và trách nhiệm của người tham gia. Các thiết kế về thảo luận, ghi chú nội bộ, tệp đính kèm, SLA và lịch sử hoạt động bổ sung cách trao đổi thông tin, theo dõi thời hạn và ghi nhận diễn biến xử lý. Cơ chế kiểm tra phiên bản dữ liệu được sử dụng để phát hiện xung đột khi nhiều người cùng cập nhật.

Về kiến trúc, hệ thống phân chia trách nhiệm giữa giao diện Web, backend và các thành phần lưu trữ, cập nhật thời gian thực. Mô hình cơ sở dữ liệu thể hiện các quan hệ giữa tài khoản, cơ cấu tổ chức, Ticket và dữ liệu liên quan. Thiết kế phân quyền kết hợp quyền chức năng theo vai trò với phạm vi truy cập từng tài nguyên. Bố cục các màn hình chính và cách phản hồi khi tải dữ liệu, thiếu quyền hoặc xảy ra lỗi được xác định để hỗ trợ người dùng thực hiện đúng thao tác trong phạm vi được phép.

Các kết quả phân tích và thiết kế trong chương là cơ sở cho việc trình bày quá trình triển khai ở Chương 3. Chương tiếp theo sẽ giới thiệu môi trường cài đặt, các chức năng tiêu biểu và kết quả kiểm thử, qua đó đối chiếu sản phẩm với những yêu cầu và quy tắc đã xác định.
