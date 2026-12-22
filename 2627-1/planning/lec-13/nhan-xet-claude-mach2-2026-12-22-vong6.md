# Nhận xét của Claude CLI (thay Codex): mạch 2 "Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `911985b` cộng thay đổi chưa commit; 13 trang (lec13-s02-00, lec13-s02-01, lec13-s02-02, lec13-s02-03, lec13-s02-04, lec13-s02-05, lec13-s02-06, lec13-s02-07, lec13-s02-08, lec13-s02-09, lec13-s02-10, lec13-s02-11, lec13-s02-12).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-22-vong5.md`.
- Điểm: Ý đồ của mạch 8,8; Hiểu trực quan thuật toán 8,6; Mạch dẫn dắt 8,0; Trực quan hóa 8,1; Liên kết ví dụ–toán 8,8; Cân bằng trực giác–chứng minh 8,2; Từ lý thuyết đến thuật toán 8,1. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

**Kết luận chính:** so với trạng thái mô tả trong `nhan-xet-truoc.md`, mặt trang chỉ đổi hai chỗ.

- **lec13-s02-09:** dòng "kết thúc" giờ là "lượt cuối · trộn ≤ K đoạn còn lại: r theo A". Câu này khớp điều kiện vòng lặp "trong khi L có hơn K đoạn" ở s02-04, nên lỗi lệch giữa trang tính đúng và mã giả đã hết. **Sửa tốt.**
- **lec13-s02-07:** đã bỏ khung viền đậm không có chú giải, nên hết chỗ gây hiểu lầm. Tuy vậy, cột "Đĩa" chưa được thêm và dòng kết "12 định vị, mô hình xấu nhất" vẫn giữ nguyên. Vì thế chỗ hụt lớn nhất của trang này vẫn còn: đầu đĩa nhảy giữa L₁, L₂ và vùng ra, nên mỗi khối tốn một lần định vị. **Làm một phần.**

Các đề xuất khác chưa làm: hai ưu tiên đầu (s02-10, s02-08), cùng s02-06, s02-04, s02-11, s02-02, s02-03, s02-05, s02-12 và hai ý còn lại của s02-09. Chữ "lượt trộn j" vẫn còn ở s02-04, s02-09 và s02-10, dù không có biến j nào.

---

## Kể lại như sinh viên

*Tôi đóng vai sinh viên, chỉ đọc ảnh và chữ trên trang. Từ mạch 1 tôi đã biết:*
- *chi phí = b·t_T + S·t_S, với t_T = 0,1 ms và t_S = 4 ms (s01-02);*
- *mô hình "khối liền: một lần định vị", cùng dãy 12 bản ghi g24 … a14 với M = 3 (s01-06);*
- *sắp bảng đăng ký học 400 khối qua chỉ mục tốn 41 000 ms, còn quét liền chỉ 44 ms (s01-08).*

### 1. Ý đồ của phần này

Bảng cần sắp lớn hơn bộ nhớ, và đi qua chỉ mục thì mỗi bản ghi tốn một lần định vị. Mà 400 khối đọc liền chỉ mất 44 ms, so với 1 640 ms nếu đọc rải rác (s02-02). Vì thế cần một cách sắp chỉ đọc ghi từng khối, mỗi khối vài lần.

Phần này đi từ thuật ngữ (đoạn, trộn K đường, lượt trộn) và bốn tính chất, qua ý tưởng "tạo đoạn M khối, rồi trộn M − 1 đoạn một lúc", tới mã giả và hai ví dụ chạy tay, rồi tính đúng và chi phí. Kết quả cuối: sắp bảng đăng ký học tốn 25 752 ms khi M = 3, chỉ 1 848 ms khi M = 25. Câu "định vị chiếm 97%" mở sang mạch sau.

→ **Kể lại được trọn vẹn từ mặt trang.**

### 2. Từng thuật toán

**a) Sắp xếp–trộn ngoài bộ nhớ (SẮP-XẾP-NGOÀI, TẠO-ĐOẠN, MỘT-LƯỢT-TRỘN; s02-03 → s02-05)**

- *Ý tưởng:* sắp từng phần vừa bộ nhớ thành đoạn, rồi trộn nhiều đoạn một lúc để số đoạn giảm theo cấp số nhân.
- *Từng bước:*
  1. Nếu cả bảng vừa bộ nhớ thì sắp một lần rồi dừng.
  2. Nếu không, lặp lại: đọc M khối liền nhau, sắp trong bộ nhớ, ghi liền thành một đoạn. Hết bảng thì có D đoạn. Với 12 bản ghi: 4 đoạn, mỗi đoạn 3 bản ghi.
  3. Khi còn nhiều hơn M − 1 đoạn, gom từng nhóm M − 1 đoạn liền nhau (nhóm cuối có thể ít hơn) và trộn mỗi nhóm thành một đoạn mới. Đó là một lượt. Ví dụ: 4 đoạn → 2 đoạn.
  4. Khi còn không quá M − 1 đoạn, trộn lần cuối và đưa thẳng kết quả ra, không ghi đĩa. Ví dụ: 2 đoạn → dãy đã sắp.
- *Vì sao giải được vấn đề:*
  - Mọi lần đọc ghi đều theo khối. Lúc tạo đoạn còn đọc ghi liền, nên mỗi đoạn chỉ tốn 2 lần định vị.
  - Mỗi lượt chia số đoạn cho M − 1, nên số lượt rất ít. Thang số ở s02-03 cho thấy: 134 → 1 mất 8 lượt, 16 → 1 chỉ mất 1 lượt.
  - s02-09 giải thích vì sao đòi M ≥ 3: có ít nhất 2 đường thì số đoạn mới giảm.
- *Khác cách qua chỉ mục (s01-07):* trả giá theo khối và theo lượt, không theo từng bản ghi. Vì vậy 41 000 ms xuống 1 848 ms (s02-11).
- *Chỗ hụt:*
  - **Vì sao trong lượt trộn mỗi khối tốn một lần định vị.** s02-05 có nhãn "đầu đọc nhảy", s02-10 có "đọc, ghi xen kẽ". Nhưng không trang nào cho thấy đầu đĩa nhảy *từ đâu tới đâu*. Bảng s02-07 (nay đã bỏ khung đậm) chỉ có Heap, Lấy/ghi, Nạp, không có cột đĩa. Tôi tự đếm theo bảng thì ra 11 lần định vị, trang lại viết 12. **Không rút ra được trọn từ trang chiếu (lec13-s02-07).**
  - **Tốt nhất, xấu nhất, trung bình.** s02-07 viết "mô hình xấu nhất", s02-11 lại viết "Không phụ thuộc thứ tự đầu vào". Tôi không biết đại lượng nào cố định (số lần truyền, số lượt) và đại lượng nào chỉ là chặn trên (số định vị). **Không rút ra được từ trang chiếu (lec13-s02-10, lec13-s02-11).**
  - **Bộ nhớ, đĩa tạm, CPU** của cả thuật toán. **Không rút ra được từ trang chiếu (lec13-s02-10).**
  - **Lượt cuối "chuyển thẳng" khác các lượt khác ở đâu trong mã.** Có hai lời gọi TRỘN-NHIỀU-ĐƯỜNG giống hệt nhau, chỉ khác chú thích. s02-06 viết "(lượt cuối: chuyển thẳng)", nhưng hàm không có tham số nào cho nó biết đang ở lượt cuối. **Mã giả không thể hiện (lec13-s02-04, lec13-s02-06).**

**b) Trộn nhiều đường (TRỘN-NHIỀU-ĐƯỜNG; s02-06, s02-07)**

- *Ý tưởng:* vì mỗi đoạn đã sắp, bản ghi nhỏ nhất còn lại luôn nằm ở đầu một đoạn. Heap giữ đầu của mọi đoạn và trả ra đầu nhỏ nhất.
- *Từng bước:*
  1. Đọc khối đầu của mỗi đoạn và vun heap từ các đầu đoạn.
  2. Lấy đỉnh heap bỏ vào khối ra. Khối ra đầy thì ghi đĩa (lượt cuối thì chuyển thẳng).
  3. Nếu khối đệm của đoạn vừa lấy đã hết thì nạp khối kế. Đẩy bản ghi kế của đoạn đó vào heap.
  4. Lặp tới khi heap rỗng, rồi ghi nốt khối ra.
- *Ví dụ:* bảng s02-07 cho tôi theo dõi trọn 6 bản ghi: L₁ = [a19, d31, g24], L₂ = [b14, c33, e16].
- *Vì sao đúng:* heap giữ bản ghi nhỏ nhất chưa lấy của mỗi đoạn, nên đỉnh heap là bản ghi nhỏ nhất của tất cả (Mệnh đề s02-06).
- *Khác TRỘN hai dãy (s01-02):* trộn q dãy cùng lúc, mỗi dãy chỉ giữ một khối trong bộ nhớ, nên cần q + 1 khối. Con số này khớp hình s02-03: K khối vào, 1 khối ra.
- *Chỗ hụt:*
  - **Vì sao phải dùng heap mà không dò lần lượt q đầu đoạn.** Trang không có gì để so với O(log(q+1)). "q + 1" ở đây còn trùng với "q + 1 khối bộ nhớ" ở cột phải, nên tôi tưởng heap có q + 1 phần tử. **Không rút ra được (lec13-s02-06).**
  - **Vì sao khóa trùng thì heap phải giữ "(khóa, đoạn, bản ghi)".** Mã giả đã lấy (t, i) cho mọi bản ghi, trùng khóa hay không. Vì vậy tôi không hiểu khóa trùng đổi được gì. **Không rút ra được (lec13-s02-08).**

### 3. Các công thức chính

| Công thức | Kể lại bằng lời | Trang / chỗ hụt |
|---|---|---|
| 400·(t_S + t_T) = 400·4,1 = 1 640 so với 44 ms | Mỗi khối rải rác tốn một lần định vị và một lần truyền; 400 khối liền chỉ tốn 1 lần định vị. | s02-02: kể được. |
| D = ⌈b_r/M⌉ | Mỗi lần nạp M khối được một đoạn. Đoạn cuối có thể ngắn hơn, nên làm tròn lên. | s02-03: kể được. s02-02 viết "đoạn đầu", s02-03 viết "đoạn ban đầu": hai cách gọi lệch nhau. |
| p = ⌈log_{M−1} D⌉ | Số lần chia số đoạn cho M − 1 cho tới khi còn 1, kể cả lượt cuối. | s02-03, s02-05 (⌈log₂4⌉ = 2): kể được. Thang ghi "÷2" nhưng 67 → 34 và 17 → 9 là làm tròn lên. **Lý do có ⌈ ⌉ (nhóm cuối ít hơn K) không rút ra được từ trang chiếu (lec13-s02-03).** |
| Bộ đếm 24·8 → 48·32 → 60·44 | Số lần truyền và định vị cộng dồn sau mỗi pha. | s02-05: +24·+24 có nhãn "đầu đọc nhảy", +12·+12 có nhãn "lượt cuối: chỉ đọc". **+8 không có lời trên trang (lec13-s02-05)**; phải đợi dòng (1) ở s02-10 mới thấy là 4 đoạn × 2. |
| Truyền b_r(2p + 1) | Tạo đoạn đọc và ghi cả bảng; p − 1 lượt giữa cũng đọc ghi cả bảng; lượt cuối chỉ đọc. | s02-10: kể được, khớp 60 ở s02-05. |
| Định vị 2⌈b_r/M⌉ + b_r(2p − 1) | Tạo đoạn: mỗi đoạn 2 lần. Mỗi lượt trộn giữa: mỗi khối đọc 1 lần và ghi 1 lần. Lượt cuối: mỗi khối 1 lần. | Kể được, khớp 44. Nhưng dòng Mô hình **không ghi "xấu nhất"**, trong khi s02-07 có ghi; ví dụ s02-07 thực tế chỉ 11 (lec13-s02-10). |
| T = 0,1 b + 4 S | Đổi số truyền và số định vị ra mili giây. | s02-11: kể được. |
| 20·19 = 380 < 400 ≤ 420 = 21·20; b_r ≤ M(M − 1) | Một lượt khi số đoạn ban đầu không vượt K. M = 20 chưa đủ, M = 21 thì đủ. | Kể được nhưng phải tự nối. Bất đẳng thức đứng chung dòng với T và nằm *trên* câu Nhận xét mà nó chứng minh. Ý "D ≤ K" không được viết ra (lec13-s02-11). |
| K ≥ 2: ⌈D/K⌉ < D; M = 2: ⌈D/1⌉ = D | Có từ 2 đường trở lên thì số đoạn giảm sau mỗi lượt; 1 đường thì đứng yên. | s02-09: kể được. Phải tự rút ra "vòng lặp không dừng, nên đòi M ≥ 3". |
| O(log(q+1)) | Chi phí một lần lấy đỉnh heap. | **Không rút ra được** vì sao là q + 1, và so với cái gì (lec13-s02-06). |

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| s02-10: "xấu nhất", bộ nhớ, đĩa tạm, CPU, tốt/xấu/trung bình (ưu tiên 1) | **Chưa làm** | Vẫn là chỗ lệch trình tự lớn nhất. |
| s02-08: điểm cài đặt thật (ưu tiên 2) | **Chưa làm** | Vòng thứ tư không đổi. Ba trên bốn dòng lặp lại mã giả hoặc mô hình. |
| s02-07: cột "Đĩa · định vị", xử lý khung viền đậm, sửa dòng kết | **Làm một phần** | Đã bỏ khung đậm, đúng một trong hai phương án đề xuất, và trang sạch hơn. Chưa có cột Đĩa, dòng kết vẫn là "12 … xấu nhất", chưa nói thực tế là 11. |
| s02-06: O(log q), khung Chi phí, so với dò tuần tự | **Chưa làm** | |
| s02-04: tham số đích; bỏ chữ "j" | **Chưa làm** | |
| s02-09: "còn 1" → "≤ K" | **Đã làm, tốt** | Câu mới khớp vòng lặp và đọc trôi chảy. |
| s02-09: dẫn dòng duy trì về Mệnh đề; câu kết sau M = 2 | **Chưa làm** | |
| s02-11: tách dòng công thức ghép, chuyển câu "không phụ thuộc thứ tự" | **Chưa làm** | Dòng Nhận xét vẫn sát chân trang. |
| s02-02: "đoạn ban đầu", lý do dòng 3 | **Chưa làm** | |
| s02-03: ⌈÷2⌉, thu hình | **Chưa làm** | Nhãn "1 lượt" vẫn sát chân trang. |
| s02-05: lời cho +8 | **Chưa làm** | |
| s02-12: câu luyện công thức | **Chưa làm** | |

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Ở đâu | Đánh giá |
|---|---|---|
| Bài toán → ví dụ → ứng dụng | s01-06, s01-07, s01-08, s01-11; s02-01 nhắc lại | Đúng. Ứng dụng nêu một lần ở mạch 1, mạch 2 không lặp lại. |
| Tính chất (có chứng minh) | s02-02 | Dòng 1 có phép tính, dòng 4 có thang s02-03 minh họa. **Lệch nhẹ:** dòng 2 và 3 chỉ khẳng định, không có lý do. |
| Ý tưởng | s02-03 | Tốt. Công thức p thuộc phần đánh giá nhưng được kéo lên trước; chấp nhận được vì có thang đi kèm. |
| Mã giả chính, hàm con có tên | s02-04 | Đủ hàm con và trường hợp biên. **Lệch:** TRỘN-NHIỀU-ĐƯỜNG được gọi nhưng hai trang sau mới định nghĩa, mà không có chỉ dẫn "(s02-07)". Hai lời gọi không phân biệt đích ghi. Chú thích "j" không có biến trong mã. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s02-05 | Đúng. |
| Thuật toán phụ, vòng rút gọn (ý tưởng, mã giả, độ phức tạp) | s02-06, s02-07 | **Lệch:** (1) ý tưởng chỉ nằm trong chú thích; (2) độ phức tạp rải ở ba chỗ (O(log(q+1)), chú thích cuối listing, gạch đầu dòng 2 của Mệnh đề), không có tổng CPU; (3) s02-07 là ví dụ chạy tay đầy đủ, vượt khuôn rút gọn. Fragment ở đây vẫn hợp lệ vì là ví dụ chạy tay ngay sau listing. Nên giữ trang này nhưng giao cho nó vai trò "nguồn của dòng định vị trong chi phí" (xem đề xuất). |
| Cài đặt | s02-08 | **Lệch về nội dung:** đúng vị trí nhưng không có điểm cài đặt mới nào. |
| Đánh giá: bất biến | s02-09 | Đủ khởi tạo, duy trì, kết thúc, và nay khớp mã giả. Dòng duy trì chưa dẫn về Mệnh đề trộn (vì sao "đoạn mới sắp"). |
| Đánh giá: thời gian, bộ nhớ; tốt/xấu/trung bình | s02-10, s02-11 | Có I/O. **Thiếu** bộ nhớ, đĩa tạm, CPU. Tốt/xấu/trung bình chỉ có nửa câu, đặt **sai chỗ** (trang ví dụ s02-11), **không có lý do**, và mâu thuẫn với "mô hình xấu nhất" ở s02-07. |
| Cải tiến | mạch 3 | Đúng chỗ. "Định vị chiếm 97%" là cầu nối tốt sang s03-00. |
| Bài tập cuối mạch | s02-12 | Có, nhưng chỉ luyện chạy tay, không luyện công thức. Bài 13.3 ở s03-10 lại hỏi "số lượt so với Bài tập 13.2". |

**Ràng buộc khác:**
- **Fragment:** chỉ có ở s02-05 và s02-07, đều là ví dụ chạy tay ngay sau listing, nên đúng quy tắc. Cột "Đĩa" đề xuất cho s02-07 hiện cùng từng hàng, nên vẫn trong quy tắc.
- **Số trang:** mọi đề xuất dưới đây sửa tại chỗ, **không thêm trang**, nên vẫn đúng trần 72. Chỗ trống dùng được:
  - s02-06: cột phải, dưới Mệnh đề (khoảng một phần ba chiều cao);
  - s02-08: nửa phải và nửa dưới;
  - s02-09: dưới công thức;
  - s02-10: dưới dòng "Trực quan".
- s02-11 thì ngược lại: phải **bớt** một dòng.

---

## Vấn đề và đề xuất theo trang

### lec13-s02-10 (ưu tiên 1: đánh giá cho đủ, gỡ mâu thuẫn với s02-07 và s02-11)

- **Dòng Mô hình**, viết lại: "b_r > M; một khối đệm mỗi đoạn; lượt trộn: mỗi khối một lần định vị (**xấu nhất**, s02-07: 11 ≤ 12)."
- **Dòng (2):** đổi "lượt trộn j" thành "lượt trộn giữa".
- **Thêm ba dòng ngắn dưới "Trực quan"** (trang còn đủ chỗ):
  - **Bộ nhớ:** M khối (M − 1 vào, 1 ra). **Đĩa tạm:** ≤ 2b_r khối, vì đoạn cũ chỉ xóa được sau khi lượt ghi xong đoạn mới.
  - **CPU:** tạo đoạn O(n_r log(M f_r)); mỗi lượt trộn O(n_r log K). Tổng cỡ O(n_r log n_r), như sắp trong bộ nhớ; chỉ I/O là phần thêm.
  - **Tốt nhất = xấu nhất = trung bình** về số lần truyền và số lượt, vì D và p chỉ phụ thuộc b_r và M. Số định vị theo công thức là chặn trên. Kể cả đầu vào đã sắp vẫn tốn đủ p lượt; mạch 3 sửa chỗ này (s03-08 (c): đầu vào đã sắp thì E luôn rỗng).
- Câu cuối thay cho "Không phụ thuộc thứ tự đầu vào" ở s02-11, và gỡ luôn mâu thuẫn với "mô hình xấu nhất" ở s02-07.

### lec13-s02-08 (ưu tiên 2: cài đặt thật)

Bỏ hai dòng "b_r ≤ M: sắp một lần" và "Lượt cuối: chuyển thẳng", vì mã giả s02-04 đã có. Chuyển "Đọc, ghi một khối: một lần định vị" sang dòng Mô hình ở s02-10. Thay bằng ba ý:

1. **Phần tử heap là (khóa, i), i là số đoạn.** Biết i thì mới biết nạp tiếp từ đoạn nào; đây chính là (t, i) trong mã giả và "(1)", "(2)" ở s02-07. So theo cặp (khóa, i) thì khóa trùng được lấy theo thứ tự đoạn: kết quả xác định và sắp ổn định. Câu này thay cho dòng "Khóa trùng: heap giữ (khóa, đoạn, bản ghi)" mà sinh viên không giải thích được.
2. **Vùng đĩa tạm luân phiên:** L chỉ lưu (khối đầu, số khối) của mỗi đoạn. Đoạn mới ghi sang vùng khác với đoạn cũ; vùng cũ được giải phóng sau mỗi lượt.
3. **Lượt cuối là bộ lặp:** mỗi khi phép toán kế (ví dụ kết nối trộn ở mạch 5) xin một bản ghi thì lấy một đỉnh heap. Nhờ đó lượt cuối không ghi đĩa, đúng như "chỉ đọc" ở s02-05 và s02-10.

### lec13-s02-07 (trực quan hóa chỗ còn hụt nhất)

- **Thêm cột thứ tư "Đĩa · định vị cộng dồn"**, hiện cùng từng hàng. Bảng hiện có ba cột rộng nên đủ chỗ.

  | Hàng (lấy) | Đĩa | Định vị |
  |---|---|---|
  | nạp đầu | đọc L₁, đọc L₂ | 2 |
  | a19 | ghi Ra · đọc L₁ | 4 |
  | b14 | ghi Ra · đọc L₂ | 6 |
  | c33 | ghi Ra · đọc L₂ | 8 |
  | d31 | ghi Ra · đọc L₁ | 10 |
  | e16 | ghi Ra | 11 |
  | g24 | ghi Ra, liền khối trước | 11 |

- **Dòng kết**, viết lại: "Đọc 6, ghi 6: 12 lần truyền. Mô hình tính mỗi khối một lần định vị, 12 lần (xấu nhất). Ở đây e16, g24 ghi liền nên thực tế 11."
- **Tiêu đề** gợi ý: "Ví dụ: phóng to lượt 1, đầu đĩa nhảy giữa L₁, L₂ và vùng ra". Trang khi đó vừa là ví dụ chạy tay của thuật toán phụ, vừa là nguồn của dòng (2) ở s02-10.

### lec13-s02-06 cùng lec13-s02-04 (thuật toán phụ, vòng rút gọn)

- **Đầu cột phải**, thêm câu ý tưởng: "Đoạn đã sắp ⇒ nhỏ nhất còn lại ở một đầu đoạn; heap q đầu đoạn trả nó trong O(log q)."
- **Listing:** đổi chú thích thành `▷ O(log q)` và bỏ dòng cuối `▷ bộ nhớ q + 1 khối; mỗi khối đọc một lần`.
- **Khung "Chi phí" dưới Mệnh đề:**
  - I/O: mỗi khối đọc 1 lần và ghi 1 lần; lượt cuối không ghi.
  - Bộ nhớ: q khối vào + 1 khối ra; với q = K thì bằng đúng M (khớp hình s02-03).
  - So sánh: heap tốn O(n log q); dò lần lượt q đầu đoạn tốn O(nq). Với q = 24: khoảng 5 phép so mỗi bản ghi, so với 23.
- **Mệnh đề:** rút gạch đầu dòng 2 vào khung Chi phí, chỉ giữ "đầu ra không giảm".
- **Tham số đích:** chữ ký thành `TRỘN-NHIỀU-ĐƯỜNG(L₁, …, L_q, đích)`, dòng "khối ra đầy: gửi tới đích". Ở s02-04:
  - `đoạn mới ← TRỘN-NHIỀU-ĐƯỜNG(nhóm, đĩa)`;
  - `TRỘN-NHIỀU-ĐƯỜNG(L, ra)  ▷ lượt cuối: không ghi đĩa (s02-06)`.
- **Chữ "j":** đổi `▷ lượt trộn j` thành `▷ một lượt trộn`, và sửa đồng bộ ở s02-09, s02-10.

### lec13-s02-11

- **Bỏ dòng công thức ghép.**
  - Dưới tiêu đề cột "ms" ghi nhỏ: "= 0,1·truyền + 4·định vị".
  - Nhận xét viết lại: "Một lượt khi D ≤ K, tức b_r ≤ M(M − 1). M = 20: 380 < 400, chưa đủ; M = 21: 400 ≤ 420, đủ."
- **Bỏ** "Không phụ thuộc thứ tự đầu vào" (đã chuyển sang s02-10, kèm lý do).
- **Giữ** "Định vị chiếm 97% khi M = 3" làm cầu nối sang s03-00. Bớt một dòng thì dòng Nhận xét rời được chân trang.

### lec13-s02-09

- **Duy trì:** "đoạn mới sắp (Mệnh đề, s02-06); mỗi đoạn cũ vào đúng một nhóm ⇒ rời nhau, phủ r".
- **Sau công thức M = 2**, thêm: "⇒ vòng lặp s02-04 không dừng ⇒ đầu vào đòi M ≥ 3". Nên ghi thêm điều kiện "(D > K)" cạnh ⌈D/K⌉ < D, vì với D = 1 bất đẳng thức không đúng.

### lec13-s02-03

- **Nhãn mũi tên:** đổi thành "⌈÷2⌉". Dưới bước 67 → 34 ghi nhỏ: "đoạn lẻ đi một mình (nhóm cuối < K)". Dấu ⌈ ⌉ trong p khi đó nối được với dòng "nhóm cuối có thể ít hơn K" của mã giả.
- **Thu hình** khoảng 10% để nhãn "1 lượt" rời chân trang.

### lec13-s02-02

- **Dòng 2 và 4:** đổi "đoạn đầu" thành "đoạn ban đầu" cho khớp s02-03.
- **Dòng 3, cột phải:** "đoạn đã sắp ⇒ nhỏ nhất chưa lấy nằm ở đầu đoạn ⇒ một khối mỗi dãy".

### lec13-s02-05

- **Dưới "+24 · +8"** ghi nhỏ: "4 đoạn × (đọc liền + ghi liền)", hiện cùng hàng tạo đoạn. Cách viết này tương ứng với hai nhãn "đầu đọc nhảy" và "lượt cuối: chỉ đọc" đã có.

### lec13-s02-12

- **Thêm (b):** "Tính D, K, p, số truyền và định vị theo s02-10." Đáp số D = 4, K = 2, p = 2; 60 · 44, trùng s02-05 nên sinh viên tự kiểm được.
- **Thêm (c):** "Bộ nhớ bốn khối thì sao?" Đáp số D = 3, K = 3, p = 1; 36 · 18: thêm một khối bộ nhớ bớt được một lượt.
- Câu (b) chuẩn bị luôn cho câu hỏi "số lượt so với Bài tập 13.2" ở s03-10.

---

## Thứ tự ưu tiên sửa

1. **s02-10:** "xấu nhất" ở dòng Mô hình; bộ nhớ, đĩa tạm, CPU; tốt/xấu/trung bình có lý do.
2. **s02-07:** cột "Đĩa · định vị", dòng kết 12/11.
3. **s02-08:** ba điểm cài đặt thật.
4. **s02-06 cùng s02-04:** câu ý tưởng, khung Chi phí, O(log q), tham số đích, bỏ "j".
5. **s02-11:** tách dòng công thức ghép, chuyển câu về thứ tự đầu vào.
6. **s02-09:** dẫn dòng duy trì về Mệnh đề; câu "⇒ M ≥ 3".
7. **Sửa nhỏ:** s02-02, s02-03, s02-05, s02-12.

## Chấm điểm

- Phần 1 của mục Kể lại làm được trọn từ mặt trang.
- **Phần 2 tiến bộ một chút:** điều kiện dừng nay đã nhất quán, khung đậm gây hiểu lầm đã bỏ. Nhưng vẫn còn nhiều chỗ "không rút ra được": đầu đĩa nhảy và 11/12, tốt/xấu/trung bình, bộ nhớ và CPU, lý do dùng heap, khóa trùng, lượt cuối trong mã. Vì thế hai tiêu chí đầu chưa được 9.
- **Phần 3 còn hụt** ở ⌈÷2⌉, +8 và O(log(q+1)), nên "Liên kết ví dụ–toán" chưa được 9.
- Hai chỗ sửa nâng nhẹ ba tiêu chí: Hiểu trực quan thuật toán, Cân bằng trực giác–chứng minh và Từ lý thuyết đến thuật toán (bất biến nay khớp mã giả). Trực quan hóa cũng nhích lên một chút vì đã bỏ khung đậm. Các tiêu chí khác giữ nguyên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,8 |
| Hiểu trực quan thuật toán | 8,6 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 8,1 |
| Liên kết ví dụ–toán | 8,8 |
| Cân bằng trực giác–chứng minh | 8,2 |
| Từ lý thuyết đến thuật toán | 8,1 |
