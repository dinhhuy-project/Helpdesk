"""Render the report's business workflow and Ticket state diagrams."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle


ASSETS = Path(__file__).resolve().parent / "assets"
ASSETS.mkdir(exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "path"})
INK = "#202a35"
EDGE = "#475569"
BLUE = "#234b70"


def canvas(w, h, figsize):
    fig, ax = plt.subplots(figsize=figsize)
    fig.subplots_adjust(left=0.015, right=0.985, top=0.985, bottom=0.025)
    ax.set(xlim=(0, w), ylim=(0, h))
    ax.axis("off")
    return fig, ax


def text(ax, x, y, value, size=13, bold=False, **kwargs):
    return ax.text(x, y, value, ha="center", va="center", fontsize=size,
                   weight="bold" if bold else "normal", color=INK,
                   linespacing=1.45, **kwargs)


def box(ax, x, y, w, h, value, size=13, fill="#f8fafc"):
    patch = FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                          boxstyle="round,pad=0.015,rounding_size=0.13",
                          facecolor=fill, edgecolor=EDGE, linewidth=1.2, zorder=3)
    ax.add_patch(patch)
    text(ax, x, y, value, size=size, zorder=4)


def arrow(ax, points, label=None, at=None, size=12):
    if len(points) > 2:
        ax.plot([p[0] for p in points[:-1]], [p[1] for p in points[:-1]],
                color=EDGE, linewidth=1.15, zorder=1)
    ax.add_patch(FancyArrowPatch(points[-2], points[-1], arrowstyle="->",
                                mutation_scale=13, linewidth=1.15, color=EDGE,
                                shrinkA=0, shrinkB=1, zorder=2))
    if label:
        text(ax, *at, label, size=size,
             bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5}, zorder=5)


def dot(ax, x, y, final=False):
    if final:
        ax.add_patch(Circle((x, y), .18, facecolor="white", edgecolor=INK, lw=1.25))
    ax.add_patch(Circle((x, y), .105, color=INK))


def save(fig, stem):
    for extension in ("png", "svg"):
        fig.savefig(ASSETS / f"{stem}.{extension}", dpi=300, facecolor="white")
    plt.close(fig)
    print(stem)


# Figure 2.4: the normal business path, with explicit resolve/reopen confirmation.
fig, ax = canvas(15, 18, (10.5, 11.4))
for left, right, heading in [
    (.35, 4.95, "NGƯỜI YÊU CẦU"),
    (4.95, 9.55, "HỆ THỐNG"),
    (9.55, 14.15, "NGƯỜI ĐIỀU PHỐI /\nNHÂN VIÊN HỖ TRỢ"),
]:
    ax.add_patch(Rectangle((left, 1.0), right-left, 16.5, fill=False, edgecolor=EDGE, lw=.9))
    ax.add_patch(Rectangle((left, 16.45), right-left, 1.05, facecolor="#eef2f6", edgecolor=EDGE, lw=.9))
    text(ax, (left+right)/2, 16.98, heading, size=13, bold=True)

dot(ax, 2.65, 16.12)
box(ax, 2.65, 14.9, 3.65, 1.6, "Đăng nhập, nhập\nvà gửi yêu cầu")
box(ax, 7.25, 14.9, 3.65, 1.6, "Kiểm tra, tạo Ticket\nMới tạo; lưu SLA\nnếu có chính sách")
box(ax, 11.85, 14.9, 3.65, 1.6, "Phân công nhóm\nvà nhân viên hợp lệ")
ax.add_patch(Polygon([(11.85,13.65),(12.10,13.40),(11.85,13.15),(11.60,13.40)],
                     facecolor="white", edgecolor=EDGE, lw=1.15, zorder=3))
box(ax, 11.85, 12.1, 3.65, 1.5, "Chọn bắt đầu\nxử lý Ticket")
box(ax, 7.25, 12.1, 3.65, 1.5, "Kiểm tra và cập nhật\nĐang xử lý")
box(ax, 11.85, 9.3, 3.65, 1.5, "Phản hồi, xử lý\nvà gửi kết quả")
box(ax, 7.25, 9.3, 3.65, 1.5, "Kiểm tra, ghi nhận\nĐã giải quyết")
box(ax, 2.65, 9.3, 3.65, 1.5, "Đọc và đánh giá\nkết quả giải quyết")
ax.add_patch(Polygon([(2.65, 7.45), (4.05, 6.6), (2.65, 5.75), (1.25, 6.6)],
                     facecolor="white", edgecolor=EDGE, lw=1.2, zorder=3))
text(ax, 2.65, 6.6, "Kết quả\nđạt yêu cầu?", size=13, zorder=4)
box(ax, 7.25, 6.6, 3.65, 1.5, "Kiểm tra yêu cầu\nmở lại; ghi Mở lại")
box(ax, 2.65, 3.6, 3.65, 1.5, "Gửi xác nhận đóng")
box(ax, 7.25, 3.6, 3.65, 1.5, "Kiểm tra và ghi nhận\nĐã đóng")
dot(ax, 7.25, 1.7, final=True)

arrow(ax, [(2.65,16.01),(2.65,15.70)])
arrow(ax, [(4.475,14.9),(5.425,14.9)])
arrow(ax, [(9.075,14.9),(10.025,14.9)])
arrow(ax, [(11.85,14.1),(11.85,13.65)])
arrow(ax, [(11.85,13.15),(11.85,12.85)])
arrow(ax, [(10.025,12.1),(9.075,12.1)])
arrow(ax, [(7.25,11.35),(7.25,10.65),(11.85,10.65),(11.85,10.05)])
arrow(ax, [(10.025,9.3),(9.075,9.3)])
arrow(ax, [(5.425,9.3),(4.475,9.3)])
arrow(ax, [(2.65,8.55),(2.65,7.45)])
arrow(ax, [(2.65,5.75),(2.65,4.35)], "Đạt", (3.08,5.05))
arrow(ax, [(4.05,6.6),(5.425,6.6)], "Chưa đạt:\ngửi mở lại", (4.75,7.20), size=11)
arrow(ax, [(9.075,6.6),(14.55,6.6),(14.55,13.40),(12.10,13.40)])
arrow(ax, [(4.475,3.6),(5.425,3.6)])
arrow(ax, [(7.25,2.85),(7.25,1.88)])
text(ax, 7.5, .45, "Luồng chính khi các điều kiện hợp lệ; chờ bổ sung và hủy được mô tả ở Hình 2.5.", size=11)
save(fig, "hinh-2-4-quy-trinh-xu-ly-tong-the")


# Figure 2.5: conceptual open composite represents exactly four persisted statuses.
fig, ax = canvas(16, 14, (11, 9.3))
ax.add_patch(FancyBboxPatch((1.45,6.2),13.5,5.8,
                          boxstyle="round,pad=0.02,rounding_size=0.18",
                          facecolor="white", edgecolor=BLUE, linewidth=1.5, zorder=0))
text(ax,8.2,11.55,"ĐANG MỞ XỬ LÝ",size=15,bold=True)
dot(ax,3.7,13.0)
box(ax,3.7,9.8,3.25,1.4,"Mới tạo\nNew",size=13.5)
box(ax,8.0,9.8,3.25,1.4,"Đang xử lý\nInProgress",size=13.5)
box(ax,12.5,9.8,3.65,1.4,"Chờ người yêu cầu\nWaitingForRequester",size=12)
box(ax,3.7,7.5,3.25,1.4,"Mở lại\nReopened",size=13.5)
box(ax,8.0,4.6,3.25,1.4,"Đã giải quyết\nResolved",size=13.5)
box(ax,12.5,4.6,3.25,1.4,"Đã đóng\nClosed",size=13.5)
box(ax,3.7,2.25,3.25,1.4,"Đã hủy\nCancelled",size=13.5)
dot(ax,12.5,2.25,final=True)
dot(ax,3.7,.85,final=True)

arrow(ax,[(3.7,12.89),(3.7,10.50)],"Tạo Ticket",(4.53,12.55),size=12)
arrow(ax,[(5.325,9.8),(6.375,9.8)],"Bắt đầu",(5.85,10.80),size=12)
arrow(ax,[(8,10.5),(8,10.95),(12.5,10.95),(12.5,10.5)],"Chờ bổ sung",(10.25,11.15),size=12)
arrow(ax,[(12.5,9.1),(12.5,8.65),(8,8.65),(8,9.1)],"Tiếp tục",(10.25,8.25),size=12)
arrow(ax,[(5.325,7.95),(6.375,9.45)],"Bắt đầu lại",(5.20,8.55),size=12)
arrow(ax,[(7.5,9.1),(7.5,5.3)],"Giải quyết\n[có tóm tắt]",(8.95,6.8),size=12)
arrow(ax,[(9.625,4.6),(10.875,4.6)],"Xác nhận đóng",(10.25,5.65),size=12)
arrow(ax,[(6.375,4.6),(3.7,4.6),(3.7,6.8)],"Mở lại",(5.0,5.0),size=12)
arrow(ax,[(1.45,7.0),(.55,7.0),(.55,2.25),(2.075,2.25)],"Hủy",(.98,4.9),size=12)
arrow(ax,[(12.5,3.9),(12.5,2.43)])
arrow(ax,[(3.7,1.55),(3.7,1.03)])
text(ax,9.1,.85,"Đã đóng và Đã hủy:\nkhông có phép chuyển tiếp.",size=11.5)
text(ax,8,.25,"Mũi tên Hủy từ khung áp dụng cho cả bốn trạng thái đang mở bên trong.",size=11)
save(fig,"hinh-2-5-so-do-trang-thai-ticket")
