# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `911985b` cộng thay đổi chưa commit; 16 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-08b, lec12-s07-09, lec12-s07-09b, lec12-s07-09c, lec12-s07-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-gd3-2026-12-22-vong6.md`.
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

Bản này sửa đúng phần lớn những chỗ mà vòng trước xếp vào nhóm "cần sửa trước hết":

- **s07-05:** câu (b) về luật dừng đã nói rõ thời điểm: "mỗi lần gặp thùng đầy". Lỗi nội dung của vòng trước đã hết.
- **s07-02b:** khối t = ⌈5/2⌉ = 3 đã đứng ngay dưới dòng TÁCH-NÚT-TRONG.
- **s07-01:** phần "Nhắc lại" đã có quy tắc tách lá [a,b,c,d] → [a,b] | [c,d].
- **s07-08b (trang mới):** có Đầu vào/Đầu ra, giả thiết "tăng nghiêm ngặt", một dòng ứng dụng (máy tìm kiếm) và ví dụ data/clean/base.
- **s07-09b:** có bảng số q = 32 / q = 1 000, cận số phép so của từng thao tác heap, và hai định danh bị loại (3, 4).
- **s07-00:** có con số "29T thay cho 500T".

Còn ba nhóm việc lớn:

1. **s07-09c gần như không đổi.** Bất biến chưa có chủ ngữ, hai hàng "đếm đúng" và "kết thúc" chưa có lý do, bảng chưa hiện theo lượt bấm.
2. **Bảng số mới ở s07-09b gây thêm hai câu hỏi mà trang không trả lời.**
   - Cột "thay đỉnh" là gì: trong cả bài không trang nào định nghĩa.
   - Ở q = 32, heap ≤ 17T còn *lớn hơn* trộn lần lượt 16,5T, nhưng không có lời nào bình về điều này.
3. **Những đề xuất nhỏ cho các bài luyện vẫn chưa làm.** Ví dụ: thiếu lần chèn 11 và trạng thái g = 0 (s07-05), câu hỏi về khóa 39 (s07-05b), chi phí đọc bitmap và quy mô `takes` (s07-07). Ở s07-10, lời giải hiện cùng lúc với câu hỏi.

---

## Kể lại như sinh viên

*(Em đã học mạch 1–6 và chỉ đọc mặt 16 trang của mạch 7.)*

### 1. Ý đồ của phần này

Mạch cuối gồm bốn bài tập.

- Ba bài đầu cho em chạy tay ba cấu trúc đã học trên dữ liệu nhỏ: B+-Tree bậc 4 và băm mở rộng (mười số nguyên tố), bitmap lương theo khoảng (12 giảng viên). Mỗi bài kết thúc bằng một con số để kiểm một bất biến, ví dụ "cả 5 lá ở mức 3" hay "2+1+1+2+2 = 8".
- Bài thứ tư giải lại bài toán "ít nhất k trong q từ khóa" của mạch 5. Lần này dùng một min-heap thay cho TRỘN-LẦN-LƯỢT, nên với q = 1 000 số phép so giảm từ khoảng 500T xuống tối đa 29T. Sau đó có chứng minh tính đúng và bảng tổng kết bốn bất biến.

Những điều **không rút ra được từ trang chiếu (lec12-s07-00):**
- Bốn bài này giúp gì cho vấn đề trung tâm ở s01-05 và s06-01 (bảng `takes` 400 khối, mục tiêu dưới 10 ms).
- Vì sao 12.15 được xếp vào nhóm "nhiều điều kiện", trong khi cây quyết định ở s06-01a tách riêng nhánh "từ khóa".
- Câu "Bốn bài kiểm bằng số một bất biến" đọc dễ vấp: em suýt hiểu "bằng số một" là "bằng con số 1".

### 2. Từng phương pháp

**a) Chèn vào B+-Tree bậc 4 (s07-01 → s07-03)**

- *Ý tưởng:* đặt khóa vào lá. Lá thừa khóa thì tách đôi [a,b] | [c,d] và *chép* c lên cha. Nút trong thừa con trỏ thì giữ 3 con trỏ đầu và *chuyển* khóa thứ ba lên. Cây chỉ cao thêm khi gốc bị tách.
- *Từng bước:*
  - Chèn 7, 17, 23: mỗi lần có một lá tách, và 5, 11, 19 lần lượt được chép lên gốc.
  - Chèn 29: lá [19, 23] nhận thêm 29 mà không tách, gốc đã đủ 4 con.
  - Chèn 31: lá tạm 19, 23, 29, 31 tách và 29 được chép lên. Gốc thành nút tạm 5 con trỏ; P1–P3 ở lại, P4–P5 sang nút mới 29. Khóa 19 rời nút và thành gốc mới, cây cao từ 2 lên 3, có 5 nút được ghi.
  - Chèn 9 vào [5, 7]. Chèn 10 làm lá tách, 9 được chép lên, cha có 4 con nên dừng. Chèn 8: vì 8 < 9 nên 8 vào lá [5, 7].
- *Vì sao đúng:* chỉ TẠO-GỐC-MỚI làm cây cao thêm, nên mọi lá luôn cùng mức (dòng 12.9 ở s07-10).
- *Chỗ còn vấp:*
  - Hình ở s07-02b ghi "h = 2 → 3", còn chữ ghi hᵢ.
  - Ở s07-02, lá [19, 23, 29] không có nhãn "lá đầy". Em chỉ thấy "gốc đủ 4 con" nên chưa đoán được rằng lần sau cả lá lẫn gốc cùng tách.

Phần này em kể lại được gần đủ.

**b) Băm mở rộng (s07-04 → s07-05b)**

- *Ý tưởng:* tra thùng theo g bit đầu của h(x). Gặp thùng đầy thì kiểm luật dừng trước. Nếu luật dừng không chạy thì tách thùng theo thêm một bit; khi chỉ một mục trỏ tới thùng (g_j = g) thì phải nhân đôi bảng trước.
- *Từng bước:*
  - Chèn 7: g = 1, A = [2, 3], B = [5, 7].
  - Chèn 17: g = 2. Cả 2, 3, 11 sang C nên A rỗng; thử lại thì 17 vào A.
  - Chèn 19: g = 3, C = [2], D = [3, 11, 19].
  - Chèn 23 vào B. Chèn 29: B đầy nhưng g_B = 1 < 3, nên chỉ tách thùng; số mục trỏ tới B giảm từ 4 xuống 2. Chèn 31 vào E.
  - Kiểm: 2+1+1+2+2 = 8.
- *Chỗ chưa kể được:*
  - Trạng thái g = 0 với một thùng [2, 3, 5], và lần chèn 11: **không rút ra được từ trang chiếu (lec12-s07-05)**. Thùng A = [2, 3, 11] ở hình "chèn 17" xuất hiện mà không biết 11 vào từ lúc nào.
  - Vì sao "A rỗng": khóa trong thùng ghi bằng số thập phân, nên em phải dò lại bảng (a) để thấy 010, 011, 011 đều có bit 2 bằng 1.
  - Nhãn "luật dừng chưa chạy" đặt ngay cạnh E = [7, 23, 31], cả ba đều 111. Chèn thêm một khóa 111 thì sao: **không rút ra được từ trang chiếu (lec12-s07-05b)**.

**c) Bitmap theo khoảng (s07-06, s07-07)**

- *Ý tưởng:* 11 mức lương gộp thành 4 khoảng, nên chỉ cần 4 bitmap. "Từ 80" nằm trọn trong S4 ("từ 70"). Lấy S4 VÀ Finance được tập ứng viên {2, 9}, rồi đọc bản ghi để kiểm lương.
- *Vì sao phải kiểm:* nhãn "7, 10: dưới 80" cho thấy S4 rộng hơn điều kiện.
- *Chỗ chưa kể được:*
  - Trong ví dụ, bước kiểm không loại ai.
  - Phép so 8,2 ms với 4,4 ms không tính hai lần đọc bitmap. Ở s05-03a, đọc hai bitmap đã tốn 8,2 ms.
  - Khi nào bitmap theo khoảng thật sự có ích, chẳng hạn trên `takes` 400 khối: **không rút ra được từ trang chiếu (lec12-s07-07)**.

**d) K-TRONG-Q bằng min-heap (s07-08 → s07-09c), thuật toán mới**

- *Ý tưởng:* heap giữ phần tử đầu chưa lấy của mỗi danh sách. Đỉnh là định danh nhỏ nhất chưa xét, nên các bản sao của nó ra liền nhau và em chỉ việc đếm.
- *Từng bước:*
  1. Dựng heap từ phần tử đầu của mỗi danh sách, mỗi phần tử kèm tên danh sách.
  2. Xem định danh u ở đỉnh, đặt đếm = 0.
  3. Lấy liên tiếp mọi phần tử có định danh u. Mỗi lần lấy thì tăng đếm và đẩy phần tử kế của danh sách vừa nhả vào heap.
  4. Nếu đếm ≥ k thì xuất u. Lặp lại tới khi heap rỗng.

  Ví dụ ở s07-09b: 1 và 2 có đếm 2 nên được xuất; 3 và 4 có đếm 1 nên bị loại; tổng cộng 6 LẤY-ĐỈNH, 3 ĐẨY-VÀO.
- *Vì sao giải được:* đỉnh nhỏ nhất và các danh sách đã xếp, nên mọi bản sao của u ra liền nhau. Danh sách tăng nghiêm ngặt, nên mỗi danh sách góp u nhiều nhất một lần; vì vậy đếm đúng bằng số danh sách chứa u.
- *Khác trước:* TRỘN-LẦN-LƯỢT trộn q − 1 lần với một danh sách đếm D phình dần. Heap chỉ duyệt một lượt, mỗi phần tử qua heap đúng một lần, mỗi lần tốn khoảng log q phép so.
- *Chỗ chưa kể được:*
  - "Thay đỉnh" là gì, vì sao rẻ hơn: **không rút ra được từ trang chiếu (lec12-s07-09b)**.
  - Ở q = 32, heap ≤ 17T còn lớn hơn 16,5T. Em không biết vậy là heap kém hơn hay hai số không so được với nhau: **không rút ra được từ trang chiếu (lec12-s07-09b)**.
  - Vì sao "phần tử < u đã ra" kéo theo "mọi bản sao u trong heap": ở s07-09c hai vế chỉ nối bằng chữ "nên". Lý do nằm ở s07-09, cách hai trang.
  - Vì sao đầu ra theo thứ tự tăng, như s07-08b hứa: không trang nào chứng minh.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Còn thiếu |
|---|---|---|
| t = ⌈5/2⌉ = 3; P₁P₂P₃ \| P₄P₅; K₃ = 19 (s07-02b) | Nút tạm 5 con trỏ: nút cũ giữ 3 con trỏ đầu, khóa thứ ba rời nút đi lên. | Đủ, nay đứng đúng chỗ. |
| 5 = 2hᵢ + 1 (s07-02b) | Mỗi mức cũ ghi 2 nút, cộng 1 gốc mới; khớp 5 huy hiệu "ghi". | Đủ. |
| h(x) = x mod 8, 3 bit (s07-04, s07-05) | Lấy phần dư khi chia 8, viết thành 3 bit, tra bằng g bit đầu. | Đủ. |
| g_j = g: 2^{g−g_j} = 2⁰ = 1 (s07-05) | Độ sâu cục bộ bằng độ sâu chung thì chỉ một mục trỏ tới thùng. | Thiếu vế kết luận "không chia được mục, nên nhân đôi trước". Thiếu ghi chú công thức này áp cho cả ba hình. |
| 2^{3−1} = 4 → 2^{3−2} = 2 (s07-05b) | B có 4 mục trỏ tới; sau khi g_B tăng thì còn 2. | Đủ. |
| 2+1+1+2+2 = 8 = 2³ (s07-05b) | Cộng số mục của từng thùng được đủ bảng 8 mục, đúng (I2). | Đủ. |
| 2(4 + 0,1) = 8,2 > 4 + 4·0,1 = 4,4 ms (s07-07) | Hai lần đọc rời (định vị và truyền) so với một định vị cộng bốn lần truyền liền. | Không ghi "chưa kể đọc 2 bitmap" như thói quen ở s01-09. |
| T(q+1)/2 − T/q ≈ 16,5T (s07-09) | Chi phí TRỘN-LẦN-LƯỢT khi các danh sách cùng dài T/q. | Đơn vị (phép so) và nghĩa từng số hạng: **không rút ra được từ trang chiếu (lec12-s07-09)**. Chỉ s07-00 ngầm cho biết đơn vị là "so". |
| O(log(q+1)) (s07-08) | Chi phí một lần LẤY-ĐỈNH hoặc ĐẨY-VÀO. | Vì sao q + 1, trong khi s07-09b dùng ⌊log₂ q⌋: **không rút ra được từ trang chiếu (lec12-s07-08)**. |
| O(q) + O(T log(q+1)) (s07-09b) | (1) dựng heap; (2) T lần lấy đỉnh, mỗi lần một log. | Nhãn (2) nay chỉ ghi "T lần LẤY-ĐỈNH", mất phần "T − q lần ĐẨY-VÀO" của vòng trước, dù hình ghi "3 ĐẨY-VÀO". |
| LẤY-ĐỈNH ≤ 2⌊log₂q⌋ · ĐẨY-VÀO ≤ ⌊log₂q⌋ · so với u ≤ 2T (s07-09b) | Cận số phép so cho từng thao tác. | Vì sao mỗi mức so 2 lần khi vun xuống, vì sao so với u ≤ 2T, và cộng thế nào ra 17T, 29T: **không rút ra được từ trang chiếu (lec12-s07-09b)**. |
| Bảng q = 32: 16,5T / ≤ 17T / ≤ 12T; q = 1 000: ≈ 500T / ≤ 29T / ≤ 20T (s07-09b) | Với q = 1 000, heap so ít hơn khoảng 17 lần. | Cột "thay đỉnh" chưa định nghĩa. Ở dòng q = 32 heap không thắng mà trang không nói gì. |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Viết lại câu (b) theo thời điểm | s07-05 | **Đạt** | "mỗi lần gặp thùng đầy, g_j < 3 và giá trị băm không trùng hết": đúng với cả 4 lần gặp thùng đầy (7, 17, 19, 29). |
| Bảng "các lần gặp thùng đầy"; lần chèn 11; vế "nên nhân đôi" | s07-05 | Chưa | Lần chèn 7 từ g = 0 và lần chèn 11 vẫn vắng. |
| Bảng số q = 32 / q = 1 000 | s07-09b | **Đạt, có vấn đề mới** | Các số kiểm lại đều đúng: 10T + 5T + 2T = 17T; 18T + 9T + 2T = 29T; 12T; 20T. Nhưng cột "thay đỉnh" chưa định nghĩa, và việc heap không thắng ở q = 32 chưa được bình. |
| Trường hợp bị loại | s07-09b | **Đạt** | 3 và 4 có "đếm 1 → loại", số xám; kết quả {1, 2}. |
| "≤ q nút: bộ nhớ O(q)" | s07-09b | Một phần | Vẫn chỉ ghi "≤ q nút". |
| Nhãn (2) có T − q lần ĐẨY-VÀO | s07-09b | **Lùi lại** | Nay chỉ còn "(2) T lần LẤY-ĐỈNH". |
| Bất biến đủ chủ ngữ; lý do "đếm đúng", "kết thúc"; hiện theo lượt bấm; hình "biên" | s07-09c | Chưa | Trang không đổi; `mach.md` không có ⟨bấm⟩ nào. |
| Đầu vào/Đầu ra, ứng dụng | s07-08 | **Đạt** (trang mới s07-08b) | Có "tăng nghiêm ngặt", "theo thứ tự tăng", máy tìm kiếm. |
| log(q+1) | s07-08 | Chưa | Nay còn mâu thuẫn với ⌊log₂ q⌋ ở s07-09b. |
| Nghĩa 16,5T; đặt tính chất trước ý tưởng | s07-09 | Chưa | Thứ tự vẫn là "Lời giải: heap" rồi mới đến tính chất. |
| Dòng mục đích có số | s07-00 | **Đạt** | "29T thay cho 500T". |
| Hình bốn ô | s07-00 | Chưa | — |
| Quy tắc tách lá 2 \| 2 | s07-01 | **Đạt** | Thêm cả TÁCH-NÚT-TRONG "giữ t = 3, chuyển K₃". |
| Khối t = ⌈5/2⌉ ngay dưới TÁCH-NÚT-TRONG | s07-02b | **Đạt** | — |
| Đổi "h" thành hᵢ trên hình; phóng to K₁…K₄ | s07-02b | Chưa | — |
| Nhãn "lá đầy"; các lần chèn không tách | s07-02 | Chưa | — |
| Câu dự đoán trước chèn 10 | s07-03 | Chưa | — |
| Bit dưới khóa trong thùng | s07-05 | Chưa | — |
| Mũi tên trước → sau tách; câu hỏi khóa 39 | s07-05b | Chưa | — |
| Phản ví dụ; quy mô `takes` | s07-07 | Chưa | — |
| Câu tự kiểm | s07-10 | Một phần | Có câu hỏi "k = 1?", nhưng lời giải hiện cùng lúc và đáp án đã có sẵn ở s05-06 ("k = 1: cả bốn"). |
| Cột bài học; nối về mạch 6 | s07-10 | Chưa | Câu kết luận lặp tiêu đề đã bỏ, nhưng chưa có gì thay vào. |

**Kết luận đối chiếu:** trong khoảng 22 đề xuất, 8 đã đạt, 3 đạt một phần, 10 chưa làm, 1 lùi lại. Phần đạt tập trung đúng vào nhóm ưu tiên: lỗi ở s07-05, con số ở s07-09b, Đầu vào/Đầu ra, thứ tự hiện ở s07-02b. Riêng s07-09c, phần chứng minh của thuật toán mới duy nhất trong mạch, vẫn chưa được đụng tới.

---

## Vấn đề mới cần nêu riêng

1. **s07-09b, dòng q = 32:** heap ≤ 17T lớn hơn trộn lần lượt 16,5T, nhưng trang không bình luận. Sinh viên sẽ hỏi "vậy heap có tốt hơn không?". Thực ra đây là một bài học hay, cùng tinh thần với s06-00 ("chỉ thắng khi giả thiết đúng"): q nhỏ thì hai cách ngang nhau, heap thắng khi q lớn. Nên nói thẳng điều đó ra.
2. **s07-09b, cột "thay đỉnh":** đây là bước *cải tiến*, nhưng chỉ xuất hiện dưới dạng một con số, không có ý tưởng hay mã giả.
3. **s07-09b, chênh lệch ký hiệu:** cột trộn lần lượt ghi "16,5T" không có ≤ hay ≈, trong khi s07-09 ghi "≈ 16,5T". Cả hai cột đều là cận trên nên nên viết thống nhất.
4. **s07-07, chi phí thiếu khoản đọc bitmap:** "đọc rời khối 1, 3: 8,2 ms" bỏ qua việc đọc S4 và Finance. Mạch 1 (s01-09) có ghi chú xám "chưa kể đọc danh sách"; ở đây nên ghi tương tự.
5. **s07-10, lời giải không theo lượt bấm:** câu hỏi và lời giải hiện cùng lúc, nên câu tự kiểm mất tác dụng.

---

## Trình tự NT-DSFA-14

Ba bài 12.9, 12.11, 12.13 là bài luyện cho những thuật toán đã đi đủ vòng ở mạch 2, 3, 5, nên khuôn "đề → chạy tay → kiểm bằng số" là hợp lý. K-TRONG-Q là thuật toán mới và đóng vai cải tiến của TRỘN-LẦN-LƯỢT, nên phải đi ít nhất vòng rút gọn. Thực tế nó đi gần đủ vòng.

| Bước | K-TRONG-Q | Ba bài luyện | Chỗ lệch |
|---|---|---|---|
| Bài toán | s07-08 (câu hỏi), s07-08b (Đầu vào/Đầu ra) | s07-01, 04, 06 | **Lệch nhẹ:** s07-08 nhắc heap *trước* khi nêu bài toán, làm lộ công cụ giải trước câu (a) "đề xuất thuật toán". |
| Ví dụ | s07-08b | dữ liệu nhỏ | Không nhắc ví dụ này đã được giải bằng TRỘN-LẦN-LƯỢT ở s05-06. |
| Ứng dụng thực tế | một dòng ở s07-08b, đứng trước ví dụ | **Thiếu** | 12.13 không nối về dòng "Finance, lương 80 000" ở s06-01b; cả mạch không nối về `takes`. |
| Tính chất bài toán | s07-09, hai dòng | — | **Lệch:** đứng sau "Lời giải: trộn bằng heap". |
| Ý tưởng | s07-09, một dòng | — | Không nói heap chứa gì. Điều đó chỉ có ở s07-09c và s07-10. |
| Mã giả có hàm con | s07-09 (VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO) | "Nhắc lại" ở s07-01, 04 | Không lệch. |
| Chạy tay ngay sau mã giả, hiện dần | s07-09b, 6 lượt bấm | s07-02 → s07-05b | Tốt. Riêng 12.11 thiếu bước g = 0 và lần chèn 11. |
| Cài đặt | **Thiếu** | đã có ở mạch 2, 3 | Thiếu các ý: heap giữ cặp (định danh, ℓ); mỗi danh sách cần một con trỏ vị trí; đọc theo khối nên cần q bộ đệm và q lần định vị (s05-04). |
| Đánh giá: bất biến | s07-09c | số kiểm | **Lệch:** chi phí ở s07-09b đứng trước tính đúng ở s07-09c. Bảng không hiện theo lượt bấm, hai hàng chưa có lý do, thiếu hàng "xuất theo thứ tự tăng". |
| Đánh giá: thời gian, bộ nhớ, trường hợp | s07-09b | 12.13 có ms | Chỉ có cận trên. Bộ nhớ chỉ ghi "≤ q nút". Không nói heap không phụ thuộc cách chia độ dài danh sách, còn TRỘN-LẦN-LƯỢT thì phụ thuộc. |
| Cải tiến | cột "thay đỉnh" | — | **Lệch:** chỉ có con số, không quay lại ý tưởng → mã giả → chi phí. |
| Bài tập cuối mạch | s07-10 | — | Lời giải hiện cùng câu hỏi; câu hỏi lặp đáp án đã có ở s05-06. |

---

## Đề xuất theo trang

### Cần sửa trước hết

**lec12-s07-09b: định nghĩa "thay đỉnh" và chỉ cách ra các con số**

- Đổi nhãn (2) thành "(2) T lần LẤY-ĐỈNH, T − q lần ĐẨY-VÀO".
- Thêm một dòng cộng số, ngay dưới dòng cận từng thao tác: "q = 32, ⌊log₂32⌋ = 5: 2·5·T + 5·(T − q) + 2T ≤ 17T; thay đỉnh: 2·5·T + 2T = 12T."
- Thêm nửa câu giải thích hệ số 2: "vun xuống: mỗi mức so hai con với nhau, rồi con nhỏ hơn với nút; heap ≤ q nút cao ⌊log₂q⌋."
- Ghi chú dưới bảng: "q = 32: heap ngang trộn lần lượt; q = 1 000: 500T / 29T ≈ 17 lần." Viết cột trộn lần lượt thành "≤ 16,5T" và "≤ 500T" cho thống nhất.
- Nên thay bảng bằng hình hai nhóm cột (q = 32 và q = 1 000), trục dọc "phép so / T", ba cột mỗi nhóm: trộn lần lượt (cam), heap (lam), thay đỉnh (lam đậm). Nhóm q = 32 có ba cột cao gần nhau (16,5; 17; 12); nhóm q = 1 000 có cột cam vượt khung, ghi số 500. Nhãn: "q nhỏ: gần nhau; q lớn: heap thắng".
- Ghi "≤ q nút: bộ nhớ O(q)" ở đầu hình heap.

**Trang "Cải tiến: thay đỉnh" (mới, đặt sau s07-09c), vòng rút gọn**

- *Ý tưởng:* LẤY-ĐỈNH rồi ĐẨY-VÀO cùng một danh sách thì phải vun hai lần. Ghi phần tử kế đè lên đỉnh rồi vun xuống một lần.
- *Mã giả:* trong vòng lặp trong, "nếu L[ℓ] còn phần tử: THAY-ĐỈNH(H, phần tử kế, ℓ); ngược lại: LẤY-ĐỈNH(H)".
- *Hình:* heap ở bước u = 1 với ba nút. Bên trái là đường LẤY-ĐỈNH + ĐẨY-VÀO, hai mũi tên vun xuống rồi vun lên. Bên phải là THAY-ĐỈNH: (2, data) đè lên (1, data), một mũi tên vun xuống.
- *Chi phí:* "2⌊log₂q⌋ + 2 mỗi phần tử: q = 1 000: 20T."
- Từ đó có thể bỏ cột "thay đỉnh" khỏi s07-09b, hoặc để mờ kèm nhãn "xem trang sau".

**lec12-s07-09c: hoàn thiện lập luận, hiện theo lượt bấm**

- Mỗi hàng hiện ở một lượt bấm.
- *Bất biến:* "trước mỗi vòng ngoài, heap chứa đúng phần tử đầu chưa lấy của mỗi danh sách chưa hết." Ví dụ xám: "sau u = 1: (2, data), (2, base), (3, clean)."
- *Đếm đúng:* "u ở đỉnh nên mọi đầu danh sách ≥ u. Các danh sách đã xếp, nên phần tử < u đã ra hết. Vậy danh sách nào chứa u thì u đang là đầu của nó, tức đang ở trong heap." Ví dụ xám: "u = 2: data, base trong heap; đầu của clean là 3 > 2."
- *Thứ tự tăng (hàng mới):* "phần tử đẩy vào > u, nên đỉnh sau lớn hơn u." Ví dụ: "u = 1 → 2 → 3 → 4."
- *Kết thúc:* "mỗi vòng ngoài lấy ≥ 1 phần tử, tổng T phần tử, nên dừng sau ≤ T vòng. Heap rỗng nghĩa là mọi danh sách đã hết."
- *Hình "biên"* đặt bên phải bảng: ba hàng data, clean, base; các ô đã lấy nằm bên trái một vạch dọc cam gấp khúc; các ô ngay bên phải vạch được khoanh, nhãn "= heap". Nhãn dưới hình: "mọi ô < u ở bên trái biên, nên mọi bản sao của u nằm ngay tại biên." Vẽ ở thời điểm u = 2: biên đứng sau 1 của data, sau 1 của clean, trước 2 của base.

**lec12-s07-09: đơn vị và thứ tự**

- Dòng đầu: "TRỘN-LẦN-LƯỢT (s05-06): q − 1 lần trộn, D phình tới (i − 1)T/q; ≤ T(q+1)/2 − T/q **phép so**; q = 32: ≈ 16,5T, tức mỗi phần tử bị so lại khoảng q/2 lần."
- Sắp lại theo thứ tự:
  1. Tính chất: "u thỏa ⇔ u có trong ≥ k danh sách; tăng nghiêm ngặt nên mỗi danh sách chứa u nhiều nhất một lần."
  2. Ý tưởng: "duyệt định danh theo thứ tự tăng; mỗi bước chỉ cần phần tử nhỏ nhất trong q đầu danh sách, nên giữ q đầu đó trong một min-heap."
  3. Mã giả.

### Ý đồ và dẫn dắt

**lec12-s07-00**
- Sửa câu thành: "Mỗi bài kiểm một bất biến bằng một con số; bài cuối: q = 1 000 từ khóa, heap so tới 29T lần thay cho 500T."
- Thêm hình bốn ô ngang, mỗi ô có tên bài, một hình nhỏ (cây, bảng địa chỉ, lưới bit, heap) và số kiểm ("5 lá ở mức 3", "8 = 2³", "S4 ⊇ từ 80", "đếm 2"). Ô heap viền đậm, nhãn "mới".
- Xếp 12.15 vào nhóm "từ khóa" cho khớp cây quyết định ở s06-01a.

**lec12-s07-08 và s07-08b**
- Đổi thứ tự hai trang: bài toán, Đầu vào/Đầu ra và ví dụ đi trước; "Nhắc lại heap" chuyển sang s07-09, ngay cạnh ý tưởng.
- Đổi O(log(q+1)) thành O(log q), hoặc thêm "(+1: q = 1 vẫn dương)".
- Ở s07-08b thêm: "mạch 5 (s05-06) đã giải ví dụ này bằng TRỘN-LẦN-LƯỢT: 5 phép so, cận 10."

### Các bài luyện

- **s07-02:** thêm nhãn "lá đầy" dưới [19, 23, 29] ở hình "sau 29".
- **s07-02b:** trên hình, đổi "h = 2 → 3" thành "hᵢ = 2 → 3"; phóng to K₁…K₄.
- **s07-03:** đặt câu dự đoán vào chỗ trống phía trên "Lời giải": "Chèn 10: cây có cao thêm không?"
- **s07-05:**
  - Thêm khung nhỏ đầu tiên "g = 0: một thùng [2, 3, 5], g_j = 0; chèn 7: đầy".
  - Thêm một dòng xám "chèn 11: 011 → A = [2, 3, 11]" trước khung "chèn 17".
  - Dưới mỗi khóa trong thùng ghi 3 bit nhỏ, làm đậm bit đang xét. Khi đó "tách lệch: A rỗng" tự hiện ra: 2, 3, 11 đều có bit 2 bằng 1.
  - Công thức viết thành: "g_j = g: 2^{g−g_j} = 1 mục, không chia được, nên nhân đôi trước (cả ba lần)".
- **s07-05b:**
  - Thêm mũi tên từ "trước tách" sang "sau tách", ghi "bit 2: 5, 29 → 0; 7, 23 → 1".
  - Đổi nhãn cạnh E thành câu hỏi "Chèn 39 (111) thì sao?". Lượt bấm sau trả lời: "E đầy, mọi giá trị băm trùng 111 → luật dừng: nối tràn."
- **s07-07:**
  - Thêm chữ xám "chưa kể đọc 2 bitmap: 8,2 ms (s05-03a)".
  - Thêm phản ví dụ: "nếu 7 (75) thuộc Finance: VÀ cho 7; kiểm lương loại 7."
  - Thêm dòng nối về mạch 6: "bảng 4 khối: quét thắng; `takes` 400 khối: 2 lần đọc rời 8,2 ms ≪ quét 44 ms."
- **s07-10:**
  - Lời giải hiện ở lượt bấm sau.
  - Thay câu hỏi k = 1 bằng câu chưa có đáp án sẵn, ví dụ "chèn 39 vào bảng băm ở s07-05b" hoặc "k = 3 trong ví dụ heap: xuất gì, mấy LẤY-ĐỈNH?" (đáp án: không xuất gì, vẫn 6 LẤY-ĐỈNH).
  - Thêm cột "Bài học" mỗi dòng một câu: "cây chỉ cao ở gốc"; "g_j < g: tách, không nhân đôi"; "khoảng cho ứng viên, phải kiểm"; "heap thắng khi q lớn".

---

## Điểm mạnh nên giữ

- **s07-02b:** vạch đứt chỉ cắt hàng khóa; P1–P3 "ở lại" và P4–P5 "sang 29" tô hai màu; nhãn "chép: 29 còn ở lá" và "chuyển: 19 rời nút" đặt cạnh nhau; huy hiệu "ghi" trên đúng 5 nút. Công thức t nay đứng đúng chỗ.
- **s07-03:** lá tạm đặt ngay dưới hai lá con; nhánh phải vẽ mờ, nhãn "không đổi"; các nhãn "4 con: dừng" và "8 < 9".
- **s07-05, s07-05b:** bit đang xét gạch dưới trong bảng địa chỉ; nhãn "tách lệch / thử lại"; ngoặc tên thùng dưới tổng (I2). Câu (b) nay chính xác.
- **s07-07:** lưới chia khối; nhãn "7, 10: dưới 80"; màu định vị/truyền khớp mạch 1 và 6.
- **s07-08b:** khuôn Đầu vào/Đầu ra giống s05-05, dùng lại ví dụ của mạch 5.
- **s07-09b:** heap vẽ theo từng nhóm, khớp cột "xuất"; số nhóm khoanh tròn trên ô đã gạch; hai trường hợp "loại"; bảng số đúng và kiểm được.

---

## Chấm điểm

Mục Kể lại đã đầy đủ hơn rõ rệt: quy tắc tách lá, thời điểm xét luật dừng, Đầu vào/Đầu ra, trường hợp bị loại, con số heap thắng bao nhiêu. Nhưng vẫn còn những chỗ không rút ra được từ trang chiếu:
- vai trò của mạch với vấn đề trung tâm (s07-00);
- trạng thái g = 0 và lần chèn 11, chuyện gì xảy ra khi chèn thêm vào E (s07-05, s07-05b);
- khi nào bitmap theo khoảng có lợi (s07-07);
- "thay đỉnh" là gì, và dòng q = 32 (s07-09b).

Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa đạt 9.

Ở ý 3, công thức 16,5T (đơn vị), log(q+1) và cách cộng ra 17T/29T vẫn chưa kể được chỉ từ trang, nên "Liên kết ví dụ–toán" dưới 9. Tiêu chí này vẫn tăng nhờ bảng số và cận từng thao tác.

"Cân bằng trực giác–chứng minh" giữ nguyên vì s07-09c không đổi, và các cận ở s07-09b được nêu mà không có lý do.

"Mạch dẫn dắt" và "Từ lý thuyết đến thuật toán" tăng nhờ s07-08b và thứ tự ở s07-02b. Hai tiêu chí này vẫn bị kéo xuống vì: s07-09 đặt ý tưởng trước tính chất, chi phí đứng trước tính đúng, cải tiến "thay đỉnh" không có ý tưởng hay mã giả, thiếu phần cài đặt, và lời giải ở s07-10 hiện cùng câu hỏi.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |
