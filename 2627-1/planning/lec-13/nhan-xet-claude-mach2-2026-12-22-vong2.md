# Nhận xét của Claude CLI (thay Codex): mạch 2 "Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `683b6b9` cộng thay đổi chưa commit; 13 trang (lec13-s02-00, lec13-s02-01, lec13-s02-02, lec13-s02-03, lec13-s02-04, lec13-s02-05, lec13-s02-06, lec13-s02-07, lec13-s02-08, lec13-s02-09, lec13-s02-10, lec13-s02-11, lec13-s02-12).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

*Tôi đóng vai sinh viên và chỉ dựa vào ảnh và chữ trên 13 trang. Từ mạch 1 tôi đã biết: t_T = 0,1 ms, t_S = 4 ms (s01-02); bài toán sắp ngoài và khóa "A: chữ, rồi số" (s01-06); bảng đăng ký học 400 khối; sắp qua chỉ mục tốn 41 000 ms, quét liền tốn 44 ms (s01-08); PostgreSQL dùng sắp ngoài cho ORDER BY (s01-11).*

### 1. Ý đồ của phần này

Bảng cần sắp lớn hơn bộ nhớ. Nếu sắp qua chỉ mục thì mỗi bản ghi phải nhảy đầu đĩa một lần, mất 41 000 ms. Trong khi đó đọc khối liền nhau rất rẻ: 400 khối liền mất 44 ms, 400 khối rải rác mất 400 · 4,1 = 1 640 ms (s02-02). Phần này sắp bằng cách cắt bảng thành các đoạn vừa bộ nhớ, sắp từng đoạn, rồi trộn M − 1 đoạn một lúc qua vài lượt. Phần này đi từ thuật ngữ và tính chất, qua ý tưởng có thang số đoạn, mã giả, ví dụ 12 bản ghi, tính đúng và chi phí. Cuối cùng áp vào bảng 400 khối: 25 752 ms khi M = 3, 1 848 ms khi M = 25.

→ Kể lại được. Một chỗ phải tự ghép: 4,1 = t_S + t_T, lấy từ s01-02, trên trang không ghi (lec13-s02-02).

### 2. Từng thuật toán

**a) Sắp xếp–trộn ngoài bộ nhớ (SẮP-XẾP-NGOÀI, TẠO-ĐOẠN, MỘT-LƯỢT-TRỘN)**
- *Ý tưởng:* sắp từng phần M khối thành đoạn, rồi mỗi lượt trộn từng nhóm M − 1 đoạn thành một đoạn, cho tới khi còn một đoạn.
- *Từng bước:*
  1. Đọc M khối liền nhau, sắp trong bộ nhớ, ghi ra liền nhau thành một đoạn. Lặp tới hết bảng, được D đoạn.
  2. Mỗi lượt lấy từng nhóm K = M − 1 đoạn liền nhau, trộn mỗi nhóm thành một đoạn. Nhóm cuối có thể ít hơn K đoạn.
  3. Khi còn không quá K đoạn thì trộn lần cuối và đưa thẳng ra, không ghi đĩa.
- *Vì sao giải được vấn đề:* mỗi lượt đọc ghi cả bảng một lần, và số đoạn chia cho M − 1 sau mỗi lượt. Thang 134 → 67 → … → 1 ở s02-03 cho tôi đếm được 8 lượt. Cần M ≥ 3 vì K ≥ 2 thì số đoạn mới giảm (s02-04, s02-09).
- *Khác cách trước:* qua chỉ mục định vị theo từng bản ghi (10 000 lần). Cách này đọc ghi theo khối.
- *Chỗ hụt:*
  - Trang s02-10 khẳng định "Đọc xen kẽ các đoạn, nên mỗi khối một lần định vị", nhưng tôi không thấy cơ chế. Bảng s02-07 còn cho tôi thấy điều ngược lại: sau c33 (2) là e16 (2), hai khối liền nhau của cùng đoạn 2. Tôi sẽ nghĩ lần đọc thứ hai không cần định vị. Bảng không có cột ghi, nên tôi không thấy rằng giữa hai lần đọc có một lần ghi khối ra làm đầu đĩa nhảy đi. **Không rút ra được từ trang chiếu (lec13-s02-07, lec13-s02-10).**
  - Ba trang nói khác nhau về trường hợp b_r ≤ M:
    - s02-08 nói "sắp một lần".
    - Mã giả s02-04 vẫn ghi đoạn ra đĩa rồi đọc lại, tức 3b_r lần truyền.
    - Công thức s02-10 với p = 0 cho b_r lần truyền, p − 1 = −1 lượt và 2 − b_r lần định vị, tức số âm.

    **Không rút ra được từ trang chiếu (lec13-s02-04, lec13-s02-08, lec13-s02-10).**

**b) Trộn nhiều đường (TRỘN-NHIỀU-ĐƯỜNG)**
- *Ý tưởng:* luôn lấy bản ghi nhỏ nhất trong các đầu đoạn; một heap giữ các đầu đoạn đó.
- *Từng bước:*
  1. Đọc khối đầu của mỗi đoạn, vun heap từ bản ghi đầu mỗi đoạn.
  2. Lấy đỉnh heap bỏ vào khối ra. Khối ra đầy thì ghi đĩa, hoặc chuyển thẳng ra ở lượt cuối.
  3. Khối đệm của đoạn vừa lấy mà hết thì đọc khối kế của đoạn đó, rồi đẩy bản ghi kế của đoạn đó vào heap.
  4. Lặp tới khi heap rỗng, rồi ghi nốt khối ra.

  Bảng s02-07 cho tôi theo dõi được từng bước trên 6 bản ghi.
- *Vì sao đúng:* Mệnh đề ở s02-06 chỉ nói "heap giữ bản ghi nhỏ nhất chưa lấy mỗi đoạn". Bước "đoạn đã sắp nên đầu đoạn là nhỏ nhất của đoạn, nên đỉnh heap là nhỏ nhất toàn cục" tôi phải tự thêm (lec13-s02-06).
- *Khác TRỘN hai dãy:* trộn q dãy một lúc, mỗi dãy chỉ giữ một khối trong bộ nhớ.
- *Chỗ hụt:*
  - Vì sao dùng heap thay vì so q đầu dãy, và mỗi bản ghi tốn bao nhiêu phép so? **Không rút ra được từ trang chiếu (lec13-s02-06).**
  - Vì sao khóa trùng thì heap phải giữ "(khóa, đoạn, bản ghi)", trong khi mã giả đã có (t, i)? "Gói đếm" là gì? **Không rút ra được từ trang chiếu (lec13-s02-08).**
  - Hàm biết lúc nào là "lượt cuối" để chuyển thẳng ra bằng cách nào? Mã giả gọi hàm này giống nhau ở cả hai chỗ (lec13-s02-04, lec13-s02-06).

### 3. Các công thức chính

| Công thức | Kể lại bằng lời | Trang / chỗ hụt |
|---|---|---|
| D = ⌈b_r/M⌉ | Mỗi lần đọc M khối được một đoạn. Đoạn cuối có thể ngắn nên làm tròn lên. | s02-02, s02-03: kể được |
| p = ⌈log_{M−1} D⌉ | Mỗi lượt chia số đoạn cho M − 1 và làm tròn lên, vì nhóm cuối có thể thiếu. p là số lần chia cho tới khi còn 1, kể cả lượt cuối. Thang 134 → … → 1 có 8 mũi tên ÷2, đúng 8 lượt. | s02-03 (thang), s02-05 (p = ⌈log₂4⌉ = 2): **kể được trọn vẹn** |
| Truyền b_r(2p + 1) | Tạo đoạn đọc và ghi cả bảng (2b_r). p − 1 lượt giữa, mỗi lượt đọc và ghi (2b_r). Lượt cuối chỉ đọc (b_r). | s02-10: kể được. Không đúng khi p = 0 (lec13-s02-10) |
| Định vị 2⌈b_r/M⌉ + b_r(2p − 1) | Mỗi đoạn tốn 2 lần định vị (một khi đọc, một khi ghi), vì đoạn là khối liền. Mỗi lượt trộn tốn một lần định vị cho mỗi khối. | Số học kể được. **Vì sao mỗi khối một lần định vị thì không rút ra được từ trang chiếu (lec13-s02-07, lec13-s02-10).** Với p = 0 công thức cho số âm. |
| Bộ đếm 24 · 8 → 48 · 32 → 60 · 44, kèm +24 · +8, +24 · +24, +12 · +12 | Số lần truyền và định vị cộng dồn qua từng pha. | s02-05. Phần cộng thêm giúp đối chiếu với các dòng ở s02-10. Ngay tại s02-05 thì chưa biết vì sao tạo đoạn chỉ +8 mà lượt 1 lại +24. |
| ms = 0,1 · truyền + 4 · định vị | Đổi số lần ra thời gian. | **Không ghi trên trang (lec13-s02-11).** Phải nhớ s01-02. Thanh 25 072 = 6 268 × 4 chỉ giúp kiểm lại. |
| "Định vị chiếm 97%" | 25 072 / 25 752. | s02-11: kể được từ nhãn thanh |
| "M ≥ 21: một lượt" | Cần M − 1 ≥ ⌈400/M⌉. | **Không rút ra được từ trang chiếu (lec13-s02-11)**: không có phép thử M = 20 và M = 21. |
| "Không phụ thuộc thứ tự đầu vào" | Tốt nhất = xấu nhất = trung bình về I/O. | Lý do (mỗi lượt đọc ghi trọn b_r khối, bất kể giá trị khóa) **không có trên trang (lec13-s02-11).** |

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| Trang "Bài toán và vì sao cần", khung ứng dụng (trước s02-01) | Không làm | Đúng hướng theo quy tắc mới: ứng dụng nêu một lần ở mạch 1 (s01-11), và mạch đang đúng trần trang. Còn thiếu một dòng "Nhắc lại" trên s02-01, như mạch 4 làm ở s04-01. |
| Ghi khóa A ở s02-01 | Không làm | Mức cần thấp, vì s01-06 đã ghi "A: chữ, rồi số". |
| s02-02: nguồn 1 640, định nghĩa D, sửa "bớt K lần" | **Đã làm** | Tốt: "400 · 4,1 = 1 640", "D: số đoạn đầu", "số đoạn chia cho K". Dòng 2 và dòng 3 vẫn chưa có lý do. |
| s02-03: thang số đoạn | **Đã làm, tốt** | Hình 134 → 67 → … → 1, ÷2, ngoặc "8 lượt", màu tím trùng với p. Đây là cải tiến đáng giá nhất của bản này. Còn thiếu hàng M = 25 (16 → 1) để so sánh. |
| s02-04: biến j, tham số đích cho trộn, nhánh b_r ≤ M, màu pha | Không làm | Nhánh b_r ≤ M giờ thành mâu thuẫn rõ (xem trên). |
| s02-05: giải thích bộ đếm | Làm một phần | Đã có dòng cộng thêm (+24 · +8, …). Chưa có lời "vì sao". |
| s02-06: ý tưởng, độ phức tạp, dời Mệnh đề | Không làm | Vòng rút gọn của thuật toán phụ vẫn thiếu hai trong ba thành phần. |
| s02-07: cột "Ghi ra", hình đầu đĩa | Không làm | Đây là chỗ hụt số 1 vẫn còn nguyên. |
| s02-08: viết lại cài đặt | Không làm | Trang không đổi. |
| s02-09: điều kiện dừng, hậu điều kiện, phi ví dụ M = 2 | Làm một phần | Đã có "K ≥ 2: số đoạn giảm". Chưa có hậu điều kiện và phi ví dụ. |
| s02-10: cơ chế xen kẽ, bộ nhớ, CPU, tốt/xấu | Làm một phần | Có câu "Trực quan. Đọc xen kẽ…" nhưng chỉ khẳng định. Thiếu hình, thiếu bộ nhớ và CPU. |
| s02-11: công thức ms, M ≥ 21, bậc thang p theo M | Không làm | |
| Trang cải tiến sau s02-11 | Không làm | Theo quy tắc trần trang thì không nên thêm trang. Chỉ cần một dòng cầu nối sang mạch 3. |
| s02-12: câu (b), (c) | Không làm | |

Tóm lại, bản chỉnh sửa giải quyết tốt nhánh "chứng minh p" (thang số đoạn) và nguồn số liệu ở s02-02. Cả năm chỗ phải sửa trước hết của lần trước đều còn, trừ mục 4 (một nửa) và một phần mục 2. Mục 3 (trang bài toán và cải tiến) nay không còn áp dụng vì quy tắc mới.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Ở đâu | Đánh giá |
|---|---|---|
| Bài toán → ví dụ → ứng dụng | s01-05…s01-08, s01-11 (mạch 1) | Hợp quy tắc (ứng dụng nêu một lần ở mạch 1). Mạch 2 mở bằng thuật ngữ mà không nhắc lại bài toán. Mạch 4 có "Nhắc lại" ở s04-01, mạch 2 thì không. |
| Tính chất (có chứng minh) | s02-02, chứng minh dòng 4 bằng thang ở s02-03 | Lệch nhẹ: dòng 2 và 3 không có lý do. Dòng 4 được chứng minh bằng hình nhưng ở trang ý tưởng. Chấp nhận được, vì thang vừa là chứng minh vừa là trực quan. |
| Ý tưởng | s02-03 | Tốt. Công thức p xuất hiện sớm (thuộc bước đánh giá), nhưng có thang đi kèm nên không gây hụt. |
| Mã giả chính + ví dụ chạy tay ngay sau, hiện dần | s02-04 → s02-05 | Đúng. Lệch: TRỘN-NHIỀU-ĐƯỜNG được gọi ở s02-04 nhưng hai trang sau mới định nghĩa. Ví dụ s02-05 dùng nó như hộp đen ("trộn 2 đường"). Mã giả không có nhánh b_r ≤ M mà s02-08 nhắc tới. |
| Thuật toán phụ (vòng rút gọn: ý tưởng, mã giả, độ phức tạp) | s02-06, s02-07 | **Lệch:** có mã giả, **thiếu ý tưởng** và **thiếu độ phức tạp** (O(log q) phép so mỗi bản ghi). Thay vào đó có Mệnh đề tính đúng, vốn thuộc bước đánh giá của thuật toán chính, và một trang ví dụ chạy tay (s02-07), vượt khuôn rút gọn. Trang s02-07 chỉ đáng giữ nếu nó gánh luôn việc giải thích "xen kẽ" cho thuật toán chính. |
| Cài đặt | s02-08 | **Mỏng và lẫn:** "Đọc, ghi một khối: một lần định vị" là mô hình chi phí, không phải điểm cài đặt. "Gói đếm" không giải thích. Thiếu đoạn tạm, lượt cuối dạng bộ lặp, nhóm lẻ. |
| Đánh giá: bất biến | s02-09 | Có khung khởi tạo / duy trì / kết thúc. Thiếu hậu điều kiện ("L còn 1 đoạn ⇒ r theo A") và phi ví dụ. |
| Đánh giá: thời gian, bộ nhớ; tốt/xấu/trung bình | s02-10, s02-11 | I/O đủ nhưng sai ở biên p = 0. **Thiếu** bộ nhớ (M khối RAM, đĩa tạm cỡ b_r) và CPU. Tốt/xấu/trung bình chỉ có nửa câu ở s02-11, không lý do, và nằm ở trang ví dụ thay vì trang chi phí. |
| Cải tiến | Mạch 3 | Hợp quy tắc (cải tiến đi vòng rút gọn ở mạch riêng). Thiếu một câu cầu nối "định vị 97% ⇒ lô khối, chọn thay thế" ở cuối s02-11. |
| Bài tập cuối mạch | s02-12 | Có. Chỉ luyện mã giả, không luyện công thức. |

**Ràng buộc khác.** Fragment chỉ có ở s02-05 và s02-07, đều là ví dụ chạy tay ngay sau listing, nên đúng quy tắc. Mọi đề xuất dưới đây sửa tại chỗ, **không thêm trang**. Nếu tác giả muốn một trang riêng cho hình đầu đĩa, có thể gộp s02-01 (3 dòng thuật ngữ) với s02-02 (4 dòng tính chất) thành một bảng 7 dòng để lấy ra một trang. Tôi không khuyên làm vậy: hình đầu đĩa đặt được trên s02-07 và s02-10.

---

## Vấn đề và đề xuất theo trang

### lec13-s02-01
- Thêm một dòng đầu trang: "Nhắc lại: r có b_r khối, bộ nhớ M < b_r; sắp theo A (chữ, rồi số) — s01-06". Dòng này nối mạch 1 với mạch 2 mà không tốn trang.

### lec13-s02-02
Thêm lý do ngắn vào cột phải cho ba dòng chưa có:
- Dòng 1: "4,1 = t_S + t_T: mỗi khối rải rác một lần định vị".
- Dòng 2: "M khối vừa bộ nhớ: đọc liền, sắp, ghi liền".
- Dòng 3: "đoạn đã sắp ⇒ bản ghi nhỏ nhất chưa lấy luôn ở đầu đoạn". Câu này cũng là ý tưởng của TRỘN-NHIỀU-ĐƯỜNG, nên s02-06 có thể dẫn ngược về đây.

### lec13-s02-03
- Thêm hàng thứ hai dưới thang hiện có, cùng cỡ ô: "M = 25: [16] —÷24→ [1]", ngoặc "1 lượt". Hai hàng đặt cạnh nhau cho thấy ngay vì sao 1 848 ms đối với 25 752 ms ở s02-11.
- Ghi cạnh công thức: "p: số lượt trộn, kể cả lượt cuối"; "b_r = 400: bảng đăng ký học".

### lec13-s02-04
- Thêm dòng đầu cho SẮP-XẾP-NGOÀI: `nếu b_r ≤ M: đọc r, sắp, chuyển thẳng ra; dừng`. Khi đó mã giả, s02-08 và s02-10 nói cùng một điều.
- Cho TRỘN-NHIỀU-ĐƯỜNG tham số đích: `TRỘN-NHIỀU-ĐƯỜNG(nhóm, đĩa)` trong MỘT-LƯỢT-TRỘN và `TRỘN-NHIỀU-ĐƯỜNG(L, ra thẳng)` ở lượt cuối. Trên s02-06, dòng "hay chuyển thẳng ra ở lượt cuối" thành "khối ra đầy: gửi tới đích".
- Thêm chú thích một dòng `▷ TRỘN-NHIỀU-ĐƯỜNG: lấy nhỏ nhất trong K đầu đoạn (trang sau)`, để ví dụ s02-05 không dùng hộp đen.

### lec13-s02-05
Giữ nguyên hình và câu hỏi. Dưới mỗi phần cộng thêm, thêm một dòng chữ nhỏ, hiện cùng lượt bấm của hàng tương ứng:
- tạo đoạn: "đọc 12 + ghi 12; 4 đoạn × 2 = 8 định vị";
- lượt 1: "mỗi khối 1 định vị: xem s02-07";
- lượt cuối: "chỉ đọc".

Bộ đếm khi đó tự giải thích ngay tại chỗ.

### lec13-s02-06 (vòng rút gọn của thuật toán phụ)
Thay khung Mệnh đề bằng hai khung:
- **Ý tưởng:** "đoạn đã sắp ⇒ đầu đoạn nhỏ nhất của đoạn ⇒ nhỏ nhất trong q đầu đoạn là nhỏ nhất còn lại; heap tìm nó trong O(log q) thay vì q − 1 phép so."
- **Độ phức tạp:**
  - I/O: mỗi khối đọc 1 lần, ghi 1 lần (hoặc chuyển thẳng);
  - CPU: mỗi bản ghi một LẤY-ĐỈNH và một ĐẨY-VÀO, O(n log q);
  - bộ nhớ: q + 1 khối.

Chuyển ý "đầu ra không giảm" sang s02-09, làm bổ đề cho dòng "duy trì".

### lec13-s02-07 (sửa quan trọng nhất)
- Thêm cột **"Ghi ra"** giữa "Lấy ra" và "Đọc vào", hiện theo từng lượt bấm như các cột khác: "a19 → đoạn mới", "b14 → đoạn mới", …
- Đánh dấu ô ở dòng c33 (2) → e16 (2) với chú thích: "hai khối liền của đoạn 2, nhưng ghi c33 chen giữa ⇒ đầu đĩa vẫn phải nhảy về".
- Sửa dòng kết: "Đọc 6, ghi 6: 12 lần truyền, **12 lần định vị**; hai nhóm của lượt 1: +24 · +24 (s02-05)".

Trang này khi đó vừa là ví dụ của thuật toán phụ vừa là bằng chứng cho dòng (2) ở s02-10. Đó là lý do giữ nó dưới trần trang.

### lec13-s02-08
Viết lại thành các điểm cài đặt thật:
1. L chỉ lưu (khối đầu, số khối) của mỗi đoạn. Đoạn tạm ghi vào hai vùng đĩa luân phiên theo lượt, nên cần thêm khoảng b_r khối đĩa.
2. Lượt cuối là bộ lặp chuyển từng bản ghi cho phép toán sau. Vì thế không ghi đĩa.
3. Khóa trùng: LẤY-ĐỈNH so (khóa, i). Chỉ số đoạn i đã có trong (t, i), giúp thứ tự xác định và sắp ổn định.
4. Nhóm cuối chỉ 1 đoạn thì vẫn chép, đúng như công thức đang tính.
5. Thay "Gói đếm: …" bằng: "Mã kèm ghi chú đếm trên ví dụ 12 bản ghi: 60 lần truyền, 44 lần định vị, khớp s02-05".

Chuyển dòng "Đọc, ghi một khối: một lần định vị" sang dòng "Mô hình" của s02-10.

### lec13-s02-09
- Thêm hậu điều kiện vào dòng kết thúc: "L còn 1 đoạn, đã sắp, phủ r ⇒ r theo A".
- Thêm một dòng phi ví dụ: "M = 2 ⇒ K = 1: mỗi nhóm 1 đoạn, số đoạn không giảm, vòng lặp không dừng".
- Dòng duy trì dẫn về bổ đề trộn (từ s02-06).

### lec13-s02-10
- Ghi điều kiện: "**b_r > M (p ≥ 1)**; b_r ≤ M: b_r lần truyền, 1 lần định vị". Nếu không, bảng có dòng "Lần p − 1 = −1" và định vị âm.
- Thêm hình tĩnh nhỏ dưới bảng (không fragment). Dải đĩa gồm đoạn (1) [a19 | d31 | g24], đoạn (2) [b14 | c33 | e16] và vùng "đoạn mới". Một đường gấp khúc nối 12 lần truy cập theo thứ tự ở s02-07: đọc (1), đọc (2), ghi, đọc (1), ghi, đọc (2), … Mỗi góc gấp một chấm "định vị". Nhãn: "12 khối, 12 lần nhảy". Đặt cạnh đó một mũi tên thẳng "tạo đoạn: 3 khối liền, 1 lần định vị".
- Thêm hai dòng:
  - "Bộ nhớ: M khối; đĩa tạm ≈ b_r khối. CPU: O(n_r log n_r) phép so."
  - "Tốt nhất = xấu nhất = trung bình (I/O): mỗi lượt đọc ghi trọn b_r khối, không phụ thuộc giá trị khóa." Câu này chuyển từ s02-11 sang.

### lec13-s02-11
- Ghi dưới bảng: "ms = 0,1 · truyền + 4 · định vị (s01-02)".
- Thay "M ≥ 21: một lượt" bằng "M = 20: ⌈400/20⌉ = 20 > K = 19; M = 21: ⌈400/21⌉ = 20 ≤ K = 20 ⇒ một lượt".
- Thêm câu cầu nối sang mạch 3, thay cho một trang cải tiến: "Định vị chiếm 97% ⇒ mạch 3: đọc theo lô (bớt định vị mỗi khối), chọn thay thế (bớt D)".

### lec13-s02-12
Thêm hai câu luyện công thức, không cần trang mới:
- (b) "Tính D, K, p, số lần truyền và định vị theo s02-10; kiểm bằng bộ đếm khi chạy tay." Đáp số: 4, 2, 2, 60 · 44.
- (c) "Bộ nhớ 4 khối: p bằng mấy?" Đáp số: D = 3, K = 3, p = 1, 36 · 18.

---

## Thứ tự ưu tiên sửa

1. **Vì sao mỗi khối một lần định vị** (s02-07 cột "Ghi ra"; s02-10 hình đầu đĩa). Đây vẫn là chỗ hụt lớn nhất, và bảng s02-07 hiện còn gợi ý ngược lại.
2. **Biên b_r ≤ M**: mã giả s02-04, s02-08 và công thức s02-10 đang mâu thuẫn; công thức cho định vị âm.
3. **Vòng rút gọn của TRỘN-NHIỀU-ĐƯỜNG** (s02-06): thêm ý tưởng và độ phức tạp; dời Mệnh đề sang s02-09.
4. **Đánh giá đủ** (s02-10): bộ nhớ, CPU, tốt/xấu/trung bình có lý do.
5. **Số liệu không nguồn** (s02-11): công thức ms, phép thử M ≥ 21, và câu cầu nối sang mạch 3.

## Chấm điểm

Hai tiêu chí đầu chưa được 9 vì mục Kể lại còn chỗ hụt ở s02-07, s02-10 và s02-08. "Liên kết ví dụ–toán" chưa được 9 vì ý 3 còn chỗ hụt ở cơ chế định vị, công thức ms và M ≥ 21.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 8,0 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 7,0 |
| Từ lý thuyết đến thuật toán | 7,5 |
