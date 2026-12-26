# N9-B: admin huy chuyen dung luc tai xe xuat ben. Cach chay: python n9b.py [so luot, mac dinh 50]
import sys; sys.path.insert(0, "../chung")
from n9 import *
N = int(sys.argv[1]) if len(sys.argv) > 1 else 50
L = Log(f"n9b-{now():%H%M%S}.log", f"N9-B - Admin hủy chuyến đồng thời với tài xế xuất bến, {N} lượt")
a, c, d = login("admin@vivuviet.vn"), login("customer1@vivuviet.vn"), login("driver2@vivuviet.vn")
drv = [x[0] for x in drivers() if x[1] == "driver2@vivuviet.vn"][0]
veh = [v for v in vehicles() if v[3] == "12"][0][0]


def finish():
    """Hoan thanh cac chuyen RV3 con dang chay cua tai xe nay de khong bi trung lich"""
    q = f"""select t.id from trips t join trip_driver_assignments z on z.trip_id=t.id join driver_profiles p on p.id=z.driver_profile_id
        join company_members m on m.id=p.membership_id where m.user_id='{drv}' and t.trip_code like 'RV3-%' and t.status='IN_PROGRESS'"""
    for x in db(q).split("\n"):
        if x: ok(call("PATCH", f"/me/driver-trips/{x}/status", {"status": "COMPLETED"}, d))


def prep():
    finish()
    T = now() + datetime.timedelta(minutes=40)
    t = trip(a, T, T + datetime.timedelta(hours=3), veh, drv, cutoff=T - datetime.timedelta(minutes=10))
    ok(call("POST", f"/me/driver-trips/{t}/accept", {}, d))
    return t, book(c, t, seats(t)[:1])


def go(t): return call("PATCH", f"/me/driver-trips/{t}/status", {"status": "IN_PROGRESS"}, d)
def stop(t): return call("POST", f"{B}/{t}/cancel", {"reason": "RV3 xe hỏng"}, a)
def state(t): return db(f"select t.status,b.status,k.status,t.trip_code from trips t join bookings b on b.trip_id=t.id join tickets k on k.booking_id=b.id where t.id='{t}'").split(" | ")


L("== ĐỐI CHỨNG: gửi lần lượt")
for i in range(2):
    t, b = prep(); r1 = go(t); r2 = stop(t); s = state(t)
    L(f"  xuất bến trước -> {r1[0]}, hủy sau -> {r2[0]} ({msg(r2)}); chuyến {s[0]}, vé {s[2]}")
    t, b = prep(); r2 = stop(t); r1 = go(t); s = state(t)
    L(f"  hủy trước -> {r2[0]}, xuất bến sau -> {r1[0]} ({msg(r1)}); chuyến {s[0]}, vé {s[2]}")
L(f"\n== ĐỒNG THỜI: {N} lượt, mỗi lượt một chuyến mới có 1 vé đã xác nhận")
stats, bad = {}, []
for i in range(N):
    t, b = prep()
    r1, r2 = together(lambda: go(t), lambda: stop(t))
    s = state(t)
    key = f"xuất bến {r1[0]} / hủy {r2[0]} / chuyến {s[0]} / đơn {s[1]} / vé {s[2]}"
    stats[key] = stats.get(key, 0) + 1
    if s[0] == "IN_PROGRESS" and s[2] == "CANCELLED": bad.append((s[3], t))
for key, v in sorted(stats.items(), key=lambda x: -x[1]): L(f"  {v:3d} lượt: {key}")
L(f"\n=> LỖI (chuyến IN_PROGRESS nhưng vé đã CANCELLED): {len(bad)}/{N} lượt")
L("Ví dụ mã chuyến:", ", ".join(x[0] for x in bad[:5]))
if bad:
    t = bad[-1][1]
    L("Một ca lỗi trong DB (mã, trạng thái, bán vé, lúc hủy, lý do hủy, xuất bến thực tế):")
    L("  ", db(f"select trip_code,status,sales_status,cancelled_at,cancellation_reason,actual_departure_at from trips where id='{t}'"))
    L("Lịch sử chuyến:\n  ", db(f"select event_type,occurred_at,description from trip_history_events where trip_id='{t}' order by occurred_at").replace("\n", "\n   "))
finish()
L.end()
