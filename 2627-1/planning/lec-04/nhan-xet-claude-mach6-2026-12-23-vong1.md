# Nhận xét của Claude CLI (thay Codex): mạch 6 "Xếp hạng theo hai vai trò: HITS", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d3e7583` cộng thay đổi chưa commit; 12 trang (lec04-s06-00, lec04-s06-01, lec04-s06-02, lec04-s06-03, lec04-s06-04, lec04-s06-05, lec04-s06-06, lec04-s06-07, lec04-s06-08, lec04-s06-09, lec04-s06-10, lec04-s06-11).
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Xếp hạng theo hai vai trò: HITS" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/6

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec04-s06-00, lec04-s06-01, lec04-s06-02, lec04-s06-03, lec04-s06-04, lec04-s06-05, lec04-s06-06, lec04-s06-07, lec04-s06-08, lec04-s06-09, lec04-s06-10, lec04-s06-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec04-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét mạch 6 (lec04-s06-00 … lec04-s06-11): Xếp hạng theo hai vai trò: HITS

## Kể lại như sinh viên

*(Chỉ dựa trên ảnh và chữ trên 12 trang của mạch này, cộng với những gì đã học ở các mạch trước.)*

### 1. Ý đồ của phần này

Ba phương pháp trước (PageRank chung, PageRank theo chủ đề, TrustRank) chỉ cho mỗi trang một điểm. HITS cho mỗi trang hai điểm. Điểm trung tâm nói trang đó trỏ tới những trang tốt đến đâu. Điểm uy tín nói trang đó được những trang trung tâm tốt trỏ tới đến đâu. Hai điểm được tính từ nhau nên phải lặp. Mạch đi theo trình tự: ma trận kề → lặp không chia thì số tăng vọt → định nghĩa có chuẩn hóa → so với PageRank → mã giả → chạy tay hai vòng → cài đặt → tính đúng (hai lượt bằng một lần nhân với $LL^{\mathsf T}$) → giới hạn là véc-tơ riêng → chi phí → bài tập.

- **Vì sao cần hai điểm thay cho một: không rút ra được từ trang chiếu (lec04-s06-00).** Trang chỉ ghi "HITS cho mỗi trang hai". Ý "PageRank gộp hai vai trò; trang danh mục ít nội dung nhưng dẫn đường tốt" chỉ có ở lec04-s01-10. Mạch 6 không nhắc lại.
- **HITS chạy trên đồ thị nào (cả Web hay đồ thị con theo truy vấn): không rút ra được từ trang chiếu (lec04-s06-04).** Đầu vào chỉ ghi "$G$ có ít nhất một liên kết". Điều này quyết định cách đọc $n$, $\ell$ trong chi phí ở lec04-s06-10.

### 2. Các phương pháp

**(a) Lặp không chia (lec04-s06-01)**
- *Ý tưởng:* lặp lại vòng 1 của lec04-s01-11, cộng điểm qua liên kết mà không chia.
- *Từng bước:* mọi trang bắt đầu với điểm trung tâm 1. Mỗi trang cộng điểm trung tâm của các trang trỏ tới nó để ra điểm uy tín. Mỗi trang cộng điểm uy tín của các trang nó trỏ tới để ra điểm trung tâm mới. Lặp lại.
- *Kết quả:* điểm của A tăng vọt (6 → 29 → 139), nhưng tỉ lệ B/A và D/A ổn định dần về 0,358 và 0,717.
- *Bài học sinh viên rút ra được:* chỉ tỉ lệ là có nghĩa. Câu chốt "nên chỉ cần giữ tỉ lệ, tức là chia" không có trên trang; sinh viên phải tự suy.

**(b) HITS (lec04-s06-02 … s06-06)**
- *Ý tưởng:* làm như (a) nhưng sau mỗi lượt chia cho số lớn nhất, để trang đứng đầu luôn có điểm 1.
- *Từng bước:*
  1. Mọi trang có điểm trung tâm 1.
  2. Lượt uy tín: mỗi liên kết đẩy nguyên điểm trung tâm của trang nguồn sang uy tín của trang đích. Chia cả véc-tơ cho số lớn nhất.
  3. Lượt trung tâm: mỗi trang cộng uy tín mới của các trang nó trỏ tới. Lại chia cho số lớn nhất.
  4. Đo thay đổi lớn nhất của điểm trung tâm so với vòng trước. Nếu không quá ngưỡng thì dừng, nếu không thì quay lại bước 2.
- *Vì sao giải được vấn đề:* sinh viên kể được "trang trỏ tới nhiều trang uy tín thì thành trung tâm, và ngược lại". Lý do phép lặp dừng ở một cặp duy nhất phải chờ tới lec04-s06-09.
- *Khác PageRank (bảng lec04-s06-03):* có hai véc-tơ thay vì một; điểm đi qua cạnh nguyên vẹn chứ không chia theo bậc ra; chuẩn hóa bằng số lớn nhất chứ không giữ tổng bằng 1.
  - **Vì sao không chia theo bậc ra, và vì sao không có dịch chuyển $1-\beta$: không rút ra được từ trang chiếu (lec04-s06-03).**
  - **Hình $i, j, k$ với dải "h_k tới h_i" và nhãn "k, i cùng trỏ j" muốn nói gì: không rút ra được từ trang chiếu (lec04-s06-03).** Sau khi đọc lec04-s06-08 sinh viên mới đoán ra: hình nói rằng hai lượt gộp lại thì trung tâm của $k$ góp vào trung tâm của $i$ qua đích chung $j$. Hai trang không có mũi tên nối nhau.
- *Ví dụ chạy tay:* kể lại được trọn hai vòng từ bảng ở lec04-s06-05 và s06-06.
  - **Vì sao $h_{\mathrm C}$ giảm dần về 0: chỉ rút ra được một phần (lec04-s06-06).** Lời giải nói "không chia, $h_{\mathrm C}$ luôn bằng 1, còn $h_{\mathrm A}$ tăng". Lý do $h_{\mathrm C}$ không chia vẫn đứng yên ở 1 thì trang không nói: C chỉ trỏ E, E chỉ được C trỏ, nên cặp C–E tự nuôi nhau với hệ số 1.

**(c) HITS là lặp lũy thừa trên $LL^{\mathsf T}$ (lec04-s06-08, s06-09)**
- *Ý tưởng:* hai lượt gộp lại đúng bằng nhân véc-tơ trung tâm với $LL^{\mathsf T}$ rồi chuẩn hóa. Vì vậy HITS là phép lặp lũy thừa, và hội tụ về véc-tơ riêng của trị riêng lớn nhất.
- *Từng bước:* tách véc-tơ toàn 1 thành các phần theo véc-tơ riêng. Mỗi vòng, phần thứ $i$ bị nhân với $\lambda_i$. Sau khi chia, chỉ còn phần của $\lambda_1$.
- **"Lặp lũy thừa" là gì: trang dùng như đã biết, không nhắc lại (lec04-s06-00, s06-08).**

### 3. Các công thức chính

| Công thức | Kể bằng lời | Trạng thái |
|---|---|---|
| $L_{ij}=1$ khi $i\to j$ (lec04-s06-01) | Hàng $i$ ghi các trang $i$ trỏ tới; cột $j$ ghi các trang trỏ tới $j$. Hình tô "hàng A" và "cột B" | Kể được |
| $a=N(L^{\mathsf T}h)$ (lec04-s06-02) | (1) uy tín của mỗi trang = tổng trung tâm các trang nguồn trỏ tới nó; (3) chia cho số lớn nhất | Kể được |
| $h=N(La)$ | (2) trung tâm = tổng uy tín các trang đích | Kể được |
| $N(cz)=N(z)$ | Nhân cả véc-tơ với một số dương thì sau chuẩn hóa không đổi | Kể được công thức. **Dùng để làm gì thì không rút ra được từ trang chiếu (lec04-s06-02)**; phải đến lec04-s06-07, s06-08 mới thấy |
| $(a^*,h^*)=\lim(a^t,h^t)$ | Giới hạn của phép lặp | **Không rút ra được từ trang chiếu (lec04-s06-02):** $a^t$, $h^t$ chưa được định nghĩa (lặp nào? khởi tạo gì?) |
| $\Delta=\max_i\lvert h'_i-h_i\rvert$ (lec04-s06-04, s06-06) | Thay đổi lớn nhất của một trang giữa hai vòng | Kể được |
| $h^t=N((LL^{\mathsf T})^th^0)$ (lec04-s06-08) | Trung tâm sau $t$ vòng = nhân véc-tơ 1 với $LL^{\mathsf T}$ $t$ lần rồi chia cho số lớn nhất | Kể được. **Ô $(i,k)$ của $LL^{\mathsf T}$ đo gì chỉ có một chú thích "(1) A, D cùng trỏ B, C"; đường chéo = bậc ra thì không rút ra được (lec04-s06-08)** |
| $\mathbf 1=\sum\gamma_i\psi_i$ và (2), (3) (lec04-s06-09) | Tách véc-tơ 1 theo véc-tơ riêng; phần thứ $i$ bị nhân với $(\lambda_i/\lambda_1)^t$ nên co về 0 | Một phần. **Không rút ra được từ trang chiếu (lec04-s06-09):** vì sao các $\psi_i$ tách được véc-tơ 1, vì sao $\gamma_1\ne0$, vì sao mọi $\lambda_i\ge0$. Nhãn "(2) phần còn lại" đọc ngược nghĩa: đây là phần *được giữ lại* |
| $\nu^2-5\nu+1=0$, $\lambda_1\approx4{,}791\approx139/29$ | Thế $h_{\mathrm B}$, $h_{\mathrm D}$ vào hàng A | **Không rút ra được từ trang chiếu (lec04-s06-09):** phương trình hàng A không có trên trang; vì sao $139/29$ xấp xỉ $\lambda_1$ cũng không được giải thích |
| $\mathrm{tr}(LL^{\mathsf T})_{\mathrm{ABD}}=7=5+\lambda_2$ | — | **Không rút ra được từ trang chiếu (lec04-s06-09):** chỉ số ABD, "vết = tổng trị riêng", và số 5 (tổng hai nghiệm theo Viète) đều không được giải thích |
| $(1,1,1,1)\mapsto(1,0,1,0)$ (lec04-s06-09) | Giới hạn phụ thuộc điểm xuất phát | **Không rút ra được từ trang chiếu (lec04-s06-09):** "↦" là gì; vì sao B, D về 0; vì sao $\lambda_1=\lambda_2$ thì giữ nguyên tỉ lệ A:C |
| $K(8n+2\ell)$, sai số nhân $\lambda_2/\lambda_1$ (lec04-s06-10) | Chi phí $K$ vòng; mỗi vòng sai số co lại khoảng 0,41 lần | Kể được. **"Δ không cho cận" nghĩa là gì: không rút ra được từ trang chiếu (lec04-s06-10)**; nó cần so với cận $\frac{\beta}{1-\beta}\Delta_t$ của lec04-s02-08 |

---

## Điểm mạnh

- Cùng một đồ thị năm trang của lec04-s01-11 chạy suốt mạch. Bộ số $(6,3,1,4,0)\to(29,12,1,20,0)\to(139,\ldots)$ xuất hiện lại khớp nhau ở lec04-s06-01, s06-05 (nhãn $h^1=(6,3,1,4,0)/6$), s06-06 ($1/139$) và s06-08 ($LL^{\mathsf T}\mathbf 1$). Đây là sợi chỉ ví dụ–toán rất tốt.
- Mã giả (lec04-s06-04) có đủ bốn hàm con có tên và được gọi lại. Ngay sau là hai trang chạy tay với các hàng hiện theo lượt bấm, đúng quy tắc.
- Câu hỏi về $h_{\mathrm C}$ (đặt ở lec04-s06-05, giải ở s06-06) gây tò mò thật và nối được với $LL^{\mathsf T}$.
- Biểu đồ sai số ở lec04-s06-10 cho thấy tỉ số $\lambda_2/\lambda_1$ bằng số đo thật trên ví dụ.

---

## Lệch trình tự NT-DSFA-14

| Bước chuẩn | Hiện trạng | Lệch |
|---|---|---|
| Bài toán → ví dụ → ứng dụng | Có ở mạch 1 (lec04-s01-10, s01-11, s01-12) | Không lệch. Nhưng mạch 6 không nhắc lại nghĩa của hai vai trò (lec04-s06-00) |
| Tính chất bài toán (có chứng minh) | Tính chất "nghiệm là véc-tơ riêng của $LL^{\mathsf T}$" và "nghiệm có thể không duy nhất" nằm ở lec04-s06-09, sau tính đúng | **Lệch:** tính chất bài toán bị đẩy về phần đánh giá. Đồng thời lec04-s06-02 dùng $\lim(a^t,h^t)$ trước khi có thuật toán (tham chiếu tới trước) |
| Định nghĩa bài toán trước ý tưởng | lec04-s06-01 (vì sao phải chia, tức là ý tưởng) đứng trước định nghĩa lec04-s06-02; ý tưởng còn lại ở lec04-s06-03 | **Lệch nhẹ:** ý tưởng bị tách làm hai, định nghĩa chen giữa |
| Mã giả + ví dụ chạy tay ngay sau | lec04-s06-04 → s06-05, s06-06 | Gần đúng. **Lệch:** vòng 1 (lec04-s06-05) bỏ bước "đo thay đổi" của mã giả; $\Delta_0$ lại xuất hiện ở hàng đầu của vòng 2 (lec04-s06-06) |
| Cài đặt (không có mã) | lec04-s06-07 | Đúng chỗ. Nội dung mỏng (3 ý, hơn nửa trang trống) |
| Đánh giá: bất biến | lec04-s06-08 | Có. **Lệch:** Mệnh đề "CHUẨN-HÓA-MAX chia cho số dương" không có chứng minh |
| Đánh giá: thời gian, bộ nhớ | lec04-s06-10 | Có |
| Đánh giá: tốt nhất, xấu nhất, trung bình | Chỉ có "Tốt khi $\lambda_2\ll\lambda_1$, xấu khi $\lambda_2\approx\lambda_1$" (lec04-s06-10) | **Lệch:** thiếu số vòng tốt nhất/xấu nhất/ví dụ, trong khi lec04-s02-09 và s04-08 đều có |
| Cải tiến (vòng rút gọn) | Không có | **Lệch:** trường hợp biên ở lec04-s06-09 đặt ra đúng vấn đề cần cải tiến (giới hạn tùy $h^0$) rồi bỏ lửng |
| Bài tập cuối mạch | lec04-s06-11 | Đúng |

---

## Vấn đề và đề xuất theo trang (xếp theo mức ưu tiên)

### Ưu tiên 1: định nghĩa có nhiều nghiệm ngay trên ví dụ (lec04-s06-02)

Định nghĩa ghi "tìm cặp $(a,h)$ không âm thỏa $a=N(L^{\mathsf T}h)$, $h=N(La)$". Trên chính đồ thị năm trang, cặp $h=e_{\mathrm C}=(0,0,1,0,0)$, $a=e_{\mathrm E}=(0,0,0,0,1)$ cũng thỏa:
- $L^{\mathsf T}e_{\mathrm C}=e_{\mathrm E}$, vì C chỉ trỏ E;
- $Le_{\mathrm E}=e_{\mathrm C}$, vì E chỉ được C trỏ.

Như vậy bài toán như đang viết không xác định được $(a^*,h^*)$. Sinh viên sẽ hiểu sai rằng nghiệm là duy nhất.

**Đề xuất (sửa trong trang, không thêm trang):**
- Bỏ dòng "$(a^*,h^*)=\lim_{t\to\infty}(a^t,h^t)$", vì nó tham chiếu tới thuật toán chưa dạy.
- Thay bằng phần **Tính chất**: thế $a$ vào $h$ và dùng $N(cz)=N(z)$, được $h=N(LL^{\mathsf T}h)$, tức $LL^{\mathsf T}h=\mu h$ với $\mu$ là số lớn nhất của $LL^{\mathsf T}h$. Vậy mỗi nghiệm là một véc-tơ riêng không âm của $LL^{\mathsf T}$. Chứng minh chỉ cần một dòng; đồng thời cho $N(cz)=N(z)$ một lý do để có mặt trên trang này.
- Hình nhỏ: đồ thị năm trang, khoanh hai nghiệm.
  - Nghiệm 1: cặp C–E, nhãn "$\mu=1$".
  - Nghiệm 2: cụm A, B, D, nhãn "$\mu\approx4{,}791$, $h^*=(1;\,0{,}358;\,0;\,0{,}717;\,0)$".
  - Kết luận in đậm: "HITS chọn nghiệm của trị riêng lớn nhất".
- Kiểm nghiệm theo **cả hai chiều**: $L^{\mathsf T}h^*\to a^*$ và $La^*\to h^*$. Hiện chỉ có chiều sau.

### Ưu tiên 2: thiếu lời nhắc hai vai trò và lý do có hai điểm (lec04-s06-00, s06-01)

- **lec04-s06-00:** đổi phụ đề thành "Trang danh mục ít nội dung nhưng dẫn tới trang tốt; PageRank gộp hai vai trò (lec04-s01-10). HITS tách ra: trung tâm tốt trỏ tới uy tín tốt, uy tín tốt được trung tâm tốt trỏ tới."
- **lec04-s06-01:** thêm dòng chốt dưới hai dãy tỉ lệ: "Số tăng gần ×4,8 mỗi vòng, nhưng tỉ lệ ổn định: chỉ cần giữ tỉ lệ, tức là chia cho số lớn nhất." Ghi rõ "vòng 1 (lec04-s01-11)" thay cho "như vòng 1".

### Ưu tiên 3: hình ý tưởng chưa dùng số của ví dụ (lec04-s06-03)

Hình $i, j, k$ trừu tượng; nhãn "h_k tới h_i" đứng rời ở góc phải.

**Đề xuất:** thay $i, j, k$ bằng A, D và hai đích chung B, C.
- Lượt uy tín: hai mũi tên xanh $h_{\mathrm A}\to a_{\mathrm B}$, $h_{\mathrm D}\to a_{\mathrm B}$ và tương tự cho C.
- Lượt trung tâm: mũi tên nét đứt $a_{\mathrm B}, a_{\mathrm C}\to h_{\mathrm A}$.
- Dải nền D → (B, C) → A ghi "$h_{\mathrm D}$ góp vào $h_{\mathrm A}$ với hệ số 2 = số đích chung".

Hình này báo trước ô $(LL^{\mathsf T})_{\mathrm{AD}}=2$ ở lec04-s06-08, nên chú thích "(1)" ở đó sẽ thành lời nhắc chứ không phải điều mới.

Thêm một dòng vào bảng, hàng "qua cạnh": *vì sao không chia theo bậc ra*: "trung tâm trỏ tới nhiều trang tốt thì tốt hơn, không bị pha loãng". Thêm một dòng nữa: "không có dịch chuyển $1-\beta$". Dòng sau là móc nối cho phần cải tiến.

### Ưu tiên 4: trạng thái cuối của hình chạy tay rối, ký hiệu hình không thống nhất (lec04-s06-05, s06-06)

- **lec04-s06-05:** ở trạng thái cuối, A mang hai ô "1" và "3", C mang "2", "1/2" và "h = 1/6". Hai ô "÷2", "÷3" lơ lửng không gắn vào đâu. Sinh viên xem lại slide không biết ô nào là $a$, ô nào là $h$.
  - Mỗi đỉnh nên có hai ô cố định: ô **$a$** (vàng, dưới đỉnh) và ô **$h$** (xanh, trên đỉnh). Mỗi lượt bấm *cập nhật số trong ô*, kèm nhãn nhỏ cho biết lượt đang chạy, thay vì thêm ô mới.
  - Nhãn "+1" trên cạnh chỉ hiện trong lượt của nó, sang lượt sau thì mờ đi.
- **Ký hiệu hình xung đột giữa các trang:**
  - Nét đôi ở lec04-s06-01 nghĩa là "cột B". Ở lec04-s06-05 nét đôi nghĩa là "cạnh của lượt trung tâm".
  - Viền nét đứt của E nghĩa là "không liên kết ra" (lec04-s06-01). Ở lec04-s06-06 chú giải lại ghi vòng nét đứt là "uy tín nhất", trong khi chính E vẫn viền nét đứt.
  - Đề xuất: đánh dấu "uy tín nhất" bằng vòng chấm màu (ví dụ cam), giữ nét đứt riêng cho nút cụt. Dùng một màu cho lượt uy tín và một màu cho lượt trung tâm trên mọi trang.
- **lec04-s06-05:** thêm hàng ⟨bấm 5⟩ "đo thay đổi: $\Delta_0=1$ (ở E) $>\tau=10^{-3}$, chạy tiếp" để vòng chạy tay khớp đủ bốn bước của mã giả. Hàng đầu ở lec04-s06-06 khi đó chỉ còn ghi $h^1$.
- **lec04-s06-06, lời giải:** thêm lý do: "C chỉ trỏ E, E chỉ được C trỏ: cặp C–E nhân 1 mỗi vòng, còn cụm A, B, D nhân $\lambda_1\approx4{,}79$. Nên $h_{\mathrm C}$ giảm khoảng $1/4{,}79\approx0{,}21$ lần mỗi vòng." Dữ liệu có sẵn khớp đúng: $6/29=0{,}207$, $29/139=0{,}209$. Trên hình, nhãn "chỉ tới E" có thể đổi thành "C ⇄ E: hệ số 1".

### Ưu tiên 5: tính đúng và giới hạn còn lỗ (lec04-s06-08, s06-09)

- **Mệnh đề không có chứng minh (lec04-s06-08).** Chứng minh một dòng bằng bất biến phụ: "luôn có một trang có liên kết ra với $h_i>0$".
  - Bắt đầu: $h^0=\mathbf 1$ và $\ell\ge1$.
  - Nếu $i\to j$ và $h_i>0$ thì $a_j\ge h_i>0$.
  - Trang $i$ đó lại có $h'_i\ge a_j>0$.
- **Định lý (lec04-s06-09) thiếu giả thiết trên mặt trang.** Cần ghi: "$LL^{\mathsf T}$ đối xứng, nửa xác định dương, nên các $\psi_i$ trực chuẩn và $\lambda_i\ge0$"; và "$\gamma_1=\langle\mathbf 1,\psi_1\rangle>0$ vì $\psi_1\ge0$, $\psi_1\ne0$". Đổi nhãn "(2) phần còn lại" thành "(2) phần giữ lại".
- **Thay mẹo vết khó hiểu** bằng phân tích nhân tử, có thể kiểm tay: "đa thức đặc trưng của khối A, B, D là $(\nu-2)(\nu^2-5\nu+1)$, nên $\lambda_1=\frac{5+\sqrt{21}}2\approx4{,}791$, $\lambda_2=2$. Khối C cho 1, khối E cho 0." Thêm phương trình hàng A ($3h_{\mathrm A}+h_{\mathrm B}+2h_{\mathrm D}=\nu h_{\mathrm A}$) để sinh viên thấy $\nu^2-5\nu+1$ từ đâu ra.
- **Nối ngược về lec04-s06-01:** $h_{\mathrm B}/h_{\mathrm A}=1/(\lambda_1-2)=0{,}358$ và $h_{\mathrm D}/h_{\mathrm A}=2/(\lambda_1-2)=0{,}717$. Đây đúng là hai giới hạn tỉ lệ đã thấy ở lec04-s06-01. Ghi rõ thêm "$139/29$ = tỉ số $h_{\mathrm A}$ không chia giữa vòng 3 và vòng 2". Liên kết ví dụ–toán này đang có sẵn trong số liệu nhưng chưa được nói ra.

### Ưu tiên 6: chi phí thiếu số vòng (lec04-s06-10)

Thêm các hàng sau vào bảng, theo mẫu lec04-s02-09:
- **Số vòng tốt nhất:** 1, khi $h^0=\mathbf 1$ đã là nghiệm. Ví dụ chu trình A→B→C→A: $LL^{\mathsf T}=I$, $\Delta_0=0$.
- **Ví dụ:** 7 vòng với $\tau=10^{-3}$.
- **Xấu nhất:** không có cận theo $n$, vì tùy $\lambda_2/\lambda_1$. Khi $\lambda_1=\lambda_2$, kết quả tùy $h^0$.
- **Ước lượng:** $K_\varepsilon\approx\ln(c/\varepsilon)/\ln(\lambda_1/\lambda_2)$. Trên ví dụ, từ sai số 0,023 ở vòng 3 cần thêm khoảng 4 vòng, khớp "vòng 7".

Các chỉnh sửa khác trên trang này:
- Đổi "Δ không cho cận" thành: "khác PageRank ($\frac{\beta}{1-\beta}\Delta_t$, lec04-s02-08): ở đây hệ số co $\lambda_2/\lambda_1$ chưa biết trước, nên $\Delta$ nhỏ chưa chắc sai số nhỏ."
- Trên biểu đồ, ghi trang mang sai số lớn nhất mỗi vòng (C, B, B). Thêm chú thích vì sao tỉ số từ vòng 1 sang vòng 2 là $0{,}056/0{,}167\approx0{,}34$ chứ không phải 0,41: phần của C co nhanh hơn, theo $1/\lambda_1\approx0{,}21$. Nếu không, sinh viên tự chia sẽ thấy không khớp.
- Ghi chú $n$, $\ell$ là của đồ thị con theo truy vấn (lec04-s01-10). Ở lec04-s06-04 sửa đầu vào thành "$G$: đồ thị các trang liên quan tới truy vấn".

### Ưu tiên 7: cài đặt mỏng (lec04-s06-07)

Thêm hai ý vào chỗ trống, không thêm trang:
- "Không chia thì tràn số: $h_{\mathrm A}$ nhân khoảng 4,8 mỗi vòng (lec04-s06-01)."
- "Chia cho tổng cũng được nhưng $\tau$ đổi thang đo: số trang đứng đầu không còn bằng 1."

Mã giả (lec04-s06-04) nên ghi chú hai hàm khớp công thức: LƯỢT-UY-TÍN = $L^{\mathsf T}h$, ô (1); LƯỢT-TRUNG-TÂM = $La$, ô (2). Có thể viết LƯỢT-TRUNG-TÂM cùng kiểu duyệt cạnh "với mỗi liên kết $i\to j$: $h_i\leftarrow h_i+a_j$" để khớp với chi phí $n+\ell$.

### Ưu tiên 8: thêm cải tiến rút gọn: HITS có dịch chuyển (trang mới, xem ngân sách bên dưới)

Gợi ý tiêu đề: *Cải tiến: thêm dịch chuyển để giới hạn không tùy $h^0$*.

- **Vấn đề:** chuyển trường hợp biên A→B, C→D từ lec04-s06-09 sang đây làm điểm mở đầu. $LL^{\mathsf T}=\mathrm{diag}(1,0,1,0)$, $\lambda_1=\lambda_2=1$, nên $(1,1,\tfrac12,1)\mapsto(1,0,\tfrac12,0)$.
- **Ý tưởng:** giống dịch chuyển của PageRank, cộng $\varepsilon$ vào mọi ô của $L$. Khi đó mọi ô của $L_\varepsilon L_\varepsilon^{\mathsf T}$ đều dương, nên $\lambda_1$ đơn (Perron–Frobenius) và giới hạn duy nhất. Phương án này theo tinh thần "randomized HITS" của Ng, Zheng, Jordan (2001).
- **Mã giả rút gọn:**
  - LƯỢT-UY-TÍN-ε(G, h, ε): a ← LƯỢT-UY-TÍN(G, h); S ← Σᵢ hᵢ; aⱼ ← aⱼ + εS với mọi j.
  - LƯỢT-TRUNG-TÂM-ε: làm tương tự.
  - HITS-ε là HITS với hai lời gọi được thay bằng hai hàm trên.
- **Số liệu** (tôi tự tính với $\varepsilon=0{,}1$ trên đồ thị A→B, C→D): $\lambda_1\approx1{,}534$, $\lambda_2=1$. Cả hai khởi tạo đều về $h^*\approx(1;\,0{,}193;\,1;\,0{,}193)$, với $0{,}193$ là nghiệm của $x^2+5x-1=0$.
  - Hình: hai cột "không $\varepsilon$" và "$\varepsilon=0{,}1$". Mỗi cột có hai thanh khởi tạo khác nhau. Cột trái cho hai kết quả khác nhau, cột phải cho cùng một kết quả.
- **Độ phức tạp:** mỗi lượt thêm $2n$, nên một vòng là $12n+2\ell$. Bộ nhớ vẫn $24n$ byte. Cái giá: thứ hạng bị kéo nhẹ về đều.

### Nhỏ

- **lec04-s06-11:** chỗ trống lớn. Thêm hình nhỏ đồ thị bốn trang (cùng kiểu lec04-s01-07) và một dòng gợi ý "(b) khối nào của $LL^{\mathsf T}$ tách được?".
- **lec04-s06-02:** dòng "Trực quan. Điểm này tính từ điểm kia, nên phải lặp" nên viết bằng lời của vai trò: "uy tín cần trung tâm, trung tâm cần uy tín: bắt đầu từ trung tâm bằng 1 rồi lặp."

---

## Ngân sách trang (NT-DSFA-16, trần 72)

Đếm theo `cac-mach-khac.md`, mạch 1–7 hiện có 12 + 11 + 9 + 12 + 8 + 12 + 7 = 71 trang. Mạch 8 là bài tập trên lớp. Kế hoạch dưới đây **giữ nguyên 12 trang** cho mạch 6:

| Mới | Nội dung | Nguồn |
|---|---|---|
| s06-00 | Tiêu đề, phụ đề nhắc hai vai trò | sửa |
| s06-01 | Ma trận kề, lặp không chia, câu chốt "giữ tỉ lệ" | sửa |
| s06-02 | Định nghĩa + tính chất: nghiệm là véc-tơ riêng, có hai nghiệm trên ví dụ | sửa (bỏ $\lim$) |
| s06-03 | Ý tưởng: bảng so với PageRank, hình A, D, đích chung B, C | sửa |
| s06-04 | Mã giả | sửa nhẹ |
| s06-05 | Chạy tay vòng 1 (+ đo thay đổi) | sửa |
| s06-06 | Chạy tay vòng 2 (+ lý do C–E) | sửa |
| s06-07 | Cài đặt | thêm 2 ý |
| s06-08 | **Tính đúng và giới hạn** | **gộp lec04-s06-08 + lec04-s06-09.** Giữ bất biến, chứng minh Mệnh đề, Định lý và tính $\lambda_1$, $\lambda_2$ bằng phân tích nhân tử. Thu gọn $LL^{\mathsf T}$ thành khối A, B, D cộng "C: 1, E: 0". Trường hợp biên chuyển sang trang cải tiến |
| s06-09 | Chi phí, số vòng tốt nhất/xấu nhất/ví dụ | lec04-s06-10 sửa |
| s06-10 | **Cải tiến: HITS có dịch chuyển** | **mới, dùng chỗ trống do gộp lec04-s06-08 với s06-09** |
| s06-11 | Bài tập | thêm hình |

Nếu tác giả thấy trang gộp tính đúng và giới hạn quá dày: bỏ dòng $(LL^{\mathsf T})^2\mathbf 1=(29,12,1,20,0)$ (đã có ở lec04-s06-01) và hai dòng $\nu$ (chuyển thành câu (b) của bài tập lec04-s06-11, vì bài này vốn yêu cầu giải $LL^{\mathsf T}h=\nu h$).

---

## Chấm điểm

Mục Kể lại như sinh viên chưa làm đầy đủ được chỉ từ mặt trang: thiếu lý do cần hai điểm và đồ thị đầu vào; định nghĩa nhiều nghiệm; nhiều thành phần ở lec04-s06-09, s06-10 không kể lại được. Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7 |
