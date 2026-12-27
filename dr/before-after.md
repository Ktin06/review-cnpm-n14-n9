# DR11 – Before / After, Nhóm 9

Cùng một test, chỉ khác mã nguồn. Test chạy trên PostgreSQL 16 thật (Testcontainers).

| | F-DR01 tài xế trùng lịch | F-DR02 giữ chỗ quá hạn |
|---|---|---|
| Nhánh | [`fix/driver-publish-race`](https://github.com/Ktin06/ViVuViet-backend/tree/fix/driver-publish-race) | [`fix/expired-hold-seat-count`](https://github.com/Ktin06/ViVuViet-backend/tree/fix/expired-hold-seat-count) |
| Chỉ có test, chưa sửa | [`888b396`](https://github.com/Ktin06/ViVuViet-backend/commit/888b3965b313c3393b89781289a9226c91472521) | [`1c1a923`](https://github.com/Ktin06/ViVuViet-backend/commit/1c1a923bd52950bf4a5bbaf4552559808a01143f), [`2ae70b6`](https://github.com/Ktin06/ViVuViet-backend/commit/2ae70b6) |
| **Before** | [**Fail**: mong 1 chuyến, được 2](log/DR11-race-before.txt) | [**Fail**: mong 1 ghế trống, được 0](log/DR11-hold-before.txt) · [Fail: chi tiết Admin](log/DR11-hold-chitiet-before.txt) |
| Đã sửa | [`23fdf38`](https://github.com/Ktin06/ViVuViet-backend/commit/23fdf3811dea2adde03f39890954aa7f85f8ec7d) | [`916c9f7`](https://github.com/Ktin06/ViVuViet-backend/commit/916c9f7ca149791083569ca2225c8e613ddefe18), [`d65eb3a`](https://github.com/Ktin06/ViVuViet-backend/commit/d65eb3a292f772e8c4206433c20e21806d5a98c6) |
| **After** | [**Pass**](log/DR11-race-after.txt) | [**Pass**](log/DR11-hold-chitiet-after.txt) |
| Diff | [so sánh](https://github.com/Ktin06/ViVuViet-backend/compare/888b396...23fdf38) | [so sánh](https://github.com/Ktin06/ViVuViet-backend/compare/1c1a923...d65eb3a) |
| Ca đối chứng, phải giữ nguyên | Cùng tài xế khác giờ: vẫn mở bán cả hai. Khác tài xế trùng giờ: vẫn mở bán cả hai | Giữ chỗ còn hạn vẫn chiếm ghế. Vé đã xác nhận vẫn chiếm ghế dù hạn giữ đã qua |

## Đoạn code quyết định

F-DR01, `publishTrip`:

```java
// trước: chỉ khóa chuyến và xe
Vehicle vehicle = vehicleRepository.findByIdAndCompanyIdForUpdate(...);
if (driverAssignmentRepository.hasDriverTimeConflict(dp.getId(), ...)) throw conflict(...);

// sau: khóa thêm tài xế trước khi kiểm tra
driverProfileRepository.lockById(dp.getId());   // SELECT ... FOR UPDATE
```

F-DR02, `countActiveByTripIds`:

```sql
-- trước
where b.trip.id in :tripIds and t.status in ('HOLDING', 'CONFIRMED')
-- sau
where b.trip.id in :tripIds
  and (t.status = 'CONFIRMED' or (t.status = 'HOLDING' and b.holdExpiresAt > :now))
```

## Hồi quy toàn bộ backend

| Bản | Kết quả | Log |
|---|---|---|
| Gốc `b9b793c` | 347/347 Pass | [log](log/regression-goc-b9b793c.txt) |
| Sửa lần đầu `84c714e`, lượt 1 | 352/353, 1 Error | [log](log/regression-84c714e-lan1-1loi-trung-sdt.txt) |
| Sửa lần đầu `84c714e`, lượt 2 | 353/353 Pass | [log](log/regression-84c714e-lan2.txt) |
| **Bản cuối `d983806`** | **354/354 Pass** (347 cũ + 7 mới) | [log](log/regression-sau-sua-d983806.txt) |

Lượt 1 có 1 Error do hai user test sinh trùng số điện thoại `097777727` (`uk_users_phone`). Hàm có sẵn `phone7()` trong [`AbstractPostgresIntegrationTest`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/test/java/com/example/vivuviet/integration/AbstractPostgresIntegrationTest.java) đổi mọi chữ hex a–f thành "7" nên dễ trùng. Lỗi này không liên quan phần sửa; không đổi code, chạy lại thì Pass.

## Chạy lại sản phẩm sau khi sửa

Hai bản cùng chạy từ JAR, mỗi bản một database PostgreSQL 16, gọi qua HTTP.

| Kịch bản | Gốc `b9b793c` | Sửa `d983806` |
|---|---|---|
| Mở bán đồng thời, chung tài xế, khác xe, 20 lượt | 20 lượt trùng | 0 lượt trùng (200 và 409) |
| Mở bán lần lượt, 3 cặp | 200 rồi 409 | 200 rồi 409 |
| Giữ 2/9 ghế đã quá hạn, `GET /trips` | 7 | 9 |
| – Admin, danh sách chuyến | 7 | 9 |
| – Admin, chi tiết chuyến | 7 | 9 |

[Log đồng thời](log/DR11-app-goc-vs-sua.txt) · [Log từng API](log/DR11-hold-tung-api.txt)

## Phạm vi ảnh hưởng của bản sửa

- Mở bán hoặc phân công **cùng một tài xế** sẽ xếp hàng chờ nhau; tài xế khác nhau không bị ảnh hưởng.
- `updateTrip` không cần khóa thêm: chỉ sửa được chuyến nháp, và chuyến nháp vẫn phải qua `publishTrip`.
- Không thêm ràng buộc ở DB. Nếu sau này có luồng ghi phân công bỏ qua hai hàm trên thì lỗi có thể quay lại; hướng chặt hơn là exclusion constraint.
- F-DR02 chỉ sửa cách đếm khi đọc, trạng thái trong DB vẫn được dọn như cũ. Danh sách hành khách ở trang chi tiết Admin vẫn liệt kê vé giữ chỗ quá hạn cho tới khi được dọn.

## Tự chạy lại

```bash
git clone https://github.com/Ktin06/ViVuViet-backend && cd ViVuViet-backend   # cần Docker, JDK 21
git checkout 888b396 && ./mvnw test -Dtest=PostgresDriverPublishRaceTests      # Fail
git checkout 23fdf38 && ./mvnw test -Dtest=PostgresDriverPublishRaceTests      # Pass
git checkout review/n9-l3-fixes && ./mvnw test                                 # hồi quy
```

---

# Cập nhật 27/12/2026: DR 08 và DR 09

| | DR 08 sửa sơ đồ ghế khi đã bán vé | DR 09 đổi tuyến chuyến nháp |
|---|---|---|
| Nhánh | [`fix/seat-layout-sold-trip`](https://github.com/Ktin06/ViVuViet-backend/tree/fix/seat-layout-sold-trip) | backend [`fix/draft-trip-route`](https://github.com/Ktin06/ViVuViet-backend/tree/fix/draft-trip-route), frontend-admin [cùng tên](https://github.com/Ktin06/ViVuViet-frontend-admin/tree/fix/draft-trip-route) |
| Chỉ có test | [`dea1aea`](https://github.com/Ktin06/ViVuViet-backend/commit/dea1aea330c843b15e7d1bfb731abdd81aa100d4) | backend [`c83ca18`](https://github.com/Ktin06/ViVuViet-backend/commit/c83ca18d11be9865359723730868a6981597a42f), frontend [`49fb70e`](https://github.com/Ktin06/ViVuViet-frontend-admin/commit/49fb70e21e1b15ceca59e14521b46a028ab0dd82) |
| **Before** | [**Fail** 4/9](log/DR08-before.txt): mong bị từ chối, nhưng lưu được | [**Fail** 4/7](log/DR09-tuyen-backend-before.txt): trả 200 mà tuyến không đổi · [Fail 1/17](log/DR09-tuyen-frontend-before.txt): gói gửi thiếu `routeId` |
| Đã sửa | [`95dbd51`](https://github.com/Ktin06/ViVuViet-backend/commit/95dbd51b4c55a6e9c823a8f88a8f1cf867e971b4) | backend [`d754c66`](https://github.com/Ktin06/ViVuViet-backend/commit/d754c6610f036a1051cb6841e0cf9302e65be976), frontend [`1f1ca3e`](https://github.com/Ktin06/ViVuViet-frontend-admin/commit/1f1ca3e9f94d3f2db6d687de36c7ba315bcc2295) |
| **After** | [**Pass** 9/9](log/DR08-after.txt) | [**Pass** 7/7](log/DR09-tuyen-backend-after.txt) · [Pass 17/17](log/DR09-tuyen-frontend-after.txt) |
| Trên giao diện bản sửa | Lưu sơ đồ 4 ghế bị từ chối, [bảng vẫn 5/8](anh/SUA-DR08-bang-5-tren-8.png) · [log](log/DR08-giao-dien-ban-sua.txt) | [Sau F5 vẫn là tuyến mới, giá mới](anh/SUA-DR09-sau-F5.png) · [log](log/DR09-giao-dien-ban-sua.txt) |
| Ca đối chứng | Chuyến nháp, hoàn thành, đã hủy, hoặc chuyến của xe khác: vẫn đổi được sơ đồ. Gửi lại sơ đồ y hệt khi đã bán vé: vẫn lưu được | Không gửi tuyến thì tuyến và giá giữ nguyên. Chuyến đã mở bán vẫn 409. Tuyến của nhà xe khác 404, tuyến tạm ngừng 400 |

**DR 08.** Hệ thống chép sơ đồ ghế của xe vào chuyến rồi bán vé theo bản chép. Quy tắc bảo vệ ghế đã bán chỉ chạy khi đổi xe hoặc mở bán; `configureSeats` sửa thẳng bản gốc mà không hỏi xe có đang phục vụ chuyến đã mở bán hay không. Bản sửa trả 409 khi sơ đồ thay đổi và xe đang gắn với chuyến `SCHEDULED` hoặc `IN_PROGRESS`. Chặn cả khi chuyến chưa có vé, vì đặt vé khóa dòng chuyến còn sửa sơ đồ khóa dòng xe, hai bên không chờ nhau. Đánh đổi: muốn đổi sơ đồ thì phải đổi xe cho chuyến hoặc đợi chuyến xong. Chưa xử lý: `updateVehicle` vẫn cho sửa riêng số chỗ, và dữ liệu đã lệch từ trước không tự sửa.

**DR 09.** Ba chỗ cùng thiếu: gói giao diện gửi đi không có `routeId`, `UpdateTripRequest` không có trường nhận, `updateTrip` không đổi tuyến. Giao diện lại tự ghi tuyến vừa chọn lên bảng nên phải F5 mới lộ. Bản sửa bổ sung cả ba. Đổi tuyến mà không gửi giá thì lấy giá của tuyến mới, giống lúc tạo chuyến.

## Hồi quy sau khi gộp cả bốn bản sửa backend

| Bản | Kết quả | Log |
|---|---|---|
| Backend `31b9ae5`, lượt 1 | 369/370, 1 Fail | [log](log/regression-31b9ae5-lan1-1test-do.txt) |
| Backend `31b9ae5`, lượt 2 và 3 | **370/370 Pass** (347 cũ + 23 mới) | [lượt 2](log/regression-31b9ae5-lan2.txt) · [lượt 3](log/regression-31b9ae5-lan3.txt) |
| frontend-admin gốc `868c0a2` → sửa `1f1ca3e` | 590/590 → **592/592 Pass**; typecheck, lint đạt | [gốc](log/regression-frontend-admin-goc.txt) · [sửa](log/regression-frontend-admin.txt) |

Test đỏ ở lượt 1 là `BookingExpiryPolicyIntegrationTests.confirmExactlyAtHoldExpiry_isRejected`, có sẵn của nhóm. Test này đặt hạn giữ chỗ chỉ sớm hơn giờ hiện tại 1 nano giây nên có thể nhạy với đồng hồ máy; đây là suy đoán, chưa chứng minh được. Chạy riêng 6 lần trên bản gốc và 6 lần trên bản sửa đều Pass, và bản sửa không đụng code đặt vé.

---

# Cập nhật 27/12/2026 (tối): DR 06, 07, 10, 11, 12 và tài liệu DR 03, 04, 05

Từ đây cả 12 lỗi DR đều đã có bản sửa. DR 03–05 là lỗi tài liệu nên không có test Fail → Pass.

## Lỗi ở máy chủ

| | DR 06 hủy chuyến trùng lúc xuất bến | DR 07 hủy vé trùng lúc thu tiền | DR 12 tài xế bị khóa vẫn làm việc |
|---|---|---|---|
| Nhánh | [`fix/cancel-depart-race`](https://github.com/Ktin06/ViVuViet-backend/tree/fix/cancel-depart-race) | [`fix/cancel-collect-race`](https://github.com/Ktin06/ViVuViet-backend/tree/fix/cancel-collect-race) | [`fix/suspended-driver-access`](https://github.com/Ktin06/ViVuViet-backend/tree/fix/suspended-driver-access) |
| Chỉ có test | [`56ddf42`](https://github.com/Ktin06/ViVuViet-backend/commit/56ddf423082b5d40192d26e09188550b29f87f6d) | [`73b8f52`](https://github.com/Ktin06/ViVuViet-backend/commit/73b8f52ee29bf7dd5859347c62b9d8210d078450) | [`eea81d2`](https://github.com/Ktin06/ViVuViet-backend/commit/eea81d2b1aecaee167f2546257d44787305a3e58) |
| **Before** | [**Fail** 1/4](log/DR06-before.txt): chuyến đã hủy bị ghi đè thành đang chạy | [**Fail** 2/4](log/DR07-before.txt): đơn đã hủy mà vẫn có tiền thu | [**Fail** 5/8](log/DR12-before.txt): mong 403, được 200 |
| Đã sửa | [`5a875e8`](https://github.com/Ktin06/ViVuViet-backend/commit/5a875e8a300bf6cca19f48d18c08bbb309349f38) | [`6bd9783`](https://github.com/Ktin06/ViVuViet-backend/commit/6bd9783fb0195df8009fd651d81c914793730fb5) | [`11f7ef6`](https://github.com/Ktin06/ViVuViet-backend/commit/11f7ef6a0c615fc16a47551c0d899e2824f891d9) |
| **After** | [**Pass** 4/4](log/DR06-after.txt) | [**Pass** 4/4](log/DR07-after.txt) | [**Pass** 8/8](log/DR12-after.txt) |
| Trên giao diện bản sửa | Không bấm tay; chỉ kiểm bằng test đồng thời | Không bấm tay; chỉ kiểm bằng test đồng thời | [Đăng nhập lại cũng không dùng được](anh/SUA-DR12-dang-nhap-lai.png) · [log](log/DR12-giao-dien-ban-sua.txt) |
| Ca đối chứng | Xuất bến trước thì hủy bị từ chối. Không tranh chấp thì xuất bến rồi hoàn thành bình thường. Tài xế không được phân công nhận 404, không khóa được chuyến | Hủy trước thì thu tiền bị từ chối. Nhà xe vẫn được hủy đơn đã thu. 20 lượt gửi đồng thời: không deadlock, không lượt nào cả hai cùng thành công | Tài xế không bị khóa làm việc bình thường. Mở khóa thì dùng lại được. Phiên của người khác không bị ảnh hưởng |

**DR 06.** Bên hủy khóa dòng chuyến, bên xuất bến thì không, nên xuất bến ghi đè lên chuyến vừa hủy. Bản sửa khóa chuyến trước khi đọc phân công và xét trạng thái; đọc trước rồi mới khóa thì Hibernate vẫn dùng bản cũ.

**DR 07.** Bên hủy khóa đơn, bên thu tiền khóa vé, nên không ai chờ ai. Bản sửa cho bên hủy khóa các vé của đơn, theo thứ tự id, trước khi đọc khoản thu.

**DR 12.** Có hai chỗ hở: khóa tài xế không thu hồi phiên đăng nhập, và truy vấn `findActiveByUserId` không xét trạng thái hồ sơ. Sửa một chỗ thì chưa đủ, vì tài xế đăng nhập lại là dùng tiếp được. Đánh đổi: tài xế vẫn đăng nhập được nhưng mọi chức năng tài xế trả 403, và nếu bị khóa khi đang chạy thì không tự kết thúc chuyến được, nhà xe phải mở khóa.

## Lỗi ở giao diện Admin

| | DR 10 tài xế từ chối, xe cũng biến mất | DR 11 đổi giờ và xe cùng lúc |
|---|---|---|
| Nhánh | frontend-admin [`fix/rejected-driver-vehicle`](https://github.com/Ktin06/ViVuViet-frontend-admin/tree/fix/rejected-driver-vehicle) | backend [`fix/draft-trip-time-and-assignment`](https://github.com/Ktin06/ViVuViet-backend/tree/fix/draft-trip-time-and-assignment), frontend-admin [cùng tên](https://github.com/Ktin06/ViVuViet-frontend-admin/tree/fix/draft-trip-time-and-assignment) |
| Chỉ có test | bảng [`6525881`](https://github.com/Ktin06/ViVuViet-frontend-admin/commit/6525881dd38aabe96329d2fe29bda5d2da6cce7d), chi tiết [`80b75e3`](https://github.com/Ktin06/ViVuViet-frontend-admin/commit/80b75e3d57f3d3f2b7be34de9cbd8426bbf9268b) | backend [`6fd2504`](https://github.com/Ktin06/ViVuViet-backend/commit/6fd2504a678421a7d3c77ab54f8f4502c977dbae), frontend [`73b2d22`](https://github.com/Ktin06/ViVuViet-frontend-admin/commit/73b2d22309fe548fc85f4c2c127e9028ecc380d6) |
| **Before** | [**Fail** 2/34](log/DR10-bang-before.txt): bảng mất xe, form coi xe là rảnh · [Fail 1/3](log/DR10-chitiet-before.txt): ngăn chi tiết mất xe | [**Fail** 4/7](log/DR11-gioxe-backend-before.txt): đổi giờ kèm xe rảnh bị 409 · [Fail 2/3](log/DR11-gioxe-frontend-before.txt): lưu báo lỗi |
| Đã sửa | [`7f8b8e3`](https://github.com/Ktin06/ViVuViet-frontend-admin/commit/7f8b8e3dc51fabb33e1ae6499617406186763c18), [`df07800`](https://github.com/Ktin06/ViVuViet-frontend-admin/commit/df07800f45c6955d411cf54dfb0a2da439a9e2ae) | backend [`17d7b11`](https://github.com/Ktin06/ViVuViet-backend/commit/17d7b1140d6b055c5a1cfb85a57d246ce3fc2e38), frontend [`c3fe943`](https://github.com/Ktin06/ViVuViet-frontend-admin/commit/c3fe943509f48c6e8e76f24e976cd9dc161671c0) |
| **After** | [**Pass** 37/37](log/DR10-after.txt) | [**Pass** 7/7](log/DR11-gioxe-backend-after.txt) · [Pass 3/3](log/DR11-gioxe-frontend-after.txt) |
| Trên giao diện bản sửa | [Bảng vẫn hiện xe](anh/SUA-DR10-bang-van-hien-xe.png) · [chi tiết](anh/SUA-DR10-chi-tiet.png) · [form ghi trùng lịch](anh/SUA-DR10-form-ghi-trung-lich.png) · [log](log/DR10-giao-dien-ban-sua.txt) | [Lưu được trong một lần](anh/SUA-DR11-luu-duoc.png) · [log](log/DR11-gioxe-giao-dien-ban-sua.txt) |
| Ca đối chứng | Tài xế chưa từ chối thì vẫn hiện đủ xe và tài xế | Chỉ đổi giờ mà trùng lịch xe hiện tại thì vẫn 409. Xe mới bận thì 409 và không lưu gì. Xe của nhà xe khác thì 404 |

**DR 10.** Máy chủ coi phân công xe và phân công tài xế là hai việc riêng, giao diện gộp làm một. Bản sửa tách hai phần. Lần sửa đầu còn sót ngăn chi tiết; bấm lại trên giao diện mới thấy và sửa tiếp.

**DR 11.** Giao diện gửi hai yêu cầu: sửa giờ trước, gán xe sau; ở yêu cầu đầu, giờ mới bị so với xe cũ. Bản sửa cho máy chủ nhận giờ, xe, tài xế trong một yêu cầu, kiểm và lưu cùng transaction. Trong 4 ca Fail ở backend có 2 ca báo trùng nhầm; 2 ca còn lại Fail vì bản gốc bỏ qua trường xe mới gửi lên nên không từ chối được. Chuyến đã mở bán vẫn dùng API phân công cũ. Lưu ý: phải cập nhật máy chủ trước giao diện, vì máy chủ cũ bỏ qua xe và tài xế gửi kèm.

## Lỗi tài liệu

| Lỗi | Bản sửa | Nội dung |
|---|---|---|
| DR 03 | [`dad83fd`](https://github.com/Ktin06/ViVuViet-backend/commit/dad83fded557c21c948aabfbe29cf78b38f75cf7) | `ARCHITECTURE.md` ghi đúng: Observer chạy đồng bộ, cùng transaction. Không thêm `@Async`, vì như vậy có thể mất dòng lịch sử |
| DR 04 | [bản sửa dạng diff](log/DR04-sua-tai-lieu.diff), [`03c2de2`](https://github.com/Ktin06/ViVuViet-backend/commit/03c2de2fbbb0ed957efcbdae55f5458dd159e33f) | Thay tên file và API không tồn tại trong `sprint-backlog.md` bằng đường dẫn thật. Kho `frontend-user` chưa có fork nên phần này để ở dạng diff |
| DR 05 | [`9e76796`](https://github.com/Ktin06/ViVuViet-backend/commit/9e767965bc1082ef71d95af6f1c39090762c907e) | SD-03 thêm bước khóa và luồng mở bán |

## Hồi quy sau khi gộp

| Bản | Kết quả | Log |
|---|---|---|
| Backend `f6b72a3` | 392/393, 1 Error | [log](log/regression-f6b72a3-1loi-trung-sdt.txt) |
| **Backend `32496ec`**, 2 lượt | **393/393 Pass** (347 cũ + 46 mới) | [lượt 1](log/regression-32496ec-lan1.txt) · [lượt 2](log/regression-32496ec-lan2.txt) |
| **frontend-admin `73a0e2b`** | **601/601 Pass** (590 cũ + 11 mới); typecheck, lint, build đạt | [log](log/regression-frontend-admin-73a0e2b.txt) |

Error ở `f6b72a3` lại do `phone7()` sinh trùng số điện thoại, như đã ghi ở trên. Các test của bản sửa chuyển sang số đếm nên không trùng nữa; hàm có sẵn của nhóm giữ nguyên. Không sửa test cũ nào.
