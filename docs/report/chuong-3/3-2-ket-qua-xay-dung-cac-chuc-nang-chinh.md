# 3.2. Kết quả xây dựng các chức năng chính

Trên cơ sở thiết kế ở Chương 2, hệ thống đã xây dựng các nhóm chức năng phục vụ tiếp nhận, điều phối và theo dõi yêu cầu hỗ trợ. Các màn hình được tổ chức theo quyền của người dùng và liên kết qua dữ liệu Ticket. Phần này trình bày kết quả xây dựng chức năng; kết quả kiểm thử được trình bày riêng ở phần tiếp theo.

> **Ghi chú chuẩn bị ảnh — xóa khỏi bản nộp:**
>
> - Các đường dẫn dưới đây được mở sau địa chỉ frontend đang sử dụng, chẳng hạn `http://localhost:5173` trong Development hoặc địa chỉ bản demo ở mục 3.1.
> - Chuẩn bị tài khoản quản trị, người yêu cầu và nhân viên hỗ trợ khác nhau. Nhân viên cần có quyền hỗ trợ và là thành viên đang hoạt động của nhóm được chọn; nhóm và phòng ban cũng phải đang hoạt động. Dùng browser profile hoặc trình duyệt riêng cho từng tài khoản.
> - Chọn một danh mục đang hoạt động. Để chụp SLA, kiểm tra có chính sách đang hoạt động cho mức ưu tiên dự kiến **trước khi tạo Ticket minh họa**. Không cần sửa chính sách đang dùng chỉ để tạo ảnh.
> - Dùng cùng một Ticket minh họa xuyên suốt, ví dụ tiêu đề **“DEMO-BC - Không truy cập được mạng nội bộ”**. Đây là dữ liệu mô phỏng, không phải sự cố đã xác minh. Ghi lại mã Ticket do hệ thống cấp; không tự đặt mã trong ảnh.
> - Thứ tự thực hiện: tạo Ticket → phân công và bắt đầu xử lý → bình luận, đính kèm tệp → giải quyết → chụp SLA → người yêu cầu xác nhận đóng → xem báo cáo. Không đóng Ticket trước bước bình luận và tải tệp.
> - Số hình tạm bắt đầu từ **Hình 3.3**. Nếu đã dùng Hình 3.3 cho ảnh demo Internet ở mục 3.1, tăng toàn bộ số hình dưới đây thêm một đơn vị. Chỉ giữ ảnh chụp từ hệ thống thực tế và xóa các khối hướng dẫn sau khi chèn.

## 3.2.1. Đăng nhập và quản trị hệ thống

Chức năng đăng nhập tiếp nhận email và mật khẩu, gửi thông tin đến backend để xác thực tài khoản. Khi đăng nhập được chấp nhận, giao diện hiển thị thông tin cá nhân và các mục điều hướng tương ứng với quyền hiện tại. Người dùng có thể xem tài khoản, đổi mật khẩu và đăng xuất. Các trường hợp nhập thiếu thông tin hoặc thông tin xác thực không hợp lệ được phản hồi ngay trên biểu mẫu.

[CHÈN HÌNH 3.3: Giao diện đăng nhập hệ thống Helpdesk]

*Hình 3.3. Giao diện đăng nhập hệ thống Helpdesk*

> **Hướng dẫn chụp Hình 3.3:**
>
> 1. Mở đường dẫn `/login` trong một browser profile chưa đăng nhập.
> 2. Chụp biểu mẫu gồm Email, Mật khẩu và nút Đăng nhập. Có thể để trống các trường; không cần hiển thị mật khẩu hoặc thông tin tài khoản thật.
> 3. Sau khi chụp, đăng nhập bằng tài khoản demo phù hợp để tiếp tục các bước bên dưới.

Nhóm chức năng quản trị cung cấp màn hình quản lý tài khoản, gán các vai trò đã có và điều chỉnh quyền trong phạm vi cho phép. Quản trị viên có thể tạo tài khoản, cập nhật thông tin, gán phòng ban và thay đổi trạng thái hoạt động. Các màn hình phòng ban, nhóm hỗ trợ và danh mục yêu cầu cung cấp dữ liệu tổ chức phục vụ phân loại, phân công Ticket. Quan hệ thành viên nhóm và vai trò tài khoản được quản lý riêng, vì việc tham gia nhóm không tự cấp quyền xử lý.

[CHÈN HÌNH 3.4: Danh sách tài khoản và vai trò trong hệ thống]

*Hình 3.4. Giao diện quản lý tài khoản người dùng*

> **Hướng dẫn chụp Hình 3.4:**
>
> 1. Đăng nhập tài khoản có quyền quản lý người dùng, mở **Tài khoản người dùng** hoặc `/admin/users`.
> 2. Chuẩn bị các tài khoản demo với vai trò phù hợp. Tài khoản mới được tạo mặc định mang vai trò Người yêu cầu; việc gán vai trò hỗ trợ thực hiện tại `/admin/roles/assignments` bởi tài khoản đủ quyền.
> 3. Chụp bảng có tên tài khoản demo, vai trò hiện tại và trạng thái hoạt động. Không thay đổi vai trò của tài khoản quản trị đang dùng chỉ để chụp ảnh.
> 4. Nếu muốn minh họa thêm phân quyền, có thể chụp `/admin/roles` như một ảnh bổ sung và đánh số theo vị trí chèn thực tế. Không cần sửa quyền của vai trò.

## 3.2.2. Tạo và tra cứu yêu cầu hỗ trợ

Màn hình tạo yêu cầu cho phép người dùng nhập tiêu đề, nội dung, mức ưu tiên và danh mục. Hệ thống kiểm tra thông tin đầu vào trước khi ghi nhận; mã yêu cầu được máy chủ cấp sau khi tạo thành công. Người yêu cầu được xác định từ tài khoản đăng nhập. Với tài khoản có quyền đọc phù hợp, giao diện chuyển đến trang chi tiết Ticket vừa tạo để tiếp tục theo dõi.

[CHÈN HÌNH 3.5: Biểu mẫu tạo yêu cầu đã nhập dữ liệu minh họa]

*Hình 3.5. Giao diện tạo yêu cầu hỗ trợ*

> **Hướng dẫn chụp Hình 3.5:**
>
> 1. Đăng nhập bằng tài khoản Người yêu cầu, mở **Tạo yêu cầu** hoặc `/tickets/new`.
> 2. Nhập tiêu đề **“DEMO-BC - Không truy cập được mạng nội bộ”**. Nội dung có thể là: **“Tình huống mô phỏng phục vụ báo cáo: người dùng không truy cập được tài nguyên mạng nội bộ và cần bộ phận hỗ trợ kiểm tra.”**
> 3. Chọn danh mục đang hoạt động và mức ưu tiên đã có chính sách SLA nếu muốn minh họa SLA ở bước sau. Chụp biểu mẫu trước khi gửi, bảo đảm thấy các trường chính và nút **Gửi yêu cầu**.
> 4. Gửi yêu cầu, chờ kết quả rồi ghi lại mã Ticket để dùng xuyên suốt. Chỉ gửi một lần; nếu chưa rõ kết quả, kiểm tra danh sách trước khi gửi lại.

Màn hình danh sách hỗ trợ tìm theo tiêu đề hoặc số yêu cầu, lọc trạng thái, mức ưu tiên, tình trạng phân công và các điều kiện mở rộng. Kết quả có phân trang, hiển thị mã, tiêu đề, trạng thái, mức ưu tiên, người xử lý và ngày tạo. Dữ liệu được giới hạn theo quyền và phạm vi truy cập hiện tại. Bộ lọc được lưu trên URL để giữ ngữ cảnh khi người dùng mở chi tiết rồi quay lại danh sách.

[CHÈN HÌNH 3.6: Danh sách yêu cầu có Ticket minh họa]

*Hình 3.6. Giao diện tra cứu và theo dõi danh sách yêu cầu*

> **Hướng dẫn chụp Hình 3.6:**
>
> 1. Mở **Danh sách yêu cầu** hoặc `/tickets` bằng tài khoản vừa tạo Ticket.
> 2. Nhập `DEMO-BC` vào **Tìm trong tiêu đề**, chọn **Áp dụng bộ lọc**.
> 3. Chờ bảng có kết quả rồi chụp bộ lọc và dòng Ticket vừa tạo. Giữ rõ mã, tiêu đề và trạng thái thực tế.
> 4. Mở Ticket từ dòng kết quả để tiếp tục phần phân công; tài khoản quản trị có thể tra cứu cùng Ticket trong browser profile riêng.

## 3.2.3. Phân công và xử lý yêu cầu

Trang chi tiết tập hợp nội dung yêu cầu, thông tin phân công, các mốc thời gian và thao tác xử lý. Khối **Phân công và xử lý** cho phép tài khoản đủ quyền chọn nhóm, người xử lý và xác nhận thay đổi. Phân công không tự chuyển Ticket sang trạng thái Đang xử lý; nhân viên được giao chủ động thực hiện bước bắt đầu xử lý.

Các thao tác chuyển trạng thái được hiển thị theo quyền, trạng thái và phân công hiện tại. Khi giải quyết, người xử lý phải nhập kết quả để người yêu cầu có căn cứ kiểm tra. Sau đó, người yêu cầu có thể xác nhận đóng hoặc mở lại khi Ticket còn ở trạng thái Đã giải quyết. Những thay đổi được ghi nhận trong lịch sử hoạt động. Khi có xung đột phiên bản, giao diện yêu cầu đọc lại dữ liệu và xem xét thao tác trước khi tiếp tục.

[CHÈN HÌNH 3.7: Khối phân công và xử lý của Ticket minh họa]

*Hình 3.7. Giao diện phân công và chuyển trạng thái yêu cầu*

> **Hướng dẫn chụp Hình 3.7:**
>
> 1. Quản trị viên mở Ticket vừa tạo, đến **Phân công và xử lý**, chọn nhóm hỗ trợ và nhân viên có quyền, tư cách thành viên phù hợp. Chọn **Lưu phân công**, sau đó **Xác nhận thao tác**. Dùng quản trị viên cho lần phân công ban đầu khi Ticket chưa thuộc nhóm nào.
> 2. Trong browser profile của nhân viên được giao, mở Ticket, chọn **Bắt đầu / tiếp tục xử lý**, chọn **Xem lại chuyển trạng thái** rồi xác nhận.
> 3. Chụp vùng **Phân công và xử lý**, thể hiện nhóm hiện tại, người xử lý hiện tại và thao tác được phép. Có thể chụp thêm nhãn trạng thái nếu cùng nằm trong vùng hiển thị.
> 4. Giữ Ticket ở trạng thái Đang xử lý để thực hiện bình luận và đính kèm tệp ở mục 3.2.4. Chưa xác nhận đóng tại bước này.

## 3.2.4. Trao đổi thông tin, tệp đính kèm và thông báo

Hệ thống cung cấp bình luận công khai trong phạm vi Ticket và ghi chú nội bộ dành cho người hỗ trợ được phép. Bình luận công khai phục vụ trao đổi giữa người yêu cầu và bộ phận hỗ trợ; ghi chú nội bộ phục vụ phối hợp xử lý. Người yêu cầu không đọc được nội dung nội bộ của chính Ticket, kể cả khi tài khoản đồng thời có vai trò khác.

Chức năng tệp đính kèm hỗ trợ chọn tệp, kiểm tra định dạng, dung lượng, tải lên và tải xuống theo quyền. Giao diện hiển thị tên, kích thước và phạm vi của tệp sau khi lưu. Tệp gắn với bình luận kế thừa phạm vi truy cập của bình luận đó. Lịch sử hoạt động được trình bày riêng để người dùng theo dõi diễn biến xử lý bên cạnh nội dung trao đổi.

[CHÈN HÌNH 3.8: Bình luận và tệp đính kèm của Ticket minh họa]

*Hình 3.8. Giao diện trao đổi thông tin và quản lý tệp đính kèm*

> **Hướng dẫn chụp Hình 3.8:**
>
> 1. Khi Ticket còn Đang xử lý, nhân viên được giao mở **Thảo luận**, chọn **Bình luận công khai**, nhập phản hồi minh họa rồi chọn **Gửi bình luận**. Dùng nhân viên khác người tạo Ticket để phản hồi có thể được xét là phản hồi SLA hợp lệ.
> 2. Ở **File đính kèm**, chọn **File công khai**, dùng một tệp minh họa đúng định dạng và giới hạn đang hiển thị, sau đó chọn **Tải file lên**. Chờ tệp xuất hiện trong danh sách; không chụp lúc mới chọn tệp mà chưa lưu.
> 3. Chụp phần thảo luận có bình luận đã lưu và phần tệp có tên, kích thước, nút **Tải xuống**. Nếu trang dài, có thể đặt hai ảnh cắt liên tiếp dưới cùng chú thích thay vì thu nhỏ toàn trang.
> 4. Để đối chiếu nội bộ, nhân viên có thể gửi một ghi chú mô phỏng, sau đó mở Ticket bằng Người yêu cầu để quan sát phạm vi hiển thị. Việc kiểm tra API không trả nội dung nội bộ thuộc phần kiểm thử, không kết luận chỉ từ ảnh giao diện.

Các cập nhật liên quan được chuyển đến người nhận phù hợp qua chức năng thông báo. Màn hình **Thông báo** hỗ trợ lọc theo trạng thái đọc, mở chi tiết và đánh dấu đã đọc. SignalR hỗ trợ báo có thay đổi để giao diện đọc lại dữ liệu; thông báo được lưu để người dùng có thể xem khi quay lại. Việc mở thông báo và tài nguyên liên quan tiếp tục phụ thuộc quyền truy cập hiện tại.

> **Ảnh thông báo bổ sung nếu cần:** Sau khi nhân viên phản hồi hoặc thay đổi trạng thái, chuyển sang tài khoản Người yêu cầu và mở `/notifications`. Chụp danh sách có thông báo liên quan, thời điểm và trạng thái đọc. Không dùng chính tài khoản thực hiện thao tác để mặc định chờ thông báo cho thao tác của mình. Nếu chèn ảnh, điều chỉnh các số hình tiếp theo theo thứ tự thực tế.

## 3.2.5. Theo dõi SLA và báo cáo thống kê

Chức năng quản lý SLA cho phép cấu hình mục tiêu phản hồi và giải quyết theo mức ưu tiên. Khi tạo Ticket có chính sách phù hợp đang hoạt động, hệ thống lưu các mục tiêu và thời hạn vào snapshot của Ticket. Khối **SLA của yêu cầu** hiển thị chính sách khi áp dụng, hạn phản hồi, hạn giải quyết, mốc hoàn thành và tình trạng vi phạm. Ticket không có snapshot được thông báo chưa có SLA, thay vì tự bổ sung thời hạn khi chính sách được tạo sau đó.

SLA hiện được tính liên tục 24/7; trạng thái Chờ người yêu cầu không tạm dừng thời gian. Phản hồi công khai hợp lệ của người xử lý được xét cho mốc phản hồi đầu tiên; ghi chú nội bộ và tải tệp không thay thế mốc này. Các thông tin hiển thị giúp phân biệt mục tiêu thời hạn với kết quả thực hiện trên từng yêu cầu.

[CHÈN HÌNH 3.9: Thông tin SLA của Ticket minh họa]

*Hình 3.9. Giao diện theo dõi thời hạn và kết quả SLA của yêu cầu*

> **Hướng dẫn chụp Hình 3.9:**
>
> 1. Sử dụng Ticket đã có snapshot SLA từ khi tạo và đã được nhân viên phản hồi công khai ở mục 3.2.4.
> 2. Sau khi hoàn tất phần bình luận, tải tệp, nhân viên chọn **Giải quyết yêu cầu**, nhập **Kết quả giải quyết**, xem lại và xác nhận thao tác.
> 3. Mở **SLA của yêu cầu**, chọn **Tải lại SLA**, chờ hiện dữ liệu. Chụp tên chính sách, các hạn chót và mốc phản hồi, giải quyết thực tế. Không cần cố tạo vi phạm để chụp.
> 4. Nếu hiện **Yêu cầu chưa có SLA**, không sửa ảnh hoặc kỳ vọng bật chính sách sẽ cập nhật Ticket cũ. Chuẩn bị một Ticket mới sau khi có chính sách phù hợp, rồi thực hiện lại luồng minh họa cho Ticket đó.
> 5. Sau khi chụp, tài khoản Người yêu cầu có thể chọn **Xác nhận và đóng** nếu tình huống mô phỏng đã hoàn tất.

Màn hình **Tổng quan** và **Báo cáo Ticket** cung cấp số lượng yêu cầu, phân bố theo trạng thái, mức ưu tiên, nhóm, nhân viên và số Ticket tạo theo ngày. Người dùng có thể chọn khoảng thời gian tạo Ticket cùng các điều kiện lọc. Số liệu phản ánh trạng thái và phân công hiện tại của các Ticket thuộc tập lọc, trong phạm vi được phép đọc; không mặc định là số lần chuyển trạng thái trong kỳ.

Báo cáo SLA trình bày các mẫu đánh giá và tỷ lệ tương ứng. Trường hợp chưa có mẫu được thể hiện riêng, không quy đổi thành tỷ lệ đạt. Cách trình bày này hỗ trợ xem đồng thời khối lượng yêu cầu và tình hình thực hiện thời hạn mà vẫn giữ rõ phạm vi dữ liệu của báo cáo.

[CHÈN HÌNH 3.10: Báo cáo Ticket với bộ lọc và dữ liệu thực tế]

*Hình 3.10. Giao diện tổng hợp và thống kê yêu cầu hỗ trợ*

> **Hướng dẫn chụp Hình 3.10:**
>
> 1. Đăng nhập quản trị viên hoặc tài khoản có quyền đọc phù hợp, mở **Báo cáo** hoặc `/reports/tickets`.
> 2. Chọn **Tạo từ** và **Tạo đến** bao phủ thời điểm tạo các Ticket minh họa, áp dụng bộ lọc rồi chờ dữ liệu hiển thị.
> 3. Chụp bộ lọc, các chỉ số tổng hợp và biểu đồ theo trạng thái, độ ưu tiên. Nếu muốn minh họa bảng theo nhóm hoặc nhân viên, chụp thêm phần tương ứng và ghi rõ cùng bộ lọc.
> 4. Giữ nguyên số liệu thực tế. Không đặt trước tổng Ticket hoặc tỷ lệ SLA; các con số còn phụ thuộc dữ liệu có sẵn, thời điểm chốt và quyền tài khoản.

## 3.2.6. Tra cứu tri thức và theo dõi sự cố chung

Kho tri thức cung cấp màn hình tra cứu hướng dẫn đã xuất bản theo từ khóa, chủ đề và nguồn nội dung. Người đọc mở bài để xem hướng dẫn; tài khoản đã đăng nhập có thể đánh giá hữu ích hoặc ghi nhận đã tự giải quyết. Tại biểu mẫu tạo Ticket, chức năng tìm hướng dẫn liên quan sử dụng tiêu đề đã nhập để hỗ trợ người dùng tra cứu trước khi gửi yêu cầu.

Người có quyền có thể biên soạn, lưu bản nháp và xuất bản nội dung. Ticket đã giải quyết hoặc đã đóng có thể được dùng để khởi tạo bản nháp tri thức khi tài khoản được phép. Bản nháp cần được biên soạn, rà soát và xuất bản trước khi xuất hiện ở khu vực tra cứu. Dữ liệu minh họa được phân loại riêng và chỉ hiển thị khi chọn nguồn tương ứng.

[CHÈN HÌNH 3.11: Bài hướng dẫn đã xuất bản trong kho tri thức]

*Hình 3.11. Giao diện tra cứu và xem hướng dẫn trong kho tri thức*

> **Hướng dẫn chụp Hình 3.11:**
>
> 1. Dùng bài đã xuất bản trong môi trường demo. Nếu chưa có, tài khoản đủ quyền mở **Biên soạn tri thức** tại `/admin/knowledge`, tạo bài minh họa với phân loại **Demo**, điền đầy đủ nội dung và các trường hướng dẫn, lưu rồi rà soát, xuất bản theo biểu mẫu. Không công bố dữ liệu giả thành nội dung phục vụ thực tế.
> 2. Mở **Tra cứu tri thức** tại `/knowledge`. Trong **Nguồn nội dung**, chọn **Dữ liệu minh họa**, nhập từ khóa phù hợp rồi chọn **Tra cứu**.
> 3. Mở bài từ kết quả và chụp tiêu đề, chủ đề, nội dung hướng dẫn. Giữ nhãn dữ liệu minh họa trong ảnh nếu đang dùng dữ liệu Demo.
> 4. Nếu cần thấy các nút đánh giá, đăng nhập trước khi chụp. Chỉ ghi nhận đánh giá khi đã thao tác thực tế; không suy ra tỷ lệ hiệu quả từ số liệu minh họa.

Chức năng sự cố chung cung cấp thông tin ảnh hưởng và tiến trình xử lý được công bố cho nhiều người dùng. Người đọc có thể lọc sự cố đang diễn ra hoặc đã khắc phục, xem các cập nhật; tài khoản đăng nhập có thể xác nhận mình cũng gặp vấn đề khi điều kiện cho phép. Nội dung xuất bản được quản lý riêng với bản soạn thảo, giúp việc chỉnh sửa nội bộ không tự thay đổi thông tin đang công khai.

> **Ảnh sự cố bổ sung nếu cần:** Mở `/incidents`, chọn nguồn **Dữ liệu minh họa** nếu sử dụng sự cố Demo, chọn tình trạng phù hợp rồi mở một sự cố đã xuất bản. Chụp tiêu đề, trạng thái và **Tiến trình xử lý**. Có thể bổ sung ảnh sau Hình 3.11, đánh số theo thứ tự thực tế; không cần tạo nhiều sự cố chỉ để tăng số ảnh.
