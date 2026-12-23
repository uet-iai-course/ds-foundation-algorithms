# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Tổng kết", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `a5b51ce` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 4,5; Mạch dẫn dắt 6,0; Trực quan hóa 3,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 5,5; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 03: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Mình đã đọc storyboard mạch 6, phần chung và các mục 5, "Tình huống", "Tóm tắt chương" trong ghi chú. Các số đã kiểm lại; báo cáo ở dưới.

# Rà soát storyboard mạch 6 "Tổng kết", Bài 03 (PageRank)

## Kể lại như sinh viên

*Chỉ dựa vào mục "Mặt trang" của `s06-00` … `s06-07`. Mạch 6 không có hình dự kiến nào.*

### 1. Ý đồ của phần này

"Phần này trả lời câu hỏi một tỷ trang (`s06-00`). Câu trả lời có ba phần: chấm điểm bằng điểm cố định PageRank, chạy 118 vòng, và tính mỗi vòng theo hàng khối sao cho mỗi tác vụ cần 3,3·10⁹ byte và gửi 1,2·10¹⁰ byte (`s06-03`). Phần này đi từ phép nhân với $M_0$ qua PageRank tới MapReduce và hàng khối (`s06-01`, `s06-02`)."

- **Câu hỏi trung tâm là gì:** không rút ra được từ trang chiếu (`s06-03`). Storyboard chỉ ghi "nhắc câu hỏi của `s01-05` một dòng", không ghi chữ của dòng đó. Phương án dự phòng còn bỏ hẳn dòng này nếu trần là 40.
- **Vì sao cần chấm điểm theo liên kết:** không rút ra được từ trang chiếu (`s06-00`, `s06-03`). Mạch 6 không có câu nào cho biết điểm có nghĩa gì (người lướt ngẫu nhiên) hay vì sao không đếm liên kết vào.
- **Vì sao phải đi từ phép lặp lũy thừa sang PageRank, rồi từ MapReduce sang chia khối:** không rút ra được từ trang chiếu (`s06-01`, `s06-02`). Hai bảng chỉ liệt kê bảo đảm. Không có dòng nào nói cách trước hỏng ở đâu.

### 2. Từng phương pháp

| Phương pháp | Sinh viên kể được | Chỗ không rút ra được |
|---|---|---|
| **Vòng chia điểm / phép nhân $M_0$** | Mỗi trang $i$ nhận tổng $r_j/d_j$ từ các trang trỏ tới nó. Nếu mọi trang có liên kết ra thì kết quả vẫn là phân phối (`s06-01`, dòng 1–2). | "MĐ 03.4(c)" ở cột công thức không nói gì cho người đọc trang (`s06-01`). |
| **Phép lặp lũy thừa** | Lặp vòng chia điểm với ngưỡng $\tau$ và trần $K$ vòng. Nếu $\Delta=0$ và không có nút cụt thì được điểm cố định. Chi phí $2n+m$ mỗi vòng (`s06-02`). | $\Delta$ đo gì; các bước theo thứ tự; **khi nào phép lặp hỏng (rò, bẫy, dao động)**. Không rút ra được từ trang chiếu (`s06-01`, `s06-02`). |
| **Bù nút cụt** | Chỉ biết là có "phần bù" trong $F$ (`s06-06` câu 1). | Bù làm gì, $\bar M$ là gì, khác phép lặp trước ở đâu: không rút ra được từ trang chiếu (`s06-01`, `s06-02`). |
| **PageRank (bước dịch chuyển)** | $F(r)=\beta\bar Mr+(1-\beta)u$. Với $0<\beta<1$ thì điểm cố định là duy nhất, sai số giảm theo $2\beta^t$, chi phí $4n+m$ (`s06-01`, `s06-02`). | Ý tưởng "với xác suất $1-\beta$ nhảy tới trang bất kỳ"; vì sao điều đó chữa được bẫy và dao động; giới hạn "bẫy vẫn giữ 64%": không rút ra được từ trang chiếu (`s06-01`, `s06-03`). |
| **Một vòng MapReduce** | Đầu vào $L$, $r$, $\beta$; đầu ra $n$ cặp $(i,F(r)_i)$. Đúng khi có cặp khởi tạo, "$\phi$ chỉ ở Reduce" và bậc toàn cục. Chi phí $16n+B_{\text{buf}}$ và $H=12q$ (`s06-01`, `s06-02`). | Map phát gì, Combine gộp gì, Reduce làm gì; $\phi$, $q$ là gì; vì sao bộ nhớ là $16n$: không rút ra được từ trang chiếu (`s06-01`, `s06-02`). |
| **Chia $k^2$ khối** | Chỉ thấy tên trong đề và lời giải: cột "$H$, $k^2$ khối" tăng 48, 96, 144 (`s06-04`, `s06-05`). | **Không có dòng nào trong bảng thuật toán.** Ý tưởng, các bước, chi phí $H\le12kn$: không rút ra được từ trang chiếu (`s06-02`). |
| **Theo hàng khối** | Bộ nhớ $16n/k+B_{\text{buf}}$, $H=12n$, "như trên" (`s06-02`). Với $k=5$ cần 3,3·10⁹ byte (`s06-03`). | Hàng khối là gì; một tác vụ làm gì; vì sao $H$ chỉ còn $12n$; cái giá phải trả (ít song song hơn, tác vụ nặng nhất nặng hơn): không rút ra được từ trang chiếu (`s06-02`). |

### 3. Từng công thức

| Công thức | Kể lại được | Không rút ra được |
|---|---|---|
| $(M_0r)_i=\sum_{j\to i}r_j/d_j$ (`s06-01`) | Cộng phần điểm từ các trang trỏ tới $i$. | $d_j$ là bậc ra, và chia cho $d_j$ là "chia đều": mạch 6 không định nghĩa. |
| $F(r)=\beta\bar Mr+(1-\beta)u$ (`s06-01`) | Hai phần có trọng số $\beta$ và $1-\beta$. | $\bar M$ là gì; $u$ là phân phối đều; mỗi phần ứng với hành vi nào của người lướt. |
| sai số $\le2\beta^t$ (`s06-01`) | Mỗi vòng sai số nhỏ đi theo $\beta$. | Số 2 đo gì (khoảng cách $\ell_1$ lớn nhất giữa hai phân phối). Mối nối với "118 vòng" ở `s06-03` không được nêu. |
| $\lVert r^{t+1}-r^*\rVert_1\le\frac{\beta}{1-\beta}\Delta_t$ và $\tau\le(1-\beta)\varepsilon/\beta$ (`s06-01`) | Độ thay đổi đo được khi chạy chặn trên sai số, nên chọn $\tau$ như vậy là đủ để sai số $\le\varepsilon$. | Điều kiện về $\tau$ nằm ở cột "Giả thiết", nên dễ đọc lẫn thành giả thiết của định lý. |
| $B_{\text{task}}=16n+B_{\text{buf}}$, $16n/k+B_{\text{buf}}$ (`s06-02`) | Chia $k$ thì bộ nhớ chia $k$. | $16n$ là hai véc-tơ 8 byte mỗi số ($r$ và các tổng). |
| $H=12q$, $H=12n$ (`s06-02`) | — | 12 byte mỗi cặp (khóa 4 byte, giá trị 8 byte); $q$ là số cặp tới Reduce. |
| $I=S_{\text{blocks}}+32k$, $H\le12\min(4k,12)$ (`s06-04`) | — | $R$, $S_{\text{blocks}}$, $I$; vì sao là $32k=8kn$; vì sao có $\min(\cdot,12)$ với $12=n+m$. |
| $k=5$ (`s06-03`) | — | Cách ra $k=5$ từ $16n/k+B_{\text{buf}}\le B_{\max}$, tức $k\ge4{,}1$. |

**Kết luận của phần kể lại:** chỉ đọc mạch 6, sinh viên nhắc lại được *các con số kết quả*, nhưng không kể lại được *câu chuyện*: vấn đề là gì, mỗi cách hỏng ở đâu, cách sau chữa thế nào. Các chỗ cần sửa trước, theo thứ tự: `s06-02` (thiếu $k^2$ khối, thiếu ý tưởng và hạn chế), `s06-01` (thiếu dòng "phép lặp hỏng"), `s06-03` (thiếu chữ câu hỏi, không có hình).

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 6 là mạch tổng kết, nên không phải đi đủ mười bước. Nhưng nó cần phản ánh đúng chuỗi *bài toán → thuật toán chính → đánh giá → cải tiến* của mạch 2–5, và có bài tập cuối mạch.

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| 1 | Bảng tổng kết chia theo **loại** (kết quả / thuật toán), không chia theo **bài toán**. Dòng của bài toán chấm điểm và bài toán tính một vòng lẫn vào nhau, nên mất trật tự "thuật toán chính rồi cải tiến" của từng bài toán. | `s06-01`, `s06-02` | lớn |
| 2 | Thiếu mắt xích "hạn chế, nên cải tiến" (bước 9): không có dòng nút cụt/bẫy/chu kỳ (rò $19/48$, bẫy $205/288$, $\Delta_t=2/3$ mãi), không có "$16n>B_{\max}$", không có "$H$ gấp tới $k$ lần". | `s06-01`, `s06-02` | lớn |
| 3 | Thiếu cải tiến $k^2$ khối (Thuật toán 03.26), dù đây là thuật toán có mã giả và chạy tay ở mạch 5, và bài tập `s06-04`/`s06-05` lại so sánh chính nó với hàng khối. Bù nút cụt bị gộp vào dòng PageRank, không thấy là một cải tiến riêng. | `s06-02` | lớn |
| 4 | Đánh giá (bước 8) chỉ có trường hợp xấu nhất (118 vòng, $H\le12kn$). Thiếu số đo được: bốn trang dừng sau 21 vòng với $\tau=\varepsilon/4$; dừng theo $\tau\approx1{,}76\cdot10^{-9}$ sớm hơn 118. Thiếu cái giá của hàng khối: $k$ tác vụ thay cho $k^2$, $T_{\text{map}}$ là $4c_e$ so với $3c_e$ trên bốn trang. Sinh viên sẽ kết luận sai rằng hàng khối hơn mọi mặt. | `s06-02`, `s06-03` | vừa |
| 5 | Bất biến có mặt nhưng không gọi tên ("$M_0r$ là phân phối, mọi $d_j>0$"). | `s06-01` | nhỏ |
| 6 | Bài tập cuối mạch (bước 10) có (`s06-04`, `s06-05`), nhưng chỉ ôn mạch 5. `s06-03` dòng 3 và `s06-06` câu 3 cũng là byte của hàng khối, nên **ba mục liền nhau cùng ôn một mạch**. Mạch 2 (vì sao phép lặp hỏng) không có câu nào ôn. | `s06-03`–`s06-06` | vừa |
| 7 | Ứng dụng: mạch 6 không nêu lại ứng dụng, **đúng quy tắc** "một lần ở mạch 1". Lưu ý: khi thêm $\beta=0{,}85$, đừng thêm chữ "mặc định NetworkX/Neo4j" lên mặt trang. | `s06-03` | đạt |
| 8 | Không có đoạn mã, không có mã giả mới: **đạt** (mạch tổng kết). | — | đạt |

---

## Đề xuất theo trang

### `s06-01` và `s06-02`: chia lại bảng theo bài toán (không đổi số trang)

Gộp hai bảng "kết quả" và "thuật toán" rồi **tách lại theo bài toán**. Mỗi trang là một chuỗi cải tiến, đọc từ trên xuống, cột cuối nói vì sao cần dòng kế tiếp. Giữ tiền tố "Bảng tổng kết:" để `cap60` vẫn nhận, trần 60.

**`s06-01` — Bảng tổng kết: chấm điểm.** Cột `Cách | Làm gì | Bảo đảm (giả thiết không được bỏ) | Còn hỏng`:
- vòng chia điểm | mỗi trang chia đều điểm cho trang nó trỏ tới, $r\mapsto M_0r$ | giữ tổng 1 (mọi $d_j>0$) | —
- lặp lũy thừa | lặp tới khi $\Delta_t\le\tau$; $2n+m$ | $\Delta=0$ cho điểm cố định | rò $19/48$, bẫy $205/288$, $\Delta=2/3$ mãi
- bù nút cụt | điểm nút cụt chia đều cho $n$ trang | tổng luôn bằng 1 | bẫy, dao động
- PageRank | xác suất $1-\beta$ nhảy tới trang bất kỳ; $4n+m$ | $r^*$ duy nhất ($0<\beta<1$); sai số $\le2\beta^t$; dừng an toàn khi $\tau\le(1-\beta)\varepsilon/\beta$ | bẫy C vẫn giữ 64%

Bỏ các ô "MĐ 03.4(c)" và "TL 03.21", vì chúng không mang nội dung cho sinh viên. Đặt điều kiện $\tau$ vào cột "Bảo đảm", không đặt ở cột giả thiết. Dòng "bẫy vẫn giữ 64%" (Tình huống 03.2) nối sang `s06-07`: "Bài 04 dùng $F$…".

**`s06-02` — Bảng tổng kết: tính một vòng.** "**Mô hình:** byte mỗi vòng; giả sử $B_{\max}=4\cdot10^9$." Cột `Cách | Làm gì | Bộ nhớ tác vụ; $H$ | Đổi lại`:
- MapReduce | Map gửi $r_j/d_j$ theo cạnh, Combine cộng, Reduce tính $\beta z+c$ | $16n+B_{\text{buf}}$; $H=12q$ | $16n>B_{\max}$
- $k^2$ khối | mỗi tác vụ giữ một đoạn nguồn, một đoạn đích | $16n/k+B_{\text{buf}}$; $H\le12kn$ | $H$ gấp tới $k$ lần
- hàng khối | một tác vụ cộng xong một hàng khối | $16n/k+B_{\text{buf}}$; $H=12n$ | chỉ $k$ tác vụ, ít song song hơn

Dòng cuối: "**Lưu ý:** đúng khi có cặp khởi tạo, bậc toàn cục, $\beta z+c$ chỉ ở Reduce." Viết bằng chữ thay cho $\phi$, để nối với câu hỏi ôn số 3 của ghi chú (tổng điểm thành $6/5$).

Số đếm ước khoảng 55–60 mỗi trang. Bỏ cột "Đầu vào" là cột ít giá trị nhất với sinh viên ($G,\tau,K$…). Người dựng trang đo lại; nếu vượt, rút cột "Làm gì" xuống ≤ 6 từ mỗi ô.

### `s06-03` — Vấn đề trung tâm: thêm hình, viết rõ câu hỏi

- **Ghi rõ chữ câu hỏi** của `s01-05` vào storyboard. **Bỏ phương án dự phòng "bỏ dòng nhắc câu hỏi"**: trang vấn đề trung tâm mà không có câu hỏi thì không còn ý nghĩa. Nếu trần là 40, rút chữ của ba dòng trả lời, vì hình bên dưới đã mang số.
- Dòng 1 thêm nghĩa trực quan: "…duy nhất khi $0<\beta<1$; điểm là tỉ lệ thời gian người lướt ở trang."
- Dòng 2 nêu cả trường hợp xấu nhất lẫn thực tế: "118 vòng đủ trên mọi đồ thị; dừng theo $\tau\approx1{,}76\cdot10^{-9}$ thường sớm hơn."
- Dòng 3 thêm tổng chi phí, vì đây mới là câu trả lời "số vòng × byte mỗi vòng": $118\cdot1{,}2\cdot10^{10}\approx1{,}4\cdot10^{12}$ byte.
- **Hình mới `mot-ty-trang-slide.svg`** (chồng lớp, hiện theo ba fragment sẵn có):
  - lớp 1 (cùng dòng 1): không thêm gì, hoặc chỉ một nhãn "$r^*=F(r^*)$";
  - lớp 2 (cùng dòng 2): mũi tên vòng lặp lớn bao quanh khung, nhãn "× 118 vòng", nhãn phụ "β = 0,85";
  - lớp 3 (cùng dòng 3): năm hộp "hàng khối 1" … "hàng khối 5", mỗi hộp một thanh bộ nhớ dọc cao 3,3·10⁹, cùng thang với một vạch ngang đứt "B_max (giả sử)" ở 4·10⁹. Bên cạnh là một thanh xám viền đứt "MapReduce" cao 1,6·10¹⁰ vượt vạch, nhãn "vượt". Mũi tên từ năm hộp vào hộp "Reduce", nhãn "H = 1,2·10¹⁰". Dưới cùng ghi "k ≥ 4,1, chọn k = 5".
  - Dùng lại thang và kiểu vạch của `bo-nho-tac-vu-slide.svg` (`s04-10`) để sinh viên nhận ra ngay. Chỉ dùng viền đậm và nhãn chữ, không dùng `term-d`.
- Trang có hình nên trần 30. Ba dòng rút còn khoảng 25 từ, vì số liệu đã nằm trên hình.

### `s06-04` — Đề bài tập: giảm tải, nối về mạch 5

- Dòng $k=2$ trùng hoàn toàn Ví dụ 03.15 ($R=7$, $S_{\text{blocks}}=88$, $I=152$, $H=96/48$). Đề nên ghi: "$k=2$ là bốn khối của mạch 5; tính thêm $k=1$ và $k=4$." Như vậy vừa nối về ví dụ đã biết, vừa vừa với 8 phút của cả mạch.
- Thay gợi ý $H\le12\min(4k,12)$ bằng dạng tổng quát $q\le\min(kn,\,n+m)$, để sinh viên thấy số 12 là $n+m$.
- Thay "So với các mệnh đề về hai cách" (quá mơ hồ) bằng "Kiểm $B_{\text{task}}=16n/k$, $I=S_{\text{blocks}}+8kn$ và cận của $H$."

### `s06-05` — Lời giải: sửa một câu sai lệch, thêm hình, hiện từng dòng

- **Câu kết luận gây hiểu nhầm.** "$I$ thêm $8n=32$ byte mỗi đơn vị $k$" không khớp với bảng: $I$ đi 96 → 152 → 224, tức tăng 56 rồi 72. Chỉ phần đọc véc-tơ $8kn$ tăng 32 byte mỗi đơn vị $k$; $S_{\text{blocks}}$ cũng tăng theo $R$ (64 → 88 → 96). Đề xuất viết: "Tăng $k$: bộ nhớ chia $k$; $R$ tăng nên $S_{\text{blocks}}$ tăng; $H$ của $k^2$ khối tăng tới $12(n+m)=144$; hàng khối giữ 48."
- **Hình mới `luoi-k-1-2-4-slide.svg`:** ba ô vuông $4\times4$ cạnh nhau. Hàng là đích A–D, cột là nguồn A–D, tám chấm là tám cạnh, vị trí như `luoi-khoi-slide.svg`. Lưới chia khối lần lượt $1\times1$, $2\times2$, $4\times4$. Các chấm cùng nguồn trong cùng một khối được móc chung bằng một ngoặc, mỗi ngoặc là một bản ghi. Dưới mỗi ô ghi "R = 4", "R = 7", "R = 8" và "q = 4 / 8 / 12". Ở $k=2$ và $k=4$, khối làm nguồn A tách thành nhiều bản ghi thì viền đậm. Hình cho sinh viên **đếm được** $R$ và $q$ thay vì nhớ công thức.
- **Fragment:** ba dòng bảng $k=1$, $k=2$, $k=4$ hiện lần lượt, mỗi dòng cùng ô lưới tương ứng, rồi đến dòng kết luận. NT-DSFA-16 c cho phép fragment trong "Tổng kết"; storyboard đang tự giới hạn ở hai trang, cần sửa câu ở đầu mạch.
- Trần còn 30 vì có hình: rút dòng kết luận về khoảng 18 từ. Ô bảng chỉ chứa số nên gần như không tính.

### `s06-06` — Câu hỏi tự kiểm tra: dùng câu ôn của ghi chú

- Câu 3 ($k=10$) chỉ thay một số so với `s06-03` dòng 3, và lặp lại câu tự kiểm tra 2 của §5. Thay bằng câu hỏi ôn số 2 của ghi chú, câu nối mạch 3 với mạch 5: "Một tỷ trang, hàng khối, $k=5$, $\beta=0{,}9$, sai số $10^{-6}$: số vòng theo cận $2\beta^t$ và tổng $H$?" Đáp án: 138 vòng, khoảng $1{,}66\cdot10^{12}$ byte.
- Giữ câu 1 (đáp án $4/5$, ôn bù nút cụt) và câu 2 (cặp khởi tạo).
- Mạch 2 hiện không có câu ôn. Nếu còn chỗ, phương án thay câu 2 là câu ôn số 1 (bẫy C, vòng hai: C đi từ $5/12$ lên $0{,}51$, tiến tới $95/148$).

### `s06-00` — Trang tiêu đề mạch

Dòng `strand-lead` hiện chỉ nói đến nửa "tính". Đề xuất: "Chấm điểm bằng điểm cố định duy nhất; tính một tỷ trang bằng hàng khối, 118 vòng." Người dựng trang đếm lại âm tiết.

### `s06-07` — Không cần sửa nội dung

Có thể thêm "câu hỏi ôn cuối chương 1–3 (ghi chú)" vào bảng bài tập về nhà nếu còn trong trần 60.

### Thời lượng

8 phút cho 8 trang, trong đó có một bài tập kèm lời giải bảng 7 cột, là rất chặt. Đề xuất ở `s06-04` (chỉ tính $k=1$ và $k=4$) để vừa thời gian mà không phải đổi tổng 120 phút.

---

## Số trang (trần 72, NT-DSFA-16)

| Đề xuất | Thay đổi số trang |
|---|---|
| Chia lại `s06-01`, `s06-02` theo bài toán | 0 (hai trang thay hai trang) |
| Hình và fragment ở `s06-03` | 0 |
| Hình và fragment ở `s06-05` | 0 |
| Đổi câu ở `s06-06`, sửa đề `s06-04` | 0 |

Mạch 6 giữ **8 trang**; phần giảng giữ **70/72**. Không đề xuất thêm trang, nên không phải gộp hay bỏ trang nào.

---

## Chấm điểm

Hai tiêu chí "Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9 vì phần kể lại thiếu nhiều chỗ: câu hỏi trung tâm, lý do của từng cải tiến, chia $k^2$ khối. "Liên kết ví dụ–toán" dưới 9 vì ý 3 thiếu nghĩa của $16n$, $12q$, $32k$. Storyboard miễn tiêu chí "Hiểu trực quan thuật toán" cho mạch 6, nhưng điểm vẫn chấm theo yêu cầu.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 4,5 |
| Mạch dẫn dắt | 6 |
| Trực quan hóa | 3,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 5,5 |
| Từ lý thuyết đến thuật toán | 6,5 |
