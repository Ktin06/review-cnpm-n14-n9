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
