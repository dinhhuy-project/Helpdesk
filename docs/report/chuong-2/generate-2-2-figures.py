"""Draw the report's use case diagrams; no application code is changed."""

from pathlib import Path
from math import sqrt

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, Rectangle


ASSETS = Path(__file__).resolve().parent / "assets"
ASSETS.mkdir(exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "path"})
INK = "#202a35"
EDGE = "#475569"
BLUE = "#234b70"


def canvas(height, figsize):
    fig, ax = plt.subplots(figsize=figsize)
    fig.subplots_adjust(left=0.015, right=0.985, top=0.985, bottom=0.025)
    ax.set(xlim=(0, 16), ylim=(0, height))
    ax.axis("off")
    return fig, ax


def text(ax, x, y, value, size=12, bold=False, **kwargs):
    return ax.text(x, y, value, ha="center", va="center", fontsize=size,
                   weight="bold" if bold else "normal", color=INK,
                   linespacing=1.5, **kwargs)


def boundary(ax, x, y, w, h, title):
    ax.add_patch(Rectangle((x, y), w, h, fill=False, linewidth=1.5, edgecolor=BLUE))
    text(ax, x + w / 2, y + h - 0.40, title, size=15, bold=True)


def actor(ax, x, y, name):
    """Return the association anchor at the torso's height."""
    ax.add_patch(Circle((x, y + 0.45), 0.18, fill=False, linewidth=1.4, color=INK))
    ax.plot([x, x], [y + 0.27, y - 0.28], color=INK, lw=1.4)
    ax.plot([x - 0.34, x + 0.34], [y + 0.06, y + 0.06], color=INK, lw=1.4)
    ax.plot([x - 0.28, x, x + 0.28], [y - 0.67, y - 0.28, y - 0.67], color=INK, lw=1.4)
    text(ax, x, y - 1.02, name, size=12.5, bold=True)
    return (x, y + 0.06)


def usecase(ax, x, y, w, h, value, size=12):
    patch = Ellipse((x, y), w, h, linewidth=1.15, edgecolor=EDGE, facecolor="white", zorder=3)
    ax.add_patch(patch)
    text(ax, x, y, value, size=size, zorder=4)
    return (x, y, w / 2, h / 2)


def on_ellipse(ellipse, toward):
    x, y, rx, ry = ellipse
    dx, dy = toward[0] - x, toward[1] - y
    scale = 1 / sqrt((dx / rx) ** 2 + (dy / ry) ** 2)
    return (x + dx * scale, y + dy * scale)


def associate(ax, actor_anchor, ellipse):
    target = on_ellipse(ellipse, actor_anchor)
    sign = 1 if target[0] > actor_anchor[0] else -1
    start = (actor_anchor[0] + sign * 0.36, actor_anchor[1])
    ax.plot([start[0], target[0]], [start[1], target[1]], color=EDGE, linewidth=0.95, zorder=1)


def include(ax, source, target, label_at):
    start = on_ellipse(source, target[:2])
    end = on_ellipse(target, source[:2])
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="->", mutation_scale=13,
                                linestyle=(0, (5, 4)), linewidth=1.15, color=EDGE, zorder=2))
    text(ax, *label_at, "«include»", size=11.5,
         bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.2}, zorder=5)


def save(fig, stem):
    for suffix in ("png", "svg"):
        fig.savefig(ASSETS / f"{stem}.{suffix}", dpi=300, facecolor="white")
    plt.close(fig)
    print(stem)


# Figure 2.2: selected catalog entries; each ellipse represents one use case.
fig, ax = canvas(15.5, (10.5, 10.2))
boundary(ax, 3.05, 1.10, 9.90, 14.10, "HỆ THỐNG HELPDESK")
requester = actor(ax, 1.30, 12.25, "Người gửi\nyêu cầu")
agent = actor(ax, 1.30, 8.35, "Nhân viên\nhỗ trợ")
leader = actor(ax, 1.30, 4.25, "Trưởng nhóm")
admin = actor(ax, 14.75, 11.30, "Quản trị viên")
guest = actor(ax, 14.75, 3.60, "Khách chưa\nđăng nhập")

create = usecase(ax, 5.65, 13.30, 4.35, 1.75, "Tạo yêu cầu hỗ trợ\nUC-08", size=13.5)
follow = usecase(ax, 5.65, 10.55, 4.35, 1.95, "Tìm kiếm và đọc\nTicket\nUC-09", size=13.5)
state = usecase(ax, 5.65, 7.80, 4.35, 1.85, "Cập nhật trạng thái\nTicket\nUC-11", size=13.5)
assign = usecase(ax, 5.65, 5.05, 4.35, 1.75, "Phân công Ticket\nUC-10", size=13.5)
report = usecase(ax, 5.65, 2.30, 4.35, 1.75, "Xem tổng quan\nvà báo cáo\nUC-17", size=13.5)
manage = usecase(ax, 10.45, 13.30, 4.35, 1.75, "Quản trị tài khoản\nUC-03", size=13.5)
teams = usecase(ax, 10.45, 10.55, 4.35, 1.95, "Quản lý nhóm\nhỗ trợ\nUC-06", size=13.5)
sla = usecase(ax, 10.45, 7.80, 4.35, 1.85, "Quản lý chính sách\nvà theo dõi SLA\nUC-16", size=13.5)
publish = usecase(ax, 10.45, 5.05, 4.35, 1.95, "Quản lý bài tri thức\nUC-19", size=13.5)
public = usecase(ax, 10.45, 2.30, 4.35, 1.75, "Tra cứu hướng dẫn\nUC-18", size=13.5)

for who, cases in [
    (requester, [create, follow, state]),
    (agent, [follow, state]),
    (leader, [assign, state, report]),
    (admin, [manage, teams, sla]),
    (guest, [public]),
]:
    for case in cases:
        associate(ax, who, case)

# Route this association through the margin so it cannot pass under UC-10.
ax.plot([agent[0] + 0.36, 2.66, 2.66, report[0] - report[2]],
        [agent[1], agent[1], report[1], report[1]],
        color=EDGE, linewidth=0.95, zorder=1)

# Keep the long publication association clear of the SLA ellipse and actor label.
ax.plot([admin[0] - 0.36, 13.28, 13.28, publish[0] + publish[2]],
        [admin[1], admin[1], publish[1], publish[1]],
        color=EDGE, linewidth=0.95, zorder=1)

text(ax, 8, 0.57, "Sơ đồ rút gọn, thể hiện các Use Case và tương tác tiêu biểu.", size=11)
text(ax, 8, 0.15, "Quyền chi tiết và chức năng dùng chung được mô tả trong phần đặc tả.", size=10.5)
save(fig, "hinh-2-2-use-case-tong-quat")


# Figure 2.3: mandatory included checks, not a sequence or state machine.
fig, ax = canvas(10.2, (11, 7.2))
boundary(ax, 3.40, 0.85, 12.25, 9.05, "PHÂN HỆ TICKET — UC-11")
agent = actor(ax, 1.50, 8.35, "Nhân viên hỗ trợ")
leader = actor(ax, 1.50, 6.12, "Trưởng nhóm")
requester = actor(ax, 1.50, 3.89, "Người gửi yêu cầu")
admin = actor(ax, 1.50, 1.66, "Quản trị viên")

state = usecase(ax, 6.60, 5.15, 4.65, 2.15, "Cập nhật trạng thái\nTicket\nUC-11", size=13)
access = usecase(ax, 12.50, 7.55, 5.20, 1.80, "Kiểm tra phiên, quyền\nvà phạm vi Ticket", size=12.5)
transition = usecase(ax, 12.50, 2.75, 5.20, 1.80, "Kiểm tra chuyển trạng thái\nvà dữ liệu yêu cầu", size=12.5)
for who in (agent, leader, requester, admin):
    associate(ax, who, state)
include(ax, state, access, (9.22, 6.65))
include(ax, state, transition, (9.22, 3.62))
text(ax, 9.52, 1.30, "Nhánh thao tác phụ thuộc quyền, trạng thái và phân công hiện tại.", size=10.5)
text(ax, 8, 0.28, "«include»: hành vi kiểm tra bắt buộc khi thực hiện Use Case gốc.", size=11)
save(fig, "hinh-2-3-use-case-cap-nhat-trang-thai")
