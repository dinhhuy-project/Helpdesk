# 2.4. Thiết kế kiến trúc và cơ sở dữ liệu

Kiến trúc hệ thống xác định trách nhiệm của từng thành phần và cách phối hợp để thực hiện quy trình ở mục 2.3. Thiết kế cơ sở dữ liệu xác định nơi lưu thông tin tài khoản, tổ chức, Ticket, SLA, thông báo và tri thức, cùng những liên kết cần được bảo toàn. Hai phần thiết kế này hỗ trợ việc kiểm soát truy cập và lưu thay đổi nghiệp vụ nhất quán.

## 2.4.1. Kiến trúc tổng thể

Hệ thống gồm giao diện Web xây dựng bằng React và TypeScript, backend ASP.NET Core Web API trên .NET 8, PostgreSQL lưu dữ liệu nghiệp vụ và MinIO lưu nội dung tệp. SignalR phục vụ cập nhật thời gian thực. Các tích hợp Ollama, BookStack và Wikipedia được sử dụng khi có cấu hình phù hợp, không phải điều kiện để vận hành quy trình Ticket.

Backend được tổ chức theo mô hình Modular Monolith. Các nhóm chức năng cùng được triển khai trong một ứng dụng, nhưng mã nguồn được chia theo trách nhiệm và tính năng. Lựa chọn này giữ việc triển khai và phối hợp giao dịch trong phạm vi một backend, phù hợp với quy mô đồ án. Hệ thống chưa tách các mô-đun thành những dịch vụ độc lập.

Hình 2.6 trình bày các thành phần và tương tác chính.

![Kiến trúc tổng thể hệ thống Helpdesk](assets/hinh-2-6-kien-truc-he-thong.png)

*Hình 2.6. Kiến trúc tổng thể hệ thống Helpdesk*

Các khối API, Application, Domain và Infrastructure là những phần tổ chức mã nguồn trong cùng project backend. Hình biểu diễn tương tác chính, không phải sơ đồ đầy đủ về quan hệ phụ thuộc giữa các lớp. Trách nhiệm của từng thành phần được mô tả trong Bảng 2.12.

**Bảng 2.12. Trách nhiệm của các thành phần kiến trúc**

| Thành phần | Trách nhiệm trong hệ thống |
|---|---|
| Frontend | Tổ chức trang và tính năng, hiển thị dữ liệu, tiếp nhận thao tác. Axios gửi yêu cầu; TanStack Query quản lý dữ liệu từ API; các thành phần quản lý phiên và kết nối thời gian thực phối hợp cập nhật giao diện. |
| API và Controllers | Tiếp nhận HTTP request, áp dụng xác thực và chính sách truy cập, chuyển dữ liệu đến dịch vụ xử lý, trả DTO hoặc lỗi có cấu trúc. |
| Application | Biểu diễn các Use Case, kiểm tra đầu vào và điều phối xử lý thông qua các giao diện truy cập dữ liệu, dịch vụ liên quan. |
| Domain | Định nghĩa thực thể, trạng thái, mức ưu tiên và quy tắc như chuyển trạng thái Ticket, tính và đánh giá SLA; độc lập với công nghệ lưu trữ. |
| Infrastructure | Triển khai các giao diện bằng EF Core, PostgreSQL, MinIO và dịch vụ tích hợp; thực hiện truy vấn, giao dịch và kiểm tra phạm vi dữ liệu ở các điểm truy cập. |
| Hubs và tác vụ nền | Quản lý kết nối được xác thực hoặc công khai theo chức năng; phát tín hiệu, xử lý thông báo, phát hiện SLA quá hạn và dọn đối tượng tải lên không hoàn tất. |
| PostgreSQL và MinIO | PostgreSQL lưu dữ liệu và metadata; MinIO lưu nội dung tệp riêng tư. Backend kiểm soát việc đọc, ghi giữa hai thành phần này. |

Frontend tổ chức theo tính năng như tài khoản, Ticket, SLA, báo cáo và cộng đồng. Các phần dùng chung gồm HTTP client, cấu hình, thành phần giao diện và cơ chế quản lý phiên. Cách bố trí này đặt trang, lời gọi API và kiểu dữ liệu liên quan gần nhau để thuận tiện khi thay đổi một chức năng.

Trong cấu hình demo, Nginx phục vụ frontend và chuyển tiếp các đường dẫn API, Hub đến backend. Docker Compose mô tả những dịch vụ cần khởi chạy và vùng dữ liệu được duy trì. Redis có trong cấu hình hạ tầng phát triển nhưng chưa được dùng làm cache hoặc backplane thời gian thực, nên không nằm trong luồng xử lý nghiệp vụ hiện tại.

## 2.4.2. Tổ chức luồng trao đổi dữ liệu

Luồng xử lý một thao tác nghiệp vụ được tổ chức như sau:

1. Người dùng thao tác trên trang; frontend kiểm tra biểu mẫu và gửi request qua HTTP client. Với API cần đăng nhập, request sử dụng thông tin xác thực của phiên hiện tại.
2. Backend xác thực, kiểm tra dữ liệu và gọi dịch vụ của chức năng tương ứng. Quyền thao tác và phạm vi tài nguyên được kiểm tra tại máy chủ; việc ẩn nút ở giao diện chỉ phục vụ trải nghiệm sử dụng.
3. Thành phần truy cập dữ liệu đọc hoặc ghi qua EF Core. Các thay đổi cần nhất quán được đặt trong giao dịch cùng lịch sử, cập nhật SLA và thông báo liên quan.
4. API trả DTO phù hợp để frontend cập nhật dữ liệu. Sau khi thay đổi đã lưu, tín hiệu thời gian thực có thể yêu cầu các giao diện liên quan đọc lại thông tin theo quyền hiện tại.

Frontend không truy cập trực tiếp PostgreSQL hoặc sử dụng thông tin quản trị MinIO. Khi tải tệp, backend kiểm tra quyền rồi thực hiện thao tác với dịch vụ lưu trữ. Dữ liệu phản hồi không sử dụng trực tiếp toàn bộ thực thể EF Core, nhằm xác định rõ những trường được phép trả cho từng chức năng.

Đối với trợ lý local, backend truy xuất các đoạn hướng dẫn thực tế đã được duyệt, yêu cầu mô hình lựa chọn đoạn phù hợp rồi kiểm tra lại nguồn trước khi phản hồi. Mô hình không được cấp khả năng thao tác Ticket hoặc đọc toàn bộ dữ liệu nội bộ. Việc nhập BookStack tạo bản nháp để biên tập, còn Wikipedia là nguồn tham khảo riêng, không tự trở thành tài liệu đã duyệt của trợ lý.

## 2.4.3. Thiết kế mô hình dữ liệu

Thiết kế persistence hiện tại ánh xạ **24 bảng ứng dụng trong 4 schema PostgreSQL**, không tính bảng theo dõi migration của EF Core. Các schema phân chia phạm vi dữ liệu trong cùng cơ sở dữ liệu, không đại diện cho bốn cơ sở dữ liệu hoặc dịch vụ độc lập. Bảng 2.13 liệt kê các nhóm dữ liệu.

**Bảng 2.13. Phân nhóm bảng trong cơ sở dữ liệu**

| Schema và nhóm | Số bảng | Các bảng | Nội dung lưu trữ |
|---|---:|---|---|
| identity | 8 | users, external_identities, roles, permissions, user_roles, role_permissions, refresh_tokens, identity_audit_logs | Tài khoản, vai trò, quyền, phiên và lịch sử kiểm toán quản trị. |
| organization | 3 | departments, support_teams, support_team_members | Phòng ban, nhóm hỗ trợ và quan hệ thành viên. |
| helpdesk — Ticket, tệp và SLA | 8 | ticket_categories, tickets, ticket_comments, ticket_attachments, attachment_upload_intents, ticket_activities, sla_policies, ticket_slas | Yêu cầu hỗ trợ, trao đổi, lịch sử, tệp và thời hạn xử lý. |
| helpdesk — Tri thức và sự cố | 4 | community_entries, incident_updates, incident_affected_users, knowledge_feedback | Bài tri thức, sự cố chung, tiến trình và phản hồi người dùng. |
| communication | 1 | notifications | Thông báo, trạng thái đọc và trạng thái phát tín hiệu. |

Các ERD dưới đây trích những thuộc tính và quan hệ chính để giải thích thiết kế. PK là khóa chính, FK là khóa ngoại, UQ là ràng buộc duy nhất; dấu hỏi biểu diễn cột có thể NULL. Ký hiệu 1, 0..1 và 0..* lần lượt chỉ một, không hoặc một, không hoặc nhiều bản ghi liên quan. Dấu † đánh dấu khóa ngoại được lược đường nối để tránh chồng chéo; các khóa ngoại này vẫn tồn tại trong mô hình persistence.

**a) Tài khoản, phân quyền và cơ cấu tổ chức**

Hình 2.7 trình bày các quan hệ chính của tài khoản, vai trò, quyền và nhóm hỗ trợ.

![ERD tài khoản, phân quyền và cơ cấu tổ chức](assets/hinh-2-7-erd-tai-khoan-to-chuc.png)

*Hình 2.7. ERD nhóm tài khoản, phân quyền và cơ cấu tổ chức*

Quan hệ nhiều–nhiều giữa người dùng và vai trò được biểu diễn qua user_roles; quan hệ giữa vai trò và quyền qua role_permissions. Khóa chính ghép của các bảng liên kết ngăn việc gán trùng cùng một cặp. Quyền hiệu lực được xác định từ các vai trò của người dùng, sau đó kết hợp với phạm vi tài nguyên để quyết định thao tác.

Người dùng có thể chưa thuộc phòng ban, trong khi mỗi nhóm hỗ trợ phải thuộc một phòng ban. Bảng support_team_members liên kết người dùng với nhóm và lưu trạng thái thành viên, tư cách trưởng nhóm. Phòng ban của người dùng và tư cách thành viên nhóm là hai quan hệ riêng; cùng phòng ban không tự tạo quyền đọc Ticket của nhóm.

refresh_tokens lưu mã băm token, thời hạn, trạng thái thu hồi và liên kết thay thế token. identity_audit_logs lưu các thay đổi quản trị cùng thông tin tác nhân, đối tượng liên quan và dữ liệu kiểm toán. Hai bảng identity_audit_logs và external_identities được liệt kê trong danh mục nhưng lược khỏi hình. external_identities chuẩn bị cấu trúc liên kết danh tính ngoài; sự tồn tại của bảng không đồng nghĩa luồng đăng nhập Google hoặc Microsoft đã được triển khai.

**b) Ticket, tệp, SLA và thông báo**

Hình 2.8 trình bày nhóm dữ liệu xử lý yêu cầu. Các quan hệ đến người dùng và nhóm hỗ trợ được thể hiện bằng tên khóa ngoại, lược một số đường nối để giữ sơ đồ dễ đọc.

![ERD Ticket, tệp, SLA và thông báo](assets/hinh-2-8-erd-ticket-sla-thong-bao.png)

*Hình 2.8. ERD nhóm Ticket, tệp, SLA và thông báo*

tickets là bảng trung tâm, liên kết với danh mục, người yêu cầu, người tạo và thông tin phân công. Ba khóa requester_id, created_by_user_id và assigned_agent_id cùng tham chiếu users nhưng có ý nghĩa khác nhau. Hai trường đầu bắt buộc; nhân viên và nhóm phụ trách có thể để trống khi Ticket mới được tạo. Phiên bản hiện tại tạo Ticket cho chính người đăng nhập nên người tạo và người yêu cầu trùng nhau, nhưng mô hình vẫn tách hai quan hệ.

ticket_categories tổ chức dạng cây bằng parent_id tự tham chiếu. Mỗi Ticket thuộc một danh mục; một danh mục có thể được sử dụng bởi nhiều Ticket. Trạng thái hoạt động của danh mục được kiểm tra khi tạo yêu cầu để dữ liệu lịch sử vẫn được giữ sau khi danh mục ngừng sử dụng.

ticket_comments và ticket_activities có quan hệ một–nhiều với Ticket. Bình luận lưu nội dung trao đổi và phạm vi nội bộ, còn hoạt động lưu loại thay đổi cùng dữ liệu cũ, mới khi cần. Những dữ liệu thay đổi dạng JSON được lưu bằng JSONB; người thực hiện hoạt động có thể để trống đối với sự kiện hệ thống.

ticket_attachments lưu metadata và vị trí đối tượng trong MinIO. File có thể gắn trực tiếp với Ticket hoặc với một bình luận. Khóa ngoại ghép (comment_id, ticket_id) tham chiếu cặp (id, ticket_id) của bình luận để ngăn liên kết file sang bình luận thuộc Ticket khác. attachment_upload_intents ghi nhận thao tác tải lên trước khi hoàn tất, phục vụ kiểm tra và dọn đối tượng không còn liên kết nghiệp vụ hợp lệ.

Mỗi Ticket có không hoặc một bản ghi ticket_slas. ticket_id vừa là khóa chính vừa là khóa ngoại, bảo đảm không tạo nhiều bản chụp SLA cho cùng Ticket. sla_policies có thể được tham chiếu bởi nhiều bản chụp; thông số và thời hạn áp dụng được lưu riêng trên ticket_slas để bảo toàn căn cứ đánh giá khi chính sách thay đổi.

notifications liên kết với người nhận và có các khóa tham chiếu Ticket, hoạt động liên quan. Ngoài thời điểm đã đọc, bảng lưu trạng thái phát tín hiệu và thông tin nhận xử lý của tiến trình nền. Dữ liệu này hỗ trợ phát sau giao dịch và thử lại khi gián đoạn; việc lưu thông báo không thay thế kiểm tra quyền tại thời điểm đọc hoặc gửi.

**c) Tri thức và sự cố chung**

Hình 2.9 mô tả nhóm dữ liệu cộng đồng và các tham chiếu chính đến tài khoản, Ticket.

![ERD tri thức và sự cố chung](assets/hinh-2-9-erd-tri-thuc-su-co.png)

*Hình 2.9. ERD nhóm tri thức và sự cố chung*

community_entries lưu cả bài tri thức và sự cố, phân biệt bằng kind. Dữ liệu đang biên tập và bản công khai được tách thành các nhóm cột trong cùng bản ghi. Những cột như title, content, guide phục vụ bản soạn; public_title, public_content, public_guide và các trường công khai tương ứng giữ nội dung đã được xuất bản. Sửa bản soạn không tự thay nội dung người dùng đang đọc.

public_revision nhận diện phiên bản công khai; is_published xác định nội dung còn được công bố. classification và public_classification phân biệt bản chưa phân loại, dữ liệu phục vụ thực tế và dữ liệu demo. guide và public_guide dùng JSONB để lưu metadata hướng dẫn. Hai loại nội dung dùng chung bảng chính; mô hình chưa có bảng lưu đầy đủ mọi phiên bản bài tri thức.

incident_updates lưu các cập nhật tiến trình sự cố, có số phiên bản và trạng thái tương ứng. incident_affected_users ghi nhận người xác nhận bị ảnh hưởng; knowledge_feedback lưu đánh giá hữu ích và tự giải quyết. Hai bảng cuối dùng khóa ghép gồm entry_id và user_id để mỗi người có một bản ghi tương ứng trên mỗi nội dung.

source_ticket_id có thể để trống, phục vụ liên kết bài tri thức được biên soạn từ kết quả xử lý Ticket. Đây là liên kết nguồn trong quản trị, không phải căn cứ để công khai toàn bộ Ticket hoặc thông tin nội bộ. Tài liệu nhập từ BookStack được chuyển thành bản nháp trong cùng mô hình; không có bảng sao chép toàn bộ cơ sở dữ liệu wiki. Chỉ mục truy xuất sử dụng bản công khai trong PostgreSQL, chưa sử dụng kho vector riêng hoặc bảng lưu hội thoại AI.

## 2.4.4. Khóa, ràng buộc và chỉ mục

Các thực thể độc lập chủ yếu sử dụng UUID làm khóa chính. Các bảng liên kết dùng khóa ghép, còn ticket_slas sử dụng khóa chính chung với Ticket. ticket_number là số bigint do PostgreSQL sinh và có chỉ mục duy nhất; đây là mã phục vụ hiển thị, tra cứu, khác với khóa id dùng để liên kết dữ liệu.

Những mốc sự kiện dùng kiểu timestamp with time zone, với giá trị UTC từ backend. Trạng thái và mức ưu tiên được ánh xạ từ enum thành chuỗi có ràng buộc giá trị. JSONB được sử dụng cho dữ liệu kiểm toán, thay đổi và metadata hướng dẫn, không thay thế toàn bộ các cột quan hệ.

**Bảng 2.14. Các ràng buộc dữ liệu tiêu biểu**

| Nhóm | Ràng buộc và mục đích |
|---|---|
| Tính duy nhất | Email chuẩn hóa, tên vai trò, mã quyền và mã Ticket không được trùng. Tên nhóm duy nhất trong cùng phòng ban; tên danh mục duy nhất trong phạm vi gốc hoặc cùng danh mục cha theo cấu hình. |
| Quan hệ và lịch sử | Khóa ngoại sử dụng Restrict để tránh xóa dây chuyền dữ liệu đang được tham chiếu. Các chức năng quản trị chủ yếu ngừng hoạt động bản ghi thay vì xóa lịch sử. |
| Trạng thái Ticket | Trạng thái, mức ưu tiên phải hợp lệ; có nhân viên phụ trách thì phải có nhóm. Đã giải quyết hoặc Đã đóng cần kết quả và thời điểm giải quyết; Đã đóng cần thời điểm đóng. |
| Tệp và bình luận | Khóa ngoại ghép bảo đảm bình luận được gắn tệp thuộc cùng Ticket. Cặp bucket và object_key của file là duy nhất; kích thước không âm. Quyền nội bộ tiếp tục được kiểm tra ở backend. |
| SLA | Mỗi mức ưu tiên có tối đa một chính sách đang hoạt động. Thời gian mục tiêu phải hợp lệ, phản hồi không lớn hơn giải quyết; thời hạn bản chụp không trước thời điểm áp dụng. |
| Cộng đồng | Nội dung xuất bản cần có các trường công khai bắt buộc; loại nội dung, trạng thái và phân loại phải hợp lệ. Phản hồi tự giải quyết chỉ được ghi khi đánh giá hữu ích. |
| Cập nhật đồng thời | Các thực thể cần kiểm soát phiên bản ánh xạ Version vào cột hệ thống xmin, không tạo một cột nghiệp vụ để tự tăng phiên bản. Backend đối chiếu phiên bản khi xử lý thay đổi tương ứng. |

Chỉ mục được tổ chức theo các truy vấn chính: Ticket theo người yêu cầu, nhóm, nhân viên, trạng thái và thời gian; bình luận, hoạt động theo Ticket và thời gian; thông báo theo người nhận, thời điểm và trạng thái chưa đọc. SLA có các chỉ mục phục vụ tìm thời hạn còn chờ, còn nội dung công khai sử dụng chỉ mục GIN để hỗ trợ tìm kiếm. Kết quả hiệu năng cần được đánh giá bằng truy vấn và phép đo cụ thể, không suy ra chỉ từ việc đã tạo chỉ mục.

Cơ sở dữ liệu bảo vệ các bất biến cục bộ như khóa, giá trị và tính duy nhất. Những điều kiện phụ thuộc người thực hiện hoặc nhiều bản ghi, như quyền xử lý Ticket, thành viên nhóm còn hiệu lực, vòng lặp danh mục và phép chuyển trạng thái, vẫn cần được kiểm tra trong xử lý nghiệp vụ. Vì vậy, ràng buộc dữ liệu và kiểm tra ở backend được sử dụng bổ sung cho nhau.

Cấu trúc được quản lý bằng migration của EF Core và theo dõi trong bảng lịch sử migration riêng. Khi mô hình thay đổi, cần xem xét ràng buộc, chỉ mục và ảnh hưởng đến dữ liệu đã có trước khi áp dụng. Phần thân báo cáo tập trung vào các quan hệ và lựa chọn thiết kế chính; từ điển đầy đủ về kiểu, độ dài và giá trị cho phép của từng cột được dành cho phụ lục.
