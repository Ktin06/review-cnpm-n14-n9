# UR03 – Đối chiếu thiết kế, Nhóm 14

Thiết kế: nhánh `docs/thiet-ke-sprint-3`, commit `ce68237`, 14/12/2026 20:20. Sản phẩm: `f7e18da`.

| Màn hình | Thiết kế | Thực tế | Nhận xét |
|---|---|---|---|
| Đơn hàng `/orders` | [coordinator01.png](https://github.com/naclnacloh2o-blip/fulfillops/blob/ce68237a181acf42bface48669122c1cc4525921/docs/sprint-3/thiet-ke/giao-dien/coordinator01.png) | [ảnh](anh/F-UR02-orders-sau-dong.png) | Bản mới thêm lọc kết quả và hạn giao, tốt hơn thiết kế. Bảng không có cột kết quả nên đơn đã đóng vẫn hiện "Đã xác nhận" (**F-UR02**). |
| Ghi kết quả giao `/transport` | [giao-7.png](https://github.com/naclnacloh2o-blip/fulfillops/blob/ce68237a181acf42bface48669122c1cc4525921/docs/sprint-3/thiet-ke/giao-dien/giao-7.png) | [ảnh](anh/UR-06-ghi-ket-qua.png) | Bản mới hiện đủ cột, thiết kế cũ còn bị cắt. Khoảng trống lớn bên trái có ngay trong thiết kế. Không tính lỗi. |
| Nhận hàng trả | [hoan-hong.png](https://github.com/naclnacloh2o-blip/fulfillops/blob/ce68237a181acf42bface48669122c1cc4525921/docs/sprint-3/thiet-ke/giao-dien/hoan-hong.png) | [ảnh](anh/F-UR03-thieu-ly-do-hong.png) | Khớp. Thiết kế không vẽ trường hợp thiếu lý do, và app báo lỗi bằng tên trường (**F-UR03**). |
| Đối soát `/control` | [sprint-3-closed-short.png](https://github.com/naclnacloh2o-blip/fulfillops/blob/ce68237a181acf42bface48669122c1cc4525921/docs/sprint-3/thiet-ke/giao-dien/sprint-3-closed-short.png) | [ảnh](anh/UR-09-truoc-dong.png) | Khớp. Nhãn "Lý do kết thúc đơn" nằm cột bên trái, tách khỏi ô nhập; người dùng phải tự nhớ mã đơn vì không có danh sách chờ đối soát. Ghi nhận là bất tiện, không tính lỗi. |

| Sơ đồ | Đối chiếu với app |
|---|---|
| [Activity 03, đối soát và giao thiếu](https://github.com/naclnacloh2o-blip/fulfillops/blob/ce68237a181acf42bface48669122c1cc4525921/docs/sprint-3/thiet-ke/activity/03.png) | Khớp: ghi kết quả → kho kiểm hàng tốt/hỏng, chỉ cộng hàng tốt → chọn giao bù hoặc dừng → kiểm điều kiện → đóng. TC-UR-01 đi nhánh dừng, TC-UR-05 đi nhánh giao bù. |
| [Sequence 04, giao bù hoặc đóng thiếu](https://github.com/naclnacloh2o-blip/fulfillops/blob/ce68237a181acf42bface48669122c1cc4525921/docs/sprint-3/thiet-ke/sequence/04-giao-bu-dong-thieu.png) | Khớp. Bù vượt số thiếu bị từ chối đúng nhánh "chưa đủ điều kiện". |

## Use Case Diagram

Đối chiếu 7 sơ đồ ở [`use-case`](https://github.com/naclnacloh2o-blip/fulfillops/tree/ce68237a181acf42bface48669122c1cc4525921/docs/sprint-3/thiet-ke/use-case) (`ce68237`) với phân quyền `@Authorized` trong các controller backend `f7e18da`.

| Sơ đồ | UC | Tác nhân trong sơ đồ | Quyền trong code | Khớp |
|---|---|---|---|---|
| 01 Tài khoản và đối tác | UC-03, 04 | Quản trị viên | `ADMIN` | Có |
| 01 Tài khoản và đối tác | UC-01, 02 | Cả ba vai trò | Đăng nhập và phiên dùng chung | Có |
| 02 Danh mục và tồn kho | UC-05, 06, 08 | Điều phối viên, nhân viên kho | `COORDINATOR`, `WAREHOUSE_STAFF` | Có |
| 02 Danh mục và tồn kho | UC-07, 09, 10 | Điều phối viên | `COORDINATOR` | Có |
| 03 Tiếp nhận và theo dõi đơn | UC-13 | Điều phối viên, nhân viên kho | `COORDINATOR`, `WAREHOUSE_STAFF` | Có |
| 03 Tiếp nhận và theo dõi đơn | UC-11, 12, 14, 15 | Điều phối viên | `COORDINATOR` | Có |
| 04 Phân bổ và tác vụ kho | UC-16, 17, 18 | Điều phối viên | `COORDINATOR` | Có |
| 04 Phân bổ và tác vụ kho | UC-19 | Nhân viên kho | `WAREHOUSE_STAFF` (chung API với UC-18) | Có |
| 05 Vận đơn và bàn giao | UC-20, 21, 22 | Điều phối viên | `COORDINATOR` | Có |
| 06 Hàng hoàn và giao thiếu | UC-23 | Nhân viên kho | `WAREHOUSE_STAFF` | Có |
| 06 Hàng hoàn và giao thiếu | UC-24, 25 | Điều phối viên | `COORDINATOR` | Có |

- Sơ đồ tổng quan 00 có đủ 25 UC, mã và tác nhân khớp với sơ đồ 01–06.
- UC-026-A (xem cảnh báo) không có trong sơ đồ. Nhóm đã ghi rõ đây là phần mở rộng mô tả riêng, nên không tính lỗi.
