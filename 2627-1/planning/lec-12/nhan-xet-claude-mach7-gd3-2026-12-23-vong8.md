# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `c5370f9`; 16 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-08b, lec12-s07-09, lec12-s07-09b, lec12-s07-09c, lec12-s07-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-gd3-2026-12-22-vong7.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/7

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 16 trang của phần này, đúng thứ tự trình chiếu (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-08b, lec12-s07-09, lec12-s07-09b, lec12-s07-09c, lec12-s07-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa mạch 7 "Bài tập trên lớp" (lec12-s07, 16 trang)

## Tóm tắt

Vòng này sửa ít. Trong khoảng 22 đề xuất của lần trước, có bốn chỗ thay đổi thấy được, đều ở hai trang:

- **lec12-s07-09b**
  - Nhãn (2) đã đủ: "(2) T lần LẤY-ĐỈNH, T − q lần ĐẨY-VÀO". Chỗ lùi của vòng trước đã hết.
  - Có thêm "Kết luận: heap thắng khi q lớn." Câu này trả lời một phần câu hỏi "ở q = 32, heap ≤ 17T còn lớn hơn 16,5T".
  - Cột trộn lần lượt nay ghi "≈ 16,5T", "≈ 500T", khớp với s07-09.
- **lec12-s07-10:** câu hỏi đổi từ "k = 1?" thành "12.15 với k = 3?".

Những chỗ vòng trước xếp vào nhóm **"cần sửa trước hết"** vẫn để nguyên:

1. **s07-09c** không đổi: bất biến chưa có chủ ngữ, hàng "đếm đúng" và "kết thúc" chưa có lý do, bảng vẫn hiện một lần.
2. **Cột "thay đỉnh" ở s07-09b** chưa được định nghĩa ở đâu. Cũng chưa có dòng nào chỉ cách cộng ra 17T, 29T, 12T, 20T.
3. **Ba bài luyện** chưa đổi gì:
   - s07-05: thiếu trạng thái g = 0 và lần chèn 11.
   - s07-05b: thiếu câu hỏi khóa 39.
   - s07-07: chi phí chưa kể đọc bitmap, thiếu phản ví dụ, chưa nối về `takes`.
4. **Câu tự kiểm mới ở s07-10 vẫn có đáp án sẵn**:
   - s05-06 đã ghi "k = 3: không định danh nào".
   - Lời giải ∅ vẫn hiện cùng lúc với câu hỏi.

Cuối báo cáo có danh sách **5 việc ưu tiên**. Làm xong 5 việc này thì mục Kể lại gần như đủ.

---

## Kể lại như sinh viên

*(Em đã học mạch 1–6 và chỉ đọc mặt 16 trang của mạch 7.)*

### 1. Ý đồ của phần này

Mạch cuối có bốn bài tập.

- Ba bài đầu cho em chạy tay ba cấu trúc đã học trên dữ liệu nhỏ:
  - B+-Tree bậc 4 với mười số nguyên tố;
  - băm mở rộng h(x) = x mod 8 trên cùng mười số;
  - bitmap lương theo bốn khoảng cho 12 giảng viên.
- Mỗi bài kết thúc bằng một con số để kiểm một bất biến: "5 lá ở mức 3", "2+1+1+2+2 = 8", "S4 chứa mọi lương từ 80".
- Bài thứ tư giải lại bài "ít nhất k trong q từ khóa" của mạch 5 bằng một min-heap thay cho TRỘN-LẦN-LƯỢT. Với q = 1 000, số phép so giảm từ khoảng 500T xuống tối đa 29T.

Những điều **không rút ra được từ trang chiếu (lec12-s07-00):**

- Bốn bài này giúp gì cho vấn đề trung tâm (bảng `takes` 400 khối, mục tiêu 10 ms ở s01-05, s06-01).
- Vì sao 12.15 xếp vào nhóm "nhiều điều kiện", trong khi cây quyết định ở s06-01a có nhánh "từ khóa" riêng.
- Câu "Bốn bài kiểm bằng số một bất biến" vẫn đọc vấp: em đọc thành "bằng số một".

### 2. Từng phương pháp

**a) Chèn vào B+-Tree bậc 4 (s07-01 → s07-03)**

- *Ý tưởng:* đặt khóa vào lá.
  - Lá thừa (4 khóa) thì tách [a,b] | [c,d] và *chép* c lên cha.
  - Nút trong thừa (5 con trỏ) thì giữ 3 con trỏ đầu và *chuyển* K₃ lên.
  - Cây chỉ cao thêm khi tách gốc.
- *Từng bước:*
  - Chèn 7, 17, 23: mỗi lần có một lá tách, chép 5, 11, 19 lên gốc.
  - Chèn 29 không tách, gốc đủ 4 con.
  - Chèn 31: lá tạm 19, 23, 29, 31 tách và chép 29. Gốc thành nút tạm 5 con trỏ: P1–P3 ở lại, P4–P5 sang nút mới 29. Khóa 19 rời nút thành gốc mới; hᵢ tăng từ 2 lên 3; ghi 5 nút.
  - Chèn 9 vào [5, 7]. Chèn 10 làm lá tách và chép 9; cha có 4 con nên dừng. Chèn 8: vì 8 < 9 nên 8 vào [5, 7].
- *Vì sao đúng:* chỉ TẠO-GỐC-MỚI làm cây cao thêm, nên mọi lá luôn cùng mức.
- *Chỗ còn vấp:*
  - s07-02, hình "sau 29": lá [19, 23, 29] không có nhãn "lá đầy". Em không đoán trước được rằng lần sau cả lá lẫn gốc cùng tách.
  - s07-02b: hình ghi "h = 2 → 3", chữ ghi hᵢ.

Phần này em kể lại được.

**b) Băm mở rộng (s07-04 → s07-05b)**

- *Ý tưởng:* tra thùng bằng g bit đầu của h(x).
  - Gặp thùng đầy thì kiểm luật dừng trước.
  - Luật dừng không chạy mà chỉ một mục trỏ tới thùng (g_j = g) thì nhân đôi bảng, rồi tách thùng theo thêm một bit.
  - Có nhiều mục trỏ tới (g_j < g) thì tách ngay.
- *Từng bước:*
  - Chèn 7: g = 1; A = [2, 3], B = [5, 7].
  - Chèn 17: g = 2; 2, 3, 11 cùng sang C nên A rỗng; thử lại thì 17 vào A.
  - Chèn 19: g = 3; C = [2], D = [3, 11, 19].
  - Chèn 23 vào B.
  - Chèn 29: B đầy, g_B = 1 < 3 nên chỉ tách; số mục trỏ tới B giảm từ 4 xuống 2.
  - Chèn 31 vào E. Kiểm: 2+1+1+2+2 = 8.
- *Chỗ chưa kể được:*
  - Trạng thái g = 0 (một thùng [2, 3, 5]) và lần chèn 11: **không rút ra được từ trang chiếu (lec12-s07-05)**. Thùng A = [2, 3, 11] ở khung "chèn 17" xuất hiện mà không rõ 11 vào từ lúc nào.
  - Vì sao "A rỗng": khóa trong thùng ghi thập phân, nên em phải dò lại bảng (a) mới thấy 010, 011, 011 đều có bit 2 bằng 1.
  - Nhãn "luật dừng chưa chạy" đặt cạnh E = [7, 23, 31], cả ba đều 111. Chèn thêm một khóa 111 thì sao: **không rút ra được từ trang chiếu (lec12-s07-05b)**.

**c) Bitmap theo khoảng (s07-06, s07-07)**

- *Ý tưởng:* gộp 11 mức lương thành 4 khoảng, nên có 4 bitmap. "Từ 80" nằm trọn trong S4 ("từ 70"). S4 VÀ Finance cho ứng viên {2, 9}; đọc bản ghi để kiểm lương.
- *Vì sao phải kiểm:* nhãn "7, 10: dưới 80" cho thấy S4 rộng hơn điều kiện.
- *Chỗ chưa kể được:*
  - Trong ví dụ, bước kiểm không loại ai.
  - Hàng S2 toàn 0 mà không có lời nào.
  - Phép so 8,2 ms với 4,4 ms không tính hai lần đọc bitmap.
  - Khi nào bitmap theo khoảng thật sự có lợi: **không rút ra được từ trang chiếu (lec12-s07-07)**.

**d) K-TRONG-Q bằng min-heap (s07-08 → s07-09c), thuật toán mới**

- *Ý tưởng:* heap giữ phần tử đầu chưa lấy của mỗi danh sách. Đỉnh là định danh nhỏ nhất chưa xét, nên các bản sao của nó ra liền nhau; chỉ cần đếm.
  - Câu ý tưởng đủ ý này chỉ có ở hàng 12.15 của s07-10. s07-09 chỉ ghi "trộn q danh sách bằng một heap".
- *Từng bước:*
  1. Dựng heap từ phần tử đầu của mỗi danh sách, mỗi phần tử kèm tên danh sách.
  2. Xem định danh u ở đỉnh, đặt đếm = 0.
  3. Lấy liên tiếp các phần tử có định danh u. Mỗi lần lấy thì tăng đếm và đẩy phần tử kế của danh sách vừa nhả vào heap.
  4. Nếu đếm ≥ k thì xuất u. Lặp tới khi heap rỗng.

  Ví dụ (s07-09b): 1 và 2 có đếm 2 nên được xuất; 3 và 4 có đếm 1 nên bị loại; tổng 6 LẤY-ĐỈNH, 3 ĐẨY-VÀO.
- *Vì sao giải được:* đỉnh nhỏ nhất và các danh sách đã xếp, nên mọi bản sao của u ra liền nhau. Danh sách tăng nghiêm ngặt, nên mỗi danh sách góp u nhiều nhất một lần; vậy đếm bằng số danh sách chứa u.
- *Khác trước:* TRỘN-LẦN-LƯỢT trộn q − 1 lần, D phình dần, nên phần tử đầu bị so lại nhiều lần. Heap duyệt một lượt, mỗi phần tử qua heap đúng một lần, mỗi lần khoảng log q phép so.
- *Chỗ chưa kể được:*
  - "Thay đỉnh" là gì, vì sao rẻ hơn: **không rút ra được từ trang chiếu (lec12-s07-09b)**.
  - Vì sao "phần tử < u đã ra" kéo theo "mọi bản sao u trong heap": ở s07-09c hai vế chỉ nối bằng chữ "nên".
  - Vì sao đầu ra theo thứ tự tăng, như s07-08b hứa: không trang nào chứng minh.
  - Heap tốn bao nhiêu bộ nhớ so với danh sách đếm D: **không rút ra được từ trang chiếu (lec12-s07-09b)**.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Còn thiếu |
|---|---|---|
| t = ⌈5/2⌉ = 3; P₁P₂P₃ \| P₄P₅; K₃ = 19 (s07-02b) | Nút tạm 5 con trỏ: giữ 3 con trỏ đầu, khóa thứ ba rời nút đi lên. | Đủ. |
| 5 = 2hᵢ + 1 (s07-02b) | Mỗi mức cũ ghi 2 nút, cộng 1 gốc mới; khớp 5 huy hiệu "ghi". | Đủ. |
| h(x) = x mod 8, 3 bit (s07-04, s07-05) | Phần dư khi chia 8, viết thành 3 bit, tra bằng g bit đầu. | Đủ. |
| g_j = g: 2^{g−g_j} = 2⁰ = 1 (s07-05) | Độ sâu cục bộ bằng độ sâu chung thì chỉ một mục trỏ tới thùng. | Thiếu vế "nên nhân đôi trước" (s03-05 có). Thiếu ghi rằng công thức này áp cho cả ba khung. |
| 2^{3−1} = 4 → 2^{3−2} = 2 (s07-05b) | B có 4 mục trỏ tới; g_B tăng thì còn 2. | Đủ. |
| 2+1+1+2+2 = 8 = 2³ (s07-05b) | Cộng số mục của từng thùng được đủ bảng 8 mục, đúng (I2). | Đủ. |
| 2(4 + 0,1) = 8,2 > 4 + 4·0,1 = 4,4 ms (s07-07) | Hai lần đọc rời so với một định vị cộng bốn lần truyền liền. | Không ghi "chưa kể đọc 2 bitmap". |
| T(q+1)/2 − T/q ≈ 16,5T (s07-09) | Chi phí TRỘN-LẦN-LƯỢT khi các danh sách cùng dài T/q (nhớ từ s05-06). | Đơn vị "phép so" không ghi trên trang; chỉ s07-00 ngầm cho biết. |
| O(log(q+1)) (s07-08) | Chi phí một lần LẤY-ĐỈNH hoặc ĐẨY-VÀO. | Vì sao q + 1, trong khi s07-09b dùng ⌊log₂q⌋: **không rút ra được từ trang chiếu (lec12-s07-08)**. |
| O(q) + O(T log(q+1)) (s07-09b) | (1) dựng heap; (2) T lần lấy, T − q lần đẩy, mỗi lần một log. | Nay đủ. |
| LẤY-ĐỈNH ≤ 2⌊log₂q⌋ · ĐẨY-VÀO ≤ ⌊log₂q⌋ · so với u ≤ 2T (s07-09b) | Cận số phép so của từng thao tác. | Vì sao hệ số 2, "so với u" là phép so nào, vì sao ≤ 2T: **không rút ra được từ trang chiếu (lec12-s07-09b)**. |
| Bảng 16,5T / 17T / 12T; 500T / 29T / 20T (s07-09b) | q = 1 000: heap so ít hơn khoảng 17 lần; q = 32: ngang nhau. | Cách cộng ra 17T, 29T và toàn bộ cột "thay đỉnh": **không rút ra được từ trang chiếu (lec12-s07-09b)**. |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Nhãn (2) có "T − q lần ĐẨY-VÀO" | s07-09b | **Đạt** | Khớp "3 ĐẨY-VÀO" trên hình (6 − 3 = 3). |
| Bình dòng q = 32 | s07-09b | **Đạt một phần** | "Kết luận: heap thắng khi q lớn" ngầm nói q nhỏ thì không thắng, nhưng chưa ghi thẳng "q = 32: ngang nhau; q = 1 000: gấp ~17 lần". Kết luận đứng *trên* dòng cận từng thao tác, tức kết luận đi trước căn cứ. |
| Viết thống nhất hai cột | s07-09b | **Đạt một phần** | Cả hai nơi nay ghi "≈". Nhưng một cột "≈", hai cột "≤" vẫn so một giá trị xấp xỉ với cận trên. |
| Định nghĩa "thay đỉnh"; dòng cộng số; giải thích hệ số 2 | s07-09b | Chưa | Đây là lỗ hổng lớn nhất của trang. |
| Hình cột thay bảng; "≤ q nút: bộ nhớ O(q)" | s07-09b | Chưa | — |
| Trang "Cải tiến: thay đỉnh" | mới | Chưa | — |
| Bất biến đủ chủ ngữ; lý do "đếm đúng", "kết thúc"; hàng "thứ tự tăng"; hiện theo lượt bấm; hình "biên" | s07-09c | Chưa | Trang không đổi, `mach.md` không có ⟨bấm⟩ nào. |
| Đơn vị 16,5T; tách tính chất khỏi ý tưởng | s07-09 | Chưa | Hai dòng tính chất đứng trước "Lời giải" nhưng dùng "đỉnh", "u" trước khi định nghĩa, nên vẫn là tính chất *của heap*, chưa phải của bài toán. |
| Đổi thứ tự s07-08/s07-08b; O(log q) | s07-08 | Chưa | — |
| Nhắc ví dụ đã giải ở s05-06 | s07-08b | Chưa | — |
| Câu mục đích; hình bốn ô; xếp 12.15 vào "từ khóa" | s07-00 | Chưa | — |
| Nhãn "lá đầy" | s07-02 | Chưa | — |
| hᵢ trên hình; phóng to K₁…K₄ | s07-02b | Chưa | — |
| Câu dự đoán trước chèn 10 | s07-03 | Chưa | Bên trái phía trên "Lời giải" vẫn trống một khoảng lớn, đủ chỗ đặt câu này. |
| Khung g = 0; dòng chèn 11; bit dưới khóa; vế "nên nhân đôi" | s07-05 | Chưa | — |
| Mũi tên trước → sau tách; câu hỏi khóa 39 | s07-05b | Chưa | — |
| "Chưa kể đọc bitmap"; phản ví dụ; nối `takes` | s07-07 | Chưa | — |
| Câu tự kiểm chưa có đáp án sẵn; lời giải ở lượt bấm sau | s07-10 | **Đạt một phần** | Đổi sang k = 3 nhưng bỏ mất vế "mấy LẤY-ĐỈNH" của đề xuất. Đáp án ∅ đã có ở s05-06 và đọc thẳng được từ cột "đếm" (không số nào bằng 3). Lời giải vẫn hiện cùng câu hỏi. |
| Cột "Bài học" | s07-10 | Chưa | — |

**Kết luận đối chiếu:** khoảng 22 đề xuất: 1 đạt, 3 đạt một phần, khoảng 18 chưa làm. Phần đã sửa đúng là những chỗ dễ sửa nhất trên s07-09b. Hai chỗ có giá trị nhất về sư phạm, chứng minh ở s07-09c và cải tiến "thay đỉnh", chưa được đụng tới.

---

## Vấn đề mới hoặc nay rõ hơn

1. **s07-09b quá dày.** Một trang chứa hình heap 4 khung, cột xuất, công thức O(·), dòng nhãn, kết luận, bảng 3 cột và dòng cận từng thao tác. Dòng cuối nằm sát chân trang. Nếu thêm dòng cộng số theo đề xuất thì không còn chỗ, nên phải tách trang (xem đề xuất).
2. **s07-10, câu hỏi k = 3 không bắt chạy lại thuật toán.** Sinh viên nhìn cột "đếm 2, đếm 2, đếm 1, đếm 1" ở s07-09b là trả lời ngay. Câu tự kiểm tốt phải buộc sinh viên mô phỏng heap trên dữ liệu mới.
3. **s07-09, tính chất dùng thuật ngữ chưa định nghĩa.** "Đỉnh nhỏ nhất", "bản sao của u" xuất hiện trước "Lời giải: trộn bằng heap" và trước mã giả, nơi u mới được gán. Người đọc từ trên xuống gặp u trước khi biết u là gì.
4. **s07-07, hàng S2 toàn 0.** Đây là chỗ dạy được hai ý mà trang bỏ qua:
   - bitmap của khoảng rỗng vẫn dài 12 bit;
   - nếu chọn khoảng khéo hơn (ví dụ "từ 80" là một khoảng riêng) thì không cần bước kiểm.

---

## Trình tự NT-DSFA-14

Ba bài 12.9, 12.11, 12.13 là bài luyện cho thuật toán đã đi đủ vòng ở mạch 2, 3, 5, nên khuôn "đề → chạy tay → số kiểm" là hợp lý. K-TRONG-Q là thuật toán mới, đóng vai cải tiến của TRỘN-LẦN-LƯỢT, nên ít nhất phải đi vòng rút gọn. "Thay đỉnh" là cải tiến của K-TRONG-Q, nên cũng cần vòng rút gọn.

| Bước | K-TRONG-Q | Ba bài luyện | Chỗ lệch |
|---|---|---|---|
| Bài toán | s07-08 (câu hỏi), s07-08b (Đầu vào/Đầu ra) | s07-01, 04, 06 | **Lệch:** s07-08 "Nhắc lại heap" đứng *trước* bài toán, lộ công cụ giải trước câu (a) "đề xuất thuật toán". |
| Ví dụ | s07-08b | dữ liệu nhỏ | Không nói ví dụ này đã giải bằng TRỘN-LẦN-LƯỢT ở s05-06 (5 phép so). |
| Ứng dụng thực tế | một dòng "máy tìm kiếm" ở s07-08b | **Thiếu** | 12.13 không nối về "Finance, lương 80 000" (s06-01b). Cả mạch không nối về `takes`. |
| Tính chất bài toán | s07-09, hai dòng | — | **Lệch nội dung:** đó là tính chất của *cách giải bằng heap* (đỉnh, u), chưa phải tính chất của bài toán ("u thỏa ⇔ có trong ≥ k danh sách; mỗi danh sách chứa u ≤ 1 lần"). |
| Ý tưởng | "trộn q danh sách bằng một heap" | — | **Thiếu nửa ý:** không nói heap chứa gì. Câu đó chỉ có ở s07-10. |
| Mã giả có hàm con | s07-09 | "Nhắc lại" ở s07-01, 04 | Không lệch. |
| Chạy tay ngay sau mã giả, hiện dần | s07-09b, 6 lượt bấm | s07-02 → s07-05b | Tốt. 12.11 thiếu bước g = 0 và lần chèn 11. |
| Cài đặt | **Thiếu** | đã có ở mạch 2, 3 | Thiếu: heap giữ cặp (định danh, ℓ), xếp theo định danh rồi theo ℓ; mỗi danh sách một con trỏ vị trí; đọc theo khối cần q bộ đệm và q lần định vị (s05-04). |
| Đánh giá: bất biến | s07-09c | số kiểm | **Lệch:** chi phí (s07-09b) đứng trước tính đúng (s07-09c). Hai hàng chưa có lý do. Thiếu hàng "thứ tự tăng". |
| Đánh giá: thời gian, bộ nhớ, trường hợp | s07-09b | 12.13 có ms | Chỉ có cận trên. Không có bộ nhớ (heap ≤ q cặp so với D tới T định danh). Không nói chi phí heap không phụ thuộc cách chia độ dài, còn TRỘN-LẦN-LƯỢT thì phụ thuộc (L[1] nằm trong D suốt q − 1 lần, như s05-06 đã nói). |
| Cải tiến | cột "thay đỉnh" | — | **Lệch:** chỉ có con số, không có ý tưởng → mã giả → chi phí. |
| Bài tập cuối mạch | s07-10 | — | Câu hỏi có đáp án sẵn; lời giải hiện cùng câu hỏi. |

---

## Đề xuất theo trang

### Năm việc ưu tiên

Làm xong năm việc này thì đa số chỗ "không rút ra được" sẽ hết:

1. Tách s07-09b thành hai trang và thêm dòng cộng số.
2. Thêm trang cải tiến "thay đỉnh".
3. Viết lại s07-09c theo lượt bấm, có hình "biên".
4. Thêm khung g = 0 và dòng chèn 11 ở s07-05.
5. Đổi câu tự kiểm ở s07-10.

### 1. lec12-s07-09b: tách làm hai trang

**s07-09b, chạy tay:** giữ hình heap 4 khung, cột xuất và dòng "T = 6: 6 LẤY-ĐỈNH, 3 ĐẨY-VÀO; kết quả {1, 2}".

- Đặt "≤ q nút: bộ nhớ O(q); D của TRỘN-LẦN-LƯỢT tới T" trên đầu khung heap.

**s07-09d (mới), chi phí:** trang này hiện dần theo lượt bấm.

- *Bấm 1:* O(q) + O(T log(q+1)) và nhãn (1), (2) như hiện có.
- *Bấm 2:* cận từng thao tác, kèm nửa câu lý do:
  - "LẤY-ĐỈNH ≤ 2⌊log₂q⌋: vun xuống, mỗi mức so hai con với nhau, rồi con nhỏ hơn với nút."
  - "ĐẨY-VÀO ≤ ⌊log₂q⌋: vun lên, mỗi mức so với cha."
  - "So với u ≤ 2T: sau mỗi lần lấy so đỉnh mới với u một lần, cộng một lần cho mỗi nhóm."
- *Bấm 3:* dòng cộng số:
  > q = 32, ⌊log₂32⌋ = 5: 2·5·T + 5·(T − q) + 2T ≤ 17T.
  > q = 1 000, ⌊log₂1 000⌋ = 9: 18T + 9T + 2T = 29T.
- *Bấm 4:* hình cột thay cho bảng.
  - Trục dọc "phép so / T", hai nhóm cột q = 32 và q = 1 000.
  - Mỗi nhóm ba cột: trộn lần lượt (cam), heap (lam), thay đỉnh (lam đậm; ở trang này để mờ, nhãn "xem trang cải tiến").
  - Nhóm q = 32: ba cột cao gần nhau (16,5; 17; 12), nhãn "q nhỏ: ngang nhau".
  - Nhóm q = 1 000: cột cam vượt khung, đầu cột ghi "≈ 500"; hai cột lam 29 và 20; nhãn "500/29 ≈ 17 lần".
- *Bấm 5:* "Kết luận: heap thắng khi q lớn; chi phí heap không phụ thuộc độ dài từng danh sách."

### 2. Trang mới "Cải tiến: thay đỉnh" (sau s07-09c), vòng rút gọn

- *Ý tưởng:* LẤY-ĐỈNH rồi ĐẨY-VÀO cùng danh sách ℓ thì vun hai lần. Ghi phần tử kế đè lên đỉnh rồi vun xuống một lần là đủ.
- *Mã giả:* thay ba dòng trong vòng lặp trong:
  ```
  (u, ℓ) ← đỉnh H; đếm ← đếm + 1
  nếu L[ℓ] còn phần tử: THAY-ĐỈNH(H, phần tử kế của L[ℓ], ℓ)
  ngược lại: LẤY-ĐỈNH(H)
  ```
- *Hình:* heap ở bước u = 1 với ba nút (1, data), (1, clean), (2, base).
  - Bên trái, đường cũ: hai mũi tên, "LẤY-ĐỈNH: vun xuống" rồi "ĐẨY-VÀO (2, data): vun lên".
  - Bên phải, THAY-ĐỈNH: (2, data) đè lên (1, data), một mũi tên vun xuống.
  - Nhãn: "1 lần vun thay 2".
- *Chi phí:* "mỗi phần tử ≤ 2⌊log₂q⌋ + 2 phép so: q = 32: 12T; q = 1 000: 20T."

### 3. lec12-s07-09c: lập luận đủ ý, hiện theo lượt bấm

Mỗi hàng hiện ở một lượt bấm; cột ví dụ xám hiện cùng hàng.

- **Bất biến:** "trước mỗi vòng ngoài, heap chứa đúng phần tử đầu chưa lấy của mỗi danh sách chưa hết." Ví dụ: "sau u = 1: (2, data), (2, base), (3, clean)."
- **Đếm đúng:**
  - "u ở đỉnh nên mọi đầu danh sách ≥ u; danh sách đã xếp nên mọi phần tử < u đã ra."
  - "Vậy danh sách nào chứa u thì u đang là đầu của nó, tức đang ở trong heap; tăng nghiêm ngặt nên mỗi danh sách góp một lần."
  - Ví dụ: "u = 2: data, base có 2 ở đầu; đầu clean là 3 > 2."
- **Thứ tự tăng (hàng mới):** "phần tử đẩy vào > u, nên đỉnh sau > u." Ví dụ: "u = 1 → 2 → 3 → 4."
- **Kết thúc:** "mỗi vòng ngoài lấy ≥ 1 phần tử, tổng T, nên dừng sau ≤ T vòng; heap rỗng thì mọi danh sách đã hết."
- **Hình "biên"** bên phải, vẽ tại thời điểm u = 2:
  - ba hàng data [1, 2], clean [1, 3], base [2, 4];
  - một vạch dọc cam gấp khúc: sau ô 1 của data, sau ô 1 của clean, trước ô 2 của base;
  - các ô ngay bên phải vạch (2 của data, 3 của clean, 2 của base) khoanh tròn, nhãn "= heap";
  - nhãn dưới hình: "mọi ô < u nằm bên trái biên, nên mọi bản sao của u nằm ngay tại biên."

### 4. lec12-s07-09 và s07-08: tính chất trước, heap sau

- **s07-08:** chuyển "Nhắc lại heap" sang s07-09, ngay trên mã giả. Đổi O(log(q+1)) thành O(log q), hoặc ghi "(+1: q = 1 vẫn dương)".
- **s07-08b:** thêm một dòng "mạch 5 (s05-06): TRỘN-LẦN-LƯỢT trên ví dụ này: 5 phép so".
- **s07-09:** sắp lại bốn dòng đầu:
  1. "TRỘN-LẦN-LƯỢT: ≤ T(q+1)/2 − T/q **phép so**; q = 32: ≈ 16,5T, tức mỗi phần tử bị so lại khoảng q/2 lần."
  2. *Tính chất bài toán:* "u thỏa ⇔ u có trong ≥ k danh sách; tăng nghiêm ngặt nên mỗi danh sách chứa u nhiều nhất một lần."
  3. *Ý tưởng:* "duyệt định danh theo thứ tự tăng; bước nào cũng chỉ cần phần tử nhỏ nhất trong q đầu danh sách, nên giữ q đầu đó trong một min-heap."
  4. Mã giả.

### 5. lec12-s07-10: câu tự kiểm buộc chạy lại heap

- Thay câu hỏi bằng: "Thêm L(mining) = [2, 3]; q = 4, k = 2: K-TRONG-Q xuất gì, mấy LẤY-ĐỈNH, mấy ĐẨY-VÀO?"
- Lời giải hiện ở lượt bấm sau: "đếm 1: 2, 2: 3, 3: 2, 4: 1 → {1, 2, 3}; T = 8: 8 LẤY-ĐỈNH, 8 − 4 = 4 ĐẨY-VÀO."
- Thêm cột "Bài học", mỗi dòng một câu:
  - "cây chỉ cao ở gốc";
  - "g_j < g: tách, không nhân đôi";
  - "khoảng cho ứng viên, phải kiểm";
  - "heap thắng khi q lớn".

### Ý đồ và dẫn dắt

**lec12-s07-00**

- Viết lại câu: "Mỗi bài kiểm một bất biến bằng một con số; bài cuối: q = 1 000 từ khóa, heap so 29T lần thay cho 500T."
- Đổi dòng nhóm thành "tìm theo khóa: 12.9, 12.11 · nhiều điều kiện: 12.13 · từ khóa: 12.15", khớp cây quyết định ở s06-01a.
- Thêm hình bốn ô ngang. Mỗi ô có tên bài, một hình thu nhỏ (cây, bảng địa chỉ, lưới bit, heap) và số kiểm ("5 lá ở mức 3", "8 = 2³", "S4 ⊇ từ 80", "đếm 2"). Ô heap viền đậm, nhãn "mới".

### Các bài luyện

- **s07-02:** dưới lá [19, 23, 29] ở hình "sau 29" thêm nhãn "lá đầy". Đặt cạnh nhãn "gốc đủ 4 con" có sẵn, kèm câu hỏi nhỏ: "chèn 31: tách mấy nút?"
- **s07-02b:** trên hình đổi "h = 2 → 3" thành "hᵢ = 2 → 3"; phóng to K₁…K₄.
- **s07-03:** đặt vào khoảng trống bên trái, trên "Lời giải", câu dự đoán ở lượt bấm 0: "Chèn 10: cây có cao thêm không?" Trả lời bằng nhãn "4 con: dừng" sẵn có.
- **s07-05:**
  - Thêm khung đầu "g = 0: một thùng [2, 3, 5], g_j = 0; chèn 7: đầy".
  - Thêm dòng xám "chèn 11: 011 → A = [2, 3, 11]" trước khung "chèn 17".
  - Dưới mỗi khóa trong thùng ghi 3 bit nhỏ, đậm bit đang xét. Nhờ vậy "tách lệch: A rỗng" tự hiện ra: 010, 011, 011 đều có bit 2 bằng 1.
  - Viết công thức thành "g_j = g: 2^{g−g_j} = 1 mục, không chia được, nên nhân đôi trước (cả ba lần)".
- **s07-05b:**
  - Thêm mũi tên từ khung "trước tách" sang khung "sau tách", ghi "bit 2: 5, 29 → 0; 7, 23 → 1".
  - Đổi nhãn cạnh E thành câu hỏi "Chèn 39 (111)?". Lượt bấm sau trả lời: "E đầy, mọi giá trị băm trùng 111 → luật dừng: nối tràn."
- **s07-07:**
  - Thêm chữ xám "chưa kể đọc S4, Finance: + 8,2 ms (s05-03a)".
  - Thêm phản ví dụ: "nếu bản ghi 7 (75) thuộc Finance: VÀ cho 7; kiểm lương loại 7."
  - Ghi nhãn cạnh hàng S2: "không ai, vẫn 12 bit".
  - Dòng nối mạch 6: "4 khối: quét thắng; `takes` 400 khối: vài lần đọc rời ≪ quét 44 ms."

---

## Điểm mạnh nên giữ

- **s07-02b:** vạch đứt chỉ cắt hàng khóa; P1–P3 "ở lại" và P4–P5 "sang 29" tô hai màu; nhãn "chép: 29 còn ở lá" và "chuyển: 19 rời nút" đặt cạnh nhau; huy hiệu "ghi" trên đúng 5 nút; công thức t đứng ngay dưới TÁCH-NÚT-TRONG.
- **s07-03:** lá tạm đặt ngay dưới hai lá con; nhánh phải vẽ mờ, nhãn "không đổi"; nhãn "4 con: dừng", "8 < 9".
- **s07-05, s07-05b:** bit đang xét gạch dưới trong bảng địa chỉ; nhãn "tách lệch / thử lại"; ngoặc tên thùng dưới tổng (I2); câu (b) chính xác. Mọi số liệu đã kiểm lại đều đúng (h(x), các thùng A–E, g_j).
- **s07-07:** lưới chia khối; nhãn "7, 10: dưới 80"; màu định vị/truyền khớp mạch 1 và 6.
- **s07-09b:**
  - heap vẽ theo từng nhóm u, khớp cột "xuất"; số nhóm khoanh trên ô đã gạch;
  - hai trường hợp "loại";
  - nhãn (2) nay đủ T − q lần ĐẨY-VÀO;
  - các số 17T, 12T, 29T, 20T, 500T kiểm lại đều đúng.

---

## Chấm điểm

Mục Kể lại gần như không đổi so với vòng trước. Những chỗ vẫn **không rút ra được từ trang chiếu**:

- vai trò của mạch đối với vấn đề trung tâm (s07-00);
- trạng thái g = 0, lần chèn 11, và chuyện gì xảy ra khi chèn thêm vào E (s07-05, s07-05b);
- khi nào bitmap theo khoảng có lợi (s07-07);
- "thay đỉnh" là gì và cách ra các con số ở bảng (s07-09b);
- bộ nhớ của heap (s07-09b).

Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa đạt 9.

Ở ý 3 đã có tiến bộ: nhãn (2) nay đủ. Nhưng cách cộng ra 17T/29T, hệ số 2, log(q+1) và cột "thay đỉnh" vẫn chưa kể được, nên "Liên kết ví dụ–toán" giữ dưới 9.

"Cân bằng trực giác–chứng minh" giữ nguyên vì s07-09c không đổi.

"Mạch dẫn dắt" và "Từ lý thuyết đến thuật toán" giữ nguyên vì các lệch trình tự vẫn còn:

- heap nhắc trước bài toán;
- tính chất viết theo heap;
- chi phí đứng trước tính đúng;
- cải tiến chỉ là một cột số;
- thiếu phần cài đặt;
- câu tự kiểm có đáp án sẵn.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |
