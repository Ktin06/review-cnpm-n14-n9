import re,sys
src=open('n9app.py',encoding='utf-8').read(); exec(src[:src.index('for name,port,d in')])
for name,port,d in (("BẢN GỐC b9b793c",8080,"goc"),("BẢN SỬA d983806",8081,"sua")):
    print("=====",name); a=login(port,"admin@vivuviet.vn"); c=login(port,"customer1@vivuviet.vn"); co=db(d,"select id from bus_companies limit 1"); B=f"/bus-companies/{co}/trips"
    t=db(d,"select t.id from trips t where trip_code like 'RV-HOLD-%' order by created_at desc limit 1"); o,de,day=db(d,f"select r.origin_area_id||' '||r.destination_area_id||' '||(t.departure_at at time zone 'Asia/Ho_Chi_Minh')::date from trips t join routes r on r.id=t.route_id where t.id='{t}'").split()
    pub=lambda:[x["availableSeats"] for x in call(port,"GET",f"/trips?originAreaId={o}&destinationAreaId={de}&departureDate={day}")[1]["wsResponse"] if x["id"]==t][0]
    det=lambda:call(port,"GET",f"/trips/{t}")[1]["wsResponse"]["availableSeats"]
    def adm():
        r=call(port,"GET",B+"?pageSize=100",None,a)[1]["wsResponse"]; r=r if isinstance(r,list) else r["items"]; return [x["availableSeats"] for x in r if x["id"]==t][0]
    sea=lambda:sum(1 for s in call(port,"GET",f"/trips/{t}/seats")[1]["wsResponse"] if s["available"])
    adt=lambda:call(port,"GET",f"{B}/{t}",None,a)[1]["wsResponse"]["trip"]["availableSeats"]
    for nm,f in (("GET /trips (tìm chuyến)",pub),("GET /trips/{id}",det),("Admin GET danh sách chuyến",adm),("Admin GET chi tiết chuyến",adt),("GET /trips/{id}/seats",sea)):
        seats=db(d,f"select id from trip_seats where trip_id='{t}' order by seat_code limit 2").split("\n")
        s,r=call(port,"POST","/me/bookings",{"tripId":t,"contactName":"Khách RV","contactPhone":"0900000099","passengers":[{"seatId":x,"passengerName":"Khách RV","passengerPhone":"0900000099","pickupAddress":"A","dropoffAddress":"B"} for x in seats]},c)
        db(d,f"update bookings set hold_expires_at=now()-interval '1 minute' where trip_id='{t}' and status='HOLDING'")
        st0=db(d,f"select count(*) from bookings where trip_id='{t}' and status='HOLDING'")
        try: v=f()
        except Exception as e: v=repr(e)
        print(f"  giữ 2/9 ghế ({s}), cho quá hạn, gọi đầu tiên {nm}: còn trống = {v} (đúng phải là 9)")
        call(port,"GET",f"/trips/{t}/seats"); db(d,f"update bookings set status='EXPIRED' where trip_id='{t}' and status='HOLDING'"); db(d,f"update tickets set status='EXPIRED' where status='HOLDING' and booking_id in (select id from bookings where trip_id='{t}')")
