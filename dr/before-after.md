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
