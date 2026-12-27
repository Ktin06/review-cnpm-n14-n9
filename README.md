# Review Record

- **Người review:** GitHub [Ktin06](https://github.com/Ktin06) · **Thời điểm:** 23/12/2026
- **User Reviewer:** Nhóm 14, FulfillOps · **Developer Reviewer:** Nhóm 9, ViVuViet
- **Công cụ hỗ trợ:** Claude Code (AI) hỗ trợ đọc mã, chạy kiểm thử, sửa lỗi và soạn bản ghi này.

**Mở nhanh:** [Bảng UR](#a-user-review--nhóm-14-fulfillops) · [3 lỗi chính UR](#lỗi-ur) · [7 test case UR](ur/test-cases.md) · [Bảng DR](#b-developer-review--nhóm-9-vivuviet) · [Lỗi L3 đã sửa](#f-dr01-l3-đã-sửa--một-tài-xế-được-mở-bán-hai-chuyến-chồng-giờ) · [Before/After DR](dr/before-after.md) · [Before/After UR](ur/before-after.md)

## Phiên bản đã review

| Sản phẩm | Commit chính | Bản cũ đã xem trước đó |
|---|---|---|
| Nhóm 14 `fulfillops` | [`f7e18da`](https://github.com/naclnacloh2o-blip/fulfillops/commit/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc) (22/12/2026 09:03, bản giao nộp) | `d8889fe` (20/12/2026) |
| Nhóm 9 `backend` | [`b9b793c`](https://github.com/ViVuViet/ViVuViet-backend/commit/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad) (21/12/2026 23:58) | `4591bd8` (15/12/2026) |
| Nhóm 9 `frontend-user` / `admin` / `driver` | `f556f7e` / `868c0a2` / `b1c692a` | `ed98e1b` / `1afcbbc` / `0cb0c01` |

---

## Cập nhật 27/12/2026

Từ 24/12 đến 26/12 có thêm 14 lỗi. Căn cứ, cách tái hiện và ảnh hưởng của từng lỗi ghi trong file Review Record (xlsx); bảng dưới chỉ để tra minh chứng. Ở nhóm "trên giao diện", kết quả "n/n lần" do trình duyệt tự động (Playwright) thao tác, mỗi lần một bộ dữ liệu mới. Đã sửa UR 01, UR 07, UR 11 ([Before/After UR](ur/before-after.md)) và toàn bộ lỗi DR ([Before/After DR](dr/before-after.md)) trên fork của người review; UR 08, 09, 10, 12, 13 chưa sửa.

| Dòng trong RR | Lỗi | Cách kiểm chứng | Minh chứng | Phản hồi của nhóm |
|---|---|---|---|---|
| UR 07 | Đơn quá hạn không lập được vận đơn giao bù (**[đã sửa](ur/before-after.md)**) | Giao diện | [ngày mai](ur/anh/N14-A-02-ca2-2-han-ngay-mai.png) · [hôm qua](ur/anh/N14-A-02-ca2-3-han-hom-qua.png) · [log](ur/log/n14a-003219.log) | Đồng ý. Hướng xử lý: không chặn cứng hạn bàn giao phải trước hạn giao đối với lô giao bổ sung hoặc đơn đã quá hạn giao. |
| UR 08 | Nhận hoàn trùng lúc chỉnh tồn gây deadlock | Script gửi đồng thời | [ảnh](ur/anh/N14-C-hai-man-1-dieu-phoi.png) · [log 1](ur/log/n14c-003655.log) · [log 2](ur/log/n14c-003804.log) | Đồng ý, có thể gây deadlock và trả lỗi 500. Hướng xử lý: thống nhất thứ tự khóa warehouses/products (FOR SHARE) → inventories (FOR UPDATE) trên mọi giao dịch tồn kho. |
| UR 09 | Lô bù đã sẵn sàng mà đơn vẫn "Có ngoại lệ" | Giao diện | [lọc Chờ vận chuyển](ur/anh/N14-E-01-loc-READY_FOR_TRANSPORT.png) · [lọc Có ngoại lệ](ur/anh/N14-E-01-loc-EXCEPTION.png) · [log](ur/log/n14e-003219.log) | Không đồng ý, đúng thiết kế thang ưu tiên tiến độ (fulfillment-status.ts, DELTA-MOD-02; DOC-02 Mục 3, dòng 815 và 825). Lô bù mới READY, chưa rời kho, khách chưa nhận hàng nên đơn giữ "Có ngoại lệ" để theo dõi sát. Bàn giao lô bù thì chuyển "Đang vận chuyển"; hết ngoại lệ khi DELIVERED hoặc CLOSED_SHORT. |
| UR 10 | Đổi giá sản phẩm nhưng lịch sử không ghi giá | Giao diện và đọc CSDL | [ảnh](ur/anh/N14-D-1-doi-gia.png) · [log](ur/log/n14d-003655.log) | Đồng ý, lệch BR-05 và NFR-06. Hướng xử lý: bổ sung current_unit_price_vnd và unit_weight_kg vào beforeState/afterState khi tạo hoặc sửa sản phẩm. |
| UR 11 | Ngừng kho rồi chuyển nhân viên: hàng hoàn không ai nhận được (**[đã sửa](ur/before-after.md)**) | Giao diện, 6/6 lần | [chưa gán](ur/anh/N14-KHOHOAN-1-bang-ghi-chua-gan.png) · [không thấy hàng hoàn](ur/anh/N14-KHOHOAN-2-nhan-vien-khong-thay-hang-hoan.png) · [đối soát kẹt](ur/anh/N14-KHOHOAN-4-doi-soat-ket.png) | Đồng ý. Hướng xử lý: chặn rút nhân viên kho hoạt động cuối cùng khi kho còn lô đang vận chuyển hoặc hàng ngoài kho chưa đối soát, kết hợp thêm nút Kích hoạt lại kho. |
| UR 12 | Ngừng sản phẩm đang trên đường giao mà không cảnh báo | Giao diện, 3/3 lần | [ngừng ngay](ur/anh/N14-W-1-san-pham.png) · [không giao bù được](ur/anh/N14-W-man-hinh.png) | Đồng ý. Hướng xử lý: kiểm tra lô đang mở/chờ đối soát để cảnh báo khi ngừng sản phẩm, kèm nút Kích hoạt lại. Nhóm lưu ý: chặn giao bù khi sản phẩm đang inactive là đúng BR-06. |
| UR 13 | Ngừng kho, sản phẩm rồi không kích hoạt lại được | Giao diện, 3/3 lần | [sản phẩm](ur/anh/N14-K-man-hinh.png) · [kho](ur/anh/N14-KHOHOAN-6-sua-kho-khong-co-bat-lai.png) | Đồng ý. Backend đã hỗ trợ active = true nhưng giao diện thiếu nút. Hướng xử lý: hiển thị nút "Kích hoạt lại" cho sản phẩm và kho đang inactive. |
| DR 06 | Hủy chuyến trùng lúc xuất bến, cả hai đều thành công (**[đã sửa](dr/before-after.md)**) | Script gửi đồng thời | [log](dr/log/n9b-002832.log) · [kịch bản](kich-ban/n9b.py) | Đồng ý. Nhóm 9 đã xác nhận lỗi. |
| DR 07 | Khách hủy vé trùng lúc tài xế thu tiền (**[đã sửa](dr/before-after.md)**) | Script gửi đồng thời | [log](dr/log/n9a-002832.log) · [kịch bản](kich-ban/n9a.py) | Đồng ý. Nhóm 9 đã xác nhận lỗi. |
| DR 08 | Sửa sơ đồ xe còn 4 ghế, vẫn bán được 8 vé (**[đã sửa](dr/before-after.md)**) | Giao diện, 3/3 lần | [đối chứng](dr/anh/N9-SODO-2-doi-chung-doi-xe-bi-chan.png) · [5/4 ghế](dr/anh/N9-SODO-4-bang-5-tren-4.png) · [8/4 ghế](dr/anh/N9-SODO-8-bang-8-tren-4.png) | Đồng ý. Nhóm 9 đã xác nhận lỗi. |
| DR 09 | Đổi tuyến báo "Đã lưu" nhưng vẫn bán tuyến cũ (**[đã sửa](dr/before-after.md)**) | Giao diện, 3/3 lần | [trước F5](dr/anh/N9-DOITUYEN-4-sau-cong-bo.png) · [sau F5](dr/anh/N9-DOITUYEN-5-sau-F5.png) | Đồng ý. Nhóm 9 đã xác nhận lỗi. |
| DR 10 | Tài xế từ chối, xe cũng biến mất khỏi màn Admin (**[đã sửa](dr/before-after.md)**) | Giao diện, 3/3 lần | [chưa gán xe](dr/anh/N9-TUCHOI-4-sau-tu-choi.png) · [form báo rảnh](dr/anh/N9-TUCHOI-7-form-bao-trong.png) · [bị từ chối](dr/anh/N9-TUCHOI-8-bi-tu-choi.png) | Đồng ý. Nhóm 9 đã xác nhận lỗi. |
| DR 11 | Đổi giờ và xe cùng lúc, bị so với xe cũ (**[đã sửa](dr/before-after.md)**) | Giao diện, 4/4 lần | [form báo rảnh](dr/anh/N9-GIOXE-4-form-bao-xe-moi-ranh.png) · [bị từ chối](dr/anh/N9-GIOXE-5-bi-tu-choi.png) | Đồng ý. Nhóm 9 đã xác nhận lỗi. |
| DR 12 | Tài xế bị khóa vẫn chạy xe, thu tiền (**[đã sửa](dr/before-after.md)**) | Giao diện, 3/3 lần | [đã khóa](dr/anh/N9-R-r2-da-khoa.png) · [vẫn thu tiền](dr/anh/N9-R-r3-thu-tien.png) | Đồng ý. Nhóm 9 đã xác nhận lỗi. |

Hai kịch bản `n9a.py`, `n9b.py` dùng chung một thư viện nội bộ không đưa lên đây, nên chỉ để đọc cách thử.

---

## A. User Review – Nhóm 14 (FulfillOps)

Chạy app từ mã nguồn bằng Docker Compose, PostgreSQL 17. Đơn, tồn kho và đối tác vận chuyển đều do người review tự tạo (mã `rv2-…`).

| Task | Đối tượng đã review | Phát hiện | Minh chứng | Nội dung ghi nhận |
|---|---|---|---|---|
| **UR01** | Product Vision; PBI-04, 05, 07, 08 (3 nhóm nghiệp vụ: tiếp nhận đơn, giữ hàng và bàn giao, đối soát) | F-UR02, F-UR06 | [PBI-04…08](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/01-business-requirements.md#L98-L102) · [BR-24](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/01-business-requirements.md#L356-L363) · [AC-25.x](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/02-functional-specification.md#L795-L797) | Các PBI bám đúng bài toán "không hứa giao vượt tồn, không có tồn ảo". AC phần lớn kiểm thử được. **Điểm mơ hồ:** AC-25.2 yêu cầu chuyển "kết quả thực hiện" sang `CLOSED_SHORT` nhưng không nói màn Đơn hàng phải hiện gì. |
| **UR02** | AC-11.2, 12.2, 14.2, 15.3, 19.2, 21.3, 22.1, 23.1, 23.2, 24.3, 25.2 | F-UR01, F-UR03, F-UR04 | [Kết quả từng AC](ur/test-cases.md#đối-chiếu-acceptance-criteria) · [log](ur/log/UR-e2e.txt) | Số lượng và tồn kho đúng ở mọi AC đã thử. Sai lệch nằm ở lưu vết lý do, hiển thị người thực hiện và thông báo lỗi. |
| **UR03** | 4 màn `/orders`, `/transport`, Nhận hàng trả, `/control`; Activity 03; Sequence 04 | F-UR02 | [Đối chiếu thiết kế](ur/doi-chieu-thiet-ke.md) | Luồng thao tác khớp Activity và Sequence. Bố cục khớp ảnh thiết kế, nên khác biệt nhỏ không tính là lỗi. |
| **UR04** | [Bộ test của nhóm](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/04-test-cases.md) + 7 test case tự thiết kế | F-UR03, F-UR06 | [Bảng test case](ur/test-cases.md) · [log](ur/log/UR-test-cases.txt) | 7 ca đã chạy: 6 Pass, 1 Fail (thông báo lỗi thiếu lý do hỏng). |
| **UR05** | Đơn `rv2-don-01`: tạo → giữ hàng → soạn → bàn giao → giao 3/5 → hoàn 1 tốt 1 hỏng → đóng thiếu; [slide](https://husteduvn-my.sharepoint.com/:p:/g/personal/khoi_nm2416249_sis_hust_edu_vn/cQoOqcnLHg3ZTZexxNaVMNJyEgUDxNVJgjQp3xMFZO6xEFwYWQ), [video](https://drive.google.com/drive/folders/1CgSr3xBF1i6P9DGPVRydzbyFckIbk4up) | F-UR01, F-UR02 | [Ảnh 10 bước](ur/anh) · [log tồn kho](ur/log/UR-e2e.txt) | Tồn bàn phím 20 → 15 → 16, đúng nghiệp vụ. Video "Giao thiếu" dừng ở màn Đối soát, **không quay lại màn Đơn hàng**, nên không lộ F-UR02. |
| **UR06** | 3 lỗi cũ nhóm khai đã sửa; 6 phát hiện mới | F-UR01…06 | [Xác minh lỗi cũ](#lỗi-cũ-của-nhóm-14-đã-xác-minh-lại) | Cả 3 lỗi cũ đã được sửa thật. |

### Lỗi UR

#### F-UR01 – Lý do giao thiếu bị mất khỏi lịch sử đơn hàng
- **Đã sửa trên fork:** [Before Fail → After Pass](ur/before-after.md).
- **Vị trí:** `/orders` → Chi tiết → Lịch sử thay đổi; code [`reconciliation.service.ts` L282–288](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/backend/src/modules/reconciliation/reconciliation.service.ts#L282-L288).
- **Căn cứ:** Tài liệu `03-non-functional-requirements.md`, commit `f7e18da`, 22/12/2026 09:03: [NFR-06, L27](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/03-non-functional-requirements.md#L27) buộc AuditLog của "**kết quả giao**" phải lưu người thực hiện, thời điểm **và lý do**. [L52](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/03-non-functional-requirements.md#L52) chỉ miễn lý do cho sự kiện `*_CREATED`. Nhóm từng sửa cùng loại lỗi này ở [DELTA-MOD-01](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/07-delta-spec-v2.md#L116) cho sửa đơn, xác nhận, bàn giao, nhận hoàn nhưng bỏ sót kết quả giao.
- **Tái hiện:** (1) Bàn giao lô 5 bàn phím. (2) `/transport`: Khách nhận = 3, lý do "Khách chỉ nhận 3", Xác nhận. (3) Mở Lịch sử thay đổi của đơn. → Dòng `DELIVERY_RESULT_RECORDED` ghi **"Không ghi lý do"**. Trong DB `audit_logs.reason` là NULL ở 4/4 bản ghi đã tạo; lý do chỉ nằm trong JSON "Dữ liệu trước/sau".
- **Minh chứng:** [nhập lý do](ur/anh/UR-06-ghi-ket-qua.png) → [lịch sử ghi "Không ghi lý do"](ur/anh/F-UR01-lich-su-khong-ghi-ly-do.png).
- **Ảnh hưởng:** Khi tranh chấp giao thiếu, điều phối viên đọc lịch sử sẽ tưởng nhân viên không ghi lý do.
- **Phản hồi của nhóm:** Đồng ý. Lý do từng dòng đã lưu trong after_state nhưng sót cột reason. Hướng xử lý: ghi lý do tổng hợp vào audit_logs.reason khi lưu kết quả giao.

#### F-UR02 – Đơn đã đóng giao thiếu vẫn hiện "Đã xác nhận" ở màn Đơn hàng
- **Vị trí:** `/orders`, cột Trạng thái và đầu trang chi tiết; code [`OrdersPage.tsx` L973](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/frontend/src/features/orders/OrdersPage.tsx#L973), [L1089](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/frontend/src/features/orders/OrdersPage.tsx#L1089).
- **Căn cứ:** Tài liệu `01-business-requirements.md`, commit `f7e18da`, 22/12/2026 09:03: [BR-24, L356–363](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/01-business-requirements.md#L356-L363) yêu cầu kết quả đơn là `CLOSED_SHORT`, phân biệt rõ với trạng thái khác. Hai màn hình của cùng sản phẩm đang báo khác nhau cho cùng một đơn.
- **Tái hiện:** (1) Đóng giao thiếu `rv2-don-01` ở `/control` → "Đã đóng thiếu". (2) Mở `/orders`, tìm `rv2-don-01` → "Đã xác nhận (CONFIRMED)", tổng 13.900.000 đ của đủ 5 chiếc, không có dấu hiệu nào là đơn đã kết thúc. Phải bấm **Tiến độ xử lý** mới thấy "Đã đóng giao thiếu".
- **Minh chứng:** [`/control`](ur/anh/UR-10-da-dong-control.png) đối chiếu [`/orders`](ur/anh/F-UR02-orders-sau-dong.png).
- **Ảnh hưởng:** Nhìn danh sách không phân biệt được đơn đã kết thúc với đơn vừa xác nhận, dễ xử lý nhầm.
- **Lưu ý:** Hệ thống tách trạng thái đơn và kết quả thực hiện, và danh sách có bộ lọc "kết quả". Lỗi nằm ở chỗ giao diện không hiển thị kết quả, không phải dữ liệu lưu sai. Tổng tiền là giá trị đặt hàng nên không tính là lỗi riêng.
- **Phản hồi của nhóm:** Không đồng ý, đúng thiết kế. DOC-06 §3.1, SPEC-005 (BR-039) và DOC-07 (DELTA-MOD-02) tách 2 trục: Order.status (tiếp nhận đơn) và fulfillment_status (kết quả thực hiện). "Đã đóng giao thiếu" có ở bộ lọc và mục Tiến độ xử lý. Nhóm ghi nhận góp ý thêm cột "Kết quả thực hiện" vào danh sách ở bản sau.

#### F-UR03 – Thông báo lỗi lộ tên trường kỹ thuật khi thiếu lý do hàng hỏng
- **Vị trí:** Nhận hàng trả; code [`reconciliation.validation.ts` L41–50](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/backend/src/modules/reconciliation/reconciliation.validation.ts#L41-L50), gọi tại L98–101.
- **Căn cứ:** Tài liệu `02-functional-specification.md`, commit `f7e18da`, 22/12/2026 09:03: [AC-23.1, L729](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/02-functional-specification.md#L729) yêu cầu nhân viên kho phân loại "hàng hư hỏng có lý do". Thông báo không cho biết cần điền ô nào.
- **Tái hiện:** Đăng nhập nhân viên kho → Nhận hàng trả → Hàng tốt 1, Hàng hỏng 1, bỏ trống Lý do hỏng → Xác nhận. Kết quả: `lines[0].damage_reason không hợp lệ.` Mong đợi: thông báo kiểu "Nhập lý do hỏng cho sp-keyboard-k2". Tồn kho không đổi, nên phần chặn dữ liệu là đúng. Nhập CSV sai cũng hiện mã thô [`PRODUCT_NOT_FOUND`, `INVALID_QUANTITY`](ur/anh/UR-TC03-csv-loi.png).
- **Minh chứng:** [ảnh](ur/anh/F-UR03-thieu-ly-do-hong.png).
- **Ảnh hưởng:** Nhân viên kho không hiểu lỗi, việc nhận hoàn bị dừng; với nhiều mặt hàng càng khó biết dòng nào sai.
- **Phản hồi của nhóm:** Đồng ý. Hướng xử lý: đổi thông báo thành "Vui lòng nhập lý do hàng hư hỏng" và bắt buộc ô Lý do hỏng khi số lượng hỏng > 0.

#### F-UR04 – Người thực hiện hiện bằng UUID, không biết là ai
- **Vị trí:** Lịch sử biến động tồn kho, Lịch sử thay đổi đơn; code [`CatalogInventoryPage.tsx` L1283](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/frontend/src/features/catalog/CatalogInventoryPage.tsx#L1283).
- **Căn cứ:** Tài liệu `02-functional-specification.md`, commit `f7e18da`, 22/12/2026 09:03: [AC-10.1, L341](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/02-functional-specification.md#L341), mỗi dòng phải kèm người thực hiện. [BO-08, L146](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/01-business-requirements.md#L146) nêu mục tiêu truy vết trách nhiệm.
- **Tái hiện:** `/inventory` → kho-hn-01 → sp-keyboard-k2 → Xem lịch sử biến động → "Người thực hiện: bffed094-7684-…" (là `warehouse01`).
- **Minh chứng:** [lịch sử tồn](ur/anh/F-UR04-lich-su-ton-uuid.png) · [lịch sử đơn](ur/anh/F-UR01-lich-su-khong-ghi-ly-do.png).
- **Ảnh hưởng:** Có dữ liệu truy vết nhưng người vận hành không dùng được nếu không tra DB.
- **Phản hồi của nhóm:** Đồng ý. Hướng xử lý: join bảng users ở API listMovements để hiển thị họ tên / tài khoản thay cho UUID.

#### F-UR05 – Cảnh báo hiện JSON thô và thiếu lý do giao một phần
- **Vị trí:** `/notifications`; code [`NotificationsPage.tsx` L154](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/frontend/src/features/control/NotificationsPage.tsx#L154), [`alerts.service.ts` L175–176](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/backend/src/modules/control/alerts.service.ts#L175-L176).
- **Căn cứ:** Tài liệu `02-functional-specification.md`, commit `f7e18da`, 22/12/2026 09:03: [L812](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/02-functional-specification.md#L812) yêu cầu hiển thị mã thực thể và bằng chứng cho **điều phối viên**.
- **Tái hiện:** Giao 1 phần đơn `rv2-don-07` với lý do "Khách chỉ lấy 1" → cảnh báo "Giao thất bại hoặc một phần" có `latest_failure_reason: null`, vì truy vấn chỉ lấy dòng `FAILED`, bỏ `PARTIAL`. Đơn hàng chỉ hiện bằng UUID, không có mã `rv2-don-07`.
- **Minh chứng:** [ảnh](ur/anh/F-UR05-thong-bao-json.png).
- **Ảnh hưởng:** Nhận cảnh báo nhưng không biết thuộc đơn nào và vì sao.
- **Lưu ý:** Màn này được chốt là chỉ đọc, nên việc thiếu nút xử lý **không** tính là lỗi.
- **Phản hồi của nhóm:** Đồng ý, là hạn chế UX của tính năng mở rộng V2 ngoài 25 UC lõi. Hướng xử lý: bổ sung mã đơn, mã kho và diễn giải tiếng Việt thay cho JSON thô.

#### F-UR06 – Tài liệu test tự mâu thuẫn về trạng thái
- **Vị trí và căn cứ:** Tài liệu `04-test-cases.md`, commit `f7e18da`, 22/12/2026 09:03: [L7](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/04-test-cases.md#L7) ghi 59/59 PASS, nhưng 41/60 dòng vẫn mang trạng thái "Đặc tả mục tiêu Sprint 3", ví dụ [TC-051…055, L114–118](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/04-test-cases.md#L114-L118) ghi "Cần tích hợp lên `main`".
- **Tái hiện:** Mở hai vị trí trên cùng một file. **Ảnh hưởng:** Người nghiệm thu không biết ca nào thật sự đã chạy. **Phản hồi của nhóm:** Không đồng ý. Mục 1.3–1.4 của chính tài liệu đã quy ước cột trạng thái ở Mục 2 là tại thời điểm lập đặc tả; kết quả thực tế 59/59 PASS nằm ở Mục 4 và ket-qua-kiem-thu-tich-hop.md. Nhóm ghi nhận tên cột và 7 dòng chèn link PR dễ gây hiểu nhầm, sẽ chuẩn hóa tên cột.

### Lỗi cũ của Nhóm 14 đã xác minh lại

| Lỗi nhóm đã ghi nhận | Cách kiểm lại trên `f7e18da` | Kết quả |
|---|---|---|
| [DELTA-MOD-01](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/07-delta-spec-v2.md#L116): sửa đơn không cần lý do | PATCH đơn không có `reason`, rồi có `reason` | 422, sau đó 200 và audit có lý do → **đã sửa** |
| `ORDER_DELIVERY_OVERDUE` vẫn mở khi đơn đã đóng thiếu ([ghi tại L7](https://github.com/naclnacloh2o-blip/fulfillops/blob/f7e18da00e584b84fbe18edd2d4c4b067abf1ccc/docs/sprint-3/04-test-cases.md#L7)) | Dời hạn giao về quá khứ bằng SQL, chờ cảnh báo, đóng thiếu | OPEN → RESOLVED → **đã sửa** |
| BUG-S3-02: nhận hoàn thiếu lý do trong AuditLog | Nhận hoàn rồi đọc `audit_logs` | Có lý do → **đã sửa** |

Log: [UR-test-cases.txt](ur/log/UR-test-cases.txt), [UR-e2e.txt](ur/log/UR-e2e.txt).

---

## B. Developer Review – Nhóm 9 (ViVuViet)

| Task | Đối tượng đã review | Phát hiện | Minh chứng | Nội dung ghi nhận |
|---|---|---|---|---|
| **DR01** | Backend `b9b793c`, build bằng Maven Wrapper + JDK 21, PostgreSQL 16 riêng, Flyway V1–V8 | F-DR01, F-DR02 | [Log chạy nghiệp vụ](dr/log/DR11-app-goc-vs-sua.txt) · [README nhóm](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/README.md) | Chạy được từ mã nguồn. Đã thực hiện: tạo chuyến → phân công → mở bán → khách giữ 2 ghế, qua API. Đã build và chạy cả 3 frontend (Khách, Admin, Tài xế) với backend này. |
| **DR02** | Sprint 2 và 3; WBS 2.1.2, 2.2.2, 3.1.1 (đều "Hoàn thành") | F-DR04 | [Sprint Backlog](https://github.com/ViVuViet/ViVuViet-frontend-user/blob/f556f7e0b8a003c30d3afb0a25b1a2d92fbb8ef1/docs/sprint-backlog.md#L180-L185) · [chi tiết](dr/doi-chieu-artefact.md#dr02--backlog-và-sprint) | Cả 3 task có chức năng thật trong code. Đường dẫn mã nguồn trong tài liệu đã lỗi thời; Sprint 3 khai 40 SP nhưng WBS chỉ cộng được 32. |
| **DR03** | US-44 (phân công xe, tài xế), US-59 (giữ ghế 5 phút) | F-DR01, F-DR02 | [Bảng truy vết](dr/doi-chieu-artefact.md#dr03--truy-vết) | Cả hai US có đủ UML, code, DB, test, nhưng test không phủ trường hợp chung tài xế khác xe và giữ chỗ quá hạn trên danh sách. |
| **DR04** | SD-02, SD-03, Class Diagram; bảng `trip_driver_assignments`, `bookings`, `tickets` | F-DR05 | [Đối chiếu](dr/doi-chieu-artefact.md#dr04--uml-và-erd) | Khóa và quan hệ khớp DB. DB không có ràng buộc chống trùng lịch, nên service phải tự khóa. |
| **DR05** | [`ARCHITECTURE.md`](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/ARCHITECTURE.md) đối chiếu mã nguồn | F-DR03 | [Đối chiếu](dr/doi-chieu-artefact.md#dr05--kiến-trúc-và-mã-nguồn) | Phân tầng đúng: 0 controller gọi repository; đủ 17 controller, 72 endpoint, 22 repository. Không có trong tay hướng dẫn riêng cho DR05 nên đối chiếu theo tài liệu kiến trúc của nhóm. |
| **DR06** | Strategy (`BookingViewFilterStrategy`, `FarePricingStrategy`), Observer (`TripHistoryEventListener`) | F-DR03 | [Luồng thực thi](dr/doi-chieu-artefact.md#dr06--design-pattern) | Strategy lọc đơn dùng đúng (7 lớp + registry). Strategy giá vé chỉ còn 1 cài đặt nên chưa có giá trị thay thế thuật toán. |
| **DR07** | 6 lớp test, 31 ca, chạy lại | F-DR01 | [Bảng](dr/doi-chieu-artefact.md#dr07--kiểm-chứng-kiểm-thử) · [log 347/347](dr/log/regression-goc-b9b793c.txt) | Kết quả khớp báo cáo nhóm (347 Pass). TC-14.1.3 ghi PASS cho "xe **hoặc tài xế**" nhưng test chỉ dùng chung xe. |
| **DR08** | Merge [`3165fe4`](https://github.com/ViVuViet/ViVuViet-backend/commit/3165fe4aec398361b63300bda992ba994a162ec6) và [`7430661`](https://github.com/ViVuViet/ViVuViet-backend/commit/74306615f157edbf01838f6a5c72568dae492e97) | F-DR01 | [Nhận xét](dr/doi-chieu-artefact.md#dr08--code-review) | GitHub backend không có Pull Request nên review theo merge commit. |
| **DR09** | 4 repo, 479 commit không tính merge; làm theo hướng dẫn C5.5 của giảng viên | Điểm cần nhóm làm rõ | [Phân tích đầy đủ](dr/phan-tich-dong-gop.md) · [log bàn giao](dr/log/DR09-ban-giao.txt) | Số commit, file test, API, bảng DB tự khai đều khớp Git; lệch 11 tài liệu và 1 màn hình do đổi tên file. 52 commit ngày 20–21/12 chỉ chuyển file sang tên người khác, nội dung giữ nguyên, nên số dòng theo người không phản ánh ai viết. |
| **DR10** | F-DR01, F-DR02 | F-DR01, F-DR02 | [Phân tích](#lỗi-dr) | Tái hiện, tìm nguyên nhân gốc, xác định phạm vi. |
| **DR11** | Fork, nhánh [`review/n9-l3-fixes`](https://github.com/Ktin06/ViVuViet-backend/tree/review/n9-l3-fixes) | DR 01–12 | [Before/After](dr/before-after.md) · [Diff backend](https://github.com/Ktin06/ViVuViet-backend/compare/b9b793c...32496ec) · [Diff frontend-admin](https://github.com/Ktin06/ViVuViet-frontend-admin/compare/868c0a2...73a0e2b) | Đã sửa cả 12 lỗi: 7 lỗi L3, 2 lỗi L2, 3 lỗi tài liệu (L1). 9 lỗi L2, L3: Before Fail → After Pass. Hồi quy backend [393/393](dr/log/regression-32496ec-lan2.txt), frontend-admin [601/601](dr/log/regression-frontend-admin-73a0e2b.txt) Pass. |

### Lỗi DR

#### F-DR01 (L3, đã sửa) – Một tài xế được mở bán hai chuyến chồng giờ
- **Vị trí:** [`TripServiceImpl.publishTrip` L526–547](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/service/trip/impl/TripServiceImpl.java#L526-L547) và [`assignTrip` L431–450](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/service/trip/impl/TripServiceImpl.java#L431-L450), commit `b9b793c`.
- **Căn cứ:** Commit `b9b793c`. [BR-23](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/REQUIREMENTS_TRACEABILITY.md#L68) và [AC-14.1.2](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/REQUIREMENTS_TRACEABILITY.md#L210) (sửa 21/12/2026 23:27): trùng lịch xe **hoặc tài xế** phải trả 409. Nhóm khai đã xử lý: [REVIEW_RESPONSE_V4 câu 2](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/REVIEW_RESPONSE_V4.md#L23) (21/12/2026 23:47) và [TC-14.1.3 PASS](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/tests/cases/fn-04-company-admin.md#L21) (21/12/2026 23:27).
- **Nguyên nhân gốc:** Code khóa dòng **chuyến** và dòng **xe**, không khóa **tài xế**. Hai chuyến khác xe thì hai transaction không chờ nhau: cả hai cùng kiểm tra, cùng chưa thấy chuyến kia `SCHEDULED`, rồi cùng ghi. Khóa trên `Trip` không giúp được vì đó là hai dòng khác nhau. [Test của nhóm](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/test/java/com/example/vivuviet/integration/TripPublishConflictIntegrationTests.java#L34-L45) gán **cùng một xe** cho cả hai chuyến, nên khóa xe đã che lỗi.
- **Tái hiện:** 2 chuyến nháp chồng giờ, cùng tài xế, **khác xe**; gửi 2 yêu cầu `publish` cùng lúc. Kết quả qua HTTP + PostgreSQL 16: **20/20 lượt cả hai chuyến đều `SCHEDULED`**. Đối chứng gửi lần lượt: 3/3 lượt trả 200 rồi 409, nên đây là lỗi đồng thời.
- **Ảnh hưởng:** Một tài xế bị xếp chạy hai xe cùng lúc, cả hai chuyến đều đã bán vé.
- **Sửa:** Khóa dòng tài xế (`SELECT … FOR UPDATE`) trước khi kiểm tra trùng, thứ tự cố định chuyến → xe → tài xế. [Trước](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/service/trip/impl/TripServiceImpl.java#L526-L547) → [Diff sửa](https://github.com/Ktin06/ViVuViet-backend/compare/888b396...23fdf38).
- **Kiểm thử:** [`PostgresDriverPublishRaceTests`](https://github.com/Ktin06/ViVuViet-backend/blob/23fdf3811dea2adde03f39890954aa7f85f8ec7d/src/test/java/com/example/vivuviet/integration/PostgresDriverPublishRaceTests.java#L52): [Before **Fail**](dr/log/DR11-race-before.txt) (mong 1, được 2) → [After **Pass**](dr/log/DR11-race-after.txt). Sau sửa qua HTTP: [0/20 lượt trùng](dr/log/DR11-app-goc-vs-sua.txt).
- **Phản hồi của nhóm:** Đồng ý. Nhóm 9 đã xác nhận lỗi.

#### F-DR02 (L3, đã sửa) – Ghế giữ chỗ quá hạn vẫn bị tính là đã chiếm
- **Vị trí:** [`TicketRepository.countActiveByTripIds` L61–68](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/repository/booking/TicketRepository.java#L61-L68), [`TripServiceImpl.getCompanyTripDetail` L233](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/service/trip/impl/TripServiceImpl.java#L233), commit `b9b793c`.
- **Căn cứ:** Tài liệu `user-stories.md` (frontend-user `f556f7e`): [AC-59.2, L832](https://github.com/ViVuViet/ViVuViet-frontend-user/blob/f556f7e0b8a003c30d3afb0a25b1a2d92fbb8ef1/docs/user-stories/user-stories.md#L832), hết hạn thì "ghế trở lại khả dụng". Slide nhóm trang 7 cũng ghi trạng thái ghế "tính từ các vé đang còn hiệu lực".
- **Nguyên nhân gốc:** Không có tác vụ nền dọn chỗ giữ quá hạn; việc dọn chỉ chạy khi có người mở chuyến, mở sơ đồ ghế, đặt vé hoặc mở bán lại. Các API đếm ghế chỉ xét trạng thái `HOLDING` mà không xét `holdExpiresAt`.
- **Tái hiện:** Chuyến 9 ghế, giữ 2 ghế, cho quá hạn (dời `hold_expires_at` bằng SQL), gọi từng API trước tiên: `GET /trips`, danh sách và chi tiết chuyến của Admin trả **7**; `/trips/{id}` và `/seats` trả 9.
- **Ảnh hưởng:** Kết quả tìm chuyến và màn Admin báo thiếu ghế, chuyến còn chỗ có thể bị coi là hết. Trang kết quả tìm chuyến của khách gọi thêm `/seats` nên phần nào che lỗi; không dẫn tới bán trùng ghế.
- **Sửa:** [Diff](https://github.com/Ktin06/ViVuViet-backend/compare/1c1a923...d65eb3a). Bản sửa đầu (`916c9f7`) còn sót chi tiết chuyến Admin; đo từng API mới phát hiện và sửa tiếp ở `d65eb3a`.
- **Kiểm thử:** `PostgresExpiredHoldSeatCountTests`: [Before Fail](dr/log/DR11-hold-before.txt) và [Before Fail (chi tiết Admin)](dr/log/DR11-hold-chitiet-before.txt) → [After Pass](dr/log/DR11-hold-chitiet-after.txt). HTTP: [từng API trước và sau sửa](dr/log/DR11-hold-tung-api.txt).
- **Phản hồi của nhóm:** Đồng ý. Nhóm 9 đã xác nhận lỗi.

#### F-DR03 – Tài liệu nói Observer chạy bất đồng bộ, code chạy đồng bộ
- **Đã sửa tài liệu:** [xem bản sửa](dr/before-after.md#lỗi-tài-liệu).
- **Vị trí:** [`TripHistoryEventListener.java` L22](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/src/main/java/com/example/vivuviet/event/TripHistoryEventListener.java#L22), commit `b9b793c`.
- **Căn cứ:** [`ARCHITECTURE.md` L48](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/ARCHITECTURE.md#L48) (21/12/2026 23:47) mô tả ghi lịch sử "bất đồng bộ/tách rời". Code dùng `@EventListener`, cả dự án không có `@Async` hay `@EnableAsync`.
- **Kiểm chứng:** Tìm `@Async` trong `src/main` → 0 kết quả.
- **Ảnh hưởng:** Theo code, ghi lịch sử lỗi sẽ làm hủy luôn thao tác mở bán hay phân công. Người bảo trì đọc tài liệu sẽ hiểu ngược. Chạy đồng bộ là hợp lý để không mất lịch sử; nên sửa tài liệu.
- **Phản hồi của nhóm:** Đồng ý. Nhóm 9 đã xác nhận lỗi.

#### F-DR04 – Sprint Backlog trỏ tới mã nguồn không tồn tại
- **Đã sửa tài liệu:** [xem bản sửa](dr/before-after.md#lỗi-tài-liệu).
- **Vị trí và căn cứ:** Tài liệu `sprint-backlog.md`, `c3b7c08`, 21/12/2026 23:48: [L153–157](https://github.com/ViVuViet/ViVuViet-frontend-user/blob/f556f7e0b8a003c30d3afb0a25b1a2d92fbb8ef1/docs/sprint-backlog.md#L153-L157), [L203](https://github.com/ViVuViet/ViVuViet-frontend-user/blob/f556f7e0b8a003c30d3afb0a25b1a2d92fbb8ef1/docs/sprint-backlog.md#L203), [L246–248](https://github.com/ViVuViet/ViVuViet-frontend-user/blob/f556f7e0b8a003c30d3afb0a25b1a2d92fbb8ef1/docs/sprint-backlog.md#L246-L248).
- **Kiểm chứng:** `git ls-files` ở backend `b9b793c`: không có `DATABASE_DESIGN.md`, `TripManagementController`, `RevenueAnalyticsService`, `DashboardApiTests`.
- **Ảnh hưởng:** Không truy vết được từ task đã "Hoàn thành" sang mã nguồn. **Phản hồi của nhóm:** Đồng ý. Nhóm 9 đã xác nhận lỗi.

#### F-DR05 – Sequence SD-03 thiếu bước mở bán và khóa
- **Đã sửa tài liệu:** [xem bản sửa](dr/before-after.md#lỗi-tài-liệu).
- **Vị trí và căn cứ:** [`sequence-diagram.md` L78–104](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/diagrams/sequence-diagram.md#L78-L104), sửa 14/12/2026 17:06, trong khi kiểm tra trùng ở `publish` được thêm ngày 20/12 ([`2b847d8`](https://github.com/ViVuViet/ViVuViet-backend/commit/2b847d8bad29b2176dd22c33fdeb3cf6daef9d24)).
- **Ảnh hưởng:** Sơ đồ không cho thấy điểm cần khóa, đúng nơi xảy ra F-DR01. **Phản hồi của nhóm:** Đồng ý. Nhóm 9 đã xác nhận lỗi.

### Lỗi ở bản cũ và phản hồi của Nhóm 9

| Lỗi tại backend `4591bd8` (15/12/2026) | Phản hồi trong [REVIEW_RESPONSE_V4](https://github.com/ViVuViet/ViVuViet-backend/blob/b9b793c7d2e9fd8cfcda410bc192518dcf8cb3ad/docs/REVIEW_RESPONSE_V4.md#L37-L41) (21/12/2026) | Kiểm lại trên `b9b793c` |
|---|---|---|
| Khách hủy được vé đã thu tiền, doanh thu bị mất | F-01: đã sửa, trả 409 và giữ khoản thu | `BookingCancelRulesIntegrationTests`, `RevenueCancelledCollectedTest` Pass |
| Hai chuyến trùng lịch vẫn mở bán được | F-02: đã sửa ở phân công, dời giờ, mở bán | Đúng khi gửi lần lượt hoặc chung xe; **còn sót chung tài xế khác xe → F-DR01** |
| Hủy vé khi chuyến đang chạy hoặc đã hoàn thành | F-05: đã sửa | `BookingCancelEdgeIntegrationTests` Pass |
