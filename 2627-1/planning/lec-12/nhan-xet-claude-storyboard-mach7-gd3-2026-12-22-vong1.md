# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Bài tập trên lớp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `008bc55` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,0; Hiểu trực quan thuật toán 5,5; Mạch dẫn dắt 6,5; Trực quan hóa 5,0; Liên kết ví dụ–toán 5,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Bài tập trên lớp", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Phần chung của storyboard (câu hỏi trung tâm, bảng mạch, danh sách trang) ở `storyboard-chung.md`. Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Rà soát storyboard mạch 7 "Bài tập trên lớp" (Bài 12)

**Đầu vào đã đọc:** `storyboard-mach.md`, `storyboard-chung.md`, `ghi-chu.md` (§5.2–5.3 và các thuật toán 12.16, 12.28). Thư mục không có `exercises.md` và bản v41, nên tôi không thấy đề gốc 12.9, 12.11, 12.13, 12.15, cũng không thấy mặt trang và hình của các trang ghi "giữ". Những số tôi tự tính ở dưới dựa trên giả định đề theo sách DSC: mười khóa 2, 3, 5, 7, 11, 17, 19, 23, 29, 31; $h(x)=x \bmod 8$; thùng chứa 3 bản ghi; tiền tố bit như ghi chú. Ba chỗ storyboard có ghi cụ thể đều khớp với các số này: "29 chép lên cha, 19 chuyển lên", "10: TÁCH-LÁ [5, 7, 9, 10]" và "Chèn 29: $g_B<g$".

---

## 1. Kể lại như sinh viên

*(Tôi đóng vai sinh viên học phần này lần đầu và chỉ dựa vào phần mặt trang cùng hình dự kiến mà storyboard mạch 7 ghi ra.)*

### 1.1. Ý đồ của phần này

Đây là buổi luyện tập. Mình chạy tay bốn cấu trúc đã học: chèn vào B+-Tree, chèn vào bảng băm mở rộng, phép VÀ trên bitmap, và trộn nhiều danh sách bằng cấu trúc heap. Sau mỗi bước mình kiểm xem cấu trúc còn đúng không (s07-00).

Bài nào hỏi gì thì mình không biết, vì cả bốn trang đề (s07-01, s07-04, s07-06, s07-08) đều ghi "giữ" và không có chữ nào trên mặt trang. Mình cũng không biết vì sao học bốn bài này cùng nhau, ngoài việc "luyện". **Không rút ra được từ trang chiếu** (s07-00, s07-01, s07-04, s07-06): mỗi bài kiểm điều gì, và vì sao bài 12.15 lại dạy thêm một thuật toán mới.

### 1.2. Từng thuật toán

**Chèn vào B+-Tree (bài 12.9)**
- *Ý tưởng:* chèn khóa vào lá. Lá tràn thì tách đôi và báo lên cha. Cha tràn thì tách tiếp. Gốc tràn thì cây cao thêm một mức.
- *Từng bước:* dòng "Nhắc lại" ở s07-02 cho biết khi tách lá thì khóa đầu của lá mới được *chép* lên cha. Khi tách nút trong thì khóa thứ $t$ được *chuyển* lên. Ở s07-02b, chèn 31 làm gốc có 5 con, 19 được chuyển lên, rồi một gốc mới ra đời và cây cao từ 2 lên 3.
- **Không rút ra được từ trang chiếu:**
  - s07-02: lá cũ giữ mấy khóa khi tách. Không biết điều này thì mình không quyết được [2, 3] | [5, 7] hay [2, 3, 5] | [7].
  - s07-02b: thứ tự các lời gọi CHÈN-VÀO-CHA ở giữa.
  - s07-02, s07-03: cây sau từng lần chèn. Hình "giữ như v41" không được mô tả.
- *Khác phương pháp trước:* không áp dụng.

**Chèn vào bảng băm mở rộng (bài 12.11)**
- *Ý tưởng:* thùng đầy thì tách. Nếu thùng đã dùng hết số bit của bảng thì nhân đôi bảng trước.
- *Từng bước:*
  - s07-05: khi thùng đầy và $g_j=g$ thì nhân đôi bảng rồi tách thùng.
  - s07-05b: khi $g_B<g$ thì chỉ tách thùng.
  - s07-04: khi $g_j=3$ thì "luật dừng, nối thùng tràn".
- **Không rút ra được từ trang chiếu:**
  - s07-04: hàm băm, sức chứa thùng, lấy bit đầu hay bit cuối.
  - s07-04: vì sao là số 3. Mình phải tự đoán rằng giá trị băm chỉ có 3 bit.
  - s07-05: khi $g_j=g=3$ thì nhân đôi hay nối thùng tràn. Hai quy tắc chồng lên nhau.
  - s07-05b: "B" là thùng nào.

**VÀ trên bitmap theo khoảng (bài 12.13)**
- *Ý tưởng:* mỗi khoảng lương có một hàng bit. Truy vấn "Finance và lương từ 80 000" được làm bằng VÀ(Finance, S4).
- **Không rút ra được từ trang chiếu:**
  - s07-06, s07-07: bốn khoảng là gì và S4 là khoảng nào.
  - s07-07: S4 có khớp đúng "từ 80 000" không. Nếu S4 là "từ 70 000" thì phải lọc lại trên bản ghi, nhưng trang không nói đến bước này.

**K-TRONG-Q (bài 12.15)**
- *Ý tưởng:* trộn cả $q$ danh sách một lượt bằng một cấu trúc heap giữ phần tử đầu của mỗi danh sách (s07-09).
- *Từng bước:* dựng heap từ phần tử đầu của mỗi danh sách. Đọc định danh $u$ ở đỉnh. Lấy ra liên tục mọi phần tử có định danh $u$ và đếm số lần lấy. Mỗi lần lấy một phần tử của danh sách nào thì đẩy phần tử kế của danh sách đó vào. Nếu đếm được ít nhất $k$ thì xuất $u$. Lặp lại tới khi heap rỗng.
- *Ví dụ (s07-09b):* data [1, 2], clean [1, 3], base [2, 3], $k=2$. Kết quả xuất 1, 2, 3.
- *Vì sao giải được:* mình **không rút ra được từ trang chiếu** (s07-09b). Dòng bất biến "heap giữ phần tử nhỏ nhất chưa lấy của mỗi danh sách" có trên trang. Nhưng câu nối "vì vậy mọi bản sao của $u$ ra liền nhau, và đếm chính là số danh sách chứa $u$" chỉ nằm ở ghi chú diễn giả.
- *Khác TRỘN-LẦN-LƯỢT ở đâu:* trang chỉ có một dòng so cận $T(q+1)/2-T/q$ với $O(T\log(q+1))$. Mình **không rút ra được từ trang chiếu** (s07-09, s07-09b) chỗ TRỘN-LẦN-LƯỢT tốn ở đâu, cụ thể là mỗi định danh của danh sách đầu bị so lại $q-1$ lần. Ví dụ cũng không cho thấy cách mới lợi hơn: với $q=3$, $T=6$, hai cách gần như ngang nhau.
- **Không rút ra được từ trang chiếu** (s07-09b): vai trò của "đếm ≥ k". Trong ví dụ, cả ba định danh đều được xuất, nên điều kiện này không loại gì.

### 1.3. Các công thức

| Công thức (trang) | Sinh viên kể lại được | Không rút ra được |
|---|---|---|
| $t=\lceil(n+1)/2\rceil$ (s07-02) | Nút có $n+1$ con thì khóa thứ $t$ được chuyển lên | Với $n=4$ thì $t=3$, tức 19 trong [5, 11, 19, 29]. Số này không được thay vào trên trang |
| $h_i=2\to3$ (s07-02b) | Gốc mới làm cây cao thêm 1 | — |
| $g_j=g$ và $g_B<g$ (s07-05, s07-05b) | So độ sâu cục bộ với độ sâu toàn cục để chọn: nhân đôi bảng rồi tách, hay chỉ tách | Vì sao chỉ cần một phép so sánh này để quyết định. Ý "thùng đã dùng hết số bit của bảng" không có trên trang |
| VÀ(Finance, S4) (s07-07) | Bit bằng 1 ở cả hai hàng nghĩa là bản ghi thỏa cả hai điều kiện | S4 là khoảng nào. Kết quả có cần lọc lại không |
| $O(q)+O(T\log(q+1))$ (s07-09b) | (1) dựng heap một lần; (2) mỗi phần tử vào ra heap một lần, mỗi lần tốn log | Vì sao là $\log(q+1)$ chứ không phải $\log q$. Con số cụ thể cho ví dụ |
| $\le T(q+1)/2-T/q$ (s07-09b) | Cận của TRỘN-LẦN-LƯỢT, chép từ mạch 5 | Cận này từ đâu ra. Khi nào cách heap thắng. Trang không thay số $q=32$ để so |

**Kết luận của bước kể lại:** chỉ bài 12.15 kể lại được gần đủ. Ba bài còn lại chỉ kể được ở mức "nhắc lại quy tắc", không kể được diễn biến. Lý do chính là storyboard mạch 7 chỉ ghi phần *sửa* so với v41, không ghi mặt trang. 12 trên 14 trang không có nội dung mặt trang để đọc.

---

## 2. Vấn đề theo mức ưu tiên

### Ưu tiên 1: storyboard thiếu mặt trang

1. **s07-01 tới s07-07 và s07-10: không có mục "Mặt trang".** `storyboard-chung.md` §6 yêu cầu mỗi trang ghi mặt trang, hình, việc của sinh viên và bằng chứng kiểm. Bảng mạch 7 chỉ có cột "Quyết định và nội dung sửa". Người rà và người dựng deck không kiểm được đề, lời giải, số liệu hình hay dòng "Câu hỏi (Bài tập 12.k):" của NT33.
   **Đề xuất:** viết lại mục mặt trang cho mọi trang "giữ", gồm đề, nhãn, bảng và mô tả hình có số, theo khuôn của s07-09/09b.

2. **s07-09, s07-09b: thiếu lý do của ý tưởng và thiếu lý do vì sao thuật toán đúng.**
   **Đề xuất:**
   - Đầu s07-09 thêm một dòng nối từ mạch 5: "TRỘN-LẦN-LƯỢT so lại mỗi định danh của $L(x_1)$ ở cả $q-1$ lần trộn; $q=32$: khoảng $16{,}5\,T$ phép so sánh."
   - Ở fragment 5 của s07-09b, sau dòng "Bất biến:", thêm "Đỉnh heap là phần tử nhỏ nhất còn lại, nên mọi bản sao của $u$ ra liền nhau, và đếm bằng số danh sách chứa $u$." Ý này hiện chỉ có ở ghi chú diễn giả, mà ghi chú diễn giả không gửi cho người rà (NT22).

3. **s07-09b: ví dụ không cho thấy hai điều quan trọng.**
   - *Điều kiện "đếm ≥ k" không loại gì.* Cả ba định danh đều được xuất. **Đề xuất:** thêm một dòng ở fragment 4, dùng lại dữ liệu sẵn có: "Với $k=3$: cả ba có đếm 2, không xuất định danh nào."
   - *Không thấy cách heap lợi hơn.* Với $q=3$, $T=6$, TRỘN-LẦN-LƯỢT tốn 5 phép so sánh (Câu hỏi tự kiểm tra 2 của ghi chú), còn heap tốn 6 lần LẤY-ĐỈNH, mỗi lần vài phép so sánh. **Đề xuất:** thay dòng "So với…" bằng một bảng hai hàng $q=3$ và $q=32$, hai cột "trộn lần lượt" và "heap": $q=3$ là 5 so với khoảng $6\log_2 4=12$; $q=32$ là khoảng $16{,}5\,T$ so với khoảng $T\log_2 33\approx5\,T$. Thêm kết luận một câu: "Heap thắng khi $q$ lớn."

4. **s07-07: chưa có bước lọc lại trên bản ghi.** Nếu bốn khoảng theo DSC 14.13 là dưới 50 000, 50 000 tới dưới 60 000, 60 000 tới dưới 70 000, từ 70 000 trở lên, thì S4 là "từ 70 000" và không trùng "từ 80 000". VÀ(Finance, S4) chỉ cho ra tập ứng viên. Ở đây hai ứng viên là Wu 90 000 và Singh 80 000, cả hai đều đạt, nên sinh viên sẽ không nhận ra cần lọc.
   **Đề xuất:** thêm dòng "Lọc lại trên bản ghi: S4 chứa cả lương 70 000–79 999", kèm phản ví dụ lấy từ cùng bảng: "Comp. Sci. và từ 80 000: VÀ cho bản ghi 7 và 11; Katz 75 000 bị loại ở bước lọc."

5. **s07-04, s07-05: hai quy tắc chồng lên nhau và quy ước còn thiếu.**
   - Dòng "Quy ước: … $g_j=3$: luật dừng" và dòng "(b) $g_j=g$: NHÂN-ĐÔI-BẢNG" cùng đúng khi $g=g_j=3$.
   - **Đề xuất:** viết theo thứ tự của Thuật toán 12.28: "Kiểm luật dừng trước. Giá trị băm chỉ có 3 bit, nên khi $g_j=3$ không tách được nữa, phải nối thùng tràn." Ghi rõ luật này không xảy ra trong dãy mười khóa, để sinh viên không tìm nó trong lời giải.
   - Ghi rõ $h(x)=x \bmod 8$, sức chứa 3, dùng bit đầu, và đặt tên thùng theo tiền tố thay cho "B".
   - "Quy ước:" không có trong danh sách nhãn được phép (`storyboard-chung` §2). Đổi thành "Giả thiết:".

### Ưu tiên 2: chạy tay không hiện dần

6. **s07-02, s07-02b, s07-03, s07-05, s07-05b, s07-07: lời giải hiện trọn một lần.** Ở buổi luyện tập, sinh viên cần đoán trước rồi mới xem đáp án. Theo storyboard, chỉ s07-09b là trang ▶.
   **Đề xuất:** đánh dấu ▶ cho năm trang chèn, mỗi lần chèn có tách là một fragment, ví dụ `<tr class="fragment">`. Trước mỗi fragment có tách, giảng viên hỏi "lá nào tràn, khóa nào lên?". Việc này cần tác giả cho phép thêm ngoại lệ P7 cho recitation.

7. **s07-00 hứa "kiểm bất biến sau mỗi bước" nhưng các trang không làm.** Chỉ s07-09b và bảng tổng kết s07-10 có dòng bất biến.
   **Đề xuất:** mỗi hàng chạy tay có một cột "Kiểm" ngắn:
   - B+-Tree $n=4$: "lá 2–3 khóa; nút trong 2–4 con".
   - Băm: "thùng $j$ có $2^{g-g_j}$ mục".
   - Heap: "heap có đúng một phần tử của mỗi danh sách còn phần tử".

### Ưu tiên 3: hình

8. **s07-02, s07-02b, s07-03, s07-05b: hình "giữ như v41" mà không mô tả.** Bên dưới là các trạng thái đề xuất. Tôi tự tính, cần đối chiếu với `exercises.md`.

   **B+-Tree $n=4$ (s07-02):** một dải bốn cây nhỏ, mỗi cây là trạng thái sau một lần tách. Phần mới viền đậm, có nhãn "chép".
   - Sau 7: gốc [5]; lá [2, 3], [5, 7].
   - Sau 17: gốc [5 | 11]; lá [2, 3], [5, 7], [11, 17].
   - Sau 23: gốc [5 | 11 | 19]; bốn lá.
   - Dưới dải ghi một dòng: "lá cũ giữ $\lceil4/2\rceil=2$ khóa".

   **Chèn 31 (s07-02b):** một hình ba tầng, bên lề có danh sách lời gọi đánh số 1–5. Dùng danh sách đánh số vì NT18 không cho dùng "→" nối hai cụm chữ.
   1. TÁCH-LÁ [19, 23, 29, 31] thành [19, 23] và [29, 31]; chép 29.
   2. CHÈN-VÀO-CHA: gốc tạm [5 | 11 | 19 | 29], 5 con.
   3. TÁCH-NÚT-TRONG, $t=3$: [5 | 11] và [29]; 19 chuyển lên.
   4. CHÈN-VÀO-CHA tại gốc.
   5. TẠO-GỐC-MỚI [19].

   Tô 29 ở hai chỗ để thấy *chép*: 29 vẫn ở lá và có ở nút cha. Tô 19 ở một chỗ để thấy *chuyển*: 19 chỉ còn ở gốc mới.

   **Chèn 9, 10, 8 (s07-03):** cây cuối có gốc [19], nút trái [5 | 9 | 11], các lá [2, 3], [5, 7, 8], [9, 10], [11, 17]; nút phải [29], các lá [19, 23], [29, 31]. Nên thêm một nhận xét nối sang Bài tập 12.2: chèn theo thứ tự tăng để lại các lá chỉ đầy 2/3.

   **Băm mở rộng (s07-05, s07-05b):** bảng trạng thái theo bốn mốc, mỗi mốc có hình bảng địa chỉ và thùng.
   - Sau 7: $g=1$.
   - Sau 17: $g=2$. Lần tách này cho một thùng rỗng, vì 2, 3, 11 đều có bit thứ hai bằng 1, rồi 17 vào thùng rỗng đó. Đây là trường hợp đáng nêu.
   - Sau 19: $g=3$.
   - Sau 29: chỉ tách thùng.

   Trạng thái cuối, $g=3$, năm thùng:

   | Mục | Thùng | $g_j$ |
   |---|---|---|
   | 000, 001 | [17] | 2 |
   | 010 | [2] | 3 |
   | 011 | [3, 11, 19] | 3 |
   | 100, 101 | [5, 29] | 2 |
   | 110, 111 | [7, 23, 31] | 2 |

   Thêm dòng kiểm $2^{g-g_j}$: 2 + 1 + 1 + 2 + 2 = 8 mục.

9. **s07-09b: lớp hình chỉ được thêm, không được xóa, nhưng heap thì co lại.** Mô tả "lớp 2–4: một lượt mỗi định danh" không nói vẽ heap co lại bằng cách nào khi không được ẩn phần đã hiện.
   **Đề xuất bố cục:**
   - *Trái:* ba hàng danh sách. Mỗi phần tử đã lấy bị gạch ở lớp của lượt lấy nó.
   - *Giữa:* mỗi lượt thêm một hàng ảnh chụp heap, vẽ dạng cây ba nút với đỉnh ở trên.
   - *Dưới cùng (quan trọng nhất cho trực giác):* một **dải "dòng ra của heap"** lớn dần qua các lớp: 1(data) 1(clean) | 2(data) 2(base) | 3(clean) 3(base). Mỗi nhóm có ngoặc "đếm 2". Dải này cho sinh viên thấy heap chỉ đơn giản trả mọi phần tử theo thứ tự tăng, và việc còn lại chỉ là đếm các nhóm giống nhau.
   - Viết đủ tên data, clean, base trong hình. Chữ "b" dễ lẫn với $b_i$ và với thùng B.

### Ưu tiên 4: lỗi nhỏ

10. **s07-08:** dòng "Nhắc lại" chỉ ghi chi phí mà không nói phép nào làm gì. Thêm: "đỉnh là phần tử nhỏ nhất; LẤY-ĐỈNH lấy đỉnh ra; ĐẨY-VÀO thêm một phần tử."
11. **Listing s07-09:**
    - Vòng trong "trong khi đỉnh H có định danh u" đọc đỉnh của heap có thể đã rỗng. Sửa thành "trong khi H khác rỗng và đỉnh H có định danh u". Ghi chú Thuật toán 12.40 cũng cần sửa câu tương ứng.
    - Cụm "phần tử kế của L[ℓ]" ngầm dùng một con trỏ vị trí cho mỗi danh sách. Vẽ con trỏ này trong hình.
12. **s07-03:** "TÁCH-LÁ [5, 7, 9, 10]" mới ghi lá tạm. Ghi thêm kết quả: "thành [5, 7] và [9, 10]; chép 9".
13. **s07-10:** thêm cột "Chỗ dễ sai" cho bốn bài:
    - chép hay chuyển;
    - chỉ nhân đôi khi $g_j=g$;
    - khoảng S4 rộng hơn điều kiện, phải lọc lại;
    - mọi bản sao của $u$ ra liền nhau.

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 7 là mạch thực hành. Ba bài đầu không đưa thuật toán mới, chỉ gọi lại thủ tục của mạch 2–5. Vì vậy trình tự mười bước chỉ áp dụng đầy đủ cho **K-TRONG-Q**. Đây là thuật toán phụ, cải tiến TRỘN-LẦN-LƯỢT, nên đi vòng rút gọn: ý tưởng, mã giả, độ phức tạp.

| Bước | K-TRONG-Q (s07-08 tới s07-09b) | Ba bài còn lại |
|---|---|---|
| Bài toán, ví dụ | Có đề ở s07-08, nhưng không có mặt trang. Ví dụ chỉ xuất hiện ở trang chạy tay | Đề ở s07-01, -04, -06, không có mặt trang |
| Ứng dụng | Không cần ở vòng rút gọn. Có thể thêm một câu ở ghi chú diễn giả: máy tìm kiếm xếp hạng theo số từ khớp | — |
| **Lý do cần cải tiến** | **Lệch:** điểm yếu của TRỘN-LẦN-LƯỢT chỉ được nói ở cuối s07-09b ("So với…"). Theo trình tự, nó phải đứng trước ý tưởng, ở đầu s07-09 | — |
| Ý tưởng | Có, một câu ở s07-09. Thiếu "vì sao nó đúng" (mục 2.2) | — |
| Mã giả và chạy tay | Có listing 10 dòng, chạy tay ngay sau, 5 fragment theo tên thủ tục | **Lệch:** chạy tay tĩnh, không hiện dần (s07-02 tới s07-07) |
| Cài đặt | Không cần ở vòng rút gọn | — |
| Đánh giá | Có bất biến và chi phí. **Lệch nhẹ:** nêu bất biến mà thiếu cách giữ ("LẤY-ĐỈNH từ ℓ thì ĐẨY-VÀO phần tử kế của ℓ") và thiếu hệ quả cho tính đúng. Tốt nhất, xấu nhất, trung bình không bắt buộc | **Lệch:** s07-00 hứa kiểm bất biến sau mỗi bước, nhưng chỉ s07-10 tổng kết lại sau cùng |
| Bài tập cuối mạch | s07-10 tổng kết | Như cột bên |

---

## 4. Tóm tắt các đề xuất chính

1. Viết mục mặt trang cho 12 trang "giữ", ghi số liệu và hình như ở mục 2.8.
2. s07-09: mở bằng điểm yếu của TRỘN-LẦN-LƯỢT ($16{,}5\,T$ khi $q=32$).
3. s07-09b:
   - thêm câu "mọi bản sao của $u$ ra liền nhau" ngay sau dòng bất biến;
   - thêm dải "dòng ra của heap";
   - thêm dòng "$k=3$: không xuất";
   - thêm bảng so sánh $q=3$ với $q=32$.
4. s07-07: thêm bước lọc lại trên bản ghi, kèm phản ví dụ Katz.
5. s07-04, s07-05: tách luật dừng khỏi quy tắc nhân đôi; ghi đủ hàm băm, sức chứa, bit đầu; đổi "Quy ước:" thành "Giả thiết:".
6. Chạy tay B+-Tree và băm: hiện dần từng lần tách, có cột "Kiểm" bất biến.

---

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 5 |
| Liên kết ví dụ–toán | 5,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6,5 |
