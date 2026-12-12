# 2.3. Thiết kế quy trình xử lý yêu cầu

Quy trình xử lý yêu cầu xác định cách các tác nhân phối hợp từ khi gửi Ticket đến khi kết thúc công việc. Dựa trên các Use Case ở mục 2.2, quy trình được tổ chức theo các bước tiếp nhận, phân công, xử lý, trao đổi và xác nhận kết quả. Mỗi bước có điều kiện thực hiện và dữ liệu cần ghi nhận để theo dõi diễn biến của yêu cầu.

Hệ thống tách việc phân công, thêm bình luận và chuyển trạng thái thành những thao tác riêng. Cách tổ chức này cho phép kiểm tra quyền, trạng thái và dữ liệu hiện tại trước từng thay đổi. Việc lưu lịch sử, theo dõi SLA và tạo thông báo được phối hợp với các thao tác tương ứng.

## 2.3.1. Quy trình tiếp nhận, phân công và giải quyết

Hình 2.4 trình bày luồng chính theo ba nhóm trách nhiệm: người yêu cầu, hệ thống và người điều phối hoặc nhân viên hỗ trợ. Sơ đồ thể hiện trường hợp những điều kiện kiểm tra đều hợp lệ; các nhánh chờ bổ sung và hủy được mô tả trong sơ đồ trạng thái ở mục tiếp theo.

![Quy trình xử lý yêu cầu từ tiếp nhận đến hoàn tất](assets/hinh-2-4-quy-trinh-xu-ly-tong-the.png)

*Hình 2.4. Quy trình xử lý yêu cầu từ tiếp nhận đến hoàn tất*

**Tiếp nhận yêu cầu.** Người dùng đăng nhập, nhập tiêu đề, mô tả, chọn danh mục và mức ưu tiên. Máy chủ kiểm tra thông tin, quyền tạo và khả năng sử dụng danh mục, sau đó lấy danh tính người yêu cầu từ phiên. Ticket được tạo ở trạng thái Mới tạo, chưa có nhóm hoặc nhân viên phụ trách. Nếu có chính sách SLA đang hoạt động phù hợp, thời hạn áp dụng được lưu cùng quá trình tạo Ticket.

Trước khi gửi yêu cầu, người dùng có thể tra cứu kho tri thức và thông tin sự cố chung. Đây là lựa chọn hỗ trợ tự giải quyết, không phải bước bắt buộc để tạo Ticket. Khi đầu vào không hợp lệ hoặc phiên không còn hiệu lực, hệ thống trả lỗi và không ghi nhận Ticket mới.

**Phân công trách nhiệm.** Người có quyền điều phối lựa chọn nhóm đích và nhân viên hợp lệ. Hệ thống có thể ghi nhận nhóm trước, để trống nhân viên và bổ sung phân công sau. Ticket chưa có nhóm cần người có quyền đọc toàn cục và phân công thực hiện tiếp nhận ban đầu. Trưởng nhóm chỉ điều phối trong phạm vi được phép, không mặc nhiên được lấy mọi Ticket chưa phân công.

Phân công chỉ thay đổi thông tin phụ trách và lịch sử liên quan. Ticket vẫn giữ trạng thái hiện tại cho đến khi người xử lý chủ động gửi thao tác bắt đầu. Cách tách này phân biệt việc đã giao trách nhiệm với việc công việc đang được thực hiện.

**Xử lý và ghi nhận kết quả.** Khi phân công còn hợp lệ, người có quyền xử lý đưa Ticket sang Đang xử lý. Trong quá trình thực hiện, người xử lý có thể phản hồi, bổ sung tài liệu hoặc chuyển sang Chờ người yêu cầu nếu cần thêm thông tin. Sau khi hoàn thành, người xử lý nhập tóm tắt kết quả và gửi thao tác Đã giải quyết. Máy chủ kiểm tra điều kiện trước khi lưu trạng thái và dữ liệu liên quan.

**Xác nhận hoặc mở lại.** Người yêu cầu đọc kết quả và xác nhận đóng nếu vấn đề đã được giải quyết. Nếu cần tiếp tục xử lý, người có quyền mở lại gửi thao tác tương ứng khi Ticket đang ở trạng thái Đã giải quyết. Ticket chuyển sang Mở lại và chỉ trở về Đang xử lý khi người xử lý chủ động bắt đầu lại. Quy trình hiện tại không mở lại Ticket đã Đóng.

## 2.3.2. Thiết kế vòng đời và điều kiện chuyển trạng thái

Vòng đời Ticket gồm bảy trạng thái đã xác định ở Chương 1. Hình 2.5 thể hiện các phép chuyển hợp lệ. Bốn trạng thái Mới tạo, Đang xử lý, Chờ người yêu cầu và Mở lại được đặt trong khung Đang mở xử lý để biểu diễn chung khả năng hủy.

![Sơ đồ chuyển trạng thái Ticket](assets/hinh-2-5-so-do-trang-thai-ticket.png)

*Hình 2.5. Sơ đồ chuyển trạng thái Ticket*

Khung Đang mở xử lý là cách nhóm trạng thái trong mô hình, không phải trạng thái bổ sung được lưu trong cơ sở dữ liệu. Mũi tên Hủy từ khung áp dụng cho cả bốn trạng thái bên trong, với điều kiện người thực hiện có quyền tương ứng. Đã giải quyết nằm ngoài nhóm này vì chỉ cho phép xác nhận đóng hoặc mở lại.

Mọi thao tác trong Bảng 2.10 đều yêu cầu phiên hợp lệ, quyền đọc Ticket và phiên bản dữ liệu hiện hành. Trong bảng, **người xử lý hợp lệ** là người có quyền cập nhật trạng thái, đồng thời là nhân viên được giao, trưởng nhóm hợp lệ của nhóm phụ trách hoặc người có quyền đọc toàn cục. Những nhánh xử lý này còn yêu cầu nhóm và nhân viên được phân công vẫn đáp ứng điều kiện hoạt động.

**Bảng 2.10. Điều kiện chuyển trạng thái Ticket**

| Trạng thái nguồn | Trạng thái đích | Người thực hiện và điều kiện chính |
|---|---|---|
| Mới tạo | Đang xử lý | Người xử lý hợp lệ chủ động bắt đầu sau khi đã có phân công nhóm và nhân viên hợp lệ. |
| Đang xử lý | Chờ người yêu cầu | Người xử lý hợp lệ cần người yêu cầu bổ sung thông tin hoặc phối hợp. |
| Chờ người yêu cầu | Đang xử lý | Người xử lý hợp lệ chủ động tiếp tục; bình luận bổ sung của người yêu cầu không tự chuyển trạng thái. |
| Đang xử lý | Đã giải quyết | Người xử lý hợp lệ cung cấp tóm tắt kết quả khác rỗng. |
| Đã giải quyết | Đã đóng | Người yêu cầu hoặc người có quyền đọc toàn cục, kèm quyền xác nhận đóng. |
| Đã giải quyết | Mở lại | Người yêu cầu hoặc người có quyền đọc toàn cục, kèm quyền mở lại. |
| Mở lại | Đang xử lý | Người xử lý hợp lệ chủ động bắt đầu lại công việc. |
| Mới tạo, Đang xử lý, Chờ người yêu cầu hoặc Mở lại | Đã hủy | Người yêu cầu hoặc người có quyền đọc toàn cục, kèm quyền hủy. |
| Đã đóng hoặc Đã hủy | Không có | Không cho phép chuyển tiếp trong quy trình hiện tại. |

Hệ thống không cho phép chuyển tắt từ Mới tạo sang Đã giải quyết hoặc từ Chờ người yêu cầu sang Đã đóng. Phép chuyển sang chính trạng thái hiện tại cũng bị từ chối. Các điều kiện này được kiểm tra ở backend để lời gọi API trực tiếp tuân thủ cùng quy trình với giao diện.

Khi giải quyết, hệ thống lưu thời điểm và tóm tắt kết quả. Khi xác nhận đóng, hệ thống ghi nhận thời điểm đóng. Khi mở lại, tóm tắt và các mốc giải quyết, đóng ở bản ghi hiện tại được xóa để phản ánh chu kỳ đang tiếp tục; lịch sử hoạt động trước đó vẫn được giữ. Ticket Đã đóng hoặc Đã hủy tiếp tục được đọc theo quyền nhưng không nhận thêm bình luận, tệp hoặc thay đổi phân công theo phạm vi hiện tại.

## 2.3.3. Trao đổi thông tin và theo dõi thời hạn SLA

**Trao đổi trong quá trình xử lý**

Khi cần bổ sung thông tin, người xử lý gửi bình luận công khai để người yêu cầu biết nội dung cần cung cấp. Thao tác chuyển sang Chờ người yêu cầu được thực hiện riêng. Khi người yêu cầu phản hồi, hệ thống lưu bình luận và tạo thông báo cho người nhận hợp lệ; trạng thái vẫn được giữ cho đến khi người xử lý chủ động tiếp tục.

Ghi chú nội bộ phục vụ phối hợp giữa những người hỗ trợ có quyền. Người yêu cầu không được đọc nội dung này trên chính Ticket của mình, kể cả khi tài khoản có thêm vai trò quản trị. Điều kiện hiển thị được áp dụng cho bình luận, lịch sử, tệp và thông báo liên quan.

Tệp được bổ sung sau khi Ticket hoặc bình luận đã tồn tại. Tệp gắn với bình luận phải thuộc cùng Ticket và đáp ứng điều kiện tác giả; phạm vi hiển thị kế thừa bình luận. Nếu tải tệp thất bại, Ticket hoặc bình luận đã tạo trước đó vẫn được giữ, người dùng xử lý lại riêng bước đính kèm thay vì tạo lại toàn bộ yêu cầu.

**Theo dõi SLA trong từng bước**

SLA được áp dụng theo mức ưu tiên tại thời điểm tạo Ticket. Với Ticket có chính sách phù hợp, hai thời hạn được xác định như sau:

> Thời hạn phản hồi đầu tiên = Thời điểm tạo Ticket + Thời gian phản hồi mục tiêu.
>
> Thời hạn giải quyết = Thời điểm tạo Ticket + Thời gian giải quyết mục tiêu.

Các mốc được lưu theo UTC và tính liên tục 24/7. Chính sách áp dụng được lưu thành bản chụp để thay đổi cấu hình sau đó không làm đổi thời hạn của Ticket đã tạo. Nếu không có chính sách phù hợp, yêu cầu vẫn được xử lý nhưng không được coi là một mẫu đã đạt SLA.

Bảng 2.11 trình bày ảnh hưởng của các sự kiện nghiệp vụ đến việc theo dõi thời hạn.

**Bảng 2.11. Xử lý SLA theo sự kiện nghiệp vụ**

| Sự kiện | Cách xử lý SLA |
|---|---|
| Tạo Ticket | Lưu chính sách áp dụng và hai thời hạn nếu có chính sách đang hoạt động phù hợp; không gán hồi tố chỉ vì sau đó có chính sách mới. |
| Có phản hồi công khai hợp lệ | Ghi thời điểm phản hồi đầu tiên một lần khi Ticket còn đang mở. Người phản hồi phải khác người yêu cầu và có quyền, phạm vi xử lý hợp lệ. |
| Chờ người yêu cầu | Tiếp tục tính thời gian; chưa có cơ chế tạm dừng SLA trong phiên bản hiện tại. |
| Đã giải quyết | Ghi thời điểm giải quyết và dừng hai đồng hồ. Tóm tắt kết quả không tự được tính là phản hồi đầu tiên; vi phạm được phát hiện vẫn được giữ. |
| Mở lại | Xóa mốc giải quyết hiện tại và tiếp tục tính theo thời hạn gốc; giữ phản hồi đầu tiên và các vi phạm đã ghi nhận. |
| Phát hiện quá hạn | Ghi dấu vi phạm, lịch sử và thông báo liên quan khi chưa có dấu vi phạm của chỉ tiêu đó; xử lý lặp không tạo lại cùng dấu vi phạm. |
| Đã đóng hoặc Đã hủy | Tác vụ nền không tạo vi phạm mới; lịch sử vi phạm đã ghi nhận được giữ lại. |

Phản hồi công khai chỉ được tính khi người gửi đáp ứng điều kiện xử lý hiện tại; có vai trò nhân viên hỗ trợ hoặc chỉ có quyền bình luận chưa đủ. Ghi chú nội bộ, tệp đính kèm và thao tác đổi trạng thái không được tính là phản hồi đầu tiên. Ticket ở trạng thái Đã giải quyết vẫn có thể nhận bình luận theo quyền, nhưng phản hồi ở thời điểm này không được ghi làm phản hồi đầu tiên của SLA.

Một chỉ tiêu chỉ vi phạm khi thời điểm đánh giá vượt thời hạn; đúng thời hạn chưa bị coi là vi phạm. Dấu thời gian vi phạm thể hiện lần đầu hệ thống phát hiện và lưu sự kiện, không phải thời hạn cam kết. Việc hoàn thành muộn không xóa vi phạm; mở lại sau thời hạn có thể khiến hệ thống ghi nhận vi phạm ngay khi xử lý thao tác.

## 2.3.4. Kiểm soát cập nhật và đồng bộ kết quả

Các thao tác phân công và chuyển trạng thái cùng tuân thủ trình tự kiểm tra, ghi nhận dữ liệu và phản hồi. Trình tự được thiết kế như sau:

1. **Tiếp nhận yêu cầu:** giao diện gửi thao tác, dữ liệu cần thiết và phiên bản Ticket đã đọc. Máy chủ kiểm tra đầu vào trước khi xử lý cập nhật.
2. **Kiểm tra điều kiện hiện tại:** trong phạm vi giao dịch, hệ thống khóa bản ghi cần thay đổi, đọc lại dữ liệu và kiểm tra phiên, quyền, phạm vi Ticket, phiên bản cùng điều kiện nghiệp vụ.
3. **Ghi thay đổi:** nếu hợp lệ, cập nhật dữ liệu nghiệp vụ, lưu hoạt động và các thay đổi SLA, thông báo liên quan. Khi một bước lưu thất bại, giao dịch được hoàn tác để tránh cập nhật một phần.
4. **Hoàn tất và phản hồi:** sau khi giao dịch thành công, API trả kết quả cho người thao tác. Tiến trình phát thông báo gửi tín hiệu thời gian thực để các giao diện liên quan đọc lại dữ liệu.

Kiểm tra phiên bản giúp phát hiện trường hợp hai người cùng thao tác trên dữ liệu đã đọc trước đó. Ví dụ, trưởng nhóm phân công Ticket cho một nhân viên trong khi người khác đang mở biểu mẫu với phiên bản cũ. Yêu cầu gửi sau bằng phiên bản cũ bị từ chối do xung đột. Người dùng cần đọc lại dữ liệu rồi quyết định thao tác tiếp theo; hệ thống không tự ghi đè phân công mới.

Không phải mọi thao tác ghi đều sử dụng cùng cơ chế phiên bản. Thêm bình luận là bổ sung bản ghi mới nên không yêu cầu người dùng gửi phiên bản Ticket như khi phân công hoặc đổi trạng thái. Máy chủ vẫn khóa và kiểm tra Ticket để sắp xếp thao tác với các thay đổi đồng thời; bình luận đến sau khi Ticket đã Đóng hoặc Hủy không được chấp nhận.

Lịch sử ghi nhận loại hoạt động, người thực hiện, thời điểm và dữ liệu thay đổi phù hợp với sự kiện. Người nhận thông báo được xác định theo quyền hiện tại, loại nội dung và phạm vi sau thay đổi; người thực hiện không tự nhận thông báo cho thao tác của mình. Vì vậy, chuyển Ticket sang nhóm khác có thể làm những người thuộc nhóm cũ mất quyền đọc nếu không còn căn cứ truy cập khác.

Thông báo được lưu trong cơ sở dữ liệu trước khi phát tín hiệu. Sự kiện thời gian thực chỉ mang thông tin nhận diện cần thiết để giao diện gọi lại API theo quyền, không chứa nội dung nội bộ hoặc dữ liệu tệp riêng tư. Khi kết nối bị gián đoạn, người dùng vẫn có thể đọc lại dữ liệu đã lưu sau khi kết nối được khôi phục. Cách xử lý này tách việc hoàn tất nghiệp vụ khỏi thời điểm trình duyệt nhận được sự kiện.
