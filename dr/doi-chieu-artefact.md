# DR02–DR09 – Đối chiếu artefact, Nhóm 9

Backend `b9b793c`, frontend-user `f556f7e`.

## DR02 – Backlog và Sprint

Tài liệu [`sprint-backlog.md`](https://github.com/ViVuViet/ViVuViet-frontend-user/blob/f556f7e0b8a003c30d3afb0a25b1a2d92fbb8ef1/docs/sprint-backlog.md), `c3b7c08`, 21/12/2026 23:48.

| Task "Hoàn thành" | PBI | Sản phẩm thật | Kết luận |
|---|---|---|---|
| [2.1.2](https://github.com/ViVuViet/ViVuViet-frontend-user/blob/f556f7e0b8a003c30d3afb0a25b1a2d92fbb8ef1/docs/sprint-backlog.md#L180) API tạo/hủy vé (5 SP) | 2.7, 2.9, 2.11–2.13 | [`CustomerBookingController`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/controller/customer/CustomerBookingController.java), [`BookingServiceImpl`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/service/booking/BookingServiceImpl.java) | Có thật. Tài liệu ghi `Controller/Trip/BookingController.java`, sai vị trí |
| [2.2.2](https://github.com/ViVuViet/ViVuViet-frontend-user/blob/f556f7e0b8a003c30d3afb0a25b1a2d92fbb8ef1/docs/sprint-backlog.md#L185) API xe, tài xế, phân công (6 SP) | 4.8, 4.16, 4.18 | [`CompanyTripController` L90](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/controller/company/CompanyTripController.java#L90), `CompanyVehicleController`, `CompanyDriverController` | Có thật, nhưng chống trùng lịch chưa đúng khi đồng thời (F-DR01) |
| [3.1.1](https://github.com/ViVuViet/ViVuViet-frontend-user/blob/f556f7e0b8a003c30d3afb0a25b1a2d92fbb8ef1/docs/sprint-backlog.md#L225) API thống kê (6 SP) | 4.2–4.4, 4.19 | [`DashboardController`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/controller/company/DashboardController.java), [`RevenueController`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/controller/company/RevenueController.java) | Có thật. `RevenueAnalyticsService` trong tài liệu không tồn tại |

- [Sprint 3](https://github.com/ViVuViet/ViVuViet-frontend-user/blob/f556f7e0b8a003c30d3afb0a25b1a2d92fbb8ef1/docs/sprint-backlog.md#L238): khai 40 SP, các WBS liệt kê cộng được 32. Tài liệu có tự ghi chú là chưa gán WBS 3.2.
- Story Point chia đều 14,75 cho cả 8 người, không phản ánh khối lượng thật nên không dùng để đánh giá đóng góp.

## DR03 – Truy vết

| | US-44 Phân xe và tài xế | US-59 Giữ ghế 5 phút |
|---|---|---|
| Yêu cầu | [AC-44.3](https://github.com/ViVuViet/ViVuViet-frontend-user/blob/f556f7e0b8a003c30d3afb0a25b1a2d92fbb8ef1/docs/user-stories/user-stories.md#L750), [AC-14.1.2](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/REQUIREMENTS_TRACEABILITY.md#L210), [BR-23](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/REQUIREMENTS_TRACEABILITY.md#L68) | [AC-59.1…59.3](https://github.com/ViVuViet/ViVuViet-frontend-user/blob/f556f7e0b8a003c30d3afb0a25b1a2d92fbb8ef1/docs/user-stories/user-stories.md#L831-L833) |
| UML | [SD-03](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/diagrams/sequence-diagram.md#L78) | [SD-02](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/diagrams/sequence-diagram.md#L36) |
| Code | [`assignTrip` L422](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/service/trip/impl/TripServiceImpl.java#L422), [`publishTrip` L507](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/service/trip/impl/TripServiceImpl.java#L507) | [`BookingServiceImpl` L126](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/service/booking/BookingServiceImpl.java#L126), [L484](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/service/booking/BookingServiceImpl.java#L484) |
| DB | [`trip_driver_assignments`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/resources/db/migration/V5__init_trip_operation_module.sql#L69-L90) | [`bookings.hold_expires_at`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/resources/db/migration/V6__init_booking_ticket_module.sql#L24) |
| Test | [`TripAssignmentOverlap…`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/test/java/com/example/vivuviet/integration/TripAssignmentOverlapIntegrationTests.java), [`TripPublishConflict…`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/test/java/com/example/vivuviet/integration/TripPublishConflictIntegrationTests.java) | [`BookingHoldConfirm…`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/test/java/com/example/vivuviet/integration/BookingHoldConfirmIntegrationTests.java), [`BookingExpiryPolicy…`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/test/java/com/example/vivuviet/integration/BookingExpiryPolicyIntegrationTests.java) |
| Đứt gãy | SD-03 không có bước mở bán; test không có ca chung tài xế khác xe → **F-DR01**. [Ghi chú US-44](https://github.com/ViVuViet/ViVuViet-frontend-user/blob/f556f7e0b8a003c30d3afb0a25b1a2d92fbb8ef1/docs/user-stories/user-stories.md#L395) ghi `/api/v1/…/assignments`, code là `/…/assignment` | Không có test đếm ghế ở danh sách khi giữ chỗ quá hạn → **F-DR02** |

## DR04 – UML và ERD

| Sơ đồ | Kết quả |
|---|---|
| [SD-02 Giữ chỗ](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/diagrams/sequence-diagram.md#L36) | Khớp code: khóa, dọn chỗ quá hạn, kiểm ghế, tính giá bằng Strategy |
| [SD-03 Phân công](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/diagrams/sequence-diagram.md#L78) | Khớp `assignTrip`. Thiếu `publish` và các bước khóa → **F-DR05** |
| [Class Diagram](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/diagrams/class-diagram.md) | Cụm Strategy và Observer khớp tên lớp trong code |

| Bảng ([ERD](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/DATABASE.md#L207-L295)) | Khớp với migration | Khác biệt |
|---|---|---|
| [`trip_driver_assignments`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/resources/db/migration/V5__init_trip_operation_module.sql#L69-L90) | PK, FK `trips` và `driver_profiles`, unique một tài xế chính cho mỗi chuyến | ERD lược `created_at`, `updated_at`. Unique index chỉ chặn 2 tài xế trên **một chuyến**, không chặn 1 tài xế trên **2 chuyến chồng giờ** |
| [`bookings`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/resources/db/migration/V6__init_booking_ticket_module.sql#L15-L34) 1–n [`tickets`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/resources/db/migration/V6__init_booking_ticket_module.sql#L41-L70) | PK, FK, CHECK trạng thái, unique `uk_tickets_active_seat` chống trùng ghế | ERD lược `created_at`, `updated_at`. Không ảnh hưởng |

## DR05 – Kiến trúc và mã nguồn

| [Tài liệu kiến trúc](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/ARCHITECTURE.md#L41-L62) | Kiểm trong code | Khớp |
|---|---|---|
| Controller → Service → Repository | 0 controller import repository; service không gọi ngược controller | Có |
| 17 controller, 72 endpoint, 22 repository | Đếm được 17, 72, 22 | Có |
| Controller chỉ dùng DTO | 1 controller import entity `UserAccount` (lấy người đăng nhập) | Gần đúng |
| Ghi lịch sử "bất đồng bộ/tách rời" | `@EventListener` chạy đồng bộ, không có `@Async` | **Không** → F-DR03 |
| `TripServiceImpl` khoảng 915 dòng | 915 dòng, gom tìm kiếm, phân công, mở bán, hủy, đếm ghế | Đúng, nhóm đã ghi là nợ kỹ thuật (F-20) |

Hệ quả thấy được: việc đếm ghế được viết ở hai chỗ khác nhau trong `TripServiceImpl` và repository, nên khi sửa F-DR02 dễ sót một chỗ.

## DR06 – Design Pattern

**Strategy, lọc trạng thái đơn.** `BookingServiceImpl` ([L308](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/service/booking/BookingServiceImpl.java#L308), [L632](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/service/booking/BookingServiceImpl.java#L632)) → [`BookingViewFilterRegistry`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/strategy/booking/BookingViewFilterRegistry.java) chọn 1 trong 7 lớp [`BookingViewFilterStrategies`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/strategy/booking/BookingViewFilterStrategies.java). Mỗi lớp tự dựng điều kiện truy vấn và điều kiện nhận diện; thêm trạng thái mới chủ yếu là thêm lớp. Áp dụng hợp lý.

**Strategy, giá vé.** `BookingServiceImpl` [L166](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/service/booking/BookingServiceImpl.java#L166) gọi `FarePricingStrategy.calculateSeatFare`. Sau khi gỡ `HolidaySurchargeFareStrategy`, chỉ còn [`TripFarePricingStrategy`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/strategy/pricing/TripFarePricingStrategy.java). Đúng khuôn mẫu nhưng chưa có thuật toán thứ hai để thay thế.

**Observer.** `publishTrip` ([L555](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/service/trip/impl/TripServiceImpl.java#L555)) phát `TripStateChangedEvent` → [`TripHistoryEventListener`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/event/TripHistoryEventListener.java#L22) ghi `trip_history_events`. Có 8 nơi phát sự kiện: 4 ở `TripServiceImpl`, 4 ở `DriverServiceImpl`. Bên phát không biết bên nghe. Chạy đồng bộ, cùng transaction (F-DR03).

## DR07 – Kiểm chứng kiểm thử

Chạy lại toàn bộ trên `b9b793c`: 347/347 Pass, khớp [báo cáo nhóm](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/REVIEW_RESPONSE_V4.md#L6). [Log](log/regression-goc-b9b793c.txt).

| Lớp test | Số ca | Yêu cầu | Đánh giá |
|---|---|---|---|
| [`TripAssignmentOverlapIntegrationTests`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/test/java/com/example/vivuviet/integration/TripAssignmentOverlapIntegrationTests.java) | 9 Pass | AC-14.1.2 | Đúng yêu cầu, nhưng chạy tuần tự |
| [`TripPublishConflictIntegrationTests`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/test/java/com/example/vivuviet/integration/TripPublishConflictIntegrationTests.java#L29) | 1 Pass | TC-14.1.3 | **Thiếu:** hai chuyến chung cả xe lẫn tài xế, chạy trên H2. Không kiểm được "hoặc tài xế" như TC mô tả |
| [`BookingHoldConfirmIntegrationTests`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/test/java/com/example/vivuviet/integration/BookingHoldConfirmIntegrationTests.java) | 11 Pass | AC-06.2.2, AC-07.1.2 | Đủ cho giữ và xác nhận |
| [`TripDepartureRulesIntegrationTests`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/test/java/com/example/vivuviet/integration/TripDepartureRulesIntegrationTests.java) | 5 Pass | AC-10.1.3 | Có biên 60 phút |
| [`PostgresConcurrencyIntegrationTest`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/test/java/com/example/vivuviet/integration/PostgresConcurrencyIntegrationTest.java) | 1 Pass | AC-06.1.2 | Tốt: PostgreSQL thật, nhiều luồng đặt cùng ghế |
| [`PaymentCollectionConcurrencyTests`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/test/java/com/example/vivuviet/integration/PaymentCollectionConcurrencyTests.java) | 4 Pass | BR-17 | Tốt: PostgreSQL thật |

## DR08 – Code Review

GitHub backend không có Pull Request (tên merge nhắc "pull request #15–24" nhưng tab PR trống), nên review merge commit.

**[`3165fe4`](https://github.com/ViVuViet/ViVuViet-backend/commit/3165fe4aec398361b63300bda992ba994a162ec6), nhánh `v4/huy-test-trip`** (21/12/2026, 4 file, +586)
- Mục đích: test hồi quy trùng lịch và xuất bến sớm.
- Tốt: có ca liền giờ không chồng lấn, có ca chuyến đã hủy không chặn chuyến mới.
- Vấn đề: ca đồng thời duy nhất [dùng một xe cho cả hai chuyến](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/test/java/com/example/vivuviet/integration/TripPublishConflictIntegrationTests.java#L34-L45). Khóa xe đủ làm test xanh, dẫn đến kết luận sai là đã chống trùng cho tài xế.

**[`7430661`](https://github.com/ViVuViet/ViVuViet-backend/commit/74306615f157edbf01838f6a5c72568dae492e97), nhánh `v4/duong-fix-payment`** (21/12/2026, 16 file, +439/−55)
- Mục đích: chống thu tiền hai lần, bắt buộc thu đúng giá vé, bỏ chiến lược phụ thu lễ.
- Tốt: khóa dòng vé trước khi kiểm tra rồi mới ghi, có thêm lưới đỡ khi trùng khóa ở DB, có test trên PostgreSQL. Đây đúng là cách F-DR01 cần: khóa **tài nguyên đang tranh chấp**.
- Vấn đề: một merge gộp hai việc không liên quan (thu tiền và giá vé), khó hoàn tác riêng.

## DR09 – Đóng góp thành viên

`git shortlog -sn --no-merges` trên main mới của 4 repo, đối chiếu bảng tự khai V2.

| Thành viên | Backend | Admin | Driver | User | Tổng | Tự khai V2 |
|---|---:|---:|---:|---:|---:|---:|
| Đỗ Lê Hoàng | 7 | 10 | 19 | 33 | 69 | 69 |
| Vũ Hoàng Dương | 57 | 4 | 4 | 3 | 68 | 67 |
| Phạm Quốc Anh | 49 | 12 | 0 | 2 | 63 | 63 |
| Nguyễn Thái Bình | 1 | 32 | 14 | 12 | 59 | 59 |
| Hà Đức Duy | 1 | 8 | 31 | 19 | 59 | 59 |
| Lê Quang Lộc | 44 | 2 | 12 | 0 | 58 | 58 |
| Mạnh Hà Huy | 49 | 3 | 0 | 0 | 52 | 52 |
| Lại Quốc Minh | 15 | 13 | 17 | 6 | 51 | 51 |
| **Tổng** | **223** | **84** | **97** | **75** | **479** | **478** |

- Lệch 1 ở Vũ Hoàng Dương: commit `b9b793c` tên `Vhd` tạo sau khi nhóm chốt bảng. Người review gộp `Vhd` cho Vũ Hoàng Dương theo chữ viết tắt, cần nhóm xác nhận.
- Số commit chỉ là dấu vết, không phải thước đo công sức. Ví dụ [`2b847d8`](https://github.com/ViVuViet/ViVuViet-backend/commit/2b847d8bad29b2176dd22c33fdeb3cf6daef9d24) là một commit sửa "14 QA audit bugs", ngang nhiều commit nhỏ.
