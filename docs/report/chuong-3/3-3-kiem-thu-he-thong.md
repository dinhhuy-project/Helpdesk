# 3.3. Kiểm thử hệ thống

Kiểm thử hệ thống nhằm đối chiếu các chức năng đã xây dựng với yêu cầu và quy tắc nghiệp vụ ở Chương 2. Nội dung tập trung vào tính đúng đắn của quy trình Ticket, phạm vi truy cập dữ liệu, khả năng kiểm tra đầu vào và cách phản hồi khi xảy ra lỗi. Kịch bản kiểm thử được tách khỏi kết quả thực hiện; một chức năng chỉ được ghi nhận đạt trong phạm vi các trường hợp đã chạy và có minh chứng.

> **Ghi chú biên tập — xóa khỏi bản nộp:** Các vị trí ảnh dưới đây tiếp tục từ Hình 3.12, theo cách đánh số mặc định ở mục 3.2. Nếu đã bổ sung ảnh tùy chọn trước đó, điều chỉnh số hình cho liên tục. Bộ test frontend đã được chạy trong lần biên soạn này; các ca UAT vẫn giữ nguyên trạng thái trong tệp theo dõi, không tự đánh dấu đạt từ ảnh demo ở mục 3.2.

## 3.3.1. Mục tiêu, phạm vi và phương pháp kiểm thử

Phạm vi kiểm thử gồm đăng nhập và phiên làm việc, quản trị tài khoản, cơ cấu tổ chức, tạo và xử lý Ticket, thảo luận, tệp đính kèm, SLA, thông báo, báo cáo, tri thức và sự cố chung. Với từng nhóm, các kịch bản xem xét cả luồng hợp lệ và trường hợp phải từ chối, như thiếu dữ liệu, thiếu quyền, sai phạm vi hoặc cập nhật bằng phiên bản cũ.

Các trường hợp đầu vào được chia thành nhóm hợp lệ, không hợp lệ và giá trị biên. Ví dụ, tiêu đề Ticket được kiểm tra với chuỗi rỗng, độ dài tối đa 300 ký tự và chuỗi vượt giới hạn. Kiểm thử quy trình xem xét quyền thực hiện, trạng thái trước và sau thao tác, lịch sử hoạt động và dữ liệu liên quan. Kiểm thử phân quyền cần đối chiếu cả API và giao diện, vì việc không hiển thị nút chưa đủ chứng minh máy chủ từ chối truy cập trái phép.

Dự án có các hình thức kiểm tra sau:

- **Kiểm thử frontend tự động:** sử dụng Vitest và môi trường DOM mô phỏng để kiểm tra logic, thành phần giao diện, quản lý phiên và phản hồi khi API trả dữ liệu hoặc lỗi.
- **Kiểm thử backend và tích hợp:** sử dụng xUnit, PostgreSQL và MinIO tạm riêng để kiểm tra nghiệp vụ, truy vấn, giao dịch và truy cập tệp.
- **Kiểm thử trên trình duyệt:** dùng thao tác nghiệm thu theo kịch bản và các bộ hành trình tự động bằng Playwright hiện có để đối chiếu luồng sử dụng.

Các hình thức trên kiểm tra những phạm vi khác nhau. Kết quả test thành phần frontend được ghi nhận riêng với kết quả API, tích hợp và nghiệm thu trên môi trường triển khai.

## 3.3.2. Môi trường và dữ liệu kiểm thử

Môi trường chạy ứng dụng được mô tả ở mục 3.1. Đối với nghiệm thu thủ công, dữ liệu cần có các tài khoản đại diện cho Người yêu cầu, Nhân viên hỗ trợ, Trưởng nhóm và Quản trị hệ thống. Các tài khoản cùng nhóm và khác nhóm được sử dụng để kiểm tra phạm vi truy cập; mỗi tài khoản mở trong browser profile riêng để tránh nhầm danh tính khi thao tác.

Mỗi kịch bản làm thay đổi trạng thái sử dụng Ticket phù hợp với tiền điều kiện, có mã nhận diện lần chạy và mã ca kiểm thử. Các giá trị ID, phiên bản dữ liệu và mã Ticket được lấy từ kết quả hệ thống, không tự đặt thay cho dữ liệu máy chủ. Tệp thử nghiệm gồm tệp hợp lệ, tệp rỗng, tệp vượt giới hạn và tệp có định dạng không phù hợp. Những bài thay đổi quyền, chính sách hoặc gây lỗi giao dịch cần thực hiện trong môi trường kiểm thử riêng.

Đối với SLA, chính sách phải đang hoạt động trước khi tạo Ticket cần có snapshot. Đối với báo cáo, việc đối chiếu phải sử dụng cùng khoảng thời gian tạo, bộ lọc và quyền tài khoản. Khi dùng cơ sở dữ liệu đã có dữ liệu khác, không áp dụng tổng số cố định của bộ dữ liệu mẫu để kết luận kết quả đúng hoặc sai.

Trong lần ghi nhận ngày **14/11/2026**, bộ test frontend được chạy bằng Node.js 22.18.0, npm 10.9.8 và Vitest 5.0.5. Các test này sử dụng môi trường mô phỏng theo cấu hình dự án; không thực hiện nghiệm thu trên URL demo hoặc chạy bộ tích hợp PostgreSQL, MinIO trong cùng lần ghi nhận.

## 3.3.3. Các trường hợp kiểm thử tiêu biểu

Bộ đặc tả nghiệm thu hiện có **122 ca**, gồm 55 ca ưu tiên P0, 65 ca P1 và 2 ca P2. P0 tập trung vào truy cập dữ liệu, tính toàn vẹn và luồng Ticket cốt lõi; P1 bao gồm các nghiệp vụ chính; P2 dành cho một số tích hợp bổ sung. Bảng 3.3 tóm tắt các trường hợp đại diện, giữ mã ca theo tài liệu kiểm thử của dự án.

**Bảng 3.3. Các trường hợp kiểm thử tiêu biểu**

| Mã ca | Nội dung kiểm thử | Kết quả mong đợi |
|---|---|---|
| TC-AUTH-01 | Đăng nhập bằng tài khoản hoạt động và thông tin đúng | Đăng nhập thành công; hồ sơ trả về đúng tài khoản và quyền hiện tại |
| TC-AUTH-02 | Đăng nhập sai mật khẩu, tài khoản không tồn tại hoặc đã vô hiệu hóa | Không cấp phiên hợp lệ; hiển thị lỗi xác thực phù hợp |
| TC-TKT-01 | Tạo Ticket với dữ liệu hợp lệ | Cấp mã duy nhất, ghi đúng người yêu cầu; trạng thái Mới, chưa phân công; có dữ liệu liên quan theo cấu hình |
| TC-TKT-03 | Nhập dữ liệu rỗng, vượt giới hạn và tại giá trị biên | Từ chối đầu vào sai; chấp nhận đầu vào hợp lệ ở biên; không lưu Ticket từ yêu cầu lỗi |
| TC-TKT-05 | Người yêu cầu khác truy cập trực tiếp Ticket ngoài phạm vi | API trả lỗi không tìm thấy cho tài nguyên ngoài phạm vi; không lộ tiêu đề hoặc nội dung Ticket |
| TC-WF-01 | Phân công ban đầu cho Ticket chưa thuộc nhóm | Tài khoản có quyền đọc toàn bộ và phân công thực hiện được; ghi lịch sử, trạng thái chưa tự chuyển sang Đang xử lý |
| TC-WF-06 | Giải quyết Ticket với kết quả để trống, hợp lệ hoặc từ trạng thái không cho phép | Từ chối dữ liệu, bước chuyển sai; trường hợp hợp lệ ghi kết quả và chuyển sang Đã giải quyết |
| TC-WF-09 | Gửi thao tác bằng phiên bản cũ sau khi Ticket đã thay đổi | Trả lỗi xung đột 409; giữ bản nhập để xem xét, không tự ghi đè hoặc gửi lại lệnh |
| TC-DISC-02 | Người yêu cầu đọc hoặc gửi ghi chú nội bộ | Không nhận nội dung, số lượng hoặc metadata nội bộ; không được gửi ghi chú trái quyền |
| TC-FILE-01 | Tải lên, đọc thông tin và tải xuống tệp hợp lệ | Lưu đúng metadata; nội dung tải xuống khớp tệp gốc; không lộ khóa lưu trữ riêng tư |
| TC-FILE-03 | Tải tệp rỗng hoặc vượt giới hạn | Từ chối theo giới hạn ứng dụng hoặc tầng tiếp nhận; không hoàn tất lưu tệp không hợp lệ |
| TC-SLA-02 | Thay đổi chính sách sau khi đã tạo Ticket | Ticket cũ giữ snapshot; Ticket chưa có SLA không được gán hồi tố; Ticket mới dùng chính sách phù hợp hiện tại |
| TC-SLA-03 | Lần lượt gửi bình luận của người yêu cầu, ghi chú nội bộ, tệp và phản hồi công khai của người xử lý | Chỉ phản hồi công khai đầu tiên hợp lệ của người xử lý khác người yêu cầu được ghi nhận cho SLA |
| TC-RT-02 | Đọc, đánh dấu thông báo của người khác hoặc sau khi mất quyền Ticket | Từ chối truy cập trái phạm vi; không lộ thông báo hoặc nội dung nội bộ |
| TC-RPT-07 | Đối chiếu các mẫu đánh giá SLA trong báo cáo | Tính đúng trên mẫu được đánh giá; dữ liệu đang chờ, đã dừng hoặc không có SLA không tự được tính đạt; chưa có mẫu thì chưa có tỷ lệ |
| TC-KB-01 | Tra cứu bài đã xuất bản, dữ liệu Demo và thử đọc bản nháp | Chỉ đọc nội dung công khai hợp lệ; tách nguồn Demo; không công khai bản nháp hoặc thông tin riêng tư liên quan |

Bảng trên trình bày nội dung và kết quả mong đợi, không phải bảng kết quả đạt. Mỗi mã ca có thể gồm nhiều đầu vào trong đặc tả đầy đủ; chỉ đánh dấu đạt sau khi thực hiện đủ các trường hợp thuộc ca đó. Tại thời điểm kiểm tra tệp theo dõi, cả 122 ca vẫn ở trạng thái **Not run**, chưa có nội dung ở cột kết quả thực tế và minh chứng.

[CHÈN HÌNH 3.12: Thông báo kiểm tra dữ liệu bắt buộc trên biểu mẫu tạo Ticket]

*Hình 3.12. Minh họa phản hồi khi dữ liệu tạo yêu cầu chưa hợp lệ*

> **Hướng dẫn chụp Hình 3.12:**
>
> 1. Đăng nhập bằng tài khoản có quyền tạo Ticket, mở `/tickets/new`.
> 2. Để trống Tiêu đề, Nội dung yêu cầu và chưa chọn danh mục, sau đó chọn **Gửi yêu cầu**.
> 3. Chụp biểu mẫu cùng các thông báo lỗi thực tế. Không nhập lại dữ liệu hợp lệ rồi gửi nhiều lần chỉ để tạo ảnh.
> 4. Đối chiếu Network để biết giao diện đã chặn gửi hay máy chủ trả lỗi. Việc thử validation phía máy chủ cần gửi yêu cầu API riêng theo đặc tả.
> 5. Ảnh này minh họa một tình huống đầu vào của TC-TKT-03. Chưa đánh dấu toàn bộ ca đạt nếu chưa thử đủ các trường hợp khác trong đặc tả.

## 3.3.4. Kết quả ghi nhận và giới hạn đánh giá

Bộ test frontend được thực hiện ngày **14/11/2026** bằng lệnh:

```powershell
npm.cmd --prefix fe test -- --reporter=json --outputFile=../.local/report-evidence/3-3-frontend-tests.json
```

Kết quả ghi nhận **518 kiểm thử trong 38 tệp đều đạt**, không có kiểm thử thất bại hoặc bị bỏ qua. Tệp JSON lưu kết quả từng test và được dùng để đối chiếu số liệu tổng hợp. Kết quả này phản ánh các tình huống tự động trong bộ test frontend tại phiên bản mã nguồn đã chạy.

**Bảng 3.4. Tổng hợp kết quả kiểm thử ghi nhận ngày 14/11/2026**

| Nhóm kiểm tra | Phạm vi | Kết quả ghi nhận |
|---|---|---|
| Test frontend bằng Vitest | Logic và thành phần giao diện trong môi trường mô phỏng | 38 tệp; 518 kiểm thử đạt; 0 thất bại; 0 bỏ qua |
| Test backend và tích hợp dữ liệu | xUnit, PostgreSQL và MinIO tạm riêng | Chưa chạy trong lần ghi nhận này |
| Hành trình trên trình duyệt thật | Các bộ kiểm thử Playwright hiện có | Chưa chạy trong lần ghi nhận này |
| Bộ ca nghiệm thu theo đặc tả | 122 ca trong tệp theo dõi UAT | 122 ca Not run; chưa ghi kết quả thực tế và minh chứng |

[CHÈN HÌNH 3.13: Kết quả chạy bộ kiểm thử frontend]

*Hình 3.13. Kết quả kiểm thử tự động frontend bằng Vitest*

> **Hướng dẫn chụp Hình 3.13:**
>
> Có thể chụp bản tổng hợp từ tệp kết quả của lần chạy đã ghi nhận. Tại thư mục gốc dự án, mở PowerShell và chạy:
>
> ```powershell
> $ketQua = Get-Content -Raw -Encoding UTF8 .local/report-evidence/3-3-frontend-tests.json | ConvertFrom-Json
> $ketQua | Select-Object success, numTotalTests, numPassedTests, numFailedTests, numPendingTests, @{Name='TestFiles';Expression={$_.testResults.Count}} | Format-List
> ```
>
> Chụp đường dẫn tệp trong lệnh và các chỉ số được in ra. Nếu muốn chạy lại và chụp phần tổng kết trực tiếp của Vitest, dùng `npm.cmd --prefix fe test`. Khi mã nguồn hoặc kết quả thay đổi, cập nhật số liệu và ngày ghi nhận trong báo cáo theo lần chạy dùng làm minh chứng.

Kết quả frontend chưa thay thế việc xác nhận giao dịch cơ sở dữ liệu, lưu trữ tệp, phân quyền API hoặc luồng trên bản triển khai thực tế. Các nội dung này cần được bổ sung bằng bộ test tích hợp và nghiệm thu tương ứng. Trong phạm vi lần ghi nhận này, chưa thực hiện kiểm thử tải hoặc đo khả năng phục vụ nhiều người dùng đồng thời, nên chưa đưa ra kết luận định lượng về hiệu năng toàn hệ thống.

Sau mỗi lần nghiệm thu, cần ghi kết quả thực tế, trạng thái và đường dẫn minh chứng cho từng ca. Trạng thái Pass được sử dụng khi đầu ra khớp mong đợi; Fail khi có sai lệch; Blocked khi chưa thể chạy do thiếu điều kiện; Not run khi chưa thực hiện. Trường hợp không thuộc phạm vi đã xác định được ghi N/A kèm lý do. Những lỗi được phát hiện cần có bước tái hiện, dữ liệu liên quan và kết quả kiểm tra lại sau khi sửa.

> **Hướng dẫn bổ sung kết quả — xóa khỏi bản nộp:**
>
> - Sao chép `docs/testing/test-cases.csv` sang một thư mục riêng theo lần chạy, chẳng hạn `.local/uat/bao-cao-20261114/results.csv`. Cập nhật các cột `Status`, `Actual`, `Evidence` theo kết quả thực hiện; giữ bản đặc tả gốc để đối chiếu.
> - Dùng `docs/testing/uat-guide.md` cho dữ liệu và thao tác chi tiết. Tệp kết quả frontend không dùng để tự điền Pass cho các ca UI/API hoặc AUTO trong bảng UAT.
> - Khi đã chuẩn bị đủ công cụ, phụ thuộc và Docker, có thể chạy bộ tích hợp bằng `powershell -NoProfile -ExecutionPolicy Bypass -File .\be\tests\Run-PersistenceTests.ps1 -Configuration Release`. Script tạo PostgreSQL và MinIO tạm riêng; không cấu hình tài nguyên kiểm thử trỏ vào dữ liệu đang sử dụng.
> - Bộ kiểm thử trình duyệt có runner `be/tests/Run-FrontendAcceptanceTests.ps1`; các điều kiện .NET, thư viện và Chromium được nêu trong hướng dẫn UAT. Chỉ bổ sung kết quả vào Bảng 3.4 sau khi đã chạy và kiểm tra log.
