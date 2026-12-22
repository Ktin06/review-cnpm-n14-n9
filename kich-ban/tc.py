from lib import *
import datetime
INV="select p.product_code,i.quantity,i.reserved_quantity from inventories i join warehouses w on w.id=i.warehouse_id join products p on p.id=i.product_id where w.warehouse_code='kho-hn-01' and p.product_code in('sp-keyboard-k2') "
def inv(t): print("   TỒN kho-hn-01",t,"=>",db(INV))
def pid(code): return db(f"select id from products where product_code='{code}'")
def wid(code): return db(f"select id from warehouses where warehouse_code='{code}'")
with sync_playwright() as pw:
    b=pw.chromium.launch(channel="chrome",headless=True)
    c=U(b,"coordinator01"); w=U(b,"warehouse01"); K=pid("sp-keyboard-k2"); HN=wid("kho-hn-01"); staff=db("select id from users where username='warehouse01'")
    def mk(code,q,due=None):
        body={"order_code":code,"recipient_name":"Khách Review","recipient_phone":"0900000003","delivery_address":"34 Đường Thử, Hà Nội","items":[{"product_id":K,"quantity":q}]}
        if due: body["expected_delivery_at"]=due
        st,r=c.api("POST","/api/orders",body); assert st==201,(st,r); return r
    def ship(oid,q_del,reason):
        """phân công→soạn→vận đơn→bàn giao→kết quả qua API (bước dựng dữ liệu)"""
        a=db(f"select a.id||','||t.id from allocations a join warehouse_tasks t on t.allocation_id=a.id where a.order_id='{oid}' and a.status='HELD'").split(",")
        for u,act,x in ((c,"assign",{"assignee_id":staff}),(w,"start",{}),(w,"ready",{})):
            r=u.api("PATCH","/api/fulfillment/tasks/"+a[1],{"action":act,**x}); assert r[0]==200,r
        car=db("select id from carriers limit 1"); r=c.api("POST","/api/carrier-demo/shipments",{"allocation_id":a[0],"carrier_id":car,"handover_due_at":"2026-12-28T03:00:00.000Z"},str(uuid.uuid4())); assert r[0]==201,r
        sid=r[1]["id"]; ln=r[1]["lines"][0]
        r=c.api("POST",f"/api/carrier-demo/shipments/{sid}/handover",{"expected_version":r[1]["version"],"evidence":"BB","lines":[{"allocation_item_id":ln["allocation_item_id"],"actual_quantity":ln["quantity"]}]},str(uuid.uuid4())); assert r[0] in(200,201),r
        L={"allocation_item_id":ln["allocation_item_id"],"delivered_quantity":q_del}
        if reason: L["reason"]=reason
        r=c.api("POST",f"/api/reconciliation/shipments/{sid}/results",{"lines":[L]},str(uuid.uuid4())); assert r[0] in(200,201),r
        return r[1]["delivery_attempt_id"],ln["allocation_item_id"]
    def search(code):
        p=c.go("/orders"); p.fill("[aria-label='Tìm kiếm đơn hàng']",code); p.get_by_role("button",name="Tìm kiếm").click(); p.wait_for_timeout(800); return p

    print("== TC-UR-02 không kho đơn lẻ nào đủ"); inv("trước")
    mk("rv2-don-02",18); p=search("rv2-don-02"); p.get_by_role("button",name="Chi tiết").first.click(); p.wait_for_timeout(700); p.get_by_role("button",name="Kiểm tra khả năng đáp ứng").click(); p.wait_for_timeout(1000)
    print("   UI:",[x for x in p.locator("[role=status]").all_inner_texts()],"| nút xác nhận:",p.get_by_role("button",name="Xác nhận và giữ hàng").count()); c.shot("UR-TC02-khong-du-kho"); print("   đơn:",db("select status from orders where order_code='rv2-don-02'")); inv("sau")

    print("== TC-UR-03 CSV có 1 dòng sai → không lưu đơn nào")
    f=Path(__file__).parent/"rv2-loi.csv"; f.write_text("order_code,recipient_name,recipient_phone,delivery_address,product_code,quantity\nrv2-csv-01,Khách A,0900000011,1 Phố A,sp-keyboard-k2,1\nrv2-csv-02,Khách B,0900000012,2 Phố B,sp-khong-co,1\nrv2-csv-03,Khách C,0900000013,3 Phố C,sp-keyboard-k2,0\n",encoding="utf-8")
    p=c.go("/imports"); p.set_input_files("#csv-file-input",str(f)); p.get_by_role("button",name="Nhập đơn nháp từ CSV").click(); p.wait_for_timeout(1500); print("   UI:",p.locator(".form-error").inner_text().replace("\n"," / ")); c.shot("UR-TC03-csv-loi"); print("   số đơn rv2-csv-*:",db("select count(*) from orders where order_code like 'rv2-csv-%'"))

    print("== TC-UR-04 kho báo sai lệch → BLOCKED và trang Thông báo")
    o=mk("rv2-don-04",2); r=c.api("POST",f"/api/orders/{o['id']}/confirm",{"warehouse_id":HN,"expected_version":o["version"]}); 
    if r[0]>=300: print(r); r=c.api("POST",f"/api/orders/{o['id']}/confirm",{"warehouse_id":HN})
    print("   confirm",r[0], "" if r[0]<300 else r[1])
    t=db(f"select t.id from warehouse_tasks t join allocations a on a.id=t.allocation_id where a.order_id='{o['id']}'"); print("   assign",c.api("PATCH","/api/fulfillment/tasks/"+t,{"action":"assign","assignee_id":staff})[0])
    q=w.go("/fulfillment"); q.get_by_role("button",name="Bắt đầu soạn").first.click(); q.wait_for_timeout(800); q.get_by_label("Lý do sai lệch kho-hn-01").first.fill("Kệ chỉ còn 1 bàn phím"); q.get_by_role("button",name="Báo sai lệch").first.click(); q.wait_for_timeout(800); w.shot("UR-TC04-bao-sai-lech"); print("   nhiệm vụ:",db(f"select status from warehouse_tasks where id='{t}'")); inv("sau báo sai lệch")

    print("== TC-UR-05 giao bù: đặt 4, giao 2, hoàn 2, bù 3 (vượt) rồi bù 2")
    o5=mk("rv2-don-05",4); r=c.api("POST",f"/api/orders/{o5['id']}/confirm",{"warehouse_id":HN}); print("   confirm",r[0]); at,ai=ship(o5["id"],2,"Khách hẹn giao phần còn lại sau"); inv("sau giao 2/4")
    r=w.api("POST","/api/reconciliation/returns",{"delivery_attempt_id":at,"lines":[{"allocation_item_id":ai,"eligible_quantity":2}]},str(uuid.uuid4())); print("   nhận hoàn",r[0]); inv("sau hoàn 2")
    oi=db(f"select id from order_items where order_id='{o5['id']}'"); r=c.api("POST",f"/api/reconciliation/orders/{o5['id']}/supplements",{"warehouse_id":HN,"reason":"thử vượt","lines":[{"order_item_id":oi,"quantity":3}]}); print("   bù 3:",r[0],r[1].get("code"))
    p=c.go("/control"); p.fill("#reconciliation-order-id","rv2-don-05"); p.get_by_role("button",name="Tải đối soát").click(); p.wait_for_timeout(900); p.get_by_label("Giao bổ sung sp-keyboard-k2").fill("2"); p.fill("#supplement-reason","Khách nhận nốt 2 cái"); p.get_by_role("button",name="Giữ hàng giao bổ sung").click(); p.wait_for_timeout(1000); print("   UI bù 2:",p.locator(".notice[role=status]").all_inner_texts()); c.shot("UR-TC05-giao-bu"); inv("sau giữ bù 2")
    ship(o5["id"],2,None); r=c.api("GET","/api/reconciliation/orders/"+o5["id"]); print("   kết quả cuối:",r[1]["fulfillment_outcome"],r[1]["items"][0]["delivered_quantity"],"/",r[1]["items"][0]["ordered_quantity"]); inv("cuối")

    print("== LỖI CŨ-1 sửa đơn thiếu lý do (DELTA-MOD-01)")
    o6=mk("rv2-don-06",1); r=c.api("PATCH","/api/orders/"+o6["id"],{"recipient_name":"Đổi tên","expected_version":o6["version"]}); print("   không lý do:",r[0],r[1].get("code"),r[1].get("details")); r=c.api("PATCH","/api/orders/"+o6["id"],{"recipient_name":"Đổi tên","expected_version":o6["version"],"reason":"Khách báo sai tên"}); print("   có lý do:",r[0],db(f"select action,reason from audit_logs where entity_id='{o6['id']}' and action='ORDER_UPDATED'"))
    print("== LỖI CŨ-2 đơn quá hạn đã đóng thiếu vẫn báo quá hạn (ORDER_DELIVERY_OVERDUE)")
    o7=mk("rv2-don-07",2,"2027-01-05T03:00:00.000Z"); c.api("POST",f"/api/orders/{o7['id']}/confirm",{"warehouse_id":HN}); at,ai=ship(o7["id"],1,"Khách chỉ lấy 1")
    print("   dời hạn giao về quá khứ bằng SQL (dựng dữ liệu):",db(f"update orders set expected_delivery_at=now()-interval '1 day' where id='{o7['id']}'")); p=c.p; p.wait_for_timeout(65000)
    print("   trước đóng:",db(f"select rule_code,status from operational_alerts where evidence::text like '%{o7['id']}%' or entity_id='{o7['id']}' order by 1").replace("\n","; "))
    p=c.go("/notifications"); p.wait_for_timeout(1000); print("   THÔNG BÁO UI:",p.locator(".alert-inbox__list article").first.inner_text()[:700]); c.shot("F-UR-thong-bao-json")
    w.api("POST","/api/reconciliation/returns",{"delivery_attempt_id":at,"lines":[{"allocation_item_id":ai,"eligible_quantity":1}]},str(uuid.uuid4())); r=c.api("POST",f"/api/reconciliation/orders/{o7['id']}/close-short",{"reason":"Khách dừng nhận"}); print("   đóng thiếu",r[0]); p.wait_for_timeout(65000)
    print("   sau đóng:",db(f"select rule_code,status,resolution_reason from operational_alerts where evidence::text like '%{o7['id']}%' or entity_id='{o7['id']}' order by 1").replace("\n","; "))
    print("== Lý do kết quả giao trong AuditLog"); print(db("select o.order_code,a.reason is null as reason_null,a.after_state->'lines'->0->>'reason' from audit_logs a join carrier_shipments s on s.id=a.entity_id join allocations al on al.id=s.allocation_id join orders o on o.id=al.order_id where a.action='DELIVERY_RESULT_RECORDED' order by a.created_at"))
    print("== Quyền: kho xem nhật ký đơn",w.api("GET",f"/api/orders/{o7['id']}/audit")[0],"; kho xem cảnh báo",w.api("GET","/api/control/alerts")[0])
    b.close()
