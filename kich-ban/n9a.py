# N9-A: khach huy ve dung luc tai xe thu tien. Cach chay: python n9a.py [so luot, mac dinh 60]
import sys, random; sys.path.insert(0, "../chung")
from n9 import *
N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
L = Log(f"n9a-{now():%H%M%S}.log", f"N9-A - Khách hủy vé đồng thời với tài xế thu tiền, {N} lượt")
a, c, d = login("admin@vivuviet.vn"), login("customer1@vivuviet.vn"), login("driver1@vivuviet.vn")
drv = [x[0] for x in drivers() if x[1] == "driver1@vivuviet.vn"][0]
veh = [v for v in vehicles() if v[3] == "16"][0][0]
base = datetime.datetime(2028, 1, 1, tzinfo=UTC) + datetime.timedelta(days=random.randint(0, 3000))


def newtrip():
    global base
    base += datetime.timedelta(days=1)
    x = trip(a, base, base + datetime.timedelta(hours=4), veh, drv)
    ok(call("POST", f"/me/driver-trips/{x}/accept", {}, d))
    return x


def one(t):
    b = book(c, t, seats(t)[:1])
    return b, db(f"select id from tickets where booking_id='{b}'")


def collect(t, k): return call("POST", f"/me/driver-trips/{t}/passengers/{k}/collect-payment", {"collectedAmount": 100000}, d)
def cancel(b): return call("POST", f"/me/bookings/{b}/cancel", {"reason": "RV3 đổi lịch"}, c)
def ticket(k): return db(f"select k.status,b.status,(select count(*) from ticket_collections x where x.ticket_id=k.id),b.booking_code from tickets k join bookings b on b.id=k.booking_id where k.id='{k}'").split(" | ")


t = newtrip()
L("Chuyến SCHEDULED:", db(f"select trip_code,status from trips where id='{t}'"))
L("\n== ĐỐI CHỨNG: gửi lần lượt, 3 lượt mỗi chiều")
for i in range(3):
    b, k = one(t); r1 = collect(t, k); r2 = cancel(b); s = ticket(k)
    L(f"  thu tiền trước -> {r1[0]}, khách hủy sau -> {r2[0]} ({msg(r2)}); vé {s[0]}, khoản thu {s[2]}")
for i in range(3):
    b, k = one(t); r2 = cancel(b); r1 = collect(t, k); s = ticket(k)
    L(f"  khách hủy trước -> {r2[0]}, thu tiền sau -> {r1[0]} ({msg(r1)}); vé {s[0]}, khoản thu {s[2]}")
L(f"\n== ĐỒNG THỜI: {N} lượt, mỗi lượt một vé mới")
stats, bad = {}, []
for i in range(N):
    if len(seats(t)) < 2: t = newtrip()
    b, k = one(t)
    r1, r2 = together(lambda: collect(t, k), lambda: cancel(b))
    s = ticket(k)
    key = f"thu {r1[0]} / hủy {r2[0]} / vé {s[0]} / đơn {s[1]} / khoản thu {s[2]}"
    stats[key] = stats.get(key, 0) + 1
    if s[0] == "CANCELLED" and s[2] == "1": bad.append((s[3], t, k))
for key, v in sorted(stats.items(), key=lambda x: -x[1]): L(f"  {v:3d} lượt: {key}")
L(f"\n=> LỖI (vé đã CANCELLED nhưng tiền đã thu): {len(bad)}/{N} lượt")
L("Ví dụ mã đơn:", ", ".join(x[0] for x in bad[:5]))
if bad:
    L("Một ca lỗi trong DB (mã đơn, trạng thái đơn, lúc hủy, trạng thái vé, tiền thu, lúc thu):")
    L("  ", db(f"select b.booking_code,b.status,b.cancelled_at,k.status,x.collected_amount,x.collected_at from tickets k join bookings b on b.id=k.booking_id join ticket_collections x on x.ticket_id=k.id where k.id='{bad[0][2]}'"))
    s, r = call("GET", f"/me/driver-trips/{bad[0][1]}", None, d); w = r["wsResponse"]
    L("Màn tài xế còn thấy vé này trong danh sách khách:", bad[0][2] in json.dumps(w.get("passengers")), "| số tiền:", {x: v for x, v in w.items() if "evenue" in x or "ollected" in x})
L.end()
