# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Xếp hạng trang: phép lặp lũy thừa", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `2d13b51` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach2-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 9,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Xếp hạng trang: phép lặp lũy thừa", Bài 03: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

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
# Nhận xét bản sửa storyboard mạch 2, Bài 03: "Xếp hạng trang: phép lặp lũy thừa"

Bản sửa đã làm gần hết đề xuất của lần trước, và phần lớn làm tốt. Ba hình đã đủ để kể lại cách thuật toán chạy:

- `s02-04`: ba nhóm cột, đường đứt $r^*$, nhãn "giải hệ: cỡ n³";
- `s02-06`: số lệch của A khỏi $1/3$, nhãn "lệch × (−1/2)";
- `s02-11`: đường đứt $r^*$ của đồ thị đường, nhãn "dừng nhưng sai".

Đề xuất duy nhất bị bác là ô đối chứng ở `s02-11`. Hai việc vẫn chưa làm: câu hỏi của mạch trên `s02-00`, và $m$, $n^3$ trên `s02-09`.

Còn ba nhóm vấn đề:

1. **Vài chỗ sinh viên vẫn không tự kể lại được.** Bốn trang hội tụ vì sao (`s02-11`). Câu "mỗi trang giữ phần nó nhận" nghĩa là gì (`s02-04`). $m$ trong phép kiểm $1{,}2\cdot10^{10}$ (`s02-09`).
2. **Có chỗ mới nhắc tới thứ chưa giới thiệu.** Việc của sinh viên ở `s02-01` dùng "biến thể C cụt", hai trang trước khi biến thể này được định nghĩa ở `s02-03`.
3. **Hai việc giao bị lộ đáp án.** Hình `s02-04` in sẵn hàng vòng 2 mà `s02-06` giao tính. Nhãn "cột C: toàn 0" của `s02-03` là đáp án của chính việc trên trang đó.

---

## Kể lại như sinh viên

Mục này chỉ dùng mục "Mặt trang" và mô tả hình.

### 1. Ý đồ của phần

Ở mạch 1 tôi đã biết chia điểm: mỗi trang chia đều điểm của mình cho các trang nó trỏ tới. Hình `s02-04` cho thấy chia một lần chưa xong: A đi từ $1/4$ lên $3/8$ rồi xuống $5/16$, nhãn "còn đổi". Mạch này tìm bộ điểm mà chia thêm một vòng cũng không đổi, gọi là $r^*$. Cách tìm là lặp vòng chia điểm, vì giải thẳng hệ tốn cỡ $n^3$ (nhãn "giải hệ: cỡ n³"). Mạch đi qua các bước:

- viết một vòng thành phép nhân với $M_0$;
- định nghĩa nút cụt và bẫy;
- nêu ý tưởng, listing, chạy tay trên bốn trang;
- lưu ý cài đặt, bất biến, chi phí;
- cuối mạch, ba đồ thị làm phép lặp hỏng và điều kiện để phép lặp hội tụ.

Chỗ còn vướng:

- **Câu hỏi của mạch không được hỏi thành câu.** Lead của `s02-00` là câu kể ("Tìm điểm mà…"). Tôi chỉ đoán được câu hỏi khi đọc tới "Kết luận:" ở `s02-11`.
- **Chữ "điểm" mang hai nghĩa.** Trong lead, "Tìm điểm mà một vòng chia điểm giữ nguyên" dùng "điểm" vừa là điểm số, vừa là điểm cố định. Lần đầu đọc, tôi tưởng mạch tìm "điểm số" của một trang.

### 2. Phương pháp và thuật toán

**(a) Viết một vòng thành phép nhân với $M_0$** (`s02-01`, `s02-02`)

- **Ý tưởng:** đặt cách mỗi trang chia điểm vào một cột của ma trận. Khi đó một vòng chia điểm là một phép nhân ma trận với véc-tơ.
- **Kể lại được.** Hình cột A ghi "1/3" trên ba cạnh ra và hàng "tổng cột: 1 1 1 1". Hàng A cho $3/8$, khớp mạch 1. Nhãn "(b)" trên dấu bằng cho tôi biết tổng điểm giữ bằng 1 nhờ tổng mỗi cột bằng 1. Vì vậy nút cụt, cột toàn 0, làm hỏng đúng dấu bằng đó.

**(b) Phép lặp lũy thừa: LẶP-LŨY-THỪA, MỘT-VÒNG, ĐỘ-THAY-ĐỔI** (`s02-04` đến `s02-06`)

- **Ý tưởng trong một câu:** bắt đầu từ điểm đều, chia điểm hết vòng này đến vòng khác, dừng khi bảng điểm gần như thôi đổi.
- **Kể bằng lời từng bước** (từ `s02-05`):
  1. Mọi trang cùng điểm $1/n$.
  2. Mỗi vòng mở một bảng điểm mới toàn 0. Trang nào có liên kết ra thì chia điểm cũ đều cho các đích và cộng vào bảng mới. Trang không có liên kết ra bị bỏ qua. Bảng cũ chỉ được đọc.
  3. Cộng các chênh lệch tuyệt đối giữa bảng cũ và bảng mới.
  4. Thay bảng cũ bằng bảng mới. Nếu tổng chênh lệch không quá $\tau$ thì trả kết quả và số vòng. Hết $K$ vòng thì vẫn trả.
- **Người lướt (`s02-04`):** kể được. A giữ $1/4$, chọn mỗi cạnh với xác suất $1/3$, nên mỗi cạnh mang "1/4 × 1/3 = 1/12". Điểm là xác suất người lướt đứng ở trang. Về lâu dài, đó là "tỷ lệ thời gian" ở trang.
- **Vì sao giải được vấn đề:** kể được phần lớn bằng hình.
  - `s02-04`: cột A tiến về đường đứt "r*: thôi đổi".
  - `s02-06`: độ lệch của A khỏi $1/3$ là $-1/12$, $+1/24$, $-1/48$, $+1/96$, tức mỗi vòng nhân $-1/2$. Tôi thấy được dãy hội tụ và tự tính được $683/2048$.
- **Còn ba chỗ hổng:**
  - **Câu "mỗi trang giữ phần nó nhận" (`s02-04`).** Tôi hiểu thành "trang giữ lại những gì nhận được". Câu này trái với "chia hết điểm" của mạch 1. Ý đúng là "nhận vào đúng bằng điểm đang có", nhưng điều này không rút ra được từ trang chiếu (`s02-04`).
  - **$r^*=(1/3,2/9,2/9,2/9)$ có thật là điểm cố định không.** Hình chỉ có hai đường đứt ở $1/3$ và $2/9$, không trang nào nhân thử với $M_0$. Không rút ra được từ trang chiếu (`s02-04`).
  - **Vì sao trên bốn trang phép lặp tới đúng $r^*$, còn ba đồ thị ở `s02-11` thì không.** "Kết luận:" nêu ba điều kiện. Nhưng bốn trang thỏa điều kiện chu trình ra sao (có chu trình độ dài 2 và 3) thì không rút ra được từ trang chiếu (`s02-11`). Vì sao "chu trình độ dài 2" làm dãy luân phiên thì tôi chỉ đọc được qua nhãn "lệch × (−1)", không có lời giải thích.
- **Chạy tay (`s02-06`):** theo được ba vòng.
  - Tiêu đề cột ghi nguồn, nên ô "$\tfrac18+\tfrac14$" đọc được là "B gửi $1/8$, C gửi $1/4$".
  - **B = C = D:** đọc kỹ thì thấy B và D luôn gửi cùng phần, nên ba trang nhận bằng nhau. Nhưng trang không nói ra điều này. Tôi phải tự phát hiện.
  - **Từ vòng 3 sang vòng 9:** tôi đoán $\Delta$ chia đôi mỗi vòng từ dãy $1/4$, $1/8$, $1/16$. Trang không ghi quy luật này, mà dòng cuối dựa vào nó.
- **Khác phương pháp trước:**
  - Mạch 1 chỉ chia một vòng. Ở đây lặp nhiều vòng và có điều kiện dừng.
  - So với giải hệ: ở đây không giải hệ mà chỉ nhân lặp. Một vòng tốn $2n+m$, còn giải hệ tốn cỡ $n^3$ (nhãn `s02-04`, con số $10^{27}$ ở `s02-09`).

**(c) Biến thể ghi đè (`s02-07`), một phản ví dụ.** "ghi đè D, C, B, A: tổng $83/96$". Có thứ tự rồi, nên tôi tính lại được theo hàng của $M_0$: D $=5/24$, C $=$ B $=3/16$, A $=9/32$, tổng $83/96$. Trang không nói rõ là "tính theo hàng, ghi ngay vào $r$". Nhưng có thứ tự thì tôi đoán được.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ hổng |
|---|---|---|
| $(M_0)_{ij}=1/d_j$ nếu $j\to i$ (`s02-01`) | Cột $j$ là cách trang $j$ chia điểm. Hàng $i$ là các nguồn trỏ tới $i$. | Đủ. |
| $(M_0r)_i=\sum_{j\to i}r_j/d_j$ (`s02-02`) | Điểm mới của $i$ là tổng các phần nhận từ nguồn. | Đủ. |
| Chứng minh (c), nhãn "(b)" (`s02-02`) | Đổi thứ tự tổng. Mỗi cột cộng ra 1 nên tổng điểm vẫn 1. | Đủ. Đã thấy dấu bằng nào hỏng khi có nút cụt. |
| $r^{t+1}=M_0r^t$, $r^t=M_0^tu$ (`s02-04`) | Mỗi bước người lướt nhân thêm một lần $M_0$. Từ đó có tên "lũy thừa". | Đủ. |
| $r^*=M_0r^*$ (`s02-04`) | Bộ điểm mà một vòng giữ nguyên. | Câu diễn giải gây hiểu sai; không có phép kiểm (xem 2(b)). |
| $\Delta=\sum_i\lvert r'_i-r_i\rvert$, $\tau$, $K$ (`s02-05`) | Tổng chênh lệch, ngưỡng dừng, chặn số vòng. | Đủ. |
| "lệch × (−1/2)" (hình `s02-06`) | Độ lệch của A khỏi $1/3$ đổi dấu và giảm nửa mỗi vòng. | Đủ. Nhưng quy luật "$\Delta$ chia đôi" không ghi. |
| Bất biến theo cạnh (`s02-08`) | Sau mỗi cạnh, điểm mới của $i$ bằng tổng các phần đã nhận qua các cạnh đã xét. | Đọc được, nhưng chưa nối với số của chạy tay. Ký hiệu $\Delta_t$ trong Mệnh đề chưa được định nghĩa trên trang nào: listing và chạy tay chỉ dùng $\Delta$. Không rút ra được từ trang chiếu (`s02-08`). |
| $2n+m$; $1{,}2\cdot10^{10}$; $16n$; $10^{27}$ (`s02-09`) | Mỗi trang hai phép (đặt 0, đo), mỗi cạnh một phép. Bốn trang: $9\cdot16$. | $m=10^{10}$, cần để kiểm $1{,}2\cdot10^{10}$, không có trên trang. "$16n$" là hai véc-tơ 8 byte một số, nhưng trang không ghi "8 byte". $10^{27}=n^3$ phải nối với nhãn của `s02-04` cách năm trang. Không rút ra được từ trang chiếu (`s02-09`). |
| Điều kiện hội tụ (`s02-11`) | Liên thông mạnh, không nút cụt, các độ dài chu trình "nguyên tố cùng nhau". | Cụm "nguyên tố cùng nhau" cho cả một tập số thì dễ hiểu thành "đôi một nguyên tố cùng nhau". Bốn trang thỏa điều kiện thế nào thì không rút ra được từ trang chiếu (`s02-11`). |
| "lệch × (−1)" (hình `s02-11`) | Đồ thị đường: lệch khỏi $r^*=(1/4,1/2,1/4)$ chỉ đổi dấu, không giảm. | Đủ, nhờ đường đứt $r^*$ mới thêm. |

**Những chỗ cần sửa trước:**

- `s02-04`: câu diễn giải $r^*$; phép kiểm $r^*$.
- `s02-11`: vì sao bốn trang hội tụ; cách nói điều kiện chu trình.
- `s02-09`: $m$, $n^3$.
- `s02-08`: ký hiệu $\Delta_t$.
- `s02-06`: quy luật $\Delta$ chia đôi; lý do B = C = D.

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| `s02-04`: tách nhãn 7 âm tiết thành "r*: thôi đổi" và "tỷ lệ thời gian" | Đã làm | Tốt. `storyboard-chung.md` mục 4 (bảng công thức trung tâm) vẫn ghi nhãn cũ "về lâu dài: tỷ lệ thời gian", cần sửa cho khớp. |
| `s02-04`: "1/4 × 1/3" trên một cạnh | Đã làm | Tốt. Phép nhân xác suất giờ nhìn thấy được. |
| `s02-04`: "giải hệ: cỡ n³" | Đã làm | Tốt. Bước ý tưởng lấy lại lý do "vì sao lặp". |
| `s02-04`: ba nhóm cột, đủ B, C, D | Đã làm | Tốt. Hệ quả phụ: hàng vòng 2 ($5/16$, $11/48$) lộ trước khi `s02-06` giao tính nó (xem góp ý). |
| `s02-04`: mối nối "thôi đổi thì là $r^*$" | Làm qua nhãn hình | Đạt. Nhưng câu mặt trang mới ("mỗi trang giữ phần nó nhận") lại gây hiểu sai. |
| `s02-06`: ghi nguồn trong tiêu đề cột | Đã làm | Tốt. Tiêu đề "$r_{\mathrm B}=r_{\mathrm C}$ (từ A, D) $=r_{\mathrm D}$ (từ A, B)" đọc như một chuỗi đẳng thức có ngoặc, hơi rối. |
| `s02-06`: đường đứt $1/3$, $2/9$, số lệch trên cột A | Đã làm | Tốt. Đây là cầu nối trực quan mạnh nhất của mạch. |
| `s02-06`: dòng cuối trả $(r^9,9)$ | Đã làm | Tốt. |
| `s02-11`: dòng "Kết luận:" | Đã làm | Tốt về cấu trúc. Cụm "nguyên tố cùng nhau" nên đổi (xem góp ý). |
| `s02-11`: đường đứt $r^*$ đồ thị đường, "dừng nhưng sai" | Đã làm | Tốt. Thông điệp "dừng không có nghĩa là đúng" đã sẵn cho mạch 3. |
| `s02-11`: ô đối chứng bốn trang | Bác bỏ, không nêu lý do | Hệ quả: câu "vì sao bốn trang hội tụ" vẫn không trả lời được. Có thể bù bằng một dải nhãn, không cần ô (xem góp ý). |
| `s02-07`: thứ tự cho con số ghi đè | Đã làm (giữ $83/96$, ghi D, C, B, A) | Đạt, tự kiểm được. Còn thiếu chữ "theo hàng". |
| `s02-03`: bỏ chỗ nhắc listing; nhãn cột C | Đã làm | Nhãn "cột C: toàn 0" lại chính là đáp án của việc "viết cột C" trên cùng trang. |
| `s02-09`: hàng trung bình, ô xấu nhất, việc mới | Đã làm | Đạt. Cột "Phép toán" lại ghi số vòng, không ghi số phép toán. |
| `s02-09`: $n=10^9$, $m=10^{10}$, $n^3$ | Chưa làm | Phép kiểm $1{,}2\cdot10^{10}$ vẫn thiếu $m$. |
| `s02-02`: nhãn "(b)" trên dấu bằng | Đã làm | Tốt. |
| `s02-05`: "▷ đo thay đổi" đủ 40 ký tự | Đã làm | Tốt. |
| Mẫu "đáp án in sẵn" (`s02-01`, `s02-02`, `s02-05`, `s02-08`) | Đã làm ở bốn trang | `s02-02`, `s02-05`, `s02-08` tốt. `s02-01` đổi sang "biến thể C cụt", tức dùng thứ chưa giới thiệu và trùng việc của `s02-03`. |
| Câu hỏi của mạch trên `s02-00` | Chưa làm | Lead vẫn là câu kể. |

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Nhận xét |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 | Đạt. Mạch 2 không nêu lại ứng dụng, đã bỏ NetworkX. |
| Tính chất (có chứng minh) | `s02-01` đến `s02-03` | Đạt; (c) có chứng minh và nhãn (b). **Lệch:** việc ở `s02-01` dùng biến thể C cụt, mà biến thể này đến `s02-03` mới được định nghĩa. |
| Ý tưởng | `s02-04` | Đạt; lý do lặp đã về lại (nhãn $n^3$). **Lệch nhẹ:** hình ý tưởng in sẵn số của vòng 2, tức số liệu của chạy tay xuất hiện trước mã giả. Việc "tính hàng vòng 2" ở `s02-06` vì thế mất tác dụng. |
| Mã giả, hàm con có tên | `s02-05` | Đạt. |
| Chạy tay ngay sau, hiện dần | `s02-06` | Đạt. **Lệch nhỏ ở nhãn fragment:** "hai cột điểm và ô $\Delta$ (*đo thay đổi*)". Hai cột điểm là phần cộng tại đích của *chia điểm*, không phải *đo thay đổi*. |
| Cài đặt (không mã) | `s02-07` | Đạt. Không có lưu ý chọn $\tau$, $K$; ghi chú để ngỏ việc này. Chấp nhận được vì trang chạm trần. |
| Đánh giá: bất biến | `s02-08` | Đạt. $\Delta_t$ chưa định nghĩa. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | `s02-09` | Đạt về đủ hàng. **Lệch hình thức:** "bốn trang" là ví dụ mà đứng trong cột "Trường hợp". Cột "Phép toán" ghi số vòng, nên tốt nhất và xấu nhất không cho ra số phép toán. |
| Giới hạn | `s02-10`, `s02-11` | Đạt, trực quan. Điều kiện hội tụ chỉ phát biểu, không chứng minh. Chấp nhận được vì ghi chú cũng dẫn sách, nhưng nên nói rõ là "điều kiện đủ". |
| Cải tiến | mạch 3 | Đạt. Không có thuật toán phụ. |
| Bài tập cuối mạch | `s02-12` | Đạt. Bài tập chứng minh quan sát B = C = D của `s02-06`. |

---

## Góp ý theo trang

Xếp theo mức ưu tiên.

### `lec03-s02-11`: vì sao bốn trang hội tụ, và cách nói điều kiện (28/30)

- **Mặt trang.** Đổi "Kết luận:" thành: "**Kết luận:** có, nếu liên thông mạnh, không nút cụt và ước chung lớn nhất của độ dài các chu trình bằng 1." Khoảng 19 từ thay 17, trang lên khoảng 30/30. Chữ "có, nếu" trả lời thẳng câu hỏi của mạch và nói rõ đây là điều kiện đủ. Cụm "ước chung lớn nhất … bằng 1" không bị hiểu thành "đôi một nguyên tố cùng nhau".
- **Hình `ba-do-thi-hong-ket-qua-slide.svg`.** Không cần ô thứ tư. Thêm dưới ba ô một dải đối chứng mỏng gồm:
  - đồ thị bốn trang thu nhỏ, tô hai chu trình: A–B–A (nhãn "dài 2") và A–D–B–A (nhãn "dài 3");
  - hai nhãn "ước chung: 1" và "lệch × (−1/2)".

  Như vậy hình đặt cạnh nhau "lệch × (−1/2): tới r*" của bốn trang và "lệch × (−1): không tới" của đồ thị đường. Sinh viên tự kể được vì sao chu kỳ làm hỏng phép lặp. Hình này cũng mở sẵn ý "mỗi vòng nhân khoảng cách với một hệ số < 1" cho Định lý co ở mạch 3. Nhãn hình ≤ 5 âm tiết không tính vào số đếm.

### `lec03-s02-04`: câu diễn giải $r^*$ và phép kiểm (29/30)

- **Mặt trang.** Thay "mỗi trang giữ phần nó nhận" (6 từ) bằng "mỗi trang nhận đúng điểm nó có" (7 từ), trang thành 30/30. Câu mới nói được ý "vào bằng ra" mà không trái với "chia hết điểm" của mạch 1.
- **Việc của sinh viên.** Đổi thành "kiểm hàng A của $r^*$ trên $M_0$ ở `s02-01`: $\tfrac12\cdot\tfrac29+\tfrac29=\tfrac13$". Việc này không tốn chữ trên trang và lấp đúng chỗ "$r^*$ có thật cố định không".
- **Hình.** Bỏ nhóm cột $r^2$, chỉ giữ $r^0$, $r^1$ (nhãn "còn đổi") và đường đứt $r^*$. Mạch 1 đã có $3/8$ và $5/16$, nên vòng 2 không cần lộ ở đây. Nếu muốn giữ $r^2$ thì sửa việc ở `s02-06` (mục dưới).

### `lec03-s02-06`: quy luật $\Delta$ và lý do B = C = D (26/30)

- **Dòng cuối.** Thay "Vòng thứ 9:" bằng "$\Delta$ chia đôi mỗi vòng; vòng 9:", khoảng +4 từ, trang thành 30/30. Bước nhảy từ vòng 3 sang vòng 9 khi đó có lý do ngay trên trang.
- **Việc của sinh viên.** Đổi "tính hàng vòng 2" thành "tính hàng vòng 3 trước khi fragment hiện" ($11/32$, $7/32$). Hàng vòng 2 đã có trên hình `s02-04`.
- **Fragment.** Tách mỗi hàng thành ba lượt bấm khớp listing:
  1. cột phần gửi (*chia điểm*: chia tại nguồn);
  2. hai cột điểm (*chia điểm*: cộng tại đích);
  3. ô $\Delta$ (*đo thay đổi*).

  Không tốn chữ.
- **Hình `lap-bon-trang-run-1`.** Trên ba cột B, C, D thêm ngoặc nhọn nhãn "B = C = D", kèm nhãn "B, D gửi bằng nhau". Hai nhãn này báo trước Bài tập 03.1 mà không tốn chữ.
- **Tiêu đề cột (tùy chọn).** Viết hai dòng trong một ô: "B, C: từ A, D" / "D: từ A, B". Cách này dễ đọc hơn chuỗi "$r_{\mathrm B}=r_{\mathrm C}$ (…) $=r_{\mathrm D}$ (…)".

### `lec03-s02-01`, `lec03-s02-03`: việc của sinh viên (28/30 mỗi trang)

- **`s02-01`.** Biến thể C cụt chưa được định nghĩa, và việc này trùng `s02-03`. Đổi thành: "Hàng A của $M_0$ có tổng $3/2$. Vì sao ma trận vẫn đúng?" Đáp án: hàng là các nguồn trỏ tới A, chỉ cột mới có tổng 1. Ghi chú cũng nêu cái bẫy chuyển vị này ngay sau Ví dụ 03.5.
- **`s02-03`.** Nhãn "cột C: toàn 0" đã là đáp án. Giữ nhãn, vì nó nối định nghĩa với tính chất (b). Đổi việc thành: "Chứng minh (c) hỏng ở dấu bằng nào với C cụt? Ở bẫy C cột C có tổng 1; đoán xem điểm dồn về đâu." Câu sau là dự đoán sẽ được kiểm ở `s02-11` ("dừng, C ≈ 1").

### `lec03-s02-09`: số trên bảng phải tự kiểm được (48/60)

Còn chỗ.

- **Cột "Phép toán" ghi đúng số phép toán:**
  - tốt nhất: "$2n+m$: 1 vòng, khi $M_0u=u$";
  - xấu nhất: "$K(2n+m)$: hết $K$ vòng (dãy dao động)";
  - trung bình: "tùy tốc độ giảm của $\Delta$; bốn trang: chia đôi mỗi vòng".

  Hàng trung bình khi đó nối với số của `s02-06` và báo trước "cận số vòng" của mạch 3.
- **Hàng "bốn trang".** Đổi cột đầu thành "ví dụ bốn trang", hay chuyển hàng này xuống dưới bảng.
- **Dòng một tỷ trang:** "Một tỷ trang ($m=10^{10}$): một vòng $1{,}2\cdot10^{10}$ phép toán, $16n$ byte (hai véc-tơ, 8 byte một số); khử Gauss cỡ $n^3=10^{27}$." Khoảng +8 từ, thành 56/60.

### `lec03-s02-07`: chữ "theo hàng" (40/40)

Ô hiện tại: "riêng mỗi vòng; ghi đè D, C, B, A: tổng $83/96$". Sửa thành: "riêng mỗi vòng; tính theo hàng D, C, B, A, ghi ngay: tổng $83/96$". Bù chữ bằng cách rút hàng số học còn "phân số khi so tay; số thực khi lớn". Như vậy sinh viên biết phản ví dụ là kiểu tính theo hàng, không phải MỘT-VÒNG ghi đè.

### `lec03-s02-08`: ký hiệu $\Delta_t$ (47/50)

Trong Mệnh đề, thay "$\Delta_t=0$ thì $r^t$ cố định" bằng "vòng $t+1$ cho $\Delta=0$ thì $r^t$ cố định", khoảng +3 từ, thành 50/50. Ký hiệu khi đó khớp với listing và bảng chạy tay. Nên thêm vào ghi chú diễn giả một câu báo trước: "$\Delta\le\tau$ chưa chắc $r$ gần $r^*$; xem C cụt". `s02-11` sẽ cho thấy điều này bằng nhãn "dừng nhưng sai".

### `lec03-s02-00`: đặt câu hỏi của mạch

Lead mới: "Lặp vòng chia điểm có dừng ở một véc-tơ điểm không đổi không, và khi nào thì hỏng?" (19 âm tiết ≤ 25). Câu này đặt đúng câu hỏi trong bảng mạch, và tránh chữ "điểm" hai nghĩa.

### Đồng bộ `storyboard-chung.md`

Mục 4, bảng công thức trung tâm, cột "Trực quan": đổi "về lâu dài: tỷ lệ thời gian" thành "tỷ lệ thời gian" cho khớp hình `s02-04`.

---

## Ngân sách trang

Báo cáo không đề xuất thêm hay bỏ trang. Mọi sửa đổi nằm trong 13 trang hiện có: nhãn hình, ô bảng, câu thay câu, việc của sinh viên. Phần giảng giữ 71/72 như `storyboard-chung.md`. Các trang chạm trần sau khi sửa, cần đo lại bằng `deck_lint.py`:

- `s02-04`: khoảng 30/30;
- `s02-06`: khoảng 30/30;
- `s02-07`: 40/40;
- `s02-08`: khoảng 50/50;
- `s02-11`: khoảng 30/30.

---

## Chấm điểm

"Ý đồ của mạch" và "Hiểu trực quan thuật toán" vẫn dưới 9. Mục Kể lại còn ba chỗ không rút ra được từ trang chiếu: vì sao bốn trang hội tụ (`s02-11`), câu diễn giải và phép kiểm $r^*$ (`s02-04`), câu hỏi của mạch (`s02-00`). "Liên kết ví dụ–toán" dưới 9 vì ý 3 còn hổng ở `s02-09` ($m$, $n^3$) và `s02-08` ($\Delta_t$). Trực quan hóa lên 9: ba hình `s02-04`, `s02-06`, `s02-11` giờ cùng kể một câu chuyện "độ lệch nhân hệ số". Cân bằng trực giác–chứng minh lên 9: có (c) với nhãn (b), bất biến, Bài tập 03.1, và lời kể bằng người lướt cùng độ lệch.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 9,0 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 9,0 |
| Từ lý thuyết đến thuật toán | 8,5 |
