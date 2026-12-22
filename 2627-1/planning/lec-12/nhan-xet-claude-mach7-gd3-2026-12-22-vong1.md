# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `5d4c169` cộng thay đổi chưa commit; 14 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-10).
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/7

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo nhận xét mạch 7 (lec12-s07): Bài tập trên lớp

---

## Kể lại như sinh viên

*(Vai một sinh viên lần đầu học phần này, đã học mạch 1–6, chỉ đọc ảnh và chữ trên 14 trang của mạch 7.)*

### 1. Ý đồ của phần này

Phần này cho em chạy tay ba thao tác đã học trên dữ liệu nhỏ: tách nút khi chèn vào B+-Tree, tách thùng khi chèn vào bảng băm mở rộng, và phép VÀ trên bitmap. Sau đó phần này giới thiệu một thuật toán mới cho bài toán "tài liệu chứa ít nhất k trong q từ khóa": trộn cả q danh sách trong một lượt nhờ min-heap. Thứ tự đi là B+-Tree, băm mở rộng, bitmap, heap. Trang cuối gom lại: bài nào cũng có một tính chất kiểm được bằng một con số.

Phần **vì sao** chỉ có ở bài heap: trang lec12-s07-09 cho biết cách trộn lần lượt tốn khoảng 16,5T phép so khi q = 32. Ba bài đầu để làm gì thì **không rút ra được từ trang chiếu (lec12-s07-00)**. Trang này chỉ liệt kê số bài, không nói ba bài kiểm điều gì, cũng không nhắc lại vấn đề trung tâm của bài (400 khối, 100 truy vấn mỗi giây, mục tiêu 10 ms).

### 2. Từng phương pháp

**a) Chèn vào B+-Tree bậc 4 (lec12-s07-01 → s07-03)**
- *Ý tưởng:* chèn vào lá; lá quá đầy thì tách đôi và đẩy một khóa lên cha; cha quá đầy thì tách tiếp; khi tách tới gốc thì cây cao thêm một mức.
- *Từng bước:* tìm lá chứa khóa và đặt khóa vào. Nếu lá có 4 khóa (quá 3), em chia 2 | 2 và **chép** khóa đầu của lá mới lên cha; khóa này vẫn nằm ở lá. Nếu cha có 5 con trỏ (quá 4), em chia 3 | 2 con trỏ; khóa ở giữa (19) **chuyển** lên và rời khỏi nút. Nếu nút vừa tách là gốc thì em tạo gốc mới, chiều cao tăng từ 2 lên 3.
- *Vì sao giải được:* tách đôi giữ độ đầy của nút. Chiều cao chỉ tăng ở gốc nên mọi lá luôn cùng mức.
- *Khác trước:* đây là cùng thuật toán của mạch 2, chỉ chạy trên số.
- *Chỗ em không tự kể được:*
  - Quy tắc lá 4 khóa chia **2 | 2**, tức lá cũ giữ ⌈n/2⌉ khóa, không có trên trang s07-01. Em chỉ đoán ra nhờ ví dụ [2, 3], [5, 7] ở s07-02.
  - Câu (a) yêu cầu "ghi cây sau mỗi lần tách". Hình ở s07-02 lại vẽ "sau 29", là một lần chèn không tách, và không có cây "sau 23". **Không rút ra được từ trang chiếu** cây sau lần tách thứ ba trông thế nào, dù có thể suy từ hình "sau 29".

**b) Băm mở rộng (lec12-s07-04 → s07-05b)**
- *Ý tưởng:* chọn thùng theo g bit đầu của giá trị băm; thùng đầy thì chia theo thêm một bit.
- *Từng bước:* đổi h(x) ra 3 bit. Khi thùng đầy, em kiểm luật dừng trước. Nếu thùng chỉ có một mục trỏ tới (g_j = g) thì nhân đôi bảng rồi tách thùng. Nếu có nhiều mục trỏ tới (g_j < g) thì tách thùng ngay, không nhân đôi. Sau đó em thử chèn lại.
- *Vì sao giải được:* mỗi lần chỉ đọc và ghi lại một thùng, không phải băm lại cả tệp.
- *Chỗ em không tự kể được:*
  - Ở lần chèn 17, **không rút ra được từ trang chiếu (s07-05)** vì sao cả 2, 3, 11 cùng sang C và A bị bỏ trống. Trang không tô bit thứ 2 của 010, 011, 011, cũng không có hình bảng địa chỉ cho các trạng thái g = 1, 2, 3; chỉ có một dòng chữ dài trong bảng.
  - Câu "luật dừng không chạy (… giá trị băm khác nhau)" làm em khó hiểu, vì trong C = [2, 3, 11] thì 3 và 11 cùng là 011.
  - Luật dừng ở mạch 3 dùng 32 bit. Trang không nói rằng ở bài này 32 được thay bằng 3.

**c) Bitmap theo khoảng và phép VÀ (lec12-s07-06, s07-07)**
- *Ý tưởng:* gộp 11 mức lương thành 4 khoảng, mỗi khoảng một hàng bit, rồi lấy VÀ với bitmap Finance.
- *Từng bước:* với mỗi bản ghi, em đặt bit 1 vào hàng của khoảng chứa lương bản ghi đó. "Từ 80" nằm trọn trong S4 (từ 70), nên em lấy S4 VÀ Finance, được bản ghi 2 và 9. Sau đó em đọc hai bản ghi này để kiểm lương thật.
- *Vì sao giải được:* chỉ cần 4 bitmap thay vì 11; phép VÀ làm trên cả từ máy.
- *Chỗ em không tự kể được:* **không rút ra được từ trang chiếu (s07-07)** quy tắc chung rằng bitmap theo khoảng chỉ cho một *tập ứng viên lớn hơn đáp án*. Ví dụ ở đây không loại được ai: cả 2 và 9 đều thỏa. Vì vậy em không thấy tận mắt vì sao bước kiểm lại là bắt buộc. Nhãn "7, 10: dưới 80" có gợi ý, nhưng 7 và 10 lại không thuộc Finance.

**d) K-TRONG-Q bằng min-heap (lec12-s07-08 → s07-09b), thuật toán mới**
- *Ý tưởng:* luôn giữ trong heap phần tử đầu chưa xử lý của mỗi danh sách, nên đỉnh heap là định danh nhỏ nhất còn lại.
- *Từng bước:*
  1. Đưa phần tử đầu của mỗi danh sách vào heap, kèm tên danh sách.
  2. Xem định danh u ở đỉnh. Lấy ra liên tiếp mọi phần tử có định danh u và đếm số lần lấy. Mỗi lần lấy từ danh sách nào thì đẩy phần tử kế tiếp của danh sách đó vào heap.
  3. Nếu số đếm ≥ k thì xuất u.
  4. Lặp lại cho tới khi heap rỗng.
- *Vì sao giải được:* các bản sao của u ra liền nhau, nên số đếm chính là số danh sách chứa u. Mỗi định danh qua heap đúng một lần.
- *Khác trước:* TRỘN-LẦN-LƯỢT so lại các định danh của danh sách đầu ở mỗi lần trộn, tới q − 1 lần. Heap thì làm mỗi phần tử một lần lấy ra, giá khoảng log q.
- *Chỗ em không tự kể được:*
  - **Không rút ra được từ trang chiếu (s07-09b)** vì sao "u ra liền nhau". Trang chỉ ghi bất biến mà không lập luận. Trang cũng không nói lập luận cần mỗi danh sách *tăng nghiêm ngặt*, tức mỗi định danh xuất hiện nhiều nhất một lần trong mỗi danh sách.
  - **Không rút ra được từ trang chiếu (s07-09b)** heap nhanh hơn bao nhiêu khi q = 32. Trang chỉ ghi "theo q" và "theo log", không có số tương ứng với 16,5T.
  - Trang không ghi Đầu vào/Đầu ra cạnh mã giả, cũng không nói về bộ nhớ.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| t = ⌈(n+1)/2⌉ = ⌈5/2⌉ = 3; P₁,P₂,P₃ \| P₄,P₅; K_t = K₃ = 19 (s07-01, s07-02b) | Nút tạm có n + 1 = 5 con trỏ; nút cũ giữ t = 3 con trỏ đầu; khóa thứ t được chuyển lên cha. | Hình không đánh chỉ số K₁…K₄ dưới 5, 11, 19, 29, nên em phải tự đếm mới biết K₃ = 19. Ký hiệu "3 \| 2 con trỏ" ở s07-01 khó hiểu. |
| h_i = 2 → 3 (s07-02b) | Số mức của cây tăng thêm 1, và chỉ tăng khi tạo gốc mới. | Đủ. |
| h(x) = x mod 8, viết thành 3 bit (s07-04, s07-05) | Phần dư khi chia 8 cho biết thùng; bit đầu dùng để tra bảng. | Đủ. |
| 2^{g−g_j} (s07-05, s07-05b) | Số mục của bảng trỏ tới thùng j. Bằng 1 nghĩa là không chia được mục, phải nhân đôi bảng; bằng 4 → 2 nghĩa là tách B thì một nửa số mục chuyển sang E. | Đủ. |
| 2 + 1 + 1 + 2 + 2 = 8 = 2³ (s07-05b) | Cộng số mục của từng thùng thì được đúng số mục của bảng. | **Không rút ra được từ trang chiếu (s07-05b)** số hạng nào ứng với thùng nào. Công thức lại đứng sau câu "không thùng nào phải nối tràn", trong khi nó kiểm số mục chứ không kiểm tràn. |
| 2(4 + 0,1) = 8,2 ms > 4 + 4·0,1 = 4,4 ms (s07-07) | Hai lần đọc rời (khối 1 và 3), mỗi lần gồm định vị và truyền, so với quét liền 4 khối: một lần định vị và 4 lần truyền. | Số "4" chỉ số khối và số "4" chỉ 4 ms định vị đứng cạnh nhau, màu gần giống nhau, dễ lẫn. |
| T = Σ\|L(x_i)\| = 6 (s07-08) | Tổng độ dài các danh sách đảo. | Đủ. |
| T(q+1)/2 − T/q ≈ 16,5T với q = 32 (s07-09) | Số phép so của TRỘN-LẦN-LƯỢT. | **Không rút ra được từ trang chiếu (s07-09)** từng số hạng đo gì, và giả thiết mỗi danh sách dài T/q. Em phải nhớ lại lec12-s05-06. |
| O(q) + O(T log(q+1)) (s07-09b) | (1) Dựng heap từ q phần tử đầu. (2) T lần lấy đỉnh, mỗi lần tốn cỡ log của kích thước heap. | Trang không nói vì sao là log(q+1) thay vì log q, và không nhắc T − q lần ĐẨY-VÀO được gộp vào số hạng (2). |

---

## Phân tích theo trình tự NT-DSFA-14

Ba bài 12.9, 12.11, 12.13 luyện các thuật toán đã đi đủ vòng ở mạch 2, 3, 5, nên chỉ cần chạy tay và kiểm bất biến. K-TRONG-Q là thuật toán mới, nên ít nhất phải đi vòng rút gọn: ý tưởng, mã giả, độ phức tạp. Câu hỏi (a) của bài 12.15 còn đòi "giải thích vì sao đúng".

| Bước chuẩn | Hiện trạng | Lệch |
|---|---|---|
| Bài toán | Có ở s07-01, s07-04, s07-06, s07-08 | s07-00 không nêu mục đích chung của mạch. s07-08 không ghi Đầu vào/Đầu ra theo khuôn của mạch 2–5. |
| Ví dụ | Dữ liệu nhỏ, tốt | Không lệch. |
| Ứng dụng thực tế | **Thiếu** | Ở s07-08, bài "ít nhất k trong q" không nhắc máy tìm kiếm, dù lec12-s01-10 đã liệt kê "đủ vài từ khóa". Ba bài đầu không nối lại tình huống hệ đăng ký môn học (`takes`). |
| Tính chất của bài toán | **Thiếu** cho K-TRONG-Q | Trang không nêu: danh sách tăng nghiêm ngặt; phần tử nhỏ nhất trong các phần tử đầu là nhỏ nhất toàn cục. Đây chính là nền của tính đúng. |
| Ý tưởng | Một câu ở s07-09 | Quá gọn, không có hình trực quan. |
| Mã giả có hàm con, gọi lại | Có ở s07-09, có VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO | Thiếu Đầu vào/Đầu ra ngay cạnh mã giả. |
| Chạy tay ngay sau mã giả, hiện dần | Có ở s07-09b, 5 lượt bấm | Tốt. Riêng s07-05 (băm) chỉ có bảng chữ, không có hình hiện dần cho g = 1, 2, 3. |
| Cài đặt | **Thiếu** | Không nói gì về heap lưu cặp (định danh, ℓ), cách phá hòa khi trùng định danh, hay đọc danh sách theo khối. |
| Đánh giá | Có một phần | Bất biến chỉ được *nêu*, chưa có cách giữ bất biến. Không nói bộ nhớ: heap O(q), còn TRỘN-LẦN-LƯỢT cần D tới T phần tử. Không phân tích tốt nhất/xấu nhất. Không có số cụ thể để so 16,5T với chi phí heap. Ba bài đầu không có chi phí: số nút ghi khi chèn 31, số lần nhân đôi và tách; chỉ bài bitmap có. |
| Cải tiến | **Thiếu** | Ví dụ: với k = q thì dùng giao có nhảy cóc; heap chỉ thắng rõ khi q lớn. |
| Bài tập cuối mạch | s07-10 là bảng tổng kết | Chấp nhận được với mạch bài tập, nhưng thiếu một câu tự kiểm, chẳng hạn đổi k = 3 hoặc q = 1000. |

Một chỗ lệch thứ tự nhỏ: ở s07-09, công thức chi phí của cách cũ (TRỘN-LẦN-LƯỢT) đặt trước "Lời giải". Làm vậy để tạo động cơ cải tiến là hợp lý, nhưng công thức xuất hiện không kèm giả thiết. Ở s07-05b thì câu kết luận "(c) không nối tràn" lại đứng ngay trên một công thức kiểm bất biến I2, nên hai ý bị đặt sai cặp.

---

## Vấn đề và đề xuất theo trang

**lec12-s07-00: thiếu "vì sao"**
- Thêm một dòng nêu mục đích: "Mỗi bài kiểm một bất biến đã chứng minh ở mạch 2, 3, 5; bài cuối cải tiến TRỘN-LẦN-LƯỢT từ ≈16,5T xuống ≈T·log q".
- Hình đề xuất: bốn ô ngang (B+-Tree, Băm mở rộng, Bitmap, Heap). Dưới mỗi ô ghi mạch gốc (2, 3, 5, 5) và bất biến sẽ kiểm (mọi lá cùng mức; 2^{g−g_j} mục mỗi thùng; khoảng chứa trọn điều kiện; heap giữ phần tử đầu chưa lấy). Ô Heap viền đậm, gắn nhãn "mới".

**lec12-s07-01**
- Phần "Nhắc lại" nên có thêm *quy tắc tách lá*, ví dụ một dải nhỏ: lá tạm [a b c d] → [a b] | [c d], với c chép lên.
- Thay "3 | 2 con trỏ" bằng "nút tạm 5 con trỏ → giữ 3 | 2 sang nút mới".

**lec12-s07-02**
- Bảng nên có đủ 10 lần chèn. Các lần không tách (2, 3, 5, 11, 19) ghi bằng chữ xám "vào lá […]", để sinh viên thấy cả chuỗi.
- Hình thứ ba đổi thành "sau 23", vì câu (a) hỏi cây sau mỗi lần tách. Nếu muốn giữ trạng thái trước khi chèn 31 thì thêm một cây "sau 29", nhãn "không tách, lá đầy 3".

**lec12-s07-02b**
- Ghi K₁ = 5, K₂ = 11, K₃ = 19, K₄ = 29 dưới các ô của gốc tạm để nối thẳng vào công thức K_t = K₃.
- Thêm một dòng chi phí nối về lec12-s02-14: "ghi 2 lá + 2 nút trong + gốc mới = 5 = 2h_i + 1 nút, với h_i = 2". Dòng này cho bài tập một con số đánh giá.
- Phần chữ bên trái lặp lại hình. Có thể rút còn ba nhãn "chép / chuyển / gốc mới" đặt cạnh hình.

**lec12-s07-03**: hình tốt. Có thể thêm một câu hỏi dự đoán trước lượt bấm 2: "Chèn 10: cây cao thêm không?"

**lec12-s07-04**
- Ghi rõ: "luật dừng: g_j = **3** (thay 32), hoặc mọi bản ghi trong thùng cùng 3 bit".

**lec12-s07-05: cần sửa trước hết**
- Sửa câu luật dừng thành: "không thùng đầy nào có mọi bản ghi cùng giá trị băm. Ví dụ C = [2, 3, 11]: 3 và 11 trùng 011 nhưng 2 khác". Câu hiện tại "giá trị băm khác nhau" sai với dữ liệu.
- **Hình đề xuất**, hiện dần ba lượt bấm, mỗi lượt một bảng địa chỉ thu nhỏ như phong cách s07-05b:
  1. g = 1: mục 0 → A [2, 3], mục 1 → B [5, 7]; bit 1 của từng khóa viền đậm.
  2. g = 2: mục 00 → A, 01 → C. Tô bit 2 của 0**1**0, 0**1**1, 0**1**1, cả ba bằng 1; nhãn "tách lệch: cả ba sang C, A rỗng"; rồi 17 (0**0**1) vào A.
  3. g = 3: C tách theo bit 3; 2 (01**0**) ở lại C, còn 3, 11 (01**1**) sang D cùng 19.

  Trường hợp tách lệch là chỗ sinh viên dễ vấp nhất, đáng có một nhãn riêng. Nên thêm một câu: "nếu 17 rơi vào 01 thì vòng *lặp* trong CHÈN-MỞ-RỘNG phải tách thêm một lần".

**lec12-s07-05b**
- Hình hiện có các đường từ 100 và 101 tỏa tới cả B cũ lẫn B mới, cắt nhau. Nên tách thành hai khung "trước tách | sau tách" đặt cạnh nhau. Trong khung sau, chỉ giữ 100, 101 → B [5, 29] và 110, 111 → E [7, 23, 31].
- Đặt ngoặc dưới tổng: 2 = 2^{3−2} (A) + 1 (C) + 1 (D) + 2 (B) + 2 (E) = 8.
- Tách hai ý của câu (c): "không nối tràn vì luật dừng chưa bao giờ chạy" và "bất biến I2: tổng số mục = 2^g".
- Thêm dòng tổng kết chi phí: "3 lần NHÂN-ĐÔI-BẢNG, 4 lần TÁCH-THÙNG; mỗi lần tách: 1 đọc + 2 ghi" (nối về lec12-s03-10).

**lec12-s07-06 / s07-07**
- Nêu thành quy tắc: "bitmap theo khoảng cho **tập ứng viên ⊇ đáp án**; khoảng chỉ chứa trọn điều kiện thì phải đọc bản ghi để lọc".
- Thêm một ô *phản ví dụ* trên lưới: "giả sử bản ghi 7 (75) thuộc Finance → VÀ cho {2, 7, 9}; kiểm lương loại 7". Như vậy bước kiểm có tác dụng nhìn thấy được.
- Gợi ý thêm một câu hỏi: "nếu đặt ranh giới S4 ở 80 thì có cần kiểm không?"
- Nối về quy mô thật: "với `takes` 400 khối: 2 lần đọc rời 8,2 ms ≪ quét 44 ms". Như vậy kết luận "bảng 4 khối thì quét rẻ hơn" không làm sinh viên nghĩ bitmap vô ích.
- Tô số khối "4" trong 4·0,1 bằng màu trung tính, tách khỏi 4 ms định vị.

**lec12-s07-08**
- Thêm Đầu vào/Đầu ra: "q danh sách đảo **tăng nghiêm ngặt**, tổng dài T; k" → "định danh nằm trong ≥ k danh sách, tăng dần".
- Thêm dòng ứng dụng: máy tìm kiếm trả trang chứa ít nhất 2 trong 3 từ của truy vấn, nằm giữa VÀ (quá ít) và HOẶC (quá nhiều).

**lec12-s07-09: cần sửa trước hết**
- Dưới công thức 16,5T ghi giả thiết "mỗi danh sách dài T/q". Thêm *hình trực quan* đặt cạnh nhau:
  - Trái, "TRỘN-LẦN-LƯỢT": dải D dài dần qua q − 1 lần trộn; các ô của L(x₁) tô đậm ở mọi lần, nhãn "so q − 1 lần".
  - Phải, "heap": q cột danh sách xếp dọc; hàng ngang "đầu chưa lấy" gồm q ô, viền khung là heap; mũi tên chỉ ô nhỏ nhất; nhãn "mỗi ô qua heap 1 lần".
- Mở rộng câu ý tưởng thành hai câu: "Đỉnh heap là định danh nhỏ nhất chưa xử lý; vì mỗi danh sách tăng, mọi bản sao của nó đang ở hàng đầu cùng lúc, nên lấy hết chúng là đếm đủ."

**lec12-s07-09b: cần sửa trước hết**
- Thay câu bất biến hiện có bằng lập luận ba dòng:
  1. *Khởi tạo:* heap có phần tử đầu của mỗi danh sách.
  2. *Giữ:* lấy (u, ℓ) thì đẩy phần tử kế của L[ℓ]. Phần tử này lớn hơn u nghiêm ngặt, nên không nhập nhóm u.
  3. *Kết thúc nhóm:* khi đỉnh lớn hơn u, mọi danh sách chứa u đã nhả u đúng một lần, nên đếm bằng số danh sách chứa u.
- Thêm số liệu so sánh: "q = 32: TRỘN-LẦN-LƯỢT ≈ 16,5T; heap: T lần LẤY-ĐỈNH, mỗi lần ≈ log₂ 33 ≈ 5 mức → cỡ 5T. q = 1000: ≈ 500T so với ≈ 10T. Với q = 3 nhỏ, hai cách xấp xỉ nhau."
- Thêm một dòng bộ nhớ (heap ≤ q phần tử; D tới T) và một dòng cài đặt ("heapq với bộ (định danh, ℓ); trùng định danh thì phá hòa theo ℓ, không ảnh hưởng kết quả").
- Ghi rõ nhãn (2): "T lần LẤY-ĐỈNH và T − q lần ĐẨY-VÀO".

**lec12-s07-10**
- Sửa ô "2 + 1 + 1 + 2 + 2 = 8" để không bị ngắt dòng.
- Thêm cột "Bài học / chi phí": 5 nút ghi khi tạo gốc; 1 đọc + 2 ghi mỗi lần tách; bitmap khoảng cần kiểm lại; heap ≈ T log q so với ≈ qT/2.
- Kết bằng một câu tự kiểm, ví dụ "k = 3 trên ví dụ: heap xuất gì, sau bao nhiêu lần LẤY-ĐỈNH?"

---

## Điểm mạnh nên giữ

- Hình s07-02b đánh số bước ①–⑥ trùng đúng tên hàm CHÈN-VÀO-CHA, TÁCH-NÚT-TRONG, TẠO-GỐC-MỚI. Cặp nhãn "chép: 29 còn ở lá" và "chuyển: 19 rời nút" phân biệt rõ hai kiểu tách.
- s07-03 làm mờ nhánh phải với nhãn "không đổi"; nhãn "8 < 9" giải thích vì sao 8 vào lá trái.
- Lưới bitmap s07-07 chia khối, gạch dưới 7 và 10, viền cột 2 và 9.
- Hình heap s07-09b có số nhóm ghi trên phần tử đã gạch trong danh sách, khớp với cột "xuất", và có các con số 6 LẤY-ĐỈNH, 3 ĐẨY-VÀO.
- Trang tổng kết có ý hay: mỗi bài một bất biến kiểm được bằng một số.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 7 |
