# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Xếp hạng theo hai vai trò: HITS", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `168253a` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach6-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Rà soát storyboard mạch 6 (vòng 3): Xếp hạng theo hai vai trò, HITS (Bài 04)

Mã trang viết gọn: `s06-05` là `lec04-s06-05`. Tài liệu đã đọc: `storyboard-mach.md`, `nhan-xet-truoc.md`, `storyboard-chung.md`, cùng §1.3 và §6 của `ghi-chu.md`. Báo cáo này không ghi ra tệp nào.

**Tóm tắt.** Bản này đã sửa cả bốn lỗ hổng lớn mà lần trước nêu là phải sửa trước:
- $LL^{\mathsf T}$ đã hiện trên `s06-08`, có nhãn "A, D cùng trỏ B, C";
- `s06-05` đã có hình hiện dần theo lớp;
- $\lambda_2$ đã có trên mặt trang;
- trường hợp xấu "λ₂ gần λ₁: chậm" đã trở lại hình ở `s06-10`.

Còn năm chỗ sinh viên chưa tự kể lại được, theo thứ tự cần sửa:
1. **Vòng lập luận chưa khép.** Không trang nào nói giới hạn $N(\psi_1)$ ở `s06-09` chính là cặp $(a^*,h^*)$ ở `s06-02`. Vì vậy $a^*$ vẫn "từ trên trời rơi xuống".
2. **Bảng so sánh ở `s06-03` mâu thuẫn với chính nó.** Cột PageRank ghi "không chia" ở hàng 3, nhưng hàng 2 vừa ghi $r_i/d_i$.
3. **$\lambda_2=2$ ở `s06-09` không suy ra được.** Phương trình $\nu^2-5\nu+1=0$ cho nghiệm thứ hai là 0,209, không phải 2.
4. **`s06-06` thiếu hàng xuất phát $h^1$.** Ngoài ra $\Delta_0$ của vòng 1 lại hiện sau khi vòng 2 đã tính xong.
5. **Trang `s06-10`:** trục "sai số" không nói đo so với cái gì, và nhãn "Δ không cho cận" vẫn khó hiểu.

---

## 1. Kể lại như sinh viên

*(Sinh viên chỉ đọc mục "Mặt trang" và hình dự kiến của mạch 6.)*

### 1.1 Ý đồ của phần này

"Mỗi trang có hai vai. Trang trung tâm trỏ tới những trang uy tín tốt. Trang uy tín được những trang trung tâm tốt trỏ tới (`s06-00`). Hai điểm định nghĩa vòng qua nhau nên phải tính bằng phép lặp (`s06-02`). Lặp mà không chia thì số phình ra 6, 29, 139, nhưng tỷ số giữa các trang gần như đứng yên (`s06-01`), nên sau mỗi lượt chia cho số lớn nhất. Mạch đi từ ma trận kề và dãy số tăng nhanh, qua định nghĩa cặp $(a,h)$, thuật toán HITS và hai vòng chạy tay, tới chứng minh HITS là phép lặp lũy thừa trên $LL^{\mathsf T}$, giới hạn của nó và chi phí $8n+2\ell$ mỗi vòng."

Chỗ em chưa kể được:
- **"Chia đi không mất gì":** em tự đoán được từ dòng tỷ số, nhưng trang không nói thành câu (`s06-01`). Tính chất $N(cz)=N(z)$ chỉ xuất hiện ở trang cài đặt (`s06-07`).
- **"Lặp như vòng 1" là lặp cái gì:** không rút ra được từ trang chiếu (`s06-01`). Trong mạch 6 chưa có "vòng 1" nào; phải đến `s06-02` em mới biết hai lượt cộng.

### 1.2 Từng phương pháp

**(a) Lặp hai lượt cộng, không chia (`s06-01`)**
- *Ý tưởng:* lặp hai tổng mà không chuẩn hóa.
- *Từng bước:* chỉ rút ra được một phần. "Như vòng 1" trỏ về mạch mở đầu, nên đọc riêng mạch 6 thì chưa biết một lượt làm gì.
- *Vì sao phải bỏ:* $h_{\mathrm A}$ đi 6, 29, 139, còn $h_{\mathrm B}/h_{\mathrm A}$ và $h_{\mathrm D}/h_{\mathrm A}$ ổn định dần. Em kể được.

**(b) HITS (`s06-02` đến `s06-06`)**
- *Ý tưởng trong một câu:* mỗi trang lấy tổng điểm trung tâm của các trang trỏ tới nó làm điểm uy tín, rồi lấy tổng điểm uy tín vừa tính của các trang nó trỏ tới làm điểm trung tâm; sau mỗi lượt chia cho số lớn nhất.
- *Từng bước:* kể được từ listing `s06-04`:
  1. cho mọi trang điểm trung tâm 1;
  2. *lượt uy tín:* duyệt từng liên kết, cộng nguyên $h$ của nguồn vào $a$ của đích, rồi chia cho số lớn nhất;
  3. *lượt trung tâm:* mỗi trang cộng $a$ vừa tính của các đích, rồi chia cho số lớn nhất;
  4. đo thay đổi lớn nhất của $h$; nếu không quá $\tau$ thì dừng, không thì sang vòng sau, tối đa $K$ vòng.
- *Chạy tay vòng 1 (`s06-05`):* kể được. Hình cho em thấy mỗi trang nhận số cạnh vào (1, 2, 2, 2, 1), chia 2, A cộng +1, +1, +1 được 3, chia 3. Riêng C, nhân vật của câu hỏi, chỉ có kết quả "h = 1/6". Hình không cho thấy C nhận 1/2 từ E; em phải tự tra bảng.
- *Chạy tay vòng 2 (`s06-06`):* hình cho em thấy B nhận 1 và 2/3, A cộng +1, +1, +9/10, C còn 1/29. Nhưng để làm việc được giao ("tính lượt uy tín của B từ $h^1$"), em cần $h^1$, mà **$h^1$ không có trên `s06-06`**. Nó chỉ có ở trang trước, và một phần trên nhãn cạnh "1", "2/3".
- *Vì sao giải được bài toán:*
  - `s06-08` cho em biết HITS là phép lặp lũy thừa trên $LL^{\mathsf T}$. Em kể được ô (A, D) bằng 2 vì A và D cùng trỏ B, C, và tổng hàng $(6,3,1,4,0)$ chính là dãy ở `s06-01`. Tốt.
  - `s06-09` cho em thấy $h^t\to N(\psi_1)$. Còn **giới hạn này có phải là $h^*$, cặp "thỏa định nghĩa" ở `s06-02`, hay không thì không rút ra được từ trang chiếu (`s06-02`, `s06-09`)**. Nguồn gốc của $a^*\approx(0{,}209;1;1;0{,}791;0)$ vì thế cũng không rút ra được (`s06-02`).
- *Khác PageRank (`s06-03`):*
  - Hai hàng đầu kể được: hai véc-tơ thay vì một; chuyển nguyên điểm thay vì $r_i/d_i$.
  - Hàng 3 ghi PageRank "không chia", ngay dưới ô $r_i/d_i$. Em hiểu thành "PageRank không chia mà sao số không phình như `s06-01`?". **Vì sao PageRank không cần chuẩn hóa thì không rút ra được từ trang chiếu (`s06-03`).**
  - Nhãn hình "một vòng: k → j → i" làm em tưởng có liên kết j → i.
- *Câu hỏi của mạch:* em trả lời được (b). Lời giải nối với dãy không chia: $h_{\mathrm C}$ luôn bằng 1, còn $h_{\mathrm A}$ tăng 6, 29, 139.

**(c) Bốn thủ tục con (`s06-04`):** kể lại được.

### 1.3 Từng công thức chính

| Công thức (trang) | Em kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $L_{ij}=1$ khi $i\to j$ (`s06-01`) | hàng A là các đích của A, cột B là các nguồn của B; hình tô đúng các cạnh đó | — (chỉ cần nói rõ cạnh A → B mang cả hai kiểu tô, xem mục 4) |
| dãy $6\to29\to139$ và dòng tỷ số (`s06-01`) | số tuyệt đối phình, tỷ số ổn định | "vòng" là gì; tỷ số tiến tới đâu (`s06-01`) |
| $a=N(L^{\mathsf T}h)$, $h=N(La)$, $N(z)=z/\max z_i$ (`s06-02`) | (1) cộng $h$ của trang nguồn; (2) cộng $a$ của trang đích; (3) chia cho số lớn nhất. Phép kiểm $La^*\to h^*$ làm được | $a^*$ lấy từ đâu; $a^*_{\mathrm A}=0{,}209$ đặt cạnh $h^*_{\mathrm A}=1$ để nói điều gì (`s06-02`) |
| $\Delta_0$, $\Delta_1$ (`s06-06`) | thay đổi lớn nhất, ở E rồi ở C; $0{,}13>\tau$ nên chạy tiếp | — (chỉ lệch thứ tự, xem mục 3) |
| bất biến $h^t=N((LL^{\mathsf T})^th^0)$ (`s06-08`) | khởi tạo; duy trì nhờ $N(cz)=N(z)$; kiểm 6, 29 bằng tổng hàng | vì sao Mệnh đề "luôn chia cho số dương" đúng (`s06-08`, nhẹ: lý do nằm ở Việc của sinh viên) |
| khai triển $\frac{(LL^{\mathsf T})^t\mathbf 1}{\lambda_1^t}=\gamma_1\psi_1+\sum\gamma_i(\lambda_i/\lambda_1)^t\psi_i$ (`s06-09`) | (1) phần $\psi_i$ trong $\mathbf 1$; (2) phần còn lại; (3) co về 0 | vì sao chia cho $\lambda_1^t$ không đổi $h^t$; từ khai triển tới "$h^t\to N(\psi_1)$" còn thiếu một mắt nối (`s06-09`) |
| $\nu^2-5\nu+1=0$, $\lambda_1\approx4{,}791$, $\lambda_2=2$ (`s06-09`) | $\lambda_1$ là nghiệm lớn, thế từ hàng A | **$\lambda_2=2$:** nghiệm kia của phương trình là 0,209, nên em không biết 2 từ đâu ra (`s06-09`) |
| trường hợp biên $h^0=(1,1,1,1)\mapsto(1,0,1,0)$ (`s06-09`) | hai điểm đầu khác nhau, hai giới hạn khác nhau | — |
| $8n+2\ell$; $24n$ byte; sai số nhân $\lambda_2/\lambda_1$ (`s06-10`) | cộng bảng ra $8n+2\ell$; ×0,42 mỗi vòng; λ₂ gần λ₁ thì chậm | "sai số" đo so với cái gì; "Δ không cho cận" nghĩa là gì; $24n$ gồm những gì; tổng chi phí = số vòng × $(8n+2\ell)$ (`s06-10`) |

**Chỗ cần sửa trước hết:**
- `s06-02` và `s06-09`: nối giới hạn với $(a^*,h^*)$;
- `s06-03`: hàng 3 của bảng;
- `s06-09`: nguồn gốc của $\lambda_2$ và mắt nối $h^t=N(\cdot)$;
- `s06-06`: thêm hàng $h^1$;
- `s06-10`: trục sai số và nhãn Δ.

---

## 2. Đề xuất lần trước đã được thực hiện đến đâu

| Trang | Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|---|
| `s06-01` | dòng tỷ số trong công thức hiển thị | **đã làm** | tốt; số đúng (mục 6). Thiếu một câu hoặc nhãn kết luận "tỷ số ổn định" |
| `s06-01` | tô "hàng A", "cột B" trên hình | **đã làm** | tốt. Cạnh A → B vừa thuộc hàng A vừa thuộc cột B, nên mô tả hình phải nói cạnh này mang cả hai kiểu tô |
| `s06-02` | nhãn uy tín/trung tâm của A dưới 0,209 và 1 | **làm một phần** | nhãn chỉ là ký hiệu $a^*_{\mathrm A}$, $h^*_{\mathrm A}$, không có chữ. Ý "một trang, hai thứ hạng" chưa thành lời |
| `s06-02` | "Trực quan." nêu "đích của phép lặp", hoặc phương án dự phòng: đặt cụm này vào công thức hiển thị | **không làm** | trang ghi "đo 43/40 nên giữ câu cũ" nhưng bỏ luôn phương án dự phòng (0 đơn vị). Đây là lỗ hổng số 1 còn lại |
| `s06-02` | Việc của sinh viên: nửa kiểm còn lại $L^{\mathsf T}h^*\to a^*$ | **không làm** | nhẹ |
| `s06-05` | đủ dữ kiện để tự tính; phương án mạnh: hình lớp cho vòng 1 | **đã làm theo phương án mạnh** | rất tốt: năm lớp khớp năm hàng; τ và Δ đã sang trang sau để vừa trần 30 |
| `s06-06` | $\Delta_1$ dạng max đủ; "5/3" bên phải B; lớp "h = 1/29"; "không chia" | **đã làm cả bốn** | tốt. Phát sinh: $\Delta_0$ nằm sau vòng 2 (mục 3, Lệch 2) |
| `s06-07` | thay ý $LL^{\mathsf T}$ bằng ý nút cụt | **đã làm** | tốt |
| `s06-08` | hiện $LL^{\mathsf T}$ có nhãn (A, D); "không lập $LL^{\mathsf T}$" ở bước kết thúc; $t\ge0$; lý do của Mệnh đề trong Việc | **đã làm cả bốn** | tốt; sửa được lỗ hổng gây nhiều hệ quả nhất của lần trước |
| `s06-09` | $\mathbf 1=\sum\gamma_i\psi_i$ có nhãn | **đã làm** | tốt |
| `s06-09` | vế "$h^t=N(\text{vế trái})\to N(\psi_1)$" | **không làm** | mắt nối từ khai triển tới định lý còn hở |
| `s06-09` | đường tới $\nu^2-5\nu+1=0$; $\lambda_2=2$; ký hiệu $h^0\mapsto$; bỏ vế $a^t$ | **đã làm** | tốt, nhưng $\lambda_2=2$ đứng trơ trọi (mục 1.3) |
| `s06-10` | "một vòng, mọi đồ thị"; $n$, $\ell$ ở tiêu đề cột; "Δ không cho cận"; "λ₂ gần λ₁: chậm"; khoảng ngắt trên trục | **đã làm** | tốt |
| `s06-10` | "$24n$ byte: $h$, $a$, $h'$" | **không làm** | nhẹ; trang đã 30/30 |
| `s06-03` | (tùy chọn) nút $k$ và nhãn "một vòng: k → j → i" | **đã làm** | ý hay: gieo trước "đích chung" của $LL^{\mathsf T}$. Nhưng mũi tên "j → i" ngược chiều liên kết (mục 4) |
| `s06-11` | giữ, sau khi có $LL^{\mathsf T}$ và cách lập hệ | **điều kiện đã đạt** | tốt |

Lần trước nêu bốn lỗ hổng chính. Bản này đóng hẳn ba: $LL^{\mathsf T}$, hình vòng 1, trường hợp xấu. Lỗ hổng thứ tư chỉ đóng một nửa: $\lambda_2$ đã có nhưng chưa có đường suy ra, còn nguồn gốc $a^*$ thì vẫn hở.

---

## 3. Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá | Chỗ lệch |
|---|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-10` đến `s01-12`); `s06-00` nhắc hai vai trò | đúng quy định: ứng dụng nêu một lần ở mạch 1; NetworkX và Kleinberg đã xuống ghi chú diễn giả | — |
| Tính chất (có chứng minh) | `s06-01`, `s06-02` | dãy tăng, tỷ số ổn định, định nghĩa, phép kiểm điểm cố định | **Lệch 1 (còn từ lần trước):** tính chất $N(cz)=N(z)$ có chứng minh một dòng ($\frac{cz}{c\max z}$), là lý do chuẩn hóa không mất thông tin. Nó vẫn xuất hiện lần đầu ở bước cài đặt (`s06-07`). Chỗ đúng là `s06-02`, cạnh $N(z)$ |
| Ý tưởng | `s06-03` | đúng vị trí | hàng 3 sai nội dung (mục 4) |
| Mã giả, thủ tục con có tên | `s06-04` | đúng: bốn thủ tục con có tên, được gọi lại, nhãn bước trùng ghi chú | — |
| Chạy tay ngay sau mã giả, số và hình hiện dần | `s06-05`, `s06-06` | cả hai vòng có hình hiện theo hàng | **Lệch 2:** vòng 1 dừng sau *chuẩn hóa*, thiếu bước *đo thay đổi* và *dừng* của listing. $\Delta_0$ hiện ở `s06-06` sau bốn hàng của vòng 2, tức đảo thứ tự so với listing. **Lệch 3:** `s06-06` là trang tiếp nhưng không có trạng thái vào ($h^1$), trong khi `s06-05` có hàng $h^0$ hiện sẵn |
| Cài đặt, không mã | `s06-07` | đúng, không mã | chứa tính chất của bước 4 (Lệch 1) |
| Đánh giá: bất biến và cách giữ | `s06-08` | đủ khởi tạo, duy trì, kết thúc; có $LL^{\mathsf T}$ | — |
| Đánh giá: tính đúng của đầu ra | `s06-09` | có định lý, ý tưởng chứng minh, trường hợp biên | **Lệch 4:** không nói giới hạn thỏa định nghĩa ở `s06-02`. Ghi chú có phần (c) của Định lý 04.28 ($a^*=N(L^{\mathsf T}h^*)$, $h^*=N(La^*)$) và Ví dụ 04.14 ($h^*$ chính là số ở `s06-02`) |
| Đánh giá: thời gian, bộ nhớ | `s06-10` | đủ | $24n$ chưa giải nghĩa (nhẹ) |
| Đánh giá: tốt nhất, xấu nhất, trung bình | `s06-09` (biên), `s06-10` | **gần đủ** | **Lệch 5 (nhẹ):** chi phí một vòng như nhau với mọi đồ thị và λ₂ gần λ₁ thì chậm đều đã có. Còn thiếu câu tổng chi phí = số vòng × $(8n+2\ell)$, và câu "không có cận số vòng chung" (bước trung bình) |
| Cải tiến | — | không có, có khai báo | chấp nhận được: ghi chú chỉ có tốc độ hội tụ ở Đọc thêm, không có thuật toán cải tiến |
| Bài tập cuối mạch | `s06-11` | đúng | — |

---

## 4. Vấn đề và đề xuất theo trang

Mọi đề xuất giữ nguyên 12 trang, không thêm trang (deck vẫn 71/72). Theo `deck_lint.py`, công thức hiển thị và nhãn hình ≤ 5 âm tiết không tính vào số đếm. Số đếm sau sửa là ước lượng, cần đo lại.

### `s06-02`: nói rõ cặp trên là đích của phép lặp (ưu tiên 1)

1. **Gắn nhãn đích vào công thức hiển thị (0 đơn vị):** đặt $\overbrace{\qquad}^{\text{đích của phép lặp}}$ trên dòng $a^*\ldots h^*$. Đây là phương án dự phòng lần trước đã nêu cho trường hợp câu "Trực quan." vượt trần.
2. **Đưa tính chất của bước 4 về đúng chỗ (0 đơn vị):** viết dòng định nghĩa $N$ thành
   $$N(z)=\frac{z}{\max_iz_i},\qquad N(cz)=\frac{cz}{c\max_iz_i}=N(z)\ \ (c>0)$$
   Sửa được Lệch 1. Ý 2 của `s06-07` khi đó chỉ cần nhắc lại "vì $N(cz)=N(z)$", không phải giới thiệu.
3. **Nhãn chữ cho hai vai trò (0 đơn vị):** đổi hai nhãn ký hiệu thành $\underbrace{0{,}209}_{\text{A: uy tín}}$ và $\underbrace{1}_{\text{A: trung tâm}}$. Một trang có hai thứ hạng khác nhau: đây là lý do mạch tồn tại, đáng được nói thành chữ.
4. **Việc của sinh viên:** thêm nửa kiểm còn lại, $L^{\mathsf T}h^*=(0{,}358;1{,}717;1{,}717;1{,}358;0)$, chia cho 1,717 ra $a^*$.

### `s06-03`: sửa hàng 3 và nhãn hình (ưu tiên 2)

1. **Hàng "sau mỗi lượt":** đổi ô PageRank "không chia" thành "tổng tự giữ bằng 1" (đúng câu của ghi chú: "thay cho giữ tổng bằng 1"). Số đếm thêm khoảng 2, lên 25/30. Sinh viên khi đó hiểu: PageRank chia ở từng cạnh ($r_i/d_i$) nên tổng không đổi; HITS chuyển nguyên điểm nên tổng phình (dãy 6, 29, 139), vì vậy phải chia sau mỗi lượt. Ba hàng của bảng thành một chuỗi nhân quả.
2. **Nhãn hình:** đổi "một vòng: k → j → i" thành "k, i cùng trỏ j" (5 âm tiết). Mũi tên "j → i" ngược chiều liên kết $i\to j$, trong khi sinh viên vừa học $L_{ij}=1$ khi $i\to j$. Nếu muốn giữ ý dòng chảy, thêm nhãn thứ hai "$h_k$ tới $h_i$" dọc đường cong qua $j$.
3. Nhãn mới khớp nguyên văn legend "(1) A, D cùng trỏ B, C" ở `s06-08`. Sinh viên gặp lại cùng một hình ảnh khi $LL^{\mathsf T}$ xuất hiện.

### `s06-09`: khép vòng từ khai triển tới $h^*$ và $\lambda_2$ (ưu tiên 3)

1. **Mắt nối $N$ (0 đơn vị):** nối thêm vào cuối dòng khai triển:
   $$\ldots\qquad h^t=N\Big(\frac{(LL^{\mathsf T})^t\mathbf 1}{\lambda_1^t}\Big)\longrightarrow N(\psi_1)=h^*$$
   Sinh viên thấy hai điều: chia cho $\lambda_1^t$ vô hại nhờ $N(cz)=N(z)$, và giới hạn chính là $h^*$ ở `s06-02`. Sửa được Lệch 4.
2. **Nguồn gốc $\lambda_2$ (0 đơn vị):** thay "$\lambda_2=2$" bằng
   $$\nu=2:\ LL^{\mathsf T}(0,-2,0,1,0)=2\,(0,-2,0,1,0)\ \Rightarrow\ \lambda_2=2$$
   Kiểm được bằng $LL^{\mathsf T}$ ở trang trước: hàng A cho $-2+2=0$, hàng B cho $-4$, hàng D cho 2. Nên ghi thêm vào Việc của sinh viên: "nghiệm 0,209 của phương trình bậc hai nhỏ hơn 2". Không có ý này, sinh viên dễ nhầm $\lambda_2\approx0{,}209$, và khi đó nhãn "≈ λ₂/λ₁" ở `s06-10` sai thành 0,04.
3. **Nối với `s06-01` (0 đơn vị, tùy chọn nhưng rất đáng làm):** thêm "$139/29\approx4{,}79\approx\lambda_1$". Dãy phình ở trang đầu mạch phình với hệ số $\lambda_1$, còn tỷ số $0{,}38\to0{,}358$ và $0{,}71\to0{,}717$ tiến tới $h^*$. Một dòng này gom cả mạch về một hình ảnh: số tuyệt đối nhân $\lambda_1$ mỗi vòng, hướng tiến tới $\psi_1$.
4. Trang có thêm hai, ba dòng công thức hiển thị. Nên tách dòng $\nu$ thành hai hàng căn trái, để không vượt bề ngang 1280 px.

### `s06-06`: trạng thái vào và thứ tự đo thay đổi (ưu tiên 4)

1. **Thêm hàng $h^1$ hiện sẵn**, như hàng $h^0$ ở `s06-05`: "$h^1$ | 1 | 1/2 | 1/6 | 2/3 | 0" (khoảng +1 đơn vị). Hình thêm lớp 0 hiện sẵn: nhãn "h = 1", "h = 1/2", "h = 1/6", "h = 2/3", "h = 0" bên trái mỗi đỉnh. Phía phải B dành cho "5/3", phía dưới cho "a = …", phía trên A, C cho "29/10", "h = 1/29". Trên C, sinh viên khi đó thấy cạnh nhau "h = 1/6" (vào) và "h = 1/29" (ra).
2. **Tách dòng đo thay đổi thành hai fragment** cho đúng listing (sửa Lệch 2):
   - fragment 1, trước hàng *lượt uy tín*: "*đo thay đổi:*" $\Delta_0=\max_i\lvert h^1_i-h^0_i\rvert=1\ (\mathrm E)>\tau$, tức vòng 1 chưa dừng;
   - fragment 6, sau hàng $h^2$: $\Delta_1=\tfrac{23}{174}\approx0{,}13\ (\mathrm C)>\tau$.

   Fragment tăng từ 6 lên 7; số đếm khoảng 28–29/30.
3. **Lớp 3 của hình:** thêm cạnh C → E nét đôi, nhãn "+1/10", ô trên C ghi "1/10". Cạnh này nét đôi ở lớp 3, nên lớp 4 không vẽ lại nó bằng nét đứt (fragment chỉ thêm); lớp 4 chỉ thêm khung nhãn "chỉ tới E" cạnh C.
4. **Nhãn lớp 1:** đổi "1", "2/3" thành "+1", "+2/3", cùng quy ước "+" với lớp 3, để sinh viên không đọc nhầm thành trọng số cạnh.

### `s06-05`: cho thấy cơ chế của C, không lộ số trước

1. **Lớp 3:** thêm cạnh C → E nét đôi, nhãn "+1/2", ô trên C ghi "1/2". Câu hỏi của mạch nói về C; hình phải cho thấy điểm trung tâm của C chỉ đến từ E.
2. **Phương án (c) "giữ $\tfrac16$" lộ giá trị $h^1_{\mathrm C}$** trước khi fragment hiện ra, và loại ngay (a). Đổi thành "(c) dừng ở một số dương" (số đếm gần như giữ nguyên).

### `s06-10`: trục sai số và nghĩa của Δ (ưu tiên 5)

1. **Nhãn trục dọc:** đổi "sai số" thành "sai số so với h*" (5 âm tiết), để nối với `s06-02` và `s06-09`. Hiện ý này chỉ có trong `<desc>`.
2. **Nhãn mũi tên:** ba cột ghi 0,056 và 0,023 cho tỷ số 0,41, nên đổi "×0,42" thành "×0,41". Có thể giữ "≈ λ₂/λ₁", vì $2/4{,}791\approx0{,}417$.
3. **Câu dưới bảng:** thay "Sai số nhân khoảng λ₂/λ₁ mỗi vòng." (khoảng 8 đơn vị) bằng hai phần, số đếm giữ khoảng 30/30:
   - một công thức hiển thị (0 đơn vị): $$\text{tổng}=\text{số vòng}\times(8n+2\ell),\qquad \text{sai số}_{t+1}\approx\frac{\lambda_2}{\lambda_1}\,\text{sai số}_t=\frac{2}{4{,}791}\,\text{sai số}_t$$
   - một câu chữ: "$\Delta$ nhỏ chưa bảo đảm sai số nhỏ." (khoảng 8 đơn vị).

   Câu này giải nghĩa nhãn "Δ không cho cận" và đối chiếu ngầm với cận $\frac{\beta}{1-\beta}\Delta_t$ của mạch 2. Công thức thêm tổng chi phí, sửa Lệch 5.
4. $24n$ byte ($h$, $a$, $h'$): để ở ghi chú diễn giả nếu trang không còn chỗ.

### `s06-01`: kết luận của dòng tỷ số, và cạnh A → B

1. Đổi "Lặp như vòng 1, không chia, điểm trung tâm tăng nhanh:" thành "Lặp lượt uy tín, lượt trung tâm, không chia:" (số đếm gần như giữ). Câu mới gọi tên hai lượt thay cho "vòng 1", thứ chưa có trong mạch 6.
2. Gắn $\underbrace{\ \cdots\ }_{\text{ổn định}}$ dưới dòng tỷ số (0 đơn vị). Ý "chia đi không mất gì" khi đó thành lời, và $N(cz)=N(z)$ ở `s06-02` đến đúng lúc.
3. **Mô tả hình:** cạnh A → B vừa "viền đậm" (hàng A) vừa "nét đôi" (cột B). Ghi rõ cạnh này mang cả hai kiểu tô. Nhãn "hàng A" đặt ở gốc chùm ba cạnh gần A, nhãn "cột B" ở đầu mũi tên gần B, để hai nhãn không tranh nhau một cạnh.

### `s06-07`, `s06-08`, `s06-04`, `s06-11`

- `s06-07`: sau khi $N(cz)=N(z)$ lên `s06-02`, ý 2 giữ nguyên chữ nhưng giờ chỉ là nhắc lại. Trang đang 40/40, không thêm gì.
- `s06-08`: giữ nguyên. Tùy chọn (0 đơn vị): legend "(1) A, D cùng trỏ B, C" đã khớp nhãn hình mới ở `s06-03`.
- `s06-04`: giữ nguyên. Một điểm nhỏ: nhãn bước lúc đứng dòng riêng (*lượt uy tín*), lúc nằm cuối dòng (*khởi tạo*, *dừng*). Chấp nhận được do trần 40 ký tự.
- `s06-11`: giữ nguyên. Tùy chọn (khoảng +9 đơn vị, 37/60): thêm gợi ý của ghi chú "phương trình bậc ba đổi dấu trên [4, 5]", vì ý (b) đòi bốn chữ số thập phân mà cách lập hệ ở `s06-09` chỉ dẫn tới phương trình bậc hai.

---

## 5. Hình đề xuất (tóm tắt)

- **`hinh-5-18-hang-cot-slide.svg` (`s06-01`):** giữ như mô tả. Cạnh A → B vừa viền đậm vừa nét đôi; nhãn "hàng A" ở gốc chùm cạnh ra của A, "cột B" sát đầu mũi tên vào B; E nét đứt "không liên kết ra".
- **`dong-gop-hits-slide.svg` (`s06-03`):** giữ hai cạnh $i\to j$, $k\to j$ và hai mũi tên "$h_i\to a_j$", "$a_j$ mới → $h_i$". Thay nhãn "một vòng: k → j → i" bằng "k, i cùng trỏ j"; nếu cần ý dòng chảy, thêm nhãn "$h_k$ tới $h_i$" dọc đường cong qua $j$.
- **`nam-trang-hits-vong1-slide.svg` (`s06-05`):** lớp 3 thêm C → E nét đôi "+1/2" và ô "1/2" trên C; các lớp khác giữ nguyên.
- **`nam-trang-hits-slide.svg` (`s06-06`):**
  - lớp 0 (mới, hiện sẵn): "h = …" bên trái mỗi đỉnh, theo $h^1$;
  - lớp 1: "+1", "+2/3" trên hai cạnh vào B; "5/3" bên phải B;
  - lớp 3: thêm C → E nét đôi "+1/10";
  - lớp 4: khung "trung tâm nhất" (A), "uy tín nhất" (B, C), khung nhãn "chỉ tới E" cạnh C, không đổi nét cạnh C → E.
- **`sai-so-hits-slide.svg` (`s06-10`):**
  - trục dọc "sai số so với h*";
  - ba cột 0,167; 0,056; 0,023;
  - mũi tên "×0,41" từ cột 2 sang cột 3, nhãn "≈ λ₂/λ₁";
  - khoảng ngắt rồi vạch "τ = 10⁻³: vòng 7";
  - góc trên "λ₂ gần λ₁: chậm", góc dưới "Δ không cho cận".

---

## 6. Kiểm số liệu

Đã tính lại theo $L$ mọi số trên mặt trang của mạch 6:
- **`s06-01`:**
  - $L$ đúng; hàng A ghi B, C, D; cột B ghi A, D;
  - dãy không chia $(6,3,1,4,0)$, $(29,12,1,20,0)$, $(139,53,1,98,0)$ đúng;
  - tỷ số $h_{\mathrm B}/h_{\mathrm A}$: 0,500; 0,414; 0,381, đúng;
  - tỷ số $h_{\mathrm D}/h_{\mathrm A}$: 0,667; 0,690; 0,705, làm tròn 0,71, đúng.
- **`s06-02`:** $La^*$ có thành phần A bằng $1+1+0{,}791=2{,}791$, B bằng $0{,}209+0{,}791=1$, C bằng 0, D bằng 2. Chia ra $(1;0{,}358;0;0{,}717;0)$, đúng.
- **`s06-05`:** $(1,2,2,2,1)$, $a^1$, $(3,\tfrac32,\tfrac12,2,0)$, $h^1=(1,\tfrac12,\tfrac16,\tfrac23,0)$ đúng.
- **`s06-06`:**
  - $(\tfrac12,\tfrac53,\tfrac53,\tfrac32,\tfrac16)$, $a^2=(\tfrac3{10},1,1,\tfrac9{10},\tfrac1{10})$, $(\tfrac{29}{10},\tfrac65,\tfrac1{10},2,0)$, $h^2$ đúng;
  - $\lvert h^1-h^0\rvert=(0,\tfrac12,\tfrac56,\tfrac13,1)$, nên $\Delta_0=1$ ở E;
  - $\lvert h^2-h^1\rvert=(0,\tfrac5{58},\tfrac{23}{174},\tfrac2{87},0)$, nên $\Delta_1=\tfrac{23}{174}$ ở C;
  - $h_{\mathrm C}^t=\tfrac16,\tfrac1{29},\tfrac1{139}$ đúng.
- **`s06-08`:** $LL^{\mathsf T}$ đúng; tổng hàng $(6,3,1,4,0)$; $LL^{\mathsf T}(6,3,1,4,0)=(29,12,1,20,0)$ đúng.
- **`s06-09`:**
  - $\nu^2-5\nu+1=0$ cho $\lambda_1\approx4{,}791$; $\lambda_2=2$ với véc-tơ riêng $(0,-2,0,1,0)$ (đã kiểm);
  - trường hợp biên: $\mathrm{diag}(1,0,1,0)$ cho $(1,0,1,0)$ và $(1,0,\tfrac12,0)$, đúng;
  - thêm: $139/29\approx4{,}793\approx\lambda_1$.
- **`s06-10`:**
  - sai số so với $h^*$ sau ba vòng là 0,1667; 0,0555; 0,0230, đúng;
  - tỷ số cột 3 / cột 2 là 0,41, trong khi nhãn ghi 0,42 (xem mục 4);
  - $\lambda_2/\lambda_1\approx0{,}417$; $8n+2\ell$ đúng.

Không có số sai. Chỉ có nhãn "×0,42" lệch nhẹ so với hai cột nó nối.

---

## 7. Chấm điểm

Mục Kể lại như sinh viên vẫn còn chỗ không rút ra được từ mặt trang và hình:
- giới hạn có phải là $(a^*,h^*)$ không, và nguồn gốc $a^*$ (`s06-02`, `s06-09`);
- PageRank vì sao không cần chuẩn hóa (`s06-03`);
- $\lambda_2=2$ (`s06-09`);
- trục sai số và nghĩa của Δ (`s06-10`).

Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" chưa đạt 9.

So với lần trước, mọi tiêu chí đều tăng. Lý do chính:
- hai vòng chạy tay đều có hình hiện theo hàng;
- $LL^{\mathsf T}$ có mặt và có nghĩa;
- sợi số 6 → 29 → 139 chạy xuyên từ `s06-01`, qua lời giải `s06-06`, tới tổng hàng ở `s06-08`.

Sửa ba chỗ ưu tiên 1–3 (đều 0 đơn vị) là đủ để khép vòng lập luận của mạch.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
