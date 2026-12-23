# Nhận xét của Claude CLI (thay Codex): storyboard mạch 8 "— Bài tập trên lớp", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `2929819` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 7,0; Trực quan hóa 5,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 8 "— Bài tập trên lớp", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 8 — Bài tập trên lớp (Bài 04)

Tôi đọc `storyboard-mach.md`, phần chung trong `storyboard-chung.md`, và hai đoạn ghi chú liên quan: Mệnh đề 04.12 và Hệ quả 04.13 ở §4.1, Bổ đề 04.27 và Định lý 04.28 ở §6.4. Thư mục không có `exercises.md`, nên tôi tính lại mọi lời giải bằng tay. Tất cả đều đúng, trừ một chỗ ở L10-4-11 (xem mục 4).

---

## 1. Kể lại như sinh viên

*Chỉ dùng mục "Mặt trang" và hình dự kiến.*

### 1.1. Ý đồ của phần này

"Đây là giờ bài tập. Phần đầu lấy cụm thao túng đã học, đổi cách các trang hỗ trợ trỏ ra theo ba kiểu: chỉ tự trỏ tới chính nó, tự trỏ và trỏ về trang đích, không trỏ đi đâu. Với mỗi kiểu, em tính lại điểm $y$ của trang đích và so hệ số của $x$ với $1/(1-\beta^2)$. Phần sau chạy HITS trên một chuỗi trang có khuyên ở trang 1 và tìm giới hạn."

Không rút ra được từ trang chiếu (L10-4-00, L10-4-01):
- Vì sao phải làm các bài này. Trang không nêu câu hỏi chung kiểu "người dựng cụm nối trang hỗ trợ cách khác thì còn khuếch đại được không, và cái gì quyết định mức khuếch đại?".
- Bài HITS dùng để kiểm điều gì. Trang không nói nó kiểm giả thiết "$\lambda_1$ đơn", cũng không nói nó cho thấy trang giữa có điểm dương ở mọi vòng nhưng điểm giới hạn bằng 0.
- Hai nửa của mạch không có câu nối nào.

### 1.2. Từng phương pháp

**(A) Lập và giải hệ phương trình điểm cố định của cụm (04.6, 04.7, 04.8)**

- **Ý tưởng:** viết điểm của trang hỗ trợ và của trang đích thành tổng các phần chúng nhận, rồi giải hệ hai ẩn $y$, $p$.
- **Các bước:** nhìn hình để biết ai trỏ tới ai. Trang hỗ trợ nhận một phần điểm của trang đích, chia cho $m$. Nếu có khuyên, nó nhận lại một phần của chính nó. Mọi trang nhận phần dịch chuyển $b$. Trang đích nhận $x$ từ ngoài, cộng phần các trang hỗ trợ gửi về nếu có, cộng $b$. Thế phương trình này vào phương trình kia để khử $p$.
- **Vì sao giải được vấn đề:** cách làm cho hệ số của $x$ trong $y$, tức mức một liên kết từ ngoài được nhân lên.
- **04.6 khác dạng đơn giản ở đâu:** trang hỗ trợ không trỏ về đích, nên $y=x+b$ và hệ số bằng 1.
  - Vì sao "không trả về thì hệ số bằng 1": em chỉ thấy điều này qua đại số. Trang không phát biểu nguyên tắc chung rằng khuếch đại đến từ phần điểm quay về trang đích. *Không rút ra được từ trang chiếu (L10-4-02).*
  - Ý nghĩa của nghiệm $p$ (trang hỗ trợ giữ điểm lại và tự phóng đại): *không rút ra được (L10-4-02).*
- **04.7 khác 04.6:** mỗi trang hỗ trợ chia điểm làm đôi, nửa cho chính nó, nửa về đích. Kết quả 2,69 nằm giữa 1 và 3,60.
  - Vì sao nằm giữa: *không rút ra được (L10-4-04, L10-4-05).*
  - "Tổng ba số hạng như Hệ quả 04.13" cần nhớ công thức của mạch 4, nhưng trang không nhắc lại: *L10-4-03.*
- **04.8 khác các bài trước:** trang hỗ trợ là nút cụt, điểm của chúng được rải đều cho $n$ trang. Hệ số tiến về 1, "cụm không khuếch đại".
  - Từ dòng "mọi trang nhận thêm $\beta mp/n$" em đoán được trang đích chỉ hưởng một phần $1/n$, nhưng trang không viết lý do đó (L10-4-08).
  - Đề (c) bảo "so với ba cụm trước", nhưng bảng ở L10-4-08 chỉ có hai dòng.

**(B) HITS trên chuỗi có khuyên (04.9)**

- **Ý tưởng:** chạy HITS, kết quả dồn hết về trang 1. Trang giữa giảm một nửa mỗi vòng.
- **Các bước của HITS** (lượt uy tín, lượt trung tâm, chuẩn hóa theo phần tử lớn nhất): *không rút ra được từ các trang của mạch 8 (L10-4-09, L10-4-10).* Trang chỉ ghi "thuật toán HITS".
- **Vì sao $LL^{\mathsf T}$ là ma trận chéo:** *không rút ra được (L10-4-10).* Storyboard đã ghi rõ là chuyển lý do xuống ghi chú diễn giả.
- **Vì sao $h^t$ giảm một nửa mỗi vòng:** trang chỉ ghi "quy nạp theo $t$". *Không rút ra được (L10-4-10).*
- **Vì sao giải được vấn đề:** L10-4-11 nêu Định lý 04.28 với $\lambda_1=2$ đơn. Em đoán $\lambda_1=2$ lấy từ đường chéo, nhưng $e_1$ không được định nghĩa. Lý do trường hợp $n=2$ hội tụ "từ vòng 1" không có trên trang ($\lambda_2=0$).
- **Khác các phương pháp trước:** trước là một điểm cho mỗi trang, giải hệ tuyến tính. Ở đây là hai véc-tơ, lặp rồi chuẩn hóa. Trang không nêu so sánh này. Với giờ bài tập thì chấp nhận được.

### 1.3. Từng công thức chính

| Trang | Thành phần và việc nó làm | Chỗ không kể lại được |
|---|---|---|
| L10-4-02 | Trong $p=\beta y/m+\beta p+b$: $\beta y/m$ là phần trang đích chia cho mỗi trang hỗ trợ, $\beta p$ là phần trang hỗ trợ tự nhận lại qua khuyên, $b$ là phần dịch chuyển. Trong $y=x+b$, trang đích chỉ nhận từ ngoài và từ dịch chuyển. | Mẫu $1-\beta$ trong nghiệm $p$ nghĩa là gì (khuyên giữ lại $\beta$ mỗi vòng). $400/111$ là hệ số khuếch đại của dạng đơn giản (trang chỉ ghi "so với"). |
| L10-4-04 | $\beta p/2$: nửa điểm đi qua khuyên. $\beta mp/2$: $m$ trang, mỗi trang gửi nửa về đích. Nghiệm có ba số hạng: hệ số của $x$, hệ số của $m/n$, hằng số. | Ba số hạng ứng với ba nguồn nào (Hệ quả 04.13 không được nhắc lại). Vì sao $\frac{2-\beta}{(1-\beta)(2+\beta)}<\frac1{1-\beta^2}$. |
| L10-4-05 | Bảng hai hệ số theo ba cụm. | Vì sao hệ số của $m/n$ giảm từ 0,46 xuống 0,30 rồi về 0. |
| L10-4-07 | $\beta mp/n$: tổng điểm nút cụt $\delta=mp$, nhân $\beta$, chia đều cho $n$ trang. | Dòng "Mẫu số dương" để làm gì. Từng thừa số của $\frac{n-\beta m}{n-\beta m-\beta^2}$ đo gì. |
| L10-4-08 | Hệ số $=1+\frac{\beta^2}{\dots}\to1$. | Bất đẳng thức $\le1+\frac{\beta^2}{(1-\beta)(n+\beta)}$ dùng $m\le n-1$, nhưng trang không ghi điều này. |
| L10-4-10 | $LL^{\mathsf T}=\mathrm{diag}(2,1,\dots,1,0)$; $h^t$, $a^t$. | Phần tử $(i,k)$ của $LL^{\mathsf T}$ đếm gì. Vì sao trang 1 thắng (bậc ra 2). |
| L10-4-11 | $h^*=N(e_1)$, $a^*=N(L^{\mathsf T}e_1)$; $h^t_i=(\lambda_2/\lambda_1)^t$ là tốc độ trang giữa về 0. | $e_1$ chưa được định nghĩa. Với $n=1$, ghi "$\lambda_1=2$" là sai. |

**Kết luận phần kể lại:** sinh viên kể lại được *làm gì* (lập hệ, giải, so số). Họ không kể lại được *vì sao kết quả như vậy*. Mọi trực giác đã nằm ở ghi chú diễn giả, mà theo `storyboard-chung.md` §2 phần đó không lên mặt trang.

---

## 2. Kiểm trình tự NT-DSFA-14

Mạch 8 là giờ bài tập, đặt sau Tổng kết đúng theo NT-DSFA-10. Mạch không giới thiệu thuật toán mới, nên phần lớn mười bước không áp dụng. Kết quả kiểm từng điểm:

| # | Điểm kiểm | Hiện trạng | Lệch? |
|---|---|---|---|
| 1 | Vị trí giờ bài tập | Sau Tổng kết | Không lệch |
| 2 | Ứng dụng chỉ nêu một lần ở mạch 1 | Mạch 8 không nêu lại ứng dụng | Không lệch |
| 3 | Bước 4: tính chất có chứng minh | 04.8 có chứng minh mẫu số dương. 04.9 chỉ ghi "quy nạp theo $t$", lý do bị đẩy xuống ghi chú diễn giả (L10-4-10) | **Lệch:** chứng minh không có trên mặt trang. Bổ đề 04.27 (đã có trên deck) cho ngay một dòng: $h^t=N((LL^{\mathsf T})^t\mathbf 1)=N(2^t,1,\dots,1,0)$ |
| 4 | Bước 6: chạy tay gọi lại các hàm con có tên, số liệu hiện dần | L10-4-10 thực chất là chạy tay HITS, nhưng không gọi LƯỢT-UY-TÍN, LƯỢT-TRUNG-TÂM, CHUẨN-HÓA-MAX và không có fragment | **Lệch:** không thấy bước, không thấy vector trước khi chuẩn hóa |
| 5 | Bước 8: đánh giá, so sánh | Phần so các cụm bị tách đôi: L10-4-05 có 3 dòng và cột "hệ số $m/n$"; L10-4-08 có 2 dòng và cột "số hạng sau". Đề 04.8(c) đòi so với ba cụm trước | **Lệch:** không có một chỗ đánh giá chung, và đề với lời giải không khớp nhau |
| 6 | Bài toán → ví dụ → toán | 04.9 đi thẳng vào $n$ tổng quát, không có ví dụ $n$ cụ thể | **Lệch nhẹ:** nên chạy $n=5$ trước rồi mới tổng quát |
| 7 | Câu hỏi của mạch (NT33) | Mỗi bài một "Câu hỏi (Bài tập 04.k):" | Không lệch |

---

## 3. Đề xuất theo trang

### Ngân sách trang

Mạch 8 giữ nguyên **12 trang** (trần giờ bài tập là 14). Phần giảng vẫn 71/72 và không bị đụng tới. Thay đổi duy nhất về số trang:
- **Bỏ L10-4-05.** Dòng (c) của nó gộp vào L10-4-04; bảng của nó chuyển sang trang mới.
- **Thêm L10-4-12 "Bốn cụm, một thước đo"**, đặt ngay sau L10-4-08.

Tổng số trang không đổi.

### Ý chính nên lên mặt trang: hệ số khuếch đại bằng 1/(1−g)

Gọi $g$ là phần điểm rời trang đích rồi quay về trang đích. Ghi chú đã nói ý này cho dạng đơn giản: "$\beta^2y$ là phần điểm đi từ trang đích sang các trang hỗ trợ rồi quay lại sau hai bước". Tôi tính lại cho cả bốn cụm:

| Cụm | $g$ | $1/(1-g)$ | $\beta=0{,}85$ |
|---|---|---|---|
| dạng đơn giản | $\beta^2$ | $1/(1-\beta^2)$ | $g=0{,}72$, hệ số 3,60 |
| khuyên và về đích | $\beta\cdot\frac{\beta/2}{1-\beta/2}=\frac{\beta^2}{2-\beta}$ | $\frac{2-\beta}{(1-\beta)(2+\beta)}$ | $g=0{,}63$, hệ số 2,69 |
| chỉ khuyên | 0 | 1 | $g=0$, hệ số 1 |
| không liên kết ra | $\frac{\beta^2}{n-\beta m}$ | $\frac{n-\beta m}{n-\beta m-\beta^2}$ | $g\approx7{,}2\cdot10^{-10}$, hệ số ≈ 1 |

Cả bốn đều khớp với lời giải trên L10-4-02, L10-4-04 và L10-4-07. Một công thức này trả lời được mọi chỗ "vì sao" ở mục 1. Cần bổ sung nó vào lời giải trong `exercises.md` để giữ đúng nguyên tắc "ghi chú là chuẩn".

### Từng trang

**L10-4-00.** Viết lại `strand-lead` thành câu hỏi: "Đổi cách trang hỗ trợ trỏ ra, hệ số khuếch đại còn bao nhiêu? HITS dồn điểm về đâu trên chuỗi có khuyên?" Như vậy sinh viên biết vì sao làm các bài này.

**L10-4-01** (hiện 58/60):
- Đưa $y$, $p$ thành nhãn nút trên hình: "trang đích $y$", "trang hỗ trợ $p$". Bỏ dòng "$y$, $p$: PageRank trang đích, trang hỗ trợ", tiết kiệm khoảng 8 đơn vị. Giữ "$b=(1-\beta)/n$".
- Sửa (c) thành "So hệ số của $x$ với hệ số khuếch đại $1/(1-\beta^2)$", thêm khoảng 4 đơn vị. Tổng mới khoảng 54.

**L10-4-02** (hiện 20; khi thêm hình thì trần là 30):
- Thêm hình lời giải: lấy lại hình đề và gắn nhãn cạnh. Cạnh đích → hỗ trợ ghi "$\beta y/m$", khuyên ghi "$\beta p$", mũi tên dịch chuyển ghi "$b$". Vẽ thêm một mũi tên mờ từ hỗ trợ về đích, gạch chéo, nhãn "không quay về".
- Gắn `\underbrace` dưới từng số hạng của hai phương trình: "từ đích", "khuyên", "dịch chuyển". Chữ trong KaTeX không tính vào số đếm.
- Sửa (c) thành: "Hệ số của $x$ là 1; dạng đơn giản: $400/111\approx3{,}60$."
- Thêm một dòng "Trực quan.": "Không đường nào về đích, nên $g=0$." Ước khoảng 26.

**L10-4-03** (hiện 59/60):
- Thêm "**Nhắc lại:**" kèm công thức hiển thị của Hệ quả 04.13, gắn ba `\underbrace`: "từ ngoài × khuếch đại", "dịch chuyển vào hỗ trợ", "dịch chuyển vào đích".
- Bù số đếm bằng cách rút "đồ thị và ký hiệu như Bài tập 04.6" còn "ký hiệu như Bài tập 04.6".

**L10-4-04** (hiện 18):
- Nhận dòng (c) từ L10-4-05: "(c) $\beta=0{,}85=17/20$: hệ số của $x$ là $460/171\approx2{,}69$; của $m/n$ là $17/57\approx0{,}30$."
- Thêm hình nhỏ bên phải: hình đề, khuyên ghi "$\beta p/2$", cạnh về đích ghi "$\beta p/2$". Ước khoảng 28/30.
- Nếu bố cục quá chật vì có ba công thức hiển thị, bỏ hình ở trang này và giữ hình trên L10-4-12.

**L10-4-05:** bỏ (xem phần ngân sách).

**L10-4-07** (hiện 20):
- Thêm hình: các trang hỗ trợ viền nét đứt, mũi tên rải ra một đám mây "$n$ trang", nhãn "$\beta mp/n$ mỗi trang". Mũi tên từ đám mây về trang đích ghi "chỉ phần $1/n$".
- Thêm dòng "Trực quan.": "Điểm của trang hỗ trợ rải đều cho $n$ trang."
- Chuyển dòng "Mẫu số dương" sang L10-4-08. Ước khoảng 24/30.

**L10-4-08** (hiện 28):
- Thay chuỗi bất đẳng thức bằng: $g=\frac{\beta^2}{n-\beta m}\le\frac{\beta^2}{n(1-\beta)}\to0$, ghi lý do "vì $m<n$". Đặt dòng mẫu số dương ngay sau.
- Bỏ bảng hai dòng (chuyển sang L10-4-12). Giữ một dòng số: "$n=10^9$, $m=10^6$: hệ số $\approx1+7{,}2\cdot10^{-10}$."

**L10-4-12 (mới) "Bốn cụm, một thước đo":**
- Công thức hiển thị: hệ số của $x$ bằng $1/(1-g)$.
- Một dòng "Trực quan.": "$g$ là phần điểm rời trang đích rồi quay về."
- Một dòng "Kết luận.": "Trong bốn cụm, dạng đơn giản quay về nhiều nhất."
- Hình xem H1 ở mục 3. Ước 18–22/30.
- Trang này trả lời đúng đề 04.8(c), "so với ba cụm trước".

**L10-4-09:** giữ nguyên đề. Có thể ghi bậc ra dưới mỗi nút của `chuoi-co-khuyen.svg` (2, 1, …, 1, 0). Điều này không làm lộ đáp án, vì sinh viên vẫn phải tự lập $LL^{\mathsf T}$.

**L10-4-10** (hiện 11): biến thành trang chạy tay với $n=5$.
- "**Nhắc lại:**" phần tử $(i,k)$ của $LL^{\mathsf T}$ là số trang mà cả $i$ và $k$ cùng trỏ tới. Không hai trang nào có chung đích, nên ma trận là ma trận chéo, đường chéo là bậc ra.
- Bảng chạy tay. Cột: Vòng | *lượt uy tín* $a^t$ | *lượt trung tâm* $La^t$ | *chuẩn hóa* $h^t$. Các hàng:

  | Vòng | $a^t$ | $La^t$ | $h^t$ |
  |---|---|---|---|
  | 1 | (1,1,1,1,1) | (2,1,1,1,0) | (1,½,½,½,0) |
  | 2 | (1,1,½,½,½) | (2,½,½,½,0) | (1,¼,¼,¼,0) |
  | 3 | (1,1,¼,¼,¼) | (2,¼,¼,¼,0) | (1,⅛,⅛,⅛,0) |

  Tôi đã tính lại cả ba hàng. Ô bảng chỉ có số nên không tính vào số đếm.
- Dòng "Trực quan.": "Trang 1 trỏ tới hai trang, trang giữa trỏ tới một: sau mỗi vòng, trang giữa còn một nửa."
- Gắn `data-handrun="true"` và cho mỗi hàng bảng một fragment, để sửa điểm lệch 4 ở mục 2. `deck_lint` cho phép fragment trên trang có `data-handrun`. Ước khoảng 30/40.

**L10-4-11** (hiện 28):
- (b) tổng quát: thay "quy nạp theo $t$" bằng "Bổ đề 04.27: $h^t=N((LL^{\mathsf T})^t\mathbf 1)=N(2^t,1,\dots,1,0)$", rồi ghi công thức $h^t$, $a^t$.
- (c) dùng bảng `n | λ₁ | λ₂ | h* | a* | hội tụ`:

  | $n$ | $\lambda_1$ | $\lambda_2$ | $h^*$ | $a^*$ | hội tụ |
  |---|---|---|---|---|---|
  | 1 | 1 | — | (1) | (1) | ngay |
  | 2 | 2 | 0 | (1,0) | (1,1) | từ vòng 1 |
  | ≥3 | 2 | 1 | $(1,0,\dots,0)$ | $(1,1,0,\dots,0)$ | trang giữa $(1/2)^t$ |

- Định nghĩa $e_1$ ngay trên trang.
- Thêm "**Kết luận:**": "Trang giữa dương ở mọi vòng nhưng về 0 ở giới hạn."

### Hình đề xuất

- **H1 `bon-cum-mot-thuoc-do-slide.svg`** (cho L10-4-12):
  - Hàng trên có bốn sơ đồ cụm nhỏ, cùng bố cục: một trang đích và ba trang hỗ trợ. Nhãn ≤ 5 âm tiết: "dạng đơn giản", "khuyên, về đích", "chỉ khuyên", "không liên kết ra".
  - Đường quay về trang đích tô viền đậm và ghi giá trị $g$: 0,72; 0,63; 0; ≈ 0. Cụm "chỉ khuyên" không có đường quay về; cụm "không liên kết ra" có đường đi vòng qua đám mây "$n$ trang".
  - Hàng dưới là bốn cột hệ số của $x$ với $\beta=0{,}85$: 3,60; 2,69; 1; ≈ 1. Đường nét đứt ở mức 1 ghi "không khuếch đại".
  - Dùng chữ và viền để phân biệt, không chỉ dựa vào màu.
- **H2, H3, H4:** lấy lại ba hình đề, thêm lớp nhãn cạnh cho L10-4-02, L10-4-04 và L10-4-07 như mô tả ở trên.

---

## 4. Lỗi và chỗ không nhất quán nhỏ

- **L10-4-11:** "Định lý 04.28, $\lambda_1=2$ đơn" chỉ đúng khi $n\ge2$. Khi $n=1$, $LL^{\mathsf T}=(1)$ nên $\lambda_1=1$.
- **L10-4-01 và L10-4-02:** đề 04.6 không cho $\beta$, nhưng lời giải dùng $\beta=0{,}85$. Nên cho $\beta=0{,}85$ ngay trong đề (c).
- **L10-4-05:** viết "$\beta=\tfrac{17}{20}$", trong khi L10-4-03 viết "$\beta=0{,}85$". Nên thống nhất thành "$0{,}85=17/20$".
- **L10-4-06 và L10-4-08:** đề (c) yêu cầu so với ba cụm, nhưng lời giải chỉ so với một cụm.
- **L10-4-10:** quyết định "lý do xuống ghi chú diễn giả" trái với `storyboard-chung.md` §2, vốn yêu cầu ý cần cho câu hỏi của mạch phải nằm trên mặt trang.

---

## 5. Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 5,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 6,5 |
