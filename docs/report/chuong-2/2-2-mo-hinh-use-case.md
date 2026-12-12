# 2.2. Mô hình Use Case

Mô hình Use Case mô tả các mục tiêu mà tác nhân thực hiện thông qua hệ thống. Từ các yêu cầu đã xác định ở mục 2.1, những chức năng liên quan được tổ chức thành các nhóm: tài khoản, tổ chức, xử lý Ticket, theo dõi công việc và tra cứu tri thức. Mỗi Use Case được gán mã để đối chiếu với yêu cầu chức năng và kịch bản kiểm thử.

Trong mô hình này, tác nhân thể hiện vai trò khi tương tác với hệ thống. Một tài khoản có thể tham gia nhiều vai trò, nhưng quyền thực hiện vẫn phụ thuộc vào quyền được cấp và phạm vi tài nguyên. Các tác vụ nền như phát hiện SLA quá hạn và phát sự kiện được xem là xử lý bên trong hệ thống, không phải tác nhân người dùng độc lập.

## 2.2.1. Sơ đồ Use Case tổng quát

Hình 2.2 trình bày sơ đồ tổng quát rút gọn với các chức năng tiêu biểu. Mỗi hình elip biểu diễn một Use Case; mã bên trong liên hệ với danh mục ở Bảng 2.4. Đường liền giữa tác nhân và Use Case biểu diễn quan hệ tham gia, không biểu diễn thứ tự xử lý hoặc luồng dữ liệu.

![Sơ đồ Use Case tổng quát của hệ thống Helpdesk](assets/hinh-2-2-use-case-tong-quat.png)

*Hình 2.2. Sơ đồ Use Case tổng quát rút gọn của hệ thống Helpdesk*

Sơ đồ thể hiện các tương tác tiêu biểu. Người gửi yêu cầu tập trung vào tạo, theo dõi và xác nhận kết quả. Nhân viên hỗ trợ thực hiện trao đổi và xử lý trong phạm vi được giao; trưởng nhóm thực hiện phân công, điều phối và theo dõi công việc. Quản trị viên quản lý cấu hình và nội dung theo quyền, còn khách chưa đăng nhập tra cứu nội dung công khai.

Các chức năng dùng chung như đăng nhập, quản lý phiên, đọc thông báo và tra cứu công khai được mô tả trong danh mục và điều kiện của từng Use Case. Quản trị viên đủ quyền cũng có thể xử lý Ticket và đọc báo cáo toàn cục. Người gửi yêu cầu có thể đọc báo cáo trong phạm vi cá nhân; tài khoản khác được cấp quyền nội dung có thể biên tập hoặc xuất bản theo đúng quyền được cấp.

Đối với những thao tác yêu cầu xác thực, phiên hợp lệ được ghi nhận là điều kiện trước. Người dùng không phải thực hiện lại bước đăng nhập trong mỗi Use Case nếu phiên vẫn còn hiệu lực. Máy chủ vẫn kiểm tra phiên và quyền khi tiếp nhận từng yêu cầu.

## 2.2.2. Danh mục Use Case

Danh mục ở Bảng 2.4 sử dụng cùng mã yêu cầu chức năng CN-01 đến CN-14 đã xác định ở mục 2.1. Những Use Case cùng nhóm được trình bày trong một dòng để thuận tiện theo dõi.

**Bảng 2.4. Danh mục Use Case và liên hệ với yêu cầu chức năng**

| Nhóm | Use Case | Tác nhân tham gia | Yêu cầu liên quan |
|---|---|---|---|
| Tài khoản và quyền | UC-01: Đăng nhập, đọc hồ sơ. UC-02: Quản lý phiên, tự đổi mật khẩu. UC-03: Quản trị tài khoản. UC-04: Gán vai trò, quản lý quyền và đọc lịch sử kiểm toán. | Người có tài khoản; người có quyền quản trị tương ứng. | CN-01, CN-02 |
| Tổ chức và danh mục | UC-05: Quản lý phòng ban. UC-06: Quản lý nhóm, thành viên và trưởng nhóm. UC-07: Quản lý cây danh mục Ticket. | Quản trị viên; trưởng nhóm trong phạm vi quản lý thành viên được phép. | CN-03 |
| Tiếp nhận và xử lý Ticket | UC-08: Tạo Ticket. UC-09: Tìm kiếm, lọc và đọc Ticket. UC-10: Phân công. UC-11: Cập nhật trạng thái, xác nhận, mở lại hoặc hủy. UC-12: Trao đổi và đọc lịch sử. UC-13: Quản lý tệp đính kèm. | Người gửi yêu cầu, nhân viên hỗ trợ, trưởng nhóm và quản trị viên theo quyền, phạm vi. | CN-04–CN-09 |
| Theo dõi công việc | UC-14: Đọc và đánh dấu thông báo. UC-15: Nhận cập nhật thời gian thực. UC-16: Quản lý chính sách và theo dõi SLA. UC-17: Xem tổng quan, báo cáo. | Người có phiên và quyền đọc dữ liệu tương ứng; người quản trị SLA. | CN-10–CN-12 |
| Tri thức và sự cố | UC-18: Tra cứu, đánh giá hướng dẫn. UC-19: Soạn, xuất bản và thu hồi bài tri thức. UC-20: Công bố, theo dõi sự cố và xác nhận ảnh hưởng. | Khách tra cứu; người đăng nhập đánh giá, xác nhận; người được cấp quyền quản lý hoặc xuất bản nội dung. | CN-13 |
| Nguồn tài liệu và trợ lý | UC-21: Nhập BookStack, tra cứu Wikipedia. UC-22: Tìm đoạn hướng dẫn. UC-23: Hỏi trợ lý local có nguồn qua API. | Người có quyền nhập tài liệu; khách hoặc người dùng tra cứu. | CN-14 |

UC-15 thể hiện khả năng nhận cập nhật trong lúc người dùng làm việc. Kết nối và phát sự kiện là hành vi hỗ trợ, không thay thế việc lưu dữ liệu và đọc lại thông tin qua API. UC-23 hiện được thực hiện qua API, chưa có màn hình chat hoàn chỉnh; kết quả có thể là đoạn trích kèm nguồn hoặc thông báo chưa đủ thông tin, dịch vụ chưa sẵn sàng.

## 2.2.3. Đặc tả các Use Case tiêu biểu

Năm Use Case dưới đây được lựa chọn vì thể hiện các điều kiện nghiệp vụ chính: tạo yêu cầu, xác định trách nhiệm xử lý, kiểm soát trạng thái, bảo vệ trao đổi nội bộ và công bố tri thức. Các đặc tả trình bày điều kiện trước, sự kiện bắt đầu, tương tác chính, trường hợp thay thế và kết quả sau xử lý.

**a) Use Case UC-08 — Tạo yêu cầu hỗ trợ**

Bảng 2.5 mô tả việc tạo Ticket cho chính người đang đăng nhập. Tệp đính kèm được bổ sung sau khi Ticket đã được tạo, theo UC-13.

**Bảng 2.5. Đặc tả Use Case tạo yêu cầu hỗ trợ**

| Thành phần | Nội dung |
|---|---|
| Mã và tên | UC-08 — Tạo yêu cầu hỗ trợ. |
| Tác nhân | Người có quyền tạo Ticket, thực hiện với tư cách người gửi yêu cầu. |
| Điều kiện trước | Phiên còn hiệu lực; có quyền tạo; danh mục lựa chọn và các danh mục cha còn khả dụng. |
| Sự kiện bắt đầu | Người dùng chọn tạo yêu cầu mới. |
| Luồng chính | 1. Hệ thống cung cấp biểu mẫu và danh mục khả dụng. 2. Người dùng nhập tiêu đề, mô tả, mức ưu tiên và chọn danh mục. 3. Người dùng gửi yêu cầu; máy chủ kiểm tra đầu vào, phiên, quyền và danh mục. 4. Hệ thống lấy danh tính từ phiên, sinh mã Ticket, lưu trạng thái Mới tạo và lịch sử; lưu SLA nếu có chính sách phù hợp. 5. Hệ thống trả kết quả và mở chi tiết Ticket. |
| Luồng thay thế, ngoại lệ | Nội dung bắt buộc trống hoặc vượt giới hạn: từ chối và thông báo lỗi. Danh mục đã mất hiệu lực: yêu cầu chọn lại. Không có chính sách SLA: vẫn tạo Ticket không có SLA. Phiên hoặc quyền không còn hợp lệ: từ chối thao tác. |
| Điều kiện sau | Ticket mới thuộc người yêu cầu hiện tại, chưa phân công; dữ liệu tạo mới và lịch sử liên quan được lưu nhất quán. |
| Yêu cầu liên quan | CN-04; liên quan CN-11 khi áp dụng SLA. |

**b) Use Case UC-10 — Phân công Ticket**

Phân công xác định nhóm chịu trách nhiệm và nhân viên phụ trách. Bảng 2.6 mô tả trường hợp lựa chọn nhóm, nhân viên và kiểm tra tính hợp lệ trước khi lưu.

**Bảng 2.6. Đặc tả Use Case phân công Ticket**

| Thành phần | Nội dung |
|---|---|
| Mã và tên | UC-10 — Phân công Ticket. |
| Tác nhân | Trưởng nhóm hoặc người có quyền phân công và phạm vi phù hợp. |
| Điều kiện trước | Có phiên hợp lệ, đọc được Ticket và có quyền phân công; Ticket chưa Đóng hoặc Hủy; phiên bản đang thao tác còn hiện hành. |
| Sự kiện bắt đầu | Người dùng chọn thay đổi phân công trên chi tiết Ticket. |
| Luồng chính | 1. Hệ thống cung cấp các nhóm đích trong phạm vi được phép. 2. Người dùng chọn nhóm và có thể chọn nhân viên hợp lệ thuộc nhóm. 3. Người dùng xác nhận; máy chủ kiểm tra lại quyền, nhóm, nhân viên và phiên bản Ticket. 4. Hệ thống lưu thay đổi phân công, lịch sử và thông báo liên quan trong giao dịch. 5. Hệ thống trả kết quả để giao diện cập nhật. |
| Luồng thay thế, ngoại lệ | Chỉ chọn nhóm: để trống nhân viên phụ trách. Nhóm hoặc nhân viên không còn hợp lệ: từ chối và yêu cầu chọn lại. Phiên bản cũ: báo xung đột, đọc lại dữ liệu trước khi gửi lại. Ticket chưa có nhóm cần người có quyền đọc toàn cục và phân công. |
| Điều kiện sau | Phân công được cập nhật khi có thay đổi; trạng thái Ticket giữ nguyên. Nếu chuyển nhóm làm người thực hiện mất quyền đọc, giao diện xử lý theo phạm vi mới. |
| Yêu cầu liên quan | CN-06. |

**c) Use Case UC-11 — Cập nhật trạng thái Ticket**

UC-11 gồm các nhánh xử lý, chờ thông tin, giải quyết, xác nhận đóng, mở lại và hủy. Hình 2.3 thể hiện hai hành vi kiểm tra bắt buộc được mô hình hóa bằng quan hệ «include».

![Sơ đồ Use Case cập nhật trạng thái Ticket](assets/hinh-2-3-use-case-cap-nhat-trang-thai.png)

*Hình 2.3. Sơ đồ Use Case cập nhật trạng thái Ticket*

Mũi tên nét đứt hướng từ Use Case gốc đến hành vi được bao gồm. Quan hệ này thể hiện các bước kiểm tra bắt buộc trong quá trình thực hiện, không thể hiện thứ tự gọi API. Bốn tác nhân tham gia những nhánh khác nhau, không có quyền chuyển đến mọi trạng thái.

**Bảng 2.7. Đặc tả Use Case cập nhật trạng thái Ticket**

| Thành phần | Nội dung |
|---|---|
| Mã và tên | UC-11 — Cập nhật trạng thái Ticket. |
| Tác nhân | Nhân viên xử lý, trưởng nhóm, người gửi yêu cầu hoặc quản trị viên đủ quyền, tùy nhánh. |
| Điều kiện trước | Có phiên hợp lệ, đọc được Ticket, có quyền của nhánh thao tác và phiên bản hiện hành. Các thao tác xử lý yêu cầu phân công nhóm, nhân viên còn hợp lệ. |
| Sự kiện bắt đầu | Người dùng chọn một thao tác trạng thái trên chi tiết Ticket. |
| Luồng chính | 1. Hệ thống cung cấp những thao tác khả dụng theo trạng thái và quyền hiện tại. 2. Người dùng chọn thao tác; nhập tóm tắt kết quả nếu đánh dấu Đã giải quyết. 3. Máy chủ kiểm tra phiên, quyền, phạm vi, phiên bản, điều kiện phân công và phép chuyển trạng thái. 4. Hệ thống lưu trạng thái, thời điểm, lịch sử, cập nhật SLA và thông báo liên quan. 5. Hệ thống trả trạng thái mới để giao diện đọc lại dữ liệu. |
| Các nhánh chính | Người xử lý hợp lệ bắt đầu xử lý, chuyển chờ hoặc giải quyết theo trạng thái nguồn. Người yêu cầu hoặc người có quyền đọc toàn cục, kèm quyền tương ứng, xác nhận đóng hoặc mở lại từ Đã giải quyết; hủy từ các trạng thái đang mở được cho phép. |
| Ngoại lệ | Không được phép chuyển trạng thái, thiếu tóm tắt kết quả, phân công mất hiệu lực hoặc thiếu quyền: từ chối. Phiên bản cũ: báo xung đột. Ticket Đóng hoặc Hủy không có phép chuyển tiếp trong quy trình hiện tại. |
| Điều kiện sau | Thay đổi được lưu cùng các dữ liệu liên quan; khi thất bại không lưu chuyển trạng thái một phần. Mở lại tiếp tục dùng thời hạn SLA gốc. |
| Yêu cầu liên quan | CN-07, CN-11. |

**d) Use Case UC-12 — Trao đổi và đọc lịch sử Ticket**

Trao đổi công khai và nội bộ sử dụng cùng hồ sơ Ticket nhưng có phạm vi hiển thị khác nhau. Bảng 2.8 tập trung vào luồng thêm bình luận và đọc lại diễn biến.

**Bảng 2.8. Đặc tả Use Case trao đổi và đọc lịch sử**

| Thành phần | Nội dung |
|---|---|
| Mã và tên | UC-12 — Trao đổi và đọc lịch sử Ticket. |
| Tác nhân | Người gửi yêu cầu và người hỗ trợ có quyền trên Ticket. |
| Điều kiện trước | Có phiên hợp lệ và quyền đọc Ticket. Khi thêm nội dung, cần quyền bình luận tương ứng và Ticket chưa Đóng hoặc Hủy. |
| Sự kiện bắt đầu | Người dùng mở khu vực thảo luận hoặc gửi bình luận. |
| Luồng chính | 1. Hệ thống trả bình luận, lịch sử theo phạm vi được phép và phân trang. 2. Người dùng nhập nội dung, chọn công khai hoặc nội bộ nếu có quyền. 3. Máy chủ kiểm tra nội dung, phiên, quyền và trạng thái; xác định tác giả từ phiên. 4. Hệ thống lưu bình luận, hoạt động và thông báo liên quan. 5. Giao diện đọc lại trao đổi theo quyền hiện tại. |
| Luồng thay thế, ngoại lệ | Chỉ đọc: kết thúc sau khi tải dữ liệu. Nội dung trống hoặc quá dài: từ chối. Ghi chú nội bộ yêu cầu quyền nội bộ, phạm vi hỗ trợ hợp lệ và người viết khác người yêu cầu. Ticket kết thúc chỉ cho đọc lịch sử; mất quyền thì không trả dữ liệu nội bộ. |
| Điều kiện sau | Bình luận mới được lưu đúng tác giả, Ticket và phạm vi hiển thị. Người yêu cầu không nhận ghi chú nội bộ của chính Ticket, kể cả khi có thêm vai trò quản trị. Bình luận đã gửi không được sửa, xóa trong phạm vi hiện tại. |
| Yêu cầu liên quan | CN-08; tệp của bình luận được xử lý riêng ở UC-13, thuộc CN-09. |

**e) Use Case UC-19 — Soạn, xuất bản và thu hồi bài tri thức**

UC-19 tách quyền soạn thảo khỏi quyền xuất bản. Hai trách nhiệm có thể do cùng một tài khoản thực hiện nếu được cấp đủ quyền; hệ thống không bắt buộc phải có hai người khác nhau.

**Bảng 2.9. Đặc tả Use Case quản lý bài tri thức**

| Thành phần | Nội dung |
|---|---|
| Mã và tên | UC-19 — Soạn, xuất bản và thu hồi bài tri thức. |
| Tác nhân | Người có quyền quản lý tri thức; người có quyền xuất bản tri thức. |
| Điều kiện trước | Có phiên hợp lệ và quyền tương ứng; khi sửa, xuất bản hoặc thu hồi cần đúng phiên bản bài. |
| Sự kiện bắt đầu | Người dùng tạo, chỉnh sửa hoặc chọn xuất bản, thu hồi một bài. |
| Luồng chính | 1. Người biên tập tạo hoặc mở bản nháp, nhập nội dung và phân loại. 2. Bổ sung phạm vi áp dụng, điều kiện, các bước, kết quả, hướng liên hệ và nguồn; lưu bản nháp. 3. Người có quyền xuất bản rà soát, xác nhận được phép công khai và gửi yêu cầu. 4. Hệ thống kiểm tra quyền, phiên bản, phân loại và cấu trúc hướng dẫn. 5. Hệ thống tạo bản công khai từ nội dung hiện tại, tăng phiên bản công khai và ghi lịch sử kiểm toán. |
| Luồng thay thế, ngoại lệ | Có thể tạo bản nháp từ Ticket đã Giải quyết/Đóng mà người dùng đọc được và có tóm tắt kết quả; hoặc nhập BookStack theo UC-21. Thiếu cấu trúc, chưa phân loại, chưa xác nhận công khai hoặc phiên bản cũ: từ chối xuất bản. Người có quyền xuất bản có thể thu hồi bài. |
| Điều kiện sau | Khi xuất bản thành công, nội dung công khai phản ánh bản đã duyệt. Sửa bản nháp chưa làm đổi bản công khai. Thu hồi ngừng cung cấp bài qua truy xuất công khai sau khi thay đổi có hiệu lực. |
| Yêu cầu liên quan | CN-13; liên quan CN-14 khi nhập nguồn hoặc phục vụ truy xuất. |

Các đặc tả trên là cơ sở xác định đầu vào, điều kiện kiểm tra và kết quả mong đợi cho kiểm thử. Sơ đồ trạng thái cùng trình tự xử lý nghiệp vụ được trình bày ở mục 2.3 để làm rõ các nhánh chuyển trạng thái và sự phối hợp giữa những chức năng liên quan.
