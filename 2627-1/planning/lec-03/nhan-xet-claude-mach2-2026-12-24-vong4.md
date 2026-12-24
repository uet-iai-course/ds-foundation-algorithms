# Nhận xét của Claude CLI (thay Codex): mạch 2 "Xếp hạng trang: phép lặp lũy thừa", Bài 03 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d2561ad` cộng thay đổi chưa commit; 13 trang (lec03-s02-00, lec03-s02-01, lec03-s02-02, lec03-s02-03, lec03-s02-04, lec03-s02-05, lec03-s02-06, lec03-s02-07, lec03-s02-08, lec03-s02-09, lec03-s02-10, lec03-s02-11, lec03-s02-12).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-24-vong3.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét bản chỉnh sửa lần 4: Mạch 2 "Xếp hạng trang: phép lặp lũy thừa" (lec03-s02-00 … lec03-s02-12)

**Tóm tắt.** Lần này sửa thực chất hơn lần trước. Các phần đã làm:

- $r^*$ nay được tính ra trên trang chạy tay (lec03-s02-06), theo đúng khuôn $(a,b,b,b)$ mà mạch 3 dùng.
- Lec03-s02-02 có ví dụ cho tính chất (c).
- Lec03-s02-04 nói rõ $r^t_i$ là xác suất và ghi nhãn "1/4 × 1/3 = 1/12".
- Lec03-s02-07 ghi đủ bốn bước ra 83/96.
- Lec03-s02-09 có lại hàng bộ nhớ, và hàng xấu nhất gắn với một đồ thị cụ thể.
- Lec03-s02-11 ghi rõ định lý là "thừa nhận" và chỉ là điều kiện "đủ".

Phần còn nguyên:

- **Cấu trúc trang chưa đổi.** Vẫn chưa có bước "bài toán + ví dụ điểm cố định", và lec03-s02-03 vẫn đứng sai chỗ.
- **Trang chạy tay mất hình.** Biểu đồ cột trùng lặp đã bỏ, nhưng không có hình nào thay vào.
- **Phép kiểm "Δ chia đôi" còn hở.** Trang chỉ làm hàng A, và chỉ khẳng định chứ không giải thích vì sao B = C = D.
- **Chưa có liên kết giữa các trang.**

---

## Kể lại như sinh viên

*(Em chỉ dựa vào ảnh và chữ trên 13 trang, cộng những gì đã học ở mạch 1.)*

### 1. Ý đồ của phần này

Mạch 1 cho thấy một vòng chia điểm chưa đủ: A đi 1/4 → 3/8 → 5/16. Mạch 1 cũng đặt ra phương trình "điểm đem chia bằng điểm nhận" (lec03-s01-10).

Mạch này làm các việc sau:

1. Viết một vòng chia điểm thành phép nhân với ma trận liên kết $M_0$.
2. Lặp phép nhân đó từ phân phối đều cho tới khi độ thay đổi Δ không quá τ. Đó là phép lặp lũy thừa.
3. Chạy tay trên bốn trang: dừng ở vòng 9.
4. So chi phí: mỗi vòng $2n+m$ phép toán; giải thẳng bằng khử Gauss tốn $n^3=10^{27}$.
5. Chỉ ra ba đồ thị làm phép lặp hỏng (C cụt, bẫy C, đường ba trang). Ba đồ thị này dẫn sang mạch 3.

- Phần ý đồ em kể lại được.
- Lý do "vì sao không giải thẳng" nằm tận lec03-s02-09. Ở lec03-s02-04 chỉ có nhãn xám "giải hệ: cỡ n³", đứng trơ, không trỏ đi đâu.

### 2. Các phương pháp, thuật toán

**a) Ma trận liên kết; một vòng là nhân với $M_0$ (lec03-s02-01, lec03-s02-02)**
- *Ý tưởng:* xếp các phần điểm vào bảng; cột là trang gửi, hàng là trang nhận.
- *Từng bước:*
  - Ô (i, j) bằng 1 chia bậc ra của j nếu j trỏ tới i.
  - Điểm mới của i là tổng theo hàng i, mỗi ô nhân với điểm của trang gửi.
- *Vì sao đúng:* mỗi cột có tổng 1, nên điểm không mất. Ví dụ (c) cho thấy ngay: 3/8 + 3·5/24 = 1.
- *Khác mạch 1:* vẫn là công thức $z_i$ của lec03-s01-09, chỉ xếp lại thành bảng.
- Kể lại đủ. Ví dụ (c) nay không còn dùng $u$ trước khi định nghĩa.

**b) Nút cụt, bẫy liên kết (lec03-s02-03)**
- Hai định nghĩa và hai hình em đọc được.
- **Không rút ra được từ trang chiếu (lec03-s02-03): vì sao trang này đứng ở đây.** Trang không nối với trang trước hay trang sau. Bẫy tới lec03-s02-10 mới dùng, và hai hình lặp lại nguyên ở lec03-s02-10.

**c) Phép lặp lũy thừa: LẶP-LŨY-THỪA gọi MỘT-VÒNG và ĐỘ-THAY-ĐỔI (lec03-s02-04 … lec03-s02-06)**
- *Ý tưởng:* người lướt bắt đầu ở một trang chọn đều rồi đi theo liên kết. Xác suất ở mỗi trang sau t bước chính là điểm sau t vòng chia điểm. Lặp tới khi điểm thôi đổi.
- *Từng bước:*
  1. Mọi trang nhận 1/n.
  2. Mỗi vòng, lập một mảng mới toàn 0. Mỗi trang có liên kết ra chia điểm *cũ* của mình đều cho các đích, rồi cộng phần đó vào mảng mới.
  3. Cộng độ chênh của từng trang giữa mảng cũ và mảng mới, rồi thay mảng cũ bằng mảng mới.
  4. Tổng chênh không quá ngưỡng thì trả kết quả cùng số vòng. Hết K vòng thì trả kết quả đang có.
- *Vì sao giải được:*
  - Chênh bằng 0 thì điểm mới bằng điểm cũ, tức là đã ở điểm cố định (lec03-s02-08).
  - Trên bốn trang, bảng cho Δ = 1/4, 1/8, 1/16, tức Δ chia đôi mỗi vòng. Vì vậy tới vòng 9 thì Δ xuống dưới $10^{-3}$.
  - Phép kiểm lệch $e$ giải thích được phần hàng A: lệch của A sau một vòng bằng −½ lệch cũ, tức đổi phía và còn một nửa.
- *Khác cách trước:* lặp nhiều vòng thay vì một vòng (khác mạch 1); mỗi vòng $2n+m$ thay vì $n^3$ (khác giải thẳng).
- **Không rút ra được từ trang chiếu:**
  - **Vì sao B = C = D ở mọi vòng và ở $r^*$ (lec03-s02-06).** Em thấy B, C, D bằng nhau trong bảng, vì cột $r_B,r_C,r_D$ chỉ có một số mỗi hàng. Nhưng trang chỉ ghi "B = C = D:", không nói vì sao. Bài tập 03.1 (lec03-s02-12) chứng minh đúng điều này, nhưng hai trang không trỏ tới nhau.
  - **Từ "hàng A" tới "Δ chia đôi" (lec03-s02-06).** Trang chỉ tính $(M_0e)_A=-\tfrac12e_A$. Hàng B (cũng như C, D) không có trên trang: $\tfrac13e_A+\tfrac12e_B=-e_B+\tfrac12e_B=-\tfrac12e_B$. Bước "lệch còn một nửa nên Δ còn một nửa" cũng không có. Em thấy Δ chia đôi qua số trong bảng, nhưng lý do mới chỉ là một nửa.
  - **"Tỷ lệ thời gian" (lec03-s02-04).** Đây là nhãn xám cạnh đường nét đứt $r^*$. Trang không nói đó là tỷ lệ số bước người lướt ở trang i về lâu dài. Hai đường 1/3 và 2/9 cũng hiện ra trước khi được tính, và hai trang sau mới tính. Trang không có dòng trỏ "tính ở lec03-s02-06".
  - Δ ở hàng "vòng 1" (lec03-s02-06) là $\Delta_0$ theo ký hiệu của lec03-s02-08. Em phải tự khớp hai cách đánh số. τ = $10^{-3}$ chỉ xuất hiện ở dòng cuối, không được nêu lúc bắt đầu chạy.

**d) Giải thẳng bằng khử Gauss (lec03-s02-09)**
- Kể được: giải hệ $r=M_0r$ cùng $\sum r_i=1$ tốn $n^3=10^{27}$.
- **Không rút ra được từ trang chiếu (lec03-s02-09): tổng chi phí của phép lặp cho một tỷ trang.** Trang cho chi phí *mỗi vòng* là $1{,}2\cdot10^{10}$, nhưng không nói web cần bao nhiêu vòng. Vì vậy em không so được tổng chi phí với $10^{27}$. Con số "web cỡ 50 vòng" có ở lec03-s01-13 nhưng không được gọi lại.

**e) Biến thể ghi đè $r$ (lec03-s02-07)**
- Kể được: tính theo hàng, ghi ngay vào $r$, thứ tự D, C, B, A. C đọc giá trị *mới* của D nên tổng ra 83/96 ≠ 1, mất tính chất (c).
- Bốn bước tính đã có trên trang ✓.
- Còn thiếu: trang không nói lỗi này làm *sai cả thứ hạng*. D được 5/24, B và C được 3/16, nên D vượt B, C, trong khi đúng ra B = C = D.

**f) Ba đồ thị làm phép lặp hỏng (lec03-s02-10, lec03-s02-11)**
- *Kể được:*
  - C cụt: tổng điểm giảm 1 → 3/4 → 13/24 → 19/48, nên kết quả không còn là phân phối.
  - Bẫy C: điểm của C tăng dần về 1, còn A, B, D về 0.
  - Đường ba trang: điểm của B nhảy 1/3 ↔ 2/3, lệch đổi dấu nhưng không nhỏ đi, chạy hết K vòng.
  - Định lý được thừa nhận và chỉ là điều kiện đủ ✓.
- **Không rút ra được từ trang chiếu (lec03-s02-11):**
  - "ƯCLN các chu trình" là ƯCLN của *cái gì*. Trang thiếu chữ "độ dài" và không có định nghĩa.
  - Vì sao đồ thị bốn trang thỏa ƯCLN = 1: có chu trình A→B→A dài 2 và A→D→B→A dài 3.
  - Bẫy C hỏng ở đâu. Phép lặp vẫn tới đúng một điểm cố định (0, 0, 1, 0). Cái hỏng là thứ hạng vô nghĩa, nhưng trang không nói ra.
  - C cụt cũng không liên thông mạnh. Thẻ dưới ô này chỉ ghi "có nút cụt", nên em tưởng mỗi đồ thị vi phạm đúng một điều kiện. Em cũng thắc mắc: liên thông mạnh với n ≥ 2 đã kéo theo không có nút cụt, vậy sao phải nêu riêng?

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $(M_0)_{ij}=1/d_j$ nếu $j\to i$ (lec03-s02-01) | Phần điểm j gửi sang i: j có $d_j$ liên kết ra, mỗi liên kết mang $1/d_j$ điểm của j. | Đủ. |
| $(M_0r)_i=\sum_{j\to i}r_j/d_j$ (lec03-s02-02a) | Điểm mới của i là tổng các phần mà những trang trỏ tới i gửi sang. | Đủ. |
| (b), chứng minh (c) (lec03-s02-02) | Cộng theo trang gửi thay vì trang nhận. Mỗi trang gửi phát hết điểm (cột tổng 1), nên tổng giữ nguyên. | Đủ (dấu (b) trên dấu bằng giúp đọc). |
| $r^{t+1}=M_0r^t$, $r^0=u$, $r^t=M_0^tu$ (lec03-s02-04) | Xác suất ở i sau t+1 bước: lấy xác suất ở mỗi trang j sau t bước nhân với xác suất j chọn cạnh j→i (ở A 1/4 × chọn cạnh 1/3). Làm t lần là nhân $M_0^t$. | Đủ. |
| $r^*=M_0r^*$ (lec03-s02-04) | Mỗi trang nhận đúng bằng điểm nó đem chia. | Nghĩa "tỷ lệ thời gian": **không rút ra được** (lec03-s02-04). |
| $\Delta=\sum_i\lvert r'_i-r_i\rvert$, dừng khi $\Delta\le\tau$ (lec03-s02-05) | Cộng mức đổi của mọi trang; đổi đủ ít thì dừng. | Đủ. |
| $r^*=(a,b,b,b)$, $a=\tfrac b2+b$, $a+3b=1$ (lec03-s02-06) | A nhận nửa điểm của B (B có hai liên kết ra) và toàn bộ điểm của C (C chỉ trỏ A). Tổng bằng 1. Ra (1/3, 2/9, 2/9, 2/9). | Lý do B = C = D: **không rút ra được** (lec03-s02-06). |
| $e=r^t-r^*$ tổng 0; $e_A=-3e_B$; $(M_0e)_A=-\tfrac12e_A$ (lec03-s02-06) | $r^t$ và $r^*$ cùng là phân phối nên lệch có tổng 0. B, C, D lệch bằng nhau nên lệch của A gấp ba và trái dấu. Qua một vòng, lệch của A đổi dấu, còn nửa. | Hàng B–D và bước suy ra Δ chia đôi: **không rút ra được** (lec03-s02-06). |
| Vòng 9: $\Delta=2^{-10}<10^{-3}$ (lec03-s02-06) | Δ vòng 1 là 1/4, chia đôi mỗi vòng, nên vòng s có $\Delta=2^{-(s+1)}$. Vòng 8 còn $2^{-9}>10^{-3}$. | Đủ (em tự suy ra vòng 8). |
| Ghi đè: D = 5/24, C = B = 3/16, A = 9/32 (lec03-s02-07) | C và B đọc D đã bị ghi; A đọc C đã bị ghi; tổng 83/96. | Đủ. |
| Bất biến $r'_i=\sum_{(j\to i)\in E'}r_j/d_j$ (lec03-s02-08) | Duyệt cạnh tới đâu thì mỗi trang đã nhận đủ phần từ các cạnh đã duyệt. Hết cạnh thì được $M_0r$. | Đủ. |
| $\Delta_t=0\Rightarrow M_0r^t=r^t$; "$\Delta_t\le\tau$ chưa bảo đảm gần $r^*$" (lec03-s02-08) | Đổi bằng 0 thì đã ở điểm cố định. Đổi ít chưa chắc đã gần. | Không có ví dụ, không trỏ tới mạch 3: **không rút ra được** vì sao "chưa bảo đảm". |
| $2n+m$; $16n$; $1{,}2\cdot10^{10}$; $n^3=10^{27}$ (lec03-s02-09) | Mỗi vòng: đặt 0 cho n ô, m phép cộng theo cạnh, n phép đo Δ. Hai mảng, mỗi số 8 byte. | Dòng 5 "r ← r′" có tốn n không (chép hay đổi vai)? "Trung bình" chỉ là một ví dụ, không phải ước lượng. Tổng số vòng × chi phí: **không rút ra được**. |
| Định lý ba điều kiện (lec03-s02-11) | Thỏa cả ba điều kiện thì phép lặp tới một $r^*$ duy nhất. Thiếu thì có thể hỏng. | ƯCLN của độ dài chu trình, và kiểm cho bốn trang: **không rút ra được**. |

**Cần sửa trước hết:**
1. Vì sao B = C = D, và nửa còn thiếu của lý do "Δ chia đôi" (lec03-s02-06).
2. Nghĩa "tỷ lệ thời gian" và nguồn của hai đường $r^*$ (lec03-s02-04).
3. ƯCLN độ dài chu trình; bẫy C hỏng ở đâu (lec03-s02-11).
4. Tổng chi phí so với Gauss; "trung bình" chưa phải ước lượng (lec03-s02-09).

---

## Đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất trong `nhan-xet-truoc.md` | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Tính $r^*$ ngay trên trang; nói rõ tiền đề của "hàng A của $M_0e$"; nối Bài tập 03.1 | lec03-s02-06 | **Phần lớn** | $r^*$ được tính theo khuôn $(a,b,b,b)$ như lec03-s03-03 ✓, nên hai mạch nay nhất quán. "Lệch có tổng 0" đã ghi ✓. Vẫn thiếu ba thứ: lý do B = C = D, liên kết tới 03.1, và bước từ hàng A tới cả véc-tơ. |
| Trục số $r_A$ zíc-zắc thay biểu đồ cột | lec03-s02-06 | **Bỏ cột, chưa thay** | Biểu đồ cột trùng lặp đã bỏ, nhưng trang chạy tay nay không còn hình nào. Bước "số liệu và hình hiện dần" của NT-DSFA-14 chỉ còn số liệu. |
| Ghi số dòng mã giả trên cột bảng; chú thích "vòng s ↔ $\Delta_{s-1}$" | lec03-s02-06 | Chưa | |
| Trang mới "Bài toán + ví dụ điểm cố định"; bỏ lec03-s02-03 | | Chưa | Vẫn là chỗ lệch trình tự lớn nhất. |
| Ví dụ cho (c) thay "Hàng A"; sửa bố cục | lec03-s02-02 | **Đã làm** ✓ | Hết dùng $u$ trước định nghĩa; tiêu đề và dòng chứng minh không còn chạm mép. "Ví dụ (c)" còn sát mũi tên trái. |
| Nghĩa xác suất của $r^t_i$; nhãn "1/4 · 1/3"; tên "lũy thừa" | lec03-s02-04 | **Đã làm phần chính** | "xác suất ở i sau t bước" ✓; "ở A: 1/4, chọn cạnh: 1/3, 1/4 × 1/3 = 1/12" ✓. Nhãn "tỷ lệ thời gian" và "giải hệ: cỡ n³" vẫn đứng trơ. |
| Bộ nhớ; trung bình định lượng; tốt nhất/xấu nhất gắn đồ thị | lec03-s02-09 | **Phần lớn** | Bộ nhớ $16n$ ✓ (hết lùi). Xấu nhất: "đường ba trang" ✓. Trung bình chỉ có "bốn trang: 9 vòng", tức một ví dụ chứ chưa phải ước lượng. Tốt nhất chưa gắn đồ thị cụ thể. |
| "Thừa nhận"; nghĩa từng ô; dòng ƯCLN của bốn trang | lec03-s02-11 | **Phần lớn** | "(thừa nhận) … đủ để" ✓. Nhãn từng ô rõ hơn: "không là phân phối", "A, B, D về 0", "lệch × (−1)", "chạy hết K" ✓. Thiếu định nghĩa ƯCLN độ dài chu trình, phép kiểm cho bốn trang, và chữ "vô nghĩa để xếp hạng". |
| 83/96 thành chuỗi bước; hình hai mảng | lec03-s02-07 | **Một phần tốt** | Đủ bốn bước, "C đọc D mới", "mất (c)" ✓. Bốn bước hiện cùng lúc, không theo lượt bấm. Chưa có hình. Chưa ghi "dòng 5 đổi vai, không chép". |
| Nối lec03-s02-08 → lec03-s02-11/mạch 3; lec03-s02-12 → lec03-s02-06 | | Chưa | |

**Tóm lại:** trong 10 nhóm, 1 nhóm làm đủ (lec03-s02-02). 5 nhóm làm phần lớn hoặc một phần tốt (lec03-s02-04, -06, -07, -09, -11). 4 nhóm chưa làm: trang bài toán, hình trang chạy tay, số dòng mã giả, liên kết trang.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước chuẩn | Trang | Nhận xét |
|---|---|---|
| Bài toán | lec03-s01-06, lec03-s01-10; lec03-s02-04 | **Lệch.** Mạch 2 không có trang Đầu vào/Đầu ra cho "tìm $r^*=M_0r^*$". Câu "Cần điểm cố định" chỉ xuất hiện ở trang nội dung thứ tư. |
| Ví dụ của bài toán | lec03-s02-06 | **Lệch.** Ví dụ điểm cố định đầu tiên chỉ có *sau* mã giả. Ở lec03-s02-04, 1/3 và 2/9 hiện ra như hằng số. |
| Ứng dụng | lec03-s01-11 | ✓ Nêu một lần ở mạch 1, mạch 2 không lặp lại. |
| Tính chất có chứng minh | lec03-s02-01, lec03-s02-02 | ✓ Có chứng minh (c) và ví dụ cho (c). |
| (chen ngang) nút cụt, bẫy | lec03-s02-03 | **Lệch.** Đứng giữa tính chất và ý tưởng. Bẫy tới lec03-s02-10 mới dùng; hình lặp lại ở lec03-s02-10. |
| Ý tưởng | lec03-s02-04 | ✓ Có nghĩa xác suất. Hai đường $r^*$ dùng trước khi tính. |
| Mã giả, hàm con có tên, được gọi | lec03-s02-05 | ✓ |
| Chạy tay ngay sau, hiện dần | lec03-s02-06 | **Lệch một phần.** 13 lượt bấm, mọi ô đúng (đã kiểm: vòng 3 ra 11/32, 7/32, Δ = 1/16). Nhưng **không có hình**. τ không nêu trước khi chạy. |
| Cài đặt, không có mã | lec03-s02-07 | ✓ Số liệu chưa hiện dần. |
| Đánh giá: bất biến | lec03-s02-08 | ✓ Khởi tạo, duy trì, kết thúc. |
| Đánh giá: thời gian, bộ nhớ, tốt/trung bình/xấu | lec03-s02-09 | ✓ Đủ hàng. Trung bình chưa phải ước lượng; tốt nhất chưa có đồ thị. |
| Giới hạn, cầu sang cải tiến | lec03-s02-10, lec03-s02-11 | Hợp lý. Định lý hội tụ là tính chất của bài toán nhưng đặt cuối mạch; chấp nhận được vì làm cầu sang mạch 3, với điều kiện lec03-s02-04 có dòng trỏ tới nó. |
| Cải tiến | mạch 3 | ✓ |
| Bài tập cuối mạch | lec03-s02-12 | ✓ Chưa nối với lec03-s02-06, nơi kết quả này được dùng. |

**Mọi chỗ lệch:**
1. Thiếu bước bài toán → ví dụ ở đầu mạch. Điểm cố định chỉ được tính sau mã giả.
2. Lec03-s02-03 đứng sai chỗ.
3. Trang chạy tay lec03-s02-06 không có hình hiện dần.
4. Định lý hội tụ (lec03-s02-11) đứng cuối mà không có dòng trỏ từ lec03-s02-04.
5. Bài tập lec03-s02-12 không nối với chỗ dùng nó.

---

## Góp ý theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1. Trang mới "Bài toán: điểm mà một vòng giữ nguyên", thay lec03-s02-03

Đặt ngay sau lec03-s02-02, vào chỗ của lec03-s02-03.

- **Chữ:** "Đầu vào: G, n trang, mọi $d_j>0$. Đầu ra: phân phối $r^*$ với $M_0r^*=r^*$ (phương trình ở lec03-s01-10, viết bằng $M_0$)."
- **Hình:** đồ thị bốn trang, viết mọi số theo đơn vị 1/9.
  - Nút: A = 3/9, B = C = D = 2/9.
  - Cạnh: mọi cạnh ghi **1/9**, vì A chia 3/9 cho 3, B và D chia 2/9 cho 2. Riêng **C→A ghi 2/9**, vẽ đậm, vì C chỉ có một liên kết ra.
  - Hình này cho thấy "mỗi trang nhận đúng bằng điểm nó đem chia" mà không cần công thức.
- **Lượt bấm:**
  1. A nhận 1/9 (từ B) + 2/9 (từ C) = 3/9 ✓.
  2. B nhận 1/9 (A) + 1/9 (D); C nhận 1/9 (A) + 1/9 (D); D nhận 1/9 (A) + 1/9 (B): đều 2/9 ✓.
  3. "Phân phối đều không cố định: A nhận 3/8 ≠ 1/4 (lec03-s02-02)."
  4. "Bốn ẩn giải tay được (lec03-s02-06). Một tỷ ẩn: khử Gauss $n^3=10^{27}$ (lec03-s02-09). Cần cách khác."
- **Bỏ lec03-s02-03:**
  - Định nghĩa nút cụt và ký hiệu $\mathcal D$ (lec03-s02-08 cần $\mathcal D$) đưa vào (b) của lec03-s02-02: "… tổng 0 khi $d_j=0$ (nút cụt, tập $\mathcal D$)".
  - Định nghĩa bẫy thành chú thích dưới ô "bẫy C" ở lec03-s02-10: "bẫy T = {C}: có liên kết ra, chỉ trỏ vào T". Hai nhãn "cột C: toàn 0" và "cột C: tổng 1" cũng đưa sang làm chú thích dưới hai ô tương ứng ở lec03-s02-10.
- **Được gì:** lấp lệch 1 và 2. Hai đường $r^*$ ở lec03-s02-04 có nguồn. Lec03-s02-06 rảnh chỗ cho hình (Ưu tiên 2). Nhãn "giải hệ: cỡ n³" ở lec03-s02-04 bỏ được.

### Ưu tiên 2. lec03-s02-06: hình zíc-zắc và lý do đủ cho "Δ chia đôi"

- **Thu gọn khối $r^*$ thành một dòng (bấm 11):** "B, C, D chung một cột ở mọi vòng (Bài tập 03.1, lec03-s02-12) ⇒ $r^*=(a,b,b,b)$. Hàng A: A nhận nửa điểm B và cả điểm C: $a=\tfrac b2+b$, $a+3b=1$ ⇒ $(\tfrac13,\tfrac29,\tfrac29,\tfrac29)$, khớp trang bài toán."
- **Lệch, nói đủ tiền đề (bấm 12):** "$e=(e_A,e_B,e_B,e_B)$, tổng 0 ⇒ $e_A=-3e_B$. Hàng A: $\tfrac12e_B+e_B=-\tfrac12e_A$. Hàng B: $\tfrac13e_A+\tfrac12e_B=-\tfrac12e_B$. Vậy $M_0e=-\tfrac12e$."
- **Bấm 13:** "Lệch đổi phía và còn nửa ⇒ $\Delta_t=\lVert e^{t+1}-e^t\rVert_1=\tfrac32\lVert e^t\rVert_1$ cũng chia đôi. Vòng 9: $\Delta=2^{-10}<\tau$." Có thể thêm: "sai số còn lại $=\Delta_t/3$". Dòng này trả lời luôn câu "Δ nhỏ có gần $r^*$ không" ở lec03-s02-08 cho trường hợp bốn trang.
- **Hình (nửa trái, chỗ khối $r^*$ cũ):** một trục số ngang cho $r_A$ từ 0,24 tới 0,38.
  - Vạch nét đứt ở 1/3, ghi "$r^*_A$".
  - Bốn chấm 1/4, 3/8, 5/16, 11/32, mỗi chấm hiện cùng lượt bấm với hàng tương ứng của bảng.
  - Mũi tên cong nối các chấm, vắt qua vạch.
  - Dưới mỗi chấm ghi khoảng cách tới vạch: −1/12, +1/24, −1/48, +1/96.
  - Nhãn "mỗi vòng: đổi phía, còn nửa".
- **Bảng:**
  - Bấm 1 ghi "τ = $10^{-3}$, K = 20".
  - Tiêu đề cột gửi ghi "MỘT-VÒNG"; cột Δ ghi "ĐỘ-THAY-ĐỔI; vòng s: $\Delta_{s-1}$".
- **Bố cục:** tiêu đề đang chạm mũi tên điều hướng phía trên; dòng cuối sát chân trang. Nên thu nhỏ hàng tiêu đề bảng một chút.

### Ưu tiên 3. lec03-s02-11: ƯCLN và "hỏng ở đâu"

- **Định lý:** "… ƯCLN **độ dài** các chu trình bằng 1 …". Thêm một dòng nhỏ:
  - "Bốn trang: A→B→A dài 2, A→D→B→A dài 3, nên ƯCLN = 1. Đường ba trang: mọi chu trình dài chẵn."
  - Dòng này cũng chuẩn bị cho lec03-s07-03 ("khuyên ở a: ƯCLN 1").
- **Nhãn dưới ô bẫy C:** thêm "tới đúng (0, 0, 1, 0), nhưng thứ hạng vô nghĩa". Không có chữ này, sinh viên thấy phép lặp vẫn hội tụ và không hiểu bẫy hỏng ở đâu.
- **Thẻ ô C cụt:** đổi thành "có nút cụt (nên cũng không liên thông mạnh)". Hoặc ghi trong định lý: "liên thông mạnh (n ≥ 2 thì không có nút cụt)", để sinh viên khỏi thắc mắc vì sao điều kiện thứ hai đứng riêng.
- **Nhãn ô đường:** "lệch × (−1)", đặt cạnh "bốn trang: × (−½), lec03-s02-06" để hai trang đối chiếu được.

### Ưu tiên 4. lec03-s02-04: nghĩa của $r^*$, gỡ nhãn trơ

- Thêm vào câu "Cần điểm cố định": "$r^*_i$: tỷ lệ số bước người lướt ở i về lâu dài. Khi nào tới được: lec03-s02-11."
- Bỏ nhãn "giải hệ: cỡ n³" (đã sang trang bài toán), hoặc đổi thành "giải thẳng: lec03-s02-09".
- Sửa chỗ chữ chồng lên hình: nhãn "5/16" và "5/24" bị đường nét đứt gạch ngang; nhãn "r⁰" đè lên chữ "A", "B, C, D" dưới trục.

### Ưu tiên 5. lec03-s02-07: hiện dần, và cho thấy thứ hạng cũng sai

- **Hiện dần:** cho bốn bước D, C, B, A hiện theo bốn lượt bấm.
- **Hình (dùng dải trống cuối trang):** hai hàng bốn ô.
  - Hàng "ghi đè": 5/24 ở D tô đậm trước. Mũi tên đỏ từ ô D tới phép tính của C và B, ghi "đọc giá trị đã ghi". Cuối cùng A = 9/32.
  - Hàng "hai mảng": $r'=(3/8, 5/24, 5/24, 5/24)$, tổng 1.
  - Chú thích: "ghi đè: tổng 83/96, và D (5/24) vượt B, C (3/16): sai cả thứ hạng".
- **Bảng lưu ý:**
  - Hàng "véc-tơ mới" sửa thành "hai mảng $r$, $r'$; dòng 5 đổi vai, không chép". Đây là lý do chi phí là $2n+m$ chứ không phải $3n+m$.
  - Hàng "kiểm tổng" thêm "hoặc ghi đè (83/96)".

### Ưu tiên 6. lec03-s02-09: trung bình thành ước lượng; so tổng chi phí

- **Trung bình:** "Δ nhân ρ mỗi vòng ⇒ khoảng $\log(\Delta_0/\tau)/\log(1/\rho)$ vòng. Bốn trang: ρ = ½, $\Delta_0=\tfrac14$, τ = $10^{-3}$: $2^t\ge250$ ⇒ t = 8, trả vòng 9."
- **Tốt nhất:** "chu trình A→B→C→A: $M_0u=u$, 1 vòng."
- **Bộ nhớ:** "$16n=1{,}6\cdot10^{10}>B_{\max}=4\cdot10^9$ (lec03-s01-12) → mạch 4–5". Dòng này nối sang hai mạch sau.
- **Dòng một tỷ trang:** "khoảng 50 vòng (lec03-s01-13) × $1{,}2\cdot10^{10}=6\cdot10^{11}$, so với khử Gauss $10^{27}$". Có dòng này, sinh viên mới thấy vì sao phép lặp thắng.

### Ưu tiên 7. Nối trang

- **lec03-s02-08:** sau "$\Delta_t\le\tau$ chưa bảo đảm gần $r^*$", thêm "cần biết tốc độ co. Bốn trang: sai số $=\Delta_t/3$ (lec03-s02-06). Tổng quát: mạch 3 (lec03-s03-12)."
- **lec03-s02-12:** thêm "dùng ở lec03-s02-06: $r^t=(\cdot,b,b,b)$ và $r^*=(a,b,b,b)$".

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng đang ở trần 72 trang (mạch 1–6: 13 + 13 + 14 + 12 + 12 + 8), nên mọi thay đổi phải cân bằng.

| Thay đổi | Số trang |
|---|---|
| Thêm "Bài toán: điểm mà một vòng giữ nguyên", đặt sau lec03-s02-02 | +1 |
| Bỏ lec03-s02-03 (nút cụt vào (b) của lec03-s02-02; bẫy và nhãn cột vào chú thích lec03-s02-10) | −1 |
| Sửa lec03-s02-04, -06, -07, -08, -09, -11, -12 (hình thay chỗ khối chữ, dùng chỗ trống, thêm lượt bấm) | 0 |
| **Mạch 2: 13 → 13; cả bài giữ 72** | **0** |

Trình tự sau khi sửa: s02-00 → s02-01 (ma trận) → s02-02 (tính chất, có $\mathcal D$) → **[mới] bài toán + ví dụ $r^*$** → s02-04 (ý tưởng) → s02-05 (mã giả) → s02-06 (chạy tay, hình zíc-zắc, lý do Δ chia đôi) → s02-07 (cài đặt) → s02-08 (bất biến) → s02-09 (chi phí) → s02-10 (có định nghĩa bẫy) → s02-11 (thừa nhận, ƯCLN) → s02-12. Trình tự này khớp NT-DSFA-14.

---

## Chấm điểm

Bản này lấp được phần lớn các chỗ "không rút ra được" ở phần cốt lõi của bản trước: nguồn của $r^*$, nghĩa xác suất, 83/96, địa vị của định lý, hàng bộ nhớ.

Nhưng mục Kể lại vẫn còn chỗ phải ghi "không rút ra được": lý do B = C = D và nửa còn thiếu của "Δ chia đôi" (lec03-s02-06), "tỷ lệ thời gian" (lec03-s02-04), ƯCLN (lec03-s02-11), tổng chi phí so với Gauss (lec03-s02-09). Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa được 9. Ý 3 chưa làm đủ, nên "Liên kết ví dụ–toán" cũng chưa được 9.

Trình tự trang không đổi, và trang chạy tay không có hình. Vì vậy "Mạch dẫn dắt" và "Trực quan hóa" chỉ nhích nhẹ hoặc giữ nguyên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |
