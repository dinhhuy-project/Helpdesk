# 2.1. Phân tích yêu cầu hệ thống

Phân tích yêu cầu hệ thống xác định người sử dụng, những công việc cần hỗ trợ và các điều kiện phải đáp ứng khi xử lý dữ liệu. Đối với hệ thống Helpdesk, yêu cầu không chỉ gồm tạo và cập nhật Ticket mà còn liên quan đến trách nhiệm xử lý, phạm vi truy cập, thời hạn phản hồi và khả năng theo dõi lịch sử. Đây là cơ sở để xây dựng mô hình Use Case, quy trình xử lý và thiết kế dữ liệu ở các mục tiếp theo.

Các yêu cầu dưới đây được xác định từ phạm vi đề tài và đối chiếu với mã nguồn hiện tại. Nội dung tập trung vào một tổ chức có nhiều phòng ban và nhóm hỗ trợ. Các tiêu chí phi chức năng được trình bày dưới dạng yêu cầu cần kiểm tra; kết quả đáp ứng được đánh giá riêng trong phần kiểm thử.

## 2.1.1. Phạm vi và tác nhân của hệ thống

Hệ thống cung cấp hai phạm vi sử dụng. Phạm vi công khai cho phép tra cứu bài hướng dẫn và thông tin sự cố đã xuất bản. Phạm vi cần đăng nhập phục vụ quản lý yêu cầu hỗ trợ, trao đổi, phân công, theo dõi SLA, thông báo, báo cáo và quản trị. Dữ liệu trong phạm vi cần đăng nhập tiếp tục được giới hạn theo quyền và quan hệ của người dùng với từng tài nguyên.

Các nhóm tác nhân chính được trình bày trong Bảng 2.1.

**Bảng 2.1. Các tác nhân và phạm vi tương tác chính**

| Tác nhân | Nhu cầu và thao tác chính | Điều kiện truy cập |
|---|---|---|
| Khách chưa đăng nhập | Tra cứu hướng dẫn, xem sự cố công khai; gửi câu hỏi đến API trợ lý khi dịch vụ được bật. | Chỉ truy cập nội dung đã công bố; không đọc Ticket, bản nháp hoặc thông tin nội bộ. |
| Người gửi yêu cầu | Tạo Ticket, bổ sung thông tin, theo dõi tiến độ, xác nhận kết quả, mở lại hoặc hủy yêu cầu trong điều kiện cho phép. | Có phiên hợp lệ, quyền tương ứng và quan hệ người yêu cầu đối với Ticket. |
| Nhân viên hỗ trợ | Đọc Ticket trong phạm vi nhóm, xử lý công việc được giao, phản hồi, ghi chú nội bộ và ghi nhận kết quả. | Có quyền tương ứng; phạm vi đọc theo nhóm yêu cầu thành viên, nhóm và phòng ban còn hoạt động. Quyền xử lý phụ thuộc phân công. |
| Trưởng nhóm | Phân công, điều phối công việc, quản lý thành viên thường và theo dõi yêu cầu thuộc nhóm phụ trách. | Có quyền và tư cách trưởng nhóm còn hiệu lực trong phạm vi liên quan. |
| Quản trị viên | Quản lý tài khoản, vai trò, quyền, tổ chức, danh mục, chính sách SLA và nội dung công khai. | Có các quyền quản trị tương ứng; máy chủ vẫn kiểm tra điều kiện của từng thao tác. |

Một tài khoản có thể đảm nhận nhiều vai trò. Việc soạn thảo và xuất bản tri thức hoặc sự cố được cấp qua các quyền riêng, không bắt buộc hình thành thêm một vai trò cố định. Người có quyền quản lý nội dung chưa chắc có quyền xuất bản nếu chưa được cấp quyền tương ứng.

Hình 2.1 thể hiện các nhóm tương tác chính giữa tác nhân và hệ thống. Các khối bên trong biểu diễn phạm vi chức năng, không phải những ứng dụng triển khai độc lập.

![Sơ đồ tác nhân và phạm vi tương tác của hệ thống Helpdesk](assets/hinh-2-1-tac-nhan-va-pham-vi.png)

*Hình 2.1. Sơ đồ tác nhân và phạm vi tương tác của hệ thống Helpdesk*

Mũi tên hai chiều biểu diễn việc gửi thao tác và nhận thông tin phản hồi. Sơ đồ khái quát các tương tác chính; tài khoản đã đăng nhập cũng có thể tra cứu nội dung công khai. Quyền chi tiết đối với từng chức năng được xác định bằng quyền được cấp và phạm vi tài nguyên, thay vì chỉ dựa trên tên vai trò.

## 2.1.2. Yêu cầu chức năng

Yêu cầu chức năng được chia theo các công việc mà hệ thống cần thực hiện. Mỗi yêu cầu có một mã để thuận tiện đối chiếu với Use Case và kịch bản kiểm thử. Bảng 2.2 mô tả hành vi cần có và kết quả xử lý chính.

**Bảng 2.2. Danh sách yêu cầu chức năng**

| Mã | Nhóm chức năng | Yêu cầu xử lý và kết quả |
|---|---|---|
| CN-01 | Xác thực và quản lý phiên | Cho phép đăng nhập bằng email, mật khẩu; đọc hồ sơ, làm mới phiên, đăng xuất và tự đổi mật khẩu. Từ chối thông tin đăng nhập hoặc phiên không hợp lệ. |
| CN-02 | Quản trị tài khoản và quyền | Người đủ quyền được tạo tài khoản, cập nhật thông tin được phép, đổi trạng thái hoạt động, gán vai trò và điều chỉnh quyền của vai trò hiện có. Các thay đổi phải tuân thủ phạm vi quản trị và lưu lịch sử kiểm toán. |
| CN-03 | Quản lý tổ chức và danh mục | Quản lý phòng ban, nhóm hỗ trợ, thành viên, trưởng nhóm và cây danh mục Ticket. Kiểm tra dữ liệu trùng, quan hệ không hợp lệ và trạng thái hoạt động; giữ liên kết lịch sử khi ngừng sử dụng. |
| CN-04 | Tạo yêu cầu hỗ trợ | Người có quyền gửi tiêu đề, mô tả, danh mục và mức ưu tiên. Hệ thống kiểm tra dữ liệu, xác định người yêu cầu từ phiên, sinh mã Ticket và ghi nhận trạng thái ban đầu. |
| CN-05 | Tìm kiếm và theo dõi Ticket | Cung cấp danh sách, chi tiết, tìm kiếm, lọc, sắp xếp và phân trang. Danh sách, tổng số bản ghi và dữ liệu chi tiết chỉ gồm những Ticket người dùng được phép đọc. |
| CN-06 | Phân công xử lý | Người đủ quyền lựa chọn nhóm phụ trách và nhân viên hợp lệ, hoặc giao cho nhóm trước khi chọn nhân viên. Hệ thống kiểm tra phạm vi, điều kiện đích và phiên bản dữ liệu trước khi lưu phân công. |
| CN-07 | Quản lý trạng thái | Cho phép bắt đầu xử lý, chuyển chờ thông tin, ghi nhận đã giải quyết, xác nhận đóng, mở lại hoặc hủy theo quy tắc. Từ chối chuyển trạng thái không hợp lệ và yêu cầu tóm tắt kết quả khi giải quyết. |
| CN-08 | Trao đổi và lịch sử | Cho phép thêm bình luận công khai hoặc ghi chú nội bộ theo quyền; đọc trao đổi và hoạt động theo phạm vi được phép. Nội dung nội bộ không được trả về cho người gửi yêu cầu. |
| CN-09 | Tệp đính kèm | Cho phép tải lên, liệt kê và tải xuống tệp gắn với Ticket hoặc bình luận. Kiểm tra định dạng, dung lượng, liên kết và quyền; tệp của bình luận nội bộ kế thừa phạm vi nội bộ. |
| CN-10 | Thông báo và cập nhật thời gian thực | Lưu thông báo cho người nhận hợp lệ, cung cấp danh sách và số chưa đọc, cho phép đánh dấu đã đọc. Phát tín hiệu sau khi lưu dữ liệu để giao diện đọc lại thông tin theo quyền hiện tại. |
| CN-11 | Quản lý SLA | Cho phép cấu hình chính sách theo mức ưu tiên; lưu thời hạn áp dụng khi tạo Ticket có chính sách phù hợp. Theo dõi phản hồi đầu tiên, giải quyết và ghi nhận vi phạm theo quy tắc. |
| CN-12 | Tổng quan và báo cáo | Tổng hợp Ticket theo trạng thái, mức ưu tiên, nhóm, nhân viên và thời gian; cung cấp chỉ số SLA. Dữ liệu phải được giới hạn theo quyền trước khi tính số liệu. |
| CN-13 | Tri thức và sự cố chung | Cho phép tra cứu nội dung đã xuất bản; soạn, xuất bản, thu hồi và cập nhật theo quyền. Người đăng nhập có thể đánh giá hướng dẫn hoặc xác nhận ảnh hưởng của sự cố theo chức năng tương ứng. |
| CN-14 | Nguồn tài liệu và trợ lý | Khi được cấu hình, hỗ trợ nhập BookStack thành bản nháp và tra cứu Wikipedia. Truy xuất hướng dẫn thực tế đã duyệt; API trợ lý local trả đoạn trích kèm nguồn hoặc thông báo chưa đủ thông tin, nguồn thay đổi, dịch vụ chưa sẵn sàng. |

Các nhóm chức năng có quan hệ với nhau. Chẳng hạn, một yêu cầu chuyển trạng thái chỉ được chấp nhận sau khi kiểm tra phiên, quyền thao tác, phạm vi Ticket và dữ liệu hiện tại. Khi thành công, hệ thống lưu thay đổi cùng lịch sử và các cập nhật nghiệp vụ liên quan trước khi gửi tín hiệu đến giao diện.

Phạm vi hiện tại chưa bao gồm tạo Ticket thay người khác, sửa hoặc xóa bình luận đã gửi, xuất báo cáo Excel và giao diện chat hoàn chỉnh. Trợ lý local được sử dụng qua API; chức năng này không tự phân công hoặc thay đổi trạng thái Ticket.

## 2.1.3. Yêu cầu phi chức năng

Yêu cầu phi chức năng xác định các điều kiện về kiểm soát truy cập, chất lượng dữ liệu, khả năng sử dụng và duy trì hệ thống. Các tiêu chí trong Bảng 2.3 là căn cứ thiết kế và kiểm thử, không phải kết luận rằng hệ thống đã đáp ứng đầy đủ trong mọi môi trường.

**Bảng 2.3. Yêu cầu phi chức năng và tiêu chí kiểm tra**

| Mã | Nhóm yêu cầu | Tiêu chí kiểm tra |
|---|---|---|
| PCN-01 | Kiểm soát truy cập | API kiểm tra phiên, quyền và phạm vi tài nguyên. Tài khoản ngoài phạm vi không đọc hoặc cập nhật được Ticket, kể cả khi gọi API trực tiếp. |
| PCN-02 | Bảo vệ thông tin | Mật khẩu, token, nội dung nội bộ và thông tin lưu trữ riêng tư không xuất hiện trong phản hồi trái phép. Quyền xem tệp, thông báo và sự kiện phải phù hợp với quyền xem dữ liệu gốc. |
| PCN-03 | Nhất quán dữ liệu | Thay đổi nghiệp vụ và lịch sử liên quan phải được lưu trong giao dịch phù hợp. Khi có cập nhật xung đột, hệ thống từ chối ghi đè và yêu cầu đọc lại dữ liệu. |
| PCN-04 | Khả năng truy vết | Lưu người thực hiện, thời điểm và loại thay đổi đối với các hoạt động được theo dõi. Lịch sử phải đủ để đối chiếu phân công, trạng thái và các thay đổi quản trị liên quan. |
| PCN-05 | Khả năng sử dụng | Biểu mẫu có nhãn, kiểm tra dữ liệu và thông báo lỗi rõ ràng. Các màn hình thể hiện trạng thái đang tải, không có dữ liệu, thất bại và thao tác thành công; hỗ trợ điều hướng bàn phím ở các thành phần tương ứng. |
| PCN-06 | Xử lý danh sách và báo cáo | Tìm kiếm, lọc và phân trang được thực hiện ở máy chủ với giới hạn đầu vào. Báo cáo chỉ tổng hợp dữ liệu trong phạm vi cho phép và thể hiện rõ trường hợp không có mẫu SLA. |
| PCN-07 | Khả năng phục hồi khi gián đoạn | Khi mất kết nối thời gian thực, người dùng vẫn có thể đọc dữ liệu đã lưu qua API khi kết nối được khôi phục. Không coi việc nhận sự kiện là điều kiện duy nhất để đọc lại thông báo và trạng thái. |
| PCN-08 | Bảo trì và triển khai | Tách trách nhiệm giao diện, nghiệp vụ và truy cập dữ liệu; quản lý thay đổi cấu trúc dữ liệu bằng migration. Cấu hình môi trường được cung cấp riêng và có cách thiết lập môi trường chạy lặp lại. |

Đề tài chưa đặt một ngưỡng định lượng về số người dùng đồng thời hoặc thời gian phản hồi trong mục này. Các kết luận về hiệu năng cần dựa trên phép đo có cấu hình môi trường, dữ liệu và cách thực hiện cụ thể. Việc có phân trang hoặc kiểm tra quyền không thay thế cho kết quả đánh giá hiệu năng và bảo mật.

## 2.1.4. Ràng buộc nghiệp vụ

Ngoài danh sách chức năng, hệ thống cần tuân thủ các ràng buộc để những thao tác liên quan được xử lý thống nhất.

**Danh tính và phạm vi quyền.** Người tạo và người yêu cầu của Ticket mới được xác định từ phiên đăng nhập. Người dùng không được tự truyền thông tin để tạo yêu cầu dưới danh tính khác. Quyền đọc theo nhóm chỉ có hiệu lực khi quan hệ thành viên, nhóm và phòng ban đáp ứng điều kiện hoạt động; việc được gán làm nhân viên phụ trách không tự thay thế quyền đọc.

**Điều kiện phân công.** Nhóm đích và phòng ban phải còn hoạt động. Nếu chọn nhân viên, tài khoản đó phải còn hoạt động, là thành viên hợp lệ của nhóm và có quyền đọc, xử lý phù hợp. Người phân công phải có quyền trên Ticket và được phép chọn nhóm đích; phân công không tự chuyển Ticket sang trạng thái đang xử lý.

**Vòng đời Ticket.** Mọi chuyển trạng thái phải thuộc luồng cho phép. Trạng thái đã giải quyết cần có tóm tắt kết quả; xác nhận đóng, mở lại và hủy có quyền riêng. Ticket đã đóng hoặc đã hủy vẫn được đọc theo quyền nhưng không tiếp tục nhận bình luận, tệp hoặc thay đổi phân công, trạng thái theo quy trình hiện tại.

**Thông tin nội bộ.** Người gửi yêu cầu không được xem ghi chú nội bộ và tệp liên quan của chính Ticket đó, kể cả khi tài khoản có thêm vai trò quản trị. Điều kiện này phải được áp dụng thống nhất cho bình luận, lịch sử, thông báo và dữ liệu thời gian thực.

**Cách tính SLA.** Thời hạn được tính liên tục 24/7 và chưa tạm dừng khi chờ người yêu cầu. Ticket chỉ có SLA khi tìm được chính sách đang hoạt động phù hợp tại thời điểm tạo. Thay đổi chính sách không sửa thời hạn đã lưu; phản hồi đầu tiên phải là bình luận công khai hợp lệ của người có quyền xử lý, khác người yêu cầu. Mở lại Ticket giữ thời hạn gốc và dấu vi phạm đã ghi nhận.

**Nguồn tri thức và trợ lý.** Nội dung nhập từ nguồn bổ sung phải qua bước biên tập và xuất bản trước khi được dùng như hướng dẫn công khai. Truy xuất và trợ lý chỉ sử dụng nguồn thực tế đã duyệt trong phạm vi quy định; bản nháp và dữ liệu demo không được dùng thay cho nguồn này. Nếu không có đủ căn cứ hoặc nguồn không còn hợp lệ, trợ lý phải phản hồi tình trạng tương ứng thay vì đưa ra hướng dẫn không có nguồn.

Những ràng buộc này được sử dụng để xác định điều kiện và luồng ngoại lệ của các Use Case ở mục 2.2, đồng thời làm căn cứ xây dựng kịch bản kiểm thử.
