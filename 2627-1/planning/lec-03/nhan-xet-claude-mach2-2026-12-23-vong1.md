# Nhận xét của Claude CLI (thay Codex): mạch 2 "Xếp hạng trang: phép lặp lũy thừa", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `168253a` cộng thay đổi chưa commit; 13 trang (lec03-s02-00, lec03-s02-01, lec03-s02-02, lec03-s02-03, lec03-s02-04, lec03-s02-05, lec03-s02-06, lec03-s02-07, lec03-s02-08, lec03-s02-09, lec03-s02-10, lec03-s02-11, lec03-s02-12).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Xếp hạng trang: phép lặp lũy thừa" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/2

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 13 trang của phần này, đúng thứ tự trình chiếu (lec03-s02-00, lec03-s02-01, lec03-s02-02, lec03-s02-03, lec03-s02-04, lec03-s02-05, lec03-s02-06, lec03-s02-07, lec03-s02-08, lec03-s02-09, lec03-s02-10, lec03-s02-11, lec03-s02-12), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec03-s02-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý: Mạch 2 – Xếp hạng trang: phép lặp lũy thừa (lec03-s02-00 … lec03-s02-12)

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 13 trang, cộng những gì mạch 1 đã dạy.)*

### 1. Ý đồ của phần này

Mạch 1 cho em thấy một vòng chia điểm chưa đủ: A đi từ 1/4 lên 3/8 rồi xuống 5/16, điểm vẫn còn đổi. Vì vậy cần tìm một véc-tơ điểm mà một vòng chia điểm giữ nguyên. Mạch này viết một vòng chia điểm thành phép nhân với ma trận liên kết $M_0$. Sau đó nó lặp vòng đó từ điểm chia đều cho tới khi độ thay đổi Δ nhỏ hơn ngưỡng τ. Bốn trang dừng sau 9 vòng, mỗi vòng tốn $2n+m$ phép toán; giải thẳng hệ phương trình thì tốn cỡ $n^3$. Cuối mạch là ba đồ thị làm phép lặp hỏng: nút cụt làm rò điểm, bẫy hút hết điểm, đường ba trang làm điểm dao động. Ba đồ thị này mở đường sang mạch 3.

### 2. Các phương pháp, thuật toán

**a) Một vòng chia điểm là phép nhân với $M_0$ (lec03-s02-01, lec03-s02-02)**
- Ý tưởng: xếp các phần điểm vào một bảng. Cột là trang gửi, hàng là trang nhận. Khi đó một vòng là nhân bảng với véc-tơ điểm.
- Từng bước: ở cột của mỗi trang, mỗi trang mà nó trỏ tới nhận một phần bằng 1 chia số liên kết ra. Để tính điểm mới của một trang, đi dọc hàng của trang đó, nhân mỗi ô với điểm của trang gửi rồi cộng lại.
- Vì sao giải được: biến "chia điểm" thành phép toán ma trận, nên viết được $r^{t}=M_0^t u$ và đặt được điều kiện $r^*=M_0r^*$.
- Khác mạch 1: công thức $z_i$ vẫn là công thức ở lec03-s01-09, chỉ được xếp lại thành ma trận. Ví dụ "Hàng A = 3/8" trên lec03-s02-02 lặp lại đúng phép tính ở lec03-s01-09.
- **Không rút ra được từ trang chiếu:** $u$ là gì. $u$ dùng ở lec03-s02-02 và lec03-s02-04 nhưng không trang nào định nghĩa. Em chỉ đoán được $u=(1/4,\dots)$ nhờ các số 1/4.

**b) Phép lặp lũy thừa: LẶP-LŨY-THỪA gọi MỘT-VÒNG và ĐỘ-THAY-ĐỔI (lec03-s02-04 … lec03-s02-06)**
- Ý tưởng: bắt đầu từ điểm chia đều, chia điểm lặp đi lặp lại cho tới khi điểm thôi đổi.
- Từng bước: cho mọi trang điểm bằng nhau. Mỗi vòng, tạo một bảng điểm mới toàn 0. Mỗi trang có liên kết ra gửi điểm của mình, chia đều, cho các trang nó trỏ tới. Sau đó cộng chênh lệch giữa bảng cũ và bảng mới. Nếu chênh lệch không quá ngưỡng thì dừng và trả kết quả cùng số vòng. Nếu chạy hết K vòng mà chưa dừng thì trả kết quả hiện có.
- Vì sao giải được: nếu chênh lệch bằng 0 thì điểm mới bằng điểm cũ, tức là đúng điểm cố định (lec03-s02-08).
- Khác các cách trước: khác lec03-s01-09 ở chỗ lặp nhiều vòng thay vì một vòng. Khác "giải hệ" ở chỗ mỗi vòng chỉ tốn $2n+m$ phép toán thay vì $n^3$.
- **Không rút ra được từ trang chiếu:**
  - Vì sao phép lặp trên bốn trang lại tiến dần tới một giá trị (lec03-s02-04, lec03-s02-06). Em chỉ thấy bằng số.
  - Vì sao giới hạn là 1/3 và 2/9. Hai đường nét đứt xuất hiện ở lec03-s02-04 mà không có phép tính nào (lec03-s02-04, lec03-s02-06).
  - Vì sao "Δ chia đôi" và "lệch × (−1/2)" (lec03-s02-06). Đó là quan sát, không có lý do.
  - Người lướt ngẫu nhiên liên quan thế nào tới $r^t$. Trang chỉ có nhãn nhỏ "tỷ lệ thời gian" (lec03-s02-04).
  - Tên "lũy thừa" từ đâu ra. Em đoán là từ $M_0^t$, nhưng trang không nói.

**c) Giải hệ / khử Gauss (lec03-s02-04, lec03-s02-09)**
- **Không rút ra được từ trang chiếu:** giải hệ nào (hệ $r=M_0r$ cộng điều kiện tổng bằng 1?), có bao nhiêu phương trình, vì sao tốn cỡ $n^3$. Trang chỉ có dòng chú thích nhỏ "giải hệ: cỡ n³" ở lec03-s02-04 và con số $10^{27}$ ở lec03-s02-09.

**d) Biến thể "ghi ngay vào r" (lec03-s02-07)**
- **Không rút ra được từ trang chiếu:** cách tính ra 83/96. Trang không nói "theo D, C, B, A" là duyệt trang đích hay trang nguồn. Trang cũng không nói lấy giá trị cũ hay giá trị vừa ghi. Em không tự tính lại được 83/96.

**e) Ba đồ thị hỏng (lec03-s02-10, lec03-s02-11)**
- Kể lại được: với C cụt, phần điểm ở C không đi đâu, tổng điểm giảm 1 → 3/4 → 13/24 → 19/48. Với bẫy C, điểm của C tăng dần về 1. Với đường ba trang, B nhảy qua lại giữa 1/3 và 2/3.
- **Không rút ra được từ trang chiếu:**
  - Vì sao trường hợp bẫy là "sai". Có phải điểm (0, 0, 1, 0) không thỏa $r=M_0r$?
  - Chữ "có" trong Kết luận trả lời câu hỏi nào, vì trang chưa hỏi gì.
  - Vì sao ba điều kiện (liên thông mạnh, không nút cụt, ước chung lớn nhất độ dài chu trình bằng 1) là đủ.
  - Vì sao đồ thị bốn trang thỏa các điều kiện đó.
  - Vì sao bẫy được gắn với điều kiện "bẫy" trong khi Kết luận không có chữ "bẫy" (lec03-s02-11).

### 3. Các công thức chính

| Công thức | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $(M_0)_{ij}=1/d_j$ nếu $j\to i$ (lec03-s02-01) | Ô (hàng i, cột j) là tỷ lệ điểm của j gửi sang i: trang j có $d_j$ liên kết ra nên mỗi liên kết mang $1/d_j$ phần. | Đủ. Hình có viền đậm cột A và nhãn "tổng cột: 1" nên kể lại được. |
| $(M_0r)_i=\sum_{j\to i}r_j/d_j$ (lec03-s02-02 a) | Điểm mới của i là tổng các phần mà mọi trang trỏ tới i gửi sang. | Đủ, đã học ở lec03-s01-09. |
| Cột tổng 1 hoặc 0; $\sum_i(M_0r)_i=\sum_jr_j$ (lec03-s02-02 b, c) | Đổi thứ tự cộng: thay vì cộng theo trang nhận thì cộng theo trang gửi. Mỗi trang gửi phát ra đúng toàn bộ điểm của mình, nên tổng không đổi. | Đọc được ký hiệu. Câu "đổi thứ tự cộng" không có trên trang, nhưng tự hiểu được. |
| $r^{t+1}=M_0r^t,\ r^0=u,\ r^t=M_0^tu$ (lec03-s02-04) | Điểm vòng sau là một vòng chia điểm áp lên điểm vòng trước. Áp t lần thì được lũy thừa t. | $u$: **không rút ra được** (lec03-s02-04). Không biết $r^t_i$ có nghĩa là xác suất người lướt ở trang i sau t bước. |
| $r^*=M_0r^*$ (lec03-s02-04) | Điểm mỗi trang bằng đúng phần nó nhận được. | Giá trị $r^*=(1/3,2/9,2/9,2/9)$: **không rút ra được** (lec03-s02-04, lec03-s02-06). |
| $\Delta=\sum_i\lvert r'_i-r_i\rvert$, dừng khi $\Delta\le\tau$ (lec03-s02-05) | Cộng mức đổi của mọi trang trong một vòng; đổi đủ ít thì dừng. | Δ nhỏ có nghĩa là gần $r^*$ hay không: **không rút ra được** (lec03-s02-08). Lec03-s02-11 ngầm cho thấy là không ("dừng nhưng sai"), nhưng không nói thẳng. |
| Bất biến $r'_i=\sum_{(j\to i)\in E'}r_j/d_j$ (lec03-s02-08) | Đã duyệt tới đâu thì mỗi trang đã nhận đúng phần từ các cạnh đã duyệt. Duyệt hết cạnh thì được $M_0r$. | Đủ. |
| $\Delta_t=0\Rightarrow M_0r^t=r^t$ (lec03-s02-08) | Đổi bằng 0 thì đã là điểm cố định. | Đủ, nhưng điều kiện dừng thật là $\Delta\le\tau$ chứ không phải $=0$. |
| $2n+m$ mỗi vòng; $16n$ byte (lec03-s02-09) | m là số phép cộng trên cạnh. $16n$ là hai véc-tơ 8 byte, biết từ lec03-s01-12. | Hai số hạng n đến từ dòng nào của mã giả: **không rút ra được** (lec03-s02-09). Dòng "trung bình: số vòng theo Δ" không cho biết là bao nhiêu vòng. |
| "Δ chia đôi", $2^{-10}$, $r_A=683/2048$ (lec03-s02-06) | Δ là 1/4, 1/8, 1/16, ...; vòng 9 thì Δ = 2^(−10) ≈ 0,00098 ≤ 0,001. | Vì sao chia đôi, và 683/2048 từ đâu: **không rút ra được** (lec03-s02-06). |
| "theo D, C, B, A: tổng 83/96" (lec03-s02-07) | — | **Không rút ra được** (lec03-s02-07). |

**Những chỗ cần sửa trước hết** (đều là chỗ không rút ra được):
1. Giá trị $r^*$ và lý do lặp hội tụ trên bốn trang (lec03-s02-04, lec03-s02-06).
2. $u$ chưa định nghĩa (lec03-s02-02, lec03-s02-04).
3. Ý nghĩa của Δ ≤ τ và chữ "sai" ở bẫy (lec03-s02-08, lec03-s02-11).
4. Con số 83/96 (lec03-s02-07).
5. Cách đếm $2n+m$ và "trung bình" (lec03-s02-09).
6. Kết luận về điều kiện hội tụ (lec03-s02-11).

---

## Đối chiếu trình tự NT-DSFA-14

| Bước chuẩn | Trang hiện có | Nhận xét |
|---|---|---|
| Bài toán | không có trang riêng | Bài toán của mạch ("tìm $r$ với $r=M_0r$") chỉ xuất hiện ở lec03-s02-04, *sau* định nghĩa ma trận và nút cụt/bẫy. |
| Ví dụ của bài toán | thiếu | Không trang nào cho thấy một điểm cố định cụ thể và kiểm lại nó. Giá trị 1/3, 2/9 hiện ra như hằng số. |
| Ứng dụng | đã có ở lec03-s01-10 | Đúng quy tắc, không nhắc lại ở đây. ✓ |
| Tính chất (có chứng minh) | lec03-s02-01, lec03-s02-02 | Có chứng minh (c). ✓ Nhưng (a) và ví dụ "Hàng A" lặp lại lec03-s01-09. |
| (lệch) định nghĩa nút cụt/bẫy | lec03-s02-03 | Đặt trước phần ý tưởng nhưng 7 trang sau mới dùng (lec03-s02-10). Trang không đóng vai trò nào trong mạch tính chất → ý tưởng → mã giả. |
| Ý tưởng | lec03-s02-04 | Có, nhưng thiếu lý do vì sao lặp lại tới được điểm cố định và thiếu nghĩa của người lướt. |
| Mã giả có hàm con | lec03-s02-05 | ✓ Có LẶP-LŨY-THỪA, MỘT-VÒNG, ĐỘ-THAY-ĐỔI; hàm con có tên và được gọi lại. |
| Chạy tay ngay sau mã giả, hiện dần | lec03-s02-06 | ✓ Có 11 lượt bấm. Thiếu hình đồ thị trên trang. Không gắn cột với số dòng mã giả. Bỏ qua vòng 4–9 bằng một khẳng định không có lý do. |
| Cài đặt (không mã) | lec03-s02-07 | ✓ Đúng vị trí, không có mã. Nội dung quá cô đọng, có dòng không giải mã được. |
| Đánh giá: bất biến | lec03-s02-08 | ✓ Có bất biến của MỘT-VÒNG và mệnh đề cho vòng ngoài. |
| Đánh giá: thời gian, bộ nhớ, tốt nhất/xấu nhất/trung bình | lec03-s02-09 | Có đủ bốn dòng. Bộ nhớ chỉ có nửa câu. "Trung bình" không định lượng. Tốt nhất không có ví dụ đồ thị. |
| Giới hạn → cải tiến | lec03-s02-10, lec03-s02-11 | Hợp lý ở vị trí cuối phần đánh giá, làm cầu sang mạch 3. Kết luận về điều kiện hội tụ là *tính chất của bài toán* nhưng được nêu không chứng minh và không ghi "thừa nhận". |
| Cải tiến | ở mạch 3 | Đúng: bù nút cụt và dịch chuyển đi vòng rút gọn ở mạch 3. |
| Bài tập cuối mạch | lec03-s02-12 | ✓ Bài 03.1 chính là chìa khóa giải thích "B = C = D" ở lec03-s02-06, nhưng hai trang chưa nối với nhau. |

**Các chỗ lệch trình tự:**
1. Thiếu bước **bài toán → ví dụ**. Mạch đi thẳng vào định nghĩa $M_0$ (lec03-s02-01).
2. **lec03-s02-03** (nút cụt, bẫy) đứng sai chỗ: đặt giữa phần tính chất và phần ý tưởng, nhưng chỉ dùng ở lec03-s02-10.
3. **lec03-s02-02** lặp lại ví dụ của mạch 1 thay vì dùng ví dụ mới để nói lên tính chất.
4. **Tính chất hội tụ** (lec03-s02-11) xuất hiện sau phần đánh giá, ở dạng phát biểu trần, không có chứng minh hay chú thích "thừa nhận".
5. Phần **đánh giá trung bình** (lec03-s02-09) không có nội dung định lượng.

---

## Góp ý theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1: làm cho sinh viên tự suy ra $r^*$ và việc hội tụ

**Thêm trang mới "Bài toán: điểm mà một vòng giữ nguyên; ví dụ bốn trang"**, đặt ngay sau lec03-s02-00.
- Chữ trên trang: "Đầu vào: G. Đầu ra: phân phối r, mỗi trang có điểm bằng phần nó nhận." Ghi $u=(1/n,\dots,1/n)$ ngay tại đây.
- Hình: đồ thị bốn trang, mỗi nút ghi điểm $r^*$ (A = 1/3; B, C, D = 2/9). Mỗi cạnh ghi phần điểm nó mang: ba cạnh của A mỗi cạnh 1/9, hai cạnh của B mỗi cạnh 1/9, cạnh C→A mang 2/9 (vẽ đậm), hai cạnh của D mỗi cạnh 1/9. Cạnh nào cũng mang 1/9, trừ C→A mang 2/9, nên hình rất dễ đọc.
- Kiểm theo lượt bấm: A nhận 1/9 + 2/9 = 1/3 ✓, B nhận 1/9 + 1/9 = 2/9 ✓, C nhận 1/9 + 1/9 = 2/9 ✓, D nhận 1/9 + 1/9 = 2/9 ✓.
- So sánh: với $u$ thì A nhận 3/8 ≠ 1/4 (lec03-s01-09), tức là $u$ chưa phải điểm cố định.
- Câu dẫn: "Tìm $r^*$ thế nào khi $n=10^9$?"

**lec03-s02-06: giải thích "Δ chia đôi" ngay trên trang.** Thêm hai lượt bấm trước dòng kết luận:
- Bấm 11: "B = C = D ở mọi vòng (Bài tập 03.1). A nhận $r_B/2+r_C=\tfrac32\cdot\tfrac{1-r_A}{3}$, nên $r_A^{\text{mới}}=\tfrac{1-r_A}{2}$: A nhận nửa phần điểm còn lại của ba trang kia."
- Bấm 12: "Điểm dừng: $r=(1-r)/2\Rightarrow r=1/3$, B = C = D = 2/9. Lệch mới bằng −½ lệch cũ. Δ = 3·|lệch| nên chia đôi. $\Delta_t=2^{-(t+2)}\le10^{-3}$ lần đầu khi t = 8, nên trả $(r^9,9)$, $r_A=1/3+1/6144=683/2048$."
- Thay biểu đồ lệch nhỏ bên phải bằng **trục số $r_A$** từ 0,2 đến 0,4, có vạch 1/3. Bốn điểm 1/4, 3/8, 5/16, 11/32 nối bằng mũi tên nhảy qua lại hai bên vạch. Ghi khoảng cách tới 1/3 ở từng bước: 1/12, 1/24, 1/48, 1/96, kèm nhãn "mỗi bước: đổi phía, còn một nửa".
- Một dòng $r_A^{\text{mới}}=(1-r_A)/2$ giải thích cùng lúc bốn điều: giá trị $r^*$, vì sao hội tụ, vì sao Δ chia đôi, và vì sao cần 9 vòng.

**lec03-s02-04 (Ý tưởng):**
- Viết rõ: "$r^t_i$ = xác suất người lướt ở trang i sau t bước; $r^*$ = tỷ lệ thời gian người lướt ở mỗi trang về lâu dài."
- Sửa nhãn cạnh cho thống nhất. Hiện có hai cạnh ghi "1/12" và một cạnh ghi "1/4 × 1/3". Nên ghi "1/4 × 1/3 = 1/12" một lần, có chú thích "xác suất ở A × xác suất chọn cạnh".
- Thay dòng mồ côi "giải hệ: cỡ n³" bằng một hàng so sánh: "giải $r=M_0r$, $\sum r_i=1$ bằng khử Gauss: $n^3$ / lặp: $2n+m$ mỗi vòng". Thêm câu: "lặp t lần = nhân $M_0^t$, nên gọi là lặp *lũy thừa*."

### Ưu tiên 2: ý nghĩa của điều kiện dừng và "dừng nhưng sai"

**lec03-s02-08:** thêm một dòng cuối: "Δ ≤ τ chỉ nói *đổi ít*, không bảo đảm *gần $r^*$* (xem lec03-s02-11). Mạch 3 sẽ cho cận sai số." Thêm câu này giúp sinh viên mong đến mạch 3.

**lec03-s02-11:**
- Viết lại Kết luận thành: "Từ mọi $r^0$, phép lặp hội tụ về **đúng một** phân phối $r^*$ khi: (1) liên thông mạnh, tức đi được giữa mọi cặp trang, điều này loại cả nút cụt lẫn bẫy; (2) ước chung lớn nhất các độ dài chu trình bằng 1, tức không có nhịp chẵn lẻ. *Thừa nhận, không chứng minh.*"
- Thêm hình nhỏ: đồ thị bốn trang tô hai chu trình A→B→A (độ dài 2) và A→D→B→A (độ dài 3), ghi "ƯCLN = 1". Như vậy sinh viên thấy được vì sao ví dụ ở lec03-s02-06 hội tụ.
- Dưới mỗi ô, ghi rõ nghĩa của chữ "sai":
  - C cụt: "r → 0, không còn là phân phối".
  - Bẫy C: "tới điểm cố định thật (0, 0, 1, 0), nhưng vô nghĩa: C hút hết điểm".
  - Đường ba trang: "lệch × (−1): không bao giờ nhỏ đi" (so với × (−1/2) ở bốn trang).
- Đổi nhãn ô bẫy từ "bẫy" thành "vi phạm liên thông mạnh" để khớp với lời Kết luận.

### Ưu tiên 3: cài đặt và chi phí giải mã được

**lec03-s02-07:** trang đang trống hơn nửa. Viết lại dòng "ghi ngay vào r" như sau: "tính lần lượt đích D, C, B, A, mỗi đích dùng giá trị vừa ghi: D = 5/24, C = 3/16, B = 3/16, A = 9/32, tổng 83/96 ≠ 1, mất tính chất (c)." Hình: hai mảng r, r′ (đọc ở mảng này, ghi ở mảng kia) đặt cạnh một mảng r bị ghi đè, ô bị đọc sai tô đỏ. Thêm các dòng:
- "đổi vai r và r′ sau mỗi vòng thay vì cấp mảng mới: bộ nhớ $16n$";
- "MỘT-VÒNG duyệt theo nguồn (đẩy điểm đi), khớp với danh sách liên kết ra";
- "số thực: theo dõi $\sum r_i$; tổng lệch khỏi 1 do làm tròn thì chuẩn hóa; tổng giảm đều thì có nút cụt".

**lec03-s02-09:**
- Ghi chú theo dòng mã giả, giống lec03-s05-09 đã làm: $\underbrace{n}_{\text{MỘT-VÒNG dòng 1}}+\underbrace{m}_{\text{dòng 3}}+\underbrace{n}_{\text{ĐỘ-THAY-ĐỔI}}$.
- Thêm hàng **bộ nhớ**: $16n$ (r, r′) cộng phần lưu đồ thị.
- Tốt nhất: nêu ví dụ cụ thể "chu trình A→B→C→A: $M_0u=u$, 1 vòng".
- Trung bình: "số vòng ≈ $\log(\Delta_0/\tau)/\log(1/\rho)$, với ρ là tỷ số Δ giảm mỗi vòng. Bốn trang ρ = 1/2: $\log_2 250\approx 8$, cộng 1 thành 9 vòng."
- Xấu nhất: "đường ba trang, ρ = 1: chạy đủ K vòng".
- Như vậy bốn trường hợp được gắn với ba đồ thị sinh viên đã biết.

### Ưu tiên 4: gọn mạch, nối các trang với nhau

- **Gộp lec03-s02-01 + lec03-s02-02.** Giữ ma trận và hình cột A. Thêm ba mệnh đề (a)–(c) dạng một dòng. Chứng minh (c) viết bằng một câu có chữ: "đổi thứ tự cộng: mỗi cột phát hết điểm của nguồn". Bỏ ví dụ "Hàng A = 3/8" vì trùng lec03-s01-09. Đưa định nghĩa nút cụt vào (b): "cột toàn 0 ⇔ $d_j=0$: nút cụt, tập $\mathcal D$". Trang lec03-s02-02 hiện còn bị chen sát chân trang nên gộp lại thì thoáng hơn.
- **Bỏ lec03-s02-03.** Đưa định nghĩa bẫy liên kết (một dòng) vào lec03-s02-10. Ba ô hình ở lec03-s02-10 đã vẽ đúng các biến thể nên không mất gì.
- **lec03-s02-06:** thêm hình thu nhỏ đồ thị bốn trang ở góc trang. Mỗi lượt bấm ghi phần gửi trên cạnh của vòng đang tính. Ghi số dòng mã giả lên đầu cột: "dòng 3 → cột gửi", "dòng 4 → Δ", "dòng 6 → so với τ". Thêm chú thích "vòng s ứng với t = s − 1; Δ ở vòng 1 là $\Delta_0$" để khớp ký hiệu $\Delta_t$ ở lec03-s02-08.
- **lec03-s02-12:** thêm một dòng nối: "Kết quả này cho đẳng thức $r_A^{\text{mới}}=(1-r_A)/2$ ở lec03-s02-06."

---

## Kế hoạch trang và trần 72 trang (NT-DSFA-16)

Theo `cac-mach-khac.md`, phần giảng mạch 1–6 hiện có 12 + 13 + 14 + 12 + 12 + 8 = **71 trang**. Ở đây em giả sử mạch 7 (bài tập trên lớp) không tính vào trần.

| Thay đổi | Số trang |
|---|---|
| Thêm trang "Bài toán + ví dụ điểm cố định" | +1 |
| Gộp lec03-s02-01 + lec03-s02-02 | −1 |
| Bỏ lec03-s02-03 (bẫy chuyển sang lec03-s02-10, nút cụt chuyển sang trang đã gộp) | −1 |
| Các sửa ở lec03-s02-04, -06, -07, -08, -09, -11, -12 (dùng chỗ trống sẵn có hoặc thay hình) | 0 |
| **Mạch 2: 13 → 12 trang; cả bài: 71 → 70** | **−1** |

Trình tự mới: s02-00 → [mới] bài toán + ví dụ → s02-01⊕02 (ma trận và tính chất) → s02-04 (ý tưởng) → s02-05 (mã giả) → s02-06 (chạy tay) → s02-07 (cài đặt) → s02-08 (tính đúng) → s02-09 (chi phí) → s02-10 (có thêm định nghĩa bẫy) → s02-11 → s02-12. Trình tự này khớp với NT-DSFA-14.

---

## Chấm điểm

"Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9 vì phần Kể lại còn nhiều chỗ không rút ra được: $r^*$, lý do hội tụ, $u$, Δ chia đôi. "Liên kết ví dụ–toán" dưới 9 vì ý 3 chưa làm được đầy đủ: 1/3 và 2/9, 83/96, $2n+m$, 683/2048.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |
