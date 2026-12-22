import json,urllib.request,subprocess,threading,uuid,sys,datetime
def db(d,q): 
    r=subprocess.run(["docker","exec","-i","vivuviet-rv-pg","psql","-U","postgres",d,"-At","-F"," | ","-c",q],capture_output=True,text=True,encoding="utf-8"); return (r.stdout+r.stderr).strip()
def call(port,m,path,body=None,tok=None):
    h={"Content-Type":"application/json"}
    if tok: h["Authorization"]="Bearer "+tok
    rq=urllib.request.Request(f"http://localhost:{port}{path}",method=m,headers=h,data=json.dumps({"wsRequest":body}).encode() if body is not None else None)
    try:
        with urllib.request.urlopen(rq) as r: return r.status,json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e: return e.code,json.loads(e.read() or b"{}")
def login(port,u):
    s,r=call(port,"POST","/auth/login",{"identifier":u,"password":__import__("os").environ["RV_PW_N9"]}); w=r["wsResponse"]
    return w.get("accessToken") or w["tokens"]["accessToken"]
def T(h): return (datetime.datetime(2027,1,10,0,tzinfo=datetime.timezone.utc)+datetime.timedelta(hours=h)).isoformat().replace("+00:00","Z")
for name,port,d in (("BẢN GỐC b9b793c",8080,"goc"),("BẢN SỬA d983806",8081,"sua")):
    print("=====",name); a=login(port,"admin@vivuviet.vn"); co=db(d,"select id from bus_companies limit 1"); rt=db(d,"select id from routes order by code limit 1")
    drv=db(d,"select m.user_id from driver_profiles p join company_members m on m.id=p.membership_id where employee_code='TX-002'"); vs=db(d,"select v.id from vehicles v join seat_layouts l on l.vehicle_id=v.id where v.status='ACTIVE' order by plate_normalized limit 2").split("\n")
    B=f"/bus-companies/{co}/trips"; both=0; N=20; log=[]; OFF=int(sys.argv[1])*24; seq=[]
    for i in range(N+3):
        ids=[]
        for k in (0,1):
            s,r=call(port,"POST",B,{"routeId":rt,"tripCode":f"RV-{i:02d}-{k}-{uuid.uuid4().hex[:4]}","departureAt":T(OFF+i*24+k),"expectedArrivalAt":T(OFF+i*24+4+k),"fareAmount":100000,"driverWage":0},a)
            if s>=300: sys.exit(f"{s} {r}")
            t=r["wsResponse"]["id"]; s,r=call(port,"PUT",f"{B}/{t}/assignment",{"vehicleId":vs[k],"driverId":drv},a)
            if s>=300: sys.exit(f"assign {s} {r}")
            ids.append(t)
        if i>=N:
            seq.append([call(port,"POST",f"{B}/{x}/publish",{},a)[0] for x in ids]); continue
        bar=threading.Barrier(2); out=[None,None]
        def pub(k): bar.wait(); out[k]=call(port,"POST",f"{B}/{ids[k]}/publish",{},a)
        th=[threading.Thread(target=pub,args=(k,)) for k in (0,1)]; [t.start() for t in th]; [t.join() for t in th]
        st=db(d,f"select status from trips where id in ('{ids[0]}','{ids[1]}') order by 1").split("\n"); both+=st.count("SCHEDULED")==2; log.append(str(sorted(o[0] for o in out))+"/"+"+".join(st))
        if i==0: print(" phản hồi mẫu:",[ (o[0],o[1].get("message")) for o in out])
    print(f" cùng tài xế TX-002, 2 xe khác nhau, 2 chuyến chồng giờ, mở bán đồng thời: {both}/{N} lượt CẢ HAI chuyến đều SCHEDULED"); print(" chi tiết (mã HTTP / trạng thái):",log); print(" đối chứng mở bán TUẦN TỰ 3 cặp:",seq)
    # giữ chỗ hết hạn
    c=login(port,"customer1@vivuviet.vn"); s,r=call(port,"POST",B,{"routeId":rt,"tripCode":"RV-HOLD-"+uuid.uuid4().hex[:4],"departureAt":T(OFF+1000),"expectedArrivalAt":T(OFF+1003),"fareAmount":100000,"driverWage":0},a); t=r["wsResponse"]["id"]
    print(" assign/publish:",call(port,"PUT",f"{B}/{t}/assignment",{"vehicleId":vs[0],"driverId":drv},a)[0],call(port,"POST",f"{B}/{t}/publish",{},a)[0])
    seats=db(d,f"select id from trip_seats where trip_id='{t}' order by seat_code limit 2").split("\n")
    body={"tripId":t,"contactName":"Khách RV","contactPhone":"0900000099","passengers":[{"seatId":x,"tripSeatId":x,"passengerName":"Khách RV","passengerPhone":"0900000099","pickupAddress":"A","dropoffAddress":"B"} for x in seats]}
    s,r=call(port,"POST","/me/bookings",body,c); 
    if s>=300: body["passengers"]=[{k:v for k,v in p.items() if k!="tripSeatId"} for p in body["passengers"]]; s,r=call(port,"POST","/me/bookings",body,c)
    print(" giữ 2 ghế:",s,r.get("message") if s>=300 else r["wsResponse"].get("status")); 
    o,de=db(d,f"select r.origin_area_id||' '||r.destination_area_id from routes r where id='{rt}'").split(" ")
    day=T(OFF+1000)[:10]; day=(datetime.datetime.fromisoformat(T(OFF+1000).replace("Z","+00:00"))+datetime.timedelta(hours=7)).date().isoformat()
    def counts():
        q="&".join([f"originAreaId={o}",f"destinationAreaId={de}",f"departureDate={day}","pageSize=50"]); s1,r1=call(port,"GET","/trips?"+q); 
        L=[x for x in (r1["wsResponse"] if isinstance(r1["wsResponse"],list) else r1["wsResponse"]["items"]) if x["id"]==t] if s1==200 else [r1]
        s2,r2=call(port,"GET",f"/trips/{t}/seats"); s3,r3=call(port,"GET",B+"?pageSize=100",None,a); C=[x for x in (r3["wsResponse"] if isinstance(r3["wsResponse"],list) else r3["wsResponse"]["items"]) if x["id"]==t] if s3==200 else [r3]
        f=lambda x: {k:v for k,v in x.items() if "eat" in k} if x else None
        z=r2.get("wsResponse"); z=z if isinstance(z,list) else z.get("seats",z); av=sum(1 for q in z if str(q.get("status",q.get("availability"))).upper() in("AVAILABLE","OPEN","FREE") or q.get("available") is True) if isinstance(z,list) else z
        return "GET /trips:",f(L[0] if L else None),"| admin list:",f(C[0] if C else None),"| /seats còn trống:",av,"/",len(z)
    print("  khi đang giữ :",*counts()); db(d,f"update bookings set hold_expires_at=now()-interval '1 minute' where trip_id='{t}'"); print("  sau khi hết hạn:",*counts())
