# Nhận xét của Claude CLI (thay Codex): storyboard mạch 8 "— Bài tập trên lớp", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `168253a` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach8-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 8 "— Bài tập trên lớp", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 8 "Bài tập trên lớp", Bài 04 (bản sau chỉnh sửa)

Mã trang ghi theo `data-slide-id` của storyboard, viết gọn `s08-kk` (tức `lec04-s08-kk`). Báo cáo trước ghi các trang này là L10-4-kk. Tôi đã tính lại mọi lời giải: hệ phương trình và nghiệm của 04.6, 04.7, 04.8; các số 400/111, 460/171, 17/37, 17/57 và $7{,}2\cdot10^{-10}$; ma trận $LL^{\mathsf T}$, $h^t$, $a^t$ và bảng ba trường hợp của 04.9. Tất cả đều đúng. Mục 5 chỉ còn vài chỗ thiếu lý do hoặc dễ hiểu nhầm.

---

## 1. Kể lại như sinh viên

*Chỉ dùng mục "Mặt trang" và hình dự kiến.*

### 1.1. Ý đồ của phần này

"Đây là giờ bài tập, có hai nửa. Nửa đầu lấy cụm thao túng đã học và đổi cách trang hỗ trợ trỏ ra theo ba kiểu: chỉ trỏ tới chính nó, trỏ tới chính nó và về trang đích, không trỏ đi đâu. Với mỗi kiểu, em lập hệ điểm cố định, giải ra $y$ và so hệ số của $x$ với hệ số khuếch đại 3,60 của dạng đơn giản. Nửa sau chạy HITS trên một chuỗi có khuyên ở trang 1. Kết quả là điểm dồn về trang 1, còn các trang giữa giảm dần về 0."

**Không rút ra được từ trang chiếu:**
- **s08-00:** vì sao phải làm các bài này. `strand-lead` vẫn chỉ kể việc ("Tính điểm trang đích của ba biến thể…"), không đặt câu hỏi kiểu "mức khuếch đại do đâu mà có?".
- **s08-00, s08-09:** nửa HITS kiểm điều gì. Đến **s08-11** em mới biết đáp án ("trang giữa dương ở mọi vòng, về 0 ở giới hạn"), nhưng lúc mở bài thì chưa biết để chờ.
- Hai nửa vẫn không có câu nối.

### 1.2. Từng phương pháp

**(A) Lập và giải hệ điểm cố định của cụm (04.6, 04.7, 04.8)**

- **Ý tưởng:** viết điểm của trang hỗ trợ và của trang đích thành tổng những phần nó nhận, rồi khử $p$.
- **Các bước:** em làm được nhờ hình lời giải.
  - Mỗi cạnh mang đúng một số hạng: "βy/m" từ đích sang hỗ trợ, "βp" hoặc "βp/2" trên khuyên, "βp/2" về đích, "b" là phần dịch chuyển, "x từ ngoài".
  - Em cộng các nhãn đi vào mỗi nút là có phương trình.
  - Đây là tiến bộ rõ nhất so với bản trước.
- **Vì sao giải được vấn đề:** hệ số của $x$ trong $y$ cho biết một liên kết từ ngoài được nhân lên bao nhiêu lần.
- **04.6 khác dạng đơn giản:** "Trang hỗ trợ không trả gì về trang đích" (s08-02). Hình có mũi tên gạch chéo "không quay về". Em kể được vì sao hệ số bằng 1. ✓
  - Ý nghĩa của mẫu $1-\beta$ trong nghiệm $p$ (khuyên giữ lại $\beta$ mỗi vòng, nên trang hỗ trợ "ôm" điểm): *không rút ra được (s08-02)*. Đây là ý phụ.
- **04.7 khác 04.6:** trên hình, mỗi trang hỗ trợ chia điểm làm đôi, nửa vào khuyên, nửa về đích. Kết quả 2,69 nằm giữa 1 và 3,60.
  - Vì sao đúng là 2,69, và vì sao trả về một nửa thì hệ số không giảm một nửa: *không rút ra được (s08-04, s08-05)*. s08-04 là trang lời giải duy nhất không có dòng "Trực quan.".
  - Vì sao hệ số của $m/n$ giảm từ 0,46 xuống 0,30 rồi về 0: *không rút ra được (s08-05)*.
- **04.8 khác các bài trước:** trang hỗ trợ là nút cụt, điểm rải đều cho $n$ trang, trang đích chỉ hưởng phần $1/n$. Đọc nhãn hình "chỉ phần 1/n" và dòng Trực quan, em kể được vì sao hệ số tiến về 1. ✓
- **Nguyên tắc chung cho cả bốn cụm:** "hệ số khuếch đại do phần điểm quay về trang đích quyết định". Em phải tự ghép ba dòng "Trực quan." rời rạc mới đoán ra. Bảng ở s08-08 chỉ có số, không có đại lượng nào giải thích thứ tự 3,60 > 2,69 > 1 ≈ 1. *Không rút ra được (s08-05, s08-08).*

**(B) HITS trên chuỗi có khuyên (04.9)**

- **Ý tưởng:** chạy HITS từ véc-tơ toàn 1. Trang 1 trỏ tới hai trang nên luôn thắng, các trang giữa giảm một nửa mỗi vòng.
- **Các bước của HITS** (lượt uy tín, lượt trung tâm, chuẩn hóa chia cho phần tử lớn nhất): *không rút ra được (s08-09, s08-10)*.
  - Ký hiệu $N$ xuất hiện trong $N((LL^{\mathsf T})^t\mathbf 1)$ nhưng mạch 8 không nhắc lại nó là gì.
  - Không có vòng chạy cụ thể nào để em thấy $h$ thay đổi ra sao.
- **Vì sao $LL^{\mathsf T}$ là ma trận chéo:** "phần tử $(i,k)$ đếm đích chung; không hai trang nào chung đích" (s08-10). ✓
- **Vì sao $h^t$ giảm một nửa:** về đại số em thấy được, vì $N(2^t,1,\dots,1,0)$ cho $2^{-t}$. Về trực giác, "trang 1 có hai đích, trang giữa có một" thì *không rút ra được (s08-10)*.
- **Công thức $a^t$:** từ đâu ra $(1,1,2^{-(t-1)},\dots)$ thì *không rút ra được (s08-10)*. Trang không ghi $a^t=N(L^{\mathsf T}h^{t-1})$, cũng không ghi "trang $j$ nhận $h$ của trang $j-1$".
- **Giới hạn:** bảng ba trường hợp và $e_1$ đã có (s08-11). ✓
  - Vì sao $\psi_1=e_1$ (ma trận chéo có véc-tơ riêng là véc-tơ đơn vị, và đường chéo lớn nhất nằm ở trang 1): *không rút ra được (s08-11)*.
  - Ô "trang giữa $2^{-t}$" không nối với $(\lambda_2/\lambda_1)^t$.
- **"Trang giữa" là những trang nào:** với $h$ là các trang 2 đến $n-1$, với $a$ là các trang 3 đến $n$. Hình không ghi. *Không rút ra được (s08-09, s08-11).*
- **Khác phương pháp trước:** trước là giải hệ tuyến tính một ẩn véc-tơ, ở đây là lặp hai véc-tơ. Trang không nêu, nhưng với giờ bài tập thì chấp nhận được.

### 1.3. Từng công thức chính

| Trang | Kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| s08-02 | $p=\beta y/m+\beta p+b$ và $y=x+b$: mỗi số hạng là một nhãn cạnh trên hình lời giải; $y$ không có số hạng từ trang hỗ trợ vì mũi tên "không quay về" bị gạch. | Mẫu $1-\beta$ trong $p$ đo gì. |
| s08-03 | Công thức Nhắc lại có ba số hạng: (1) từ ngoài, (2) vào hỗ trợ, (3) vào đích; s08-01 cho biết $1/(1-\beta^2)$ là hệ số khuếch đại. | Trang không ghi công thức này là của **dạng đơn giản**. Đặt cạnh hình cụm mới, sinh viên dễ tưởng nó áp dụng cho cụm 04.7. "(2) vào hỗ trợ" dễ đọc thành điểm đi theo liên kết, trong khi nghĩa đúng là dịch chuyển. |
| s08-04 | Hai phương trình (a) khớp nhãn cạnh. $\beta mp/2$ là phần $m$ trang trả về đích. | Ba số hạng của $y$ không gắn (1), (2), (3) như s08-03, nên không thấy cấu trúc giống nhau. Hệ số của $y$ trong $\beta mp/2$ là $\beta^2/(2-\beta)$, tức phần quay về, nhưng trang không chỉ ra. |
| s08-05 | Bảng hai hệ số của ba cụm. | Vì sao thứ tự như vậy. Cột $m/n$ đo gì. |
| s08-07 | $\beta mp/n$: tổng điểm nút cụt nhân $\beta$, chia đều cho $n$ trang (nhãn hình). | Dòng "Mẫu số dương" để làm gì, và nó dùng $m\le n-1$ ở đâu. Từng thừa số của $\frac{n-\beta m}{n-\beta m-\beta^2}$ đo gì. |
| s08-08 | Hệ số bằng $1+\beta^2/(\dots)$ và tiến về 1; bảng bốn cụm. | Phép $\le$ dùng $m\le n-1$ nhưng trang không ghi. $\beta^2/(\dots)$ chính là phần quay về. |
| s08-10 | $LL^{\mathsf T}=\mathrm{diag}(2,1,\dots,1,0)$ có lý do. $h^t$ qua Bổ đề 04.27. | $N$ là gì. $a^t$ từ đâu ra. |
| s08-11 | $h^*$, $a^*$, $\lambda_1$, $\lambda_2$ theo $n$; $e_1$ đã định nghĩa. | Vì sao $\psi_1=e_1$. Liên hệ giữa $2^{-t}$ và $\lambda_2/\lambda_1$. Dòng Định lý dùng $e_1$ trước, dòng sau mới định nghĩa $e_1$. |

**Kết luận phần kể lại:** nửa cụm thao túng giờ kể lại được cách lập hệ, nhờ ba hình lời giải có nhãn cạnh. Hai bài 04.6 và 04.8 kể lại được cả lý do. Còn hai chỗ chưa kể lại được:
1. **Nguyên tắc chung** nối bốn hệ số, tức phần điểm quay về trang đích. Thiếu nó thì s08-04, s08-05, s08-08 chỉ là đại số và bảng số.
2. **Cách HITS chạy trên chuỗi.** Không có lượt bấm, không nhắc $N$, không chỉ ra $a^t$ được tính thế nào.

---

## 2. Đối chiếu với nhận xét trước

| # | Đề xuất trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|---|
| 1 | Viết `strand-lead` thành câu hỏi | s08-00 | **Chưa làm** | Vẫn là câu kể việc, nên ý đồ của mạch vẫn hổng. |
| 2 | $y$, $p$ thành nhãn nút; (c) ghi "hệ số khuếch đại $1/(1-\beta^2)$" và $\beta=0{,}85$ | s08-01 | Đã làm | Tốt. Còn 55/60. |
| 3 | Hình lời giải có nhãn cạnh và mũi tên gạch "không quay về" | s08-02 | Đã làm | Rất tốt: thay được `\underbrace` và còn trực quan hơn. |
| 4 | Dòng (c) có so với dạng đơn giản; dòng Trực quan | s08-02 | Đã làm | Tốt. Dòng Trực quan không dùng $g$ nhưng nói đúng ý. |
| 5 | "Nhắc lại:" Hệ quả 04.13 có ba nhãn; rút "đồ thị và" | s08-03 | Đã làm | Khá. Thiếu chữ "dạng đơn giản" (mục 1.3). |
| 6 | Bỏ s08-05, gộp (c) vào s08-04 | s08-04, s08-05 | Không làm | Chấp nhận được: giữ s08-05 để 04.7(c) có trang riêng. Nhưng s08-05 không nhận thêm ý giải thích nào. |
| 7 | Hình lời giải 04.7 | s08-04 | Đã làm | Tốt. Còn thiếu dòng Trực quan. |
| 8 | Hình lời giải 04.8 có "βmp/n mỗi trang", "chỉ phần 1/n"; dòng Trực quan | s08-07 | Đã làm | Tốt. Đây là bài sinh viên kể lại tốt nhất. |
| 9 | Chuyển "Mẫu số dương" sang s08-08, viết bất đẳng thức qua $g$ kèm "vì $m<n$" | s08-07, s08-08 | **Chưa làm** | Cả hai bất đẳng thức vẫn dùng $m\le n-1$ mà không ghi. |
| 10 | So đủ bốn cụm cho 04.8(c) | s08-08 | Đã làm (bảng bốn dòng) | Đúng yêu cầu của đề. Nhưng chỉ là số: ba dòng lặp lại s08-05, không thêm đại lượng giải thích. |
| 11 | Trang "Bốn cụm, một thước đo": hệ số bằng $1/(1-g)$, hình H1 | (mới) | **Chưa làm** | Đây là đề xuất quan trọng nhất của lần trước và vẫn là lỗ hổng lớn nhất. |
| 12 | Ghi bậc ra dưới nút của chuỗi | s08-09 | Chưa làm | Ưu tiên thấp. Xem lại ở mục 4 vì gắn với chữ "trang giữa". |
| 13 | Lý do $LL^{\mathsf T}$ chéo lên mặt trang | s08-10 | Đã làm | Tốt. Sửa được chỗ trái `storyboard-chung.md` §2. |
| 14 | (b) theo Bổ đề 04.27 thay cho "quy nạp theo $t$" | s08-10 | Đã làm | Tốt. |
| 15 | Chạy tay $n=5$ có fragment, gọi tên lượt uy tín, lượt trung tâm, chuẩn hóa | s08-10 | **Chưa làm** | Mạch vẫn ghi "Không fragment". Chưa sửa lệch bước 6. |
| 16 | Bảng $n=1$, $n=2$, $n\ge3$; sửa $\lambda_1=1$ khi $n=1$; định nghĩa $e_1$; dòng Kết luận | s08-11 | Đã làm | Tốt. Chỉ còn thứ tự dòng và lý do của $\psi_1=e_1$. |
| 17 | Thống nhất $0{,}85=17/20$ | s08-05 | Đã làm | Tốt. |

**Tổng kết:** 11/17 mục đã làm. Gần như mọi mục về *hình* và *sửa lỗi* đã xong và làm tốt. Ba mục về *ý dẫn dắt* chưa làm, và chính chúng quyết định điểm "Ý đồ" và "Hiểu trực quan": câu hỏi mở mạch (#1), thước đo chung $g$ (#11), chạy tay HITS (#15).

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 8 là giờ bài tập (bước 10), đặt sau Tổng kết đúng NT-DSFA-10. Mạch không giới thiệu thuật toán mới, nên chỉ kiểm những bước có mặt trong lời giải.

| # | Điểm kiểm | Hiện trạng | Lệch? |
|---|---|---|---|
| 1 | Vị trí giờ bài tập | Sau Tổng kết | Không lệch |
| 2 | Ứng dụng chỉ nêu một lần ở mạch 1 | Mạch 8 không nêu lại ứng dụng | Không lệch. Đề xuất ở mục 4 cũng không thêm ứng dụng. |
| 3 | Bài toán rồi mới đến ví dụ: ví dụ cụ thể trước, tổng quát sau | 04.9 (s08-10) đi thẳng vào $n$ tổng quát | **Lệch nhẹ.** Nên chạy $n=5$ trước rồi mới tổng quát. |
| 4 | Bước 4: tính chất có chứng minh | s08-07 "Mẫu số dương" và s08-08 "$\le$" không ghi giả thiết dùng ($m\le n-1$). s08-11 viết $\psi_1=e_1$ không có lý do. | **Lệch:** ba chỗ khẳng định thiếu lý do trên mặt trang. |
| 5 | Bước 5: ý tưởng trước tính toán | Nguyên tắc "khuếch đại do phần quay về" không có ở đâu. Mỗi bài chỉ có một dòng Trực quan riêng, và s08-04 không có. | **Lệch:** thiếu ý chung nối bốn lời giải. |
| 6 | Bước 6: chạy tay gọi lại hàm con có tên, số liệu hiện theo lượt bấm | s08-10 thực chất là chạy HITS nhưng không gọi *lượt uy tín*, *lượt trung tâm*, *chuẩn hóa*, không có vector nào trước chuẩn hóa, không fragment | **Lệch** (giữ nguyên từ lần trước) |
| 7 | Bước 8: đánh giá, so sánh | Bảng ba cụm (s08-05) và bốn cụm (s08-08) có số nhưng không có đại lượng giải thích. Ba dòng đầu của s08-08 lặp lại s08-05. | **Lệch nhẹ:** trùng lặp, thiếu "vì sao". |
| 8 | Câu hỏi của mạch (NT33) | Mỗi bài một "Câu hỏi (Bài tập 04.k):"; trang tiêu đề mạch không có câu hỏi | Không lệch về hình thức. Thiếu câu hỏi chung (mục 1.1). |

---

## 4. Đề xuất

### 4.1. Ngân sách trang

Mạch 8 giữ **12 trang**. Không thêm, không bỏ trang nào, nên phần giảng vẫn 71/72 và recitation vẫn 12/14. Mọi đề xuất dưới đây chỉ thay nội dung trong trang hiện có. Số đếm ghi "ước" là ước tay theo quy tắc `deck_lint.py`, cần đo lại bằng `dem.py`.

### 4.2. Ý chính cần lên mặt trang: thước đo $g$

Gọi $g$ là **phần điểm trang đích gửi vào cụm rồi nhận lại**. Khi đó hệ số của $x$ bằng $1/(1-g)$. Ghi chú đã có hạt giống của ý này cho dạng đơn giản: "$\beta^2y$ là phần điểm đi từ trang đích sang các trang hỗ trợ rồi quay lại sau hai bước" (§4.1, sau Mệnh đề 04.12). Tôi đã kiểm cả bốn cụm:

| Cụm | $g$ | $1/(1-g)$ | $\beta=0{,}85$ |
|---|---|---|---|
| dạng đơn giản | $\beta^2$ | $\frac1{1-\beta^2}$ | $g\approx0{,}72$; 3,60 |
| khuyên và về đích | $\frac{\beta^2}{2-\beta}$ | $\frac{2-\beta}{(1-\beta)(2+\beta)}$ | $g\approx0{,}63$; 2,69 |
| chỉ khuyên | 0 | 1 | 0; 1 |
| không liên kết ra | $\frac{\beta^2}{n-\beta m}$ | $\frac{n-\beta m}{n-\beta m-\beta^2}$ | $g\approx7{,}2\cdot10^{-10}$; ≈ 1 |

Cùng ý đó giải thích luôn cột $m/n$:
- phần dịch chuyển rơi vào trang hỗ trợ chỉ đến được trang đích theo đường quay về;
- vì vậy 04.6 cho 0;
- 04.7 cho $\frac{\beta}{2-\beta}\cdot\frac1{1-g}\cdot\frac{m}{n}\cdot(1-\beta)$, tức $\frac{\beta}{2+\beta}\cdot\frac mn$, đúng lời giải.

Cần thêm $g$ vào lời giải 04.7 và 04.8 trong `exercises.md` để giữ nguyên tắc "ghi chú là chuẩn".

### 4.3. Từng trang

**s08-00**

Viết `strand-lead` thành câu hỏi, ví dụ: "Cụm khuếch đại nhờ đâu? HITS dồn điểm về đâu trên chuỗi có khuyên?" (khoảng 15 âm tiết).

Thống nhất `strand-keys` với tiêu đề trang và nhãn bảng: "chỉ khuyên · khuyên và về đích · **không liên kết ra** · chuỗi có khuyên". Bản hiện tại viết "trang hỗ trợ cụt", lệch với s08-06 và s08-08.

**s08-03** (59/60)

- Sửa "**Nhắc lại:**" thành "**Nhắc lại (dạng đơn giản):**", thêm khoảng 3.
- Bù lại số đếm:
  - rút "ký hiệu như Bài tập 04.6" thành "ký hiệu như trước", bớt 2;
  - viết (c) thành "(c) $\beta=0{,}85$: so hai hệ số với dạng đơn giản và Bài tập 04.6", bỏ chữ "cụm trên" mơ hồ.
- Ước còn khoảng 59–60/60.

**s08-04** (18/30)

- Gắn `\underbrace{…}_{(1)}`, `_{(2)}`, `_{(3)}` dưới ba số hạng của $y$, giống s08-03. Công thức hiển thị không tính vào số đếm. Sinh viên sẽ thấy ngay "cùng ba nguồn, chỉ khác hệ số".
- Viết bước (b) thành công thức hiển thị tách hệ số của $y$: $\frac{\beta mp}{2}=\frac{\beta^2}{2-\beta}\,y+\frac{\beta mb}{2-\beta}$. Phần chữ chỉ còn "(b) Khử $p$, dùng $2-\beta-\beta^2=(1-\beta)(2+\beta)$:". Cách viết này để lộ $g=\beta^2/(2-\beta)$ trước khi s08-05 gọi tên nó.
- Thêm "**Trực quan.** Mỗi trang hỗ trợ trả về đích một nửa."
- Ước 22–24/30.

**s08-05** (22/40, không hình): trang này thành nơi giới thiệu $g$.

- Thêm dòng: "Hệ số của $x$ là $1/(1-g)$; $g$: phần điểm trang đích gửi đi rồi nhận lại."
- Bảng thêm cột "$g$" (ô số không tính đếm). Bảng mới là `Cụm | $g$ | Hệ số của $x$ | Hệ số của $m/n$`:
  - "dạng đơn giản | $\beta^2\approx0{,}72$ | 3,60 | 0,46"
  - "khuyên và về đích | $\beta^2/(2-\beta)\approx0{,}63$ | 2,69 | 0,30"
  - "chỉ khuyên | 0 | 1 | 0"
- Ước khoảng 34/40. Nếu còn chỗ, thêm "**Trực quan.** Không đường về đích thì không khuếch đại."

**s08-07** (27/30)

Sửa dòng thành: "Mẫu số dương, vì $m\le n-1$:" rồi đưa bất đẳng thức $n-\beta m-\beta^2\ge m(1-\beta)+(1-\beta^2)>0$ thành công thức hiển thị. Ước 28/30.

**s08-08** (31/40): biến thành trang tổng hợp "bốn cụm, một thước đo".

- Thay công thức hiển thị bằng:
  $$\frac{n-\beta m}{n-\beta m-\beta^2}=\frac1{1-g},\qquad g=\frac{\beta^2}{n-\beta m}\le\frac{\beta^2}{(1-\beta)n}\xrightarrow[n\to\infty]{}0$$
  và thêm chữ "vì $m<n$". Bất đẳng thức mới chỉ cần đúng giả thiết của đề.
- Thay bảng bốn dòng (ba dòng trùng s08-05) bằng hình **H1**, mô tả ở mục 4.4.
- Giữ dòng "Với $n$ lớn, $y\approx x$: cụm không khuếch đại."
- Ước khoảng 22–24/30 (trần 30 vì có hình). Nhãn hình đều ≤ 5 âm tiết nên tính 0.

**s08-09** (57/60)

Đổi `chuoi-co-khuyen.svg` (dùng lại) thành bản `chuoi-co-khuyen-slide.svg`:
- vẽ ngoặc dưới các nút, nhãn "trang 1", "trang giữa", "trang n";
- ghi số đích dưới mỗi nút: "2 đích", "1 đích", "0 đích".

Lý do: định nghĩa được chữ "trang giữa" mà s08-11 dùng. Nhãn hình không làm tăng số đếm. Số đích là dữ kiện của đề, không lộ $LL^{\mathsf T}$.

**s08-10** (25/40): biến thành trang chạy tay. Gắn `data-handrun="true"`, 4 fragment.

- "**Lời giải:** (a) $(i,k)$ đếm đích chung của $i$, $k$; ở đây không có:" kèm công thức $\mathrm{diag}(2,1,\dots,1,0)$. Rút gọn dòng hiện tại để lấy chỗ.
- "**Nhắc lại:**" công thức hiển thị $a=N(L^{\mathsf T}h)$, $h=N(La)$, $N(z)=z/\max_iz_i$.
- "(b) $n=5$, từ $h^0=\mathbf 1$:" rồi bảng `Vòng | *lượt uy tín* $a^t$ | *lượt trung tâm* $La^t$ | *chuẩn hóa* $h^t$`, mỗi hàng một fragment:
  - 1 | (1,1,1,1,1) | (2,1,1,1,0) | (1,½,½,½,0)
  - 2 | (1,1,½,½,½) | (2,½,½,½,0) | (1,¼,¼,¼,0)
  - 3 | (1,1,¼,¼,¼) | (2,¼,¼,¼,0) | (1,⅛,⅛,⅛,0)

  Tôi đã tính lại cả ba hàng.
- "**Trực quan.** Trang 1 có hai đích, trang giữa có một." Cột $La^t$ cho thấy "2 so với 1" trước khi chia.
- Fragment 4: "$n\ge3$, Bổ đề 04.27:" kèm hai công thức tổng quát hiện có. Thêm vào công thức hiển thị $a^t=N(L^{\mathsf T}h^{t-1})$ để thấy $a^t$ từ đâu ra.
- Ước 36–38/40. Nếu đo vượt, bỏ dòng Trực quan vì hàng $La^t$ đã cho thấy ý đó.
- Kéo theo:
  - sửa dòng "Không fragment" ở đầu mạch;
  - thêm `s08-10` vào danh sách trang `data-handrun` ở `storyboard-chung.md` §0 mục 5 và §2 (Fragment). `deck_lint` chấp nhận vì trang có `data-handrun`.

**s08-11** (38/40)

- Đổi thứ tự dòng và thêm lý do: "Ma trận chéo: $\psi_1=e_1$, véc-tơ đơn vị của trang 1." đặt **trước** "$n\ge2$, $\lambda_1$ đơn, Định lý 04.28: $h^*=N(e_1)$, …". Thêm 2.
- Ô "hội tụ" ở hàng $n\ge3$: thay "trang giữa $2^{-t}$" bằng "$(\lambda_2/\lambda_1)^t=2^{-t}$". Bớt 2, và nối được tốc độ hội tụ quan sát ở s08-10 với Định lý.
- Ước 38/40.

**Không đổi:** s08-01, s08-02, s08-06.

### 4.4. Hình đề xuất

**H1 `bon-cum-mot-thuoc-do-slide.svg`** (cho s08-08; tính là hình mới thứ 34, cần cập nhật bảng §5 của `storyboard-chung.md`):
- **Hàng trên:** bốn sơ đồ cụm nhỏ, cùng bố cục (một trang đích, ba trang hỗ trợ). Tên dưới mỗi sơ đồ: "dạng đơn giản", "khuyên, về đích", "chỉ khuyên", "không liên kết ra".
- **Đường quay về:** đường từ trang đích qua cụm rồi về trang đích tô viền đậm, ghi giá trị $g$: "g = 0,72", "g = 0,63", "g = 0", "g ≈ 0".
  - Cụm "chỉ khuyên" vẽ mũi tên về đích mờ, gạch chéo, giống s08-02.
  - Cụm "không liên kết ra" có đường đi vòng qua ô "n trang", nhãn "1/n".
- **Hàng dưới:** bốn cột hệ số của $x$ (với $\beta=0{,}85$): 3,60; 2,69; 1; ≈ 1. Đường nét đứt ở mức 1, nhãn "không khuếch đại". Nhãn góc: "β = 0,85".
- Phân biệt bằng viền và chữ, không chỉ bằng màu (NT32 không cho tô màu ở mạch 8).

**H2 `chuoi-co-khuyen-slide.svg`** (cho s08-09; thay bản dùng lại): chuỗi 5 nút; khuyên ở nút 1; ngoặc "trang 1 / trang giữa / trang n"; nhãn "2 đích", "1 đích", "0 đích".

**Kiểm hai hình lời giải hiện có** (s08-02, s08-04): mũi tên "b" phải vào cả trang đích, không chỉ vào trang hỗ trợ, vì $y=x+b$ và $y=x+\beta mp/2+b$ đều có $b$.

---

## 5. Lỗi nhỏ và chỗ không nhất quán

- **s08-03:** công thức Nhắc lại thiếu chữ "dạng đơn giản". Chữ "cụm trên" trong (c) mơ hồ.
- **s08-04:** là trang lời giải duy nhất của nửa cụm thao túng không có dòng "Trực quan.". s08-02 và s08-07 đều có.
- **s08-05 và s08-08:** ba dòng bảng trùng nhau.
- **s08-07, s08-08:** hai bất đẳng thức dùng $m\le n-1$ mà không ghi. Bất đẳng thức đề xuất ở s08-08 chỉ cần $m<n$, đúng giả thiết của đề.
- **s08-10:** ký hiệu $N$ không được nhắc lại trong mạch 8. Không có dòng nào nói $a^t=N(L^{\mathsf T}h^{t-1})$.
- **s08-11:** dùng $e_1$ trước khi định nghĩa. "$n\ge2$" ở dòng Định lý không sai, nhưng với $n=1$ Định lý cũng áp dụng được (trị riêng duy nhất là đơn). Có thể viết "mọi $n$" hoặc giữ nguyên.
- **s08-00 so với s08-06, s08-08:** "trang hỗ trợ cụt" và "không liên kết ra" là hai tên cho cùng một cụm.

---

## 6. Chấm điểm

Ý 1 và ý 2 của mục Kể lại chưa làm đầy đủ được, nên hai tiêu chí đầu chưa thể từ 9 trở lên: còn thiếu câu hỏi mở mạch, nguyên tắc $g$ và các bước HITS. Ý 3 cũng chưa đầy đủ: s08-05, s08-08, s08-10, s08-11 còn thành phần không kể lại được, nên "Liên kết ví dụ–toán" cũng chưa thể từ 9 trở lên. So với lần trước, điểm tăng chủ yếu nhờ ba hình lời giải có nhãn cạnh, Nhắc lại có nhãn số hạng, bảng ba trường hợp của 04.9 và việc đưa lý do lên mặt trang.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,0 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,0 |
| Từ lý thuyết đến thuật toán | 7,0 |
