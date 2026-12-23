# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Xếp hạng theo hai vai trò: HITS", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `2929819` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach6-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Xếp hạng theo hai vai trò: HITS", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 6 (bản sau chỉnh sửa): Xếp hạng theo hai vai trò, HITS (Bài 04)

Mã trang viết gọn: `s06-05` là `lec04-s06-05`. Tôi đã đọc `storyboard-mach.md`, `nhan-xet-truoc.md`, `storyboard-chung.md` và §1.3, §6 của `ghi-chu.md`. Báo cáo không ghi tệp nào.

**Tóm tắt.** Bản này sửa đúng hầu hết lỗi lớn của vòng trước:
- dòng thế số mâu thuẫn ở `s06-02` đã được thay;
- `s06-01` đã có đồ thị;
- `s06-06` có hình hiện cùng từng hàng;
- chuỗi bất biến ở `s06-08` đã khép kín;
- `s06-09` có ý tưởng chứng minh và trường hợp biên đủ số;
- `s06-10` có biểu đồ sai số.

Còn bốn lỗ hổng chính, theo thứ tự cần sửa:
1. **Không trang nào cho thấy $LL^{\mathsf T}$ là ma trận gì.** Ma trận này xuất hiện từ `s06-07` đến `s06-11` (ở `s06-11` dưới dạng hệ cần giải), nhưng chưa trang nào hiển thị nó hay nói nó đếm gì.
2. **`s06-05` (vòng 1) không có đồ thị.** Sinh viên không tự tính được hàng *lượt trung tâm*.
3. **$a^*$ ở `s06-02` không rõ lấy từ đâu.** $\lambda_2$ không có trên trang nào, nên không kiểm được nhãn "≈ λ₂/λ₁" trên biểu đồ `s06-10`.
4. **Trường hợp xấu (λ₂ gần λ₁) đã rơi khỏi mặt trang `s06-10`.**

---

## 1. Kể lại như sinh viên

*(Sinh viên chỉ đọc mục "Mặt trang" và hình dự kiến của mạch 6.)*

### 1.1 Ý đồ của phần này

"Mỗi trang web được hai điểm. Điểm trung tâm cao khi trang trỏ tới những trang uy tín tốt. Điểm uy tín cao khi trang được những trang trung tâm tốt trỏ tới (`s06-00`). Vì hai điểm định nghĩa vòng tròn qua nhau, phải tính bằng phép lặp. Lặp mà không chia thì số tăng nhanh, nên sau mỗi lượt phải chia cho số lớn nhất (`s06-01`, `s06-02`). Mạch đi từ ma trận kề và dãy số tăng nhanh, qua định nghĩa và thuật toán HITS, chạy tay hai vòng, tới chứng minh HITS là phép lặp lũy thừa, giới hạn của nó và chi phí."

Chỗ em chưa kể được:
- **Vì sao cần hai điểm, một điểm như PageRank không đủ:** không rút ra được từ trang chiếu (`s06-00`). Dòng dẫn nêu định nghĩa vòng tròn nhưng không có ví dụ (trang danh mục) và không nói PageRank gộp hai vai trò làm một. Phần này có ở mạch 1, nên chỉ là lệch nhẹ.
- **Vì sao số tăng nhanh lại là vấn đề, và chia đi có mất thông tin không:** không rút ra được ở `s06-01`. Ý "chia cho một số dương không đổi thứ tự" chỉ xuất hiện ở `s06-07` (cài đặt) và `s06-08`, tức sáu, bảy trang sau.

### 1.2 Từng phương pháp

**(a) Lặp hai lượt cộng, không chia (`s06-01`)**
- *Ý tưởng:* lặp hai tổng, không chuẩn hóa.
- *Từng bước:* không rút ra được từ trang chiếu (`s06-01`). Trang viết "hai lượt cộng" nhưng chưa nói một lượt cộng cái gì vào đâu; đến `s06-02`, `s06-03` em mới biết.
- *Vì sao phải bỏ:* em thấy $h_{\mathrm A}$ đi 6, 29, 139. Còn "tỉ số giữa các trang vẫn ổn định nên chia đi không mất gì" thì không rút ra được ở `s06-01`.

**(b) HITS (`s06-02` đến `s06-04`)**
- *Ý tưởng trong một câu:* mỗi trang lấy tổng điểm trung tâm của các trang trỏ tới nó làm điểm uy tín, rồi lấy tổng điểm uy tín vừa tính của các trang nó trỏ tới làm điểm trung tâm; sau mỗi lượt chia cho số lớn nhất.
- *Từng bước:* kể được từ listing `s06-04`:
  1. cho mọi trang điểm trung tâm 1;
  2. mỗi vòng, *lượt uy tín* duyệt từng liên kết và cộng nguyên $h$ của nguồn vào đích, rồi chia cho số lớn nhất;
  3. *lượt trung tâm* cho mỗi trang cộng $a$ vừa tính của các đích, rồi chia cho số lớn nhất;
  4. đo thay đổi lớn nhất của $h$; nếu không quá $\tau$ thì dừng, nếu không thì sang vòng sau, tối đa $K$ vòng.
- *Vì sao giải được bài toán:*
  - `s06-02` cho em thấy cặp $(a^*,h^*)$ "thỏa" định nghĩa ($La^*$ chia cho 2,791 ra $h^*$). Nhưng **$a^*$ lấy từ đâu thì không rút ra được từ trang chiếu (`s06-02`)**. Trang cũng chỉ kiểm một nửa định nghĩa ($h=N(La)$).
  - `s06-08` cho em biết HITS là "phép lặp lũy thừa trên $LL^{\mathsf T}$". **$LL^{\mathsf T}$ đếm gì thì không rút ra được từ trang chiếu (`s06-07`, `s06-08`, `s06-09`).** Em chỉ thấy $LL^{\mathsf T}\mathbf 1=(6,3,1,4,0)$ trùng dãy ở `s06-01`.
  - `s06-09` cho em thấy các số hạng phụ co về 0, nên $h^t$ tiến tới $N(\psi_1)$. $h^*$ ở đây trùng $h^*$ ở `s06-02`, nên em tự nối được "phép lặp cho ra đúng cặp thỏa". Trang không nói thẳng điều này.
- *Khác PageRank:* `s06-03` cho ba chỗ: hai véc-tơ, chuyển nguyên điểm, chia cho số lớn nhất. `s06-10` cho "gấp đôi PageRank" mỗi vòng. Ý "HITS không có cận sai số từ $\Delta$ như PageRank" chỉ có nhãn hình "không có cận từ Δ", em không hiểu nhãn này muốn nói gì (`s06-10`).
- *Chạy tay vòng 1 (`s06-05`):* em đọc được bảng. Nhưng để tự tính hàng *lượt trung tâm* của A (việc của sinh viên), em cần biết A trỏ tới B, C, D. **Thông tin này không có trên `s06-05`**; em phải lật lại `s06-01`, cách bốn trang.
- *Chạy tay vòng 2 (`s06-06`):* hình H2 cho em thấy B nhận 1 và 2/3, A cộng +1, +1, +9/10. Kể lại được.
- *Câu hỏi của mạch:* em trả lời được (b). Lời giải nối với dãy không chia ở `s06-01`: $h_{\mathrm C}$ không chia luôn là 1, còn số lớn nhất tăng 6, 29, 139.

**(c) Bốn thủ tục con (`s06-04`):** kể lại được.

### 1.3 Từng công thức chính

| Công thức (trang) | Em kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $L_{ij}=1$ khi $i\to j$ (`s06-01`) | hàng A ghi các đích của A, cột B ghi các nguồn của B; hàng A, cột B in đậm | hình không tô cạnh tương ứng, nên em phải tự dò hàng A với ba mũi tên ra của A (`s06-01`) |
| dãy $(6,3,1,4,0)\to(29,12,1,20,0)\to(139,53,1,98,0)$ (`s06-01`) | điểm trung tâm sau 1, 2, 3 vòng không chia | "vòng" là gì; tỉ số giữa các trang có ổn định không (`s06-01`) |
| $a=N(L^{\mathsf T}h)$, $h=N(La)$, $N(z)=z/\max z_i$ (`s06-02`) | (1) uy tín = tổng $h$ của trang trỏ tới; (2) trung tâm = tổng $a$ của trang được trỏ tới; (3) chia cho số lớn nhất | nguồn gốc của $a^*$; ý "A trung tâm 1 nhưng uy tín chỉ 0,209", tức đúng chỗ hai vai trò khác nhau (`s06-02`) |
| $\Delta=\max_i\lvert h'_i-h_i\rvert$ (`s06-04`, `s06-05`) | thay đổi lớn nhất; ô E đậm, $1>\tau$ nên chạy tiếp | ở `s06-06`, $\Delta_1$ chỉ ghi cho C; không có chữ nào nói C là chỗ lớn nhất (`s06-06`) |
| bất biến $h^t=N((LL^{\mathsf T})^th^0)$ (`s06-08`) | khởi tạo, duy trì nhờ $N(cz)=N(z)$, kiểm 6, 29 | $LL^{\mathsf T}$ đếm gì; vì sao Mệnh đề "luôn chia cho số dương" đúng (`s06-08`) |
| khai triển $\frac{(LL^{\mathsf T})^t\mathbf 1}{\lambda_1^t}=\gamma_1\psi_1+\sum\gamma_i(\lambda_i/\lambda_1)^t\psi_i$ (`s06-09`) | (1) phần còn lại, (2) co về 0 | $\gamma_i$, $\psi_i$ là gì (thiếu $\mathbf 1=\sum\gamma_i\psi_i$); vì sao chia cho $\lambda_1^t$ không đổi $h^t$ (thiếu nối với $N$) (`s06-09`) |
| $\nu^2-5\nu+1=0$, $\lambda_1\approx4{,}791$ (`s06-09`) | $\lambda_1$ là nghiệm lớn | phương trình lấy từ đâu; $\lambda_2$ bằng bao nhiêu (`s06-09`) |
| trường hợp biên $(1,1,1,1)\mapsto(1,0,1,0)$ (`s06-09`) | hai điểm đầu khác nhau cho hai giới hạn khác nhau | dấu $\mapsto$ không ghi "$h^0$ … giới hạn" (`s06-09`, nhẹ) |
| $8n+2\ell$; $24n$ byte; sai số nhân $\lambda_2/\lambda_1$ (`s06-10`) | cộng bảng; ×0,42 mỗi vòng | $n$, $\ell$ chưa được định nghĩa trên mặt trang nào của mạch 6; $24n$ là ba véc-tơ 8 byte; $\lambda_2=2$ để kiểm 0,42; "không có cận từ Δ" nghĩa là gì (`s06-10`) |

**Chỗ cần sửa trước hết:**
- `s06-08`, `s06-09`: $LL^{\mathsf T}$ và nghĩa của nó;
- `s06-05`: thiếu đồ thị;
- `s06-02`: nguồn gốc $a^*$ và ý hai vai trò;
- `s06-09`, `s06-10`: thiếu $\gamma_i$ và $\lambda_2$;
- `s06-01`: tỉ số ổn định.

---

## 2. Đề xuất lần trước đã được thực hiện đến đâu

| Trang | Đề xuất vòng trước | Trạng thái | Đánh giá |
|---|---|---|---|
| `s06-00` | dòng dẫn nêu hai vai trò | **đã làm** | tốt, đúng câu đề xuất |
| `s06-01` | thêm đồ thị | **đã làm** | tốt |
| `s06-01` | dãy $h$ đủ véc-tơ | **đã làm** | tốt; là sợi chỉ nối tới `s06-06` và `s06-08` |
| `s06-01` | chuyển $N$ sang `s06-02`; sửa việc của sinh viên | **đã làm** | tốt |
| `s06-01` | tô cạnh hàng A và cột B trên hình (H1) | **không làm** (cố ý: "không thêm lớp") | việc nối ma trận với đồ thị để lại cho sinh viên; nên làm (mục 4) |
| `s06-02` | thay dòng thế số mâu thuẫn bằng phép kiểm điểm cố định | **đã làm, đúng số** | tốt. Còn thiếu: $a^*$ lấy từ đâu, và một nửa định nghĩa chưa kiểm |
| `s06-02` | nhãn (3) kèm "$N(cz)=N(z)$, giữ tỉ số" | **làm một nửa** | nhãn (3) chỉ ghi "chia cho số lớn nhất"; tính chất bị đẩy sang `s06-07` và `s06-08` |
| `s06-05` | hình H2 ở vòng 1 | **không làm** (trang 39/40, thêm hình thì phải theo trần 30) | lỗ hổng lớn nhất còn lại của phần chạy tay |
| `s06-05` | khởi tạo thành hàng; τ vào hàng đo thay đổi; nhãn hàng trùng listing | **đã làm** | tốt |
| `s06-05` | câu hỏi về E thay bằng câu chạm hai vai trò | **làm khác**: câu về $h_{\mathrm C}$ | tốt: nối chuẩn hóa với dãy ở `s06-01`. Ý hai vai trò vẫn chưa có câu nói thẳng (xem `s06-02`) |
| `s06-06` | H2 hiện theo hàng; khung "trung tâm nhất", "uy tín nhất"; $h^2=(29,12,1,20,0)/29$; "C chỉ tới E" | **đã làm** | tốt. Còn: nhãn chồng nhau ở B; hàng $h^2$ và $\Delta_1$ không có lớp hình |
| `s06-07` | lý do cho ý 2; ý 3 về $LL^{\mathsf T}$ | **đã làm** | ý 3 nhắc $LL^{\mathsf T}$ trước khi ma trận này xuất hiện ở trang nào |
| `s06-08` | chuỗi duy trì khép; dòng kiểm; bước kết thúc | **đã làm** | tốt |
| `s06-08` | lý do một dòng cho Mệnh đề | **không làm** | vẫn chỉ phát biểu |
| `s06-08` | hiển thị $LL^{\mathsf T}$ kèm nhãn "(A, D) = 2" | **không làm** | đây là thiếu sót gây nhiều hệ quả nhất (Lệch 9 vòng trước còn nguyên một nửa) |
| `s06-09` | bỏ "Nhắc lại"; ý tưởng chứng minh có nhãn; $\nu^2-5\nu+1=0$; trường hợp biên đủ số | **đã làm** | tốt. Còn thiếu $\mathbf 1=\sum\gamma_i\psi_i$, hệ ra $\nu^2-5\nu+1=0$ và $\lambda_2$ |
| `s06-10` | bỏ cột "Số lần" và dòng "Mô hình"; thêm H3 | **đã làm** | tốt. Vạch τ đặt trên trục ngang là sửa đúng chỗ sai của đề xuất cũ |
| `s06-10` | "một vòng, mọi đồ thị"; "ba véc-tơ $h,a,h'$"; nhãn "λ₂ gần λ₁: chậm" | **không làm** | nhãn trường hợp xấu bị thay bằng "không có cận từ Δ", nên mặt trang mất ý xấu nhất |
| `s06-11` | giữ, sau khi `s06-09` có hệ $LL^{\mathsf T}h=\nu h$ | **điều kiện chưa đạt** | sinh viên vẫn chưa thấy $LL^{\mathsf T}$ hay cách lập hệ |

---

## 3. Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá | Chỗ lệch |
|---|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-10` đến `s01-12`); `s06-00` nhắc định nghĩa vòng tròn | đúng quy định: ứng dụng một lần ở mạch 1; NetworkX và Kleinberg đã xuống ghi chú diễn giả | — |
| Tính chất (có chứng minh) | `s06-01`, `s06-02` | có $L$, dãy tăng, định nghĩa và phép kiểm điểm cố định | **Lệch 1:** tính chất $N(cz)=N(z)$, có chứng minh một dòng trong ghi chú, xuất hiện lần đầu ở bước cài đặt (`s06-07`), trước cả khi được dùng ở bước đánh giá (`s06-08`). Đúng chỗ của nó là `s06-01` hoặc `s06-02`. **Lệch 2:** `s06-01` dùng chữ "hai lượt cộng" trước khi bước ý tưởng giải thích |
| Ý tưởng | `s06-03` | đúng | — |
| Mã giả, thủ tục con có tên | `s06-04` | đúng: bốn thủ tục con có tên, được gọi lại, nhãn bước trùng ghi chú | — |
| Chạy tay ngay sau mã giả, số và hình hiện dần | `s06-05`, `s06-06` | số hiện dần đúng; hình hiện dần chỉ ở vòng 2 | **Lệch 3:** vòng 1 không có hình, thậm chí không có danh sách liên kết, trong khi đây là chỗ sinh viên học cơ chế lần đầu. **Lệch 4 (nhỏ):** `s06-06` đổi cách trình bày đo thay đổi: `s06-05` dùng hàng bảng, `s06-06` dùng công thức chỉ cho C |
| Cài đặt, không mã | `s06-07` | đúng, không mã | **Lệch 5:** ý 3 nói về $LL^{\mathsf T}$, đối tượng của bước đánh giá, khi sinh viên chưa gặp nó |
| Đánh giá: bất biến và cách giữ | `s06-08` | đủ ba phần | Mệnh đề không có lý do; $LL^{\mathsf T}$ không hiển thị |
| Đánh giá: thời gian, bộ nhớ | `s06-10` | đủ | $n$, $\ell$, $24n$ chưa giải nghĩa trên mặt trang |
| Đánh giá: tốt nhất, xấu nhất, trung bình | `s06-09` (biên), `s06-10` | **một phần** | **Lệch 6:** mặt trang không nói chi phí một vòng như nhau với mọi đồ thị; trường hợp xấu "λ₂ gần λ₁ thì nhiều vòng" không còn trên trang nào; tổng chi phí = số vòng × $(8n+2\ell)$ không được nêu |
| Cải tiến | — | không có, có khai báo | chấp nhận được: ghi chú không có thuật toán cải tiến (tốc độ hội tụ nằm ở Đọc thêm) |
| Bài tập cuối mạch | `s06-11` | có | **Lệch 7:** ý (b) đòi giải $LL^{\mathsf T}h=\nu h$, nhưng mặt trang chưa từng cho $LL^{\mathsf T}$ hay cách lập hệ |

---

## 4. Vấn đề và đề xuất theo trang

Mọi đề xuất giữ nguyên 12 trang, không thêm trang (deck vẫn 71/72). Công thức hiển thị không tính vào số đếm theo `deck_lint.py`, nên phần lớn bổ sung đặt vào công thức hiển thị. Số đếm sau sửa là ước lượng, cần đo lại.

### `s06-01`: cho thấy tỉ số ổn định, nối ma trận với hình

1. **Dòng tỉ số, đặt trong công thức hiển thị dưới dãy $h$ (0 đơn vị):**
   $$\frac{h_{\mathrm B}}{h_{\mathrm A}}:\ 0{,}50\to0{,}41\to0{,}38,\qquad\frac{h_{\mathrm D}}{h_{\mathrm A}}:\ 0{,}67\to0{,}69\to0{,}71$$
   Sinh viên thấy số tuyệt đối tăng mãi còn tỉ số thì dừng dần, nên chia cho số lớn nhất không mất gì. Dòng này cố ý không đưa C vào để không lộ lời giải câu hỏi của mạch.
2. **Tô trên hình (lớp tĩnh, không fragment):** ba cạnh ra của A viền đậm, nhãn "hàng A"; hai cạnh vào B (từ A, D) nét đôi, nhãn "cột B". Nhãn ≤ 5 âm tiết nên tính 0 đơn vị. Cách tô khớp với phần in đậm trên ma trận.
3. **Số đếm:** giữ 26.

### `s06-02`: nói rõ $a^*$ là đích của phép lặp, nêu ý hai vai trò

1. Gắn nhãn trong công thức hiển thị: $\underbrace{0{,}209}_{\text{A: uy tín}}$ ở $a^*_{\mathrm A}$ và $\underbrace{1}_{\text{A: trung tâm}}$ ở $h^*_{\mathrm A}$. Một trang, hai thứ hạng khác nhau: đây là ý đồ của mạch.
2. Đổi dòng "Trực quan." thành: "**Trực quan.** Cặp trên là đích của phép lặp; điểm này tính từ điểm kia." Câu mới khoảng 12 đơn vị, câu cũ khoảng 10. Trang hiện 39/40, nên nếu vượt thì giữ câu cũ và ghi "(đích của phép lặp)" bằng `\text` trong công thức hiển thị.
3. Thêm vào **Việc của sinh viên** nửa còn lại của phép kiểm: $L^{\mathsf T}h^*=(0{,}358;\,1{,}717;\,1{,}717;\,1{,}358;\,0)$, chia cho 1,717 ra $a^*$.

### `s06-05`: cho sinh viên đủ dữ kiện để tự tính

1. **Thêm danh sách liên kết dạng công thức hiển thị** ngay trên bảng (0 đơn vị, trang vẫn không có hình nên trần vẫn 40):
   $$\mathrm A\to\mathrm B,\mathrm C,\mathrm D;\quad\mathrm B\to\mathrm A,\mathrm D;\quad\mathrm C\to\mathrm E;\quad\mathrm D\to\mathrm B,\mathrm C$$
   Đây là cách rẻ nhất để sửa Lệch 3. Cùng dạng với `s06-11`.
2. **Phương án mạnh hơn** nếu rút được về ≤ 30 đơn vị: chuyển lớp 1 và lớp 3 của H2 sang vòng 1. Lớp 1: "A, B, C, D, E nhận 1, 2, 2, 2, 1". Lớp 3: ba cạnh A → B, C, D nét đôi, "+1, +1, +1". Muốn vậy phải bỏ khoảng 9 đơn vị, chẳng hạn đưa "$\tau=10^{-3}$" xuống ghi chú diễn giả và rút câu hỏi còn "**Câu hỏi:** $h_{\mathrm C}$ về sau?". Tôi khuyên làm điểm 1 trước, điểm 2 nếu đo được.
3. Ô E của hàng *đo thay đổi*: thêm nhãn "chạy tiếp" bên cạnh viền đậm, để nối với tiêu đề trang sau.

### `s06-06`: đồng nhất đo thay đổi, sửa chồng nhãn

1. Đổi $\Delta_1$ thành công thức đủ (0 đơn vị): $\Delta_1=\max_i\lvert h^2_i-h^1_i\rvert=\tfrac{23}{174}\ (\text{ở C})\approx0{,}13>\tau$. Nếu muốn trùng `s06-05`, dùng hàng bảng $(0,\tfrac5{58},\tfrac{23}{174},\tfrac2{87},0)$, ô C viền đậm (thêm khoảng 3 đơn vị, lên 30/30).
2. **H2, chồng nhãn:** lớp 1 đặt "5/3" dưới B, lớp 2 lại đặt "a = 1" dưới B. Fragment chỉ thêm, không ẩn, nên hai nhãn sẽ đè nhau. Đặt "5/3" trong ô nhỏ bên phải B, sát đầu hai mũi tên vào.
3. **H2, thêm một nhãn cho hàng $h^2$:** "h = 1/29" trên C, viền đậm. Hình khi đó hiện đủ theo từng hàng và trỏ thẳng vào đối tượng của câu hỏi.
4. Lời giải: sửa "chưa chia" thành "không chia" cho đúng nghĩa.

### `s06-07`: bỏ tham chiếu tới trước

- Thay ý 3 ("Không lập $LL^{\mathsf T}$…") bằng một điểm cài đặt có sẵn trong ghi chú (§6.2, dòng 1226): "Nút cụt không cản phép lặp: E chỉ có $h=0$." Điểm này đối chiếu với phần bù nút cụt của PageRank.
- Chuyển ý "không lập $LL^{\mathsf T}$" sang bước kết thúc của `s06-08` (xem dưới), nơi $LL^{\mathsf T}$ đã có nghĩa.
- Số đếm giảm từ 39 xuống khoảng 36.

### `s06-08`: cho $LL^{\mathsf T}$ một khuôn mặt

1. **Ghép vào dòng kiểm đã có** (công thức hiển thị, 0 đơn vị):
   $$LL^{\mathsf T}=\begin{pmatrix}3&1&0&\underbrace{2}_{\text{A, D cùng trỏ B, C}}&0\\1&2&0&0&0\\0&0&1&0&0\\2&0&0&2&0\\0&0&0&0&0\end{pmatrix},\quad LL^{\mathsf T}\mathbf 1=(6,3,1,4,0),\ (LL^{\mathsf T})^2\mathbf 1=(29,12,1,20,0)$$
   Sinh viên thấy $LL^{\mathsf T}\mathbf 1$ là tổng hàng, và tổng này chính là dãy ở `s06-01`.
2. **Bước kết thúc:** "*kết thúc:* HITS là phép lặp lũy thừa trên $LL^{\mathsf T}$ nhưng không lập $LL^{\mathsf T}$: ma trận này có thể dày hơn $L$ nhiều." Câu mới thêm khoảng 8 đơn vị, lên khoảng 43. Phải bỏ cụm "có thể dày hơn $L$ nhiều" (còn khoảng 38) hoặc rút gọn Mệnh đề.
3. **Nút nhỏ:** bất biến ghi "với mọi $t\ge1$" nhưng bước khởi tạo kiểm $t=0$. Đổi thành $t\ge0$ (vì $N(\mathbf 1)=\mathbf 1$).
4. **Lý do của Mệnh đề** (ưu tiên thấp, do trần 40): đưa vào Việc của sinh viên câu "trang có liên kết ra luôn có $h>0$, nên trang có liên kết vào luôn có $a>0$".

### `s06-09`: cho sinh viên đi được từ $LL^{\mathsf T}$ tới $\lambda_1$, $\lambda_2$

1. **Ý tưởng chứng minh nối từ đầu tới cuối** (công thức hiển thị):
   $$\mathbf 1=\sum_i\gamma_i\psi_i\ \Rightarrow\ \frac{(LL^{\mathsf T})^t\mathbf 1}{\lambda_1^t}=\underbrace{\gamma_1\psi_1}_{(1)}+\sum_{i\ge2}\gamma_i\underbrace{\Big(\frac{\lambda_i}{\lambda_1}\Big)^t}_{(2)}\psi_i,\qquad h^t=N(\text{vế trái})\to N(\psi_1)$$
   Nhãn "$h^t=N(\cdot)$" nhắc lại bất biến ở `s06-08` và lý do chia cho $\lambda_1^t$ vô hại. Chú thích thêm "(3) $\gamma_i$: phần $\psi_i$ trong $h^0$", khoảng 5 đơn vị.
2. **Thay dòng $h^*$** ($h^*$ đã có ở `s06-02`) bằng đường đi tới phương trình (0 đơn vị):
   $$h_{\mathrm C}=h_{\mathrm E}=0,\ h_{\mathrm B}=\tfrac{h_{\mathrm A}}{\nu-2},\ h_{\mathrm D}=\tfrac{2h_{\mathrm A}}{\nu-2}\ \Rightarrow\ \nu^2-5\nu+1=0:\ \lambda_1\approx4{,}791,\ \lambda_2=2$$
   Phương trình này là mẫu cho ý (b) của `s06-11` (sửa Lệch 7) và cho giá trị $\lambda_2$ mà `s06-10` cần.
3. Trường hợp biên: viết $h^0=(1,1,1,1)\mapsto(1,0,1,0)$ để ký hiệu $\mapsto$ có nghĩa.
4. **Số đếm:** khoảng 41. Nếu vượt, bỏ vế "và $a^t\to N(L^{\mathsf T}\psi_1)$" khỏi câu Định lý ($a^*$ đã có ở `s06-02`).

### `s06-10`: đưa trường hợp xấu trở lại mặt trang

1. Hàng bảng: "một vòng, mọi đồ thị | $8n+2\ell$, gấp đôi PageRank"; "bộ nhớ | $24n$ byte: $h$, $a$, $h'$". Số đếm thêm khoảng 2 (ô bảng chỉ tính từ có chữ cái).
2. Trên H3:
   - giữ "không có cận từ Δ" nhưng đổi thành "Δ không cho cận" (4 âm tiết, dễ hiểu hơn);
   - thêm "λ₂ gần λ₁: chậm" ở góc trên phải, ≤ 5 âm tiết nên tính 0 đơn vị.
3. Trục ngang: các vòng 1, 2, 3, rồi một khoảng ngắt "⋯" trước vạch 7, để vạch dừng không nằm ngoài trục.
4. Định nghĩa $n$ và $\ell$ ở tiêu đề cột: "Phép toán ($n$ trang, $\ell$ liên kết)".
5. **Số đếm:** khoảng 30/30. Nếu vượt, bỏ "gấp đôi PageRank" khỏi ô và để ý đó cho ghi chú diễn giả.

### `s06-03`, `s06-04`, `s06-11`

- Giữ nguyên.
- Tùy chọn cho `s06-03`: thêm vào `dong-gop-hits.svg` một nút $k$ có cạnh $k\to j$, nhãn "một vòng: k → j → i". Hình khi đó gieo trực giác "đích chung" trước khi $LL^{\mathsf T}$ xuất hiện ở `s06-08`. Trang có hình, đang 23/30, nhãn ≤ 5 âm tiết nên không tốn thêm đơn vị nào.

---

## 5. Hình đề xuất (tóm tắt)

- **`hinh-5-18-slide.svg`, biến thể tô cho `s06-01`:** đồ thị năm trang như `s01-11`; ba cạnh A → B, C, D viền đậm, nhãn "hàng A"; cạnh A → B và D → B nét đôi, nhãn "cột B"; E nét đứt "không liên kết ra". Không dùng màu `term-*`.
- **H2 `nam-trang-hits-slide.svg` (`s06-06`):**
  - lớp 1: "5/3" trong ô bên phải B, không đặt dưới B;
  - thêm lớp cho hàng $h^2$: "h = 1/29" trên C, viền đậm;
  - lớp 4 giữ "trung tâm nhất" (A), "uy tín nhất" (B, C), "chỉ tới E";
  - nếu `s06-05` rút về được ≤ 30: bản vòng 1 với "nhận 1, 2, 2, 2, 1" và "+1, +1, +1".
- **H3 `sai-so-hits-slide.svg` (`s06-10`):**
  - ba cột 0,167; 0,056; 0,023;
  - mũi tên "×0,42" từ cột 2 sang cột 3, nhãn "≈ λ₂/λ₁";
  - khoảng ngắt "⋯" rồi vạch "τ = 10⁻³: vòng 7";
  - góc trên "λ₂ gần λ₁: chậm", góc dưới "Δ không cho cận".

---

## 6. Kiểm số liệu

Tôi đã tính lại theo $L$ mọi số trên mặt trang của mạch 6. Tất cả đều đúng:
- ma trận $L$; hàng A ghi B, C, D; cột B ghi A, D;
- dãy không chia $(6,3,1,4,0)$, $(29,12,1,20,0)$, $(139,53,1,98,0)$;
- `s06-02`: $La^*=(2{,}791;1;0;2;0)$, chia ra $(1;0{,}358;0;0{,}717;0)$. Đề xuất bổ sung: $L^{\mathsf T}h^*=(0{,}358;1{,}717;1{,}717;1{,}358;0)$, chia ra $a^*$;
- vòng 1: $a^1$, $(3,\tfrac32,\tfrac12,2,0)$, $h^1$, $\lvert h^1-h^0\rvert=(0,\tfrac12,\tfrac56,\tfrac13,1)$;
- vòng 2: $(\tfrac12,\tfrac53,\tfrac53,\tfrac32,\tfrac16)$, $a^2$, $(\tfrac{29}{10},\tfrac65,\tfrac1{10},2,0)$, $h^2$, $\lvert h^2-h^1\rvert=(0,\tfrac5{58},\tfrac{23}{174},\tfrac2{87},0)$, lớn nhất ở C;
- $h_{\mathrm C}^t=\tfrac16,\tfrac1{29},\tfrac1{139}$;
- tổng hàng của $LL^{\mathsf T}$ là $(6,3,1,4,0)$; hệ ra $\nu^2-5\nu+1=0$; $\lambda_2=2$; $\lambda_2/\lambda_1\approx0{,}417$;
- sai số 0,167; 0,056; 0,023; tỉ số giữa hai cột cuối ≈ 0,41. Nhãn mũi tên đặt đúng giữa cột 2 và cột 3, vì tỉ số giữa cột 1 và cột 2 chỉ ≈ 0,33;
- $8n+2\ell$.

---

## 7. Chấm điểm

Mục Kể lại như sinh viên chưa làm được đầy đủ chỉ từ mặt trang và hình:
- nghĩa của $LL^{\mathsf T}$ (`s06-07`, `s06-08`, `s06-09`);
- nguồn gốc $a^*$ (`s06-02`);
- dữ kiện để tự tính vòng 1 (`s06-05`);
- $\gamma_i$, $\lambda_2$ (`s06-09`, `s06-10`).

Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" chưa đạt 9. So với vòng trước, mọi tiêu chí đều tăng rõ, nhờ sợi số 6 → 29 → 139 chạy xuyên từ `s06-01` qua `s06-06` tới `s06-08`, cùng hai hình H2, H3.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
