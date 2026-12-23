# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Xếp hạng theo chủ đề: PageRank theo chủ đề", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `8954d7a` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach2-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Rà soát storyboard mạch 2 (vòng 2): Xếp hạng theo chủ đề, PageRank theo chủ đề (`lec04-s02-00` … `s02-10`)

Mạch giờ còn 11 trang, đánh số lại so với vòng 1: mệnh đề và lời giải cũ gộp thành `s02-02`; các trang cũ `s02-04` … `s02-11` lùi một số, thành `s02-03` … `s02-10`. Báo cáo dùng mã mới.

Tôi đã tính lại mọi số trên mặt trang và tất cả đều khớp ghi chú: bảng chạy tay $r^0$ … $r^3$; ba giá trị Δ là 4/5, 4/25 và 8/125; hàng giới hạn; dòng thế số hàng B; hiệu B − C = 1/10 ở mọi hàng; sai số thật 8/175; tổng điểm thành 2 khi quên chia cho $|S|$.

---

## Kể lại như sinh viên

*Tôi đóng vai sinh viên lần đầu học phần và chỉ đọc mục "Mặt trang" và hình dự kiến của 11 trang mạch 2.*

### 1. Ý đồ của phần này

- **Vấn đề.** Một người quan tâm tới hai trang B, D và muốn hai trang này xếp trên C. Hệ thống không thể lưu sẵn một véc-tơ điểm cho mỗi người (`s02-00`).
- **Cách giải.** Lặp giống PageRank, nhưng người lướt chỉ nhảy về các trang của $S$. Như vậy chỉ cần lưu đồ thị và tính khi cần.
- **Đường đi của phần.** Định nghĩa → tính chất "giữ phân phối" → ý tưởng so với Bài 03 → mã giả → chạy tay → cài đặt → tính đúng → hội tụ → chi phí → bài tập. Phần kết ở con số $1{,}3\cdot10^{12}$ phép toán cho mỗi $v$ mới.

Có hai chỗ tôi không kể được:
- Trước khi đổi, B và C đứng thế nào: **không rút ra được từ trang chiếu** (`s02-00`, `s02-05`). Không trang nào của mạch 2 nhắc PageRank chung (A đầu, B = C = D ≈ 0,226), nên tôi không thấy kết quả nghiêng hơn trước bao nhiêu.
- Câu dẫn nói "B, D vượt C", nhưng hàng giới hạn ở `s02-05` cho thấy B, D vượt cả A. Mục tiêu thật của bài toán là gì thì tôi không chắc (`s02-00`).

### 2. Thuật toán PAGERANK-THEO-CHỦ-ĐỀ (hàm con MỘT-VÒNG-THEO-CHỦ-ĐỀ)

- **Ý tưởng trong một câu.** Giữ nguyên phép lặp PageRank, chỉ đổi nơi đến của bước dịch chuyển: từ "mọi trang" thành "các trang của $S$" (`s02-03`).
- **Kể từng bước** (`s02-04`, dòng "Nhắc lại" đủ để tôi kể):
  1. Gán điểm ban đầu bằng $v$: B, D mỗi trang một nửa.
  2. Mỗi vòng, cộng điểm đang nằm ở nút cụt.
  3. Mỗi trang chia đều điểm của mình cho các trang nó trỏ tới, được $z$.
  4. Lấy phần của nút cụt chia đều cho mọi trang.
  5. Điểm mới của mỗi trang bằng β lần phần nhận theo liên kết, cộng phần bù, cộng $(1-\beta)$ lần phần dịch chuyển của trang đó.
  6. Đo tổng chênh lệch so với vòng trước. Nếu không quá τ thì dừng, không thì lặp tiếp, nhiều nhất K vòng.
- **Vì sao nó giải được vấn đề.** Hình ở `s02-03` cho thấy mỗi vòng B, D nhận thêm 1/10 còn A, C không nhận phần nào. A vẫn có điểm vì "trang $S$ trỏ tới nhận theo liên kết". Hàng giới hạn ở `s02-05` xác nhận B = D đứng đầu.
  - Vì sao B hơn C *đúng* 1/10 ở mọi vòng: **không rút ra được từ trang chiếu** (`s02-05`). Trang chỉ nêu sự kiện. Lý do (B và C có cùng nguồn vào: A với 1/3 và D với 1/2) phải tự dò trên hình.
  - Vì sao phần bù luôn bằng 0 trong ví dụ: tôi chỉ đoán được bằng cách tự kiểm rằng trên hình không có nút cụt. Trang không nói điều này (`s02-05`).
- **Khác Thuật toán 03.12 ở đâu.** Hai công thức đặt cạnh nhau ở `s02-03` cho tôi thấy chỗ khác: $(1-\beta)/n$ đổi thành $(1-\beta)v_i$, và khởi tạo $v$ thay cho $u$. Khung "khác Bài 03" ở `s02-04` chỉ bao dòng *dịch chuyển*, nên tôi không biết dòng `r ← v` và dòng `e ← βδ/n` có khác hay không (`s02-04`).
- **Vì sao kết quả đúng và hội tụ.**
  - Bất biến và ba phần khởi tạo, duy trì, kết thúc kể lại được (`s02-07`).
  - Lý do co kể được từ dòng Trực quan ở `s02-08`: hai véc-tơ nhận cùng phần dịch chuyển, nên khác biệt chỉ đi qua nhánh β.
  - Thuật toán dừng ở Δ ≤ τ chứ không ở Δ = 0, vậy kết quả trả về sai bao nhiêu: **không rút ra được từ trang chiếu** (`s02-07`, `s02-08`). Trang hội tụ có cận theo Δ, nhưng không nói "khi dừng thì sai số ≤ 4τ".
- **Chi phí.**
  - $5n+\ell$ cộng được từ bảng. Nhưng $n$ phép nhiều hơn Bài 03 nằm ở hàng nào thì **không rút ra được từ trang chiếu** (`s02-09`).
  - $K_\varepsilon$ đến từ đâu (giải $2\beta^t\le\varepsilon$): **không rút ra được từ trang chiếu** (`s02-09`).

### 3. Các công thức chính

- **$F_v(r)_i$ (`s02-01`).**
  - (1) là phần nhận theo liên kết, (2) là phần bù nút cụt, (3) là phần nhảy về $S$. Dòng $v_S$ cho biết mỗi trang của $S$ nhận $1/|S|$.
  - $d_j$ và $\delta(r)$ không được giải thích trên trang mạch 2. Tôi chỉ nhớ được nếu đã đọc dòng "Ký hiệu:" ở `s01-02`.
  - Dòng thế số hàng B: các hệ số $\tfrac13$, $\tfrac12$ đến từ bậc ra của A và D, mà đồ thị chỉ xuất hiện ở trang sau (`s02-03`). Còn $\tfrac9{35}$, $\tfrac{59}{210}$ là điểm giới hạn, mà điểm giới hạn chỉ hiện ở fragment 5 của `s02-05`. Cả hai **không rút ra được từ trang chiếu** tại `s02-01`. Với tôi, dòng này trông như một phép tính vòng tròn.
- **Tổng của $F_v(r)$ (`s02-02`).** Số hạng thứ hai thì tôi kể được. Số hạng thứ nhất dùng $\bar Mr$, mà ký hiệu này không có trên trang mạch 2. Việc "(1) cộng (2) bằng β lần $(\bar Mr)_i$" **không rút ra được từ trang chiếu** (`s02-02`). Dòng Trực quan "liên kết và phần bù giữ tổng điểm" giúp được một phần.
- **Cập nhật Bài 03 và theo chủ đề (`s02-03`).** Kể được đủ, nhờ màu và nét khớp hình.
- **Cận $\lVert r^{t+1}-r^*_v\rVert_1\le\frac{\beta}{1-\beta}\Delta_t$ (`s02-08`).**
  - (1) là hệ số phóng đại, tôi tự tính ra 4. (2) đo được sau mỗi vòng.
  - Dòng thế số kiểm được, vì $r^*_v$ đã có ở `s02-05`.
  - Số 2 trong $2\beta^t$ **không rút ra được từ trang chiếu** (`s02-08`).
- **$K_\varepsilon$ và $86(5n+\ell)$ (`s02-09`).** Thay số thì được, nhưng nguồn gốc của $K_\varepsilon$ thì không (xem trên).

**Kết luận của vai sinh viên.** So với vòng 1, tôi đã kể được vấn đề, ý tưởng, các bước, lý do nghiêng về $S$ và lý do co. Còn năm chỗ hụt:
1. `s02-01`: các con số của dòng thế số không có nguồn.
2. Không có mốc PageRank chung để thấy độ nghiêng.
3. Lý do B − C = 1/10.
4. Bảo đảm sai số khi dừng ở τ.
5. Nguồn gốc $K_\varepsilon$ và phần $+n$.

---

## Đối chiếu với nhận xét vòng 1

| Đề xuất vòng 1 | Trang mới | Trạng thái | Đánh giá |
|---|---|---|---|
| Câu dẫn nêu vấn đề | `s02-00` | **Làm** | Tốt. Còn thiếu mốc "PageRank chung: A đầu, B = C = D", và "vượt C" yếu hơn kết quả thật (B, D lên đầu). |
| Dòng $v_S$ | `s02-01` | **Làm** | Tốt; thuật ngữ tiếng Anh đặt đúng chỗ. |
| Ghi $r^*_v$ trước dòng thế số | `s02-01` | **Chưa làm** | Đây là nguyên nhân chính khiến dòng thế số còn "vòng tròn". |
| Đưa H1 lên trang định nghĩa | `s02-03` | **Làm theo cách khác** | H1 đặt ở trang ý tưởng, nơi có tô màu và so với Bài 03. Hợp lý cho ý tưởng, nhưng `s02-01` vẫn thiếu nguồn của $\tfrac13$, $\tfrac12$. |
| Trực quan theo người lướt | `s02-01` | **Làm** | Gọn. |
| Hẹn trước "tồn tại, duy nhất" | `s02-01` | **Chưa làm** | Bước 4 vẫn lệch (xem bảng trình tự). |
| Hệ quả $r^0=v$ lên mặt trang | `s02-02` | **Làm** | Tốt. |
| Thay $\bar Mr$ bằng lời | `s02-02` | **Làm một phần** | Có dòng Trực quan, nhưng chứng minh vẫn dùng $\bar M$. |
| Hai dòng cập nhật cạnh nhau; câu "trang $S$ trỏ tới" | `s02-03` | **Làm** | Tốt nhất mạch. Hai loại mũi tên phân biệt cả bằng màu lẫn nét. |
| Nhắc lại giá trị trả của hàm con; khung có nhãn chữ | `s02-04` | **Làm** | Khung chỉ bao dòng *dịch chuyển*, chưa bao `r ← v` và `e ← βδ/n`. |
| H1 nhỏ; sửa cột Δ; hàng giới hạn; dòng B − C | `s02-05` | **Làm** | Cột Δ giờ đúng thứ tự bước. Dòng B − C mất phần lý do. |
| Nhãn *đo thay đổi* ở fragment 2; "không nút cụt: e = 0" | `s02-05` | **Chưa làm** | |
| Hai điểm cài đặt có hậu quả | `s02-06` | **Làm một phần** | Ý $|S|$ có hậu quả. Ý "đủ $n$ trang" và ý "không ghi đè" chưa nêu hậu quả. |
| Ghép (1)(2)(3) với dòng *dịch chuyển* | `s02-07` | **Làm** | Tốt. |
| Legend nêu vai trò; Trực quan về khác biệt nhân β | `s02-08` | **Làm** | Legend còn ngắn: thiếu "không cần biết $r^*_v$". "≤ 2" bị từ chối; có cách thêm không tốn số đếm (xem dưới). |
| Bộ nhớ; so với Bài 03; số vòng; câu nối sang mạch 3 | `s02-09` | **Làm phần lớn** | Thiếu trường hợp tốt nhất, khoảng 20–23 vòng tùy $S$, nguồn gốc $K_\varepsilon$ và cụm "khi người dùng đang chờ". |
| Thuật ngữ trong đề bài tập | `s02-10` | **Làm** | |
| H2 (đồ thị hội tụ, tùy chọn) | — | Không dùng | Chấp nhận được, vì hàng giới hạn ở `s02-05` đã cho thấy dãy tiến về đâu. |

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Nhận xét | Lệch? |
|---|---|---|---|
| 1. Bài toán | mạch 1; định nghĩa đầu ra ở `s02-01` | Định nghĩa $r^*_v$ vẫn ghi "bước 4". Lý do có ghi ở dòng Nguồn, nhưng mạch 2 không nhắc lại đầu ra cần đạt: "B, D lên đầu", với mốc PageRank chung. | **Lệch nhẹ, có lý do.** Bù bằng mốc PageRank chung ở `s02-05` (G1). |
| 2. Ví dụ | `s02-01` (số), `s02-03` (hình) | Số của ví dụ ra mắt ở `s02-01` trước khi có hình của nó. | **Lệch thứ tự số – hình** (G2). |
| 3. Ứng dụng | `s01-12` | Nêu một lần ở mạch 1, không lặp lại. | Không. |
| 4. Tính chất | `s02-02`; "tồn tại, duy nhất" ở `s02-08` | `s02-01` gọi "*điểm* cố định" khi chưa biết nó có và duy nhất. | **Có** (G2). |
| 5. Ý tưởng | `s02-03` | Đúng chỗ, so đúng với Thuật toán 03.12. | Không. |
| 6. Mã giả và chạy tay | `s02-04`, `s02-05` | Hàm con có tên và được gọi lại; chạy tay ngay sau mã giả; số liệu hiện theo hàng. **Hình đứng yên**, không hiện dần. Fragment 2 thiếu nhãn *đo thay đổi*. | **Có** (thiếu hình hiện dần; G3). |
| 7. Cài đặt | `s02-06` | Không có mã, đúng quy tắc. Hậu quả nêu chưa đủ. | Không lệch thứ tự. |
| 8. Đánh giá | `s02-07`, `s02-08`, `s02-09` | Có bất biến, thời gian, bộ nhớ, xấu nhất ($K$), bảo đảm ($K_\varepsilon$), thực tế (21). **Thiếu tốt nhất.** "Trung bình" chỉ có một con số, chưa có khoảng 20–23 tùy $S$ của ghi chú. | **Có** (thiếu một mục; G7). |
| 9. Cải tiến | mạch 3 | Câu nối "Mỗi $v$ mới:" chưa nói vì sao con số ấy là vấn đề. | Không lệch; cầu nối yếu. |
| 10. Bài tập | `s02-10` | Đúng chỗ, đúng thuật ngữ. | Không. |

Thuật toán chính đi đủ vòng, không có thuật toán phụ, mạch không lặp lại ứng dụng. Đúng yêu cầu.

---

## Góp ý theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1: các chỗ còn làm hỏng phần kể lại

**G1. `s02-05`: thêm mốc PageRank chung và lý do của B − C.**
1. Thêm hàng cuối ở fragment 5: "PageRank chung | 9/28 | 19/84 | 19/84 | —". Ô bảng chỉ tính từ có chữ, nên tốn khoảng 2 đơn vị (26 lên 28, trần 30). Đặt hàng này dưới hàng $r^*_v$, sinh viên thấy ngay độ nghiêng: B, D tăng từ 0,226 lên 0,281; C giảm từ 0,226 xuống 0,181; A giảm từ 0,321 xuống 0,257.
2. Đổi dòng cuối thành: "PageRank chung: B = C; ở đây B − C = 1/10 từ vòng 1." Lý do (cùng nguồn vào) đưa vào lớp hình ở fragment 5 (hình H1′ bên dưới), nên không tốn số đếm.
3. Sửa câu dẫn ở `s02-00`, đổi "B, D vượt C" thành "B, D lên đầu" cho khớp ghi chú ("B và D lên đầu") và hàng giới hạn. Cần kiểm lại hình "cần có" ở `s01-07` để hai nơi nói cùng một điều.

**G2. `s02-01`: cho các con số của dòng thế số một nguồn ngay trên trang, không tăng số đếm.**
- Bỏ nhãn chữ "hàng B, $S=\{\mathrm B,\mathrm D\}$". Thay bằng một công thức hiển thị hai dòng; công thức hiển thị không tính vào số đếm:
  $$S=\{\mathrm B,\mathrm D\}:\quad r^*_v=\Big(\tfrac9{35},\tfrac{59}{210},\tfrac{19}{105},\tfrac{59}{210}\Big)$$
  $$r^*_{v,\mathrm B}=\tfrac45\Big(\underbrace{\tfrac13\cdot\tfrac9{35}}_{\text{từ A}}+\underbrace{\tfrac12\cdot\tfrac{59}{210}}_{\text{từ D}}\Big)+\underbrace{0}_{\text{không nút cụt}}+\underbrace{\tfrac15\cdot\tfrac12}_{\text{về }S}=\tfrac{59}{210}$$
  Dòng này khi đó đọc như một phép **kiểm** điểm cố định. Cụm "từ A", "từ D" nói nguồn của $\tfrac13$, $\tfrac12$; trang `s02-03` sẽ hiện đúng các cạnh ấy.
- Thêm cuối dòng Định nghĩa một hẹn trước, khoảng 6 đơn vị: "(có đúng một, xem định lý hội tụ)". Bù số đếm bằng phần nhãn vừa bỏ (khoảng 3 đơn vị) và rút "không về mọi trang" khỏi dòng Trực quan. Đo lại sau khi dựng. Nếu vượt 40 thì đặt hẹn trước này ở dòng Hệ quả của `s02-02` (30/40, còn chỗ).

**G3. `s02-05`: cho hình hiện dần theo lượt bấm, đúng bước 6.** Chuyển hình nhỏ sang `figure.handrun-stack` và thêm `s02-05` vào danh sách trang dùng lớp chồng ở mục 2 của `storyboard-chung.md`. Mô tả lớp ở hình H1′ bên dưới. Thêm vào đó:
- Fragment 2 ghi đủ bốn nhãn bước. Thêm "δ = 0,\ e = 0" vào công thức hiển thị đang có (không tính số đếm). Đổi ô Δ của hàng $t=1$ thành "4/5 > τ" và của hàng $t=2$ thành "4/25 > τ", để quy tắc *dừng* hiện ở mọi hàng, không chỉ ở hàng cuối.

**G4. `s02-08`: nối điều kiện dừng với sai số. Đây là câu sinh viên sẽ hỏi.**
- Thêm một công thức hiển thị (không tính số đếm), đúng câu hỏi tự kiểm tra 2 của ghi chú:
  $$\text{dừng khi }\Delta_t\le\tau\ \Longrightarrow\ \lVert r^{t+1}-r^*_v\rVert_1\le4\tau$$
- Chuyển $\lVert r^t-r^*_v\rVert_1\le2\beta^t$ ra khỏi dòng Định lý, thành công thức hiển thị
  $$\lVert r^t-r^*_v\rVert_1\le\beta^t\underbrace{\lVert r^0-r^*_v\rVert_1}_{\le\,2\text{: hai phân phối}}$$
  Như vậy số 2 có lời giải thích, mà dòng Định lý còn bớt khoảng 2 đơn vị (39 xuống khoảng 37). Không trái với quyết định để "khoảng cách ≤ 2" ở ghi chú diễn giả, vì đây là nhãn dưới công thức chứ không phải câu thêm.
- Legend (1) có thể thêm "nhân lên thành cận sai số" nếu còn chỗ sau khi đo.

### Ưu tiên 2: dây nối giữa toán và listing

**G5. `s02-02`: viết chứng minh bằng chính nhãn (1)(2)(3) của `s02-01`, bỏ $\bar M$.**
$$\sum_iF_v(r)_i=\underbrace{\textstyle\sum_i\big[(1)+(2)\big]}_{=\ \beta\sum_jr_j\ =\ \beta}+\underbrace{\textstyle\sum_i(3)}_{=\ (1-\beta)\sum_iv_i\ =\ 1-\beta}=1$$
Dòng Trực quan nói rõ vì sao (1) + (2) bằng β: "Mỗi trang gửi đi đúng β phần điểm của nó: theo liên kết, hay chia đều nếu là nút cụt; mọi số hạng ≥ 0." Câu này khoảng +8 đơn vị, 30 lên khoảng 38, dưới trần 40. Sinh viên thấy được tại sao tổng giữ nguyên, và vế "không âm" của phân phối không còn bị bỏ qua.

**G6. `s02-04`: khung "khác Bài 03" phải khớp hai chỗ khác đã nêu ở `s02-03`.**
- Khung thứ nhất quanh `r ← v`, nhãn "thay r ← u".
- Khung thứ hai quanh `e ← βδ/n` và hai dòng *dịch chuyển*, nhãn "khác Bài 03". Theo §2.2 của ghi chú, phần chung $((1-\beta)+\beta\delta)/n$ được tách làm hai, nên dòng `e` cũng đổi.
- Việc của sinh viên đổi thành "chỉ ba dòng khác Thuật toán 03.12". Tốn khoảng +3 đơn vị, 26 lên khoảng 29.

**G7. `s02-09`: chi phí có nguồn gốc và đủ các trường hợp.**
- Đưa so sánh vào đúng hàng sinh ra nó: ô "*phần bù*, *dịch chuyển*" ghi "$2n$ (Bài 03: $n$)"; ô "một vòng" chỉ còn "$5n+\ell$". Số đếm giữ nguyên, nhưng sinh viên thấy $n$ phép thêm là phần dịch chuyển khác nhau giữa các trang.
- Thay công thức $K_\varepsilon$ đứng một mình bằng công thức hiển thị
  $$2\beta^{K}\le\varepsilon\iff K\ge\frac{\ln(2/\varepsilon)}{\ln(1/\beta)},\qquad K_\varepsilon=86\ (\varepsilon=10^{-8})$$
  Công thức này nối thẳng với $2\beta^t$ ở `s02-08`.
- Hàng thực tế đổi thành "20–23 tùy $S$ (B, D: 21)", đúng ghi chú. Con số này minh họa ý "cận $K_\varepsilon$ như nhau với mọi $v$, số vòng thật thì không". Thêm hàng "tốt nhất | 1 (khi $\Delta_0\le\tau$)", suy thẳng từ listing. Cả hai tốn khoảng +3 đơn vị, 36 lên 39.
- Câu nối: đổi "Mỗi $v$ mới:" thành văn bản trong công thức hiển thị, "$\approx1{,}3\cdot10^{12}\ \text{phép toán mỗi truy vấn, lúc người dùng chờ}$". Lý do chuyển sang mạch 3 khi đó nằm trên mặt trang mà không tốn số đếm.

**G8. `s02-06`: mỗi lỗi một hậu quả cụ thể** (26/40, còn khoảng 12 đơn vị).
- "$v$ thiếu một trang: vòng lặp dừng vì không tìm thấy trọng số."
- "Quên chia cho $|S|$: tổng điểm thành $|S|$ (ví dụ: 2)." Con số 2 chỉ đúng với $|S|=2$.
- "Ghi đè $r$: $z$ trộn điểm cũ và mới, kết quả không còn là $F_v(r)$, bất biến hỏng." Câu này nối với bước duy trì ở `s02-07`.

### Ưu tiên 3: bố cục

- **`s02-03`.** Mặt trang ghi "hai cột `ex-grid2`" cộng "hình cỡ lớn bên phải", tức thành ba khối ngang. Nên xếp hai công thức **chồng dọc** ở cột trái, cột phải là hình. Căn hai công thức sao cho $\tA{\tfrac{1-\beta}n}$ và $\tA{(1-\beta)v_i}$ thẳng hàng; chỗ khác khi đó nằm đúng một cột, mắt thấy ngay.
- **`s02-05`.** Trang có hình nhỏ, bảng năm cột sáu hàng (thêm hàng PageRank chung là bảy), câu hỏi và công thức hai dòng; ở 720 px rất chật. Đề xuất cột trái gồm hình và công thức của vòng 1 bên dưới hình, cột phải là bảng. Kiểm bằng ảnh chụp `Reveal.slide(h, v, 99)`.

---

## Hình đề xuất

**H1 (`bon-trang-dich-chuyen-slide.svg`, `s02-03`): đổi cách ghi nhãn để phân biệt "tỷ lệ" với "lượng".** Cạnh liên kết ghi "×1/3", "×1/2", "×1": phần của điểm trang nguồn. Mũi tên dịch chuyển ghi "+1/10": lượng cố định mỗi vòng. Hiện cả hai đều là phân số trần. Sinh viên dễ nhân nhầm 1/10 với điểm của trang, hoặc cộng 1/3 như một lượng. Hai chú giải giữ nguyên.

**H1′ (lớp chồng của H1 nhỏ ở `s02-05`, `figure.handrun-stack`, chỉ thêm, không ẩn):**
- **Lớp nền**, đứng sẵn: đồ thị nhỏ với trọng số như H1. Hai mũi tên dịch chuyển nét đứt "+1/10".
- **Lớp 1**, fragment 1 (*khởi tạo*): ô nhỏ cạnh mỗi đỉnh ghi $r^0$: "0" ở A, C và "1/2" ở B, D.
- **Lớp 2**, fragment 2 (vòng 1, câu hỏi về A): viền đậm hai cạnh vào A (B → A "×1/2", C → A "×1") với nhãn "z_A = 1/4" cạnh A, và nhãn "không +1/10" ở A. Sinh viên thấy vì sao phương án (a) 0 sai (A vẫn nhận theo liên kết) và vì sao (c) 1/4 sai (còn phải nhân β). Không ghi điểm vòng mới lên đỉnh, để không đè lên ô $r^0$; bảng đã mang các giá trị đó.
- **Lớp 3**, fragment 5: tô nền nhạt hai cặp cạnh vào, A → B và D → B, A → C và D → C. Nhãn "cùng nguồn vào" (4 âm tiết) giữa B và C; nhãn "B hơn 1/10" cạnh B.

Lớp 3 là lý do trực quan của dòng "B − C = 1/10": B và C nhận đúng như nhau theo liên kết, B chỉ hơn ở phần dịch chuyển. Mọi nhãn ≤ 5 âm tiết, nên không tính vào số đếm. Các phần được tô có viền và nhãn chữ, không chỉ dựa vào màu.

---

## Ngân sách trang

Không đề xuất thêm trang. Mạch 2 giữ 11 trang (vòng 1 là 12), toàn bài 71/72. Mọi góp ý là sửa trong trang. Phần thêm được bù như sau:
- `s02-01`: nhãn chữ của dòng thế số chuyển vào công thức hiển thị.
- `s02-08`: $2\beta^t$ chuyển vào công thức hiển thị.
- `s02-09`: $K_\varepsilon$ và câu nối chuyển vào công thức hiển thị; so sánh với Bài 03 chuyển sang ô của hàng *dịch chuyển*.
- `s02-05`: lý do của B − C đi vào nhãn hình.

Sau khi dựng cần đo lại `s02-01` (39), `s02-05` (khoảng 28–30), `s02-07` (39), `s02-08` và `s02-09`.

---

## Chấm điểm

Mục Kể lại đã làm được gần đủ nhưng chưa trọn: còn các chỗ "không rút ra được" ở `s02-00`, `s02-01`, `s02-05`, `s02-08`, `s02-09`. Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa vào được mức 9. Ý 3 cũng chưa đủ (dòng thế số ở `s02-01`, chứng minh dùng $\bar M$, số 2 trong $2\beta^t$, nguồn gốc $K_\varepsilon$), nên "Liên kết ví dụ–toán" dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
