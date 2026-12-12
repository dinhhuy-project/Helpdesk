"""Render the report's actor/scope diagram as print-ready PNG and SVG."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "svg.fonttype": "path",
    "savefig.facecolor": "white",
})

fig, ax = plt.subplots(figsize=(11, 7.2))
fig.subplots_adjust(left=0.015, right=0.985, bottom=0.025, top=0.99)
ax.set(xlim=(0, 16), ylim=(0, 10))
ax.axis("off")
ink = "#1f2937"
edge = "#4b5563"
accent = "#234b70"


def box(x, y, width, height, fill="white", color=edge, lw=1.25):
    patch = FancyBboxPatch(
        (x, y), width, height,
        boxstyle="round,pad=0.015,rounding_size=0.10",
        facecolor=fill, edgecolor=color, linewidth=lw,
    )
    ax.add_patch(patch)
    return patch


def label(x, y, text, size=13.5, weight="normal", color=ink, **kwargs):
    return ax.text(
        x, y, text, fontsize=size, weight=weight, color=color,
        ha="center", va="center", linespacing=1.55, **kwargs,
    )


def actor(x, y, title, body):
    patch = box(x, y, 3.8, 1.5, fill="#f8fafc")
    label(x + 1.9, y + 1.12, title, size=14, weight="bold")
    label(x + 1.9, y + 0.49, body, size=13)
    return patch


def link(a, b):
    ax.add_patch(FancyArrowPatch(
        a, b, arrowstyle="<->", mutation_scale=12,
        linewidth=1.25, color=edge, shrinkA=4, shrinkB=4,
    ))


# One application boundary; these panels summarize scope, not deployment units.
box(4.55, 1.35, 6.9, 8.25, color=accent, lw=1.7)
label(8, 9.12, "HỆ THỐNG HELPDESK", size=17, weight="bold", color=accent)

box(4.95, 7.15, 6.1, 1.42, fill="#f1f5f9")
label(8, 8.18, "TRA CỨU CÔNG KHAI", size=14, weight="bold")
label(8, 7.56, "Tri thức • sự cố chung\nAPI trợ lý có nguồn", size=13.5)

box(4.95, 3.85, 6.1, 2.70, fill="#f1f5f9")
label(8, 6.10, "NGHIỆP VỤ HỖ TRỢ", size=14, weight="bold")
label(8, 5.08,
      "Ticket • phân công • trao đổi\nTệp đính kèm • theo dõi SLA\nThông báo • tổng quan • báo cáo",
      size=13.5)

box(4.95, 1.85, 6.1, 1.42, fill="#f1f5f9")
label(8, 2.89, "QUẢN TRỊ", size=14, weight="bold")
label(8, 2.28, "Tài khoản • quyền • tổ chức\nDanh mục • SLA • nội dung", size=13.5)

label(8, 6.85, "Kiểm tra phiên và phạm vi truy cập", size=12, color=edge)

actor(0.10, 5.12, "Người gửi yêu cầu", "Tạo, bổ sung thông tin\nTheo dõi, xác nhận kết quả")
actor(0.10, 3.18, "Nhân viên hỗ trợ", "Phản hồi, xử lý Ticket\nGhi nhận kết quả")
actor(0.10, 1.24, "Trưởng nhóm", "Phân công, điều phối\nTheo dõi nhóm phụ trách")
actor(12.10, 7.08, "Khách chưa đăng nhập", "Tra cứu hướng dẫn\nTheo dõi sự cố công khai")
actor(12.10, 1.82, "Quản trị viên", "Quản lý và cấu hình\nTheo quyền được cấp")

link((3.90, 5.87), (4.95, 5.87))
link((3.90, 3.93), (4.95, 4.62))
link((3.90, 1.99), (4.95, 3.99))
link((12.10, 7.83), (11.05, 7.83))
link((12.10, 2.57), (11.05, 2.57))

label(8, 0.82, "Mũi tên hai chiều: thao tác / thông tin phản hồi", size=12)
label(8, 0.30,
      "Các tương tác chính; quyền cụ thể được xác định theo tài khoản và tài nguyên.",
      size=11.5, color=edge)

fig.savefig(ASSETS / "hinh-2-1-tac-nhan-va-pham-vi.png", dpi=300)
fig.savefig(ASSETS / "hinh-2-1-tac-nhan-va-pham-vi.svg")
plt.close(fig)

print("Rendered PNG (3300 x 2160) and SVG in", ASSETS)
