# Nhận xét của Claude CLI (thay Codex): mạch 2 "Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `7f41a9d` cộng thay đổi chưa commit; 13 trang (lec13-s02-00, lec13-s02-01, lec13-s02-02, lec13-s02-03, lec13-s02-04, lec13-s02-05, lec13-s02-06, lec13-s02-07, lec13-s02-08, lec13-s02-09, lec13-s02-10, lec13-s02-11, lec13-s02-12).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-22-vong3.md`.
- Điểm: Ý đồ của mạch 8,8; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,8; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

*Tôi đóng vai sinh viên và chỉ dựa vào ảnh và chữ trên 13 trang. Từ mạch 1 tôi đã biết mấy điều. Chi phí tính bằng b·t_T + S·t_S, với t_T = 0,1 ms và t_S = 4 ms (s01-02). Mô hình "khối liền: một lần định vị" và hình 12 bản ghi với M = 3 có ở s01-06. Sắp bảng đăng ký học 400 khối qua chỉ mục tốn 41 000 ms, còn quét liền tốn 44 ms (s01-08).*

### 1. Ý đồ của phần này

Bảng cần sắp lớn hơn bộ nhớ. Sắp qua chỉ mục thì mỗi bản ghi tốn một lần định vị, nên rất chậm. Đọc khối liền thì rẻ: 400 khối liền tốn 44 ms, còn 400 khối rải rác tốn 400 · (t_S + t_T) = 1 640 ms (s02-02). Cách giải gồm hai bước:
- cắt bảng thành các đoạn M khối và sắp từng đoạn trong bộ nhớ;
- mỗi lượt trộn M − 1 đoạn thành một, lặp tới khi còn một đoạn.

Phần này đi theo thứ tự: thuật ngữ, tính chất, ý tưởng có thang số đoạn, mã giả, hai ví dụ chạy tay, cài đặt, tính đúng, chi phí. Cuối cùng áp vào bảng 400 khối: M = 3 tốn 25 752 ms, M = 25 tốn 1 848 ms, so với 41 000 ms qua chỉ mục.

→ **Kể lại được trọn vẹn.** Chỗ hụt lần trước ("4,1 từ đâu ra") đã được lấp, vì s02-02 nay ghi rõ (t_S + t_T).

### 2. Từng thuật toán

**a) Sắp xếp–trộn ngoài bộ nhớ (SẮP-XẾP-NGOÀI, TẠO-ĐOẠN, MỘT-LƯỢT-TRỘN)**

- *Ý tưởng:* sắp từng phần vừa bộ nhớ thành đoạn. Sau đó trộn nhiều đoạn một lúc, để số đoạn giảm theo cấp số nhân.
- *Từng bước:*
  1. Nếu cả bảng vừa bộ nhớ thì sắp một lần rồi dừng.
  2. Nếu không, đọc M khối liền, sắp, rồi ghi liền thành một đoạn. Lặp tới hết bảng, được D đoạn.
  3. Khi còn hơn M − 1 đoạn, mỗi lượt chia các đoạn thành nhóm M − 1 đoạn liền nhau (nhóm cuối có thể ít hơn). Mỗi nhóm trộn thành một đoạn mới.
  4. Khi còn không quá M − 1 đoạn thì trộn lần cuối và chuyển thẳng ra, không ghi đĩa.
- *Vì sao giải được vấn đề:*
  - Mỗi lượt đọc ghi cả bảng theo khối, nên mỗi khối chỉ được đụng tới vài lần.
  - Sau mỗi lượt, số đoạn chia cho M − 1. Hai thang ở s02-03 (134 → 1 qua 8 lượt; 16 → 1 qua 1 lượt) cho thấy ngay vì sao bộ nhớ lớn hơn thì ít lượt hơn.
  - Cần K ≥ 2 thì số đoạn mới giảm. Với M = 2 thì ⌈D/1⌉ = D, số đoạn đứng yên (s02-09).
- *Khác cách qua chỉ mục:* đọc ghi theo khối, mỗi khối vài lần, thay vì mỗi bản ghi một lần định vị.
- *Vì sao lượt trộn tốn một lần định vị mỗi khối:* lần này tôi ghép lại được.
  - Hình s02-03 vẽ "đoạn mới" ở một vùng đĩa riêng, bên phải.
  - Bảng s02-07 cho thấy lấy-ghi và nạp xen kẽ nhau.
  - Dòng kết ở s02-07 nói rõ "12 định vị" là **mô hình xấu nhất**. Vì vậy lúc tôi đếm ra 11 (vì e16 và g24 được ghi liền nhau), tôi hiểu 12 là chặn trên chứ không phải con số sai.
  - Tuy vậy, trang không vẽ đầu đĩa nhảy ra sao ở từng bước. Phải ghép ba trang mới ra.
- *Chỗ hụt:*
  - **Tốt nhất, xấu nhất, trung bình.** s02-11 viết "Không phụ thuộc thứ tự đầu vào", còn s02-07 viết "mô hình xấu nhất". Hai câu đặt cạnh nhau làm tôi lúng túng. Nếu 12 là xấu nhất và thực tế có thể là 11, thì số định vị *có* phụ thuộc cách khóa đan xen, tức là phụ thuộc đầu vào. Trang không tách hai ý: số lần truyền không đổi, còn số định vị chỉ được chặn trên. **Không rút ra được từ trang chiếu (lec13-s02-10, lec13-s02-11).**
  - **Bộ nhớ và đĩa tạm** thuật toán chính cần, và **chi phí CPU**. **Không rút ra được từ trang chiếu (lec13-s02-10).**
  - **Hàm trộn biết lúc nào là lượt cuối để chuyển thẳng ra bằng cách nào.** Hai lời gọi TRỘN-NHIỀU-ĐƯỜNG ở s02-04 vẫn giống hệt nhau, chỉ khác dòng chú thích. Tôi hiểu được ý bằng lời, nhưng mã giả không thể hiện (lec13-s02-04, lec13-s02-06).

**b) Trộn nhiều đường (TRỘN-NHIỀU-ĐƯỜNG)**

- *Ý tưởng:* các đoạn đều đã sắp, nên bản ghi nhỏ nhất còn lại luôn nằm ở một đầu đoạn. Heap giữ các đầu đoạn đó. Câu này nay có ngay dòng 2 của mã giả, dưới dạng chú thích "▷ đoạn đã sắp ⇒ nhỏ nhất ở một đầu đoạn".
- *Từng bước:*
  1. Đọc khối đầu của mỗi đoạn và vun heap.
  2. Lấy đỉnh heap bỏ vào khối ra. Khối ra đầy thì ghi đĩa, hoặc chuyển thẳng ra ở lượt cuối.
  3. Nếu khối đệm của đoạn vừa lấy đã hết thì đọc khối kế của đoạn đó. Đẩy bản ghi kế của đoạn đó vào heap.
  4. Lặp tới khi heap rỗng, rồi ghi nốt khối ra.

  Bảng s02-07 cho tôi theo dõi trọn 6 bản ghi.
- *Vì sao đúng:* heap luôn giữ bản ghi nhỏ nhất chưa lấy của mỗi đoạn, nên đỉnh heap là nhỏ nhất toàn cục (Mệnh đề s02-06).
- *Khác TRỘN hai dãy (s01-02):* trộn q dãy một lúc, và mỗi dãy chỉ giữ một khối trong bộ nhớ.
- *Chỗ hụt:*
  - **Vì sao cần heap thay vì dò lần lượt q đầu dãy.** `O(log(q+1))` không có gì để so cùng. "q + 1" lại trùng với "q + 1 khối bộ nhớ" ngay bên phải, nên tôi tưởng heap có q + 1 phần tử. **Không rút ra được từ trang chiếu (lec13-s02-06).**
  - **Vì sao khóa trùng thì heap phải giữ "(khóa, đoạn, bản ghi)"**, trong khi mã giả đã có (t, i). **Không rút ra được từ trang chiếu (lec13-s02-08).**
  - Khung viền đậm ở cột "Lấy, ghi" và ô nạp đầu tiên (s02-07) không có chú giải. Tôi không biết khung đánh dấu điều gì: lần ghi? lần truy cập đĩa? Nếu là lần truy cập đĩa thì sao các ô nạp d31, c33… không có khung?

### 3. Các công thức chính

| Công thức | Kể lại bằng lời | Trang / chỗ hụt |
|---|---|---|
| D = ⌈b_r/M⌉ | Mỗi lần đọc M khối được một đoạn. Đoạn cuối có thể ngắn nên làm tròn lên. | s02-03: kể được. s02-02 còn viết "đoạn đầu" (hai dòng), dễ đọc nhầm thành "đoạn thứ nhất". |
| p = ⌈log_{M−1} D⌉ | Số lần chia số đoạn cho M − 1 tới khi còn 1, kể cả lượt cuối. | s02-03 nay có nhãn "p: số lượt trộn, kể cả lượt cuối"; s02-05 có ⌈log₂4⌉ = 2. **Kể được.** Thang ghi "÷2" nhưng 67 → 34, 17 → 9 là làm tròn lên, trang không nói. |
| 400 · (t_S + t_T) = 400 · 4,1 = 1 640 | Mỗi khối rải rác tốn một lần định vị cộng một lần truyền. | s02-02: **kể được** (đã sửa). |
| Truyền b_r(2p + 1) | Tạo đoạn đọc và ghi cả bảng. Mỗi lượt giữa (p − 1 lượt) đọc và ghi cả bảng. Lượt cuối chỉ đọc. | s02-10, khớp 60 ở s02-05: kể được. |
| Định vị 2⌈b_r/M⌉ + b_r(2p − 1) | Tạo đoạn: mỗi đoạn hai lần định vị (đọc liền, ghi liền). Lượt trộn: mỗi khối một lần. | Kể được, khớp 44. Chữ "xấu nhất" có ở s02-07 nhưng **chưa có ở dòng Mô hình của s02-10**, nơi công thức được đưa ra. |
| Bộ đếm 24 · 8 → 48 · 32 → 60 · 44 | Số lần truyền và định vị cộng dồn theo pha. | s02-05: +24 · +24 có "đầu đọc nhảy", +12 · +12 có "lượt cuối: chỉ đọc" (mới). Riêng +8 = 4 đoạn × 2 thì phải đợi tới s02-10. |
| T = 0,1 b + 4 S | Đổi số lần truyền và định vị ra mili giây. | s02-11: **kể được** (mới thêm; b, S đã có từ s01-02). |
| 20 · 19 = 380 < 400 ≤ 420 = 21 · 20 | M = 20 chưa đủ một lượt, M = 21 đủ. | Kể được nhưng phải tự nối: bất đẳng thức đứng chung dòng với T, ở **trên** câu Nhận xét mà nó chứng minh. Ý nghĩa "D ≤ K" không ghi (lec13-s02-11). |
| K ≥ 2: ⌈D/K⌉ < D; M = 2: ⌈D/1⌉ = D | Có ít nhất 2 đường thì số đoạn giảm; 1 đường thì đứng yên. | s02-09: kể được (phi ví dụ mới thêm), dù chưa có chữ "không dừng". |
| O(log(q+1)) | Chi phí một lần lấy đỉnh. | Chưa có tổng CPU, chưa có cách so. Dễ lẫn với q + 1 khối (lec13-s02-06). |

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| s02-02: 4,1 = t_S + t_T | **Đã làm, tốt** | Phép tính 400 · (t_S + t_T) = 400 · 4,1 đọc thẳng được. |
| s02-02: lý do "trộn chỉ cần đầu dãy"; đổi "đoạn đầu" → "đoạn ban đầu" | Không làm | Lý do nay nằm ở chú thích dòng 2 của s02-06. s02-02 vẫn chỉ khẳng định; "đoạn đầu" vẫn còn ở hai dòng. |
| s02-03: nhãn p, "÷2 làm tròn lên", thu hình | Làm một phần | Có nhãn "p: số lượt trộn, kể cả lượt cuối", tốt. Chưa có chỗ làm tròn. Nhãn "1 lượt" vẫn sát chân trang. |
| s02-04: tham số đích; chú thích dẫn tới TRỘN-NHIỀU-ĐƯỜNG; chữ tràn mép | Làm một phần | Có chú thích "▷ nhỏ nhất trong các đầu đoạn". Dòng "lượt cuối" nay rõ là chú thích (có ▷). Chưa có tham số đích. Chữ "j" trong "lượt trộn j" vẫn không có biến tương ứng trong mã. |
| s02-05: lời dưới bộ đếm | Làm phần lớn | Có "lượt cuối: chỉ đọc". Chưa có lời cho +8. |
| s02-06: câu ý tưởng, khung độ phức tạp, O(log q) | Làm một phần | Câu ý tưởng đặt thành chú thích dòng 2, đúng chỗ. Vẫn để O(log(q+1)), chưa có CPU tổng, độ phức tạp vẫn rải ở ba chỗ. |
| s02-07: cột "Đầu đĩa", lời giải thích "12" | Làm một phần | Câu kết "Đọc 6, ghi 6 xen kẽ: 12 định vị, mô hình xấu nhất" gỡ được mâu thuẫn 11/12. Chưa có hình đầu đĩa. Lộ thêm khung viền đậm không chú giải. |
| s02-08: viết lại thành điểm cài đặt thật | **Không làm** | Trang giữ nguyên bốn dòng. Ba dòng lặp lại mã giả hoặc mô hình chi phí. |
| s02-09: dẫn về Mệnh đề; phi ví dụ M = 2 | Làm một phần | Có phi ví dụ M = 2 dạng công thức, tốt. Dòng duy trì chưa dẫn về Mệnh đề s02-06. |
| s02-10: "xấu nhất", bộ nhớ, CPU, tốt/xấu/trung bình | **Không làm** | Trang giữ nguyên. Đây là bước lệch trình tự lớn nhất còn lại. |
| s02-11: công thức ms, phép thử M ≥ 21, cầu nối | Làm phần lớn | Có T = 0,1b + 4S và 380 < 400 ≤ 420, tốt. Nhưng hai thứ ghép chung một dòng, không có lời. Trang nay quá chật: tiêu đề chạm mũi tên điều hướng, dòng Nhận xét sát chân trang. Câu cầu nối không thêm, chấp nhận được vì s03-00 đã mở bằng "Bớt lần định vị…". |
| s02-12: câu luyện công thức | Không làm | |

**Tóm lại.** Vòng này lấp gọn các lỗ "số từ đâu ra": 4,1, công thức ms, ngưỡng M ≥ 21, nhãn p, chữ "mô hình xấu nhất". Câu ý tưởng của thuật toán phụ cũng đã vào mã giả. Hai trang không được chạm tới là **s02-08 (cài đặt)** và **s02-10 (đánh giá)**. Riêng chữ "mô hình xấu nhất" ở s02-07, khi đi cùng câu "không phụ thuộc thứ tự đầu vào" ở s02-11, lại sinh ra một chỗ mâu thuẫn mới cần gỡ ở s02-10.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Ở đâu | Đánh giá |
|---|---|---|
| Bài toán → ví dụ → ứng dụng | s01-06…s01-08, s01-11; nhắc lại ở s02-01 | Đúng quy tắc: ứng dụng nêu một lần ở mạch 1. |
| Tính chất (có chứng minh) | s02-02 | Dòng 1 nay có phép tính, dòng 4 được chứng minh bằng thang ở s02-03. **Lệch nhẹ:** dòng 3 ("một khối mỗi dãy") không có lý do, dù lý do đã nằm sẵn ở s02-06. |
| Ý tưởng | s02-03 | Tốt. Công thức p (thuộc phần đánh giá) đứng trước hình, nhưng có thang kèm nên chấp nhận được. |
| Mã giả chính, hàm con có tên | s02-04 | Đủ hàm con, có trường hợp biên. **Lệch nhẹ:** gọi TRỘN-NHIỀU-ĐƯỜNG trước khi định nghĩa (hai trang sau), và hai lời gọi không phân biệt đích ghi. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s02-05 | Đúng. |
| Thuật toán phụ, vòng rút gọn | s02-06 (mã giả, Mệnh đề), s02-07 (chạy tay) | Ý tưởng: có, dạng chú thích. Mã giả: có. **Độ phức tạp chưa gom thành một chỗ**, đang rải ở chú thích, dòng cuối mã giả và Mệnh đề. s02-07 vượt khuôn rút gọn. Nó đáng giữ vì là chỗ duy nhất cho thấy đọc ghi xen kẽ, nhưng nên làm rõ vai trò đó (xem đề xuất). |
| Cài đặt | s02-08 | **Lệch về nội dung:** đúng chỗ nhưng không chứa điểm cài đặt nào mới. Dòng 2 là mô hình chi phí; dòng 3, 4 lặp mã giả. |
| Đánh giá: bất biến | s02-09 | Có khởi tạo / duy trì / kết thúc và phi ví dụ M = 2. Dòng duy trì chưa dẫn về Mệnh đề trộn. |
| Đánh giá: thời gian, bộ nhớ; tốt/xấu/trung bình | s02-10, s02-11 | Có I/O. **Thiếu** bộ nhớ (M khối, đĩa tạm cỡ b_r) và CPU. Tốt/xấu/trung bình chỉ có nửa câu, **sai chỗ** (trang ví dụ s02-11), **không có lý do**, và nay mâu thuẫn bề mặt với "mô hình xấu nhất" ở s02-07. |
| Cải tiến | mạch 3 | Đúng quy tắc. |
| Bài tập cuối mạch | s02-12 | Có, nhưng chỉ luyện chạy tay. |

**Ràng buộc khác:**
- Fragment chỉ có ở s02-05 và s02-07, đều là ví dụ chạy tay ngay sau listing: đúng quy tắc.
- Mọi đề xuất dưới đây sửa tại chỗ, **không thêm trang**, nên tổng vẫn 72 trang. Chỗ trống còn nhiều:
  - s02-06: cột phải, dưới Mệnh đề;
  - s02-07: dưới dòng kết;
  - s02-08: nửa phải và nửa dưới;
  - s02-09: dưới công thức;
  - s02-10: dưới dòng "Trực quan".
- s02-11 thì ngược lại: phải **bớt** chữ.

---

## Vấn đề và đề xuất theo trang

### lec13-s02-02
- Dòng 2 và 4: đổi "đoạn đầu" thành "đoạn ban đầu", cho khớp chú thích (1) ở s02-03.
- Dòng 3, cột phải: "đoạn đã sắp ⇒ nhỏ nhất chưa lấy ở đầu đoạn ⇒ một khối mỗi dãy". Chú thích ở dòng 2 của s02-06 sẽ thành lời nhắc lại tính chất này, và trình tự tính chất → thuật toán khép kín.

### lec13-s02-03
- Thêm một nhãn nhỏ dưới cặp 67 → 34: "làm tròn lên", hoặc đổi mọi nhãn mũi tên thành "⌈÷2⌉". Đây là lý do có dấu ⌈ ⌉ trong công thức p.
- Thu hình bộ nhớ khoảng 10–15% để nhãn "1 lượt" rời khỏi chân trang.

### lec13-s02-04
- Thêm tham số đích. Trong SẮP-XẾP-NGOÀI: `TRỘN-NHIỀU-ĐƯỜNG(L, RA)  ▷ lượt cuối: chuyển thẳng, không ghi đĩa`. Trong MỘT-LƯỢT-TRỘN: `TRỘN-NHIỀU-ĐƯỜNG(nhóm, ĐĨA)`.
- Ở s02-06, sửa chữ ký thành `TRỘN-NHIỀU-ĐƯỜNG(L₁, …, L_q, đích)` và dòng "khối ra đầy: gửi tới đích". Khi đó dòng 4 của s02-08 thành thừa (xem dưới).
- Đổi `▷ lượt trộn j` thành `▷ một lượt trộn`, vì mã không có biến j. Nếu giữ j thì thêm `j ← j + 1`. Lưu ý chữ "lượt j" còn xuất hiện ở s02-09 và s02-10, nên sửa đồng bộ.

### lec13-s02-05
- Dưới "+24 · +8", thêm chữ nhỏ "4 đoạn × (đọc liền + ghi liền)", hiện cùng lượt bấm của hàng tạo đoạn. Khi đó cả ba phần cộng thêm đều có lời.

### lec13-s02-06 (vòng rút gọn của thuật toán phụ)
- Đổi chú thích `O(log(q+1))` thành `O(log q)`: heap có q phần tử, và như thế không lẫn với "q + 1 khối".
- Gom độ phức tạp thành một khung ở cột phải, ngay dưới Mệnh đề. Bỏ dòng cuối của mã giả "▷ bộ nhớ q + 1 khối; mỗi khối đọc một lần" và rút Mệnh đề còn ý "đầu ra không giảm". Khung gồm:
  - **I/O:** mỗi khối đọc 1 lần, ghi 1 lần (lượt cuối: không ghi).
  - **Bộ nhớ:** q khối vào + 1 khối ra = q + 1. Đặt cạnh hình s02-03: K + 1 = M.
  - **CPU:** O(n log q) phép so. Dò tuần tự q đầu đoạn thì tốn O(n · q); với q = 24 (M = 25), heap tốn khoảng 5 phép so mỗi bản ghi thay vì 23.

### lec13-s02-07
- **Khung viền đậm:** nếu là dấu vết của hiệu ứng "ô đang xét" thì bỏ ở trạng thái cuối. Nếu cố ý đánh dấu truy cập đĩa thì phải đóng khung *mọi* ô có I/O (cả các ô nạp d31, c33, e16, g24) và thêm chú giải "viền đậm: một lần truy cập đĩa".
- **Thêm cột "Đĩa"** (vẫn là fragment của ví dụ chạy tay nên được phép), hiện cùng từng hàng, kèm bộ đếm định vị cộng dồn:

  | Hàng | Đĩa | Định vị (mô hình) |
  |---|---|---|
  | nạp đầu | đọc Đ1, đọc Đ2 | 2 |
  | a19 | ghi Ra, đọc Đ1 | 4 |
  | b14 | ghi Ra, đọc Đ2 | 6 |
  | c33 | ghi Ra, đọc Đ2 | 8 |
  | d31 | ghi Ra, đọc Đ1 | 10 |
  | e16 | ghi Ra | 11 |
  | g24 | ghi Ra (liền khối trước) | 12 (thực tế 11) |

- Đổi dòng kết thành: "Đọc 6, ghi 6 xen kẽ: 12 lần truyền. Mô hình tính 12 lần định vị (xấu nhất); ở đây e16, g24 ghi liền nên thực tế 11." Ý "xấu nhất" khi đó có lý do ngay trên trang và chuẩn bị cho câu tốt/xấu/trung bình ở s02-10.

### lec13-s02-08 (sửa thứ hai về độ quan trọng)
Trang này không đổi qua hai vòng và chỉ dùng nửa trái. Đề xuất viết lại thành các điểm cài đặt thật:
1. **Lưu đoạn:** L chỉ giữ (khối đầu, số khối) của mỗi đoạn. Đoạn mới ghi vào vùng đĩa khác với đoạn cũ, hai vùng luân phiên qua các lượt, nên cần khoảng b_r khối đĩa tạm.
2. **Lượt cuối:** cài thành bộ lặp. Mỗi lần phép toán sau xin một bản ghi thì lấy một đỉnh heap. Nhờ vậy không cần ghi đĩa; đây là đích RA ở s02-04.
3. **Khóa trùng:** heap so theo cặp (khóa, i), với i là số hiệu đoạn đã có sẵn trong (t, i) của mã giả. Lý do: thứ tự lấy ra xác định, bản ghi cùng khóa giữ thứ tự đoạn, tức sắp ổn định.
4. **Nhóm cuối chỉ một đoạn:** cài đặt có thể giữ nguyên, không chép, để bớt 2 × (số khối đoạn đó) lần truyền. Công thức ở s02-10 tính như có chép, nên công thức là chặn trên.

Dòng "Đọc, ghi một khối: một lần định vị" chuyển sang dòng Mô hình của s02-10. Hai dòng "b_r ≤ M" và "Lượt cuối" bỏ, vì mã giả đã có.

### lec13-s02-09
- Dòng duy trì: "đoạn mới sắp (Mệnh đề trộn, s02-06), đủ bản ghi".
- Sau công thức M = 2, thêm vài chữ: "⇒ số đoạn không giảm, vòng lặp không dừng; vì thế đầu vào đòi M ≥ 3 (s02-04)".

### lec13-s02-10 (sửa quan trọng nhất)
- Dòng Mô hình: "b_r > M; một khối đệm mỗi đoạn; lượt trộn: mỗi khối một lần định vị (**xấu nhất**, s02-07: thực tế 11 ≤ 12)".
- Thêm ba dòng dưới "Trực quan", trang còn đủ chỗ:
  - **Bộ nhớ:** M khối (M − 1 vào, 1 ra); đĩa tạm khoảng b_r khối.
  - **CPU:** tạo đoạn O(n_r log(M f_r)), mỗi lượt trộn O(n_r log K), tổng O(n_r log n_r).
  - **Tốt nhất, xấu nhất, trung bình:**
    - Số lần truyền và số lượt *bằng nhau mọi đầu vào*, vì D và p chỉ phụ thuộc b_r và M.
    - Số định vị: công thức là xấu nhất; thực tế bớt được khi lấy-ghi liền nhau, tùy cách khóa đan xen.
- Câu này thay cho "Không phụ thuộc thứ tự đầu vào" đang ở s02-11, và gỡ mâu thuẫn với s02-07.

### lec13-s02-11
Trang đang quá chật: tiêu đề chạm mũi tên điều hướng, dòng Nhận xét gần chạm chân trang. Đề xuất:
- Tách dòng công thức đang ghép:
  - "T = 0,1 b + 4 S" thành chú thích ngay dưới bảng: "ms: T = 0,1 · truyền + 4 · định vị".
  - Bất đẳng thức chuyển vào câu Nhận xét: "Một lượt khi D ≤ K, tức b_r ≤ M(M − 1). M = 20: 380 < 400, chưa đủ; M = 21: 400 ≤ 420, đủ."
- Bỏ "Không phụ thuộc thứ tự đầu vào" (đã chuyển sang s02-10).
- Thu chiều cao biểu đồ khoảng 15%.
- Giữ "Định vị chiếm 97% khi M = 3": đây là cầu nối tự nhiên sang s03-00 ("Bớt lần định vị bằng lô…").

### lec13-s02-12
Thêm hai câu luyện công thức, cùng trang:
- (b) "Tính D, K, p, số lần truyền và định vị theo s02-10." Đáp số: 4, 2, 2; 60 · 44, trùng ví dụ s02-05, nên tự kiểm được.
- (c) "Bộ nhớ bốn khối: D, K, p, truyền, định vị?" Đáp số: 3, 3, 1; 36 · 18. Thấy được thêm một khối bộ nhớ bớt một lượt.

---

## Thứ tự ưu tiên sửa

1. **s02-10, đánh giá cho đủ:** chữ "xấu nhất" ở dòng Mô hình; bộ nhớ, CPU; tốt/xấu/trung bình có lý do, chuyển từ s02-11 sang. Việc này gỡ luôn mâu thuẫn "mô hình xấu nhất" và "không phụ thuộc đầu vào".
2. **s02-08, cài đặt thật:** đĩa tạm, bộ lặp lượt cuối, khóa trùng (khóa, i), nhóm một đoạn.
3. **s02-06, vòng rút gọn:** khung độ phức tạp gom một chỗ, O(log q), so với dò tuần tự.
4. **s02-07:** cột "Đĩa" với bộ đếm định vị; xử lý khung viền đậm không chú giải.
5. **s02-11:** tách dòng công thức ghép, bớt chữ để hết chật.
6. Các sửa nhỏ: s02-02 ("đoạn ban đầu", lý do dòng 3), s02-03 (làm tròn lên), s02-04 (tham số đích, chữ "j"), s02-05 (+8), s02-09 (dẫn Mệnh đề), s02-12 (câu luyện công thức).

## Chấm điểm

- Phần 1 và phần 3 của mục Kể lại nay gần như làm được trọn từ mặt trang: 4,1, công thức ms, ngưỡng M ≥ 21, nhãn p đều đã có.
- Phần 2 còn ba chỗ "không rút ra được": tốt/xấu/trung bình (s02-10, s02-11), bộ nhớ và CPU (s02-10), lý do dùng heap và cặp khóa (s02-06, s02-08). Vì vậy hai tiêu chí đầu chưa được 9.
- "Liên kết ví dụ–toán" tăng rõ, nhưng còn chỗ làm tròn trên thang và O(log(q+1)), nên chưa được 9.
- "Mạch dẫn dắt" và "Từ lý thuyết đến thuật toán" giữ điểm, vì hai trang cài đặt và đánh giá không đổi.
- "Cân bằng trực giác–chứng minh" tăng nhờ phi ví dụ M = 2 và chữ "mô hình xấu nhất".

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 8,0 |
| Liên kết ví dụ–toán | 8,8 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 8,0 |
