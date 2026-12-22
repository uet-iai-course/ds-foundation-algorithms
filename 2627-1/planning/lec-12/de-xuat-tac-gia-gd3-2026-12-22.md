# Bài 12, giai đoạn 3: đề xuất cho tác giả (2026-12-22)

T1–T14 đã được tác giả duyệt và thực hiện (nhật ký yêu cầu hàng 64; T11 bỏ vì không có nguồn). Các mục A1–A8 ở cuối tệp đang chờ.

**Bối cảnh.** Sau sáu vòng chấm độc lập (Claude CLI thay Codex), chưa mạch nào đạt điều kiện dừng là mọi tiêu chí ≥ 9. Điểm vòng 6 (Ý / Hiểu / Dẫn / Trực quan / Liên kết / Cân bằng / Từ LT):

| Mạch | Điểm vòng 6 |
|---|---|
| M1 | 8 / 7,5 / 7 / 8 / 8 / 7 / 6,5 |
| M2 | 8,5 / 8,5 / 9 / 8,5 / 8 / 8,5 / 8,5 |
| M3 | 8,5 / 8,5 / 7,5 / 8,5 / 8 / 7 / 8 |
| M4 | 8 / 8,5 / 7,5 / 8 / 8 / 7,5 / 7,5 |
| M5 | 7,5 / 8 / 7,5 / 8,5 / 8 / 7,5 / 7,5 |
| M6 | 7,5 / 7 / 7 / 7,5 / 7,5 / 6,5 / 6,5 |
| M7 | 7,5 / 8 / 7,5 / 8,5 / 8 / 8 / 7,5 |

Ở mạch 1, điều kiện dừng không xét Hiểu, Trực quan và Từ LT.

Dưới đây là các đề xuất người chấm xin qua nhiều vòng mà quy tắc hiện hành hoặc trần đã dùng hết không cho làm. Mức tăng điểm là ước lượng của người phân loại, không phải số đo.

| # | Đề xuất | Mạch, các vòng đã xin | Quy tắc phải đổi | Chi phí | Ước lượng |
|---|---|---|---|---|---|
| T1 | Đổi dữ liệu ví dụ base [2, 3] thành [2, 4], để ví dụ $k=2$ thật sự loại một định danh, và heap có một ca bị loại | M5, vòng 1–6 (ưu tiên 1 suốt sáu vòng); M7, vòng 4–6 | Không đổi quy tắc. Cần tác giả duyệt việc đổi dữ liệu VD 12.24–12.26 và bài 12.15, 12.18 | 0 trang, khoảng 0 chữ. Sửa đồng bộ ghi chú, bài tập và 6 trang (`s05-04`, `s05-06`, `s07-08`, `s07-09`, `s07-09b`, `s07-09c`) | M5 Ý, Hiểu +0,5–1; M7 Liên kết +0,5 |
| T2 | M3: tách `s03-00b` thành trang "Bài toán" (đầu ra, ví dụ 76766, ứng dụng) và trang "Tính chất" (đặt sau `s03-02`, khi đã có $h$ và $n_B$); hiện dần ba khung ở `s03-03` | M3, vòng 1–6 | NT-DSFA-14 Số trang (70 → 71); P7 cho `s03-03` | +1 trang | M3 Dẫn +0,5–1 |
| T3 | M5: tách `s05-03b` thành "Cài đặt" và "Tính đúng"; thêm hình điểm hòa vốn TRỘN/bitmap; so đọc bitmap 8,2 ms với danh sách 5 000 định danh, khoảng 10 ms | M5, vòng 4–6 | Số trang; trần ghi chú | +1 trang; khoảng +30 chữ ghi chú | M5 Cân bằng, Từ LT +0,5 |
| T4 | M4: trang cải tiến (danh sách lệch kích thước, bắt đầu từ danh sách ngắn nhất, câu chuyển sang mạch 5); hình lưới đường đi cho cận số phép so | M4, vòng 1–6 | Số trang; trần ghi chú; T13 | +1 trang; khoảng +40 chữ ghi chú | M4 Dẫn, Cân bằng, Từ LT +0,5 |
| T5 | M6: thủ tục CHỌN-CẤU-TRÚC và cây quyết định, chạy tay trên các truy vấn mẫu | M6, vòng 1–6 | NT15 (Tổng kết không thêm thuật toán mới); số trang | +1 trang; khoảng +30 chữ ghi chú (§6) | M6 Hiểu, Từ LT +1 |
| T6 | M6: dòng chú giải ký hiệu ($c$, $w$, $q$, $b_i$) và cột ms ở bảng tổng kết `s06-02` | M6, vòng 1–6 | Trần 60 của bảng tổng kết lên 75 | 0 trang | M6 Liên kết, Hiểu +0,5 |
| T7 | M7: con số "heap nhanh hơn trộn lần lượt bao nhiêu". Người chấm ước: $q=32$ thì heap ≲ 15T so với ≈ 16,5T, thay đỉnh ≲ 10T; $q=1000$ thì heap ≲ 27T so với ≈ 500T. Chưa kiểm. Kèm bước cài đặt (heap giữ cặp định danh, chỉ số danh sách; $q$ bộ đệm) và cải tiến (thay đỉnh) cho K-TRONG-Q | M7, vòng 2–6 | Trần ghi chú. Phải kiểm số liệu trước | khoảng +40 chữ ghi chú; 0 trang (đặt ở `s07-09b`) | M7 Liên kết, Cân bằng +0,5 |
| T8 | M7:<br>• Đầu vào/Đầu ra ở `s07-08` (danh sách tăng nghiêm ngặt);<br>• quy tắc tách lá "[a b c d] → [a b] \| [c d], c chép lên" ở `s07-01`;<br>• ý đồ mạch có số ở `s07-00` | M7, vòng 2–6 | Trần 60 cho trang đề nguyên văn, hoặc trần recitation 15 → 16; NT12 (trang tiêu đề mạch không có hình) | +1 trang recitation, hoặc ngoại lệ trần | M7 Ý +0,5–1 |
| T9 | M3: ứng dụng thực tế của băm (chỉ mục băm, phép nối băm, kho khóa–giá trị), có dẫn nguồn | M3, vòng 1–6 | Trần ghi chú | khoảng +20 chữ ghi chú, kèm trang sách; 0 trang nếu đi cùng T2 | M3 Dẫn +0,5 |
| T10 | M1:<br>• hiện dần ở `s01-04b`, `s01-07`;<br>• trang bài tập 12.1 cuối mạch;<br>• câu móc 44 ms / 10 ms trên bìa;<br>• hình khối liền và khối rời ở `s01-06` | M1, vòng 1–6 | P7 cho mạch mở đầu; số trang; NT11 (khung bìa) | +1 trang | M1 Dẫn, Cân bằng +0,5–1 |
| T11 | M2:<br>• lý do chọn bậc $n=20$ (mục khóa ghép khoảng 200 byte);<br>• cách đếm 1 + 10 + 100 nút "từ dưới lên" ở `s02-16`;<br>• phản ví dụ $n=3$ cho thấy vì sao cần $n\ge4$ ở `s02-15`;<br>• điểm dễ sai khi cài đặt ở `s02-13` | M2, vòng 3–6 | Trần ghi chú | khoảng +30 chữ ghi chú; 0 trang | M2 Liên kết +0,5. M2 gần đạt nhất: chỉ còn Dẫn đạt 9 |
| T12 (mới) | M3: bộ nhớ xấu nhất của băm mở rộng. Hai khóa có chung $k$ bit đầu buộc $g\ge k+1$, nên bảng có ít nhất $2^{k+1}$ mục. Thêm ba trường hợp tốt nhất, xấu nhất, trung bình ở `s03-10` | M3, vòng 1–6 | Trần ghi chú | khoảng +25 chữ ghi chú; `s03-10` đang dùng ngoại lệ bảng chi phí | M3 Cân bằng +0,5 |
| T13 (mới) | Trần 50 cho trang tính đúng có áp dụng khi trang có hình không? Cần cho hình "biên" ở `s07-09c` và hình lưới ở `s04-05` | M4, M7, vòng 4–6 | Làm rõ quyết định (b) của tác giả ngày 2026-12-22 | 0 | M4, M7 Cân bằng +0,5 |
| T14 (mới) | Ứng dụng thực tế và câu tự kiểm cho K-TRONG-Q (máy tìm kiếm; nối về truy vấn Finance ở mạch 6) | M7, vòng 6 | Trần ghi chú; số trang recitation | khoảng +20 chữ ghi chú, hoặc +1 trang | M7 Dẫn +0,5 |

**Nếu tác giả chỉ duyệt một ít mục:**
- T1 không tốn trang hay chữ, và M5 đã xin suốt sáu vòng.
- T5 + T6 gỡ chỗ thấp nhất của bài (M6 Cân bằng, Từ LT 6,5).
- T2 + T4 nâng Dẫn dắt của M3 và M4.

## Mục chờ tác giả từ các giai đoạn trước

- Xác nhận quy tắc tạm "Mật độ trang listing" (NT-DSFA-14): chữ trong khối mã giả giới hạn theo dòng, không tính vào NT17.
- Phân biệt chỉ mục chính (primary) và chỉ mục phân cụm (clustering) trong ghi chú: người soạn bác ở vòng rà ghi chú, chờ tác giả.

## Sau đợt T1–T14 (vòng chấm 7, 2026-12-22)

Điểm vòng 7 tăng ở mọi mạch trừ M2 (giữ nguyên). Mạch thấp nhất vẫn là M6, ở tiêu chí Cân bằng trực giác–chứng minh (6,5). Các mục dưới đây không làm được trong trần hiện tại, hoặc cần tác giả quyết định.

| # | Đề xuất | Mạch đã xin (vòng) | Quy tắc hoặc trần phải đổi | Chi phí |
|---|---|---|---|---|
| A1 | **Mã trên trang chiếu.** Người chấm M2, M3, M4 coi việc bỏ mã ở bước cài đặt (quyết định N9: bảng "điểm cần lưu ý", mã để ở ghi chú và gói thực hành) là chỗ lùi. M4 vòng 7 ghi "làm ngược hướng". Họ đề nghị 8–10 dòng mã kèm cột "dễ sai". Đề nghị tác giả chốt: giữ N9, hay cho phép một đoạn mã ngắn ở trang cài đặt của thuật toán chính | M2 (3–7), M3 (6–7), M4 (7) | NT-DSFA-14 bước 7 | 0 trang; mật độ trang listing (quy tắc tạm chưa xác nhận) |
| A2 | M6: trang `s06-01b` thành bảng so sánh có cột bảng (4 khối / 400 khối) và cột "≤ 10 ms" tách khỏi "Chọn", để nói ra bài học "bảng nhỏ thì quét"; `s06-01a` thêm mã giả CHỌN-CẤU-TRÚC cạnh cây | M6 (6–7) | Xếp `s06-01b` vào loại trang so sánh, trần 60 thay cho 40 (NT17 đã cho 60 với trang so sánh) | 0 trang |
| A3 | M7: trang "Cải tiến: thay đỉnh" (ý tưởng, mã giả, chi phí $2\lfloor\log_2q\rfloor+2$); `s07-09c` hiện dần theo hàng, thêm hàng "xuất theo thứ tự tăng" và hình "biên" | M7 (2–7) | Trần recitation 16 → 17; P7 cho trang tính đúng của recitation | +1 trang; khoảng 30 chữ bài tập |
| A4 | M4: thuật toán phụ "tìm nhị phân từng định danh" ở `s04-05b` có câu ý tưởng và mã giả (vòng rút gọn); hiện dần ở `s04-00b` và `s04-05` | M4 (6–7) | Trần 75 → 76, hoặc cho `s04-05b` trần 40 khi có hình; P7 cho mạch 4 | +1 trang hoặc ngoại lệ trần |
| A5 | M5: `s05-01` có đủ bài toán, ứng dụng (phân tích dữ liệu, §24.3, tr. 1184) và tính chất "mỗi cột một bit 1"; thêm ĐẾM (đếm bit 1) và bộ nhớ ở trang đánh giá | M5 (1–7; `s05-01` chưa đổi qua nhiều vòng) | Trần 75 → 76 (tách `s05-01`); khoảng +15 chữ ghi chú cho ĐẾM | +1 trang |
| A6 | M1: thứ tự cuối mạch ("Vấn đề trung tâm" trước bài tập 12.1, để bài tập đứng cuối như NT-DSFA-14); câu tự kiểm trên lớp ($b_r$ nhỏ nhất để tìm nhị phân thắng quét là 330; "Finance hoặc lương 80 000": khối 1, 3, 4) | M1 (7) | NT11 đặt "Vấn đề trung tâm" ở cuối mạch mở đầu; đổi thứ tự cần tác giả. Câu tự kiểm cần +1 trang hoặc trần 60 → 70 cho `s01-11` | 0 hoặc +1 trang |
| A7 | M2: lý do chọn bậc $n=20$. Ghi chú không có, người chấm vẫn xin (vòng 3–7). Nếu muốn, tác giả cho một giả thiết kích thước mục (khóa và con trỏ) để suy ra $n$ từ khối 4 KB | M2 (3–7) | Trần ghi chú (khoảng +20 chữ) | 0 trang |
| A8 | Băm lại cả tệp ở `s03-03` và ghi chú dòng 1004 ghi "$2\cdot400$". Bảng băm tĩnh của `takes` có 480 thùng, nên chính xác hơn là "≥ $2\cdot400$" hoặc dùng 480. Sửa ghi chú trước rồi deck theo (NT3) | M3 (7) | không (sửa nhỏ ghi chú, cần duyệt) | +1 chữ ghi chú |

**Nếu chỉ duyệt một ít:**
- A1 quyết định hướng cho ba mạch.
- A2 không tốn trang và nhắm đúng chỗ thấp nhất (M6).
- A3 và A5 gỡ các mục người chấm M7, M5 đã xin nhiều vòng.
