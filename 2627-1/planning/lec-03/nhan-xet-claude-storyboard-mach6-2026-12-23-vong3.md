# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Tổng kết", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `2929819` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach6-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 03: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc xong storyboard, nhận xét trước và ghi chú, đã kiểm lại các số, và đang viết báo cáo.

# Nhận xét storyboard mạch 6 "Tổng kết", Bài 03, bản sau chỉnh sửa (vòng 3)

Mã trang viết tắt: `s06-01` là `lec03-s06-01`. Các số đã kiểm lại theo ghi chú:
- Bài 03.12(b): $R=4,7,8$; $q=4,8,12$; $I=96,152,224$.
- $k\ge1{,}6\cdot10^{10}/3{,}9\cdot10^9\approx4{,}10$.
- Với $\beta=0{,}9$, cận $2\beta^t\le10^{-6}$ cho 138 vòng.
- Bẫy C giữ $95/148\approx64\%$.

Cả bốn đều khớp.

---

## Kể lại như sinh viên

*Chỉ dựa vào mục "Mặt trang" của `s06-00` … `s06-07` và các hình dự kiến (`mot-ty-trang-run-0..2.svg`, `luoi-k-1-2-4-slide.svg`).*

### 1. Ý đồ của phần này

"Bài này trả lời hai câu: chấm điểm một tỷ trang chỉ từ liên kết thế nào, và tính thế nào khi một máy không giữ nổi đồ thị (`s06-03`). Phần chấm điểm đi từ phép lặp lũy thừa. Phép lặp này hỏng khi có nút cụt, bẫy hay chu kỳ. Bù nút cụt sửa được tổng điểm. PageRank thêm bước nhảy với xác suất $1-\beta$ thì có điểm duy nhất, và sai số giảm theo $2\beta^t$, nên cần 118 vòng. Phần tính đi từ một vòng MapReduce, qua $k^2$ khối, tới hàng khối. Hàng khối cho mỗi tác vụ $3{,}3\cdot10^9$ byte, nằm dưới vạch $B_{\max}$, và $H=12n$ (`s06-02`, các lớp hình `s06-03`)."

So với vòng trước, ý đồ kể được trọn hơn, vì câu hỏi ở `s06-03` đã đủ hai vế. Còn ba chỗ hở:

- **Điểm PageRank đo cái gì** (tỷ lệ thời gian người lướt ở trang): không rút ra được từ trang chiếu (`s06-01`, `s06-03` lớp 0). Lớp 0 có $\tfrac9{28}$, $\tfrac{19}{84}$ nhưng không nói các số đó nghĩa là gì.
- **Vì sao một máy không đủ:** chỉ suy ra được nếu sinh viên tự nhân $16n$ với $n=10^9$ rồi so với $B_{\max}$ (`s06-02`). Lớp 2 của hình không có thanh MapReduce vượt vạch. Trên hình, sinh viên chỉ thấy các thanh nằm dưới vạch, không thấy cách nào vượt.
- **Hai giá trị $\beta$:** lớp 0 dùng điểm của $\beta=4/5$ ($\tfrac9{28}$), lớp 1 dùng $0{,}85$. Không lớp nào ghi giá trị $\beta$ của mình. Sinh viên sẽ tưởng 118 vòng là số vòng của đồ thị bốn trang. Phần này không rút ra được từ trang chiếu (`s06-03`).

### 2. Từng phương pháp

| Phương pháp | Sinh viên kể được | Không rút ra được từ trang chiếu |
|---|---|---|
| Vòng chia điểm, phép lặp lũy thừa | Lặp "$M_0r$" tới khi thay đổi $\le\tau$ hoặc hết $K$ vòng; tổng giữ 1 khi mọi $d_j>0$; $2n+m$; hỏng khi có nút cụt, bẫy, chu kỳ (`s06-01`). | **Mỗi vòng làm gì:** mỗi trang chia đều điểm cho các trang nó trỏ tới. Ô "(lặp $M_0r$)" là công thức, không phải ý tưởng. **Hỏng ra sao:** rò về 0, bị hút hết, dao động (`s06-01`). |
| Bù nút cụt | Tổng giữ 1; bẫy, chu kỳ vẫn hỏng; $4n+m$ (`s06-01`). | **Ý tưởng:** điểm của nút cụt được chia đều cho $n$ trang. Ô Thuật toán chỉ có tên (`s06-01`). Quyết định #76 ghi "ý tưởng ≤ 4 từ trong ô Thuật toán", nhưng hàng này không có. |
| PageRank | Với xác suất $1-\beta$ nhảy tới trang bất kỳ; điểm duy nhất; bẫy C vẫn giữ 64%; dừng theo $\tau$ sớm hơn cận 118 (`s06-01`, `s06-03`). | Vì sao bước nhảy chữa được bẫy và dao động (mỗi trang nhận ít nhất $(1-\beta)/n$, khoảng cách co lại sau mỗi vòng) (`s06-01`). |
| Một vòng MapReduce | Trả $n$ cặp $(i,F(r)_i)$; cần cặp khởi tạo, bậc toàn cục, $\beta z+c$ ở Reduce; một tác vụ giữ "cả ma trận" (`s06-02`, lưới lớp 2). | **Map phát gì** (mỗi nguồn gửi $r_j/d_j$ cho từng đích, cộng thêm cặp $(i,0)$). Câu "Map phát…; Reduce trả…" có ở bản trước, nay đã thay bằng $F(r)_i=\beta z_i+c$, mà $z_i$ và $c$ chưa được định nghĩa. **Đây là chỗ thụt lùi.** Ngoài ra không rút ra được $16n$ gồm những gì và $q$ là gì (`s06-02`). |
| $k^2$ khối | Một tác vụ giữ "một ô" (lưới $5\times5$ ở lớp 2); bộ nhớ chia $k$; đọc $r$ $k$ lần; $12n\le H\le12kn$ (`s06-02`). | **Vì sao $H$ có thể gấp $k$ lần:** mỗi trang đích nhận tới $k$ tổng bộ phận, và các tổng này chỉ gặp nhau ở Reduce (`s06-02`). |
| Hàng khối | Một tác vụ giữ "một hàng"; $H=12n$; năm thanh dưới vạch; $k\ge4{,}1$ (`s06-02`, `s06-03`). | **Vì sao $H=12n$:** tác vụ cộng xong cả hàng nên mỗi trang chỉ gửi một cặp. **Cái giá:** ô "như trên; $k$ tác vụ" nằm ở cột *Bảo đảm*, nên sinh viên đọc "$k$ tác vụ" như một ưu điểm. Ghi chú nói ngược lại: ít tác vụ thì ít song song, và tác vụ nặng nhất nặng hơn (`s06-02`). |

### 3. Từng công thức

| Công thức (trang) | Kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $\sum_i(M_0r)_i=\sum_jr_j$ (`s06-01`) | Một vòng không làm mất điểm khi mọi trang có liên kết ra. | $M_0$ làm gì với $r$. |
| $F(r)=\beta\bar Mr+(1-\beta)u$ (`s06-01`) | Phần $1-\beta$ là bước nhảy (từ ô "PageRank ($1-\beta$: nhảy bất kỳ)"). | $\bar M$ khác $M_0$ ở chỗ nào (có phần bù); $u$ là phân phối đều. |
| sai số $\le2\beta^t$, "118" (`s06-01`, lớp 1) | Mỗi vòng sai số nhân với $\beta$; với $0{,}85$ và $10^{-8}$ thì được 118. | Số 2 đo gì (khoảng cách $\ell_1$ lớn nhất giữa hai phân phối). |
| $\lVert r^{t+1}-r^*\rVert_1\le\tfrac{\beta}{1-\beta}\Delta_t$; $\tau\le(1-\beta)\varepsilon/\beta$ (`s06-01`) | Thay $\Delta_t\le\tau$ vào thì được sai số $\le\varepsilon$; lớp 1 có chấm "dừng theo τ". | $\Delta_t$ là độ thay đổi giữa hai vòng, đo được khi chạy. |
| $F(r)_i=\beta z_i+c$ (`s06-02`) | Reduce nhân rồi cộng một hằng số. | $z_i$ (tổng $r_j/d_j$ theo các cạnh vào) và $c$ (phần chung). |
| $16n+B_{\text{buf}}$, $16n/k+B_{\text{buf}}$ (`s06-02`) | Chia $k$ thì bộ nhớ chia $k$. | $16n$ là hai véc-tơ, mỗi số 8 byte; $B_{\text{buf}}$ là bộ đệm. |
| $H=12q$, $12n\le H\le12kn$, $H=12n$ (`s06-02`) | $H$ là byte vào Reduce (dòng khóa `s06-00`). Với hình `s06-05` ("q = 4, 8, 12" và $H=48,96,144$), sinh viên đoán được $q$ là một số đếm và mỗi đơn vị ứng với 12 byte. | 12 byte mỗi cặp; $q$ là số cặp; vì sao cận trên gấp $k$ lần. |
| $I=S_{\text{blocks}}+32k$, $H\le12\min(4k,12)$ (`s06-04`) | $32k$ ứng với "đọc $r$ thêm $8n$ mỗi đơn vị $k$" (`s06-05`); $12=n+m$ (nhãn hình `s06-05`). | $R$, $S_{\text{blocks}}$, $I$ là gì. Trên hình lưới, sinh viên không đếm được $R$ (số bản ghi) và $q$ (số cặp): hình chỉ tô ô có cạnh. |
| $1{,}4\cdot10^{12}$ (lớp 2) | Bằng $H\times118$. | $H$ mỗi vòng ($1{,}2\cdot10^{10}$) không có nhãn riêng. |

**Kết luận phần kể lại.** Sinh viên kể được hướng đi, các con số và câu hỏi. Sinh viên vẫn chưa kể được ý tưởng một câu của phép lặp, của bù nút cụt và của bước Map. Cái giá của hàng khối thì bị đọc ngược. Cần sửa trước, theo thứ tự:

1. `s06-02`: đưa lại bước Map, và chuyển "cái giá" sang cột Chi phí.
2. `s06-01`: ý tưởng cho hàng lặp và hàng bù.
3. `s06-03`: ghi giá trị $\beta$ trên lớp 0 và lớp 1; thêm thanh MapReduce vào lớp 2.

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| # | Đề xuất (trang) | Trạng thái | Nhận xét |
|---|---|---|---|
| 1 | Thêm $B_{\max}$ vào dòng "Mô hình" (`s06-02`) | **Đã làm, tốt** | "giả sử $B_{\max}=4\cdot10^9$" đúng VP18. |
| 2 | Thay $\phi$ bằng $\beta z+c$ (`s06-02`) | **Đã làm** | Nhưng $z$, $c$ chưa được định nghĩa. Cột công thức lại mất câu "Map phát…", câu mà vòng trước khen là hàng kể được tốt nhất. **Thụt lùi.** |
| 3 | Cột "Một tác vụ làm gì" (`s06-02`) | **Làm một phần** | Mỗi ô có ngoặc 2–3 từ: "(cả ma trận)", "(một ô)", "(một hàng)". Đọc riêng thì khó hiểu: "một ô" của cái gì? Cụm này chỉ có nghĩa khi đặt cạnh lưới $5\times5$ ở lớp 2 `s06-03`, mà lớp này hiện sau. Giữ cột "Đầu vào" theo P4 là hợp lý. |
| 4 | Cột "Đổi lại" (`s06-02`) | **Làm một phần, đặt sai cột** | "đọc $r$ $k$ lần" và "$k$ tác vụ" nằm ở cột *Bảo đảm*. Hàng hàng khối vẫn có **hai ô "như trên"**, trái với quyết định #75 ("'đổi lại' thay hai ô 'như trên'"). Mặt trang và quyết định không khớp nhau. |
| 5 | Ý tưởng cho từng hàng của `s06-01` | **Làm một phần** | PageRank: tốt ("$1-\beta$: nhảy bất kỳ"). Phép lặp: "(lặp $M_0r$)" là công thức. Bù nút cụt: không có gì. |
| 6 | Bỏ chỗ $\tau$ lặp hai lần (`s06-01`) | **Đã làm** | Ô Bảo đảm của PageRank thành "duy nhất; bẫy C giữ 64%". Ô này nối được sang dòng Bài 04 ở `s06-07`. Tốt. |
| 7 | "Hỏng ra sao" (rò, hút, dao động) (`s06-01`) | **Chưa làm** | Vẫn chỉ ghi nguyên nhân. |
| 8 | Câu hỏi đủ hai vế (`s06-03`) | **Đã làm, tốt** | Đúng câu hỏi trung tâm của ghi chú, đọc trôi chảy. |
| 9 | Hình ba lớp theo ba fragment (`s06-03`) | **Đã làm, tốt về cấu trúc** | Bỏ hẳn ba dòng chữ, mỗi lớp có tiêu đề ≤ 5 âm tiết: đúng NT30. Còn thiếu: nhãn "tỷ lệ thời gian" ở lớp 0, "đủ mọi đồ thị" ở lớp 1, giá trị $\beta$ ở hai lớp. Lớp 2 mất thanh MapReduce vượt vạch mà bản trước đã có. |
| 10 | Nhãn "k ≥ 4,1", tổng byte (`s06-03`) | **Đã làm** | Chưa có nhãn $H$ mỗi vòng. |
| 11 | Hình lưới $k=1,2,4$ (`s06-05`) | **Đã làm, thiếu một thành phần** | Có ba lưới, nhãn $R$, $q$, "12 = n + m", hiện cùng hàng bảng: tốt. Thiếu ngoặc gom "cùng nguồn trong một khối = một bản ghi", nên không đếm được $R$ từ hình. Cũng thiếu dấu cho "mỗi đích nhận một cặp", nên không đếm được $q$. |
| 12 | Câu kết luận `s06-05` | **Làm một phần** | Có so sánh $H$ (48, 96, 144 với 48), nhưng chỉ chép lại số trong bảng, thiếu ý "cùng bộ nhớ, cùng $I$; chỉ $H$ khác". |
| 13 | Dòng "Nhắc lại" ở `s06-04` (không sửa đề) | **Chưa làm, không nêu lý do** | #74 chỉ nói về đề. Dòng nối nằm ngoài đề. Trang còn 13 từ trống (47/60). |
| 14 | Câu ôn mạch 2 (`s06-06`) | **Đã làm, tốt** | Câu 2 "Bẫy C, không dịch chuyển…" có đáp án 1. Giờ mạch 2–5 đều có câu ôn. |
| 15 | "118 vòng" viết bằng số (`s06-00`) | **Đã làm** | — |
| 16 | Dòng Bài 04 (`s06-07`) | **Đã làm** | Nối được với "bẫy C giữ 64%" ở `s06-01`. |
| 17 | Bất biến "mỗi cạnh một khối", giả thiết "$\delta$ tính trước" | **Chưa làm** | Xem mục trình tự, dòng 5. |

---

## Đối chiếu trình tự NT-DSFA-14

Mạch tổng kết không phải đi đủ mười bước. Nó phải phản ánh lại chuỗi *bài toán → thuật toán chính → đánh giá → hạn chế → cải tiến* của mạch 2–5 và có bài tập cuối mạch.

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| 1 | **Bước 5 (ý tưởng) còn thiếu ở ba trên sáu thuật toán:** phép lặp (chỉ có công thức), bù nút cụt (không có gì), MapReduce (bước Map đã bị xóa). | `s06-01`, `s06-02` | lớn |
| 2 | **Bước 9 (hạn chế dẫn tới cải tiến) trên bài toán tính một vòng:** lý do bỏ MapReduce ($16n+B_{\text{buf}}>B_{\max}$) không viết ra, cũng không có trên hình. Cái giá của hàng khối đứng ở cột Bảo đảm nên đọc như ưu điểm. | `s06-02`, `s06-03` | lớn |
| 3 | **Bước 8 (đánh giá), đơn vị:** cột "Chi phí" ở `s06-01` là số phép toán mỗi vòng, ở `s06-02` là byte bộ nhớ và $H$. Không trang nào ghi đơn vị. $I$ có ở bài tập `s06-04`, `s06-05` mà không có trong bảng tổng kết. | `s06-01`, `s06-02` | vừa |
| 4 | **Bước 8, trường hợp thực tế:** lớp 1 có chấm "dừng theo τ" nên đã nói được "dừng sớm hơn cận". Nhưng thiếu nhãn "118: mọi đồ thị", nên không phân biệt được cận xấu nhất với số vòng thường gặp. | `s06-03` | nhỏ |
| 5 | **Bước 8, bất biến:** "giữ tổng 1" có mặt nhưng không gọi là bất biến. "Mỗi cạnh nằm trong đúng một khối" vắng, mà đó là lý do "bậc toàn cục" đứng ở cột giả thiết. Giả thiết "$\delta$ tính trước" có trong Tóm tắt chương của ghi chú nhưng vắng ở `s06-02`. | `s06-01`, `s06-02` | nhỏ |
| 6 | **Bước 4 (tính chất):** điểm PageRank nghĩa là tỷ lệ thời gian người lướt ở trang. Ý này vắng ở cả hai trang tổng kết và ở lớp 0. | `s06-01`, `s06-03` | vừa |
| 7 | Thứ tự trên `s06-03` (câu hỏi, rồi chấm, số vòng, tính, theo ba lớp): **đạt**. Bài tập cuối mạch có lời giải, câu tự kiểm tra phủ mạch 2–5: **đạt**. Ứng dụng không nêu lại, $\beta=0{,}85$ không kèm tên hệ thống: **đạt**. Không có đoạn mã: **đạt**. | — | đạt |

---

## Đề xuất theo trang

### `s06-02`: giữ bốn cột P4, nhưng đặt đúng nội dung vào từng cột (ưu tiên 1)

P4 cố định bốn cột, nên không đổi tên cột mà sắp lại nội dung từng ô. Theo quy tắc đếm, trong ô bảng chỉ từ có chữ cái được tính, còn KaTeX thì không. Vì vậy cột Đầu vào viết bằng ký hiệu thì không tốn số đếm, và bỏ được hai ô "như trên".

- **Bảng kết quả:** cột công thức viết $F(r)_i=\beta\underbrace{\textstyle\sum_{j\to i}r_j/d_j}_{z_i}+c$, để sinh viên thấy lại "chia tại nguồn, cộng tại đích". Thêm "$\delta$ tính trước" vào cột giả thiết.
- **Bảng thuật toán:**

| Thuật toán | Đầu vào | Bảo đảm | Chi phí |
|---|---|---|---|
| MapReduce: tác vụ giữ cả $r$ | $L$, $r$ | $n$ cặp $(i,F(r)_i)$ | $16n+B_{\text{buf}}>B_{\max}$; $H\le12(n+m)$ |
| $k^2$ khối: giữ một khối | $M_{ab}$, $r_b$ | $n$ cặp $(i,F(r)_i)$ | $16n/k+B_{\text{buf}}$; $H\le12kn$; đọc $r$ $k$ lần |
| hàng khối: cộng xong một hàng | $M_{a1..ak}$, $r_{1..k}$ | $n$ cặp $(i,F(r)_i)$ | $16n/k+B_{\text{buf}}$; $H=12n$; đọc $r$ $k$ lần; chỉ $k$ tác vụ |

- Ô "$16n+B_{\text{buf}}>B_{\max}$" nói thẳng vì sao bỏ MapReduce, và không tốn từ nào.
- "chỉ $k$ tác vụ" nằm ở cột Chi phí thì đọc đúng là cái giá: ít song song hơn.
- Viết $H\le12(n+m)$ thay cho $H=12q$ để bỏ ký hiệu $q$ chưa định nghĩa.
- Ước tính số đếm: khoảng +1 so với hiện nay (bỏ hai ô "như trên" và ô "khối", thêm "đọc… lần", "chỉ… tác vụ", "tính trước"). Nếu vượt 60, bỏ "$\delta$ tính trước" trước tiên. Người dựng trang đo lại bằng `deck_lint.py`.

### `s06-01`: ý tưởng cho hàng lặp và hàng bù, "hỏng ra sao"

- Ô Thuật toán, hàng 1: "phép lặp lũy thừa (mỗi đích nhận $r_j/d_j$)".
- Ô Thuật toán, hàng 2: "bù nút cụt (nút cụt chia đều $n$ trang)".
- Ô Bảo đảm, hàng 1: "rò (cụt), hút (bẫy), dao động (chu kỳ)". Ô này nói cả nguyên nhân lẫn biểu hiện.
- Để bù số đếm: bảng kết quả hàng 1 đổi "vòng chia điểm giữ tổng 1" thành "bất biến: tổng 1". Ý "chia" đã sang bảng dưới, và chữ "bất biến" lấp được chỗ lệch dòng 5. Hàng 3 đổi "dừng an toàn" thành "dừng theo $\tau$". Hai thay đổi này bù khoảng 4 từ, đủ cho phần thêm (ước tính tổng gần 60).
- Tùy chọn không tốn số đếm: cột công thức hàng PageRank viết $F(r)=\underbrace{\beta\bar Mr}_{\text{theo liên kết, có bù}}+\underbrace{(1-\beta)u}_{\text{nhảy đều}}$, theo cách ghi nhãn của NT31. Cách này lấp được chỗ hở về $\bar M$, $u$ ở ý 3.

### `s06-03`: hoàn thiện ba lớp hình (không thêm chữ trên mặt trang)

- **Lớp 0 "chấm: duy nhất":**
  - Thêm nhãn góc "β = 4/5".
  - Dưới các số $\tfrac9{28}$, $\tfrac{19}{84}$ có thanh điểm, kèm nhãn chung "tỷ lệ thời gian".
  - Trên ba cạnh ra của A ghi "÷ 3", cho thấy "chỉ từ liên kết, chia đều".
- **Lớp 1 "số vòng: 118":**
  - Nhãn "β = 0,85" trên đường cong.
  - Tại $t=0$ có nhãn "≤ 2: xa nhất".
  - Cạnh giao điểm có nhãn "118: mọi đồ thị".
  - Chấm sớm hơn có nhãn "Δ ≤ τ: dừng".
- **Lớp 2 "tính: hàng khối":**
  - Dưới lưới "cả ma trận" đặt lại thanh MapReduce $1{,}6\cdot10^{10}$, viền đứt, vượt vạch $B_{\max}$.
  - Dưới lưới "một hàng" là năm thanh $3{,}3\cdot10^9$, nhãn "k ≥ 4,1 nên 5".
  - Nhãn "H = 1,2·10¹⁰" đứng trước nhãn "× 118: 1,4·10¹²".
  - Nếu thang chung với `bo-nho-tac-vu-slide.svg` là thang log, khoảng cách giữa $3{,}3$ và $4\cdot10^9$ gần như không thấy được. Khi đó nên dùng trục tuyến tính từ 0 tới $2\cdot10^{10}$ cho lớp này: thanh MapReduce cao gấp bốn vạch, năm thanh vừa dưới vạch.
- Tất cả nhãn ≤ 5 âm tiết nên không làm tăng số đếm (25/30).

### `s06-05`: hình đếm được $R$ và $q$; câu kết luận nêu bài học

- **Hình `luoi-k-1-2-4-slide.svg`:**
  - Trong mỗi khối, các chấm cùng cột (cùng nguồn) gom bằng một ngoặc mảnh: mỗi ngoặc là một bản ghi. Đếm ngoặc được 4, 7, 8.
  - Bên phải mỗi hàng khối, mỗi trang đích nhận một cặp từ khối đó thì có một thẻ nhỏ. Đếm thẻ được 4, 8, 12.
  - Riêng với $k=4$, ghi chú "khối chéo: cặp (i, 0)", giải thích vì sao 12 bằng $n+m$.
- **Câu kết luận:** "Tăng $k$: cùng bộ nhớ và $I$ cho hai cách; $H$ của hàng khối giữ $12n$, của $k^2$ khối tăng tới $12(n+m)$." Câu này khoảng 18 đơn vị đếm, ít hơn câu hiện tại (khoảng 21), và nói ra điều bảng chứng minh thay vì chép lại số.

### `s06-04`: một dòng nối ngoài đề

Thêm: "**Nhắc lại:** $R$ là số bản ghi khối, $S_{\text{blocks}}=8R+4m$; $k=2$ là bốn khối của mạch 5." Dòng này khoảng 13 đơn vị đếm, trang lên khoảng 60/60. Đề và gợi ý giữ nguyên theo #74. Nếu không đủ chỗ, bỏ vế "$k=2$…".

### `s06-00`

"Chấm điểm bằng điểm cố định duy nhất" dùng chữ "điểm" với hai nghĩa. Có thể viết "Chấm điểm bằng véc-tơ không đổi qua một vòng, duy nhất nhờ bước nhảy". Đây là việc nhỏ, chỉ làm nếu số âm tiết cho phép.

---

## Số trang (trần 72, NT-DSFA-16)

| Đề xuất | Thay đổi số trang |
|---|---|
| Sắp lại ô bảng `s06-01`, `s06-02` | 0 |
| Nhãn bổ sung ba lớp hình `s06-03` | 0 |
| Ngoặc, thẻ trên hình và câu kết luận `s06-05` | 0 |
| Dòng nhắc lại `s06-04`, câu lead `s06-00` | 0 |

Mạch 6 giữ **8 trang**, phần giảng giữ **71/72**. Không đề xuất thêm trang, nên không phải gộp hay bỏ trang nào.

---

## Chấm điểm

Bản này giải quyết dứt điểm câu hỏi trung tâm, hình ba lớp, hình lưới, câu ôn mạch 2, chỗ $\tau$ lặp và dòng Bài 04. Ba tiêu chí bị chặn dưới 9:

- **Ý đồ của mạch** và **Hiểu trực quan thuật toán:** phần kể lại còn hở ở nghĩa của điểm PageRank, ý tưởng của phép lặp, bù nút cụt và bước Map, và ở cái giá của hàng khối (đang bị đọc ngược).
- **Liên kết ví dụ–toán:** ý 3 còn thiếu nghĩa của $M_0$, $\bar M$, $u$, $z_i$, $c$, $\Delta_t$, $16n$, $q$, và hình lưới chưa đếm được $R$, $q$.

Có một chỗ thụt lùi: bước Map bị xóa khỏi `s06-02`. Ngoài ra quyết định #75 và #76 ghi những việc mà mặt trang chưa làm: hai ô "như trên" vẫn còn, ý tưởng của hàng bù nút cụt vẫn thiếu.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |
