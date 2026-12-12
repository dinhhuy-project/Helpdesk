"""Draw permission gates and source-grounded Helpdesk UI wireframes."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle


ASSETS = Path(__file__).resolve().parent / "assets"
ASSETS.mkdir(exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "path"})
INK, EDGE, BLUE = "#202a35", "#64748b", "#234b70"
PALE, LIGHT = "#f1f5f9", "#e6eef6"


def canvas(width, height, figsize):
    fig, ax = plt.subplots(figsize=figsize)
    fig.subplots_adjust(left=.02, right=.98, bottom=.02, top=.98)
    ax.set(xlim=(0, width), ylim=(0, height))
    ax.axis("off")
    return fig, ax


def label(ax, x, y, value, size=12, bold=False, align="center", **kwargs):
    return ax.text(x, y, value, fontsize=size, color=INK, ha=align,
                   va="center", weight="bold" if bold else "normal",
                   linespacing=1.4, **kwargs)


def rect(ax, x, y, w, h, fill="white", dashed=False, rounded=False):
    if rounded:
        patch = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=.01,rounding_size=.10",
                               facecolor=fill, edgecolor=EDGE, linewidth=1.05,
                               linestyle="--" if dashed else "-")
    else:
        patch = Rectangle((x, y), w, h, facecolor=fill, edgecolor=EDGE,
                          linewidth=1.05, linestyle="--" if dashed else "-")
    ax.add_patch(patch)


def arrow(ax, start, end, text=None, at=None):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="->", mutation_scale=13,
                                linewidth=1.1, color=EDGE))
    if text:
        label(ax, *at, text, size=10.5,
              bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.2})


def save(fig, stem):
    for ext in ("png", "svg"):
        fig.savefig(ASSETS / f"{stem}.{ext}", dpi=300, facecolor="white")
    plt.close(fig)
    print(stem)


def access_gates():
    fig, ax = canvas(16, 19, (10, 11.8))
    label(ax, 8, 18.45, "KIỂM SOÁT TRUY CẬP TICKET", size=16, bold=True)
    x, w, h = 4.8, 7.9, 2.05
    rect(ax, x-w/2, 16.2, w, 1.05, fill=LIGHT, rounded=True)
    label(ax, x, 16.725, "Yêu cầu đọc hoặc thao tác Ticket", bold=True)
    gates = [
        (14.2, "Phiên đăng nhập và tài khoản\ncòn hợp lệ?", "401\nYêu cầu xác thực lại"),
        (11.2, "Có quyền chức năng\nphù hợp?", "403\nThiếu quyền chức năng"),
        (8.2, "Ticket thuộc phạm vi\nđược truy cập?", "404\nKhông tìm thấy hoặc\nngoài phạm vi"),
        (5.2, "Điều kiện nghiệp vụ và\nphiên bản có hợp lệ?", "Từ chối thao tác\nLỗi nghiệp vụ / xung đột\nVí dụ: 400 hoặc 409"),
    ]
    arrow(ax, (x, 16.2), (x, gates[0][0]+h/2))
    for i, (y, prompt, failure) in enumerate(gates):
        ax.add_patch(Polygon([(x-w/2, y), (x, y+h/2), (x+w/2, y), (x, y-h/2)],
                             closed=True, facecolor=PALE, edgecolor=EDGE, linewidth=1.1))
        label(ax, x, y, prompt, size=11.5, bold=True)
        rect(ax, 10.55, y-.72, 5.05, 1.44, fill="#fafafa", rounded=True)
        label(ax, 13.075, y, failure, size=11.2)
        arrow(ax, (x+w/2, y), (10.55, y), "Không", (9.7, y+.3))
        next_top = gates[i+1][0]+h/2 if i < len(gates)-1 else 2.9
        arrow(ax, (x, y-h/2), (x, next_top), "Đạt", (x+.42, (y-h/2+next_top)/2))
    rect(ax, x-w/2, 1.55, w, 1.35, fill=LIGHT, rounded=True)
    label(ax, x, 2.225, "Đọc / ghi dữ liệu được phép\nLọc nội dung theo quyền công khai và nội bộ", size=11.5, bold=True)
    label(ax, 8, .65, "Sơ đồ khái quát cho Ticket cần đăng nhập; các API có thể kết hợp các bước kiểm tra.", size=10)
    save(fig, "hinh-2-10-kiem-soat-truy-cap-ticket")


def frame(ax, width, top, bottom=.9):
    rect(ax, .25, bottom, width-.5, top-bottom, rounded=True)
    rect(ax, .25, bottom, 3.05, top-bottom, fill=PALE)
    rect(ax, 3.3, top-1, width-3.55, 1, fill=LIGHT)
    label(ax, 1.775, top-.5, "HELPDESK", size=14, bold=True)
    groups = [
        ("CÁ NHÂN", "Trang chủ\nTài khoản / Bảo mật"),
        ("YÊU CẦU HỖ TRỢ", "Tra cứu tri thức\nSự cố chung\nDanh sách yêu cầu\nTạo yêu cầu"),
        ("QUẢN TRỊ", "Các mục theo quyền"),
        ("THEO DÕI", "Thông báo\nTổng quan / Báo cáo"),
    ]
    y = top-1.4
    for heading, body in groups:
        label(ax, .5, y, heading, size=10.2, bold=True, align="left")
        lines = body.count("\n")+1
        ax.text(.5, y-.32, body, fontsize=10.2, color=INK, va="top", linespacing=1.7)
        y -= .48 + lines*.34 + .5
    label(ax, 3.65, top-.5, "Xin chào, [tên người dùng]", size=11.2, align="left")
    label(ax, width-.6, top-.5, "Thông báo  |  Tài khoản  |  Đăng xuất", size=10.8, align="right")


def input_field(ax, x, y, w, title, value):
    label(ax, x, y+.7, title, size=10, align="left")
    rect(ax, x, y, w, .48, fill="#fafafa")
    label(ax, x+.12, y+.24, value, size=9.8, align="left")


def list_wireframe():
    fig, ax = canvas(18, 12, (13, 8.7))
    label(ax, 9, 11.55, "BỐ CỤC MÀN HÌNH DANH SÁCH YÊU CẦU", size=16, bold=True)
    frame(ax, 18, 11)
    left, right = 3.65, 17.4
    label(ax, left, 9.45, "Danh sách yêu cầu", size=14, bold=True, align="left")
    rect(ax, 14.6, 9.15, 2.8, .6, fill=LIGHT)
    label(ax, 16, 9.45, "Tạo yêu cầu (*)", size=11)
    rect(ax, left, 6.05, right-left, 2.75, rounded=True)
    for x, w, title, value in [
        (3.95, 4, "Tìm trong tiêu đề", "Nhập tiêu đề yêu cầu..."),
        (8.2, 2.3, "Số yêu cầu", "[Số]"),
        (10.75, 3.0, "Trạng thái", "Tất cả trạng thái"),
        (14, 3.1, "Độ ưu tiên", "Tất cả mức ưu tiên"),
    ]:
        input_field(ax, x, 7.5, w, title, value)
    label(ax, 3.95, 7.0, "+  Lọc và sắp xếp thêm", size=10.8, align="left")
    rect(ax, 3.95, 6.3, 2.75, .48, fill=LIGHT)
    label(ax, 5.325, 6.54, "Áp dụng bộ lọc", size=10)
    rect(ax, 6.95, 6.3, 2.3, .48)
    label(ax, 8.1, 6.54, "Xóa bộ lọc", size=10)
    columns = [(5.3, "Yêu cầu"), (2.25, "Trạng thái"), (1.6, "Ưu tiên"), (2.6, "Người xử lý"), (2, "Ngày tạo")]
    table_left, table_top, row_h = left, 5.65, .7
    for i in range(4):
        y = table_top-(i+1)*row_h
        rect(ax, table_left, y, right-left, row_h, fill=PALE if i == 0 else "white")
        x = table_left
        for width, title in columns:
            if i == 0:
                label(ax, x+.14, y+row_h/2, title, size=10.2, bold=True, align="left")
            elif title == "Yêu cầu":
                label(ax, x+.14, y+row_h/2, "[Mã yêu cầu]  [Tiêu đề]", size=10.4, align="left")
            else:
                label(ax, x+.14, y+row_h/2, "[Dữ liệu]", size=10, align="left")
            x += width
    label(ax, 3.85, 2.25, "Chỉ hiển thị dữ liệu thuộc phạm vi truy cập", size=10, align="left")
    label(ax, 17.2, 2.25, "Trang trước   [Trang]   Trang sau", size=10.5, align="right")
    label(ax, 9, .4, "Phác thảo theo mã nguồn, không phải ảnh chạy thực tế. (*) Chỉ hiện khi có quyền tạo yêu cầu.", size=10.2)
    save(fig, "hinh-2-11-bo-cuc-danh-sach-yeu-cau")


def block(ax, y, h, title, body, conditional=False):
    rect(ax, 3.65, y, 13.75, h, fill="#fafafa" if conditional else "white",
         dashed=conditional, rounded=True)
    label(ax, 3.95, y+h-.31, title, size=11.4, bold=True, align="left")
    label(ax, 3.95, y+.32, body, size=10.3, align="left")


def detail_wireframe():
    fig, ax = canvas(18, 18, (12, 12))
    label(ax, 9, 17.6, "BỐ CỤC MÀN HÌNH CHI TIẾT YÊU CẦU", size=16, bold=True)
    frame(ax, 18, 17.05, bottom=.95)
    label(ax, 3.65, 15.62, "←  Quay lại danh sách", size=10.5, align="left")
    label(ax, 3.65, 14.98, "[Mã yêu cầu]  [Tiêu đề yêu cầu]", size=14, bold=True, align="left")
    label(ax, 3.65, 14.48, "[Trạng thái]     [Mức ưu tiên]", size=11, align="left")
    block(ax, 12.8, 1.2, "Nội dung yêu cầu", "Mô tả vấn đề; kết quả giải quyết khi có")
    block(ax, 11.3, 1.2, "Thông tin yêu cầu", "Thời điểm tạo / cập nhật; người yêu cầu; nhóm và người xử lý; các mốc hoàn tất")
    block(ax, 9.8, 1.2, "Thao tác xử lý", "Phân công và chuyển trạng thái theo quyền, phạm vi và dữ liệu hiện tại")
    block(ax, 8.3, 1.2, "SLA của yêu cầu", "Hạn phản hồi, hạn giải quyết và tình trạng thực hiện")
    block(ax, 6.8, 1.2, "Tạo bản nháp tri thức (*)", "Hiển thị khi trạng thái Ticket và quyền tài khoản phù hợp", conditional=True)
    block(ax, 5.3, 1.2, "Tệp đính kèm", "Danh sách và thao tác tệp theo quyền truy cập")
    block(ax, 3.4, 1.6, "Thảo luận", "Công khai / Nội bộ (*)   •   Nội dung bình luận   •   Biểu mẫu gửi theo quyền")
    block(ax, 1.5, 1.6, "Lịch sử hoạt động", "Các sự kiện xử lý được phép xem và điều khiển phân trang")
    label(ax, 9, .4, "Phác thảo trang cuộn dọc; (*) nội dung phụ thuộc điều kiện. Không phải ảnh chạy thực tế.", size=10)
    save(fig, "hinh-2-12-bo-cuc-chi-tiet-yeu-cau")


if __name__ == "__main__":
    access_gates()
    list_wireframe()
    detail_wireframe()
