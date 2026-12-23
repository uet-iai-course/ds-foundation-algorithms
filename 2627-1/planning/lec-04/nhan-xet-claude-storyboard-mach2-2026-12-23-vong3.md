# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Xếp hạng theo chủ đề: PageRank theo chủ đề", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `e399cc5` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach2-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 9,0; Hiểu trực quan thuật toán 9,0; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Xếp hạng theo chủ đề: PageRank theo chủ đề", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 2 (vòng 3): Xếp hạng theo chủ đề, PageRank theo chủ đề (`lec04-s02-00` … `s02-10`)

Mã trang giữ như vòng 2 (11 trang). Tôi đã tính lại các số mới hoặc mới chuyển chỗ, và tất cả đều đúng:
- dòng thế số hàng B ở `s02-01`: $\tfrac45\cdot\tfrac{19}{84}+\tfrac1{10}=\tfrac{59}{210}$;
- ba giá trị Δ ở `s02-05`: 4/5, 4/25, 8/125;
- hàng PageRank chung: 9/28, 19/84, 19/84;
- hiệu $r_{\mathrm B}-r_{\mathrm C}=\tfrac1{10}$ ở mọi hàng từ $t=1$, vì B và C cùng nhận từ A (×1/3) và D (×1/2);
- hậu quả "tổng thành $|S|$" khi quên chia: $r^0=v$ có tổng $|S|$, và phép lặp giữ tổng đó;
- $K_\varepsilon=\lceil\ln(2\cdot10^8)/\ln1{,}25\rceil=86$, và $86\cdot1{,}5\cdot10^{10}\approx1{,}3\cdot10^{12}$.

---

## Kể lại như sinh viên

*Tôi là sinh viên học lần đầu, chỉ đọc mục "Mặt trang" và hình dự kiến của 11 trang.*

### 1. Ý đồ của phần này

Một người quan tâm hai trang B, D muốn B, D đứng đầu, nhưng hệ thống không thể lưu sẵn một véc-tơ điểm cho mỗi người (`s02-00`). Cách giải là giữ phép lặp PageRank, chỉ cho người lướt nhảy về các trang của $S$ thay vì về mọi trang, rồi tính khi có yêu cầu (`s02-01`, `s02-03`). Phần này đi theo thứ tự: định nghĩa, tính chất giữ phân phối, ý tưởng so với Bài 03, mã giả, chạy tay, cài đặt, tính đúng, hội tụ, chi phí. Nó kết thúc ở con số khoảng $1{,}3\cdot10^{12}$ phép toán cho mỗi truy vấn (`s02-09`).

Vì sao không lưu sẵn được (con số $8\cdot10^{18}$ byte) thì tôi phải nhớ từ mạch 1. Vì sao $1{,}3\cdot10^{12}$ là vấn đề thì trang không nói ("người dùng đang chờ" chỉ ở ghi chú diễn giả). Tôi vẫn kể được phần này đi từ đâu tới đâu, nên ý 1 kể được trọn.

### 2. Thuật toán PAGERANK-THEO-CHỦ-ĐỀ (hàm con MỘT-VÒNG-THEO-CHỦ-ĐỀ)

- **Ý tưởng trong một câu.** Lặp như PageRank của Bài 03, chỉ đổi nơi nhận phần dịch chuyển: các trang của $S$ thay cho mọi trang; điểm ban đầu cũng đặt trên $S$ (`s02-03`).
- **Kể từng bước** (`s02-04`, nhờ dòng "Nhắc lại"):
  1. Đặt điểm ban đầu bằng $v$: B, D mỗi trang một nửa, A, C bằng 0.
  2. Mỗi vòng, cộng điểm đang nằm ở các nút cụt.
  3. Mỗi trang chia đều điểm của mình cho các trang nó trỏ tới; mỗi trang được một phần nhận $z$.
  4. Lấy β lần điểm nút cụt chia đều cho $n$ trang, được phần bù.
  5. Điểm mới bằng β lần phần nhận, cộng phần bù, cộng $(1-\beta)$ lần phần dịch chuyển của trang. Chỉ trang thuộc $S$ có phần dịch chuyển khác 0.
  6. Đo tổng chênh lệch so với vòng trước. Nếu không quá τ thì dừng, không thì lặp tiếp, nhiều nhất K vòng.
- **Vì sao nó giải được vấn đề.**
  - Trên hình (`s02-03`), mỗi vòng B, D nhận cố định "+1/10"; A, C không nhận phần nào. A vẫn có điểm vì nhận theo liên kết.
  - Ở `s02-05`, hàng $r^*_v$ đặt cạnh hàng PageRank chung. Tôi thấy B, D từ đồng hạng với C chuyển lên đầu.
  - Lớp hình cuối cho thấy B và C "cùng nguồn vào", nên B hơn C đúng 1/10, chính là phần dịch chuyển.
  - Khó khăn duy nhất: phải so phân số ($\tfrac{59}{210}$ với $\tfrac{19}{84}$, $\tfrac9{35}$ với $\tfrac9{28}$) mới thấy độ nghiêng. Kể được, nhưng chậm.
- **Khác Thuật toán 03.12 ở đâu.** Hai công thức chồng dọc ở `s02-03` cho thấy số hạng cuối đổi từ "chia đều cho $n$" sang "theo $v_i$", và khởi tạo $v$ thay $u$. Hai khung ở `s02-04` chỉ đúng ba dòng khác.

Ý 2 kể được trọn.

Ngoài ý 2, phần tính đúng và hội tụ còn hai chỗ hụt:
- Bất biến và ba phần khởi tạo, duy trì, kết thúc kể được (`s02-07`). Nhưng phần kết thúc dùng cận $\tfrac{\beta}{1-\beta}\tau$, mà cận này chỉ có ở trang sau (`s02-08`).
- Lý do co kể được: hai véc-tơ nhận cùng phần dịch chuyển, nên khác biệt nhân β mỗi vòng. Còn **vì sao hệ số phóng đại là $\tfrac{\beta}{1-\beta}$: không rút ra được từ trang chiếu (`s02-08`)**.

### 3. Các công thức chính

- **$F_v(r)_i$ (`s02-01`).**
  - (1) là phần nhận theo liên kết, (2) là phần bù nút cụt, (3) là phần nhảy về $S$; dòng $v_S$ cho biết mỗi trang của $S$ nhận $1/|S|$.
  - $d_j$ (bậc ra) và $\delta(r)$ (tổng điểm ở nút cụt) **không rút ra được từ trang chiếu** ở `s02-01`. Phải nhớ dòng "Ký hiệu:" ở `s01-02`, hoặc đợi dòng "Nhắc lại" của `s02-04`.
  - Dòng thế số giờ đọc được như một phép kiểm: có $r^*_v$ trước, các nhãn A → B, D → B, (2), (3) chỉ rõ từng phần. Nhưng 4/5 và 1/5 là β và $1-\beta$, mà **β không được ghi trên `s02-01`**. Hệ số 1/3, 1/2 là $1/d_{\mathrm A}$, $1/d_{\mathrm D}$, mà đồ thị chưa có trên trang này. Tôi chỉ đoán được vì đã biết đồ thị bốn trang từ Bài 03.
- **Tổng của $F_v(r)$ (`s02-02`).**
  - Số hạng (3) cho $1-\beta$: kể được.
  - Số hạng (1) + (2) cho β: dòng Trực quan "Mỗi trang gửi đi β phần điểm" giúp được. Nhưng câu không nói nút cụt gửi phần của mình qua (2), nên tôi không hiểu vì sao phải gộp (1) với (2).
  - Dòng Hệ quả nói "mọi $r^t$" khi $r^t$ chưa được định nghĩa trên mạch 2. Phép lặp $r^{t+1}=F_v(r^t)$ chỉ được viết ra ở `s02-07`.
- **Hai dòng cập nhật (`s02-03`).** Kể được đủ, nhờ hai công thức thẳng cột và màu, nét khớp hình.
- **Hai cận hội tụ (`s02-08`).**
  - $\beta^t$: mỗi vòng co β. Kể được.
  - "≤ 2": tôi biết là một chặn trên, nhưng không biết vì sao.
  - (2) "đo được mỗi vòng" kể được. Nhưng **$\Delta_t$ là chênh lệch giữa vòng nào với vòng nào thì không rút ra được từ trang chiếu**. Bảng ở `s02-05` ghi $\lVert r^t-r^{t-1}\rVert_1$, nên để kiểm dòng thế số tôi phải đoán rằng $\Delta_1$ là ô ở hàng $t=2$.
  - (1) "hệ số phóng đại": thấy có, không biết nguồn gốc (xem trên).
- **$K_\varepsilon$ và $86(5n+\ell)$ (`s02-09`).**
  - $2\beta^K\le\varepsilon$ nối thẳng với $\beta^t\cdot2$ ở `s02-08`. Kể được.
  - Bảng chỉ rõ $n$ phép thêm so với Bài 03 nằm ở hàng *phần bù*, *dịch chuyển*. Kể được.
  - Nhưng tôi dễ đặt "21 vòng" cạnh "86 vòng" như hai số cùng loại. Thực ra 21 là số vòng khi dừng theo Δ ≤ $10^{-8}$; 86 là số vòng bảo đảm sai số ≤ $10^{-8}$ mà không cần đo.

**Kết luận của vai sinh viên.** Ý 1 và ý 2 kể được trọn. Ý 3 còn bốn chỗ hụt:
1. `s02-01`: chưa ghi β; $d_j$, $\delta$ chưa giải thích trên trang.
2. `s02-02`: vai trò của nút cụt trong (1) + (2); $r^t$ chưa định nghĩa.
3. `s02-08`: nguồn gốc $\tfrac{\beta}{1-\beta}$; chỉ số của $\Delta_t$; vì sao ≤ 2.
4. `s02-09`: 21 và 86 đo hai thứ khác nhau.

---

## Đối chiếu với nhận xét vòng 2

| Đề xuất vòng 2 | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| G1.1 Hàng PageRank chung | `s02-05` | **Làm** | Tốt: mốc so sánh đã có. Nên ghi số thập phân để thấy độ nghiêng ngay (Đ5). |
| G1.2 Dòng B − C; lý do đưa vào lớp hình | `s02-05` | **Làm** | Tốt. Lớp 3 "cùng nguồn vào" mang đúng lý do. Bỏ "từ vòng 1" hợp lý, vì hàng $t=1$ đã cho thấy. |
| G1.3 "Lên đầu" thay "vượt C" | `s02-00` | **Làm** | Khớp ghi chú. Cần kiểm hình "cần có" ở `s01-07` nói cùng ý (ngoài phạm vi tệp này). |
| G2 Dòng thế số thành công thức hiển thị hai dòng, có $r^*_v$ | `s02-01` | **Làm** | Tốt: hết "vòng tròn". Nhãn ký hiệu A → B, D → B gọn hơn nhãn chữ tôi đề xuất. Còn thiếu β (Đ4). |
| G2 Hẹn trước "có đúng một" | `s02-01` | **Không làm** (cấm chỉ đường) | Chấp nhận. Lệch nhẹ ở bước 4 vẫn còn (xem bảng trình tự). |
| G3 `figure.handrun-stack` ba lớp; δ = 0, e = 0; ô "> τ" | `s02-05` | **Làm** | Tốt nhất vòng này: hình đã hiện dần, lớp 2 giải thích vì sao (a) và (c) sai. Chưa có nhãn *đo thay đổi* ở fragment 2; tiêu đề cột thay được, chấp nhận. |
| G4 "≤ 2" dưới khoảng cách ban đầu; "Δ ≤ τ ⇒ ≤ 4τ" | `s02-08` | **Làm** | Có cả hai. Nhưng "≤ 2" thiếu lý do, và ý "≤ 4τ" nay lặp ở `s02-07` (Đ2). |
| G5 Chứng minh bằng (1)(2)(3); vế không âm | `s02-02` | **Làm** | Tốt: hết $\bar M$. Dòng Trực quan rút quá ngắn nên mất vai trò của nút cụt (Đ3). |
| G6 Hai khung khớp hai chỗ khác | `s02-04` | **Làm** | Tốt. |
| G7 So sánh vào ô *dịch chuyển*; $K_\varepsilon$ suy từ $2\beta^K$; hàng tốt nhất; 20–23 tùy $S$; câu nối | `s02-09` | **Làm đủ** | Tốt. "Lúc người dùng chờ" xuống ghi chú diễn giả vì số đếm: chấp nhận, vì `s03-01` đã nêu lại con số $1{,}3\cdot10^{12}$. Còn chỗ 21 với 86 (Đ6). |
| G8 Mỗi lỗi một hậu quả | `s02-06` | **Làm** | Tốt; "tổng thành $\lvert S\rvert$" đúng với mọi $S$. Dòng NT30 còn ghi "hai điểm lưu ý" (Đ8). |
| Bố cục `s02-03` chồng dọc | `s02-03` | **Làm** | Tốt. |
| Bố cục `s02-05` hai cột | `s02-05` | **Làm** | Trang vẫn rất dày (Đ5). |
| H1: phân biệt "×" (tỷ lệ) với "+" (lượng) | hình | **Làm** | Tốt. Mục 5 của `storyboard-chung.md` còn ghi nhãn cũ "1/10" và "1/3, 1/2, 1" (Đ8). |

Tổng: 12/13 đề xuất đã làm, và đều làm tốt; một đề xuất bị từ chối có lý do. Các chỗ còn lại nhỏ hơn hẳn vòng trước.

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Nhận xét | Lệch? |
|---|---|---|---|
| 1. Bài toán | mạch 1; `s02-00` nhắc lại mục tiêu | Câu dẫn nêu đúng đầu ra ("B, D lên đầu"). Định nghĩa $r^*_v$ đứng đầu mạch 2. | Không |
| 2. Ví dụ | mạch 1 (`s01-07`); số của ví dụ ở `s02-01` | Dòng thế số giờ là phép kiểm có đủ dữ kiện, chỉ thiếu β. | Không |
| 3. Ứng dụng | `s01-12` | Nêu một lần ở mạch 1; mạch 2 không lặp lại. | Không |
| 4. Tính chất | `s02-02`; "duy nhất" ở `s02-08` | `s02-01` gọi "*điểm* cố định" trước khi biết nó tồn tại và duy nhất. Ghi chú cũng xếp như vậy. | **Lệch nhẹ, chấp nhận** |
| 5. Ý tưởng | `s02-03` | So đúng với Thuật toán 03.12, có hình. | Không |
| 6. Mã giả và chạy tay | `s02-04`, `s02-05` | Hàm con có tên, được gọi lại; chạy tay ngay sau; số liệu và hình hiện dần theo fragment. | Không |
| 7. Cài đặt | `s02-06` | Không có mã; ba điểm lưu ý, mỗi điểm một hậu quả. | Không |
| 8. Đánh giá | `s02-07`, `-08`, `-09` | Đủ bất biến, thời gian, bộ nhớ, tốt nhất, xấu nhất, thực tế. Nhưng phần *kết thúc* ở `s02-07` dùng cận của định lý ở `s02-08`: dùng kết quả trước khi phát biểu, và nội dung lặp lại ở trang sau. | **Có** (thứ tự trong bước 8; Đ2) |
| 9. Cải tiến | mạch 3 | Câu nối "Mỗi truy vấn:" đủ để chuyển mạch. | Không |
| 10. Bài tập | `s02-10` | Đúng chỗ. | Không |

Thuật toán chính đi đủ vòng; không có thuật toán phụ; không thêm trang.

---

## Góp ý theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1: các chỗ sinh viên chưa tự kể lại được

**Đ1. `s02-08`: cho mỗi thành phần của cận một nguồn gốc ngay trong công thức hiển thị.** Phần thêm nằm trong nhãn dưới công thức, không tính số đếm.
- Viết lại công thức thứ hai:
  $$\lVert r^{t+1}-r^*_v\rVert_1\le\underbrace{\frac{\beta}{1-\beta}}_{(1)\;=\;\beta+\beta^2+\cdots}\;\underbrace{\Delta_t}_{(2)\;=\;\lVert r^{t+1}-r^t\rVert_1}$$
  - Nhãn (1) cho sinh viên kể được: "các bước còn lại, mỗi bước co β lần bước trước, cộng dồn lại". Đây đúng là lý do của cận ($\Delta_{t+k}\le\beta^k\Delta_t$). Cân bằng trực giác–chứng minh nhờ đó tốt lên mà không cần chứng minh bất đẳng thức tam giác.
  - Nhãn (2) định nghĩa $\Delta_t$, nên hết chỗ phải đoán chỉ số.
- Legend: đổi "(1) hệ số phóng đại" thành "(1) tổng các bước còn lại" (khoảng +1 đơn vị, 38 lên 39; đo lại).
- Nhãn dưới khoảng cách ban đầu: đổi "≤ 2" thành "≤ 1 + 1". Hai số 1 gợi ngay "tổng của hai phân phối", vẫn không có chữ.
- Dòng thế số ghi rõ chỉ số và β:
  $$\Delta_t\le\tau\ \Longrightarrow\ \lVert r^{t+1}-r^*_v\rVert_1\le4\tau\ \ (\beta=\tfrac45);\qquad\lVert r^2-r^*_v\rVert_1=\tfrac8{175}\approx0{,}046\le4\Delta_1=4\cdot\tfrac4{25}=0{,}64$$

**Đ2. `s02-07`: bỏ việc dùng trước cận của `s02-08`.**
- Đổi *kết thúc* thành: "*kết thúc:* dừng khi $\Delta\le\tau$; nếu $\Delta=0$ thì $r=F_v(r)$, tức $r=r^*_v$." Đây đúng Mệnh đề 04.5(b) của ghi chú. Câu vẫn xét điều kiện dừng thật (giữ tinh thần quyết định #25 của vòng 2) và không dùng kết quả chưa phát biểu.
- Sai số khi dừng với Δ ≤ τ > 0 đã có ở dòng "$\Delta_t\le\tau\Rightarrow\le4\tau$" của `s02-08`. Hai trang khi đó thành một cặp hỏi–đáp tự nhiên ("dừng sớm thì sai bao nhiêu?"), mà không cần câu chỉ đường.
- Nếu câu mới ngắn hơn câu cũ, dùng chỗ dư để thêm vào *duy trì*: "MỘT-VÒNG-THEO-CHỦ-ĐỀ không ghi vào $r$". Cụm này nối với lỗi thứ ba ở `s02-06`.

**Đ3. `s02-02`: dòng Trực quan nói rõ phần của nút cụt; định nghĩa $r^t$ trước khi dùng.**
- Trực quan: "Mỗi trang gửi đi đúng β lần điểm của nó: qua liên kết (1), hay chia đều nếu là nút cụt (2)."
- Hệ quả: chuyển phép lặp vào công thức hiển thị, $r^0=v,\ r^{t+1}=F_v(r^t)$, và để dòng chữ "**Hệ quả.** Mọi $r^t$ là phân phối."
- Ước khoảng +7 đơn vị, 29 lên khoảng 36 (trần 40).

**Đ4. `s02-01`: các con số của dòng thế số có đủ nguồn ngay trên trang.**
- Thêm β vào đầu công thức hiển thị: "$S=\{\mathrm B,\mathrm D\},\ \beta=\tfrac45:\ r^*_v=\dots$". Không tính số đếm.
- $d_j$ và $\delta$: đổi legend thành "(1) theo liên kết, chia $d_j$ · (2) điểm nút cụt $\delta$, chia đều · (3) về $S$". Bù số đếm bằng cách rút dòng Trực quan còn "Người lướt nhảy về $S$." Phần tương phản "không về mọi trang" đã có đầy đủ ở `s02-03`. Ước số đếm thay đổi khoảng 0; đo lại, vì trang đang ở 39/40.

**Đ5. `s02-05`: cho thấy độ nghiêng bằng mắt, không bắt so phân số.**
- Hai hàng cuối ghi số thập phân. Ô bảng không tính số, nên không tốn số đếm.

  | $t$ | A | B = D | C |
  |---|---|---|---|
  | $r^*_v$ | 0,257 | **0,281** | 0,181 |
  | PageRank chung | **0,321** | 0,226 | 0,226 |

  Phân số của $r^*_v$ đã có ở `s02-01`. Ô đứng đầu mỗi hàng in đậm, có viền (không chỉ dựa vào màu), để thấy ngay trang đứng đầu đổi từ A sang B, D.
- Trang đang ở 29/30 và có tám hàng bảng, công thức ba dòng, hình nhỏ có tới bảy nhãn khi hiện hết. Chụp kiểm `Reveal.slide(h, v, 99)` ở 1280 × 720 trước khi chốt. Nếu tràn:
  - để câu hỏi và dòng $\beta,\tau$ thành một dòng chung đặt trên cả hai cột;
  - nhãn "B hơn 1/10" của lớp 3 đã mang ý của dòng cuối, nên có thể rút dòng cuối còn "PageRank chung: B = C."

### Ưu tiên 2: độ chính xác và nhất quán

**Đ6. `s02-09`: tách rõ hai loại số vòng.**
- Đổi nhãn hàng thực tế thành "bốn trang, dừng khi $\Delta\le10^{-8}$ | 20–23 tùy $S$ (B, D: 21)".
- Trong công thức $K_\varepsilon$, đổi "($\varepsilon=10^{-8}$)" thành "(sai số $\le10^{-8}$, mọi $v$)". Bản thân công thức này không tính số đếm.
- Sinh viên khi đó thấy 86 là con số *bảo đảm trước khi chạy*, đúng với mọi chủ đề; 21 là số vòng *đo được* trên một ví dụ, và khi đó sai số chỉ được chặn bởi $4\tau$. Khoảng cách giữa hai số là thông điệp: cận đúng nhưng lỏng.

**Đ7. `s02-04`: chỗ ngắt dòng của lời gọi hàm.**
- Đặt "▷ một vòng" ở dòng có `r′ ← MỘT-VÒNG-THEO-CHỦ-ĐỀ(`, và "▷ đo thay đổi" ở dòng có `Δ ←`.
- Nhãn bước khi đó đứng ở đầu bước, không treo ở dòng tiếp. Không đổi số dòng.

**Đ8. Siêu dữ liệu.**
- `s02-06`: dòng NT30 ghi "hai điểm lưu ý", trong khi mặt trang có ba.
- Mục 5 của `storyboard-chung.md`: hàng `bon-trang-dich-chuyen-slide.svg` còn ghi "1/10" và "$1/3$, $1/2$, $1$". Sửa thành "+1/10" và "×1/3, ×1/2, ×1" cho khớp `s02-03`.

### Ưu tiên 3 (tùy chọn): một hình cho hội tụ

Mạch có một hình, dùng hai lần. Các trang đánh giá không có biểu diễn trực quan nào. Nếu muốn nâng Trực quan hóa, có thể làm hình **H2** cho `s02-08`, `sai-so-chu-de-slide.svg`:
- **Thành phần:** trục ngang $t=0,1,2,3$; trục dọc thang log.
  - Cột "sai số thật": 0,876; 0,114; 0,046; 0,018 (tính từ bảng chạy tay và $r^*_v$).
  - Đường nét đứt "cận $2\beta^t$": 2; 1,6; 1,28; 1,02.
  - Chấm "cận $4\Delta$": 3,2; 0,64; 0,256 (ở $t=1,2,3$).
- **Nhãn** (≤ 5 âm tiết): "sai số thật", "cận 2βᵗ", "cận 4Δ", "×0,4 mỗi vòng".
- **Thông điệp:** cận luôn nằm trên sai số thật, và sai số thật co nhanh hơn β.
- **Cái giá:** trang có hình chịu trần 30, nên phải bỏ khoảng 8 đơn vị (legend chuyển hẳn vào nhãn dưới công thức như Đ1). Sẽ mất cụm "đo được mỗi vòng", một ý quan trọng. Tôi chỉ khuyên làm nếu đo lại thấy vừa; không thêm trang.

---

## Ngân sách trang

Không đề xuất thêm hay bỏ trang. Mạch 2 giữ 11 trang, toàn bài 71/72. Thay đổi số đếm dự kiến (cần đo lại):

| Trang | Số đếm |
|---|---|
| `s02-01` | 39, đổi khoảng 0 |
| `s02-02` | 29 lên khoảng 36 |
| `s02-07` | 39, không tăng |
| `s02-08` | 38 lên khoảng 39 |
| `s02-05`, `s02-09` | không đổi (phần thêm nằm trong ô bảng hoặc công thức hiển thị) |

---

## Chấm điểm

Tôi hiểu điều kiện chấm như sau: "Ý đồ của mạch" xét theo ý 1 của mục Kể lại, "Hiểu trực quan thuật toán" xét theo ý 2. Cả hai ý lần này kể lại được trọn chỉ từ mặt trang và hình, nên hai tiêu chí này được 9. Ý 3 còn hụt ở `s02-01`, `s02-02`, `s02-08`, `s02-09`, nên "Liên kết ví dụ–toán" dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 9 |
| Hiểu trực quan thuật toán | 9 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 9 |
