# 2.5. Thiết kế phân quyền và giao diện

Hệ thống Helpdesk phục vụ nhiều nhóm người dùng trên cùng nguồn dữ liệu. Thiết kế phân quyền cần xác định người dùng được thực hiện chức năng nào và được tác động đến những yêu cầu hỗ trợ nào. Giao diện sử dụng kết quả kiểm tra quyền để trình bày chức năng phù hợp, đồng thời thể hiện rõ trạng thái xử lý và phản hồi khi thao tác không được chấp nhận.

## 2.5.1. Phân quyền theo vai trò

Hệ thống áp dụng phân quyền theo vai trò, trong đó mỗi vai trò được gán một tập quyền chức năng. Một tài khoản có thể mang nhiều vai trò; tập quyền của tài khoản được tổng hợp từ các vai trò đang được gán. Khi xử lý yêu cầu, backend kiểm tra quyền và tình trạng tài khoản, phiên đăng nhập dựa trên dữ liệu hiện tại.

Bốn vai trò khởi tạo gồm Người yêu cầu (Requester), Nhân viên hỗ trợ (SupportAgent), Trưởng nhóm (TeamLeader) và Quản trị hệ thống (SystemAdmin). Bảng 2.15 trình bày cách cấp quyền mặc định. Cách bố trí này cho phép người yêu cầu theo dõi công việc của mình, nhân viên tham gia xử lý trong nhóm, trưởng nhóm điều phối công việc và quản trị viên quản lý cấu hình chung.

**Bảng 2.15. Ma trận quyền mặc định của các vai trò**

| Nhóm quyền chức năng | Người yêu cầu | Nhân viên hỗ trợ | Trưởng nhóm | Quản trị |
|---|:---:|:---:|:---:|:---:|
| Tạo yêu cầu hỗ trợ | Có | Có | Có | Có |
| Đọc yêu cầu của bản thân | Có | Có | Có | Có |
| Đọc yêu cầu thuộc nhóm hỗ trợ | — | Có | Có | Có |
| Đọc toàn bộ yêu cầu | — | — | — | Có |
| Gửi bình luận công khai trong Ticket | Có | Có | Có | Có |
| Đọc và gửi ghi chú nội bộ | — | Có | Có | Có |
| Cập nhật trạng thái xử lý | — | Có | Có | Có |
| Phân công nhóm và người xử lý | — | — | Có | Có |
| Xác nhận hoàn tất, mở lại, hủy yêu cầu | Có | Có | Có | Có |
| Quản lý nhóm hỗ trợ | — | — | Có | Có |
| Quản lý tài khoản, vai trò và quyền | — | — | — | Có |
| Quản lý phòng ban, danh mục yêu cầu | — | — | — | Có |
| Quản lý chính sách SLA | — | — | — | Có |
| Quản lý và xuất bản tri thức, sự cố chung | — | — | — | Có |

Trong bảng, “Có” biểu thị quyền được cấp khi khởi tạo vai trò; dấu “—” biểu thị quyền không được cấp mặc định. Quyền có thể được điều chỉnh qua chức năng quản trị. Các quyền quản lý và xuất bản tri thức, sự cố chung là những quyền riêng biệt, dù được gộp trong một dòng để thuận tiện trình bày.

Việc có quyền chức năng chưa đủ để thực hiện mọi thao tác. Nhân viên cập nhật trạng thái phải đáp ứng điều kiện phân công; trưởng nhóm điều phối trong phạm vi nhóm mình phụ trách. Quyền quản lý nhóm của trưởng nhóm chủ yếu phục vụ quản lý thành viên thông thường trong nhóm, còn các thao tác quản trị toàn hệ thống chịu điều kiện riêng. Xác nhận hoàn tất, mở lại và hủy yêu cầu cần đúng người yêu cầu hoặc tài khoản có quyền đọc toàn bộ kèm quyền thao tác tương ứng, đồng thời tuân thủ trạng thái Ticket.

Hệ thống không suy ra quyền xử lý chỉ từ tên vai trò. Chẳng hạn, tên vai trò TeamLeader không thay thế quan hệ trưởng nhóm đang hoạt động trong bảng thành viên nhóm. Tương tự, tài khoản quản trị vẫn chịu các ràng buộc nghiệp vụ khi thực hiện lệnh trên Ticket.

## 2.5.2. Kiểm soát truy cập theo phạm vi dữ liệu

Backend kết hợp quyền chức năng với kiểm tra trên từng tài nguyên. Đối với Ticket, người dùng được đọc dữ liệu khi thỏa mãn ít nhất một trong ba điều kiện sau:

- Có quyền đọc yêu cầu của bản thân và là người yêu cầu của Ticket.
- Có quyền đọc theo nhóm và là thành viên đang hoạt động của nhóm được phân công; nhóm và phòng ban quản lý nhóm cũng phải đang hoạt động.
- Có quyền đọc toàn bộ Ticket.

Việc cùng phòng ban hoặc được ghi nhận là người xử lý không tự tạo quyền đọc nếu thiếu quyền và điều kiện phạm vi tương ứng. Ticket chưa được phân nhóm cần tài khoản có quyền đọc toàn bộ và phân công để thực hiện phân công ban đầu. Điều kiện đọc được áp dụng trước khi phân trang danh sách và tổng hợp báo cáo, nhằm giữ kết quả hiển thị trong phạm vi người dùng được phép truy cập.

Hình 2.10 khái quát các lớp kiểm tra đối với chức năng Ticket cần đăng nhập.

![Các lớp kiểm soát truy cập Ticket](assets/hinh-2-10-kiem-soat-truy-cap-ticket.png)

*Hình 2.10. Các lớp kiểm soát truy cập và thao tác trên Ticket*

Sơ đồ thể hiện các điều kiện cần kiểm tra, không mô tả thứ tự thực thi chi tiết của từng API. Ngoài phiên hợp lệ, quyền chức năng và phạm vi dữ liệu, lệnh cập nhật còn phải đáp ứng quy tắc trạng thái, phân công và phiên bản dữ liệu đã trình bày ở mục 2.3. Tài nguyên không tồn tại hoặc nằm ngoài phạm vi có thể cùng được phản hồi bằng lỗi không tìm thấy để hạn chế tiết lộ thông tin.

Nội dung thảo luận được tách thành bình luận công khai trong Ticket và ghi chú nội bộ. “Công khai” ở đây là nội dung dành cho những người được đọc Ticket, không phải nội dung mở cho mọi người trên Internet. Người yêu cầu của chính Ticket không được đọc ghi chú nội bộ, kể cả khi tài khoản đồng thời mang vai trò hỗ trợ hoặc quản trị. Tệp gắn với ghi chú nội bộ kế thừa giới hạn truy cập của ghi chú. Thông báo liên quan cũng phải được kiểm tra theo người nhận và quyền truy cập hiện tại.

Frontend kiểm tra quyền để chọn mục điều hướng và bảo vệ đường dẫn. Tại màn hình chi tiết, giao diện sử dụng khả năng thao tác do API trả về, như được phân công, được chuyển trạng thái hoặc được đọc nội bộ. Backend tiếp tục kiểm tra khi nhận lệnh, vì quyền và dữ liệu có thể thay đổi sau thời điểm mở trang. Cách thiết kế này giúp thao tác hiển thị phù hợp với ngữ cảnh mà vẫn giữ quyết định truy cập tại máy chủ.

Các trang tri thức và sự cố chung đã xuất bản cho phép khách chưa đăng nhập tra cứu. Bản nháp và thao tác quản trị chịu quyền riêng; việc đánh giá tri thức hoặc ghi nhận bị ảnh hưởng bởi sự cố yêu cầu đăng nhập. Quyền đọc nội dung đã xuất bản không mở rộng sang dữ liệu Ticket liên quan.

## 2.5.3. Thiết kế các màn hình chính

Giao diện sau đăng nhập sử dụng bố cục chung gồm thanh điều hướng bên trái, thanh thông tin phía trên và vùng nội dung chính. Thanh điều hướng chia thành các nhóm Cá nhân, Yêu cầu hỗ trợ, Quản trị và Theo dõi; từng mục được hiển thị theo quyền tài khoản. Thanh phía trên cung cấp thông tin người dùng, thông báo và thao tác tài khoản. Trên màn hình nhỏ, thanh điều hướng chuyển thành trình đơn có thể mở, đóng.

Bảng 2.16 mô tả các nhóm màn hình và thông tin cần trình bày.

**Bảng 2.16. Thiết kế các nhóm màn hình chính**

| Nhóm màn hình | Nội dung và thao tác chính | Điều kiện truy cập |
|---|---|---|
| Đăng nhập, tài khoản và bảo mật | Đăng nhập, xem thông tin cá nhân, đổi mật khẩu, đăng xuất | Trang đăng nhập dành cho người chưa có phiên; thông tin cá nhân yêu cầu phiên hợp lệ |
| Danh sách và tạo yêu cầu | Tìm kiếm, lọc, phân trang; nhập tiêu đề, mô tả, danh mục và mức ưu tiên để tạo Ticket | Quyền đọc tương ứng đối với danh sách; quyền tạo đối với biểu mẫu tạo yêu cầu |
| Chi tiết yêu cầu | Nội dung, thông tin phân công, thao tác xử lý, SLA, tệp, thảo luận và lịch sử | Quyền đọc Ticket; từng thao tác và nội dung tiếp tục kiểm tra phạm vi riêng |
| Tài khoản và dữ liệu quản trị | Quản lý người dùng, vai trò, phòng ban, nhóm hỗ trợ và danh mục | Quyền quản trị tương ứng; quản lý nhóm còn phụ thuộc phạm vi phụ trách |
| Thông báo, tổng quan, báo cáo và SLA | Theo dõi thông báo cá nhân, số liệu Ticket trong phạm vi, cấu hình chính sách SLA | Phiên hợp lệ cho thông báo; quyền đọc Ticket cho báo cáo; quyền quản lý SLA cho chính sách |
| Tri thức và sự cố chung | Tra cứu nội dung đã xuất bản; biên soạn, xuất bản theo quyền | Tra cứu công khai; các thao tác đánh giá, ghi nhận ảnh hưởng và quản trị áp dụng điều kiện riêng |

Hai màn hình danh sách và chi tiết là nơi người dùng thường xuyên theo dõi, xử lý yêu cầu. Hình 2.11 và Hình 2.12 là bản phác thảo bố cục dựa trên các thành phần trong mã nguồn hiện tại. Các hình lược bỏ chi tiết trang trí và dữ liệu cụ thể để tập trung vào tổ chức thông tin; đây không phải ảnh chụp màn hình chạy thực tế.

![Phác thảo bố cục màn hình danh sách yêu cầu](assets/hinh-2-11-bo-cuc-danh-sach-yeu-cau.png)

*Hình 2.11. Phác thảo bố cục màn hình danh sách yêu cầu*

Màn hình danh sách đặt tiêu đề và thao tác tạo yêu cầu ở phía trên. Bộ lọc chính gồm tiêu đề, số yêu cầu, trạng thái và mức ưu tiên; các điều kiện mở rộng hỗ trợ lọc theo người yêu cầu, người xử lý, tình trạng phân công và thời gian tạo. Bảng kết quả trình bày mã, tiêu đề, trạng thái, mức ưu tiên, người xử lý và ngày tạo. Bộ lọc được thể hiện trên URL để duy trì ngữ cảnh khi đi đến chi tiết rồi quay lại danh sách. Nút tạo yêu cầu chỉ xuất hiện khi tài khoản có quyền tương ứng.

![Phác thảo bố cục màn hình chi tiết yêu cầu](assets/hinh-2-12-bo-cuc-chi-tiet-yeu-cau.png)

*Hình 2.12. Phác thảo bố cục màn hình chi tiết yêu cầu*

Màn hình chi tiết tổ chức thông tin thành các khối theo chiều dọc. Phần đầu nhận diện Ticket bằng mã, tiêu đề, trạng thái và mức ưu tiên. Các khối tiếp theo trình bày nội dung, kết quả giải quyết khi có, thông tin yêu cầu, thao tác xử lý và SLA. Khối tạo bản nháp tri thức chỉ xuất hiện khi Ticket ở trạng thái phù hợp và tài khoản có quyền. Phần tệp đính kèm, thảo luận và lịch sử hoạt động được đặt phía dưới để người dùng theo dõi diễn biến xử lý trong cùng trang.

Khối thao tác xử lý chỉ cung cấp các bước chuyển được máy chủ cho phép tại thời điểm đọc. Khi phân công, danh sách nhóm và người xử lý cũng được giới hạn theo phạm vi. Trong phần thảo luận, lựa chọn xem và gửi nội bộ chỉ dành cho tài khoản được phép trên Ticket đó. Việc tách các khối này giúp người dùng phân biệt thông tin đang xem với hành động chuẩn bị thực hiện.

## 2.5.4. Thiết kế trạng thái và phản hồi giao diện

Giao diện sử dụng các thành phần chung cho trạng thái đang tải, chưa có dữ liệu và lỗi. Biểu mẫu gắn nhãn cho trường nhập, hiển thị thông báo kiểm tra dữ liệu và khóa thao tác gửi trong thời gian xử lý. Trạng thái Ticket được trình bày bằng nhãn chữ; thông tin không chỉ phụ thuộc vào màu sắc. Bảng 2.17 nêu cách phản hồi trong các tình huống chính.

**Bảng 2.17. Trạng thái và phản hồi trên giao diện**

| Tình huống | Cách thể hiện và xử lý |
|---|---|
| Đang tải hoặc kiểm tra lại quyền | Hiển thị trạng thái chờ; tại trang chi tiết, tạm ẩn nội dung cũ trong lúc xác minh lại quyền truy cập |
| Danh sách rỗng | Thông báo chưa có kết quả trong phạm vi, bộ lọc và trang hiện tại; cho phép điều chỉnh bộ lọc |
| Dữ liệu nhập chưa hợp lệ | Hiển thị lỗi tại biểu mẫu hoặc trường liên quan để người dùng sửa; backend vẫn kiểm tra lại đầu vào |
| Phiên không hợp lệ hoặc hết hạn | Dừng truy cập dữ liệu riêng tư; yêu cầu đăng nhập lại khi không thể duy trì phiên hợp lệ |
| Thiếu quyền hoặc không tìm thấy Ticket | Hiển thị thông báo phù hợp; nội dung chi tiết bị từ chối không tiếp tục xuất hiện bên dưới thông báo |
| Xung đột phiên bản khi xử lý Ticket | Giữ bản nhập của thao tác, yêu cầu tải lại và xem xét dữ liệu mới trước khi tiếp tục |
| Mất phản hồi khi gửi lệnh cập nhật | Thông báo chưa xác định được kết quả, giữ khóa gửi và yêu cầu tải lại để kiểm tra; không tự gửi lại lệnh |
| Thao tác thành công | Thông báo theo kết quả API và cập nhật dữ liệu liên quan; không báo thành công chỉ vì người dùng đã bấm nút |

Khi đăng xuất hoặc thay đổi danh tính, hệ thống xóa dữ liệu riêng tư trong bộ nhớ đệm trước khi công bố trạng thái tài khoản mới. Khi phát hiện thay đổi quyền, giao diện kiểm tra lại thông tin và dữ liệu liên quan. Sự kiện thời gian thực được dùng để yêu cầu đọc lại dữ liệu, còn kết quả API là căn cứ hiển thị. Những cơ chế này hỗ trợ giữ giao diện nhất quán với quyền và trạng thái xử lý hiện tại.
