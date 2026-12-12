# 3.4. Đánh giá kết quả và hạn chế

Việc đánh giá dựa trên các chức năng đã xây dựng ở mục 3.2 và kết quả kiểm thử ghi nhận ở mục 3.3. Nội dung xem xét mức độ hiện thực hóa yêu cầu, cách tổ chức xử lý và những giới hạn còn ảnh hưởng đến khả năng sử dụng. Kết quả xây dựng chức năng được phân biệt với mức độ đã được kiểm chứng trên môi trường triển khai.

## 3.4.1. Đánh giá kết quả đạt được

Hệ thống đã hình thành luồng quản lý yêu cầu từ tiếp nhận, phân công, xử lý đến xác nhận kết quả. Người dùng có thể theo dõi nội dung, trạng thái, trao đổi và lịch sử theo cùng một mã Ticket. Người xử lý ghi nhận kết quả giải quyết, còn người yêu cầu có thao tác xác nhận hoặc mở lại trong điều kiện cho phép. Cách tổ chức này thể hiện được trách nhiệm của các bên trong quy trình hỗ trợ đã thiết kế.

Phân quyền được xây dựng theo quyền chức năng kết hợp phạm vi từng tài nguyên. Các thao tác trên Ticket, ghi chú nội bộ, tệp và thông báo có điều kiện truy cập tương ứng. Giao diện sử dụng thông tin quyền để trình bày chức năng, còn backend kiểm tra khi tiếp nhận yêu cầu. Đây là cơ sở kiểm soát dữ liệu giữa các nhóm người dùng; mức độ đáp ứng thực tế cần tiếp tục được đối chiếu bằng kiểm thử API và nghiệm thu.

Các chức năng SLA và báo cáo bổ sung khả năng theo dõi thời hạn, khối lượng và trạng thái công việc. Snapshot SLA giữ lại mục tiêu đã áp dụng cho Ticket, còn báo cáo tổng hợp theo bộ lọc và phạm vi đọc hiện tại. Kho tri thức và sự cố chung cung cấp kênh tra cứu nội dung đã xuất bản, đồng thời tách bản soạn thảo và dữ liệu minh họa khỏi nội dung phục vụ thực tế.

Bảng 3.5 tổng hợp kết quả xây dựng và bằng chứng kiểm thử hiện có.

**Bảng 3.5. Tổng hợp đánh giá kết quả xây dựng hệ thống**

| Nội dung đánh giá | Kết quả hiện có |
|---|---|
| Tiếp nhận và xử lý yêu cầu | Có chức năng tạo, tra cứu, phân công, chuyển trạng thái, ghi kết quả và theo dõi lịch sử Ticket |
| Kiểm soát truy cập | Kết hợp quyền theo vai trò với điều kiện truy cập từng Ticket và nội dung liên quan; kiểm tra tại backend |
| Trao đổi và theo dõi cập nhật | Có bình luận công khai, ghi chú nội bộ, tệp đính kèm và thông báo theo người nhận, phạm vi được phép |
| Theo dõi thời hạn | Có chính sách SLA theo mức ưu tiên, snapshot khi áp dụng và hiển thị mốc phản hồi, giải quyết, vi phạm |
| Tổng hợp công việc | Có tổng quan và báo cáo theo khoảng thời gian tạo, trạng thái, mức ưu tiên, nhóm và nhân viên trong phạm vi truy cập |
| Tra cứu cộng đồng | Có biên soạn, xuất bản tri thức và sự cố chung; người dùng tra cứu, đánh giá hoặc ghi nhận ảnh hưởng theo điều kiện |
| Kiểm thử frontend | Lần chạy ngày 14/11/2026 ghi nhận 518 kiểm thử đạt trong 38 tệp, không thất bại hoặc bỏ qua; phạm vi là bộ test frontend trong môi trường mô phỏng |

Về tổ chức kỹ thuật, frontend và backend được tách theo trách nhiệm; dữ liệu nghiệp vụ và nội dung tệp có thành phần lưu trữ riêng. Mã nguồn được tổ chức theo các nhóm chức năng, có cấu hình chạy phát triển và bản demo độc lập. Bộ kiểm thử tự động cung cấp căn cứ phát hiện sai lệch trong những tình huống đã được mô tả, hỗ trợ kiểm tra lại khi điều chỉnh chức năng.

## 3.4.2. Những hạn chế còn tồn tại

Phạm vi kiểm chứng hiện tại còn giới hạn. Kết quả 518 kiểm thử frontend đạt không đại diện cho toàn bộ hoạt động của API, cơ sở dữ liệu, lưu trữ tệp và bản triển khai thực tế. Trong lần ghi nhận ở mục 3.3, bộ backend, tích hợp và hành trình Playwright chưa được chạy; tệp theo dõi 122 ca UAT vẫn ở trạng thái Not run, chưa có kết quả thực tế và minh chứng. Vì vậy, chưa đủ căn cứ kết luận toàn bộ yêu cầu đã được nghiệm thu hoặc các cơ chế phân quyền đã được kiểm tra đầy đủ.

Về nghiệp vụ, hệ thống tập trung vào bài toán hỗ trợ trong một tổ chức có nhiều phòng ban và nhóm. SLA hiện tính liên tục 24/7, chưa áp dụng lịch làm việc, ngày nghỉ hoặc tạm dừng khi chờ người yêu cầu. Cơ chế này có quy tắc tính thống nhất nhưng chưa đáp ứng những đơn vị cần cam kết thời gian theo ca làm việc hoặc lịch hoạt động riêng.

Ở phía giao diện, thông tin xác thực hiện được giữ trong bộ nhớ của phiên chạy frontend. Khi tải lại toàn bộ trang, người dùng cần đăng nhập lại. Cách quản lý này không lưu token trong localStorage hoặc sessionStorage, nhưng còn tạo thêm thao tác trong quá trình sử dụng. Trải nghiệm duy trì phiên cần được xem xét thêm cùng các yêu cầu kiểm soát truy cập và thu hồi phiên đã thiết kế.

Khả năng chịu tải chưa được đánh giá định lượng trong phạm vi lần ghi nhận này. Chưa có số liệu về thời gian phản hồi, tài nguyên sử dụng hoặc khả năng phục vụ nhiều người dùng đồng thời trên một cấu hình xác định. Cơ chế cập nhật thời gian thực hiện giới hạn ở một API instance; chưa có căn cứ đánh giá vận hành nhiều instance hoặc khả năng duy trì cập nhật khi xảy ra gián đoạn. Redis được khai báo trong hạ tầng phát triển nhưng chưa được tích hợp vào cache nghiệp vụ.

Phương án demo trên máy tính cá nhân còn phụ thuộc vào trạng thái máy, Docker và kết nối mạng. Địa chỉ truy cập tạm thời có thể thay đổi khi tạo lại tunnel, nên cần kiểm tra trong từng buổi trình diễn. Trước khi sử dụng dài hạn, cần kiểm chứng thêm việc sao lưu, khôi phục đồng thời cơ sở dữ liệu và tệp đính kèm, giám sát lỗi và quy trình cập nhật, khôi phục phiên bản ứng dụng. Các nội dung này chưa được xác nhận chỉ từ việc mở được giao diện hoặc endpoint kiểm tra tiến trình.

Tích hợp trợ lý cục bộ là thành phần tùy chọn, hiện cung cấp qua API và chưa có giao diện hội thoại hoàn chỉnh. Việc sử dụng còn phụ thuộc cấu hình dịch vụ và nguồn tri thức đã được duyệt. Trong phạm vi báo cáo hiện tại, chưa có kết quả đánh giá rộng về chất lượng trả lời hoặc tỷ lệ người dùng tự giải quyết nhờ trợ lý, nên chưa đưa ra nhận định định lượng về hiệu quả của thành phần này.

Các bước hoàn thiện cần ưu tiên bổ sung kết quả nghiệm thu cho luồng Ticket và phân quyền, chạy kiểm thử tích hợp trên môi trường riêng, sau đó đánh giá tải và khả năng khôi phục dữ liệu. Những mở rộng như lịch SLA theo giờ làm việc, duy trì phiên thuận tiện hơn và giao diện trợ lý cần được triển khai cùng tiêu chí kiểm thử cụ thể.
