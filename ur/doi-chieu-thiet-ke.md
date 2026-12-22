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
