# Nhận xét của Claude CLI (thay Codex): mạch 2 "Xếp hạng trang: phép lặp lũy thừa", Bài 03 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `378d244`; 13 trang (lec03-s02-00, lec03-s02-01, lec03-s02-02, lec03-s02-03, lec03-s02-04, lec03-s02-05, lec03-s02-06, lec03-s02-07, lec03-s02-08, lec03-s02-09, lec03-s02-10, lec03-s02-11, lec03-s02-12).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét bản chỉnh sửa lần 3: Mạch 2, "Xếp hạng trang: phép lặp lũy thừa" (lec03-s02-00 … lec03-s02-12)

**Tóm tắt.** Lần chỉnh này sửa ít chỗ, chủ yếu thêm chữ ở lec03-s02-06, lec03-s02-07, lec03-s02-09 và lec03-s02-11. Phép kiểm "hàng A của $M_0e$" và câu "giải thẳng $r=M_0r$, $\sum r_i=1$" đi đúng hướng. Nhưng giá trị $r^*$ vẫn không có lý do. Cấu trúc trang không đổi, nên các chỗ lệch trình tự NT-DSFA-14 vẫn còn nguyên. Hàng bộ nhớ ở lec03-s02-09 đã mất ($16n$ byte không còn trên trang), tức là lùi so với bản trước.

---

## Kể lại như sinh viên

*(Em chỉ dựa vào ảnh và chữ trên 13 trang, cộng những gì đã học ở mạch 1.)*

### 1. Ý đồ của phần này

Mạch 1 dừng ở chỗ một vòng chia điểm chưa đủ: A đi 1/4 → 3/8 → 5/16. Ta cần một véc-tơ điểm mà điểm mỗi trang đem chia bằng đúng điểm nó nhận (lec03-s01-10).

Mạch này viết một vòng chia điểm thành phép nhân với ma trận liên kết $M_0$, rồi lặp vòng đó từ véc-tơ đều $u$ cho tới khi độ thay đổi Δ không quá ngưỡng τ. Trên bốn trang, phép lặp dừng ở vòng 9. Mỗi vòng tốn $2n+m$ phép toán. Giải thẳng hệ $r=M_0r$, $\sum r_i=1$ bằng khử Gauss thì tốn $n^3=10^{27}$ với một tỷ trang.

Cuối mạch có ba đồ thị làm phép lặp hỏng: C cụt, bẫy C, đường ba trang. Chúng dẫn sang mạch 3.

- Phần ý đồ em kể lại được. So với bản trước, nay em biết "giải hệ" là hệ nào (lec03-s02-09).
- **Không rút ra được từ trang chiếu (lec03-s02-04, lec03-s02-11): vì sao lặp thì tới được điểm cố định.** Lec03-s02-04 vẽ sẵn hai đường nét đứt $r^*$ nhưng không nói vì sao cột điểm tiến về đó. Lec03-s02-11 nêu ba điều kiện, nhưng không nói đó là định lý được thừa nhận hay điều sẽ được chứng minh.

### 2. Các phương pháp, thuật toán

**a) Ma trận liên kết; một vòng là nhân với $M_0$ (lec03-s02-01, lec03-s02-02)**
- *Ý tưởng:* xếp mọi phần điểm vào một bảng, cột là trang gửi, hàng là trang nhận.
- *Từng bước:* cột của trang j ghi 1 chia bậc ra của j ở mỗi trang j trỏ tới. Điểm mới của trang i là tổng dọc hàng i, mỗi ô nhân với điểm của trang gửi.
- *Vì sao giải được:* chia điểm trở thành phép nhân ma trận. Mỗi cột có tổng 1, nên tổng điểm giữ nguyên.
- *Khác mạch 1:* vẫn là công thức $z_i$ của lec03-s01-09, chỉ xếp lại thành bảng.
- *Vướng:* "Hàng A: $(M_0u)_A$" (lec03-s02-02) dùng $u$ trước khi lec03-s02-04 định nghĩa nó. Dòng này cũng lặp lại phép tính $z_A=3/8$ của lec03-s01-09.

**b) Phép lặp lũy thừa: LẶP-LŨY-THỪA gọi MỘT-VÒNG và ĐỘ-THAY-ĐỔI (lec03-s02-04 … lec03-s02-06)**
- *Ý tưởng:* bắt đầu từ điểm chia đều rồi chia điểm lặp đi lặp lại cho tới khi điểm thôi đổi.
- *Từng bước:*
  1. Cho mọi trang điểm 1/n.
  2. Mỗi vòng, lập một bảng mới toàn 0. Mỗi trang có liên kết ra lấy điểm *cũ* của mình chia đều cho các trang nó trỏ tới và cộng vào bảng mới.
  3. Cộng độ chênh của từng trang giữa bảng cũ và bảng mới, rồi thay bảng cũ bằng bảng mới.
  4. Tổng chênh không quá ngưỡng thì trả kết quả cùng số vòng. Hết K vòng thì trả kết quả đang có.
- *Vì sao giải được:* chênh bằng 0 thì điểm mới bằng điểm cũ, tức là đã tới điểm cố định (lec03-s02-08). Trên bốn trang, độ lệch của A khỏi 1/3 đổi dấu và còn một nửa mỗi vòng (−1/12, +1/24, −1/48, +1/96). Vì vậy Δ chia đôi: 1/4, 1/8, 1/16, … và vòng 9 ra $2^{-10}<10^{-3}$.
- *Khác các cách trước:* khác lec03-s01-09 ở chỗ lặp nhiều vòng. Khác giải thẳng ở chỗ mỗi vòng chỉ tốn $2n+m$.
- **Không rút ra được từ trang chiếu:**
  - **$r^*=(1/3,2/9,2/9,2/9)$ từ đâu ra** (lec03-s02-04, lec03-s02-06). Trang cho giá trị mà không tính ra, cũng không kiểm $M_0r^*=r^*$. Mạch 3 lại làm đúng việc này ở lec03-s03-03 ("$r=(a,b,b,b)$; $a=\ldots$, $a+3b=1$"), nên sinh viên thấy hai mạch không nhất quán.
  - **Hai tiền đề của phép kiểm "Hàng A của $M_0e$"** (lec03-s02-06).
    - Câu $\tfrac12e_B+e_C=\tfrac32e_B$ ngầm dùng $e_B=e_C$.
    - Câu "mà $e_A=-3e_B$" ngầm dùng B = C = D và tổng lệch bằng 0.
    - Cả hai không được nói ra. Nhãn "B = C = D", "B, D gửi bằng nhau" trên biểu đồ có gợi ý, nhưng em không tự nối nhãn đó với lý do B, C, D luôn bằng nhau (Bài tập 03.1, lec03-s02-12).
    - Phép kiểm này tiến bộ so với bản trước: em tự kiểm được ở $t=0$: $e_A=-1/12$, $e_B=1/36$.
  - **$r^t_i$ nghĩa là gì với người lướt** (lec03-s02-04).
    - Trang chỉ có câu "người lướt chọn đều liên kết ra" và nhãn xám "tỷ lệ thời gian".
    - Hình ghi "người lướt ở A" mà cạnh lại mang 1/12. Nếu người lướt *ở* A thì mỗi cạnh phải là 1/3.
    - Hai cạnh ghi "1/12", cạnh thứ ba ghi "1/4 × 1/3", nên em đoán đó là "xác suất ở A × xác suất chọn cạnh", nhưng trang không nói.
  - Δ ở hàng "vòng 1" của lec03-s02-06 là $\Delta_0$ trong ký hiệu của lec03-s02-08. Em phải tự khớp hai cách đánh số.

**c) Giải thẳng bằng khử Gauss (lec03-s02-04, lec03-s02-09)**
- Nay kể được: giải hệ $r=M_0r$ thêm $\sum r_i=1$, tốn $n^3$, tức $10^{27}$ với một tỷ trang (lec03-s02-09).
- Vướng nhỏ: nhãn "giải hệ: cỡ n³" ở lec03-s02-04 vẫn đứng trơ, không trỏ tới lec03-s02-09.

**d) Biến thể ghi đè $r$ (lec03-s02-07)**
- Nay em hiểu được đại ý nhờ cụm "tính theo đích (hàng), ghi ngay": tính điểm mới theo hàng của từng trang, ghi đè luôn vào $r$, nên trang tính sau đọc phải giá trị đã bị ghi.
- **Không rút ra được từ trang chiếu:** con số 83/96. Em chỉ ra được khi tự tính bốn bước (D = 5/24, C = 3/16, B = 3/16, A = 9/32). Trang cũng không nói "sai" nghĩa là gì: tổng khác 1, tức mất tính chất (c) của lec03-s02-02.

**e) Ba đồ thị làm phép lặp hỏng (lec03-s02-10, lec03-s02-11)**
- *Kể lại được:*
  - C cụt: phần điểm ở C không đi đâu, tổng giảm 1 → 3/4 → 13/24 → 19/48. Lời giải nay ghi "mất phần ở C" ✓.
  - Bẫy C: điểm của C tăng dần về 1.
  - Đường ba trang: điểm của B nhảy 1/3 ↔ 2/3.
  - Ba khung ghi điều kiện bị vi phạm khớp với Kết luận.
- **Không rút ra được từ trang chiếu:**
  - **Chữ "sai" ở bẫy C.** Véc-tơ (0, 0, 1, 0) thỏa $M_0r=r$ và là phân phối, nên phép lặp tới đúng điểm cố định duy nhất. Đồ thị bẫy không liên thông mạnh mà phép lặp vẫn hội tụ. Vì vậy khung "không liên thông mạnh" dưới chữ "dừng nhưng sai" làm em tưởng điều kiện liên thông là điều kiện cần.
  - Kết luận là định lý hay thừa nhận; "ƯCLN độ dài chu trình" là gì; vì sao bốn trang thỏa ƯCLN = 1.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $(M_0)_{ij}=1/d_j$ nếu $j\to i$ (lec03-s02-01) | Ô hàng i, cột j là phần điểm j gửi sang i: j có $d_j$ liên kết ra, mỗi liên kết mang $1/d_j$ điểm của j. | Đủ. |
| $(M_0r)_i=\sum_{j\to i}r_j/d_j$ (lec03-s02-02 a) | Điểm mới của i là tổng các phần mà những trang trỏ tới i gửi sang. | Đủ. |
| (b), chứng minh (c) (lec03-s02-02) | Cộng theo trang gửi thay vì trang nhận. Mỗi trang gửi phát hết điểm (cột tổng 1), nên tổng giữ nguyên. | Câu "đổi thứ tự cộng" không có trên trang. Ví dụ đi kèm dùng $u$ chưa định nghĩa. |
| $r^{t+1}=M_0r^t$, $r^0=u$, $r^t=M_0^tu$ (lec03-s02-04) | Vòng sau là một lần chia điểm áp lên vòng trước. Làm t lần thì là nhân lũy thừa t của $M_0$ (từ đó có tên "lũy thừa"). | Nghĩa xác suất của $r^t_i$: **không rút ra được** (lec03-s02-04). |
| $r^*=M_0r^*$ (lec03-s02-04) | Điểm mỗi trang bằng đúng phần nó nhận. | Giá trị (1/3, 2/9, 2/9, 2/9) và phép kiểm: **không rút ra được** (lec03-s02-04, lec03-s02-06). |
| $\Delta=\sum_i\lvert r'_i-r_i\rvert$, dừng khi $\Delta\le\tau$ (lec03-s02-05) | Cộng mức đổi của mọi trang; đổi đủ ít thì dừng. | Đủ. |
| $e=r^t-r^*$, $M_0e=-\tfrac12e$; "Hàng A: $\tfrac12e_B+e_C=\tfrac32e_B$, mà $e_A=-3e_B$" (lec03-s02-06) | Lệch đổi phía và còn một nửa mỗi vòng, nên Δ chia đôi. Hàng A: A nhận nửa lệch của B cộng cả lệch của C, được 3/2 lệch của B, đúng bằng −1/2 lệch của A. | Hai tiền đề $e_B=e_C=e_D$, $\sum e_i=0$: **không rút ra được** (lec03-s02-06). |
| Vòng 9: $\Delta=2^{-10}<10^{-3}$ (lec03-s02-06) | Δ vòng 1 là 1/4, chia đôi mỗi vòng: vòng s là $2^{-(s+1)}$; vòng 8 còn $2^{-9}>10^{-3}$. | Đủ. |
| Bất biến $r'_i=\sum_{(j\to i)\in E'}r_j/d_j$ (lec03-s02-08) | Duyệt tới đâu thì mỗi trang đã nhận đủ phần từ các cạnh đã duyệt. Hết cạnh thì được $M_0r$. | Đủ. |
| $\Delta_t=0\Rightarrow M_0r^t=r^t$; "$\Delta_t\le\tau$ chưa bảo đảm gần $r^*$" (lec03-s02-08) | Đổi bằng 0 thì đã ở điểm cố định. Đổi ít chưa chắc đã gần. | Thiếu ví dụ: C cụt ở lec03-s02-11 chính là ví dụ, nhưng hai trang không trỏ tới nhau. |
| $2n+m$; 144; $1{,}2\cdot10^{10}$; $n^3=10^{27}$ (lec03-s02-09) | Mỗi vòng: n phép đặt 0, m phép cộng theo cạnh, n phép đo Δ. Bốn trang: 9 × 16 = 144. | "Trung bình: số vòng theo Δ" là bao nhiêu: **không rút ra được**. Bộ nhớ: **không có trên trang** (lec03-s02-09). |
| "Ghi đè … D, C, B, A cho tổng 83/96" (lec03-s02-07) | Tính theo hàng, ghi ngay, nên trang sau đọc giá trị mới. | Bốn bước tính và nghĩa chữ "sai": **không rút ra được** (lec03-s02-07). |
| Kết luận ba điều kiện (lec03-s02-11) | Liên thông mạnh, không nút cụt, ƯCLN chu trình bằng 1 thì phép lặp tới $r^*$ duy nhất. | Địa vị (định lý/thừa nhận), định nghĩa ƯCLN, nghĩa chữ "sai" ở bẫy: **không rút ra được** (lec03-s02-11). |

**Cần sửa trước hết:**
1. Nguồn gốc của $r^*$ và hai tiền đề của "Hàng A của $M_0e$" (lec03-s02-06).
2. Nghĩa xác suất của $r^t_i$ và nhãn cạnh 1/12 (lec03-s02-04).
3. Chữ "sai" ở bẫy C và địa vị của Kết luận (lec03-s02-11).
4. Bốn bước ra 83/96 (lec03-s02-07).
5. Hàng bộ nhớ đã mất và hàng trung bình còn rỗng (lec03-s02-09).

---

## Đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất trong `nhan-xet-truoc.md` | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Giải thích $r^*$ và "Δ chia đôi" bằng $r_A^{\text{mới}}=(1-r_A)/2$, nối Bài tập 03.1 | lec03-s02-06 | **Một phần** | Đã thêm phép kiểm hàng A của $M_0e$ (đúng, gọn). Nhưng $e_B=e_C$ và $e_A=-3e_B$ không có lý do. $r^*$ vẫn chỉ được khẳng định. Chưa nhắc Bài tập 03.1. Cũng đã bỏ số $\tfrac13+\tfrac1{6144}$; không thiệt gì. |
| Trục số $r_A$ zíc-zắc thay biểu đồ cột | lec03-s02-06 | Chưa | Biểu đồ cột vẫn lặp số của bảng và của lec03-s02-04. Có thêm nhãn "B = C = D", "B, D gửi bằng nhau" nhưng nhãn sau khó hiểu. |
| Số dòng mã giả trên cột bảng; chú thích "vòng s ↔ $\Delta_{s-1}$" | lec03-s02-06 | Chưa | |
| Trang mới "Bài toán + ví dụ điểm cố định"; bỏ lec03-s02-03 | | Chưa | Đây vẫn là lỗ hổng trình tự lớn nhất. |
| Bỏ "Hàng A" ở lec03-s02-02, thay bằng ví dụ cho (c) | lec03-s02-02 | Chưa | Vẫn dùng $u$ trước định nghĩa. Tiêu đề trang còn chạm mũi tên điều hướng phía trên, công thức chứng minh chạm chân trang. |
| Nghĩa xác suất của $r^t_i$; nhãn "1/4 · 1/3 = 1/12" thống nhất; tên "lũy thừa" | lec03-s02-04 | Chưa | Cả ba vẫn như cũ. |
| Nói rõ hệ được giải bằng Gauss | lec03-s02-09 | **Đã làm** | "Giải thẳng $r=M_0r$, $\sum_ir_i=1$" ✓. Nhãn ở lec03-s02-04 chưa trỏ về đây. |
| Bộ nhớ thành hàng riêng; trung bình định lượng; tốt nhất/xấu nhất gắn đồ thị cụ thể | lec03-s02-09 | **Chưa, và lùi** | Câu "$16n$ byte" của bản trước nay không còn. Trung bình vẫn chỉ ghi "số vòng theo Δ". |
| "Thừa nhận"; nghĩa chữ "sai" từng ô; dòng ƯCLN của bốn trang | lec03-s02-11 | **Rất ít** | Chỉ thêm "mất phần ở C" vào lời giải. Kết luận và các nhãn "dừng nhưng sai" giữ nguyên. |
| Viết lại 83/96 thành chuỗi lượt bấm, hình hai mảng | lec03-s02-07 | **Rất ít** | Thêm "(hàng), ghi ngay": đỡ mâu thuẫn với MỘT-VÒNG duyệt theo nguồn. Trang vẫn trống gần nửa trên và nửa dưới. |
| Nối lec03-s02-08 → lec03-s02-11; lec03-s02-12 → lec03-s02-06 | | Chưa | |

**Tóm lại:** trong 11 nhóm đề xuất, 1 nhóm đã làm đủ, 3 nhóm làm một phần hoặc rất ít, 6 nhóm chưa làm, 1 nhóm lùi (bộ nhớ).

---

## Đối chiếu trình tự NT-DSFA-14

| Bước chuẩn | Trang | Nhận xét |
|---|---|---|
| Bài toán | lec03-s01-10, lec03-s02-04 | **Lệch.** Mạch 2 không có trang Đầu vào/Đầu ra cho "tìm điểm cố định". $r^*=M_0r^*$ chỉ xuất hiện ở trang nội dung thứ tư. |
| Ví dụ của bài toán | không có | **Lệch.** Không trang nào kiểm một điểm cố định cụ thể. 1/3 và 2/9 hiện ra như hằng số (lec03-s02-04, lec03-s02-06). |
| Ứng dụng | lec03-s01-11 | ✓ Nêu một lần ở mạch 1; mạch 2 không lặp lại. |
| Tính chất có chứng minh | lec03-s02-01, lec03-s02-02 | ✓ Có chứng minh (c). Ví dụ "Hàng A" lặp lec03-s01-09 và dùng $u$ trước định nghĩa. |
| (chen ngang) nút cụt, bẫy | lec03-s02-03 | **Lệch.** Đứng giữa tính chất và ý tưởng; bẫy tới lec03-s02-10 mới dùng, và hình lặp lại ở lec03-s02-10. |
| Ý tưởng | lec03-s02-04 | Có. Thiếu nghĩa xác suất; biểu đồ cột trùng với lec03-s02-06. |
| Mã giả, hàm con có tên, được gọi | lec03-s02-05 | ✓ |
| Chạy tay ngay sau, hiện dần | lec03-s02-06 | ✓ 12 lượt bấm. Đã kiểm lại mọi ô: đúng (vòng 3: 11/32, 7/32, Δ = 1/16). Thiếu đồ thị thu nhỏ. Lý do hội tụ còn hở. |
| Cài đặt, không có mã | lec03-s02-07 | ✓ về vị trí. Dòng 83/96 không kèm phép tính. |
| Đánh giá: bất biến | lec03-s02-08 | ✓ |
| Đánh giá: thời gian, bộ nhớ, tốt nhất/trung bình/xấu nhất | lec03-s02-09 | **Lệch.** Thiếu bộ nhớ. Trung bình không định lượng. Tốt nhất và xấu nhất không có đồ thị cụ thể. |
| Giới hạn, cầu sang cải tiến | lec03-s02-10, lec03-s02-11 | Hợp lý. Nhưng Kết luận là tính chất của bài toán, lại đặt cuối mạch và không ghi địa vị. |
| Cải tiến | mạch 3 | ✓ (bù nút cụt, dịch chuyển). |
| Bài tập cuối mạch | lec03-s02-12 | ✓ Nhưng chưa nối với chỗ dùng nó (lec03-s02-06). |

**Mọi chỗ lệch:**
1. Thiếu bước bài toán → ví dụ ở đầu mạch.
2. Lec03-s02-03 đứng sai chỗ.
3. Lec03-s02-02 lặp ví dụ của mạch 1 và dùng $u$ trước khi định nghĩa.
4. Đánh giá thiếu bộ nhớ, trung bình rỗng.
5. Tính chất hội tụ (lec03-s02-11) không có địa vị rõ.

---

## Góp ý theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1. lec03-s02-06: tính $r^*$ ngay trên bảng, nói rõ tiền đề

Dùng đúng khuôn mà mạch 3 đã dùng ở lec03-s03-03 để hai mạch nhất quán. Thay khối chữ bên phải và dòng $r^*$ bằng ba lượt bấm:

- **Bấm 11:** "B, C, D cùng nhận $r_A/3+$ (nửa điểm của D hoặc của B); B = D nên B = C = D mọi vòng (Bài tập 03.1): $r=(a,b,b,b)$."
- **Bấm 12:** "A nhận $\tfrac b2+b=\tfrac32b$. Đứng yên: $a=\tfrac32b$, $a+3b=1$ ⇒ $r^*=(\tfrac13,\tfrac29,\tfrac29,\tfrac29)$." Kiểm tại đích: A nhận 1/9 + 2/9 = 1/3 ✓.
- **Bấm 13:** "Lệch $e=(e_A,e_B,e_B,e_B)$, tổng 0 nên $e_A=-3e_B$; hàng A: $\tfrac32e_B=-\tfrac12e_A$. Vậy $M_0e=-\tfrac12e$: đổi phía, còn nửa, Δ chia đôi." Giữ dòng "Vòng 9" làm bấm 14.

**Hình.** Thay biểu đồ cột (lặp số của bảng) bằng một trục số dọc cho $r_A$ từ 0,2 tới 0,4:
- vạch nét đứt ở 1/3;
- bốn chấm 1/4, 3/8, 5/16, 11/32 nối bằng mũi tên zíc-zắc qua vạch, mỗi chấm hiện cùng hàng tương ứng của bảng;
- khoảng cách tới vạch ghi 1/12, 1/24, 1/48, 1/96;
- nhãn "mỗi vòng: đổi phía, còn nửa".

Hình này chiếm ít chỗ hơn, nên khối chữ ba lượt bấm ở trên có chỗ đặt.

**Bảng.** Ghi "MỘT-VÒNG dòng 3" trên cột gửi, "dòng 4" trên cột Δ, kèm chú thích nhỏ "Δ ở vòng s là $\Delta_{s-1}$ (lec03-s02-08)". Nới cột $r_A$ để "1/8 + 1/4 = 3/8" nằm trên một dòng.

### Ưu tiên 2. Bài toán và ví dụ điểm cố định (trang mới, bù bằng cách bỏ lec03-s02-03)

**Trang mới "Bài toán: điểm mà một vòng giữ nguyên"**, đặt sau lec03-s02-01. Lý do: bài toán viết theo $M_0$ cần định nghĩa ở lec03-s02-01 trước.

- **Chữ:** "Đầu vào: G, n trang. Đầu ra: phân phối $r^*$ với $r^*=M_0r^*$ (lec03-s01-10)."
- **Hình:** đồ thị bốn trang. Mỗi nút ghi điểm: A = 1/3; B, C, D = 2/9. Mỗi cạnh ghi phần mang: cạnh từ A, B, D mang 1/9; riêng C → A mang 2/9, vẽ đậm.
- **Bấm 1–2, kiểm tại đích:**
  - A nhận 1/9 + 2/9 = 1/3.
  - B, C, D mỗi trang nhận 1/9 + 1/9 = 2/9.
- **Bấm 3:** "$u$ không cố định: A nhận 3/8 ≠ 1/4 (lec03-s01-09)."
- **Bấm 4:** "Giải thẳng: khử Gauss, $n^3$ phép toán (lec03-s02-09). Cần cách khác."

**Bỏ lec03-s02-03:**
- Định nghĩa nút cụt và ký hiệu $\mathcal D$ (lec03-s02-08 cần $\mathcal D$) đưa vào mệnh đề (b) của lec03-s02-02: "… tổng 0 khi $d_j=0$ (nút cụt, tập $\mathcal D$)".
- Định nghĩa bẫy đưa thành chú thích dưới ô thứ hai của lec03-s02-10: "bẫy: T = {C} có liên kết ra, chỉ trỏ vào T". Hình đó đã vẽ đúng biến thể này.

**lec03-s02-02:** thay "Hàng A" bằng ví dụ cho (c): "$u=(\tfrac14,\ldots,\tfrac14)$; $M_0u=(\tfrac38,\tfrac5{24},\tfrac5{24},\tfrac5{24})$, tổng 1". Đẩy tiêu đề xuống để khỏi chạm mũi tên điều hướng, và dòng chứng minh không còn chạm chân trang.

### Ưu tiên 3. lec03-s02-04: nghĩa xác suất

- Thêm một dòng vào thân trang: "$r^t_i$: xác suất người lướt ở i sau t bước; $r^*_i$: tỷ lệ thời gian về lâu dài."
- Đổi nhãn "người lướt ở A" thành "A giữ 1/4 xác suất". Ba cạnh ra của A cùng ghi "1/4 · 1/3 = 1/12", chú thích "ở A × chọn cạnh".
- Thay nhãn "giải hệ: cỡ n³" bằng "giải thẳng: lec03-s02-09", hoặc bỏ nếu đã có trang bài toán mới.
- Khi lec03-s02-06 đã có trục số $r_A$ thì biểu đồ cột ở đây giữ được, vì không còn trùng hình.

### Ưu tiên 4. lec03-s02-11: "sai" là sai gì, Kết luận có địa vị gì

- **Viết lại Kết luận:** "*Thừa nhận* (xích Markov): **nếu** liên thông mạnh, không nút cụt, ƯCLN độ dài các chu trình bằng 1 thì từ mọi $r^0$ phép lặp tới đúng một phân phối $r^*$. Đây là điều kiện đủ, không phải điều kiện cần."
- **Thêm dòng nhỏ:** "Bốn trang: A→B→A dài 2, A→D→B→A dài 3, nên ƯCLN = 1. Đường ba trang: mọi chu trình dài chẵn." Dòng này cũng giải thích trước cho lec03-s07-03 ("khuyên ở a: hội tụ").
- **Thay nhãn xám từng ô:**
  - C cụt: "r → 0: không còn là phân phối".
  - Bẫy C: "tới đúng $r^*=(0,0,1,0)$: đúng toán, vô nghĩa để xếp hạng".
  - Đường: "lệch × (−1), so với × (−½) ở bốn trang".

### Ưu tiên 5. lec03-s02-07: dùng nửa trang trống

Thay dòng 83/96 bằng bốn lượt bấm. Mỗi lượt một ô của mảng $r$ duy nhất được tô đậm khi vừa ghi; mũi tên đọc từ ô đã bị ghi tô đỏ:

1. D = 1/12 + 1/8 = 5/24.
2. C = 1/12 + (5/24)/2 = 3/16 (đọc D đã ghi).
3. B = 3/16.
4. A = (3/16)/2 + 3/16 = 9/32. "Tổng 83/96 ≠ 1: mất (c)."

Bên cạnh vẽ cặp mảng $r$, $r'$ ghi "đọc ở đây, ghi ở kia". Sửa hàng "véc-tơ mới" thành "hai mảng $r$, $r'$ đổi vai mỗi vòng; dòng 5 không chép".

### Ưu tiên 6. lec03-s02-09: lấp đủ bước đánh giá

- **Thêm hàng bộ nhớ:** "$r$, $r'$: $16n$ byte; đồ thị $4(n+m)$. Một tỷ trang: $1{,}6\cdot10^{10}>B_{\max}$ (lec03-s01-13)."
- **Trung bình:** "Δ nhân ρ mỗi vòng ⇒ khoảng $\log(\Delta_0/\tau)/\log(1/\rho)$ vòng. Bốn trang: ρ = ½, $\Delta_0=\tfrac14$ ⇒ 9 vòng."
- **Tốt nhất:** "chu trình A→B→C→A: $M_0u=u$, 1 vòng."
- **Xấu nhất:** "đường ba trang (lec03-s02-11): Δ không giảm, hết K vòng."

### Ưu tiên 7. Nối trang

- **lec03-s02-08:** thêm "ví dụ: C cụt, lec03-s02-11; mạch 3 cho cận sai số theo Δ".
- **lec03-s02-12:** thêm "dùng ở lec03-s02-06: $r=(a,b,b,b)$".

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng đang ở trần 72 trang (mạch 1–6: 13 + 13 + 14 + 12 + 12 + 8), nên mọi thay đổi phải cân bằng.

| Thay đổi | Số trang |
|---|---|
| Thêm "Bài toán: điểm mà một vòng giữ nguyên" sau lec03-s02-01 | +1 |
| Bỏ lec03-s02-03 (nút cụt vào (b) của lec03-s02-02, bẫy vào chú thích lec03-s02-10) | −1 |
| Sửa lec03-s02-02, -04, -06, -07, -08, -09, -11, -12 (thay hình, dùng chỗ trống, thêm lượt bấm) | 0 |
| **Mạch 2: 13 → 13; cả bài giữ 72** | **0** |

Trình tự sau khi sửa: s02-00 → s02-01 (ma trận) → [mới] bài toán + ví dụ → s02-02 (tính chất, có $\mathcal D$) → s02-04 (ý tưởng) → s02-05 (mã giả) → s02-06 (chạy tay, có $r^*$ và lý do Δ chia đôi) → s02-07 → s02-08 → s02-09 (có bộ nhớ) → s02-10 (có định nghĩa bẫy) → s02-11 (thừa nhận) → s02-12. Trình tự này khớp NT-DSFA-14.

---

## Chấm điểm

Phép kiểm hàng A của $M_0e$ và câu "giải thẳng $r=M_0r$, $\sum r_i=1$" lấp được một phần chỗ hổng. Nhưng mục Kể lại vẫn còn chỗ "không rút ra được" ở phần cốt lõi: $r^*$ từ đâu ra, hai tiền đề của phép kiểm, nghĩa xác suất của $r^t$, chữ "sai" ở bẫy. Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa được 9. Ý 3 chưa làm đủ nên "Liên kết ví dụ–toán" chưa được 9. Trình tự không đổi, và hàng bộ nhớ mất làm bước đánh giá hụt thêm.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
