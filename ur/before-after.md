# UR – Before / After, Nhóm 14

Bản sửa cho ba lỗi UR 01, UR 07, UR 11 do người review làm trên fork, không gửi PR hay Issue sang repo của nhóm. Cùng một test, chỉ khác mã nguồn; test gọi API thật trên PostgreSQL 16, Node 24.22.2.

| | UR 01 lý do giao thiếu | UR 07 đơn quá hạn | UR 11 kho đã ngừng |
|---|---|---|---|
| Nhánh | [`fix/ur01-delivery-reason`](https://github.com/Ktin06/fulfillops/tree/fix/ur01-delivery-reason) | [`fix/ur07-overdue-shipment`](https://github.com/Ktin06/fulfillops/tree/fix/ur07-overdue-shipment) | [`fix/ur11-inactive-warehouse-return`](https://github.com/Ktin06/fulfillops/tree/fix/ur11-inactive-warehouse-return) |
| Chỉ có test | [`e0db60b`](https://github.com/Ktin06/fulfillops/commit/e0db60bf2aa0d3fcfef1613c299703a27cbcf97b) | [`018ceb3`](https://github.com/Ktin06/fulfillops/commit/018ceb3596845362840f4c84062e18a309ee2bb9) | [`093f6c1`](https://github.com/Ktin06/fulfillops/commit/093f6c15a865ef4020cf8a826fa7e96fbfdde5fc) |
| **Before** | [**Fail** 3/4](log/UR01-before.txt): lý do trong lịch sử là `null` | [**Fail** 3/5](log/UR07-before.txt): 409 `INVALID_HANDOVER_DEADLINE` | [**Fail** 2/3 API và 1/9 giao diện](log/UR11-before.txt): 409 `WAREHOUSE_INACTIVE` |
| Đã sửa | [`8cbb5aa`](https://github.com/Ktin06/fulfillops/commit/8cbb5aa4d9eb973c3cc5b57eb7be5bbfae754ed0) | [`91f0947`](https://github.com/Ktin06/fulfillops/commit/91f09478d6a7048f82be3fe3cb882e0b1e7db069) | [`e3b6de9`](https://github.com/Ktin06/fulfillops/commit/e3b6de9d470f070bf995520d0bc537cd34ef5a78) |
| **After** | [**Pass** 4/4](log/UR01-after.txt) | [**Pass** 5/5](log/UR07-after.txt) | [**Pass** 3/3 và 9/9](log/UR11-after.txt) |
| Trên giao diện bản sửa | [lịch sử có lý do](anh/SUA-UR01-lich-su-co-ly-do.png) · [log](log/UR01-giao-dien-ban-sua.txt) | [lập được vận đơn bù](anh/SUA-UR07-lap-duoc-van-don-bu.png) · [đối soát đủ 10/10](anh/SUA-UR07-doi-soat-du.png) · [log](log/UR07-giao-dien-ban-sua.txt) | [gán lại được](anh/SUA-UR11-gan-lai-duoc.png) · [đã nhận hoàn](anh/SUA-UR11-da-nhan-hoan.png) · [log](log/UR11-giao-dien-ban-sua.txt) |
| Ca đối chứng | Giao đủ thì không có lý do | Hạn bàn giao ở quá khứ vẫn 409. Đơn còn hạn mà hạn bàn giao muộn hơn hạn giao vẫn 409 | Kho ngừng không còn hàng chờ, hoặc đơn đã đóng thiếu: vẫn 409 ([ảnh](anh/SUA-UR11-doi-chung.png)) |

## Nguyên nhân và cách sửa

**UR 01.** Lý do nhập theo từng dòng hàng và lưu đúng vào `delivery_result_lines.reason`. Lúc ghi nhật ký, code đưa cả mảng `lines` vào `afterState` nhưng không truyền `reason`, nên cột `audit_logs.reason` là NULL. Giao diện lịch sử chỉ đọc cột này. Bản sửa gom lý do của các dòng giao thiếu hoặc thất bại, bỏ trùng, nối bằng "; ", cắt còn 500 ký tự vì cột là `VARCHAR(500)`. Bản đầy đủ vẫn nằm trong `after_state`.

**UR 07.** Có hai phép kiểm: hạn bàn giao phải ở tương lai, và phải trước hạn giao của đơn. Đơn đã quá hạn thì không có thời điểm nào thỏa cả hai, mà hạn giao bị khóa sau khi xác nhận đơn. Bản sửa chỉ so với hạn giao khi hạn đó còn ở tương lai. Đây là **quy tắc do người review bổ sung**: tài liệu `tv8-uc033-034-carrier-handover.md` của nhóm không có ngoại lệ cho đơn quá hạn, nên bản sửa thêm câu ngoại lệ vào tài liệu đó.

**UR 11.** Ba quy tắc ghép lại thành ngõ cụt: chỉ nhân viên thuộc kho gốc nhận được hàng hoàn; chuyển nhân viên đi chỉ xét công việc soạn hàng còn mở; và cấm gán người vào kho đã ngừng. Bản sửa cho gán vào kho đã ngừng khi kho **còn hàng chưa đối soát**, theo BR-06 và AC-23.1, cùng công thức với danh sách hàng chờ nhận hoàn. Ô chọn kho của nhân viên hiện cả kho đã ngừng, có ghi "(Ngừng hoạt động)". Cách này khác hướng nhóm nêu (chặn rút nhân viên cuối cùng): chặn thì không gỡ được đơn đã kẹt.

## Hồi quy

| Bộ test | Gốc `f7e18da` | Sửa `75903d3` |
|---|---|---|
| `test:admin:integration` + `test:release` | 214/214 Pass | 215/215 Pass (thêm 1 test giao diện) |
| Ba file `review-ur*` mới | – | 12/12 Pass |
| `check`, `lint`, `build` | Đạt | Đạt |
| `carrier-shipment` và `warehouse-fulfillment` (nhóm không đưa vào `test:release`) | 0/9, đỏ sẵn | 0/9, vẫn đỏ |

[Log bản gốc](log/regression-goc-f7e18da.txt) · [Log bản sửa](log/regression-sau-sua-75903d3.txt)

Chín test đỏ sẵn đã cũ so với sản phẩm: tạo đơn thiếu `recipient_phone` (nay là bắt buộc) hoặc đăng nhập bằng tài khoản không còn dùng được. Chúng dừng trước khi tới phần liên quan, nên không dùng để chứng minh bản sửa; các quy tắc cũ cần giữ được kiểm bằng ca đối chứng ở trên.

## Chưa giải quyết

- Lịch sử đã ghi trước bản sửa vẫn không có lý do.
- UR 13 (không có nút kích hoạt lại kho, sản phẩm) chưa sửa.

## Tự chạy lại

Cần PostgreSQL có database tên bắt đầu bằng `fulfillops_test`, đặt biến môi trường như `.github/workflows/ci.yml`, build và bật API rồi chạy:

```bash
cd backend && node --test --test-concurrency=1 test/review-ur*.integration.test.cjs
```
