# 3.1. Môi trường cài đặt và triển khai

Hệ thống Helpdesk được tổ chức để phát triển và trình diễn trên máy tính cá nhân chạy Windows. Frontend và backend có cấu hình xây dựng riêng; các dịch vụ lưu trữ được quản lý bằng Docker Compose. Dự án cũng cung cấp cấu hình demo độc lập để chạy ứng dụng bằng container và phục vụ truy cập qua Internet khi cần trình diễn từ thiết bị khác.

## 3.1.1. Môi trường và công cụ sử dụng

Các công nghệ và công cụ phục vụ cài đặt được trình bày trong Bảng 3.1. Phiên bản thư viện được đối chiếu từ cấu hình và tệp khóa phụ thuộc của dự án; phiên bản Node.js, npm và Docker CLI được ghi nhận từ công cụ trên máy tại thời điểm biên soạn.

**Bảng 3.1. Công nghệ và công cụ phục vụ cài đặt hệ thống**

| Thành phần | Cấu hình, phiên bản | Mục đích sử dụng |
|---|---|---|
| Hệ điều hành, môi trường lệnh | Windows, PowerShell | Quản lý mã nguồn và thực hiện các lệnh cài đặt, khởi chạy |
| Frontend | React 19.3.1, TypeScript 6.0.3, Vite 8.3.5 | Xây dựng và chạy giao diện Web |
| Node.js và npm trên máy | Node.js 22.18.0, npm 10.9.8 | Cài đặt thư viện và chạy frontend trong môi trường phát triển |
| Backend | ASP.NET Core, target .NET 8; image SDK và runtime .NET 8.0 | Xây dựng và vận hành Web API |
| Truy cập dữ liệu | EF Core 8.0.32, Npgsql EF Core 8.0.11 | Ánh xạ dữ liệu và quản lý migration PostgreSQL |
| Cơ sở dữ liệu | Image PostgreSQL 16 Alpine | Lưu dữ liệu tài khoản và nghiệp vụ |
| Lưu trữ tệp | MinIO, xây dựng theo Dockerfile của dự án | Lưu nội dung tệp đính kèm trong bucket riêng tư |
| Công cụ container | Docker Desktop với Linux containers; Docker CLI 29.9.2, Compose 5.6.1 trên máy | Quản lý các dịch vụ và cấu hình chạy bằng container |
| Công cụ phát triển backend | Visual Studio với profile Container (Dockerfile) | Biên dịch, chạy và gỡ lỗi backend |
| Công cụ truy cập, kiểm tra API | Trình duyệt Web, Swagger UI | Thao tác trên ứng dụng và kiểm tra API ở môi trường Development |

Node.js 22.18.0 trên máy đáp ứng điều kiện phiên bản trong `package.json`. Cấu hình `.nvmrc` và bước build frontend trong Docker sử dụng Node.js 24. Backend vẫn target .NET 8; SDK trên máy và target framework của ứng dụng là hai thông tin cần phân biệt khi mô tả môi trường.

Redis 7 được khai báo trong hạ tầng phát triển nhưng chưa tham gia cơ chế cache nghiệp vụ hiện tại. Ollama và BookStack là các tích hợp tùy chọn, chỉ cần khởi động khi sử dụng chức năng tương ứng. Các thành phần này không phải điều kiện bắt buộc để thực hiện quy trình Ticket cơ bản.

> **Ghi chú bổ sung thông tin máy — không giữ trong bản nộp:** Nếu cần trình bày cấu hình phần cứng, mở **Settings → System → About**, lấy tên bộ xử lý, dung lượng RAM và phiên bản Windows rồi bổ sung trước Bảng 3.1. Chưa điền các thông số này khi chưa đối chiếu máy thực tế. Không cần chụp tên thiết bị, Product ID hoặc Device ID.

## 3.1.2. Tổ chức môi trường chạy

Trong môi trường phát triển, PostgreSQL, Redis và MinIO chạy bằng Docker Compose. Backend chạy từ Visual Studio với profile Container (Dockerfile), còn frontend sử dụng máy chủ phát triển Vite. Cách tổ chức này cho phép chỉnh sửa giao diện, gỡ lỗi API và duy trì dữ liệu trong các volume của Docker.

Bảng 3.2 liệt kê địa chỉ truy cập theo cấu hình cổng mặc định. Khi thay đổi cổng, cấu hình kết nối và proxy phải được điều chỉnh tương ứng.

**Bảng 3.2. Địa chỉ các thành phần trong môi trường phát triển**

| Thành phần | Địa chỉ trên máy cá nhân | Vai trò |
|---|---|---|
| Frontend Vite | `http://localhost:5173` | Truy cập giao diện ứng dụng |
| Backend theo profile Container | `http://localhost:5000` | Tiếp nhận yêu cầu API |
| Swagger UI | `http://localhost:5000/swagger` | Hiển thị tài liệu và hỗ trợ gọi API trong Development |
| Kiểm tra tiến trình API | `http://localhost:5000/health/live` | Kiểm tra phản hồi của ứng dụng backend |
| PostgreSQL | `localhost:5432` | Kết nối cơ sở dữ liệu |
| Redis | `localhost:6379` | Dịch vụ hạ tầng được cấu hình sẵn |
| MinIO API / Console | `http://localhost:9000` / `http://localhost:9001` | Lưu trữ tệp / giao diện quản lý lưu trữ |

Frontend chuyển tiếp các đường dẫn `/api`, `/health` và `/hubs` đến backend thông qua proxy của Vite; kết nối hub hỗ trợ WebSocket. Vì backend chạy trong container, các kết nối đến dịch vụ được công bố trên máy sử dụng cấu hình host phù hợp, như `host.docker.internal` trong profile phát triển.

[CHÈN HÌNH 3.1: Các dịch vụ hạ tầng Helpdesk trong Docker Desktop]

*Hình 3.1. Các dịch vụ hạ tầng của hệ thống trong môi trường phát triển*

> **Hướng dẫn chụp Hình 3.1 — xóa ghi chú sau khi chèn ảnh:**
>
> 1. Sau khi đã khởi tạo môi trường, bật Docker Desktop và chờ Linux engine sẵn sàng.
> 2. Tại thư mục gốc dự án, chạy `powershell -NoProfile -ExecutionPolicy Bypass -File .\Start-Development.ps1`.
> 3. Mở **Docker Desktop → Containers**, mở rộng nhóm Compose của Helpdesk để thấy PostgreSQL, Redis và MinIO. Chụp tên dịch vụ cùng trạng thái đang chạy; chỉ ghi trạng thái healthy nếu giao diện thực tế hiển thị.
> 4. Không mở trang Environment hoặc Inspect để chụp vì có thể chứa thông tin xác thực. Ảnh này minh họa trạng thái container, không thay thế kiểm thử chức năng.

## 3.1.3. Quy trình cài đặt và khởi chạy

Quá trình chuẩn bị môi trường gồm cài đặt phụ thuộc, thiết lập cấu hình, khởi tạo cơ sở dữ liệu và chạy ứng dụng. Các bước khởi tạo lần đầu được tách khỏi thao tác khởi động hằng ngày để giữ nguyên dữ liệu và thông tin cấu hình đã có.

**Chuẩn bị mã nguồn và thư viện.** Mã nguồn được đặt trong cùng repository với hai thư mục `fe` và `be`. Các phụ thuộc frontend được cài theo `package-lock.json` bằng `npm ci`; backend khôi phục package bằng `dotnet restore`. Công cụ migration được khôi phục theo tool manifest của dự án.

**Thiết lập cấu hình.** Tệp `.env` tại thư mục gốc cung cấp cấu hình cho Docker Compose. Backend Development sử dụng cấu hình ứng dụng, user-secrets và biến môi trường; frontend dùng cấu hình trong `fe/.env.local`. Các script khởi tạo và đồng bộ cấu hình hỗ trợ thiết lập kết nối PostgreSQL, tài khoản ứng dụng MinIO và thông tin xác thực cần thiết. Giá trị bí mật không được đưa vào mã nguồn frontend hoặc ảnh minh họa báo cáo.

**Khởi tạo dữ liệu.** Cơ sở dữ liệu được cập nhật bằng các migration đã kiểm tra. Sau đó, các lệnh `seed-identity` và `bootstrap-admin` bổ sung danh mục quyền, vai trò và tài khoản quản trị ban đầu theo cấu hình. Khởi động API không thay thế bước áp dụng migration. Với môi trường đã có dữ liệu, việc khởi chạy hằng ngày không yêu cầu tạo lại cơ sở dữ liệu.

**Khởi chạy ứng dụng.** Khi đã hoàn tất các bước khởi tạo, tại thư mục gốc dự án thực hiện:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\Start-Development.ps1
```

Mở một terminal khác để chạy frontend:

```powershell
npm --prefix fe run dev
```

Trong Visual Studio, mở `be/be.sln`, chọn project `be` làm startup project, chọn profile **Container (Dockerfile)** và nhấn **F5**. Các địa chỉ truy cập tương ứng được trình bày ở Bảng 3.2.

**Kiểm tra ban đầu.** Truy cập Swagger UI để kiểm tra API đã được khởi chạy, mở `/health/live` để xem phản hồi và truy cập frontend để kiểm tra giao diện. Việc đăng nhập, thao tác Ticket và kiểm tra phân quyền được thực hiện ở các mục chức năng, kiểm thử tiếp theo.

[CHÈN HÌNH 3.2: Giao diện Swagger UI của backend trong môi trường Development]

*Hình 3.2. Tài liệu API trên Swagger UI trong môi trường phát triển*

> **Hướng dẫn chụp Hình 3.2 — xóa ghi chú sau khi chèn ảnh:**
>
> 1. Chạy backend bằng profile **Container (Dockerfile)** như trên.
> 2. Mở `http://localhost:5000/swagger`. Chờ trang hiển thị các nhóm API; có thể thu gọn các nhóm để ảnh gọn và dễ đọc.
> 3. Chụp thanh địa chỉ và vùng tài liệu API. Không mở hộp Authorize hoặc phản hồi đăng nhập có chứa token.
> 4. Kiểm tra thêm `http://localhost:5000/health/live`; chỉ ghi nhận kết quả sau khi đã mở thực tế. Không cần chụp riêng trang này nếu Hình 3.2 đã đủ minh họa môi trường API.
>
> Với máy chưa được khởi tạo, thực hiện đầy đủ hướng dẫn tại `docs/installation-and-running.md` trước khi chạy các lệnh hằng ngày. Không chạy lại thao tác tạo dữ liệu chỉ để chuẩn bị ảnh.

## 3.1.4. Phương án triển khai phục vụ trình diễn

Dự án cung cấp cấu hình `docker-compose.demo.yml` để chạy bản demo độc lập trên máy tính cá nhân. Cấu hình gồm frontend được build và phục vụ qua Nginx, backend ASP.NET Core, PostgreSQL và MinIO. Dữ liệu, volume và tài khoản của bản demo được tách khỏi môi trường phát triển. Địa chỉ truy cập cục bộ mặc định của bản demo là `http://127.0.0.1:8090`.

Khi cần trình diễn qua Internet, Cloudflare Tunnel chuyển tiếp truy cập từ địa chỉ HTTPS tạm thời đến dịch vụ Web của bản demo. Frontend, API và hub sử dụng cùng địa chỉ truy cập. Backend của bản demo chạy với cấu hình Production và không mở Swagger UI; cấu hình này phục vụ trình diễn, chưa phải căn cứ để kết luận hệ thống đáp ứng vận hành liên tục.

Sau khi khởi tạo bản demo và kiểm tra truy cập cục bộ, có thể mở truy cập Internet bằng script quản lý của dự án. URL cần được kiểm tra lại trong từng buổi trình diễn vì có thể thay đổi khi tạo lại tunnel. Máy chủ cá nhân, Docker và kết nối mạng cần được duy trì trong suốt thời gian sử dụng.

> **Ảnh bổ sung nếu có trình diễn qua Internet — không bắt buộc:**
>
> 1. Thực hiện quy trình khởi tạo tại `docs/self-host-demo.md` nếu chưa có môi trường demo; dùng cơ sở dữ liệu demo riêng.
> 2. Chạy `powershell -NoProfile -ExecutionPolicy Bypass -File .\Start-SelfHostDemo.ps1` và mở `http://127.0.0.1:8090` để kiểm tra cục bộ.
> 3. Khi bản demo hoạt động, chạy `powershell -NoProfile -ExecutionPolicy Bypass -File .\Start-SelfHostDemo.ps1 -Public` và lấy URL mới nhất do script trả về.
> 4. Dùng điện thoại qua mạng di động hoặc máy ở mạng khác mở URL đó. Chụp giao diện ứng dụng và thanh địa chỉ HTTPS; sử dụng dữ liệu minh họa, không chụp mật khẩu hoặc thông tin tài khoản quản trị.
> 5. Nếu bổ sung ảnh ngay tại mục này, đặt chú thích **“Hình 3.3. Truy cập bản demo Helpdesk qua địa chỉ HTTPS từ thiết bị bên ngoài”**. Nếu không thực hiện, bỏ phần hướng dẫn này và dành số Hình 3.3 cho mục tiếp theo.
