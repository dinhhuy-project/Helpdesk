# Dữ liệu mẫu đầy đủ cho bản deploy

Lệnh này dành riêng cho stack **`helpdesk-demo`**, database **`helpdesk_demo`**, đã được khởi tạo/migrate theo [hướng dẫn deploy](self-host-demo.md). Không đọc/copy database, mật khẩu hoặc tài liệu nội bộ từ Development.

## Chạy một lệnh

Nếu bản deploy đã chạy:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\Seed-SelfHostDemo.ps1
```

Nếu muốn từ bước deploy đến nạp dữ liệu và in URL ở cuối:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\Deploy-SelfHostDemo.ps1 -SeedDemoData
```

Có thể thêm `-Local` để chỉ lấy URL loopback. Docker Desktop phải đang bật. Bản deploy mới vẫn chỉ tự apply SQL theo cơ chế **database demo trống** hiện có; seed không migrate một database có schema lệch. Không cần F5, Vite hoặc mở port PostgreSQL để seed.

Seed là thao tác chủ động; F5, restart app, auto deploy sau push và lệnh deploy không có `-SeedDemoData` không tự nạp dữ liệu này. Chạy lại lệnh seed không đổi tuần gốc hoặc phục hồi dữ liệu bạn đã sửa/xóa sau khi hoàn tất.

## Những dữ liệu được nạp

| Thành phần | Dữ liệu mới khi seed vào demo chỉ có bootstrap admin |
| --- | --- |
| Tài khoản | 30 tài khoản mới; tổng cộng 31 với admin bootstrap cũ |
| Role/permission | 4 role mặc định giữ nguyên; thêm DemoAccountManager chỉ `user.manage`, DemoReportViewer chỉ `ticket.read.all` |
| Tổ chức | 6 phòng ban, 3 team, 9 membership gồm 3 leader và 6 agent |
| Danh mục | 3 root + 12 node con |
| Ticket | 144 Ticket trong 7 ngày lịch UTC+07:00 gần nhất khi seed lần đầu, gồm nhiều status/priority/nhóm/agent/chưa phân công |
| Trao đổi/lịch sử | Comment public/internal, activity workflow/SLA và notification đã đọc/chưa đọc theo timeline mô phỏng |
| SLA lịch sử | 128 snapshot, 16 Ticket không SLA; 4 policy lịch sử inactive |
| SLA cho Ticket mới | Tạo policy active cho mỗi priority còn thiếu, không ghi đè policy hiện tại hoặc deadline Ticket cũ |
| File | 4 object **thật trên MinIO private**: TXT và PNG public trên Ticket, TXT trên comment requester, TXT nội bộ trên note agent |
| Kho tri thức | 6 hướng dẫn công khai trong dataset **Demo**, 8 bản nháp tham khảo Unclassified chưa xuất bản |
| Sự cố chung | 2 sự cố Demo: một đang kiểm tra và một đã xử lý, kèm timeline |
| Tương tác cộng đồng | 3 đánh giá hữu ích/đã tự giải quyết, một xác nhận ảnh hưởng từ tài khoản requester demo |

File TXT/PNG chỉ chứa nội dung giả lập, không dùng tài liệu của nhân viên. PNG là ảnh kiểm thử 1×1 để kiểm upload/download, không phải ảnh chụp sự cố thực tế. Các file/comment bổ sung ghi thời gian hiện tại qua API; lịch sử Ticket 7 ngày do CLI dựng và ghi rõ là dữ liệu tổng hợp.

## Tài khoản và mật khẩu

Admin bootstrap hiện có vẫn là `admin@helpdesk-demo.local` nếu không tùy chỉnh khi khởi tạo; mật khẩu trong `.local/self-host-demo/credentials.txt` **không bị đổi**.

Thông tin đăng nhập của **30 tài khoản mới** được lưu riêng tại:

```text
.local/self-host-demo/demo-data/credentials.txt
```

Dòng `InitialPassword=` chứa mật khẩu ngẫu nhiên dùng chung ban đầu cho nhóm mới. Password này được sinh riêng cho deploy, không lấy từ `.local/demo-week` Development; không in ra terminal hoặc commit. Khi chia sẻ bản demo, ưu tiên tài khoản Requester/Agent/ReportViewer phù hợp thay vì tài khoản quản trị.

| Email | Vai trò / cách dùng |
| --- | --- |
| `admin@demo.helpdesk.example` | SystemAdmin của bộ demo, đọc toàn bộ và quản trị |
| `lead.it@demo.helpdesk.example` | TeamLeader nhóm IT, có membership leader đúng phạm vi |
| `lead.hr@demo.helpdesk.example`, `lead.office@demo.helpdesk.example` | TeamLeader HR/văn phòng |
| `agent.it.1@demo.helpdesk.example`, `agent.it.2@demo.helpdesk.example` | Agent nhóm IT; `agent.it.1` đồng thời có Requester để thử nhiều role |
| `agent.hr.1/2@demo.helpdesk.example`, `agent.office.1/2@demo.helpdesk.example` | Hai agent mỗi nhóm; `1/2` là cách viết gọn, dùng email `...1@...` hoặc `...2@...` |
| `requester.01@demo.helpdesk.example` đến `requester.18@demo.helpdesk.example` | Requester chỉ đọc Ticket của mình |
| `accounts@demo.helpdesk.example` | Quản lý user thông thường, không cấp role/grant, không đọc báo cáo Ticket |
| `reports@demo.helpdesk.example` | Đọc toàn bộ báo cáo/Ticket, không sửa hoặc xem nội bộ |

Nếu mất file credential khi database đã có marker `DemoWeekSeeded`, lệnh dừng; không sinh password giả hoặc reset tài khoản đang có. Nếu user đã tự đổi password sau khi seed, file chỉ chứa password ban đầu; rerun không thay password trở lại.

## Xem dữ liệu trên giao diện

1. Login bằng admin demo hoặc `reports` → `/dashboard`, `/reports/tickets`; chọn khoảng ngày bao phủ **tuần được seed lần đầu**. Tổng trong một database mới là 144; database có Ticket khác phải theo cùng filter/cohort, không mặc định tổng=144.
2. Mở `/tickets`, lọc status/priority/team/agent/chưa phân công. Dùng leader/agent/requester để đối chiếu own/team/all. TeamLeader không tự nhận Ticket chưa thuộc scope chỉ vì có tên role.
3. Mở `.local/self-host-demo/demo-data/summary.json`, lấy `bundle.TicketId`, truy cập `/tickets/<ID>` để thấy các file mẫu. Agent IT thấy file internal; requester của Ticket chỉ thấy public. File gắn comment nằm trong phần file của bình luận tương ứng.
4. Guest mở **`/knowledge?dataset=demo`** và **`/incidents?dataset=demo`**. Màn hình mặc định “Phục vụ thực tế” có thể rỗng: dữ liệu demo không được tự đổi thành tài liệu vận hành.
5. Admin vào `/admin/knowledge` để thấy 8 bản nháp; cần rà soát, điều chỉnh phạm vi/nguồn và chủ động duyệt trước khi đưa bài thật vào Operational. Không tự publish hàng loạt chỉ để trợ lý AI có câu trả lời.
6. Mở notification bằng từng tài khoản để xem dữ liệu đúng người. Thông báo lịch sử đã đánh dấu dispatched, không phát lại hàng loạt event cũ khi seed. Comment/file bổ sung qua API có thể phát thông báo mới đúng ACL sau commit.

Wikipedia/BookStack/Ollama không phải dữ liệu cần copy vào database demo. Connector wiki vẫn theo cấu hình deploy hiện tại; seed không mở quyền wiki private hoặc bật AI. Corpus trợ lý chỉ dùng **Operational public đã duyệt**, không dùng Demo, Unclassified hoặc Ticket/internal note.

## Backup, chạy lại và lỗi giữa chừng

Script kiểm tra isolation và migration/index, giữ file lock để tránh hai lần seed đồng thời, tạm dừng auto-deploy agent nếu đang chạy rồi khôi phục khi xong. Không đổi URL/tắt tunnel, không build lại image hoặc thay secrets. API/web phải sẵn sàng cho bước upload; `Deploy-SelfHostDemo.ps1 -SeedDemoData` chuẩn bị app trước bước này.

Trước khi ghi, script tạo **`pg_dump -Fc`** và kiểm archive đọc được. Backup, credential, log và kết quả nằm trong `.local/self-host-demo/demo-data/`, có quyền truy cập thư mục riêng của Windows user. Đây là backup PostgreSQL, **không phải backup toàn bộ MinIO**. Lệnh seed chỉ thêm object mới, không thay/xóa object hiện có.

Các mốc hoàn tất:

- `DemoWeekSeeded`: transaction của 30 user/144 Ticket và lịch sử đã commit.
- `CommunityDemoSeeded`: 6 guide/2 incident Demo đã commit.
- `KnowledgeDraftsPrepared`: 8 draft đã commit.
- `SelfHostDemoSeeded` / batch `self-host-demo-bundle-v1`: policy/file/tương tác qua API đã hoàn tất, lưu ID để tra cứu.

Toàn bộ bundle **không phải một transaction duy nhất**, vì upload phải gọi object storage/API. Mỗi CLI vốn có transaction và marker riêng; API bổ sung dùng tên/comment marker để đối soát khi chạy lại sau lỗi, không retry POST mù sau timeout. Sau marker bundle cuối, rerun bỏ qua các thao tác bổ sung, giữ nguyên nội dung người dùng đã chỉnh. Không xóa marker để “seed tuần mới”.

Nếu bước API lỗi, dữ liệu CLI đã commit vẫn còn; sửa nguyên nhân và chạy lại cùng lệnh. Nếu file cùng tên dành riêng cho seed có byte khác, lệnh dừng, không ghi đè. Nếu quota/rate limit cấu hình thấp hơn mặc định, xử lý theo giới hạn thật; không hạ bảo vệ API để seed nhanh hơn. Logout gặp 429 có thể chờ Retry-After tối đa 60 giây một lần; không retry vô hạn hoặc làm sống lại phiên.

## Kiểm tra

```powershell
# Bảy kiểm tra helper; không chạm database hoặc HTTP server thật.
powershell -NoProfile -ExecutionPolicy Bypass -File be/tests/Run-SelfHostSeedTests.ps1

# Hồi quy seeder tuần với PostgreSQL test riêng.
powershell -NoProfile -ExecutionPolicy Bypass -File be/tests/Run-PersistenceTests.ps1 -Configuration Release -Filter 'FullyQualifiedName~DemoWeekSeedTests'
```

Helper kiểm loopback trước khi gửi credentials, phân trang giới hạn 50, payload bất thường, lỗi không lộ body, không retry POST tạo, multipart comment không override visibility, download hash, reuse file và cleanup session khi rate limit. Khi nạp thật, script download cả 4 file để so SHA-256, kiểm requester không nhận note/file internal và không download được file internal dù biết ID.

Chi tiết timeline/role/ACL của bộ tuần: [backend-demo-week.md](backend-demo-week.md). Hướng dẫn test đầy đủ: [uat-guide.md](testing/uat-guide.md).

## Kết quả nạp trên máy demo ngày 14/11/2026

Đã backup và nạp vào đúng `helpdesk_demo`; tuần giả lập **08–14/11/2026 UTC+07:00**. Sau khi chạy lại, các marker giữ nguyên, CLI báo no-op, không thêm trùng tài khoản/Ticket/file. Tổng quan tại lần kiểm tra:

| Dữ liệu | Số lượng |
| --- | ---: |
| User / department / team / membership / category | 31 / 6 / 3 / 9 / 15 |
| Ticket / comment / activity | 144 / 441 / 1.125 |
| SLA snapshot / policy active | 128 / 4 |
| File MinIO | 4 |
| Notification | 2.117 |
| Guide public Demo / incident Demo / draft | 6 / 2 / 8 |

Dashboard và daily của admin cùng **144**; `agent.it.1` thấy **44** Ticket theo team; requester của Ticket chứa file mẫu (`requester.11`) thấy **10** Ticket own. Requester thấy 3 file public, agent thấy cả 4; direct metadata/download internal và Ticket ngoài scope bị che. Đăng nhập bằng credential bootstrap cũ vẫn thành công. Phiên do các bài probe tạo đã được đóng; rate limit auth mặc định được giữ nguyên.

Đã chạy 7 helper checks và 7 `DemoWeekSeedTests`, đều pass, không skip. Đường dẫn HTTPS demo trả health200, 6 guide và 2 incident Demo. Evidence cục bộ tại `.local/self-host-demo/demo-data/summary.json` và `verification.json`, không chứa token/password. Các chỉ số SLA/notification có thể đổi theo worker hoặc thao tác về sau; không coi số chụp tại lần này là bất biến của hệ thống.
