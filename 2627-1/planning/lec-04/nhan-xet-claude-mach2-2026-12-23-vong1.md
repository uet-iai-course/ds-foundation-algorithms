# Nhận xét của Claude CLI (thay Codex): mạch 2 "Xếp hạng theo chủ đề: PageRank theo chủ đề", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d3e7583` cộng thay đổi chưa commit; 11 trang (lec04-s02-00, lec04-s02-01, lec04-s02-02, lec04-s02-03, lec04-s02-04, lec04-s02-05, lec04-s02-06, lec04-s02-07, lec04-s02-08, lec04-s02-09, lec04-s02-10).
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Xếp hạng theo chủ đề: PageRank theo chủ đề" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/2

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec04-s02-00, lec04-s02-01, lec04-s02-02, lec04-s02-03, lec04-s02-04, lec04-s02-05, lec04-s02-06, lec04-s02-07, lec04-s02-08, lec04-s02-09, lec04-s02-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec04-s02-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét mạch 2 (lec04-s02-00 → lec04-s02-10): Xếp hạng theo chủ đề, PageRank theo chủ đề

Tôi đã đọc 11 ảnh trang, `mach.md` và `cac-mach-khac.md`. Tôi cũng tính lại mọi số trên trang: bảng chạy tay, điểm cố định, $\lVert r^2-r^*_v\rVert_1=8/175$, $K_\varepsilon=86$ và $86(5n+\ell)$ đều đúng.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

PageRank chung (Bài 03) cho mọi người một bảng xếp hạng. Ở đồ thị bốn trang, A đứng đầu (0,321) còn B, C, D bằng nhau (0,226). Người quan tâm B, D muốn B, D lên đầu, nhưng không thể lưu sẵn một véc-tơ cho mỗi người: theo mạch 1, việc đó tốn $8\cdot10^{18}$ byte. Phần này giữ nguyên phép lặp PageRank và chỉ đổi một chỗ: người lướt nhảy về tập chủ đề $S$ thay vì nhảy đều. Mạch đi theo thứ tự: định nghĩa $r^*_v$ → chứng minh phép lặp giữ phân phối → mã giả → chạy tay → cài đặt → bất biến → hội tụ → chi phí, và kết thúc ở con số $1{,}3\cdot10^{12}$ phép toán cho mỗi truy vấn.

- Rút ra được từ lec04-s02-00, s02-03 và s02-05.
- **Không rút ra được từ trang chiếu (lec04-s02-09):** con số $1{,}3\cdot10^{12}$ là tốt hay xấu, và mạch có giữ được lời hứa ở lec04-s02-00 không. Trang dừng ở con số mà không kết luận. Sinh viên không biết rằng tính lúc hỏi thì tránh được việc lưu trữ nhưng quá chậm, và chính điều đó dẫn sang mạch 3.

### 2. Thuật toán PageRank theo chủ đề

- **Ý tưởng trong một câu:** chạy lại PageRank, nhưng mỗi lần "nhảy ngẫu nhiên" thì người lướt chỉ nhảy về các trang của $S$.
- **Từng bước, kể bằng lời:**
  1. Ban đầu chia đều toàn bộ điểm cho các trang của $S$; trang ngoài $S$ được 0.
  2. Mỗi vòng, cộng tổng điểm đang nằm ở các nút cụt.
  3. Mỗi trang chia đều điểm của mình cho các trang nó trỏ tới, rồi giữ lại phần β của phần chia đó.
  4. Điểm ở nút cụt (nhân β) được rải đều cho mọi trang.
  5. Mỗi trang của $S$ được cộng thêm phần $1-\beta$ chia đều. Trang ngoài $S$ không được cộng gì.
  6. Đo tổng chênh lệch giữa điểm mới và điểm cũ. Dừng khi chênh lệch đủ nhỏ hoặc đã chạy đủ $K$ vòng.
- **Vì sao giải được vấn đề:** mỗi vòng, trang của $S$ được bơm một lượng cố định (1/10 ở ví dụ). Trang mà $S$ trỏ tới nhận lại điểm đó qua liên kết. Kết quả B, D đạt 0,281, vượt A (0,257) và C (0,181). Ý này rút ra được từ lec04-s02-03 ("Trang của $S$ nhận phần dịch chuyển; trang $S$ trỏ tới nhận theo liên kết") và từ bảng ở lec04-s02-05.
- **Khác Bài 03 ở đâu:** khởi tạo $r\leftarrow v$ thay vì $r\leftarrow u$; số hạng dịch chuyển là $(1-\beta)v_i$ thay vì $(1-\beta)/n$. Hai chỗ này có khung vàng ở lec04-s02-04 và tô màu ở lec04-s02-03.

**Chỗ không rút ra được từ trang chiếu:**

- **lec04-s02-05.** Hình có nhãn "cùng nguồn vào" và "B hơn 1/10" nhưng không nói cặp trang nào cùng nguồn vào. Thực ra B và C cùng nhận từ A và D. Trang cũng không giải thích vì sao bảng gộp cột "B = D".
- **lec04-s02-03.** Nhãn cạnh "×1/3", "×1/2" chưa nhân β, còn nhãn "+1/10" đã nhân $1-\beta$. Sinh viên tính theo hình sẽ quên nhân 4/5 cho phần đi theo liên kết.
- **lec04-s02-01.** Trang cho sẵn $r^*_v=(9/35,\dots)$ nhưng không nói các số này lấy từ đâu (giải hệ hay lặp). Sinh viên chỉ kiểm lại được hàng B.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $F_v(r)_i$, ba số hạng (s02-01) | (1) Mỗi trang $j$ trỏ tới $i$ gửi phần điểm $r_j/d_j$; nhân β vì chỉ đi theo liên kết với xác suất β. (2) Tổng điểm ở nút cụt, nhân β, chia đều cho $n$ trang. (3) Phần $1-\beta$ dịch chuyển, chia theo $v$: chỉ trang của $S$ nhận. | Đủ |
| $(v_S)_i$ (s02-01) | Mỗi trang của $S$ được $1/\lvert S\rvert$, trang khác được 0. | Đủ |
| $\sum_iF_v(r)_i=1$ (s02-02) | Phần liên kết cộng phần nút cụt chuyển hết điểm cũ, còn lại β. Phần dịch chuyển góp $1-\beta$. Tổng vẫn bằng 1, không âm. | Đủ |
| Cập nhật $r'_i$ (s02-03, s02-04) | Ba số hạng ứng với ba dòng mã giả: $z$, $e$, $(1-\beta)v_i$. | Đủ |
| $\lVert r^t-r^*_v\rVert_1\le\beta^t\lVert r^0-r^*_v\rVert_1$ (s02-08) | Tổng chênh lệch so với đáp số co lại β lần mỗi vòng. Chênh lệch ban đầu không quá 2 vì đó là hai phân phối. | **Không rút ra được từ trang chiếu (lec04-s02-08):** vì sao co đúng β. Câu "Trực quan" chỉ nói "nhận cùng phần dịch chuyển". Trang không nói phần (3) triệt tiêu khi trừ, cũng không nói phần liên kết không làm khoảng cách $\ell_1$ tăng. Trang cũng không ghi tính duy nhất của điểm cố định lấy từ đâu. |
| $\lVert r^{t+1}-r^*_v\rVert_1\le\frac{\beta}{1-\beta}\Delta_t$ (s02-08) | Sai số còn lại không vượt tổng các bước sau. Mỗi bước sau nhỏ hơn bước trước β lần, nên tổng không vượt $(\beta+\beta^2+\dots)\Delta_t$. | Trang không ghi bước trung gian $\Delta_{t+1}\le\beta\Delta_t$, sinh viên phải tự đoán. |
| $2\beta^K\le\varepsilon$, $K_\varepsilon=86$ (s02-09) | Cần bao nhiêu vòng để sai số chắc chắn dưới ε. | **Không rút ra được từ trang chiếu (lec04-s02-09):** trang không định nghĩa ε (chỉ thấy $10^{-8}$ trong ngoặc) và không nói ε khác τ thế nào. Trang cũng không nói "20–23" là dải trên tập $v$ nào, và không nói vì sao bước "phần bù, dịch chuyển" tốn $2n$ trong khi Bài 03 chỉ tốn $n$. |
| $86(5n+\ell)\approx1{,}3\cdot10^{12}$ (s02-09) | Số phép toán cho mỗi truy vấn. | Thiếu kết luận (xem ý 1). |

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | s01-06, s01-07, s01-12 (mạch 1); s02-00 nhắc lại | ✓ Đúng quy tắc ứng dụng nêu một lần ở mạch 1. Tuy nhiên s02-01 dùng $S=\{\mathrm B,\mathrm D\}$ và các số mà **không có hình đồ thị**; đến s02-03 hình mới hiện. |
| Tính chất (có chứng minh) | s02-02 (giữ phân phối, có chứng minh) | **Lệch 1:** tính duy nhất của $r^*_v$ là tính chất của bài toán, nhưng đến s02-08 mới nêu. Trong khi đó s02-01 đã viết "$r^*_v$ là điểm cố định", tức là dùng trước khi chứng minh. Định lý co β cũng **không có chứng minh**. |
| Ý tưởng | s02-03 | ✓ Đúng vị trí. Có điều s02-01 đã đặt "Trực quan. Người lướt nhảy về $S$" lên trước, nên ý tưởng xuất hiện hai lần. |
| Mã giả (hàm con có tên, gọi lại) | s02-04 | ✓ Hàm MỘT-VÒNG-THEO-CHỦ-ĐỀ gọi lại TỔNG-NÚT-CỤT, MỘT-VÒNG, ĐỘ-THAY-ĐỔI của Bài 03. |
| Chạy tay ngay sau, hiện dần | s02-05 | ✓ Có 5 lượt bấm. **Lệch nhỏ:** hình ở trạng thái cuối trộn giá trị $r^0$ (các ô 0, 1/2) với thông tin vòng 1 ($z_{\mathrm A}$, +1/10) mà không ghi thời điểm. Ví dụ có $\delta=0$, nên số hạng (2) không bao giờ được chạy thử. |
| Cài đặt, không có mã | s02-06 | ✓ Không có mã. Trang gần như trống: ba gạch đầu dòng, không có số liệu minh họa. |
| Đánh giá: bất biến | s02-07 | ✓ Có đủ khởi tạo, duy trì, kết thúc. Nhưng nội dung **lặp lại gần nguyên văn** phần "Hệ quả" ở s02-02. |
| Đánh giá: thời gian, bộ nhớ, tốt/xấu/trung bình | s02-08, s02-09 | Gần đủ. "Tốt nhất 1" chưa cho ví dụ $v$ nào đạt được. "Thường gặp" đo trên một đồ thị bốn trang, chưa phải trường hợp trung bình. |
| Cải tiến | (mạch 3) | Chấp nhận được, vì ghép véc-tơ là mạch riêng. **Lệch 2:** s02-09 không có câu nối sang mạch 3. |
| Bài tập cuối mạch | s02-10 | ✓ Có, nhưng trang trống: không có hình đồ thị, không có gợi ý. |

Thuật toán chính đi đủ vòng. Thuật toán phụ (TỔNG-NÚT-CỤT, MỘT-VÒNG, ĐỘ-THAY-ĐỔI) được nhắc lại một dòng ở s02-04. Như vậy là hợp lý.

---

## Vấn đề và đề xuất theo trang

**lec04-s02-01: định nghĩa.**
- Đặt một **hình nhỏ của đồ thị bốn trang** ở góc phải: B, D viền đôi, hai mũi tên cam nét đứt từ ô "nhảy" vào B, D.
- **Tô màu ba số hạng của $F_v$** cho khớp với s02-03: (1) xanh "nhánh β theo liên kết", (2) xám "nút cụt", (3) cam "nhánh $1-\beta$ về $S$". Dòng kiểm hàng B dùng cùng ba màu: A→B và D→B xanh, phần 0 xám, phần 1/10 cam.
- Tách thành hai lượt bấm. Lượt 1 hiện định nghĩa và $v_S$. Lượt 2 hiện số liệu.
- Thêm một chú thích ngắn: "$r^*_v$ tồn tại, duy nhất: xem trang tính chất kế tiếp", để khỏi dùng một kết quả trước khi chứng minh.

**lec04-s02-02, kèm một trang mới ngay sau: tính chất.**
- Giữ s02-02 như hiện tại.
- **Thêm trang "Hai véc-tơ bất kỳ lại gần nhau β lần mỗi vòng"** (trang mới, giữa s02-02 và s02-03). Trang này nêu tính duy nhất ngay trong khối tính chất, kèm chứng minh hai dòng:
  - $F_v(r)-F_v(r')=\beta\,(\text{phần liên kết và nút cụt})(r-r')$, vì số hạng (3) không phụ thuộc $r$ nên triệt tiêu khi trừ.
  - Phần liên kết chỉ chuyển điểm đi chứ không tạo thêm điểm, nên khoảng cách $\ell_1$ không tăng.
  - Câu "Trực quan" ở s02-02 ("mỗi trang gửi đi β phần điểm") chính là chìa khóa của chứng minh này.
- **Hình đề xuất:** hai cột chồng cho hai véc-tơ $r$, $r'$ trên A, B, C, D, với cùng phần cam 1/10 ở B, D. Mũi tên "trừ" cho thấy phần cam biến mất, chỉ còn phần chênh lệch xanh bị nhân 4/5.
- Số minh họa lấy từ chính bảng s02-05: $\Delta_0=0{,}8$, $\Delta_1=0{,}16$, $\Delta_2=0{,}064$. Mỗi bước đều $\le\beta$ lần bước trước (tỉ lệ thực tế là 0,2 và 0,4).
- Sau khi thêm trang này, s02-08 chỉ còn phần đánh giá: tốc độ hội tụ và luật dừng.

**lec04-s02-03: ý tưởng.**
- Sửa nhãn cạnh thành "×β/3", "×β/2", "×β", hoặc thêm chú thích "nhánh β: nhân 4/5". Như vậy hai loại nhãn mới cùng đơn vị với "+1/10".
- Ghi rõ "+1/10 = $(1-\beta)\cdot\frac1{\lvert S\rvert}$".
- Thêm dòng so sánh: "PageRank chung: mỗi trang +1/20; theo chủ đề: B, D +1/10, A, C +0". Đây là toàn bộ cơ chế của thuật toán, đọc được trong một câu.

**lec04-s02-04: mã giả.**
- Đổi chú thích "khung: thay $r\leftarrow u$" và "khung: khác Bài 03" thành "ô vàng: dòng khác Bài 03", đặt ngay cạnh ô.
- Ở lượt bấm cuối, gắn nhãn nhỏ (1), (2), (3) vào ba số hạng của dòng $r'_i$, cùng màu với s02-01, để s02-07 tham chiếu được.

**lec04-s02-05: chạy tay.** Đây là trang tốt nhất của mạch; đề xuất là làm rõ thêm.
1. **Chạy vòng 1 theo đúng các hàm con:**
   - TỔNG-NÚT-CỤT cho δ = 0.
   - MỘT-VÒNG cho $z=(1/4,1/4,1/4,1/4)$, tức đều cả bốn trang.
   - $e=0$.
   - Dịch chuyển cho $r^1=(1/5,1/5,1/5,1/5)+(0,1/10,0,1/10)$.

   Chuyện $z$ đều cả bốn trang rất đáng chỉ ra: nó cho thấy chính phần cam tạo ra khác biệt.
2. **Thêm biểu đồ cột chồng thay cho các nhãn rời rạc.** Mỗi vòng $t=0,1,2,3$ và giới hạn có bốn cột A, B, C, D. Phần xanh là $\beta z_i$, phần cam là $(1-\beta)v_i$. Ở giới hạn, phần xanh là A 0,257, B = C = D 0,181; phần cam là 0,1 ở B, D. Chú thích: "B, D vượt C đúng phần cam 1/10 ở mọi vòng, vì B và C cùng nguồn vào (A và D)".
3. Ghi lý do cột "B = D": hai trang có công thức đối xứng và bắt đầu bằng nhau.
4. Đổi tiêu đề cột "$\Delta_{t-1}$" thành "$\lVert r^t-r^{t-1}\rVert_1$" để khỏi lệch chỉ số với s02-08 (nhãn "$\Delta_1\ (t=2)$").
5. Lượt bấm cuối thêm kết luận đối chiếu với bài toán: "B, D lên đầu: 0,281 > 0,257 (A) > 0,181 (C); PageRank chung A đứng đầu".
6. Ghi thời điểm cho các nhãn trên hình, ví dụ "$r^0$:" trước các ô 0 và 1/2, "vòng 1:" trước $z_{\mathrm A}$ và +1/10.

**lec04-s02-06 và lec04-s02-07: gộp thành một trang "Cài đặt và bất biến"** (bù cho trang mới ở trên).
- Ở s02-06, mỗi lỗi cài đặt chính là một cách phá bất biến ở s02-07, nên đặt chúng cạnh nhau sẽ hợp lý hơn:
  - "Quên chia $\lvert S\rvert$" phá phần "là phân phối". Số minh họa: $v=(0,1,0,1)$ cho tổng bằng 2 ở mọi vòng.
  - "Ghi đè $r$ giữa vòng" phá phần "$r=F_v(r^{t-1})$". Số minh họa: cập nhật A trước, B sẽ dùng $r^1_{\mathrm A}=1/5$ thay cho $r^0_{\mathrm A}=0$, cho $r_{\mathrm B}=\frac45(\frac1{15}+\frac14)+\frac1{10}\ne\frac3{10}$.
  - "$v$ thiếu trang" phá phần khởi tạo.
- Trình bày thành bảng ba hàng × hai cột: lỗi | phần bất biến bị phá.
- Bỏ phần lặp lại "$r^0=v$, $r^{t+1}=F_v(r^t)$"; chỉ ghi "theo s02-02".
- Thêm một điểm cài đặt có ích: lưu $v$ thưa, chỉ giữ $S$, vì $v$ chỉ khác 0 trên $\lvert S\rvert$ trang.

**lec04-s02-08: hội tụ** (sau khi chứng minh đã chuyển lên khối tính chất).
- Giữ hai bất đẳng thức, ghi rõ bước $\Delta_{t+1}\le\beta\Delta_t$.
- **Thêm biểu đồ thang log** theo $t=0..3$ với ba đường:
  - sai số thật: 0,876 → 0,114 → 0,046 → 0,018;
  - cận $\beta^t\cdot0{,}876$;
  - cận $4\Delta_{t-1}$.
- Chú thích: "Dừng ở $t=3$ với $\tau=1/10$: bảo đảm sai số ≤ 0,4, thực tế 0,018. Cận chặt khi số liệu xấu nhất, lỏng ở ví dụ này."

**lec04-s02-09: chi phí.**
- Định nghĩa ε ngay trên trang: "ε: sai số muốn bảo đảm; τ: ngưỡng dừng theo Δ".
- Ghi "20–23" là dải trên những tập $S$ nào.
- Thêm lý do cho "$2n$, Bài 03: $n$": mỗi trang thêm một phép nhân $(1-\beta)v_i$.
- Cho ví dụ trường hợp tốt nhất: $S$ gồm hai trang chỉ trỏ lẫn nhau, khi đó $v$ đã là điểm cố định và $\Delta_0=0$.
- **Thêm câu chốt nối sang mạch 3:** "$1{,}3\cdot10^{12}$ phép toán ≈ 20 phút ở $10^9$ phép/giây cho một truy vấn: tránh được $8\cdot10^{18}$ byte nhưng quá chậm. Cần tính trước, xem mạch 3."
- Có thể vẽ thêm một hình nhỏ hai cột "lưu từng người / tính khi hỏi", để mạch 3 thêm cột thứ ba (s03-01 đã có hình này).

**lec04-s02-10: bài tập.**
- Thêm hình nhỏ đồ thị bốn trang với A viền đôi.
- Thêm gợi ý nối với ví dụ: "B và C cùng nguồn vào, lại cùng nằm ngoài $S$: so $r_{\mathrm B}$ với $r_{\mathrm C}$".
- Nêu dạng đáp số cần có: bốn phân số, tổng bằng 1.

---

## Cân đối trang (trần 72 trang, NT-DSFA-16)

| Thay đổi | Số trang |
|---|---|
| Thêm trang tính chất "co β, duy nhất" sau s02-02 | +1 |
| Gộp s02-06 và s02-07 thành "Cài đặt và bất biến" | −1 |
| Các đề xuất khác: sửa trong trang hiện có, dùng lượt bấm | 0 |
| **Tổng mạch 2** | **11 → 11** |

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8,5 |
