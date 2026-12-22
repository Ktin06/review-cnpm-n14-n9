# DR09 – Phân tích repo và đóng góp thành viên, Nhóm 9

- **Hướng dẫn áp dụng:** IT3180 C5.5, "Thực hành dùng AI phân tích repository", các bước A1–A3, B1–B4 và Phần C.
- **Phiên bản** (đã `git fetch` và đếm lại ngày 23/12/2026, chưa có commit mới)**:** backend `b9b793c`, admin `868c0a2`, driver `b1c692a`, user `f556f7e` (21/12/2026).
- **Bảng tự khai:** checklist của nhóm, sheet "Thành viên & Đóng góp V2", chốt 21/12/2026.

> Số liệu chỉ để chuẩn bị câu hỏi cho nhóm, **không xếp hạng ai**. Git không ghi nhận viết báo cáo, làm slide, họp, làm việc cặp hay review code.

## Kết quả chính

1. **Phần tự khai đáng tin về số lượng.** Số commit, file test, API và bảng DB của từng người khớp với Git. Hai chỗ lệch (1 màn hình, 11 tài liệu) đều do đổi tên file.
2. **Số dòng theo người trong Git không còn đáng tin.** Ngày 20–21/12 có 52 commit "bàn giao": 302 lượt chuyển file, 34.176 dòng, được xóa ở tên người này rồi thêm lại y nguyên ở tên người khác.
3. **Nhóm không dùng việc bàn giao để khai tăng số file test:** checklist ghi rõ là đếm theo tác giả khởi tạo. Nhưng checklist cũng không nói đã có bàn giao, và 23 commit của hai người ở V2 thực chất chỉ là gỡ file. Cần nhóm giải thích.

## Phần A – Tổ chức repo

| Hạng mục | Điểm | Bằng chứng |
|---|---:|---|
| Cấu trúc và phân tầng | 2/2 | Backend và 3 frontend tách repo; 17 controller, 22 repository, có service và DTO |
| Tài liệu | 2/2 | README, `ARCHITECTURE.md`, `DATABASE.md`, `DEPLOYMENT.md`, sơ đồ UML |
| Quy trình Git | 1/2 | Có nhánh, 145 merge, message rõ. Nhưng backend có 0 Pull Request; 47 Pull Request ở frontend đều không có review nào; có commit vào thẳng `main`, ví dụ `4591bd8`, `eb79666` |
| Kiểm thử | 2/2 | Test có nội dung thật; đã chạy lại backend 347/347 Pass |
| CI/CD | 2/2 | Cả 4 repo có GitHub Actions |
| Quản lý phụ thuộc | 2/2 | `.gitignore` 37–42 dòng; `git ls-files` không có `node_modules`, `target`, `dist` hay `.env` |

**Tổng: 11/12.** Điểm này chỉ đánh giá cách tổ chức repo, không đánh giá chức năng.

## Phần B – Đóng góp thành viên

### B1. Danh tính

Git có 9 tên nhưng chỉ 8 người. `Vhd` và `Vu Hoang Duong` **dùng cùng một email**, nên gộp làm một. Các tên còn lại ứng với đúng một email.

### B2–B3. Bảng tổng hợp

Không tính merge commit. Dòng đã loại file tự sinh như `package-lock.json`.

| Thành viên | Commit | Tự khai | Trong đó bàn giao | Dòng thêm / xóa | Net | Net khi **bỏ phần bàn giao** |
|---|---:|---:|---:|---:|---:|---:|
| Đỗ Lê Hoàng | 69 | 69 | 1 | 17.210 / 3.529 | +13.681 | +12.863 |
| Hà Đức Duy | 59 | 59 | 11 | 35.659 / 22.210 | +13.449 | +30.383 |
| Lại Quốc Minh | 51 | 51 | 2 | 15.041 / 774 | +14.267 | +13.559 |
| Lê Quang Lộc | 58 | 58 | 6 | 14.713 / 520 | +14.193 | +4.925 |
| Mạnh Hà Huy | 52 | 52 | 3 | 15.168 / 775 | +14.393 | +6.547 |
| Nguyễn Thái Bình | 59 | 59 | 12 | 31.242 / 17.692 | +13.550 | +29.324 |
| Phạm Quốc Anh | 63 | 63 | 8 | 16.168 / 1.749 | +14.419 | +7.852 |
| Vũ Hoàng Dương | 68 | 67 | 9 | 15.085 / 681 | +14.404 | +6.903 |
| **Tổng** | **479** | **478** | **52** | **160.286 / 47.930** | **+112.356** | **+112.356** |

Net từng người sau bàn giao nằm trong khoảng 13.449–14.419. Tổng cả nhóm không đổi, vì bàn giao chỉ chuyển dòng từ người này sang người khác.

**Loại công việc** (dòng thêm, đã bỏ phần bàn giao):

| Thành viên | Backend | Frontend | Test | Tài liệu | Cấu hình |
|---|---:|---:|---:|---:|---:|
| Đỗ Lê Hoàng | 14 | 6.793 | 4.447 | 3.155 | 1.983 |
| Hà Đức Duy | 0 | 23.958 | 10.642 | 525 | 534 |
| Lại Quốc Minh | 3.533 | 7.579 | 2.011 | 1.191 | 19 |
| Lê Quang Lộc | 1.478 | 50 | 3.308 | 603 | 6 |
| Mạnh Hà Huy | 1.411 | 0 | 3.740 | 1.696 | 12 |
| Nguyễn Thái Bình | 9 | 19.969 | 10.379 | 373 | 512 |
| Phạm Quốc Anh | 3.583 | 25 | 4.557 | 348 | 4 |
| Vũ Hoàng Dương | 3.539 | 72 | 1.755 | 2.165 | 53 |

Phân loại này khớp vai trò nhóm khai: Dương, Quốc Anh, Huy, Lộc thiên về backend; Duy, Bình, Hoàng thiên về frontend; Minh làm cả hai. Không nên so số dòng giữa frontend và backend.

**Nhịp làm việc** (số commit theo tuần, tính từ thứ Hai):

| 26/10 | 02/11 | 09/11 | 16/11 | 23/11 | 30/11 | 07/12 | 14/12 | 21/12 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 56 | 66 | 51 | 33 | 29 | 41 | 42 | 83 | 78 |

Khá đều tới 13/12. Riêng ngày 21/12 có 78 commit. Sau mốc 15/12 có 121 commit, trong đó 52 là bàn giao.

### Đối chiếu với nội dung từng người tự khai

Mỗi ô ghi **tự khai / Git**. File test, màn hình và tài liệu tính theo người tạo đầu tiên, có theo dõi đổi tên; API và bảng DB tính theo `git blame`. [Kết quả](log/DR09-tu-khai.txt) · [script](../kich-ban/doi-chieu-tu-khai.py)

| Thành viên | File test V1 | File test mới V2 | API | Màn hình | Bảng DB | Tài liệu |
|---|---:|---:|---:|---:|---:|---:|
| Đỗ Lê Hoàng | 36 / 36 | 5 / 5 | 0 / 0 | 1 / 1 | 0 / 0 | 21 / 21 |
| Vũ Hoàng Dương | 4 / 4 | 5 / 5 | 12 / 12 | 0 / 0 | 0 / 0 | **22 / 11** |
| Lại Quốc Minh | 15 / 15 | 3 / 3 | 22 / 22 | 1 / 1 | 0 / 0 | 16 / 16 |
| Phạm Quốc Anh | 4 / 4 | 12 / 12 | 23 / 23 | 0 / 0 | 0 / 0 | 0 / 0 |
| Mạnh Hà Huy | 7 / 7 | 10 / 10 | 6 / 6 | 0 / 0 | 15 / 15 | **8 / 17** |
| Lê Quang Lộc | 12 / 12 | 4 / 4 | 9 / 9 | 0 / 0 | 7 / 7 | **4 / 6** |
| Hà Đức Duy | 81 / 81 | 0 / 0 | 0 / 0 | **11 / 12** | 0 / 0 | 7 / 7 |
| Nguyễn Thái Bình | 100 / 100 | 0 / 0 | 0 / 0 | **10 / 9** | 0 / 0 | 6 / 6 |
| **Tổng** | 259 / 259 | 39 / 39 | 72 / 72 | 23 / 23 | 22 / 22 | 84 / 84 |

3 file E2E Playwright của Hoàng được nhóm khai riêng nên không tính vào 39.

**Giải thích chỗ lệch**
- **Tài liệu:** 11 file do Huy (9) và Lộc (2) tạo, Dương đổi tên và chuyển thư mục ngày 14/12 ([`18dd941`](https://github.com/ViVuViet/ViVuViet-backend/commit/18dd941), [`5099372`](https://github.com/ViVuViet/ViVuViet-backend/commit/5099372)), nội dung giống từ 94% trở lên. Checklist ghi đếm "theo người khởi tạo chính" nhưng 11 file này lại tính cho Dương.
- **Màn hình:** trang đăng nhập của Driver do Duy tạo (`0f43a05`), sau đó Bình chuyển thư mục và sửa (`f98c950`). Tính cho ai cũng có lý.

**Mô tả công việc V2 cần làm rõ**

| Thành viên | Checklist mô tả | 12 commit V2 trong Git |
|---|---|---|
| Hà Đức Duy | Sửa nút hủy vé, rà soát giao diện, nghiệm thu | 1 commit sửa nút hủy vé (`7f3b8b3`), 11 commit gỡ file để bàn giao |
| Nguyễn Thái Bình | Rà soát giao diện, đối chiếu kiểm thử, nghiệm thu | 12/12 commit gỡ file để bàn giao |

Rà soát và nghiệm thu là việc Git không ghi nhận, nên bảng này không có nghĩa là hai người không làm.

### Cảnh báo cần người kiểm chứng

**1. Bàn giao file, 20–21/12.** Cả 302 lượt chuyển (291 file, có file chuyển hai lần) có mã nội dung (blob hash) trước và sau giống hệt nhau. [Danh sách đầy đủ](log/DR09-ban-giao.txt) · [script](../kich-ban/dem-ban-giao.py)

| Ví dụ | Commit xóa | Commit thêm lại |
|---|---|---|
| Module xe, 27 file, 3.087 dòng | [`9835466`](https://github.com/ViVuViet/ViVuViet-frontend-admin/commit/9835466dc3535e764737c840e06a18d0afcc421b), Nguyễn Thái Bình | [`0858a17`](https://github.com/ViVuViet/ViVuViet-frontend-admin/commit/0858a17f5804cdb113cc59e35bacaa3fe39ebb44), Lê Quang Lộc |
| Module đơn đặt, 13 file, 1.790 dòng | [`af932ba`](https://github.com/ViVuViet/ViVuViet-frontend-admin/commit/af932ba8481fc214140790dae33210b6a124a061), Nguyễn Thái Bình | [`4e86322`](https://github.com/ViVuViet/ViVuViet-frontend-admin/commit/4e86322099857320f5e7f79f9522d50b832b463d), Phạm Quốc Anh |

Hệ quả: `git blame` ở các file này chỉ ra người nhận, không phải người viết ban đầu. Muốn tìm người viết phải xem lịch sử trước 20/12.

**2. Mốc thời gian.** Tới 15/12 có 6/358 commit có giây bằng `:00`, đúng mức ngẫu nhiên. Sau 15/12 là 82/121. Giờ của các commit này có thể đã được đặt bằng tay, nên không dùng để kết luận về giờ làm việc.

**3. Commit có số dòng lớn bất thường.**

| Commit | Số dòng | Thực chất |
|---|---|---|
| `1da6469` (user, Đỗ Lê Hoàng) | +13.308 | 7.963 dòng là file tự sinh; message ghi "docs" nhưng có cả code và test |
| `eb79666` (driver, Hà Đức Duy) | +10.316 | "Đồng bộ từ repo gốc": không rõ repo gốc nào, ai viết |
| `cc584ed` (admin, Nguyễn Thái Bình) | +8.913 | 7.686 dòng là file tự sinh, còn 1.227 |

**4. Story Point.** Nhóm chia đều 14,75 điểm cho mỗi người và tự ghi là "đã cân bằng", nên con số này không phản ánh khối lượng thực tế.

### B4. Commit message

464/479 (96,9%) rõ ràng, 15 tạm được, không có message mơ hồ. Đây là kiểm tra tự động về hình thức. Ví dụ rõ: `b9b793c` "fix(be): truncate timestamps to microseconds for Linux CI". Ví dụ tạm được: `3080b1c` "fix(booking): fix search parameters".

## Phần C – Phản biện

**Kiểm chứng lại trên dữ liệu gốc**

| Nhận xét | Cách kiểm | Kết quả |
|---|---|---|
| Bàn giao không đổi nội dung | So blob hash của 302 cặp file | Đúng 302/302 |
| `Vhd` là Vũ Hoàng Dương | So email hai tên | Cùng email. Bản review đầu chỉ đoán theo chữ viết tắt |
| "Số commit khớp nên đóng góp khớp" | Tách phần bàn giao | **Chưa đủ.** 52 commit chỉ chuyển file; phải đối chiếu thêm theo người tạo ban đầu |
| Bàn giao dùng để khai tăng thành tích | So số file test tự khai với người tạo ban đầu | **Không đúng.** Khớp 8/8 người, không ai khai file nhận bàn giao |
| Có commit bị đếm trùng giữa các nhánh | `git patch-id` trên 4 repo | Không có; mọi commit đều nằm trên `main` |

**Git không đủ để khẳng định**

| Kết luận | Cần thêm |
|---|---|
| Lý do bàn giao: đổi người phụ trách thật hay để cân số dòng | Hỏi nhóm, biên bản phân công |
| Người nhận có hiểu code đã nhận không | Hỏi trực tiếp về file đó |
| Ai viết code trong `eb79666` | Lịch sử của "repo gốc" |

**Ai dễ bị đánh giá oan nếu chỉ nhìn số dòng:** Duy và Bình (net giảm hơn một nửa vì đã giao file đi), và bốn người làm backend (code backend ít dòng hơn giao diện).

## Câu hỏi cho nhóm

1. Vì sao ngày 20–21/12 nhóm chuyển 291 file sang tên người khác mà không sửa nội dung? Việc này được ghi ở đâu?
2. Người nhận bàn giao đã làm gì thêm trên các file đó?
3. "Repo gốc" trong `eb79666` là repo nào, ai viết phần được đồng bộ?
4. Vì sao 47 Pull Request ở frontend không có review nào, còn backend không dùng Pull Request?
5. Story Point chia đều 14,75 dựa trên căn cứ nào?
6. Vì sao 11 tài liệu do Huy và Lộc tạo lại tính cho Dương?

## Tự kiểm lại nhanh

```bash
# trong ViVuViet-frontend-admin: hai lệnh phải in ra cùng một mã
git rev-parse 9835466^:src/api/xe/api/configure-vehicle-seats.ts
git rev-parse 0858a17:src/api/xe/api/configure-vehicle-seats.ts

git shortlog -sn --all --no-merges                     # số commit
git log --all --oneline -i --grep="bàn giao"           # các commit bàn giao
```
