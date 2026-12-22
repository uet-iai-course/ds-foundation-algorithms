# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9`; 14 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-gd3-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
Đã đọc xong 14 trang, `mach.md`, nhận xét trước và phần nền ở các mạch 2, 3, 5, 6. Dưới đây là báo cáo.

---

# Nhận xét bản chỉnh sửa mạch 7 "Bài tập trên lớp" (lec12-s07), vòng 3

## Kể lại như sinh viên

*(Tôi đóng vai sinh viên đã học mạch 1–6 và chỉ đọc 14 ảnh trang của mạch 7.)*

### 1. Ý đồ của phần này

Phần này cho em chạy tay ba cấu trúc đã học trên dữ liệu nhỏ: chèn mười số nguyên tố vào B+-Tree bậc 4, chèn cũng mười số đó vào bảng băm mở rộng, và dùng bitmap theo khoảng lương để lọc. Bài cuối (12.15) làm lại bài "ít nhất k trong q từ khóa" của mạch 5, nhưng thay TRỘN-LẦN-LƯỢT (≈ 16,5T phép so khi q = 32) bằng một heap. Trang cuối gom bốn bài thành bảng "tính chất nào được kiểm, bằng con số nào".

**Không rút ra được từ trang chiếu (lec12-s07-00):**
- Vì sao cần kiểm các tính chất này, tức là mỗi bài nối với vấn đề trung tâm của bài (bảng `takes` 400 khối, mục tiêu 10 ms) thế nào.
- Heap thắng TRỘN-LẦN-LƯỢT bao nhiêu. Trang mở đầu vẫn giữ đúng câu của bản trước.

### 2. Từng phương pháp

**a) Chèn vào B+-Tree bậc 4 (s07-01 → s07-03)**
- *Ý tưởng:* đặt khóa vào lá. Lá thừa thì tách và chép khóa đầu lá mới lên cha. Cha thừa con trỏ thì tách và chuyển khóa giữa lên. Gốc tách thì cây cao thêm.
- *Từng bước:*
  - Lá tạm 4 khóa chia thành 2 | 2. Khóa đầu lá mới (5, 11, 19, rồi 29) được chép lên cha.
  - Khi chèn 31, gốc tạm có 5 con trỏ. Nút cũ giữ P₁–P₃, K₃ = 19 rời nút và đi lên, P₄–P₅ sang nút mới. Em tạo gốc mới 19 và chiều cao tăng từ 2 lên 3.
  - Có 5 nút được ghi: 2 lá, 2 nút trong và gốc mới.
  - Chèn 10 thì lá [5, 7, 9, 10] tách và 9 được chép lên. Cha lúc đó có 4 con nên dừng.
- *Vì sao đúng:* cây chỉ cao thêm ở gốc, nên mọi lá luôn cùng mức.
- *Khác trước:* vẫn là thuật toán của mạch 2, chỉ chạy trên số.
- *Chỗ chưa kể được:*
  - Quy tắc lá tạm 4 khóa chia **2 | 2** (⌈n/2⌉, ⌊n/2⌋) **không rút ra được từ trang chiếu (lec12-s07-01)**. Dòng "Nhắc lại" chỉ nói khóa nào lên cha. Em suy ra cách chia từ hình ở s07-02.
  - Ở s07-02b, hai vạch đứt hai bên ô 19 đi xuống cắt ngang chữ "P3" và "P4". Hai nhãn này trông như bị gạch xóa, nên em suýt hiểu nhầm là P₃, P₄ bị bỏ.
  - Ở s07-10 ghi "cả 5 lá", nhưng cây cuối cùng (sau 8) có 6 lá. Em phải tự hiểu "5 lá" là cây sau khi chèn 31.

**b) Băm mở rộng (s07-04 → s07-05b)**
- *Ý tưởng:* tra thùng theo g bit đầu của h(x). Thùng đầy thì tách theo thêm một bit. Nếu chỉ một mục trỏ tới thùng đó (gⱼ = g) thì phải nhân đôi bảng trước.
- *Từng bước:* nhờ ba bảng địa chỉ mới ở s07-05, giờ em kể lại được cả ba lần tách đầu.
  1. *Chèn 7:* g = 0 → 1. Thùng chia theo bit 1: A = [2, 3] (bit 0), B = [5, 7] (bit 1).
  2. *Chèn 17:* thùng của mục 0 đang là A = [2, 3, 11] và đầy, gⱼ = g = 1, nên nhân đôi bảng (g = 2) rồi tách theo bit 2. Cả 2, 3, 11 đều có bit 2 bằng 1 nên sang C, A rỗng ("tách lệch"). Thử lại thì 17 vào A.
  3. *Chèn 19:* C đầy, gⱼ = g = 2, nên nhân đôi (g = 3) và tách theo bit 3. Số 2 ở lại C; 3, 11 sang D cùng 19.
  4. *Chèn 29:* B đầy nhưng g_B = 1 < 3, nên tách ngay, không nhân đôi. Số mục trỏ tới B giảm từ 4 xuống 2, E nhận 2 mục.
  5. *Kiểm tra:* tổng số mục 2 + 1 + 1 + 2 + 2 = 8 = 2³.
- *Vì sao đúng:* mỗi lần chỉ chia một thùng, và tổng số mục luôn bằng 2^g.
- *Chỗ chưa kể được:*
  - Trong các thùng ở s07-05, khóa ghi bằng số thập phân. Muốn biết "bit 2 của 11 là gì", em phải nhìn lên bảng (a) rồi dò lại. Vẫn kể được nhưng chậm.
  - Câu "gⱼ = g: 2^{g−gⱼ} = 2⁰ = 1" không ghi kết luận "1 mục, nên nhân đôi trước". Em phải nhớ lại s03-05.
  - Ở s07-05b, E = [7, 23, 31] đầy và cả ba đều băm ra 111. Chèn thêm một khóa 111 thì luật dừng có chạy không? **Không rút ra được từ trang chiếu (lec12-s07-05b).**

**c) Bitmap theo khoảng (s07-06, s07-07)**
- *Ý tưởng:* 11 mức lương gộp thành 4 khoảng, mỗi khoảng một hàng bit. Lấy VÀ với bitmap Finance để được ứng viên, rồi đọc bản ghi để kiểm lại.
- *Từng bước:* đặt bit vào hàng khoảng chứa lương của từng bản ghi. "Từ 80" nằm trọn trong S4, nên S4 VÀ Finance cho {2, 9}. Đọc khối 1 và khối 3 để kiểm lương: cả hai thỏa. So chi phí thì quét 4 khối (4,4 ms) rẻ hơn hai lần đọc rời (8,2 ms).
- *Vì sao phải kiểm:* nhãn mới "7, 10: dưới 80" trên S4 cho em thấy S4 chứa cả lương dưới 80, nên S4 thôi thì thừa.
- *Chỗ chưa kể được:*
  - Phép VÀ đã loại 7 và 10 trước bước kiểm, nên trên trang bước kiểm chưa loại ai. **Không rút ra được từ trang chiếu (lec12-s07-07)** quy tắc chung "bitmap theo khoảng cho tập ứng viên chứa đáp án, nên phải kiểm".
  - Kết luận "quét 4 khối rẻ hơn" làm em hỏi: vậy bitmap theo khoảng có ích khi nào? Trang không nói gì về quy mô `takes`.

**d) K-TRONG-Q bằng min-heap (s07-08 → s07-09b), thuật toán mới**
- *Ý tưởng:* heap giữ phần tử đầu chưa lấy của mỗi danh sách, nên đỉnh heap luôn là định danh nhỏ nhất chưa xử lý. Các bản sao của nó ra liền nhau, và em chỉ cần đếm.
- *Từng bước:*
  1. Dựng heap từ phần tử đầu của mỗi danh sách, kèm tên danh sách.
  2. Xem định danh u ở đỉnh và đặt đếm = 0.
  3. Lấy liên tiếp mọi phần tử mang định danh u. Mỗi lần lấy thì tăng đếm và đẩy phần tử kế của danh sách vừa nhả vào heap.
  4. Nếu đếm ≥ k thì xuất u. Lặp lại cho tới khi heap rỗng.
- *Vì sao đúng:* s07-09 đã nêu hai ý. Đỉnh nhỏ nhất và danh sách đã xếp, nên các bản sao của u ra liền nhau. Danh sách tăng nghiêm ngặt, nên mỗi danh sách góp u một lần. Câu thứ hai đã sửa đúng nguyên nhân so với bản trước.
- *Khác trước:* TRỘN-LẦN-LƯỢT cộng dồn qua q − 1 lần trộn. Heap duyệt một lượt, mỗi phần tử qua heap một lần.
- *Chỗ chưa kể được:*
  - **Không rút ra được từ trang chiếu (lec12-s07-09, s07-09b)** bước then chốt của lập luận: khi đỉnh là u, *mọi* danh sách chứa u đang có u nằm trong heap, vì mọi định danh nhỏ hơn u đã được lấy hết. Trang chỉ nêu bất biến, không nêu cách bất biến được giữ.
  - **Không rút ra được từ trang chiếu (lec12-s07-09b)** heap nhanh hơn bao nhiêu. Trang vẫn chỉ ghi "TRỘN-LẦN-LƯỢT: theo q · heap: theo log". Với q = 32, em không biết heap thắng 16,5T rõ rệt hay chỉ nhích hơn.
  - Ví dụ chạy tay không có định danh nào bị loại (ba định danh đều có đếm = 2 ≥ k), nên dòng "nếu đếm ≥ k" chưa lần nào sai trên trang.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Còn thiếu |
|---|---|---|
| t = ⌈5/2⌉ = 3; P₁,P₂,P₃ \| P₄,P₅; K_t = K₃ = 19 (s07-02b) | Nút tạm 5 con trỏ: nút cũ giữ 3 con trỏ đầu, khóa thứ 3 rời nút và đi lên. | Đủ. Công thức đã hiện cùng TÁCH-NÚT-TRONG (lượt bấm 2). Trên hình, P3 và P4 bị vạch đứt đè lên. |
| hᵢ = 2 → 3 (s07-02b) | Cây cao thêm một mức, chỉ ở gốc. | Đủ. Hình ghi "h", chữ ghi "hᵢ". |
| 5 = 2hᵢ + 1, hᵢ = 2 trước khi chèn (s07-02b) | Mỗi mức cũ ghi 2 nút (2 lá, 2 nút trong), cộng 1 gốc mới. | Đủ về chữ. Hình chưa đánh dấu 5 nút được ghi. |
| h(x) = x mod 8, 3 bit (s07-04, s07-05) | Phần dư khi chia 8, viết 3 bit; tra bảng bằng g bit đầu. | Đủ. |
| gⱼ = g: 2^{g−gⱼ} = 2⁰ = 1 (s07-05) | Chỉ một mục trỏ tới thùng đầy. | Thiếu vế kết luận "nên nhân đôi trước". |
| 2^{3−1} = 4 → 2^{3−2} = 2 (s07-05b) | B có 4 mục trỏ tới; sau tách còn 2, E nhận 2. | Đủ; hình có nhãn "4 mục còn 2". |
| 2_A + 1_C + 1_D + 2_B + 2_E = 8 = 2³ (s07-05b) | Cộng số mục từng thùng được đủ bảng, tức bất biến (I2). | Đủ. |
| 2(4 + 0,1) = 8,2 > 4 + 4·0,1 = 4,4 ms (s07-07) | Hai lần đọc rời so với một lần định vị cộng bốn lần truyền. | Đủ. |
| T(q+1)/2 − T/q ≈ 16,5T (s07-09) | Số phép so của TRỘN-LẦN-LƯỢT khi các danh sách cùng dài T/q. | **Không rút ra được từ trang chiếu (lec12-s07-09)** từng số hạng đo gì. Cụm "so một định danh ở tới q − 1 lần trộn" của bản trước đã bị bỏ, nên trang còn ít gợi ý hơn trước. |
| O(log(q+1)) (s07-08) | Chi phí một lần LẤY-ĐỈNH hay ĐẨY-VÀO. | **Không rút ra được từ trang chiếu (lec12-s07-08)** vì sao là q + 1 chứ không phải q. |
| O(q) + O(T log(q+1)) (s07-09b) | (1) dựng heap; (2) T lần lấy đỉnh. | Nhãn (2) không nhắc T − q lần ĐẨY-VÀO, dù hình ghi "3 ĐẨY-VÀO". Không có con số so với 16,5T. |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| **Hình ba bảng địa chỉ g = 1, 2, 3, tô bit, nhãn "tách lệch"** (ưu tiên số 1) | s07-05 | **Đã làm tốt** | Ba khung cùng phong cách với s07-05b. Bit đang xét được gạch dưới ở cột mục, có nhãn "tách lệch: A rỗng / thử lại: 17 vào A" và gⱼ màu xanh. Đây là cải thiện lớn nhất của vòng này. Chỗ thiếu: bit chưa hiện trên *khóa* trong thùng; chưa thấy lần chèn 11. |
| Tách khung trước/sau, bỏ đường cắt nhau | s07-05b | **Đã làm tốt** | Mũi tên đi thẳng tới B và E trong khung "sau tách". B cũ nằm riêng, xám, không mũi tên. Hết rối. |
| Sửa câu tính chất (gán sai nguyên nhân) | s07-09 | **Đã làm tốt** | Hai ý "đỉnh nhỏ nhất, danh sách đã xếp → liền nhau" và "tăng nghiêm ngặt → góp một lần" đều đúng. |
| Chuyển "▷ lấy ra", thêm "▷ xem đỉnh" | s07-09 | Đã làm | — |
| Đưa công thức t lên lượt bấm 2 | s07-02b | Đã làm | — |
| Hai vạch đứt hai bên ô 19 | s07-02b | Làm, gây lỗi mới | Vạch kéo xuống đè lên chữ P3, P4, trông như gạch xóa. Nhãn K₁…K₄ vẫn rất nhỏ. |
| Dòng chi phí rõ hᵢ là trước khi chèn | s07-02b | Đã làm | Chưa có huy hiệu "ghi" trên 5 nút. |
| Đặt lá tạm ngay dưới cặp lá mới | s07-03 | Đã làm | Lá tạm nằm dưới [5, 7] và [9, 10], có hai mũi tên lên. |
| Luật dừng ghi "thay 32" | s07-04 | Làm một phần | Chưa có vế "hoặc mọi bản ghi cùng 3 bit". |
| Mục đích có số, hình bốn ô | s07-00 | Chưa làm | Trang giữ nguyên. |
| Quy tắc tách lá 2 \| 2 | s07-01 | Chưa làm | — |
| Cây "sau 23"; bảng đủ 10 lần chèn | s07-02 | Chưa làm | Nhãn "chép (lần 23)" vẫn nằm ở cây "sau 29". |
| Câu dự đoán "Chèn 10: cây cao thêm không?" | s07-03 | Chưa làm | — |
| (c) có lý do; dòng chi phí; câu hỏi khóa 39 | s07-05b | Chưa làm | — |
| Quy tắc "ứng viên ⊇ đáp án"; phản ví dụ; quy mô `takes` | s07-07 | Làm rất ít | Chỉ thêm nhãn "7, 10: dưới 80". Nhãn này hữu ích nhưng chưa thành quy tắc. |
| Đầu vào/Đầu ra; ứng dụng; log(q+1) | s07-08 | Chưa làm | — |
| **Lập luận ba bước cho bất biến** | s07-09b | **Chưa làm** | Vẫn chỉ một câu "Bất biến: …". |
| **Số liệu q = 32, q = 1000** | s07-09b | **Chưa làm** | — |
| Nhãn ĐẨY-VÀO, bộ nhớ, trường hợp bị loại | s07-09b | Chưa làm | — |
| Cột bài học/chi phí; câu tự kiểm | s07-10 | Chưa làm | — |
| (mới) Cụm "tới q − 1 lần trộn" | s07-09 | **Lùi lại** | Bản trước có cụm này, bản này bỏ đi. |

**Tóm lại:** vòng này xử lý tốt toàn bộ phần băm mở rộng (s07-05, s07-05b) và câu tính chất của K-TRONG-Q. Phần heap vẫn còn hai lỗ hổng lớn đã nêu hai vòng liền: lập luận tính đúng và con số so sánh. Trang mở đầu và trang tổng kết chưa đổi.

---

## Trình tự NT-DSFA-14

Ba bài 12.9, 12.11, 12.13 luyện các thuật toán đã đi đủ vòng ở mạch 2, 3, 5, nên khuôn "đề → lời giải từng bước → kiểm bằng số" là hợp lý. K-TRONG-Q là thuật toán mới và là bước *cải tiến* của TRỘN-LẦN-LƯỢT, nên tối thiểu phải đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Đề 12.15(a) còn đòi "giải thích vì sao đúng".

| Bước | K-TRONG-Q (s07-08 → 09b) | Ba bài luyện | Chỗ lệch |
|---|---|---|---|
| Bài toán | s07-08 | s07-01, 04, 06 | s07-08 thiếu Đầu vào/Đầu ra, đặc biệt là giả thiết "danh sách **tăng nghiêm ngặt**" mà s07-09 dùng. s05-05 đã có khuôn Đầu vào/Đầu ra. |
| Ví dụ | data/clean/base | dữ liệu nhỏ | Ví dụ heap không có định danh bị loại. Ví dụ bitmap không có ứng viên bị loại ở bước kiểm. |
| Ứng dụng thực tế | **Thiếu** | **Thiếu** | Không nhắc máy tìm kiếm (s05-04 đã vẽ). Không nối bài nào về `takes`. |
| Tính chất của bài toán | s07-09, hai câu, đã đúng | — | **Lệch thứ tự:** "Lời giải: trộn bằng heap" (ý tưởng) đứng *trước* hai câu tính chất. Chưa có chứng minh bước "mọi bản sao của u đang ở trong heap". |
| Ý tưởng | Một dòng | — | Không nói heap chứa gì; câu đó chỉ có ở dòng bất biến tận s07-09b. |
| Mã giả có hàm con | Có VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO; chú thích đã đúng | "Nhắc lại" ở s07-01 | — |
| Chạy tay ngay sau mã giả, hiện dần | s07-09b, 5 lượt bấm | s07-02, 02b, 03, 05, 05b | Tốt. s07-05 đã có hình; `mach.md` không đánh dấu lượt bấm ở s07-05, nên cần kiểm ba khung có hiện lần lượt không. |
| Cài đặt | **Thiếu** | (mạch 2, 3 đã có) | Thiếu: cặp (định danh, ℓ); gộp LẤY-ĐỈNH + ĐẨY-VÀO thành một phép thay đỉnh; đọc danh sách theo khối. |
| Đánh giá: bất biến và cách giữ | Chỉ *nêu* | Có số kiểm | Thiếu khởi tạo / giữ / kết thúc nhóm. |
| Đánh giá: thời gian, bộ nhớ, trường hợp | Chỉ có O(·) | 12.9, 12.13 có chi phí; 12.11 không | Thiếu con số so với 16,5T; thiếu bộ nhớ (heap ≤ q); thiếu tốt/xấu nhất. |
| Cải tiến | **Thiếu** | — | Ví dụ thay đỉnh; k = q thì giao nhảy cóc; q nhỏ thì hai cách xấp xỉ nhau. |
| Bài tập cuối mạch | s07-10 chỉ là bảng tổng kết | | Không có câu tự kiểm. |

---

## Vấn đề và đề xuất theo trang

### Cần sửa trước hết

**lec12-s07-09b: tính đúng và con số (đã nêu hai vòng)**

1. **Lập luận ba bước**, thay câu "Bất biến" và hiện ở lượt bấm 5:
   - *Khởi tạo:* heap có đúng phần tử đầu của mỗi danh sách khác rỗng.
   - *Giữ:* lấy (u, ℓ) thì đẩy phần tử kế của L[ℓ]. Phần tử này lớn hơn u vì L[ℓ] tăng nghiêm ngặt, nên nó không chen vào nhóm u.
   - *Kết thúc nhóm:* khi u lên đỉnh, mọi định danh nhỏ hơn u đã được lấy, nên mỗi danh sách chứa u đang có u ở đầu, tức u đang ở trong heap. Khi đỉnh lớn hơn u, đếm đúng bằng số danh sách chứa u.
2. **Hình "biên":** thêm vào ô "danh sách" một vạch dọc màu cam cắt qua ba hàng data/clean/base. Bên trái vạch là các ô đã gạch; các ô ngay phải vạch chính là nội dung heap. Mỗi lượt bấm, vạch dịch sang phải một nhóm. Nhãn: "mọi ô < u đã ở trái biên, nên mọi bản sao của u nằm ngay tại biên". Sinh viên sẽ *thấy* ba hàng heap trùng với cột ô ngay phải vạch.
3. **Con số thay cho "theo q / theo log"**, kèm giả thiết. Có một điểm cần trung thực: khi q = 32, nếu LẤY-ĐỈNH (≤ 2·5 phép so) và ĐẨY-VÀO (≤ 5) tách rời thì heap tốn ≲ 15T, chỉ nhỉnh hơn 16,5T. Heap chỉ thắng rõ khi gộp hai phép thành một phép "thay đỉnh" (≤ 2⌊log₂q⌋), hoặc khi q lớn:

   | q | TRỘN-LẦN-LƯỢT | Heap, tách rời | Heap, thay đỉnh |
   |---|---|---|---|
   | 32 | ≈ 16,5T | ≲ 15T | ≲ 10T |
   | 1000 | ≈ 500T | ≲ 27T | ≲ 18T |

   Bảng này vừa trả lời "nhanh hơn bao nhiêu", vừa cho luôn bước *cài đặt* và *cải tiến* mà trình tự đang thiếu.
4. Nhãn (2) ghi đủ "T lần LẤY-ĐỈNH, T − q lần ĐẨY-VÀO". Đổi nhãn "≤ 3 nút" trên hình thành "≤ q = 3 nút: bộ nhớ O(q), TRỘN-LẦN-LƯỢT giữ D tới T phần tử".
5. Thêm một trường hợp bị loại, ví dụ dòng "k = 3: mọi đếm = 2 < 3, không xuất". Trực quan hơn nữa: thêm L(index) = [4] để nhóm 4 có đếm 1 và ô "xuất" ghi "loại".

**lec12-s07-09: khôi phục ý nghĩa của 16,5T**
- Viết lại thành "TRỘN-LẦN-LƯỢT: D phình tới (i−1)T/q qua q − 1 lần trộn; danh sách dài T/q, q = 32: … ≈ 16,5T". Một cụm là đủ để nối về s05-06.
- Đảo thứ tự theo NT-DSFA-14: hai câu tính chất đặt trước, sau đó mới tới câu "Ý tưởng: heap giữ phần tử đầu chưa lấy của mỗi danh sách; đỉnh luôn là định danh nhỏ nhất chưa xử lý". Câu ý tưởng này hiện chỉ có ở s07-09b.

**lec12-s07-00: ý đồ**
- Thêm một dòng có số: "Mỗi bài kiểm bằng một con số một tính chất đã chứng minh ở mạch 2, 3, 5. Bài cuối đưa ≈ 16,5T (q = 32) xuống ≲ 10T, và ≈ 500T xuống ≲ 18T khi q = 1000."
- Hình bốn ô ngang: B+-Tree (mạch 2, "mọi lá cùng mức"), Băm mở rộng (mạch 3, "tổng số mục = 2^g"), Bitmap (mạch 5, "ứng viên ⊇ đáp án"), Heap (mạch 5 → mới, viền đậm, nhãn "thay TRỘN-LẦN-LƯỢT").

### Các trang khác

**lec12-s07-01**
- Bổ sung vào "Nhắc lại": "lá tạm 4 khóa [a b c d] → [a b] | [c d], c chép lên (⌈4/2⌉ = 2 | ⌊4/2⌋ = 2)".

**lec12-s07-02**
- Đổi cây thứ ba thành "sau 23" (gốc 5 | 11 | 19, lá [19, 23]) để nhãn "chép (lần 23)" khớp với cây của nó. Cây "sau 29" có thể giữ, thu nhỏ, với nhãn "không tách; lá đầy 3 và gốc đủ 4 con: lần sau sẽ tách cả hai".
- Thêm các dòng chèn không tách (2, 3, 5, 11, 19) bằng chữ xám, để bảng đủ 10 lần chèn như câu (a) hỏi.

**lec12-s07-02b**
- Cho vạch đứt chỉ cắt hàng khóa, không kéo xuống hàng con trỏ. Tô P₁–P₃ một màu (nhãn "ở lại") và P₄–P₅ màu khác (nhãn "sang nút 29"). Như vậy hết hiểu lầm "P3, P4 bị gạch", và phép chia 3 | 2 đọc được bằng màu.
- Phóng to nhãn K₁…K₄. Thống nhất "hᵢ" trên hình và trong chữ.
- Gắn huy hiệu nhỏ "ghi" lên đúng 5 nút: [19, 23], [29, 31], [5 | 11], [29], [19].

**lec12-s07-03**
- Thêm câu dự đoán trước lượt bấm 2: "Chèn 10: cây có cao thêm không?". Lời giải "4 con: dừng" đã có sẵn trên hình.
- Cột chữ bên trái còn nhiều chỗ trống, có thể dùng cho câu dự đoán này.

**lec12-s07-04**
- Ghi đủ hai vế của luật dừng: "gⱼ = 3 (ở mạch 3 là 32) hoặc mọi bản ghi trong thùng cùng 3 bit". s07-05 và câu hỏi về khóa 39 dưới đây đều dựa vào vế thứ hai.

**lec12-s07-05**
- Trong mỗi thùng, ghi dưới mỗi khóa 3 bit nhỏ của nó, và làm đậm bit đang xét. Ví dụ ở khung "chèn 17": 2 → 0**1**0, 3 → 0**1**1, 11 → 0**1**1, cả ba bit 2 bằng 1. Khi đó "tách lệch" đọc được ngay trong thùng, không phải dò lại bảng (a).
- Ở khung "chèn 7", thêm dòng xám "11 vào A: [2, 3, 11]". Nếu không, khung "chèn 17" có số 11 hiện ra mà không rõ từ đâu.
- Sửa công thức thành "gⱼ = g: 2^{g−gⱼ} = 2⁰ = 1 mục, nên nhân đôi trước".
- Câu "(b) Luật dừng không chạy: gⱼ < 3" đúng tại lúc kiểm nhưng sai ở trạng thái cuối (C, D có gⱼ = 3). Nên viết: "mỗi lần gặp thùng đầy, thùng đó có gⱼ < 3 …".
- Kiểm ba khung có hiện theo từng lượt bấm không. `mach.md` không đánh dấu lượt bấm cho trang này.

**lec12-s07-05b**
- Đặt khung "trước tách" bên trái hoặc phía trên khung "sau tách", kèm mũi tên "TÁCH-THÙNG". Hiện nay "sau" nằm trên còn "trước" nằm dưới, nên mắt đọc ngược thứ tự.
- Câu (c): "không nối tràn, vì luật dừng chưa lần nào chạy".
- Dòng chi phí, nối về mạch 3: "3 lần NHÂN-ĐÔI-BẢNG, 4 lần TÁCH-THÙNG; mỗi lần tách 1 đọc + 2 ghi".
- Câu tự kiểm: "E = [7, 23, 31] đầy, cả ba là 111. Chèn 39 (h = 111) thì sao?" Đáp án: tách theo bit 3 vẫn lệch hết, gⱼ = 3, luật dừng chạy và 39 vào thùng tràn. Đây là chỗ duy nhất sinh viên gặp luật dừng thật.

**lec12-s07-07**
- Thêm quy tắc chung: "khoảng chứa trọn điều kiện thì bitmap cho **tập ứng viên ⊇ đáp án**; phải đọc bản ghi để lọc".
- Thêm phản ví dụ trên lưới, chữ xám, viền đứt: "nếu bản ghi 7 (75) thuộc Finance: VÀ cho {2, 7, 9}; kiểm lương loại 7".
- Thêm dòng quy mô: "bảng 4 khối: quét thắng; `takes` 400 khối: 2 lần đọc rời 8,2 ms ≪ quét 44 ms". Như vậy kết luận không tự phủ định công cụ vừa học.

**lec12-s07-08**
- Thêm "Đầu vào: q danh sách đảo **tăng nghiêm ngặt**, tổng dài T; k. Đầu ra: định danh nằm trong ≥ k danh sách, tăng dần."
- Thêm một dòng ứng dụng: máy tìm kiếm trả trang chứa ít nhất 2 trong 3 từ của truy vấn (nối với hình ở s05-04).
- Giải thích log(q+1) bằng nửa câu ("để q = 1 vẫn tính ≥ 1 phép so"), hoặc đổi về O(log q) cho thống nhất với bảng số đề xuất ở trên.

**lec12-s07-10**
- Sửa "cả 5 lá" thành "sau 31: cả 5 lá ở mức 3", vì cây cuối có 6 lá.
- Đổi tính chất 12.13 thành "S4 ⊇ {lương ≥ 80}: ứng viên ⊇ đáp án". Đây là tính chất bao hàm, không phải bất biến, nên tiêu đề trang nên đổi thành "tính chất được kiểm".
- Thêm cột "Bài học / chi phí": 5 nút ghi khi tạo gốc; mỗi lần tách thùng 1 đọc + 2 ghi; bitmap theo khoảng phải kiểm lại; heap ≲ 2T log₂q so với ≈ qT/2.
- Kết bằng một câu tự kiểm, ví dụ "k = 3 trên ví dụ: heap xuất gì, sau bao nhiêu lần LẤY-ĐỈNH?" hoặc câu về khóa 39.

---

## Điểm mạnh nên giữ

- **s07-05:** ba bảng địa chỉ cùng phong cách s07-05b, có bit gạch dưới, gⱼ màu và nhãn "tách lệch / thử lại". Sinh viên giờ tự kể được cả ba lần nhân đôi.
- **s07-05b:** mũi tên sạch, B cũ xám tách riêng, nhãn "4 mục còn 2", ngoặc tên thùng dưới tổng (I2).
- **s07-02b:** bước ①–⑥ trùng tên hàm; cặp nhãn "chép: 29 còn ở lá" và "chuyển: 19 rời nút"; công thức t hiện đúng lượt.
- **s07-03:** lá tạm đặt đúng chỗ, nhánh phải mờ với nhãn "không đổi", các nhãn "4 con: dừng" và "8 < 9".
- **s07-07:** lưới chia khối, cột 2 và 9 viền đậm, nhãn "7, 10: dưới 80".
- **s07-09 và s07-09b:** câu tính chất đã đúng, chú thích mã giả đúng, hình heap đánh số nhóm khớp với cột "xuất".

---

## Chấm điểm

Mục Kể lại vẫn còn chỗ "không rút ra được từ trang chiếu":
- ý đồ và con số ở s07-00;
- quy tắc tách lá ở s07-01;
- bước then chốt của tính đúng và mức thắng của heap ở s07-09 và s07-09b;
- trường hợp luật dừng ở s07-05b.

Vì vậy hai tiêu chí đầu chưa đạt 9. Ở ý 3, các công thức 16,5T và log(q+1) vẫn chưa kể được từ trang, nên "Liên kết ví dụ–toán" cũng chưa đạt 9. So với vòng trước, Trực quan hóa và Hiểu trực quan tăng rõ nhờ s07-05 và s07-05b. Cân bằng trực giác–chứng minh tăng nhẹ nhờ câu tính chất đã đúng, nhưng vẫn chưa có lập luận.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
