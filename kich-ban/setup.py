from lib import *
with sync_playwright() as pw:
    b=pw.chromium.launch(channel="chrome",headless=True)
    a=U(b,"admin01"); print(a.api("POST","/api/admin/carriers",{"code":"rv-giaonhanh","name":"Giao Nhanh Review"}))
    c=U(b,"coordinator01")
    st,wh=c.api("GET","/api/warehouses?page_size=50"); W={x["warehouse_code"]:x["id"] for x in wh["items"]}
    st,pr=c.api("GET","/api/products?page_size=50"); P={x["product_code"]:x["id"] for x in pr["items"]}
    print(W,P)
    st,sf=c.api("GET","/api/fulfillment/staff"); print(st,sf)
    items=sf if isinstance(sf,list) else sf["items"]
    print(c.api("PATCH","/api/fulfillment/staff/"+items[0]["id"],{"warehouse_id":W["kho-hn-01"]}))
    for w,p,q in [("kho-hn-01","sp-keyboard-k2",20),("kho-hn-01","sp-monitor-24",10),("kho-hcm-01","sp-keyboard-k2",3)]:
        st,cur=c.api("GET",f"/api/warehouses/{W[w]}/inventory?page_size=50"); print(st,str(cur)[:400])
        row=[x for x in cur["items"] if x.get("product_id")==P[p]] or [{}]
        print(c.api("PUT",f"/api/warehouses/{W[w]}/inventory/{P[p]}",{"quantity":q,"reason":"Kiểm kê đầu kỳ cho review","expected_version":row[0].get("version")}))
    b.close()
