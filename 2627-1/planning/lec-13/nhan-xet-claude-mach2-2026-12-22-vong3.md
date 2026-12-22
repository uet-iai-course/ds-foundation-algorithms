# Nhận xét của Claude CLI (thay Codex): mạch 2 "Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `6c19c1e`; 13 trang (lec13-s02-00, lec13-s02-01, lec13-s02-02, lec13-s02-03, lec13-s02-04, lec13-s02-05, lec13-s02-06, lec13-s02-07, lec13-s02-08, lec13-s02-09, lec13-s02-10, lec13-s02-11, lec13-s02-12).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/2

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Phần giảng đang đúng trần 72 trang (NT-DSFA-15): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Cải tiến và thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1. Không `fragment` ngoài ví dụ chạy tay ngay sau listing.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 13 trang của phần này, đúng thứ tự trình chiếu (lec13-s02-00, lec13-s02-01, lec13-s02-02, lec13-s02-03, lec13-s02-04, lec13-s02-05, lec13-s02-06, lec13-s02-07, lec13-s02-08, lec13-s02-09, lec13-s02-10, lec13-s02-11, lec13-s02-12), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s02-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa mạch 2: Sắp xếp quan hệ lớn hơn bộ nhớ (lec13-s02-00 → lec13-s02-12)

## Kể lại như sinh viên

*Tôi đóng vai sinh viên và chỉ dựa vào ảnh và chữ trên 13 trang. Từ mạch 1 tôi đã biết những điều sau. Một lần truyền tốn t_T = 0,1 ms, một lần định vị tốn t_S = 4 ms (s01-02). Bài toán sắp ngoài sắp theo khóa A, "A: chữ, rồi số", có hình 12 bản ghi với M = 3 (s01-06). Sắp bảng đăng ký học 400 khối qua chỉ mục tốn 41 000 ms, quét liền tốn 44 ms (s01-08).*

### 1. Ý đồ của phần này

Bảng cần sắp lớn hơn bộ nhớ, và sắp qua chỉ mục thì mỗi bản ghi tốn một lần định vị, rất đắt. Trong khi đó đọc khối liền nhau rẻ: 400 khối liền tốn 44 ms, 400 khối rải rác tốn 1 640 ms (s02-02). Cách giải là:
- cắt bảng thành các đoạn M khối, sắp từng đoạn trong bộ nhớ;
- mỗi lượt trộn M − 1 đoạn thành một, tới khi còn một đoạn.

Phần này đi từ thuật ngữ và tính chất, qua ý tưởng có thang số đoạn, mã giả, hai ví dụ chạy tay, tính đúng và chi phí. Cuối cùng áp vào bảng 400 khối: 25 752 ms khi M = 3 và 1 848 ms khi M = 25, so với 41 000 ms qua chỉ mục.

→ **Kể lại được.** Chỉ còn một chỗ phải tự ghép: hệ số 4,1 = t_S + t_T không ghi trên trang (lec13-s02-02).

### 2. Từng thuật toán

**a) Sắp xếp–trộn ngoài bộ nhớ (SẮP-XẾP-NGOÀI, TẠO-ĐOẠN, MỘT-LƯỢT-TRỘN)**

- *Ý tưởng:* sắp từng phần vừa bộ nhớ thành đoạn, rồi trộn nhiều đoạn một lúc để số đoạn giảm theo cấp số nhân.
- *Từng bước:*
  1. Nếu cả bảng vừa bộ nhớ thì sắp một lần rồi dừng.
  2. Ngược lại, đọc M khối liền, sắp, ghi liền thành một đoạn. Lặp tới hết bảng, được D đoạn.
  3. Mỗi lượt chia các đoạn thành nhóm M − 1 đoạn liền nhau (nhóm cuối có thể thiếu), trộn mỗi nhóm thành một đoạn mới.
  4. Khi còn không quá M − 1 đoạn thì trộn lần cuối và chuyển thẳng ra, không ghi đĩa.
- *Vì sao giải được vấn đề:* mỗi lượt đọc ghi cả bảng theo khối, và số đoạn chia cho M − 1 sau mỗi lượt. Hai thang ở s02-03 cho thấy ngay vì sao M = 25 chỉ cần 1 lượt còn M = 3 cần 8 lượt. Cần K ≥ 2 thì số đoạn mới giảm (s02-09).
- *Khác cách trước (qua chỉ mục):* đọc ghi theo khối, mỗi khối vài lần, thay vì mỗi bản ghi một lần định vị.
- *Chỗ hụt:*
  - **Vì sao mỗi khối tốn một lần định vị trong lượt trộn.** Trang mới cho hai gợi ý: cột "Lấy, ghi" ở s02-07 và nhãn "đầu đọc nhảy" ở s02-05. Nhưng trang không cho thấy đoạn mới nằm ở vùng đĩa khác. Tôi lần thử vị trí đầu đĩa theo bảng s02-07 thì gặp chỗ vướng: hai hàng cuối ghi e16 rồi ghi g24 liền nhau, không có lần đọc nào chen giữa. Theo mô hình "khối liền: một lần định vị" (s01-06) thì đây là ghi liền, và tôi đếm được 11 lần định vị chứ không phải 12. Lượt cuối cũng vậy: a14 rồi d7 là hai khối liền của cùng một đoạn. Trang không nói "12" là cách đếm xấu nhất. **Không rút ra được từ trang chiếu (lec13-s02-07, lec13-s02-08, lec13-s02-10).**
  - **Vì sao chi phí "không phụ thuộc thứ tự đầu vào"** (tức tốt nhất = xấu nhất = trung bình). **Không rút ra được từ trang chiếu (lec13-s02-11).**
  - Hàm trộn biết lúc nào là lượt cuối để chuyển thẳng ra bằng cách nào: tôi hiểu được ý bằng lời, nhưng hai lời gọi TRỘN-NHIỀU-ĐƯỜNG ở s02-04 giống hệt nhau (lec13-s02-04, lec13-s02-06).

**b) Trộn nhiều đường (TRỘN-NHIỀU-ĐƯỜNG)**

- *Ý tưởng:* bản ghi nhỏ nhất còn lại luôn là một trong các đầu đoạn; heap giữ các đầu đoạn đó. Câu này tôi phải tự ghép từ Mệnh đề, trang không ghi thành câu ý tưởng.
- *Từng bước:*
  1. Đọc khối đầu mỗi đoạn, vun heap từ bản ghi đầu mỗi đoạn.
  2. Lấy đỉnh heap bỏ vào khối ra. Khối ra đầy thì ghi đĩa, hoặc chuyển thẳng ra ở lượt cuối.
  3. Khối đệm của đoạn vừa lấy mà hết thì đọc khối kế của đoạn đó. Đẩy bản ghi kế của đoạn đó vào heap.
  4. Lặp tới khi heap rỗng, rồi ghi nốt khối ra.

  Bảng s02-07 cho tôi theo dõi trọn 6 bản ghi.
- *Vì sao đúng:* heap luôn giữ bản ghi nhỏ nhất chưa lấy của mỗi đoạn, nên đỉnh heap là nhỏ nhất toàn cục (Mệnh đề s02-06). Kể lại được.
- *Khác TRỘN hai dãy (s01-02):* trộn q dãy một lúc, mỗi dãy chỉ giữ một khối trong bộ nhớ (s02-02 dòng 3, Mệnh đề).
- *Chỗ hụt:*
  - Vì sao cần heap thay vì so q đầu dãy. Ghi chú `O(log(q+1))` cho tôi một con số, nhưng không có gì để so với nó. "q + 1" lại trùng với "q + 1 khối bộ nhớ" ở Mệnh đề, nên tôi tưởng heap có q + 1 phần tử. **Không rút ra được từ trang chiếu (lec13-s02-06).**
  - Vì sao khóa trùng thì heap phải giữ "(khóa, đoạn, bản ghi)", trong khi mã giả đã có (t, i). **Không rút ra được từ trang chiếu (lec13-s02-08).**

### 3. Các công thức chính

| Công thức | Kể lại bằng lời | Trang / chỗ hụt |
|---|---|---|
| D = ⌈b_r/M⌉ | Mỗi lần đọc M khối được một đoạn; đoạn cuối có thể ngắn nên làm tròn lên. | s02-03: kể được. Riêng s02-02 viết "đoạn đầu", dễ đọc thành "đoạn thứ nhất", trong khi s02-03 viết "đoạn ban đầu". |
| p = ⌈log_{M−1} D⌉ | Số lần chia số đoạn cho M − 1 tới khi còn 1, kể cả lượt cuối. | s02-03 (hai thang 134 → 1 và 16 → 1), s02-05 (⌈log₂4⌉ = 2): **kể được**. Thang ghi "÷2" nhưng 67 → 34 là làm tròn lên, trang không nói. |
| Truyền b_r(2p + 1) | Tạo đoạn đọc và ghi cả bảng; p − 1 lượt giữa mỗi lượt đọc và ghi; lượt cuối chỉ đọc. | s02-10, khớp 60 ở s02-05: kể được. Điều kiện "b_r > M" nay đã chặn trường hợp p = 0. |
| Định vị 2⌈b_r/M⌉ + b_r(2p − 1) | Mỗi đoạn hai lần định vị (đọc liền, ghi liền); lượt trộn mỗi khối một lần. | Số học kể được, khớp 44. **Vì sao mỗi khối một lần, và đó là cách đếm xấu nhất, thì không rút ra được từ trang chiếu (lec13-s02-07, lec13-s02-10).** |
| Bộ đếm 24 · 8 → 48 · 32 → 60 · 44 | Số lần truyền, định vị cộng dồn theo pha. | s02-05: có phần cộng thêm và nhãn "đầu đọc nhảy". Ngay tại trang thì chưa biết +8 = 4 đoạn × 2. |
| ms = 0,1 · truyền + 4 · định vị | Đổi số lần ra thời gian. | **Không ghi trên trang (lec13-s02-11).** Chỉ suy ra được nhờ màu xanh/đỏ gạch trùng với s01-08 và phép thử 6 268 × 4 = 25 072. |
| Một lượt khi b_r ≤ M(M − 1), tức M ≥ 21 | Số đoạn ban đầu b_r/M không vượt K = M − 1. | Bất đẳng thức đã có trên trang, đây là tiến bộ. Ý nghĩa "D ≤ K" và phép thử 20 · 19 = 380 < 400 ≤ 420 = 21 · 20 thì phải tự làm (lec13-s02-11). |
| O(log(q+1)) | Chi phí một lần lấy đỉnh. | Chưa có tổng O(n log q) và chưa có phép so với cách so tuyến tính (lec13-s02-06). |

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| s02-01: dòng "Nhắc lại" | **Đã làm** | Tốt, nối được mạch 1. |
| s02-02: lý do cho dòng 1–3 (4,1 = t_S + t_T; vì sao trộn chỉ cần đầu dãy) | Không làm | Dòng 2, 3 vẫn chỉ là khẳng định. |
| s02-03: thêm hàng M = 25 | **Đã làm, tốt** | Hai thang cạnh nhau (8 lượt / 1 lượt) báo trước con số ở s02-11. Chưa ghi nhãn "p: số lượt, kể cả lượt cuối"; hình chật, nhãn "1 lượt" gần sát chân trang. |
| s02-04: nhánh b_r ≤ M | **Đã làm** | Nay mã giả, s02-08 và s02-10 nói cùng một điều. |
| s02-04: tham số đích, chú thích dẫn tới TRỘN-NHIỀU-ĐƯỜNG | Không làm | Ví dụ s02-05 vẫn dùng "trộn 2 đường" như hộp đen. |
| s02-05: lời "vì sao" dưới bộ đếm | Làm một phần | Có "đầu đọc nhảy" cạnh +24 · +24. Chưa có lời cho +8. |
| s02-06: ý tưởng, độ phức tạp | Làm một phần | Có `O(log(q+1))` trong mã giả; Mệnh đề nay gánh luôn bộ nhớ (q + 1 khối) và I/O (mỗi khối đọc một lần). Vẫn thiếu câu ý tưởng và tổng CPU. |
| s02-07: cột "Ghi ra", chú thích c33 → e16 | Làm một phần | Gộp thành cột "Lấy, ghi": đã thấy có lần ghi xen giữa. Chưa có vị trí đầu đĩa, chưa có lời giải thích "12". Lộ thêm chỗ e16, g24 ghi liền (xem trên). |
| s02-08: viết lại cài đặt | Làm một phần | Bỏ "gói đếm". Vẫn mỏng; dòng "Đọc, ghi một khối: một lần định vị" là mô hình chi phí, không phải điểm cài đặt. |
| s02-09: phi ví dụ M = 2, dẫn về bổ đề trộn | Không làm | |
| s02-10: điều kiện p ≥ 1 | **Đã làm** | "Mô hình: b_r > M" xử lý gọn biên âm. |
| s02-10: hình đầu đĩa, bộ nhớ, CPU, tốt/xấu/trung bình | Không làm | "Trực quan. Đọc, ghi xen kẽ…" vẫn chỉ là khẳng định. |
| s02-11: công thức ms, phép thử M ≥ 21, câu cầu nối sang mạch 3 | Làm một phần | Có b_r ≤ M(M − 1). Không có công thức ms, không có câu cầu nối. |
| s02-12: câu luyện công thức | Không làm | |

**Tóm lại**, vòng này sửa sạch hai lỗi nhất quán: nhánh b_r ≤ M và biên p = 0. Thang M = 25 là bổ sung đáng giá. Chỗ hụt số 1 (cơ chế định vị trong lượt trộn) mới được gợi một nửa. Vòng rút gọn của TRỘN-NHIỀU-ĐƯỜNG vẫn thiếu câu ý tưởng. Bước đánh giá vẫn thiếu bộ nhớ, CPU và tốt/xấu/trung bình có lý do.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Ở đâu | Đánh giá |
|---|---|---|
| Bài toán → ví dụ → ứng dụng | s01-06…s01-08, s01-11; nhắc lại ở s02-01 | Đúng quy tắc: ứng dụng nêu một lần ở mạch 1. |
| Tính chất (có chứng minh) | s02-02; dòng 4 được chứng minh bằng thang ở s02-03 | Lệch nhẹ: dòng 2 và 3 không có lý do một dòng. |
| Ý tưởng | s02-03 | Tốt. Công thức p (thuộc bước đánh giá) xuất hiện sớm, nhưng có thang kèm nên chấp nhận được. |
| Mã giả chính, có hàm con có tên | s02-04 | Đủ hàm con. **Lệch:** TRỘN-NHIỀU-ĐƯỜNG được gọi mà hai trang sau mới định nghĩa, và trang không báo trước. Dòng "chuyển thẳng ra, không ghi đĩa" thụt như một câu lệnh, không phải chú thích. Chữ "j" và "L" chạm mép khung. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s02-05 (4 lượt bấm) | Đúng. |
| Thuật toán phụ, vòng rút gọn (ý tưởng, mã giả, độ phức tạp) | s02-06, s02-07 | **Lệch:** thiếu câu ý tưởng; độ phức tạp nằm rải trong chú thích và Mệnh đề. Mệnh đề tính đúng và trang chạy tay s02-07 vượt khuôn rút gọn. s02-07 chỉ đáng giữ nếu nó giải thích luôn "mỗi khối một lần định vị" cho thuật toán chính. |
| Cài đặt | s02-08 | Đúng chỗ nhưng mỏng. Một dòng thuộc mô hình chi phí, thiếu các điểm cài đặt thật. |
| Đánh giá: bất biến | s02-09 | Có khởi tạo / duy trì / kết thúc. Dòng "duy trì" không dẫn về Mệnh đề trộn; thiếu phi ví dụ M = 2. |
| Đánh giá: thời gian, bộ nhớ; tốt/xấu/trung bình | s02-10, s02-11 | I/O đủ và đúng biên. **Thiếu** bộ nhớ (M khối RAM, đĩa tạm cỡ b_r) và CPU. Tốt/xấu/trung bình chỉ có nửa câu ở trang ví dụ s02-11, **sai chỗ** và không có lý do. Chưa nói rõ cách đếm định vị là xấu nhất. |
| Cải tiến | mạch 3 | Hợp quy tắc. Thiếu một câu cầu nối ở s02-11. |
| Bài tập cuối mạch | s02-12 | Có. Chỉ luyện chạy tay, không luyện công thức. |

**Ràng buộc khác:**
- Fragment chỉ có ở s02-05 và s02-07, đều là ví dụ chạy tay ngay sau listing, nên đúng quy tắc.
- Mọi đề xuất dưới đây sửa tại chỗ, **không thêm trang**. Có chỗ trống: s02-06 cột phải, s02-07 dưới bảng, s02-08 và s02-09 nửa dưới, s02-10 dưới dòng "Trực quan".

---

## Vấn đề và đề xuất theo trang

### lec13-s02-02
- Cột phải dòng 1: "rải rác: mỗi khối t_S + t_T = 4,1 ms".
- Dòng 3: "đoạn đã sắp ⇒ bản ghi nhỏ nhất chưa lấy luôn ở đầu đoạn". Câu này cũng là ý tưởng của TRỘN-NHIỀU-ĐƯỜNG, nên s02-06 dẫn ngược về đây được.
- Đổi "đoạn đầu" thành "đoạn ban đầu" ở cả hai dòng, cho khớp s02-03.

### lec13-s02-03
- Ghi dưới công thức: "p: số lượt trộn, kể cả lượt cuối".
- Trên thang M = 3, đổi nhãn mũi tên thành "÷2, làm tròn lên" (hoặc ghi riêng "67 → 34"), để thấy vì sao có dấu ⌈ ⌉.
- Thu nhỏ hình bộ nhớ khoảng 15% để nhãn "1 lượt" không sát chân trang.

### lec13-s02-04
- Đổi dòng lượt cuối thành `TRỘN-NHIỀU-ĐƯỜNG(L, ra thẳng)  ▷ lượt cuối: không ghi đĩa`. Trong MỘT-LƯỢT-TRỘN đổi thành `TRỘN-NHIỀU-ĐƯỜNG(nhóm, đĩa)`.
- Thêm một dòng chú thích: `▷ TRỘN-NHIỀU-ĐƯỜNG: lấy nhỏ nhất trong các đầu đoạn (trang 2.7)`.
- Sửa chữ tràn mép ở "lượt trộn j" và "của L".

### lec13-s02-05
Dưới các phần cộng thêm, thêm chữ nhỏ hiện cùng lượt bấm của hàng tương ứng:
- tạo đoạn: "4 đoạn × (đọc liền + ghi liền)";
- lượt 1: giữ "đầu đọc nhảy", thêm "(xem 2.8)";
- lượt cuối: "chỉ đọc".

### lec13-s02-06 (vòng rút gọn của thuật toán phụ)
Cột phải còn trống, thêm hai khung:
- **Ý tưởng:** "Mỗi đoạn đã sắp, nên nhỏ nhất còn lại là một trong q đầu đoạn. Heap tìm nó với O(log q) phép so, thay vì q − 1."
- **Độ phức tạp:** gom các ý đang rải rác vào một chỗ:
  - I/O: mỗi khối đọc 1 lần, ghi 1 lần (hoặc chuyển thẳng);
  - bộ nhớ: q + 1 khối;
  - CPU: O(n log q).

Đổi chú thích `O(log(q+1))` thành `O(log q)` để không lẫn với q + 1 khối. Rút Mệnh đề thành một dòng "Bổ đề: đầu ra không giảm" để s02-09 dẫn tới.

### lec13-s02-07 (sửa quan trọng nhất)
Đây là ví dụ chạy tay ngay sau listing nên được dùng fragment. Thêm cột **"Đầu đĩa"**, hiện theo từng lượt bấm, cùng một bộ đếm định vị cộng dồn:

| Hàng | Đầu đĩa | Định vị cộng dồn |
|---|---|---|
| 0 | đ1 → đ2 | 2 |
| 1 | → ra → đ1 | 4 |
| 2 | → ra → đ2 | 6 |
| 3 | → ra → đ2 | 8 |
| 4 | → ra → đ1 | 10 |
| 5 | → ra | 11 |
| 6 | ra (liền) | 11 (mô hình tính 12) |

Ghi chú hai chỗ:
- Ô hàng 3: "e16 liền c33 trong đoạn 2, nhưng ghi c33 chen giữa ⇒ đầu đĩa phải nhảy về."
- Ô hàng 6: "e16, g24 ghi liền: đúng ra 11; mô hình xấu nhất tính mỗi khối 1 lần."

Sửa dòng kết thành: "Đọc 6, ghi 6: 12 lần truyền; mô hình tính 12 lần định vị; cả lượt 1: +24 · +24 (2.6)."

Nếu muốn trực quan hơn, đặt dưới bảng một dải đĩa gồm [đoạn 1: a19 | d31 | g24], [đoạn 2: b14 | c33 | e16] và [đoạn mới: 6 ô trống]. Mỗi lượt bấm vẽ thêm một mũi tên nhảy từ vị trí cũ tới khối vừa truy cập.

### lec13-s02-08
Viết lại thành các điểm cài đặt thật:
1. L chỉ lưu (khối đầu, số khối) của mỗi đoạn. Đoạn tạm ghi vào hai vùng đĩa luân phiên theo lượt, nên cần thêm khoảng b_r khối đĩa.
2. Lượt cuối là bộ lặp: chuyển từng bản ghi cho phép toán sau, vì thế không ghi đĩa.
3. Khóa trùng: so (khóa, i), với chỉ số đoạn i đã có trong (t, i). Nhờ vậy thứ tự xác định và sắp ổn định.
4. Nhóm cuối chỉ có 1 đoạn thì vẫn chép, đúng như công thức đang tính.

Chuyển dòng "Đọc, ghi một khối: một lần định vị" sang dòng "Mô hình" của s02-10, kèm chữ "(xấu nhất)".

### lec13-s02-09
- Dòng duy trì: "đoạn mới sắp (bổ đề trộn, 2.7), đủ bản ghi".
- Tách dòng kết thúc thành hai ý:
  - dừng: "K ≥ 2 ⇒ ⌈D/K⌉ < D";
  - hậu điều kiện: "lượt cuối trộn ≤ K đoạn thành một dòng ra đã sắp, phủ r".
- Thêm phi ví dụ: "M = 2 ⇒ K = 1: mỗi nhóm 1 đoạn, số đoạn không giảm, vòng lặp không dừng."

### lec13-s02-10
- Đổi dòng Mô hình thành: "b_r > M (p ≥ 1); một khối đệm mỗi đoạn; lượt trộn: mỗi khối một lần định vị (xấu nhất)".
- Thêm ba dòng dưới "Trực quan":
  - "Bộ nhớ: M khối; đĩa tạm ≈ b_r khối."
  - "CPU: sắp đoạn O(n_r log(M f_r)), trộn O(n_r log K) mỗi lượt."
  - "Tốt nhất = xấu nhất = trung bình (I/O): mỗi lượt đọc ghi trọn b_r khối, không phụ thuộc giá trị khóa." Câu này chuyển từ s02-11 sang.

### lec13-s02-11
- Ghi dưới bảng: "ms = 0,1 · truyền + 4 · định vị (1.8)".
- Đổi câu Nhận xét thành: "Một lượt khi D ≤ K, tức b_r ≤ M(M − 1): 20 · 19 = 380 < 400 ≤ 420 = 21 · 20 ⇒ M ≥ 21."
- Thêm câu cầu nối sang mạch 3: "Định vị chiếm 97% ⇒ mạch 3: đọc theo lô (bớt định vị), chọn thay thế (bớt D)."

### lec13-s02-12
Thêm hai câu luyện công thức, không cần trang mới:
- (b) "Tính D, K, p, số lần truyền và định vị theo 2.11." Đáp số: 4, 2, 2, 60 · 44.
- (c) "Bộ nhớ 4 khối: p bằng mấy?" Đáp số: D = 3, K = 3, p = 1.

---

## Thứ tự ưu tiên sửa

1. **Cơ chế định vị trong lượt trộn** (s02-07 cột "Đầu đĩa"; s02-10 chữ "xấu nhất"). Bảng hiện tại còn để sinh viên đếm ra 11 thay vì 12.
2. **Vòng rút gọn TRỘN-NHIỀU-ĐƯỜNG** (s02-06): câu ý tưởng, khung độ phức tạp, đổi sang O(log q).
3. **Đánh giá đủ** (s02-10): bộ nhớ, CPU, tốt/xấu/trung bình có lý do, chuyển từ s02-11 sang.
4. **Số liệu thiếu nguồn và cầu nối** (s02-11): công thức ms, ý nghĩa D ≤ K, câu sang mạch 3.
5. **Cài đặt và tính đúng** (s02-08, s02-09): điểm cài đặt thật, phi ví dụ M = 2.

## Chấm điểm

- Hai tiêu chí đầu chưa được 9, vì mục Kể lại còn chỗ "không rút ra được" ở s02-07, s02-08, s02-10, s02-11 và s02-06.
- "Liên kết ví dụ–toán" chưa được 9, vì ý 3 còn hụt ở cơ chế định vị và công thức ms.
- So với lần trước, điểm tăng nhờ bản này đã sửa xong hai chỗ không nhất quán (nhánh b_r ≤ M, biên p = 0), thêm thang M = 25 và có công thức b_r ≤ M(M − 1).

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,0 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 8,0 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8,0 |
