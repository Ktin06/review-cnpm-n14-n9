# UR04 – Test case tự thiết kế, Nhóm 14

Phiên bản `f7e18da`. Dữ liệu tự tạo: đơn `rv2-*`, đối tác `rv-giaonhanh`, tồn đầu kho-hn-01: bàn phím 20, màn hình 10; kho-hcm-01: bàn phím 3. Tồn ghi dạng *thực tế/đang giữ*. Chạy trên trình duyệt Chrome (kịch bản Playwright), đối chiếu số liệu trong PostgreSQL.

| ID | Loại | Dữ liệu và bước | Mong đợi | Thực tế | Kết quả |
|---|---|---|---|---|---|
| TC-UR-01 | Bình thường, đơn 2 mặt hàng | `rv2-don-01`: 5 bàn phím + 2 màn hình. Xác nhận → soạn → bàn giao → khách nhận 3/5 và 2/2 → hoàn 1 tốt 1 hỏng → đóng thiếu | Bàn phím 20/0 → 20/5 → 15/0 → 16/0; đơn đóng thiếu | Đúng từng bước | Pass · [log](log/UR-e2e.txt) |
| TC-UR-02 | Biên: tổng tồn đủ, không kho nào đủ | Đặt 18 bàn phím khi hai kho có 16 và 3 | Không cho xác nhận, đơn vẫn nháp, tồn không đổi | "Chưa có một kho đáp ứng toàn bộ đơn hàng.", DRAFT, 16/0 | Pass · [ảnh](anh/UR-TC02-khong-du-kho.png) |
| TC-UR-03 | Ngoại lệ: CSV có dòng sai | 3 đơn: 1 đúng, 1 sai mã hàng, 1 số lượng 0 ([tệp](../kich-ban/rv2-loi.csv)) | Không lưu đơn nào | 0 đơn được lưu, báo đúng dòng 3 và 4. Mã lỗi hiện thô | Pass · [ảnh](anh/UR-TC03-csv-loi.png) |
| TC-UR-04 | Ngoại lệ: kệ thiếu hàng | Kho nhận nhiệm vụ rồi báo "Kệ chỉ còn 1 bàn phím" | Nhiệm vụ bị chặn, tồn và số giữ không đổi | BLOCKED, 16/2 | Pass · [ảnh](anh/UR-TC04-bao-sai-lech.png) |
| TC-UR-05 | Biên: giao bù | Đặt 4, giao 2, hoàn 2; bù 3 rồi bù 2 | Bù 3 bị chặn, bù 2 được, cuối cùng giao đủ 4/4 | 409 `SUPPLEMENT_EXCEEDS_MISSING`; bù 2 xong → DELIVERED 4/4 | Pass · [ảnh](anh/UR-TC05-giao-bu.png) |
| TC-UR-06 | Ngoại lệ: thiếu lý do hỏng | Hàng tốt 1, hỏng 1, bỏ trống lý do | Từ chối, tồn không đổi, **báo rõ ô cần điền** | Từ chối, tồn 15/0 không đổi, nhưng báo `lines[0].damage_reason không hợp lệ.` | **Fail** (F-UR03) · [ảnh](anh/F-UR03-thieu-ly-do-hong.png) |
| TC-UR-07 | Phân quyền | Nhân viên kho đọc nhật ký đơn và cảnh báo | 403 | 403, 403 | Pass · [log](log/UR-test-cases.txt) |

## Đối chiếu Acceptance Criteria

Nhóm khai cả 8 PBI hoàn thành và TC-001…059 đều PASS.

| AC | Kiểm bằng | Kết quả |
|---|---|---|
| AC-11.2 đơn nháp không giữ tồn | TC-UR-01 | Đạt (20/0) |
| AC-12.2 CSV lỗi thì không lưu | TC-UR-03 | Đạt |
| AC-14.2 xác nhận kèm giữ đủ hàng | TC-UR-01 | Đạt (20/5) |
| AC-15.3 không tự chia đơn qua nhiều kho | TC-UR-02 | Đạt |
| AC-19.2 báo sai lệch → BLOCKED | TC-UR-04 | Đạt |
| AC-21.3 bàn giao mới trừ tồn | TC-UR-01 | Đạt (15/0) |
| AC-22.1 ghi kết quả theo dòng | TC-UR-01 | Số lượng đạt; lý do không vào lịch sử (F-UR01) |
| AC-23.1 phân loại tốt/hỏng có lý do | TC-UR-06 | Chặn đúng, thông báo khó hiểu (F-UR03) |
| AC-23.2 chỉ cộng hàng tốt | TC-UR-01 | Đạt (15 → 16) |
| AC-24.3 không giao bù vượt số thiếu | TC-UR-05 | Đạt |
| AC-25.2 đóng thiếu | TC-UR-01 | Dữ liệu đạt; màn Đơn hàng không thể hiện (F-UR02) |
| AC-10.1 lịch sử tồn có người thực hiện | Xem `/inventory` | Chỉ có UUID (F-UR04) |

## Chỗ bộ test của nhóm chưa phủ

- Bộ test tích hợp có kiểm lý do trong AuditLog của nhận hoàn ([L425–431](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/backend/test/reconciliation.integration.test.cjs#L425-L431)) nhưng không kiểm cho `DELIVERY_RESULT_RECORDED`, nên F-UR01 lọt.
- [TC-059](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/04-test-cases.md#L129) kiểm kết quả đơn sau đóng thiếu nhưng không nêu bước mở lại danh sách Đơn hàng, nên F-UR02 lọt.
