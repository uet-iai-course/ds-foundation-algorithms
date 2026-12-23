# Nhận xét của Claude CLI (thay Codex): mạch 2 "Xếp hạng trang: phép lặp lũy thừa", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d3e7583` cộng thay đổi chưa commit; 13 trang (lec03-s02-00, lec03-s02-01, lec03-s02-02, lec03-s02-03, lec03-s02-04, lec03-s02-05, lec03-s02-06, lec03-s02-07, lec03-s02-08, lec03-s02-09, lec03-s02-10, lec03-s02-11, lec03-s02-12).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Xếp hạng trang: phép lặp lũy thừa" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/2

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Nhận xét bản sau chỉnh sửa: Mạch 2, "Xếp hạng trang: phép lặp lũy thừa" (lec03-s02-00 … lec03-s02-12)

## Kể lại như sinh viên

*(Em chỉ dựa vào ảnh và chữ trên 13 trang, cộng những gì đã học ở mạch 1.)*

### 1. Ý đồ của phần này

Mạch 1 dừng ở chỗ một vòng chia điểm chưa đủ: A đi từ 1/4 lên 3/8 rồi xuống 5/16. Cần một véc-tơ điểm mà điểm mỗi trang đem chia bằng đúng điểm nó nhận được (lec03-s01-10).

Mạch này viết một vòng chia điểm thành phép nhân với ma trận liên kết $M_0$. Sau đó nó lặp vòng đó, bắt đầu từ véc-tơ đều $u$, cho tới khi tổng độ thay đổi Δ không quá ngưỡng τ. Trên bốn trang, phép lặp dừng sau 9 vòng; mỗi vòng tốn $2n+m$ phép toán, rẻ hơn nhiều so với khử Gauss tốn $n^3$.

Cuối mạch có ba đồ thị: C cụt, bẫy C và đường ba trang. Trên đó phép lặp "dừng nhưng sai" hoặc chạy hết K vòng. Ba đồ thị này là lý do để sang mạch 3.

- **Không rút ra được từ trang chiếu (lec03-s02-04, lec03-s02-09):** vì sao không giải thẳng. Trang chỉ có nhãn xám "giải hệ: cỡ n³" và dòng "Khử Gauss n ẩn: n³ = 10²⁷". Em không biết đó là hệ nào: $r=M_0r$ thêm điều kiện tổng bằng 1? Vì vậy em chỉ hiểu được một nửa lý do phải dùng phép lặp.

### 2. Các phương pháp, thuật toán

**a) Ma trận liên kết; một vòng là phép nhân với $M_0$ (lec03-s02-01, lec03-s02-02)**
- *Ý tưởng:* xếp các phần điểm vào một bảng. Cột là trang gửi, hàng là trang nhận.
- *Từng bước:* ở cột của trang j, mỗi trang mà j trỏ tới nhận 1 chia bậc ra của j. Muốn biết điểm mới của trang i thì đi dọc hàng i, nhân mỗi ô với điểm của trang gửi rồi cộng lại.
- *Vì sao giải được:* chia điểm trở thành nhân ma trận. Mỗi cột tổng 1 nên tổng điểm giữ nguyên.
- *Khác mạch 1:* cùng công thức $z_i$ ở lec03-s01-09, chỉ xếp lại thành ma trận. Hình cột A viền đậm cùng hàng "tổng cột: 1 1 1 1" giúp em kể lại được.
- *Chỗ vướng nhỏ:* "Hàng A: $(M_0u)_A$" ở lec03-s02-02 dùng $u$, nhưng tới lec03-s02-04 mới định nghĩa $u$. Em đoán được nhờ các số 1/4.

**b) Phép lặp lũy thừa: LẶP-LŨY-THỪA gọi MỘT-VÒNG và ĐỘ-THAY-ĐỔI (lec03-s02-04 … lec03-s02-06)**
- *Ý tưởng:* bắt đầu từ điểm chia đều, chia điểm lặp đi lặp lại cho tới khi điểm thôi đổi.
- *Từng bước:*
  1. Cho mọi trang điểm 1/n.
  2. Mỗi vòng, lập một bảng mới toàn 0. Mỗi trang có liên kết ra chia đều điểm cũ của mình cho các trang nó trỏ tới, cộng vào bảng mới.
  3. Cộng độ chênh của từng trang giữa bảng cũ và bảng mới, rồi thay bảng cũ bằng bảng mới.
  4. Nếu tổng chênh không quá ngưỡng thì trả kết quả cùng số vòng. Hết K vòng mà chưa dừng thì trả kết quả hiện có.
- *Vì sao giải được:* chênh bằng 0 thì điểm mới bằng điểm cũ, tức là đã tới điểm cố định (lec03-s02-08). Trên bốn trang, các cột điểm tiến dần về hai đường nét đứt 1/3 và 2/9.
- *Khác các cách trước:* khác lec03-s01-09 ở chỗ lặp nhiều vòng. Khác giải hệ ở chỗ mỗi vòng chỉ tốn $2n+m$.
- **Không rút ra được từ trang chiếu:**
  - **$r^*=(1/3,2/9,2/9,2/9)$ từ đâu ra** (lec03-s02-04, lec03-s02-06). Hai đường nét đứt xuất hiện từ lec03-s02-04. Lượt bấm 11 của lec03-s02-06 nêu giá trị nhưng không tính ra, cũng không kiểm lại rằng $M_0r^*=r^*$.
  - **Vì sao $M_0e=-\tfrac12e$** (lec03-s02-06). Trang chỉ khẳng định. Em thử với $e=(1,-1,0,0)$: hàng B của $M_0e$ ra 1/3, khác $-\tfrac12e_B=1/2$, vậy đẳng thức không đúng với mọi $e$. Nó chỉ đúng khi B = C = D, mà điều đó là Bài tập 03.1 (lec03-s02-12). Trang lec03-s02-06 không nhắc tới bài tập này.
  - **$r^t_i$ có nghĩa gì với người lướt** (lec03-s02-04). Chỉ có nhãn xám "tỷ lệ thời gian". Hai cạnh ghi 1/12, cạnh thứ ba ghi "1/4 × 1/3"; em đoán đó là "xác suất ở A × xác suất chọn cạnh", nhưng trang không nói.
  - **Tên "lũy thừa"** từ đâu ra. Em đoán là từ $M_0^tu$.
  - Δ ở hàng "vòng 1" của lec03-s02-06 chính là $\Delta_0$ trong ký hiệu của lec03-s02-08. Em phải tự khớp hai cách đánh số.

**c) Giải hệ / khử Gauss (lec03-s02-04, lec03-s02-09):** **không rút ra được từ trang chiếu.** Trang không nói hệ nào, bao nhiêu phương trình, vì sao tốn $n^3$.

**d) Biến thể ghi đè $r$ (lec03-s02-07):** **không rút ra được từ trang chiếu.** Trang ghi "Ghi đè theo đích D, C, B, A: tổng 83/96". Nhưng MỘT-VÒNG duyệt theo *nguồn* j, nên em không biết "theo đích" nghĩa là gì. Chỉ khi tự đổi sang cách tính theo đích và đọc giá trị vừa ghi (D = 5/24, C = 3/16, B = 3/16, A = 9/32) em mới ra 83/96. Cách tính này không có trên trang.

**e) Ba đồ thị làm phép lặp hỏng (lec03-s02-10, lec03-s02-11)**
- *Kể lại được:*
  - C cụt: phần điểm ở C không đi đâu, tổng giảm 1 → 3/4 → 13/24 → 19/48.
  - Bẫy C: điểm của C tăng dần về 1.
  - Đường ba trang: điểm của B nhảy 1/3 ↔ 2/3.
  - Ba khung "có nút cụt / không liên thông mạnh / ƯCLN chu trình 2" khớp với ba ý của Kết luận nên em ghép được từng đồ thị với điều kiện nó vi phạm. Đây là chỗ cải thiện rõ so với bản trước.
- **Không rút ra được từ trang chiếu:**
  - **"Sai" ở bẫy C nghĩa là gì** (lec03-s02-11). Véc-tơ (0, 0, 1, 0) thỏa $M_0r=r$, nên phép lặp đã tới đúng một điểm cố định. Vậy sai ở toán hay sai ở ý nghĩa xếp hạng?
  - **Vì sao ba điều kiện là đủ**, và đây là định lý hay thừa nhận (lec03-s02-11).
  - "ƯCLN độ dài chu trình" chưa được định nghĩa.
  - Vì sao đồ thị bốn trang thỏa ƯCLN = 1. Em phải tự tìm chu trình dài 2 và dài 3.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $(M_0)_{ij}=1/d_j$ nếu $j\to i$ (lec03-s02-01) | Ô hàng i, cột j là phần điểm của j gửi sang i: j có $d_j$ liên kết ra, mỗi liên kết mang $1/d_j$. | Đủ. |
| $(M_0r)_i=\sum_{j\to i}r_j/d_j$ (lec03-s02-02 a) | Điểm mới của i là tổng các phần mà mọi trang trỏ tới i gửi sang. | Đủ. |
| (b) cột tổng 1 hoặc 0; chứng minh (c) (lec03-s02-02) | Đổi thứ tự cộng: cộng theo trang gửi thay vì trang nhận. Mỗi trang gửi phát hết điểm của mình nên tổng giữ nguyên. | Đọc được ký hiệu. Câu "đổi thứ tự cộng" không có trên trang. Dòng chứng minh sát chân trang. |
| $r^{t+1}=M_0r^t$, $r^0=u=(\tfrac1n,\dots)$, $r^t=M_0^tu$ (lec03-s02-04) | Vòng sau là một vòng chia điểm áp lên vòng trước. Áp t lần là nhân lũy thừa t. | $u$ nay đã định nghĩa ✓. Nghĩa xác suất của $r^t_i$: **không rút ra được** (lec03-s02-04). |
| $r^*=M_0r^*$ (lec03-s02-04) | Điểm mỗi trang bằng đúng phần nó nhận. | Giá trị cụ thể và phép kiểm: **không rút ra được** (lec03-s02-04, lec03-s02-06). |
| $\Delta=\sum_i\lvert r'_i-r_i\rvert$, dừng khi $\Delta\le\tau$ (lec03-s02-05) | Cộng mức đổi của mọi trang; đổi đủ ít thì dừng. | Đủ. Lec03-s02-08 nay nói thẳng rằng Δ nhỏ chưa bảo đảm gần $r^*$ ✓. |
| $e=r^t-r^*$, $M_0e=-\tfrac12e$ (lec03-s02-06) | Lệch đổi dấu và còn một nửa mỗi vòng, nên Δ chia đôi. | Lý do: **không rút ra được** (lec03-s02-06). |
| Vòng 9: $\Delta=2^{-10}$, $r_A=\tfrac13+\tfrac1{6144}$ (lec03-s02-06) | Δ = 1/4, 1/8, 1/16, …, nên vòng 9 ra $2^{-10}\approx0{,}00098\le10^{-3}$. Lệch của A: −1/12 nhân $(-\tfrac12)^9$ ra 1/6144. | Tự suy được từ biểu đồ lệch ✓. Rõ hơn số 683/2048 ở bản trước. |
| Bất biến $r'_i=\sum_{(j\to i)\in E'}r_j/d_j$ (lec03-s02-08) | Duyệt tới đâu, mỗi trang đã nhận đủ phần từ các cạnh đã duyệt. Hết cạnh thì được $M_0r$. | Đủ. |
| $\Delta_t=0\Rightarrow M_0r^t=r^t$ (lec03-s02-08) | Đổi bằng 0 thì đã ở điểm cố định. | Đủ. |
| "đặt 0 n, cộng m, đo Δ n" ⇒ $2n+m$; 144; $1{,}2\cdot10^{10}$; $16n$ (lec03-s02-09) | Mỗi vòng: n phép đặt 0, m phép cộng trên cạnh, n phép đo Δ. Bốn trang: 9 × 16 = 144. Một tỷ trang: $2\cdot10^9+10^{10}$. $16n$ là hai véc-tơ 8 byte. | Nay kể được ✓. Dòng "trung bình: số vòng theo Δ" chưa cho con số: **không rút ra được** (lec03-s02-09). |
| $n^3=10^{27}$ (lec03-s02-09) | Khử Gauss một tỷ ẩn. | Hệ nào: **không rút ra được**. |
| "Ghi đè theo đích D, C, B, A: tổng 83/96" (lec03-s02-07) | — | **Không rút ra được** (lec03-s02-07). |
| Kết luận ba điều kiện (lec03-s02-11) | Liên thông mạnh, không cụt, ƯCLN chu trình bằng 1 thì phép lặp tới $r^*$ duy nhất. | Định lý hay thừa nhận; ƯCLN là gì; nghĩa chữ "sai": **không rút ra được** (lec03-s02-11). |

**Cần sửa trước hết:**
1. Lý do của $r^*$ và của "Δ chia đôi" (lec03-s02-06).
2. Con số 83/96 (lec03-s02-07).
3. Nghĩa của chữ "sai" và địa vị của Kết luận (lec03-s02-11).
4. Hệ nào được giải bằng Gauss, và nghĩa xác suất của $r^t$ (lec03-s02-04).

---

## Đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất trong `nhan-xet-truoc.md` | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Định nghĩa $u$ | lec03-s02-04 | **Đã làm, còn sót** | Phương trình nay ghi $r^0=u=(\tfrac1n,\dots,\tfrac1n)$ ✓. Nhưng lec03-s02-02 vẫn dùng $u$ ở "Hàng A" trước khi định nghĩa. |
| Giải thích "Δ chia đôi" bằng $r_A^{\text{mới}}=(1-r_A)/2$, nối Bài tập 03.1 | lec03-s02-06 | **Một phần** | Đã thêm giá trị $r^*$ và đẳng thức $M_0e=-\tfrac12e$. Đã thay 683/2048 bằng $\tfrac13+\tfrac1{6144}$, đọc thẳng được từ biểu đồ lệch (tốt). Nhưng cả hai vẫn là khẳng định không lý do. Sinh viên thử $e$ bất kỳ sẽ thấy đẳng thức sai. Chưa nối với Bài tập 03.1. |
| Trục số $r_A$ thay biểu đồ lệch | lec03-s02-06 | Chưa | Biểu đồ cột hiện tại vẫn đọc được, nhưng lặp lại số trong bảng. |
| Hình đồ thị thu nhỏ, số dòng mã giả trên cột, chú thích "vòng s ↔ $\Delta_{s-1}$" | lec03-s02-06 | Chưa | |
| Ghi nghĩa xác suất của $r^t_i$; sửa nhãn "1/4 × 1/3"; thay "giải hệ: cỡ n³" bằng một dòng so sánh; giải thích tên "lũy thừa" | lec03-s02-04 | Chưa | Cả bốn chỗ vẫn như cũ. |
| Thêm trang "Bài toán + ví dụ điểm cố định" | sau lec03-s02-00 | Chưa | Đây là lỗ hổng lớn nhất còn lại theo NT-DSFA-14. |
| Gộp lec03-s02-01 với lec03-s02-02; bỏ lec03-s02-03 | | Chưa | Lec03-s02-02 vẫn chật, dòng chứng minh (c) chạm chân trang. "Hàng A" vẫn trùng lec03-s01-09. |
| Ghi "Δ ≤ τ không bảo đảm gần $r^*$" | lec03-s02-08 | **Đã làm** | Đúng ý, gọn. Chỉ thiếu chỗ trỏ sang lec03-s02-11 và mạch 3. |
| Kết luận: nhãn khung khớp lời; ghi "thừa nhận"; nghĩa chữ "sai" từng ô; hình ƯCLN của bốn trang | lec03-s02-11 | **Một phần** | Ba khung "có nút cụt / không liên thông mạnh / ƯCLN chu trình 2" khớp Kết luận (tốt). Chưa có "thừa nhận". Chữ "sai" vẫn mơ hồ, nhất là ở bẫy, nơi phép lặp thực ra tới đúng điểm cố định duy nhất (0, 0, 1, 0). Chưa có hình ƯCLN. |
| Viết lại 83/96, hình hai mảng, đổi vai $r$ và $r'$ | lec03-s02-07 | Chưa | Trang vẫn trống gần nửa dưới. |
| Đếm phép toán theo dòng mã giả; hàng bộ nhớ; ví dụ cho tốt nhất, xấu nhất, trung bình | lec03-s02-09 | **Một phần** | Đã có "đặt 0 n, cộng m, đo Δ n" và dòng "Bốn trang: 9 vòng, 144 phép toán" nối với lec03-s02-06 (tốt). Bộ nhớ chỉ là "16n byte" trong một câu. Trung bình vẫn chưa định lượng. Tốt nhất và xấu nhất chưa gắn với đồ thị cụ thể. |
| Dòng nối từ Bài tập 03.1 về lec03-s02-06 | lec03-s02-12 | Chưa | |

**Tóm lại:** trong 12 nhóm đề xuất, 1 nhóm đã làm đủ (lec03-s02-08), 5 nhóm làm một phần, 6 nhóm chưa làm. Phần đã sửa đều đúng hướng: định nghĩa $u$, cảnh báo về Δ, nhãn khung, phép đếm phép toán. Nhưng điểm yếu cốt lõi vẫn còn: sinh viên không tự suy ra được vì sao phép lặp tới $(1/3, 2/9, 2/9, 2/9)$.

---

## Đối chiếu trình tự NT-DSFA-14 (bản hiện tại)

| Bước chuẩn | Trang | Nhận xét |
|---|---|---|
| Bài toán | lec03-s01-10 (cuối mạch 1), lec03-s02-04 | **Lệch.** Mạch 2 không có trang Đầu vào/Đầu ra cho bài toán "tìm điểm cố định". Điều kiện $r^*=M_0r^*$ chỉ xuất hiện ở trang thứ năm, sau ma trận và sau định nghĩa nút cụt, bẫy. |
| Ví dụ của bài toán | không có | **Lệch.** Không trang nào cho một điểm cố định cụ thể rồi kiểm lại. 1/3 và 2/9 xuất hiện như hằng số (lec03-s02-04, lec03-s02-06). |
| Ứng dụng | lec03-s01-11 | ✓ Đúng quy tắc, nêu một lần ở mạch 1. |
| Tính chất có chứng minh | lec03-s02-01, lec03-s02-02 | ✓ Có chứng minh (c). Ví dụ "Hàng A" trùng lec03-s01-09 và dùng $u$ trước định nghĩa. |
| (chen ngang) định nghĩa nút cụt, bẫy | lec03-s02-03 | **Lệch.** Đứng giữa tính chất và ý tưởng, nhưng tới lec03-s02-10 mới dùng. Hình của nó lặp lại ở lec03-s02-10. |
| Ý tưởng | lec03-s02-04 | Có. Thiếu lý do phép lặp tới được điểm cố định, thiếu nghĩa của người lướt, so sánh với giải hệ chỉ bằng một nhãn xám. |
| Mã giả có hàm con được gọi | lec03-s02-05 | ✓ |
| Chạy tay ngay sau mã giả, hiện dần | lec03-s02-06 | ✓ 12 lượt bấm, số liệu đúng (đã kiểm từng ô). Thiếu hình đồ thị. Chưa gắn với số dòng mã giả. Phần cuối (lượt 11–12) khẳng định mà không giải thích. |
| Cài đặt, không có mã | lec03-s02-07 | ✓ về vị trí. Dòng 83/96 không giải mã được và mâu thuẫn với cách duyệt theo nguồn của MỘT-VÒNG. |
| Đánh giá: bất biến | lec03-s02-08 | ✓ |
| Đánh giá: thời gian, bộ nhớ, tốt nhất/trung bình/xấu nhất | lec03-s02-09 | Có đủ dòng. Trung bình không định lượng, bộ nhớ không thành mục riêng. |
| Giới hạn, làm cầu sang cải tiến | lec03-s02-10, lec03-s02-11 | Hợp lý. Nhưng Kết luận (một tính chất của bài toán) phát biểu trần, không chứng minh, không ghi "thừa nhận". |
| Cải tiến | mạch 3 | ✓ Bù nút cụt và dịch chuyển đi vòng rút gọn. |
| Bài tập cuối mạch | lec03-s02-12 | ✓ Nhưng chưa nối với chỗ cần nó (lec03-s02-06). |

**Các chỗ lệch:**
1. Thiếu bước bài toán → ví dụ.
2. Lec03-s02-03 đứng sai chỗ.
3. Lec03-s02-02 lặp ví dụ của mạch 1 và dùng $u$ trước khi định nghĩa.
4. Tính chất hội tụ (lec03-s02-11) đứng sau đánh giá mà không có địa vị rõ ràng (định lý hay thừa nhận).
5. Đánh giá trung bình (lec03-s02-09) rỗng.

---

## Góp ý theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1. Lec03-s02-06: một dòng giải thích cả $r^*$ lẫn "Δ chia đôi"

Thay lượt bấm 11 hiện tại bằng hai lượt bấm (trang thành 13 lượt bấm):

- **Bấm 11:** "B = C = D ở mọi vòng (Bài tập 03.1). Tổng bằng 1 nên mỗi trang có $(1-r_A)/3$. A nhận $r_B/2+r_C=\tfrac32\cdot\tfrac{1-r_A}{3}$, tức $r_A^{\text{mới}}=\tfrac{1-r_A}{2}$: A nhận nửa phần của ba trang kia."
  - Kiểm ngay trên bảng: 1/4 → 3/8 → 5/16 → 11/32 ✓.
- **Bấm 12:** "Đứng yên khi $r_A=(1-r_A)/2$, tức $r_A=\tfrac13$, B = C = D = 2/9. Lệch: $r_A^{\text{mới}}-\tfrac13=-\tfrac12(r_A-\tfrac13)$, tức đổi phía và còn một nửa. Vì vậy $M_0e=-\tfrac12e$ và Δ chia đôi."
  - Có thể thêm một dòng kiểm trực tiếp: $e=(a,-\tfrac a3,-\tfrac a3,-\tfrac a3)$; hàng A của $M_0e$ là $-\tfrac a6-\tfrac a3=-\tfrac a2$.
- **Bấm 13:** giữ dòng "Vòng 9: …" hiện có.

Câu "lệch × (−1/2)" này dùng lại ngay ở lec03-s03-03 ("$\bar Me=-\tfrac14e$: Δ chia 4"). Giải thích một lần ở đây thì mạch 3 cũng hiểu được.

**Hình.** Thay biểu đồ cột bên phải (đang lặp lại số trong bảng) bằng hai phần:
- **Trên:** đồ thị bốn trang thu nhỏ. B, C, D cùng một màu, chú thích "B = C = D". Hai cạnh vào A (B→A, C→A) đậm, ghi "$r_B/2$" và "$r_C$".
- **Dưới:** trục số dọc của $r_A$ từ 0,2 tới 0,4, vạch nét đứt ở 1/3. Bốn điểm 1/4, 3/8, 5/16, 11/32 nối bằng mũi tên zíc-zắc qua vạch. Khoảng cách tới vạch ghi 1/12, 1/24, 1/48, 1/96, kèm nhãn "mỗi vòng: đổi phía, còn nửa".
- Mỗi điểm hiện cùng lượt bấm với hàng tương ứng trong bảng.

**Bảng.**
- Ghi số dòng mã giả lên đầu cột: "gửi = MỘT-VÒNG dòng 3", "Δ = dòng 4".
- Chú thích nhỏ: "Δ ở vòng s là $\Delta_{s-1}$ của lec03-s02-08".

### Ưu tiên 2. Bài toán và ví dụ điểm cố định (trang mới, bù bằng cách bỏ lec03-s02-03)

**Trang mới "Bài toán: điểm mà một vòng giữ nguyên"**, đặt ngay sau lec03-s02-00.

- **Chữ trên trang:** "Đầu vào: G, n trang. Đầu ra: phân phối r với $r_i=\sum_{j\to i}r_j/d_j$ mọi i (lec03-s01-10)."
- **Hình:** đồ thị bốn trang, mỗi nút ghi điểm: A = 1/3; B, C, D = 2/9. Mỗi cạnh ghi phần nó mang: mọi cạnh 1/9, riêng C→A mang 2/9 và vẽ đậm.
- **Bấm 1–4, kiểm tại đích:**
  - A nhận 1/9 (từ B) + 2/9 (từ C) = 1/3.
  - B nhận 1/9 (A) + 1/9 (D) = 2/9.
  - C nhận 1/9 (A) + 1/9 (D) = 2/9.
  - D nhận 1/9 (A) + 1/9 (B) = 2/9.
- **Bấm 5:** "$u$ không phải điểm cố định: A nhận 3/8 ≠ 1/4."
- **Bấm 6:** "Giải hệ n phương trình cộng điều kiện tổng bằng 1 bằng khử Gauss: $n^3=10^{27}$ khi $n=10^9$. Cần cách khác."
- Khi đó nhãn "giải hệ: cỡ n³" ở lec03-s02-04 bỏ được, và dòng Gauss ở lec03-s02-09 có chỗ để trỏ về.

**Bỏ lec03-s02-03:**
- Đưa "nút cụt: $d_j=0$, tập $\mathcal D$" vào mệnh đề (b) của lec03-s02-02. Lec03-s02-08 cần ký hiệu $\mathcal D$.
- Đưa định nghĩa bẫy vào chú thích dưới ô thứ hai của lec03-s02-10: "bẫy: tập T = {C} có liên kết ra, chỉ trỏ vào T". Hình ở lec03-s02-10 đã vẽ đúng hai biến thể này.

**Lec03-s02-02:** bỏ "Hàng A" (trùng lec03-s01-09, dùng $u$ trước định nghĩa). Thay bằng ví dụ cho (c): "$M_0u=(\tfrac38,\tfrac5{24},\tfrac5{24},\tfrac5{24})$, tổng 1". Phần chứng minh sẽ không còn chạm chân trang.

### Ưu tiên 3. Lec03-s02-11: nói rõ "sai" là sai gì, và địa vị của Kết luận

- **Viết lại Kết luận:** "*Thừa nhận* (lý thuyết xích Markov): từ mọi $r^0$, phép lặp tới đúng một phân phối $r^*$ **nếu** liên thông mạnh, không nút cụt, và ƯCLN độ dài các chu trình bằng 1."
- **Một dòng nhỏ về ƯCLN:** "bốn trang: A→B→A dài 2, A→D→B→A dài 3, nên ƯCLN = 1. Đường ba trang: mọi chu trình dài chẵn." Dòng này cũng giải thích trước cho lec03-s07-03 ("có khuyên: phép lặp hội tụ").
- **Thay "dừng nhưng sai" ở từng ô:**
  - C cụt: "r → 0: không còn là phân phối".
  - Bẫy C: "tới đúng $r^*=(0,0,1,0)$: đúng toán, vô nghĩa để xếp hạng (A, B, D bằng 0)". Bản hiện tại khiến sinh viên tưởng phép lặp không tới điểm cố định.
  - Đường ba trang: giữ "lệch × (−1)", thêm "so với × (−½) ở bốn trang".

### Ưu tiên 4. Lec03-s02-07: dùng nửa trang đang trống

Thay dòng 83/96 bằng chuỗi lượt bấm:

> "Ghi đè = tính theo đích và đọc giá trị vừa ghi:
> D = 1/12 + 1/8 = 5/24 → C = 1/12 + (5/24)/2 = 3/16 → B = 1/12 + (5/24)/2 = 3/16 → A = (3/16)/2 + 3/16 = 9/32.
> Tổng 83/96 ≠ 1: mất tính chất (c)."

- **Hình:** một mảng $r$ bốn ô, ô vừa ghi tô đậm. Mũi tên đọc từ ô đã bị ghi tô đỏ, ví dụ C đọc D mới. Bên cạnh là cặp mảng $r$, $r'$ ghi "đọc ở đây, ghi ở kia".
- **Sửa dòng "véc-tơ mới":** "hai mảng $r$, $r'$ đổi vai sau mỗi vòng, dòng 5 không chép: $16n$ byte".
- **Thêm dòng:** "MỘT-VÒNG duyệt theo nguồn: đọc $r_j$ một lần, đẩy tới mọi đích".

### Ưu tiên 5. Lec03-s02-04 và lec03-s02-09

**Lec03-s02-04:**
- Đưa vào thân trang: "$r^t_i$: xác suất người lướt ở i sau t bước; $r^*$: tỷ lệ thời gian về lâu dài."
- Ba cạnh của A đều ghi "1/4 · 1/3 = 1/12", chú thích "ở A × chọn cạnh".
- Thêm dòng "$r^t=M_0^tu$: nhân lũy thừa của $M_0$, nên gọi là phép lặp *lũy thừa*."

**Lec03-s02-09:**
- **Trung bình:** "số vòng ≈ $\log(\Delta_0/\tau)/\log(1/\rho)$, ρ là tỷ số Δ mỗi vòng. Bốn trang: ρ = ½, $\Delta_0=\tfrac14$, cần $2^{-(t+2)}\le10^{-3}$, tức t = 8, nên 9 vòng."
- **Tốt nhất:** "chu trình A→B→C→A: $M_0u=u$, 1 vòng."
- **Xấu nhất:** "đường ba trang: Δ = 2/3 mãi, hết K vòng."
- **Hàng bộ nhớ riêng:** "$r$, $r'$: $16n$ byte, cộng phần lưu đồ thị."

### Ưu tiên 6. Nối trang

- **Lec03-s02-08:** thêm "(ví dụ: lec03-s02-11; mạch 3 cho cận sai số theo Δ)".
- **Lec03-s02-12:** thêm "Dùng ở lec03-s02-06: B = C = D nên $r_A^{\text{mới}}=(1-r_A)/2$."

---

## Ngân sách trang (NT-DSFA-16)

Theo `cac-mach-khac.md`, các mạch giảng hiện có:

| Mạch | 1 (s01-01…s01-13) | 2 | 3 | 4 | 5 | 6 | Tổng |
|---|---|---|---|---|---|---|---|
| Số trang | 13 | 13 | 14 | 12 | 12 | 8 | **72** |

Không tính mạch 7 (bài tập trên lớp), tổng đã chạm trần. Nhận xét trước đếm 71 (mạch 1 là 12 trang); có lẽ khác nhau ở cách tính trang tựa s01-01. Dù đếm theo cách nào, đề xuất phải giữ cân bằng trang.

| Thay đổi | Số trang |
|---|---|
| Thêm trang "Bài toán + ví dụ điểm cố định" | +1 |
| Bỏ lec03-s02-03 (nút cụt vào (b) của lec03-s02-02, bẫy vào chú thích lec03-s02-10) | −1 |
| Các sửa ở lec03-s02-02, -04, -06, -07, -08, -09, -11, -12 (thay hình, dùng chỗ trống sẵn có, thêm lượt bấm) | 0 |
| **Mạch 2: 13 → 13; cả bài giữ 72** | **0** |

Trình tự mới:

s02-00 → [mới] bài toán + ví dụ → s02-01 (ma trận) → s02-02 (tính chất, có định nghĩa nút cụt) → s02-04 (ý tưởng) → s02-05 (mã giả) → s02-06 (chạy tay, có lý do hội tụ) → s02-07 (cài đặt) → s02-08 (tính đúng) → s02-09 (chi phí) → s02-10 (có định nghĩa bẫy) → s02-11 → s02-12.

Trình tự này khớp NT-DSFA-14.

---

## Chấm điểm

Lần chỉnh này sửa đúng nhiều chỗ nhỏ: định nghĩa $u$, cảnh báo về Δ, nhãn khung ở lec03-s02-11, phép đếm $2n+m$, số $\tfrac13+\tfrac1{6144}$. Nhưng mục Kể lại vẫn còn những chỗ "không rút ra được" ở phần cốt lõi: lý do của $r^*$ và của $M_0e=-\tfrac12e$, con số 83/96, nghĩa chữ "sai", hệ được giải bằng Gauss. Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa được 9. Ý 3 cũng chưa làm đủ nên "Liên kết ví dụ–toán" chưa được 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
