# Nhận xét của Claude CLI (thay Codex): mạch 2 "Xếp hạng theo chủ đề: PageRank theo chủ đề", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `216ee54` cộng thay đổi chưa commit; 11 trang (lec04-s02-00, lec04-s02-01, lec04-s02-02, lec04-s02-03, lec04-s02-04, lec04-s02-05, lec04-s02-06, lec04-s02-07, lec04-s02-08, lec04-s02-09, lec04-s02-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Xếp hạng theo chủ đề: PageRank theo chủ đề" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/2

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Nhận xét mạch 2 (lec04-s02-00 → lec04-s02-10): Xếp hạng theo chủ đề, PageRank theo chủ đề — bản sau chỉnh sửa

Tôi đã đọc 11 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Mọi số trên trang tôi đều tính lại và tất cả đều đúng:
- $r^*_v=(9/35,59/210,19/105,59/210)$ và dòng kiểm hàng B;
- bốn hàng của bảng chạy tay, cùng $\Delta_0=4/5$, $\Delta_1=4/25$, $\Delta_2=8/125$;
- $\lVert r^2-r^*_v\rVert_1=8/175$;
- $K_\varepsilon=86$, vì $\ln(2\cdot10^8)/\ln1{,}25\approx85{,}7$;
- $86(5n+\ell)\approx1{,}3\cdot10^{12}$.

**Tóm tắt.** Bản này chỉ sửa ít so với nhận xét trước. Chỗ sửa rõ nhất là câu "Trực quan" ở lec04-s02-08: nay trang đã nói vì sao phép lặp co hệ số β. Hai chỗ khác được sửa một phần: thêm chữ "quá chậm" ở lec04-s02-09, và lec04-s02-05 có thêm phần chạy vòng 1 theo các hàm con. Phần lớn đề xuất về hình, về trình tự (tính duy nhất, chứng minh co) và về hai trang gần trống (lec04-s02-06, lec04-s02-10) chưa được thực hiện.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

PageRank chung cho mọi người cùng một bảng xếp hạng: A đứng đầu, B, C, D bằng nhau. Người quan tâm B, D muốn B, D lên đầu, nhưng không lưu nổi một véc-tơ cho mỗi người ($8\cdot10^{18}$ byte, theo mạch 1). Phần này giữ nguyên phép lặp PageRank và chỉ đổi nơi người lướt nhảy tới: nhảy về tập chủ đề $S$. Mạch đi qua định nghĩa, tính chất giữ phân phối, mã giả, chạy tay, cài đặt, bất biến, hội tụ, chi phí, và kết luận rằng tính lúc truy vấn thì "quá chậm" ($1{,}3\cdot10^{12}$ phép toán).

- Vấn đề và cách làm rút ra được từ lec04-s02-00, lec04-s02-03 và lec04-s02-05.
- **Không rút ra được từ trang chiếu (lec04-s02-00):** thuật toán này tránh được việc lưu trữ bằng cách nào. Trang không nói "tính khi có truy vấn". Tới lec04-s02-09, chữ "Mỗi truy vấn" mới ngầm cho biết điều đó.
- **Không rút ra được từ trang chiếu (lec04-s02-09):** vì sao $1{,}3\cdot10^{12}$ phép toán là "quá chậm". Trang không quy ra thời gian (khoảng 20 phút nếu máy làm $10^9$ phép/giây). Trang cũng không so với phương án lưu trữ, và không nói bước tiếp theo là gì (tính trước theo chủ đề, mạch 3).

### 2. Thuật toán PageRank theo chủ đề

- **Ý tưởng trong một câu:** chạy PageRank như Bài 03, nhưng mỗi khi "nhảy ngẫu nhiên" thì người lướt chỉ nhảy về các trang của $S$.
- **Từng bước, kể bằng lời** (từ lec04-s02-04, lec04-s02-03):
  1. Chia đều toàn bộ điểm cho các trang của $S$; trang ngoài $S$ được 0.
  2. Mỗi vòng, cộng tổng điểm đang nằm ở các nút cụt.
  3. Mỗi trang chia đều điểm của mình cho các trang nó trỏ tới.
  4. Điểm mới của một trang gồm ba phần:
     - phần nhận theo liên kết, nhân β;
     - phần bù nút cụt chia đều cho mọi trang;
     - phần $1-\beta$ chia đều cho các trang của $S$.
  5. Đo tổng chênh lệch giữa điểm mới và điểm cũ. Dừng khi chênh lệch đủ nhỏ, hoặc khi đã chạy đủ $K$ vòng.
- **Vì sao giải được vấn đề:** mỗi vòng B, D được bơm thêm 1/10, A, C không được thêm gì. Các trang mà B, D trỏ tới nhận lại phần điểm đó qua liên kết. Kết quả B, D đạt 0,281, vượt A (0,257) và C (0,181). Ý này rút ra được từ lec04-s02-03 và từ bảng ở lec04-s02-05.
- **Khác Bài 03 ở đâu:** khởi tạo $r\leftarrow v$ thay cho $r\leftarrow u$, và phần dịch chuyển là $(1-\beta)v_i$ thay cho $(1-\beta)/n$. Hai chỗ khác được đóng khung vàng ở lec04-s02-04 và tô màu ở lec04-s02-03.

**Chỗ chưa kể lại được:**
- **lec04-s02-01.** Các số $r^*_v=(9/35,\dots)$ được cho sẵn, không nói lấy từ đâu (giải hệ phương trình hay lặp). Sinh viên chỉ kiểm lại được hàng B. Trang cũng không nhắc rằng đây đúng là các số 0,257/0,281/0,181 đã gặp ở lec04-s01-07.
- **lec04-s02-05.** Hình dùng ba lớp màu mà chú giải chỉ có hai:
  - cạnh nâu đậm B→A, C→A (dùng để tính $z_{\mathrm A}$);
  - cạnh tô be vào B và vào C, kèm nhãn "cùng nguồn vào";
  - vòng nâu quanh B và C.

  Sinh viên phải tự đoán rằng B và C cùng nhận từ A (×1/3) và D (×1/2), nên phần liên kết của B bằng đúng điểm của C. Nhãn "B hơn 1/10" cũng không nói hơn ai. Màu nâu đậm lại gần với màu cam của nhánh dịch chuyển, nên dễ đọc nhầm.
- **lec04-s02-05.** Không có câu nào giải thích vì sao bảng gộp được cột "B = D" (hai trang đối xứng và bắt đầu bằng nhau).
- **lec04-s02-03.** Nhãn "×1/3", "×1/2" là tỉ lệ chưa nhân β, còn "+1/10" đã nhân $1-\beta$. Sinh viên tính theo hình rất dễ quên nhân 4/5.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $F_v(r)_i$, ba số hạng (s02-01) | (1) trang trỏ tới $i$ gửi phần điểm chia theo bậc ra, nhân β; (2) tổng điểm nút cụt nhân β, chia đều cho $n$ trang; (3) phần $1-\beta$ đổ về các trang của $S$. | Đủ. |
| $(v_S)_i$ (s02-01) | Mỗi trang của $S$ được $1/\lvert S\rvert$, các trang khác được 0. | Đủ. |
| $r^*_{v,\mathrm B}=\dots=59/210$ (s02-01) | Điểm của B = (phần từ A + phần từ D)·β + 0 + 1/10. | Không nói các số $r^*_v$ lấy từ đâu (xem trên). |
| $\sum_iF_v(r)_i=1$ (s02-02) | Liên kết và nút cụt cùng chuyển đi β phần của tổng điểm; dịch chuyển góp $1-\beta$; tổng vẫn bằng 1. | Đủ, nhờ câu "mỗi trang, cả nút cụt, gửi đi β phần điểm". |
| $r'_i\leftarrow\beta z_i+\beta\delta/n+(1-\beta)v_i$ (s02-03, s02-04, s02-07) | Ba số hạng ứng với ba dòng mã giả ($z$, $e$, phần dịch chuyển); s02-07 đánh nhãn (1), (2), (3). | Đủ. |
| $\lVert r^t-r^*_v\rVert_1\le\beta^t\lVert r^0-r^*_v\rVert_1$, với $\lVert r^0-r^*_v\rVert_1\le 2$ (s02-08) | Khoảng cách tới đáp số co ít nhất β lần mỗi vòng. Lúc đầu khoảng cách không quá 2 vì đó là hai phân phối. "Khi trừ, phần dịch chuyển triệt tiêu; phần liên kết không giãn, rồi nhân β." | **Một phần.** Trang không giải thích "không giãn" là gì, cũng không nói phần nút cụt (2) có triệt tiêu hay không. Trang không chỉ ra tính duy nhất của $r^*_v$ suy ra từ đâu. |
| $\lVert r^{t+1}-r^*_v\rVert_1\le\frac{\beta}{1-\beta}\Delta_t$ (s02-08) | Sai số còn lại không vượt tổng các bước sau; mỗi bước sau ngắn hơn bước trước β lần, nên tổng không vượt $(\beta+\beta^2+\dots)\Delta_t$. | **Một phần.** Thiếu bước $\Delta_{t+1}\le\beta\Delta_t$. Nhãn "$\Delta_1\ (t=2)$" lệch chỉ số với cột "$\Delta_{t-1}$" ở s02-05. |
| $2\beta^K\le\varepsilon$, $K_\varepsilon=86$ (s02-09) | Số vòng cần để sai số chắc chắn dưới ε, với mọi $v$. Số 2 lấy từ "≤ 1+1" ở s02-08. | **Không rút ra được từ trang chiếu (lec04-s02-09):** trang không định nghĩa ε và không nói ε khác τ thế nào. Bảng ghi "τ = 10⁻⁸ … 20–23" nhưng không nói đo với những tập $S$ nào. |
| Bảng chi phí $5n+\ell$ (s02-09) | Cộng ba dòng: $2n+(n+\ell)+2n$. | Không giải thích vì sao bước dịch chuyển tốn $2n$ trong khi Bài 03 chỉ tốn $n$. |
| $86(5n+\ell)\approx1{,}3\cdot10^{12}$ (s02-09) | Số phép toán cho một truy vấn trên Web; "quá chậm". | Thiếu thang thời gian và câu nối sang mạch 3 (xem ý 1). |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Câu "Trực quan" giải thích vì sao co β | s02-08 | **Đã làm, khá tốt** | Câu mới gọi đúng hai ý của chứng minh: phần (3) triệt tiêu khi trừ, phần liên kết không làm khoảng cách tăng. Còn thiếu: "không giãn" chưa có ví dụ số; phần nút cụt (2) chưa được nhắc; câu này vẫn nằm ở trang đánh giá, sau khi $r^*_v$ đã được dùng ở s02-01 và s02-07. |
| Câu chốt nối sang mạch 3 | s02-09 | **Một phần** | Có "Mỗi truy vấn, quá chậm". Chưa có thang thời gian, chưa so với $8\cdot10^{18}$ byte, chưa có "→ mạch 3: tính trước". |
| Chạy vòng 1 theo các hàm con | s02-05 | **Một phần** | Có dòng "chia điểm, dịch chuyển; δ = 0, e = 0" cùng $z_{\mathrm A}$, $z_{\mathrm B}$, $r^1_{\mathrm A}$, $r^1_{\mathrm B}$. Chưa nói ý quan trọng nhất: **$z=1/4$ ở cả bốn trang**, tức chỉ riêng phần dịch chuyển tạo ra khác biệt. |
| Kết luận đối chiếu bài toán ở lượt bấm cuối | s02-05 | **Một phần** | Hai ô 0,281 và 0,321 được viền đậm. Chưa có câu "B, D lên đầu; PageRank chung thì A đầu". |
| Hình nhỏ đồ thị và tô ba màu cho $F_v$; tách hai lượt bấm; chú thích "duy nhất: xem …" | s02-01 | Chưa làm | $F_v$ vẫn một màu, trong khi s02-03 đã tô xanh/cam. |
| Trang tính chất "co β, duy nhất" ngay sau s02-02 | (mới) | Chưa làm | Đây là lệch trình tự chính (xem phần sau). |
| Nhãn cạnh nhân β; "+1/10 = (1−β)·½"; so với PageRank chung (+1/20 mỗi trang) | s02-03 | Chưa làm | |
| Nhãn (1), (2), (3) trong mã giả; chú thích khung | s02-04 | Chưa làm | Chấp nhận được, vì s02-07 đã đánh nhãn. |
| Biểu đồ cột chồng; lý do gộp "B = D"; đổi tiêu đề cột Δ; ghi thời điểm cho nhãn trên hình | s02-05 | Chưa làm | Hình ở trạng thái cuối vẫn trộn ô $r^0$ (0, 1/2) với nhãn vòng 1 ($z_{\mathrm A}$, "không +1/10"). |
| Gộp s02-06 và s02-07; ví dụ số cho từng lỗi; lưu $v$ thưa | s02-06, s02-07 | Chưa làm | s02-06 vẫn chỉ có ba dòng; s02-07 vẫn lặp phần "Hệ quả" của s02-02. |
| Ghi rõ bước $\Delta_{t+1}\le\beta\Delta_t$; biểu đồ sai số | s02-08 | Chưa làm | |
| Định nghĩa ε; nói "20–23" đo trên tập nào; lý do $2n$; ví dụ trường hợp tốt nhất | s02-09 | Chưa làm | |
| Hình đồ thị, gợi ý, dạng đáp số cho bài tập | s02-10 | Chưa làm | Trang vẫn gần trống. |

**Đánh giá chung:** khoảng 1 đề xuất làm tốt, 3 đề xuất làm một phần, khoảng 10 đề xuất chưa làm. Những gì đã sửa đều đi đúng hướng nhưng còn dừng ở chữ. Chưa có hình mới nào và chưa có thay đổi trình tự nào.

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | s01-06, s01-07, s01-12; s02-00 nhắc lại | ✓ Ứng dụng chỉ nêu một lần, ở mạch 1, đúng quy tắc. s02-00 chưa nói chiến lược "tính khi truy vấn" nên cái kết ở s02-09 thiếu điểm tựa. |
| Định nghĩa | s02-01 | ✓ Nhưng **lệch 1:** gọi "$r^*_v$ là điểm cố định" (ngầm hiểu là duy nhất) trước khi chứng minh; câu "Trực quan" (ý tưởng) cũng đứng trước phần tính chất. |
| Tính chất của bài toán, có chứng minh | s02-02 | ✓ Giữ phân phối, có chứng minh. **Lệch 2:** tính duy nhất và tính co β, vốn là tính chất của bài toán, nằm ở s02-08 (phần đánh giá) và chỉ có câu trực quan, không có chứng minh. |
| Ý tưởng | s02-03 | ✓ |
| Mã giả, hàm con có tên | s02-04 | ✓ Gọi lại TỔNG-NÚT-CỤT, MỘT-VÒNG, ĐỘ-THAY-ĐỔI; dòng "Nhắc lại" là vòng rút gọn hợp lý cho thuật toán phụ. |
| Chạy tay ngay sau mã giả, hiện dần | s02-05 | ✓ Có 5 lượt bấm, hình 4 lớp, câu hỏi trước lời giải. **Lệch nhỏ:** trạng thái cuối của hình trộn $r^0$ với vòng 1; số hạng nút cụt (2) không bao giờ được chạy thử vì $\delta=0$. |
| Cài đặt, không có mã | s02-06 | ✓ Không có mã. Trang mỏng, các lỗi không có số minh họa. |
| Đánh giá: bất biến | s02-07 | ✓ Đủ khởi tạo, duy trì, kết thúc. Nhưng lặp gần nguyên văn phần "Hệ quả" của s02-02. |
| Đánh giá: hội tụ, thời gian, bộ nhớ, tốt nhất/xấu nhất/trung bình | s02-08, s02-09 | **Lệch 3:** thiếu trường hợp trung bình. "Đo trên bốn trang" là một trường hợp cụ thể, không phải trung bình. Trường hợp tốt nhất không có ví dụ. |
| Cải tiến | mạch 3 | Chấp nhận được. **Lệch 4:** câu nối mới có một nửa ("quá chậm"), chưa trỏ sang mạch 3. |
| Bài tập cuối mạch | s02-10 | ✓ Có, nhưng không hình, không gợi ý. |

---

## Vấn đề và đề xuất theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1: tính chất co và tính duy nhất có chứng minh, đặt đúng chỗ

**Trang mới "F_v co hệ số β", ngay sau lec04-s02-02.**
- **Mệnh đề:** $\lVert F_v(r)-F_v(r')\rVert_1\le\beta\lVert r-r'\rVert_1$. **Hệ quả:** $r^*_v$ duy nhất, vì nếu có hai điểm cố định thì khoảng cách $d$ giữa chúng thỏa $d\le\beta d$, nên $d=0$.
- **Chứng minh bằng lời, hiện theo 3 lượt bấm:**
  1. Phần (3) giống nhau ở hai vế nên triệt tiêu.
  2. Phần (1)+(2) là "mỗi trang gửi hết điểm đi" (theo liên kết, hoặc chia đều nếu là nút cụt). Đem gửi phần chênh lệch $r-r'$ (có thể âm) theo cách đó: số dương và số âm gặp nhau ở cùng một trang thì bù trừ, nên tổng trị tuyệt đối không tăng.
  3. Nhân β.
- **Hình đề xuất, số liệu từ đồ thị bốn trang:**
  - Hai hàng cột: $v=(0,\tfrac12,0,\tfrac12)$ và $u=(\tfrac14,\tfrac14,\tfrac14,\tfrac14)$. Hiệu $d=(-\tfrac14,+\tfrac14,-\tfrac14,+\tfrac14)$, tổng trị tuyệt đối bằng 1.
  - Đẩy $d$ theo liên kết; cạnh mang số âm tô đỏ, cạnh mang số dương tô xanh. Kết quả: $(-\tfrac18,+\tfrac1{24},+\tfrac1{24},+\tfrac1{24})$, tổng trị tuyệt đối $\tfrac14$. Nhãn ở B, C, D: "−1/12 gặp +1/8: bù trừ".
  - Nhân $\tfrac45$ được $\tfrac15$. Kiểm lại: $\lVert F_v(v)-F_v(u)\rVert_1=\tfrac15\le\tfrac45\cdot1$.
  - Một ô cam "+1/10 ở B, D: có ở cả hai, gạch đi khi trừ".
- Sau khi thêm trang này, **lec04-s02-08** chỉ còn phần đánh giá: tốc độ hội tụ và luật dừng. Câu "Trực quan" hiện có ở s02-08 chuyển lên trang mới làm câu kết.

### Ưu tiên 2: lec04-s02-05, làm rõ cơ chế ngay trong ví dụ (không thêm trang)

- **Kế hoạch lượt bấm:**
  1. Hàng 0, hình chỉ có các ô $r^0$.
  2. Vòng 1, trang A: chỉ sáng hai cạnh B→A, C→A; ghi $z_{\mathrm A}=\tfrac14$, nhân $\tfrac45$ được $\tfrac15$; hiện lời giải (b).
  3. Vòng 1, B và C: sáng cạnh vào B và vào C, ghi rõ "B, C cùng nhận A×1/3, D×1/2". Ghi $z_{\mathrm B}=z_{\mathrm C}=\tfrac14$ và thêm câu "**$z=\tfrac14$ ở cả bốn trang**: chỉ phần cam tạo khác biệt".
  4. Các hàng 2, 3.
  5. Hàng $r^*_v$ và hàng PageRank chung, cùng câu kết "B, D lên đầu; PageRank chung thì A đầu".
- **Đổi màu** cạnh dùng để tính $z_{\mathrm A}$ sang một màu không lẫn với cam dịch chuyển, và thêm chú giải cho lớp tô be "cùng nguồn vào".
- **Thêm một cột "B − C"** trong bảng, giá trị 1/10 ở mọi hàng ($3/10-1/5$, $41/150-26/150$, $71/250-46/250$, $0{,}281-0{,}181$). Đây là bằng chứng bằng số cho nhãn "B hơn 1/10".
- **Ở lượt bấm cuối, thay hai dòng công thức dưới đáy bằng biểu đồ cột chồng $r^*_v$:**
  - A: 0,257, toàn xanh (liên kết);
  - B = D: 0,181 xanh + 0,100 cam;
  - C: 0,181 xanh.
  - Nhãn: "phần xanh của B = điểm của C".

  Các công thức $z_{\mathrm A}$, $z_{\mathrm B}$ khi đó chuyển vào lượt bấm 2–3, gắn ngay trên hình.
- Ghi "B = D: đối xứng, cùng khởi đầu 1/2". Đổi tiêu đề cột "$\Delta_{t-1}$" thành "$\lVert r^t-r^{t-1}\rVert_1$".

### Ưu tiên 3: lec04-s02-09, khép lại ý đồ

- Thêm dòng **"ε: sai số muốn bảo đảm với mọi $v$; τ: ngưỡng dừng theo Δ"**.
- Câu chốt: "$1{,}3\cdot10^{12}$ phép toán ≈ 20 phút một truy vấn (giả sử $10^9$ phép/giây). Tránh được $8\cdot10^{18}$ byte nhưng quá chậm, nên mạch 3 tính trước theo chủ đề." Có thể thêm hình nhỏ hai cột "lưu từng người / tính khi hỏi"; lec04-s03-01 sẽ thêm cột thứ ba.
- **Trường hợp tốt nhất, cho ví dụ cụ thể:** nếu $v$ là phân phối dừng của bước đi theo liên kết thì $\Delta_0=0$. Trên đồ thị bốn trang, $v=(\tfrac13,\tfrac29,\tfrac29,\tfrac29)$ cho $F_v(v)=v$.
- Ghi rõ "20–23" đo với những tập $S$ nào. Trường hợp trung bình: nói thẳng là chưa có cận tốt hơn trường hợp xấu nhất, và số đo chỉ minh họa.
- Thêm một dòng lý do cho "2n (Bài 03: n)": thêm phép nhân $(1-\beta)v_i$ ở mỗi trang.

### Ưu tiên 4: lec04-s02-08, nối với điểm dừng của ví dụ

- Ghi bước $\Delta_{t+1}\le\beta\Delta_t$ (áp dụng tính co cho $r^{t+1}$ và $r^t$) trước bất đẳng thức $\frac{\beta}{1-\beta}\Delta_t$.
- **Thay ví dụ $r^2$ bằng đúng điểm dừng ở s02-05:** $\Delta_2=8/125\le\tau$ bảo đảm $\lVert r^3-r^*_v\rVert_1\le4\cdot8/125=0{,}256$; thực tế $16/875\approx0{,}018$.
- **Hình đề xuất, thang log, $t=0..3$:**
  - sai số thật: 0,876 → 0,114 → 0,046 → 0,018;
  - đường cận $\beta^t\cdot0{,}876$;
  - các điểm cận $4\Delta_{t-1}$: 3,2; 0,64; 0,256.
  - Chú thích: "cận đúng với mọi $v$; ở ví dụ này cận lỏng".

### Ưu tiên 5: các trang còn lại

- **lec04-s02-01.**
  - Tô ba số hạng của $F_v$ cùng màu với s02-03: (1) xanh, (2) xám, (3) cam.
  - Ghi $r^*_v\approx(0{,}257;0{,}281;0{,}181;0{,}281)$, "đã gặp ở s01-07; nghiệm duy nhất, chứng minh ở trang sau; tính bằng phép lặp ở s02-05".
  - Bỏ câu "Trực quan. Người lướt nhảy về S" (s02-03 đã nói ý này), hoặc thay bằng hình nhỏ đồ thị bốn trang có B, D viền đôi.
- **lec04-s02-03.** Sửa chú giải thành "nhánh β: theo liên kết, nhân 4/5" và "+1/10 = (1 − β)·½". Thêm một dòng so sánh: "PageRank chung: mỗi trang +1/20; theo chủ đề: B, D +1/10, A, C +0".
- **lec04-s02-06 + lec04-s02-07 → gộp thành "Cài đặt và bất biến"**, dạng bảng lỗi | phần bất biến bị phá | số minh họa:
  - quên chia $\lvert S\rvert$ → phá "là phân phối": $v=(0,1,0,1)$ cho tổng bằng 2 ở mọi vòng;
  - ghi đè $r$ giữa vòng → phá "$r^{t+1}=F_v(r^t)$": cập nhật A trước thì $r_{\mathrm B}=\tfrac45(\tfrac1{15}+\tfrac14)+\tfrac1{10}=\tfrac{53}{150}\ne\tfrac3{10}$;
  - $v$ thiếu trang → phá bước khởi tạo.

  Thêm dòng "lưu $v$ thưa: chỉ $\lvert S\rvert$ phần tử khác 0". Phần $r^0=v$, $r^{t+1}=F_v(r^t)$ chỉ cần ghi "theo s02-02".
- **lec04-s02-10.** Thêm hình nhỏ đồ thị bốn trang với A viền đôi và ô cam "+1/5 vào A". Gợi ý: "B, C, D có đối xứng không? Đáp số: bốn phân số, tổng bằng 1". Có thể thêm câu "kết quả dùng lại ở Bài tập 04.2". Lưu ý: lec04-s03-08 đã công bố $r^*_{\{\mathrm A\}}=(3/7,4/21,4/21,4/21)$, nên nếu bài tập được giao về nhà, đáp số đã lộ ngay ở mạch sau.
- **lec04-s02-00.** Thêm vài chữ vào dòng dẫn: "… mà không lưu sẵn véc-tơ cho mỗi người: **tính khi truy vấn**". Như vậy cái kết "quá chậm" ở s02-09 có điểm tựa.

---

## Cân đối trang (trần 72 trang, NT-DSFA-16)

Theo `cac-mach-khac.md`, mạch 1–7 có 12 + 11 + 9 + 12 + 8 + 12 + 8 = **72 trang**. Như vậy phần giảng đã chạm trần (tôi giả định mạch 8, bài tập trên lớp, không tính vào phần giảng). Mọi trang thêm phải được bù ngay trong mạch này.

| Thay đổi | Số trang |
|---|---|
| Thêm trang "F_v co hệ số β, $r^*_v$ duy nhất" sau s02-02 | +1 |
| Gộp s02-06 và s02-07 thành "Cài đặt và bất biến" | −1 |
| Mọi đề xuất khác: sửa trong trang hiện có, dùng lượt bấm (biểu đồ cột chồng thay hai dòng công thức ở s02-05) | 0 |
| **Tổng mạch 2** | **11 → 11** |

---

## Chấm điểm

Mục Kể lại như sinh viên còn chỗ không rút ra được từ mặt trang: chiến lược và cái kết của ý đồ (s02-00, s02-09), nguồn gốc $r^*_v$ (s02-01), các lớp hình ở s02-05, ε và τ (s02-09). Ý 3 cũng chưa kể lại đầy đủ được. Vì vậy ba tiêu chí có điều kiện đều dưới 9. So với bản trước, chỉ "Cân bằng trực giác–chứng minh" tăng, nhờ câu "Trực quan" mới ở s02-08.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
