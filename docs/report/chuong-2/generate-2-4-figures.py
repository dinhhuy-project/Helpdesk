"""Render the current Helpdesk architecture and selected physical ER diagrams."""

from pathlib import Path
import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle


ASSETS = Path(__file__).resolve().parent / "assets"
ASSETS.mkdir(exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "path"})
INK, EDGE, BLUE = "#202a35", "#475569", "#234b70"


def canvas(w, h, figsize):
    fig, ax = plt.subplots(figsize=figsize)
    fig.subplots_adjust(left=.015, right=.985, top=.985, bottom=.025)
    ax.set(xlim=(0, w), ylim=(0, h))
    ax.axis("off")
    return fig, ax


def text(ax, x, y, value, size=13, bold=False, **kwargs):
    return ax.text(x, y, value, fontsize=size, color=INK,
                   weight="bold" if bold else "normal", ha="center", va="center",
                   linespacing=1.45, **kwargs)


def panel(ax, x, y, w, h, title, body, size=13, dashed=False):
    ax.add_patch(FancyBboxPatch((x-w/2, y-h/2), w, h,
                              boxstyle="round,pad=.015,rounding_size=.10",
                              facecolor="#f8fafc", edgecolor=EDGE, linewidth=1.2,
                              linestyle="--" if dashed else "-", zorder=3))
    text(ax, x, y+h/2-.38, title, size=size, bold=True, zorder=4)
    text(ax, x, y-.22, body, size=size-1, zorder=4)


def arrow(ax, points, both=False, dashed=False, label=None, at=None):
    style = "<->" if both else "->"
    if len(points)>2:
        ax.plot([p[0] for p in points[:-1]], [p[1] for p in points[:-1]],
                color=EDGE, lw=1.15, linestyle="--" if dashed else "-", zorder=1)
        if both:
            ax.add_patch(FancyArrowPatch(points[0],points[1],arrowstyle="<-",
                                        mutation_scale=13,linewidth=1.15,color=EDGE,zorder=2))
            style="->"
    ax.add_patch(FancyArrowPatch(points[-2], points[-1], arrowstyle=style,
                                mutation_scale=13, linewidth=1.15, color=EDGE,
                                linestyle="--" if dashed else "-", zorder=2))
    if label:
        text(ax, *at, label, size=11.5, zorder=5,
             bbox={"facecolor":"white", "edgecolor":"none", "pad":1.4})


def save(fig, stem):
    for ext in ("png", "svg"):
        fig.savefig(ASSETS/f"{stem}.{ext}", dpi=300, facecolor="white")
    plt.close(fig)
    print(stem)


def entity(ax, x, y, w, h, name, fields, reference=False):
    ax.add_patch(Rectangle((x-w/2,y-h/2),w,h,facecolor="white",edgecolor=EDGE,lw=1.15,zorder=3))
    ax.add_patch(Rectangle((x-w/2,y+h/2-.65),w,.65,facecolor="#eef2f6",edgecolor=EDGE,lw=1.15,zorder=3))
    text(ax,x,y+h/2-.325,name,size=13,bold=True,zorder=4)
    gap=(h-.85)/len(fields)
    for i, field in enumerate(fields):
        ax.text(x-w/2+.18,y+h/2-.80-i*gap,field,fontsize=12,color=INK,va="top",zorder=4)
    return (x,y,w,h)


def port(node, side, offset=0):
    x,y,w,h=node
    return {"l":(x-w/2,y+offset),"r":(x+w/2,y+offset),
            "t":(x+offset,y+h/2),"b":(x+offset,y-h/2)}[side]


def relation(ax, points, a="1", b="0..*", offsets=None):
    ax.plot([p[0] for p in points],[p[1] for p in points],color=EDGE,lw=1.05,zorder=1)
    def placement(p,q):
        dx,dy=q[0]-p[0],q[1]-p[1]
        length=math.hypot(dx,dy)
        dx,dy=dx/length,dy/length
        return p[0]+.28*dx-.22*dy,p[1]+.28*dy+.22*dx
    pa,pb=(placement(points[0],points[1]),placement(points[-1],points[-2]))
    if offsets:
        pa,pb=offsets
    for value,where in ((a,pa),(b,pb)):
        text(ax,*where,value,size=10.5,zorder=5,
             bbox={"facecolor":"white","edgecolor":"none","pad":.5})


def legend(ax,x,y):
    text(ax,x,y,"PK: khóa chính • FK: khóa ngoại • UQ: duy nhất • ?: có thể NULL",size=11)
    text(ax,x,y-.48,"1: một • 0..1: không hoặc một • 0..*: không hoặc nhiều • †: lược đường nối FK",size=10.7)


# Figure 2.6: the arrows are the main runtime interactions, not a layer-dependency graph.
fig,ax=canvas(18,15,(11.5,9.5))
panel(ax,9,13.65,16.3,2.1,"TRÌNH DUYỆT — REACT / TYPESCRIPT",
      "Routes, pages, features • TanStack Query • Axios • kết nối SignalR",size=14)
ax.add_patch(FancyBboxPatch((.8,3.4),11.8,8.2,boxstyle="round,pad=.02,rounding_size=.13",
                          facecolor="white",edgecolor=BLUE,lw=1.5,zorder=0))
text(ax,7.3,11.20,"ASP.NET CORE — MODULAR MONOLITH",size=13,bold=True)
panel(ax,4.8,9.75,7.0,1.85,"API / CONTROLLERS","HTTP • xác thực, phân quyền • DTO và lỗi")
panel(ax,4.8,7.65,7.0,1.65,"APPLICATION","Use Case và điều phối nghiệp vụ")
panel(ax,3.7,5.15,4.8,1.85,"DOMAIN","Entities • enums • quy tắc")
panel(ax,9.6,5.15,5.0,1.85,"INFRASTRUCTURE","EF Core • lưu tệp • tích hợp")
panel(ax,10.5,8.65,3.0,4.05,"HUBS / WORKERS","SignalR\nThông báo\nSLA quá hạn\nDọn tệp",size=12)
panel(ax,15.35,6.75,4.3,1.85,"POSTGRESQL","Dữ liệu nghiệp vụ chính",size=13)
panel(ax,15.35,4.10,4.3,1.85,"MINIO","Nội dung tệp riêng tư",size=13)
panel(ax,15.35,1.50,4.3,1.85,"DỊCH VỤ TÙY CHỌN","Ollama • BookStack\nWikipedia",size=12,dashed=True)

arrow(ax,[(2.2,12.6),(2.2,10.675)],both=True,label="REST / JSON",at=(3.70,12.0))
arrow(ax,[(15.35,12.6),(15.35,10.9),(12.0,9.7)],both=True,label="SignalR",at=(14.80,11.70))
arrow(ax,[(4.8,8.825),(4.8,8.475)])
arrow(ax,[(3.7,6.825),(3.7,6.075)])
arrow(ax,[(7.7,6.825),(7.7,6.075)])
arrow(ax,[(10.5,6.625),(10.5,6.075)])
arrow(ax,[(12.1,5.70),(13.20,6.75)],both=True)
arrow(ax,[(12.1,4.85),(13.20,4.10)],both=True)
arrow(ax,[(9.6,4.225),(9.6,1.5),(13.20,1.50)],dashed=True)
text(ax,5.1,2.40,"Domain độc lập với lưu trữ.\nInfrastructure triển khai các giao diện truy cập dữ liệu\nvà dịch vụ được Application sử dụng.",size=12)
text(ax,9,.30,"Các mũi tên biểu diễn tương tác chính; khung backend không phải các dịch vụ triển khai riêng.",size=10.5)
save(fig,"hinh-2-6-kien-truc-he-thong")


# Figure 2.7: identity and organization relations; audit/external identity are in the inventory.
fig,ax=canvas(16.4,15.5,(11.5,10.5))
roles=entity(ax,2.8,13,4.4,2.2,"roles",["PK  id","UQ  name"])
grants=entity(ax,8.2,13,4.8,2.2,"role_permissions",["PK,FK  role_id","PK,FK  permission_id"])
permissions=entity(ax,13.6,13,4.4,2.2,"permissions",["PK  id","UQ  code"])
userroles=entity(ax,2.8,8.9,4.4,2.2,"user_roles",["PK,FK  user_id","PK,FK  role_id"])
users=entity(ax,8.2,8.9,4.8,3.0,"users",["PK  id","FK  department_id?","UQ  normalized_email","is_active"])
tokens=entity(ax,13.6,8.9,4.4,3.0,"refresh_tokens",["PK  id","FK  user_id","FK† replaced_by_token_id?","UQ  token_hash"])
teams=entity(ax,2.8,4.1,4.4,3.0,"support_teams",["PK  id","FK  department_id","normalized_name","is_active"])
members=entity(ax,8.2,4.1,4.8,3.0,"support_team_members",["PK,FK  support_team_id","PK,FK  user_id","is_leader","is_active"])
departments=entity(ax,13.6,4.1,4.4,2.6,"departments",["PK  id","UQ  normalized_name","is_active"])

relation(ax,[port(roles,"r"),port(grants,"l")])
relation(ax,[port(permissions,"l"),port(grants,"r")])
relation(ax,[port(roles,"b"),port(userroles,"t")])
relation(ax,[port(users,"l"),port(userroles,"r")])
relation(ax,[port(users,"r"),port(tokens,"l")])
relation(ax,[port(users,"b",-.75),port(members,"t",-.75)])
relation(ax,[port(teams,"r"),port(members,"l")])
relation(ax,[port(departments,"t"),(13.6,6.45),(9.10,6.45),port(users,"b",.90)],a="0..1")
relation(ax,[port(departments,"b"),(13.6,1.8),(2.8,1.8),port(teams,"b")])
legend(ax,8.2,.88)
save(fig,"hinh-2-7-erd-tai-khoan-to-chuc")


# Figure 2.8: Ticket, SLA, file and notification tables; selected FK connectors.
fig,ax=canvas(16.4,19.1,(11.5,13.0))
categories=entity(ax,2.8,16.4,4.4,2.8,"ticket_categories",["PK  id","FK† parent_id?","normalized_name"])
comments=entity(ax,13.6,16.4,4.4,3.1,"ticket_comments",["PK  id","FK  ticket_id","FK† author_id","is_internal"])
tickets=entity(ax,8.2,12.6,4.8,5.8,"tickets",[
    "PK  id","UQ  ticket_number","FK† requester_id","FK† created_by_user_id",
    "FK† assigned_agent_id?","FK† assigned_team_id?","FK  category_id","status, priority"])
activities=entity(ax,2.8,11.0,4.4,3.1,"ticket_activities",["PK  id","FK  ticket_id","FK† actor_id?","action"])
files=entity(ax,13.6,11.0,4.4,3.6,"ticket_attachments",[
    "PK  id","FK  ticket_id","FK (comment_id?, ticket_id)","FK† uploaded_by_user_id","bucket, object_key"])
notifications=entity(ax,2.8,6.3,4.4,3.5,"notifications",[
    "PK  id","FK† user_id","FK† ticket_id?","FK  ticket_activity_id?","read_at?, dispatched_at?"])
intents=entity(ax,13.6,6.3,4.4,3.6,"attachment_upload_intents",[
    "PK  id","FK  ticket_id","FK† (comment_id?, ticket_id)","FK† uploaded_by_user_id","expires_at, is_deleting"])
policies=entity(ax,2.8,1.95,4.4,2.65,"sla_policies",["PK  id","priority","is_active"])
slas=entity(ax,8.2,3.20,4.8,3.85,"ticket_slas",[
    "PK,FK  ticket_id","FK  sla_policy_id","first_response_due_at","resolution_due_at","resolved_at?"])

relation(ax,[port(categories,"r"),(5.35,16.4),(5.35,14.6),port(tickets,"l",2.0)])
relation(ax,[port(tickets,"r",2.0),(11.05,14.6),(11.05,16.4),port(comments,"l")])
relation(ax,[port(tickets,"l",-1.6),port(activities,"r")])
relation(ax,[port(tickets,"r",-1.6),port(files,"l")])
relation(ax,[port(comments,"b"),port(files,"t")],a="0..1")
relation(ax,[port(activities,"b"),port(notifications,"t")],a="0..1")
relation(ax,[port(tickets,"r",-2.3),(11.05,10.3),(11.05,6.3),port(intents,"l")])
relation(ax,[port(tickets,"b"),port(slas,"t")],b="0..1")
relation(ax,[port(policies,"r"),(5.40,1.95),(5.40,2.50),port(slas,"l",-.70)])
legend(ax,10.0,.68)
save(fig,"hinh-2-8-erd-ticket-sla-thong-bao")


# Figure 2.9: one community table stores both kinds and separate public snapshots.
fig,ax=canvas(16.4,15.6,(11.5,10.3))
users=entity(ax,3.0,13.25,4.5,1.9,"users (tham chiếu)",["PK  id"])
tickets=entity(ax,13.4,13.25,4.5,1.9,"tickets (tham chiếu)",["PK  id"])
entries=entity(ax,8.2,8.0,6.3,5.45,"community_entries",[
    "PK  id","FK  created_by_id","FK  source_ticket_id?","kind; classification",
    "title; content; guide? (JSONB)","public_*; public_guide? (JSONB)","is_published; public_revision"])
updates=entity(ax,3.0,2.85,4.5,3.0,"incident_updates",[
    "PK  id","FK  entry_id","revision; status","message"])
affected=entity(ax,8.2,2.85,4.8,3.0,"incident_affected_users",[
    "PK,FK  entry_id","PK,FK† user_id","created_at"])
feedback=entity(ax,13.4,2.85,4.5,3.0,"knowledge_feedback",[
    "PK,FK  entry_id","PK,FK† user_id","helpful; solved"])

relation(ax,[port(users,"b"),(3,11.40),(6.60,11.40),port(entries,"t",-1.60)])
relation(ax,[port(tickets,"b"),(13.4,11.40),(9.80,11.40),port(entries,"t",1.60)],a="0..1")
relation(ax,[port(entries,"l",-1.65),(3.0,6.35),port(updates,"t")])
relation(ax,[port(entries,"b"),port(affected,"t")])
relation(ax,[port(entries,"r",-1.65),(13.4,6.35),port(feedback,"t")])
legend(ax,8.2,.83)
save(fig,"hinh-2-9-erd-tri-thuc-su-co")
