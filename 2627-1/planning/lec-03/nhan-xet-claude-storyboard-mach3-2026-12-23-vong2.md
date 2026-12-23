# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Bù nút cụt và bước dịch chuyển", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `1342335` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach3-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Bù nút cụt và bước dịch chuyển", Bài 03: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 3 "Bù nút cụt và bước dịch chuyển", Bài 03 (bản sau chỉnh sửa)

Tôi đã đọc `storyboard-mach.md`, `storyboard-chung.md` (mục 0–5), `nhan-xet-truoc.md` và §2.4, §3 của `ghi-chu.md`. Tôi đã tính lại mọi số trên mặt trang và trong mô tả hình: bảng chạy tay ở `s03-03` và `s03-08`, ba phần của $F(u)$ trên biến thể C cụt, các điểm $r^*$ ở `s03-09`, dãy $\Delta_t$ của đồ thị đường ($8/15\cdot0{,}8^t$), sai số của bốn trang ($\tfrac17\cdot0{,}4^t$, bằng $4/175$ ở vòng 2), các số vòng 66, 86, 118. Tất cả đều đúng.

**Mã trang đã dịch sau khi gộp.** Trang cũ `s03-05` (lời giải) được gộp vào `s03-05` mới. Các trang cũ `s03-06` … `s03-13` nay là `s03-05` … `s03-12`, và `s03-13` là trang bài tập mới. Báo cáo này dùng mã mới.

---

## 1. Kể lại như sinh viên

*(Đóng vai sinh viên học lần đầu, chỉ đọc "Mặt trang" và hình dự kiến.)*

### 1.1. Ý đồ của phần này

Em hiểu là phép lặp của mạch 2 làm mất điểm ở nút cụt. Hình `s03-01` ghi "mạch 2: mất 1/4", và bóng mờ $3/4$, $13/24$, $19/48$ ở `s03-03` cho thấy tổng giảm dần. Mạch này sửa phép lặp bằng hai thay đổi trong cách đi của người lướt. Thứ nhất, điểm ở nút cụt được chia đều. Thứ hai, người lướt thỉnh thoảng dịch chuyển tới một trang bất kỳ. Sau đó mạch chứng minh mọi đồ thị có đúng một điểm cố định và cho biết trước phải chạy bao nhiêu vòng (`s03-00`, `s03-10`, `s03-12`).

- **Vì sao cần sửa cả bẫy và chu kỳ ngay từ đầu:** không rút ra được từ trang chiếu (`s03-00`, `s03-01`). Lead của `s03-00` nêu luôn kết quả ("cho mọi đồ thị đúng một điểm cố định") mà không nêu ba chỗ hỏng. Em chỉ biết bẫy C cũng là vấn đề khi đến câu hỏi `s03-04`. Đồ thị đường chỉ xuất hiện qua nhãn "hết nhịp chẵn lẻ" (`s03-05`) và trong hình trước/sau (`s03-09`).
- Câu hỏi của mạch ("sửa thế nào để phép lặp hội tụ trên mọi đồ thị?") không đứng thành câu hỏi trên trang nào.

### 1.2. Từng phương pháp

**(a) Bù nút cụt (`s03-01` … `s03-04`): kể lại được đầy đủ.**
- *Ý tưởng:* điểm đang ở nút cụt được chia đều cho mọi trang, thay vì mất đi.
- *Các bước:* cộng điểm của các nút cụt thành $\delta$; chia điểm theo liên kết như mạch 2; cộng thêm $\delta/n$ cho mọi trang.
- *Vì sao giải được:* tổng luôn bằng 1, vì mỗi cột của $\bar M$ có tổng 1 (dòng cuối `s03-03`). Bóng mờ $3/4$, $13/24$, $19/48$ cho thấy nếu không bù thì điểm mất bao nhiêu.
- *Khác mạch 2:* LẶP-LŨY-THỪA giữ nguyên, chỉ thay hàm con; thêm $n$ phép toán cho tổng nút cụt và $n$ cho bù (`s03-02`).
- Chỗ nhỏ: em không thấy câu "người lướt ở nút cụt chọn đều một trang" trên `s03-01`, dù lead `s03-00` nói đây là "sửa đổi của người lướt". Em chỉ gặp câu đó ở `s03-05`.

**(b) Bước dịch chuyển, tức PageRank (`s03-05` … `s03-09`)**
- *Ý tưởng:* với xác suất $1-\beta$, người lướt nhảy tới một trang chọn đều, nên không kẹt mãi trong bẫy (`s03-05`).
- *Các bước:* tính $\delta$; chia điểm được $z$; tính phần chung $c$; nhân $z$ với $\beta$ rồi cộng $c$ (`s03-07`). Em ghép được $c$ với phần (2) cộng phần (3) của $F$ ở `s03-06`. Em cũng hiểu vì sao phần bù nhân $\beta$: câu ở `s03-05` đặt việc chọn đều tại nút cụt vào nhánh $\beta$.
- *Vì sao phá được bẫy:* mỗi trang nhận ít nhất $(1-\beta)/n$ (`s03-06`). Hình ghi "trung bình 5 bước", nhưng **vì sao là 5 thì không rút ra được từ trang chiếu** (`s03-05`). Việc của sinh viên ở trang này lại hỏi đúng con số đã in trên hình.
- *"Sửa" bẫy nghĩa là gì:* bảng `s03-09` cho C giữ $95/148$, khoảng 64%. Em tự hỏi vì sao vẫn gọi là đã sửa. Ý "có một giới hạn duy nhất, các trang A, B, D đều có điểm dương" **không có trên trang** (`s03-09`).
- *Vì sao phá được chu kỳ:* chỉ có nhãn "hết nhịp chẵn lẻ". Dải hình đồ thị đường không được mô tả (không biết vẽ dãy vị trí nào), nên **cơ chế không rút ra được từ trang chiếu** (`s03-05`). Kết quả ($\Delta_t$: $0{,}53$; $0{,}43$; $0{,}34$) thì thấy được ở `s03-09`.
- *Khác phép bù:* "$\beta=1$: trở lại MỘT-VÒNG-BÙ" (`s03-07`). Kể lại được.
- *Chạy tay `s03-08`:* em làm theo bảng được. Nhưng đồ thị bốn trang không hỏng, và ý "dịch chuyển kéo điểm về gần $1/4$" (A từ $3/8$ xuống $7/20$) không có trên trang. Hình `pagerank-bon-trang-run-0..4.svg` cũng chưa được mô tả.

**(c) Định lý co (`s03-10`, `s03-11`)**
- *Ý tưởng:* mỗi vòng, khoảng cách tới $r^*$ còn không quá $\beta$ lần khoảng cách cũ. Lần này câu Trực quan đã đúng chiều.
- *Vì sao $F$ co:* em hiểu phần $(1-\beta)u$ giống nhau ở hai véc-tơ nên trừ đi mất (nhờ dạng ma trận ở `s03-09`). Còn vì sao "cột tổng 1" kéo theo $\lVert\bar Mv\rVert_1\le\lVert v\rVert_1$ khi $v$ có cả thành phần âm lẫn dương: **không rút ra được** (`s03-11`).
- *Có nghiệm:* từ "$v=0$" sang "hệ $r=F(r)$ có nghiệm" là **không rút ra được** (`s03-11`). Trang không viết $r=F(r)$ thành hệ $(\mathrm I-\beta\bar M)r=(1-\beta)u$, cũng không nói ma trận vuông chỉ có nghiệm 0 thì khả nghịch.
- *Duy nhất:* kể lại được (hai điểm cố định cách nhau không quá $\beta$ lần chính khoảng cách đó, nên trùng nhau).
- *Số 2 trong $2\beta^t$:* nhãn "≤ 2" có nhưng **lý do không rút ra được** (`s03-10`).
- *Hình `co-l1`:* đường của đồ thị đường mang nhãn "đạt đúng cận", nhưng nó nằm *dưới* đường cận $2\cdot0{,}8^t$ (thấp hơn khoảng 6,75 lần). Em thấy hai điều này mâu thuẫn. Giao điểm "118" ($\beta=0{,}85$) cũng không có đường cận nào đi qua.
- *Hình ảnh "hai lần chạy tiến lại gần nhau", tức nghĩa của chữ "co":* **không có trên hình nào** (`s03-10`, `s03-11`).
- *Chuyện gì xảy ra khi $\beta=1$:* không có trên trang. Em phải tự nối với $\Delta=2/3$ của mạch 2.

**(d) Ngưỡng dừng (`s03-12`)**
- *Ý tưởng:* đổi độ thay đổi $\Delta_t$, đo được khi chạy, thành cận sai số. Hệ số $\beta+\beta^2+\cdots$ có nhãn, kể lại được.
- *Vì sao mỗi bước sau dài không quá $\beta$ lần bước trước:* em phải tự áp định lý co với $x=r^{t+1}$, $y=r^t$; trang không chỉ ra điều đó (**không rút ra được**, `s03-12`). Cụm "phần dịch còn lại" mơ hồ.
- *"Dừng sau 21 vòng":* dừng theo ngưỡng $\tau$ nào thì **không rút ra được** (`s03-12`).

### 1.3. Từng công thức chính

| Công thức (trang) | Em kể lại được | Chỗ hổng |
|---|---|---|
| $\delta=\sum_{j\in\mathcal D}r_j$; $\bar M=M_0+u\mathbf 1_{\mathcal D}^{\mathsf T}$ (`s03-01`) | tổng điểm ở nút cụt; cột nút cụt đổi thành $u$ (có hình ma trận) | — |
| $\bar Mr=(1)\,M_0r+(2)\,\delta u$ (`s03-01`) | (1) đi theo liên kết; (2) điểm nút cụt chia đều | — |
| $4n+m$ (`s03-02`, `s03-07`) | $2n+m$ của mạch 2, thêm $n$ cho tổng nút cụt, thêm $n$ cho bù | — |
| $F(r)_i=(1)+(2)+(3)$ (`s03-06`) | (1) theo liên kết, nhân $\beta$; (2) bù, nằm trong nhánh $\beta$; (3) dịch chuyển, mọi trang như nhau | — |
| $c=((1-\beta)+\beta\delta)/n$ (`s03-07`) | gộp (2) và (3) | — |
| $F(r)=\beta\bar Mr+(1-\beta)u$, tổng $\beta\cdot1+(1-\beta)\cdot1$ (`s03-09`) | trộn người lướt của phép bù với người nhảy đều; tổng bằng 1 | — |
| "trung bình 5 bước" (`s03-05`) | số bước trước lần dịch chuyển đầu | **lý do $1/(1-\beta)$ không rút ra được** |
| $\lVert F(x)-F(y)\rVert_1\le\beta\lVert x-y\rVert_1$ (`s03-10`) | sau một vòng, khoảng cách còn không quá $\beta$ lần | vì sao cột tổng 1 thì $\lVert\bar Mv\rVert_1\le\lVert v\rVert_1$ (`s03-11`) |
| $\lVert r^t-r^*\rVert_1\le\beta^t\lVert r^0-r^*\rVert_1\le2\beta^t$ (`s03-10`) | co $t$ lần, nhân sai số ban đầu | **"≤ 2" không rút ra được**; nhãn hình "đạt đúng cận" gây hiểu sai |
| $\lVert r^{t+1}-r^*\rVert_1\le\tfrac{\beta}{1-\beta}\Delta_t$ (`s03-12`) | (1) $\beta+\beta^2+\cdots$; (2) đo được | **vì sao $\Delta_{t+k}\le\beta^k\Delta_t$ không rút ra được** |
| $\tau=(1-\beta)\varepsilon/\beta$ (`s03-12`) | đổi vế công thức trên | "21 vòng" dùng $\tau$ nào thì không rõ |

---

## 2. Đề xuất lần trước: đã làm gì và tốt đến đâu

| Đề xuất (`nhan-xet-truoc.md`) | Trang mới | Đã làm | Đánh giá |
|---|---|---|---|
| §2.1 Nhắc lại vấn đề rò ở đầu mạch (một dòng chữ và dải hình) | `s03-01` | **Một phần.** Dải "mất 1/4" / "1/16 mỗi trang" đã có; dòng chữ bị bỏ vì dải hình mang ý đó | Dải hình tốt và đủ cho nút cụt. Đầu mạch vẫn chưa nêu bẫy và chu kỳ (mục 3, điểm 1) |
| §2.2 Ví dụ cho thấy cải tiến sửa được gì | `s03-06`, `s03-09` | **Làm.** C cụt đưa vào hình ba phần; hình trước/sau ba ô | Tốt. Giữ dòng thay số bốn trang theo NT23 là hợp lý, vì hình đã mang C cụt với ba màu cùng khác 0 |
| §2.3 Vì sao dịch chuyển phá chu kỳ | `s03-05`, `s03-09` | **Làm phần số.** Có $\Delta_t$ $0{,}53$; $0{,}43$; $0{,}34$; nhãn "hết nhịp chẵn lẻ" | Số đúng. Dải đồ thị đường ở `s03-05` chưa được mô tả, nên chưa kể được cơ chế |
| §2.4 Hệ số $\beta/(1-\beta)$ | `s03-12` | **Làm.** Nhãn $\beta+\beta^2+\cdots$, thêm câu Trực quan | Nhãn tốt. Thiếu mắt xích "bước sau ≤ $\beta$ lần bước trước"; cụm "phần dịch còn lại" mơ hồ |
| §2.5 Chứng minh: Duy nhất qua co, cận 2, $r^*\ge0$, phản ví dụ $\beta=1$ | `s03-10`, `s03-11` | **Một phần.** Duy nhất và $r^*\ge0$ đã có; "≤ 2" vào công thức nhưng không kèm lý do; phản ví dụ $\beta=1$ chưa có | Gạch Duy nhất nay dễ hiểu. Gạch Có nghiệm vẫn hụt một mắt xích (mục 3, điểm 5) |
| §2.6 Tách $4n+m$ | `s03-02` | **Làm tốt** | — |
| §2.7 Giải thích $1/(1-\beta)$ | `s03-05` | **Một phần.** Thành nhãn hình, không có lý do | Việc của sinh viên hỏi đúng con số đã in trên hình |
| L1 Thêm bài tập cuối mạch | `s03-13` | **Làm tốt.** Có đề Bài tập 03.2, hình, gợi ý; 59/60 | Bài này dùng cả phần bù ($\delta=x$) lẫn tính duy nhất, nên khớp mạch |
| L2 Ghi rõ ngoại lệ vòng rút gọn | đầu mạch; `storyboard-chung.md` §0.3 | **Làm tốt** | — |
| L3 Nêu cách giữ bất biến | `s03-03`, `s03-04`, `s03-09` | **Làm** | "Vì cột của $\bar M$ tổng 1" và "$\beta\cdot1+(1-\beta)\cdot1$" đã lên trang |
| L4 Tốt nhất / xấu nhất / thực tế cho số vòng | `s03-10` | **Một phần.** Hình có đường đồ thị đường và đường bốn trang | Nhãn "đạt đúng cận" sai so với đường cận được vẽ; thiếu trường hợp tốt nhất; "118" không có đường |
| L5 Tổng chi phí và giới hạn mở mạch 4 | lead `s04-00` | **Chuyển** sang mạch 4 | Chấp nhận được |
| L6 Chạy tay hiện từng bước | `s03-03`, `s03-08` | **Làm.** Vòng 1 chia ba lượt theo nhãn bước | Ô $\Delta$ gắn vào lượt *bù* / *phần chung* (sai nhãn); nội dung các lớp hình chưa mô tả |
| L7 Gộp lời giải câu hỏi vào trang ý tưởng | `s03-05` | **Làm tốt.** Mạch vẫn 14 trang | — |
| §4 `s03-02`: dải "Nhắc lại" LẶP-LŨY-THỪA | `s03-02` | Không làm (#37) | Chấp nhận được; rủi ro nhỏ ở các cột $\Delta$ và *dừng* (mục 5) |
| §4 `s03-02`: đổi việc thành "bỏ dòng 3 thì tổng bao nhiêu" | `s03-02` | Làm | Tốt |
| §4 `s03-04`: hình bẫy C | `s03-04` | Không làm (#39) | Chấp nhận được, vì trang đang 40/40 |
| §4 Bảng tình trạng "đã sửa / chưa" | `s03-05`, `s03-09` | Không làm; hình trước/sau thay một phần | Nên làm lại ở dạng nhẹ (mục 3, điểm 1) |
| §4 Câu mô hình bỏ "đi như phép bù"; hình vẽ trên bẫy C | `s03-05` | Làm | Tốt. Tên $\beta$ đặt ở `s03-06` cũng chấp nhận được |
| §4 Trực quan "nhận"; dạng ma trận chuyển sang trang đánh giá | `s03-06`, `s03-09` | Làm | Tốt |
| §4 `β=1`, viền dòng 3–4; đổi việc của sinh viên | `s03-07` | Hai ý đầu làm; việc không đổi | Viền đậm làm lộ đáp án của việc "chỉ hai dòng khác" (mục 5) |
| §4 Lớp "nhân $\beta$ / thu 1/5 / chia đều" | `s03-08` | Không làm (hình không mô tả) | Mất hình ảnh trực quan của "đánh thuế" |
| §4 Bỏ cột $r^1$; việc $r^1_{\mathrm C}$ | `s03-09` | Làm | Tốt |
| §4 Sửa chiều câu Trực quan; vẽ lại `co-l1`; việc 66 | `s03-10` | Làm | Tốt, trừ nhãn hình (mục 3, điểm 4) |
| §4 Hình hai lần chạy tiến lại gần nhau | `s03-10` / `s03-11` | Không làm | Đây là hình ảnh trực tiếp nhất của "co" (mục 3, điểm 5) |
| §4 Thêm "và nếu $\beta=1$?" vào việc | `s03-11` | Không làm | Nên thêm vào ghi chú diễn giả hoặc hình |
| §4 Nói rõ 21 vòng trên đồ thị nào, với ngưỡng nào; việc $\beta=0{,}9$ | `s03-12` | Một phần: có "bốn trang", chưa có $\tau$; việc $\beta=0{,}9$ đã làm | — |

**Tóm lại:** gần hết các đề xuất về cấu trúc đã làm, và làm tốt: bài tập cuối mạch, gộp lời giải, ghi ngoại lệ, hình trước/sau, chạy tay theo lượt, tách $4n+m$. Phần còn yếu là những đề xuất về *cơ chế trực quan*: vì sao $1/(1-\beta)$, vì sao hết nhịp chẵn lẻ, hình hai lần chạy co lại, lý do "≤ 2", mắt xích $\Delta_{t+k}\le\beta^k\Delta_t$. Phần mô tả lớp hình ở hai trang ▶ cũng còn sơ sài.

---

## 3. Chỗ cần sửa trước hết

Mỗi điểm ứng với một chỗ "không rút ra được" ở mục 1. Không điểm nào thêm trang.

1. **Ba chỗ hỏng chưa hiện ở đầu mạch (`s03-00`, `s03-01`, `s03-05`, `s03-09`).**
   - Lead `s03-00` viết lại, vẫn 23 âm tiết: "Sửa rò, bẫy và chu kỳ của mạch 2: mọi đồ thị có một điểm cố định, tìm sau số vòng biết trước."
   - Thêm một **dải tình trạng** ba ô nhỏ, cùng bố cục ba đồ thị của `s02-11`, đặt góc phải trên hình:
     - `s03-05`: "C cụt: đã sửa" (viền đậm), "bẫy C: chưa", "đường: chưa";
     - `s03-09`: ba ô "đã sửa".
   - Nhãn mỗi ô ≤ 5 âm tiết, nên không tốn số đếm. Ô bên trái của `dich-chuyen-slide.svg` nên thêm đồ thị đường nhỏ nhãn "vẫn Δ = 2/3", để thấy cả hai chỗ hỏng còn lại trước khi đưa ra cách sửa.

2. **"Trung bình 5 bước" không có lý do (`s03-05`).**
   - Ở nhánh "1 − β: trang bất kỳ", thay nhãn "trung bình 5 bước" bằng hai nhãn: "mỗi bước: 1/5" và "≈ 1 lần mỗi 5 bước".
   - Thêm một dải năm ô bước, ô thứ năm có tia dịch chuyển.
   - Việc của sinh viên giữ nguyên câu hỏi, nhưng đáp án không còn in sẵn. Có thể đổi thành "với $\beta=0{,}85$?" (đáp án ≈ 6,7).

3. **Cơ chế "hết nhịp chẵn lẻ" chưa được vẽ (`s03-05`).**
   - Mô tả cụ thể dải đồ thị đường. Hàng trên, không dịch chuyển: vị trí theo bước 0–5 là B, A, B, C, B, A, với nhãn "chẵn: luôn ở B".
   - Hàng dưới, có dịch chuyển ở bước 3 (tia đứt, tới B): B, A, B, **B**, A, B. Ô bước 3 viền đậm, nhãn "bước lẻ mà ở B".
   - Nhãn chung giữ "hết nhịp chẵn lẻ".

4. **Hình `co-l1-slide.svg` (`s03-10`) có nhãn sai và thiếu đường.**
   - Đổi nhãn "đạt đúng cận" thành "× 0,8 mỗi vòng: chậm nhất". Đường $\tfrac8{27}\cdot0{,}8^t$ song song với cận $2\cdot0{,}8^t$ nhưng nằm dưới, vì nó đạt đúng $\beta^t\lVert r^0-r^*\rVert_1$ chứ không đạt $2\beta^t$.
   - Đường bốn trang ghi "× 0,4: nhanh hơn"; chấm $4/175$ ghi "$r^2$ của `s03-08`" để nối với chạy tay.
   - Thêm đường cận $2\cdot0{,}85^t$ nét đứt mảnh, để giao điểm "118" có đường đi qua.
   - Thêm nhãn góc "mọi trang cụt: 1 vòng" cho trường hợp tốt nhất (5 âm tiết).
   - Trong công thức, đổi nhãn dưới $\lVert r^0-r^*\rVert_1$ từ "≤ 2" thành "$\le1+1$". Nhãn nằm trong KaTeX nên không tốn chữ, và cho sinh viên lý do của số 2.

5. **Nghĩa của "co" và mắt xích của gạch Có nghiệm (`s03-11`).**
   - Thêm hình `co-hai-lan-chay-slide.svg`. Trang "Ý tưởng chứng minh:" giữ trần 50 kể cả khi có hình. Nội dung hình:
     - đồ thị đường ba trang, $\beta=\tfrac45$;
     - hai hàng cột chạy từ $u=(\tfrac13,\tfrac13,\tfrac13)$ và từ $(0,1,0)$, qua vòng 0, 1, 2;
     - vòng 1 là $(\tfrac15,\tfrac35,\tfrac15)$ và $(\tfrac7{15},\tfrac1{15},\tfrac7{15})$; hai hàng dao động ngược pha nhưng lại gần nhau;
     - khoảng cách $\tfrac43$, $\tfrac{16}{15}$, $\tfrac{64}{75}$ ghi giữa hai hàng, nhãn "× 4/5";
     - đường đứt $r^*=(\tfrac7{27},\tfrac{13}{27},\tfrac7{27})$ nhãn "cả hai tới đây".
   - Hình này cho thấy liền cả "co", "duy nhất" và "vì sao hết dao động".
   - Gạch *Có nghiệm*: thêm một công thức hiển thị phía trên danh sách (không tính số đếm), $r=F(r)\iff(\mathrm I-\beta\bar M)r=(1-\beta)u$. Đổi đuôi gạch từ "hệ $r=F(r)$ có nghiệm" thành "ma trận vuông khả nghịch" (+1 chữ, trang thành 50/50).
   - Gạch *Co*: nếu còn chỗ, ghi trong công thức hiển thị nhãn "chia hết $\lvert v_j\rvert$, trừ nhau chỉ nhỏ đi" dưới $\lVert\bar Mv\rVert_1\le\lVert v\rVert_1$.

6. **Mắt xích của Hệ quả (`s03-12`).**
   - Thêm công thức hiển thị (không tính số đếm) $\Delta_{t+k}\le\beta^k\Delta_t$, nhãn "co với $x=r^{t+k}$, $y=r^{t+k-1}$".
   - Câu Trực quan đổi "Phần dịch còn lại" thành "Quãng còn tới $r^*$" (số đếm không đổi).
   - Dòng số liệu viết: "Bốn trang, $\tau=\varepsilon/4$: dừng sau 21 vòng; cận mọi đồ thị: 86." (+2).
   - Dòng Kết luận rút còn "$\beta=0{,}85$: 118 vòng." (−2), vì $\varepsilon=10^{-8}$ đã có ở dòng trên. Trang ước 36–38/40.

7. **Hình lớp của hai trang ▶ chưa có nội dung (`s03-03`, `s03-08`).**
   - `pagerank-bon-trang-run-0..4.svg`:
     - lớp 0: bốn cột $\tfrac14$, cạnh là đồ thị bốn trang thu nhỏ;
     - lớp 1 *tổng nút cụt*: nhãn "δ = 0: không cụt";
     - lớp 2 *chia điểm*: cột $z$ $\tfrac38$, $\tfrac5{24}$, viền đứt ở mức $\tfrac14$;
     - lớp 3 *phần chung*: mỗi cột co còn $\tfrac45$ (phần bị cắt tô sọc, nhãn "nộp 1/5"), rồi đặt mũ $\tfrac1{20}$ (nhãn "chia đều"); cột A $\tfrac7{20}$ có mũi tên nhãn "về gần 1/4";
     - lớp 4: vòng 2, $\tfrac{31}{100}$ và $\tfrac{23}{100}$, đường đứt $r^*$ ($\tfrac9{28}$, $\tfrac{19}{84}$), nhãn "Δ = 2/25 ≤ τ: dừng".

     Lớp 3 là hình ảnh "đánh thuế" mà không cần chữ trên trang.
   - `bu-c-cut-run-0..5.svg`: dùng bảng lớp đã đề xuất ở `nhan-xet-truoc.md` §4. Gồm cột C viền đậm "δ = 1/4"; các cột hạ xuống với khung đứt "tổng 3/4: mất"; mũ "bù" $\tfrac1{16}$ trên mỗi cột với nhãn "tổng 1"; rồi vòng 2, vòng 3. Thêm nhãn "Δ ÷ 4 mỗi vòng" cạnh cột $\Delta$, để sinh viên tin dãy có giới hạn.

---

## 4. Kiểm trình tự NT-DSFA-14

Trình tự tổng thể đã đúng:
- **Cải tiến 1:** ý tưởng `s03-01` → mã giả `s03-02` → chạy tay `s03-03` → đánh giá `s03-04`.
- **Cải tiến 2,** lặp lại từ ý tưởng: lời giải và ý tưởng `s03-05`, định nghĩa `s03-06` → mã giả `s03-07` → chạy tay `s03-08` → đánh giá `s03-09` … `s03-12`.
- Bài tập cuối mạch ở `s03-13`. Không có đoạn mã trên trang chiếu. Không nhắc lại ứng dụng.

Các chỗ còn lệch:

| # | Chỗ lệch | Trang | Mức | Đề xuất |
|---|---|---|---|---|
| D1 | **Cải tiến không mở bằng vấn đề.** Bước "bài toán" của vòng cải tiến (vì sao cần sửa) chỉ có phần nút cụt; bẫy và chu kỳ xuất hiện muộn | `s03-00`, `s03-01` | cần sửa | Mục 3, điểm 1 |
| D2 | **Độ phức tạp đặt ở trang mã giả** ($4n+m$ ở `s03-02`, `s03-07`), trước chạy tay, thay vì ở trang đánh giá | `s03-02`, `s03-07` | nhẹ, chấp nhận | Vòng rút gọn gộp "mã giả, độ phức tạp" nên được phép. Nên ghi một dòng ở mục 12 cho nhất quán với `s03-04` (trang đánh giá không còn chi phí) |
| D3 | **Đánh giá chưa đủ tốt nhất / xấu nhất / thực tế.** Trường hợp tốt nhất (1 vòng khi mọi trang là nút cụt) chỉ nằm trong việc của sinh viên ở `s03-07`; xấu nhất và thực tế có trên hình nhưng nhãn sai hoặc không gọi tên | `s03-10` | cần sửa | Mục 3, điểm 4 |
| D4 | **Nhãn bước trong chạy tay lệch với listing.** Ô $\Delta$ hiện ở lượt *bù* (`s03-03`) và *phần chung* (`s03-08`), nhưng $\Delta$ do bước *đo thay đổi* của LẶP-LŨY-THỪA tính. Dòng 4 của MỘT-VÒNG-DỊCH-CHUYỂN không có nhãn mà được gộp vào *phần chung* | `s03-03`, `s03-08` | nhẹ | Tách ô $\Delta$ thành lượt riêng nhãn *đo thay đổi* (thêm một lượt bấm, fragment vẫn chỉ thêm). Hoặc giữ cùng lượt nhưng ghi hai nhãn "*bù* · *đo thay đổi*" |
| D5 | **Hàm con gọi lại nhưng không nhắc lại hàm gọi.** PAGERANK chỉ là một dòng gọi LẶP-LŨY-THỪA; ý nghĩa của $\tau$, $K$, $\Delta$, *dừng* nằm ở `s02-05`, cách năm trang | `s03-07` | nhẹ | Tùy chọn, nếu đo còn chỗ (25/40): "**Nhắc lại:** LẶP-LŨY-THỪA lặp chia điểm tới khi $\Delta\le\tau$ hay hết $K$ vòng." (khoảng +13, thành 38/40) |
| D6 | **Cải tiến 2 đi quá vòng rút gọn** | `s03-09` … `s03-12` | đã ghi ngoại lệ | Đã ghi ở đầu mạch và `storyboard-chung.md` §0.3; đạt |
| D7 | **Tổng chi phí (số vòng × chi phí một vòng) không có trong mạch** | `s03-12` | chấp nhận | Đã chuyển sang lead `s04-00` (#13). Nếu dòng Kết luận còn chỗ, viết "118 vòng × $(4n+m)$" |

---

## 5. Góp ý khác theo trang (góc nhìn sinh viên)

- **`s03-01`.** Câu Trực quan đang lặp ý của tiêu đề. Đổi thành "**Trực quan.** Người lướt ở nút cụt chọn đều một trang." (+1 chữ, 30/30). Câu này nối thẳng với lead "sửa đổi của người lướt"; ý "không mất" đã có ở dải hình "mất 1/4 / 1/16 mỗi trang". Việc "viết cột C của $\bar M$" đã có đáp án trên hình ($0\to1/4$). Nên đổi thành "viết cột C của $\bar M$ khi C và D cùng cụt" (đáp án: hai cột $u$).
- **`s03-04`.** Câu hỏi và bốn phương án tốt. Việc "nêu $\mathcal D$ của biến thể bẫy C" đòi sinh viên nhớ lại hình của `s02-03`. Nên nhắc trong ghi chú diễn giả rằng giảng viên trỏ lại `s02-10`.
- **`s03-05`.** Nhãn "không nút cụt" ở ô bẫy C nên thành "không cụt: bù = 0". Như vậy lời giải (B) có lý do ngay trên hình: phép bù không làm gì trên bẫy C.
- **`s03-06`.** Tốt. Hình ba phần nên ghi tổng trên đỉnh cột C cụt ("1/5", "4/15"), để sinh viên thấy ba màu cộng lại đúng bằng $r^1$ của `s03-09` (trường hợp C cụt).
- **`s03-07`.** Việc "chỉ hai dòng khác MỘT-VÒNG-BÙ" đã lộ đáp án vì dòng 3–4 được viền đậm. Đổi thành "dòng 3 gộp những phần nào của $F$ ở `s03-06`?" (đáp án: (2) và (3)). Việc này nối listing với công thức có màu.
- **`s03-09`.** Thêm nhãn ở ô bẫy C: "C vẫn cao nhất; A, B, D > 0". Nhãn trả lời câu "sửa nghĩa là gì" mà sinh viên sẽ hỏi khi thấy $95/148$. Việc $r^1_{\mathrm C}=5/12$ gần với $0{,}42$ trên hình, nhưng sinh viên vẫn phải tính phân số chính xác, nên giữ.
- **`s03-10`.** Câu Trực quan "nhân tối đa $\beta$" đúng; viết "còn không quá $\beta$ lần" thì tự nhiên hơn và không tốn thêm chữ.
- **`s03-11`.** Việc "chỉ bước dùng $\beta<1$" nên nhắc ở ghi chú diễn giả có hai đáp án: Có nghiệm hoặc Duy nhất, và tốc độ. Phản ví dụ $\beta=1$ trên đồ thị đường (khoảng cách giữ $2/3$) có thể đặt thành hàng thứ ba mờ trong hình hai lần chạy, nhãn "β = 1: không co".
- **`s03-13`.** Tốt. Gợi ý đã nêu $\delta=x$; nên thêm vào hình nhãn "X: nút cụt", để sinh viên thấy bài dùng phép bù.

---

## 6. Ngân sách trang (trần 72, NT-DSFA-16)

Báo cáo này **không đề xuất thêm trang**. Mạch 3 giữ 14 trang; phần giảng giữ 70/72. Ước tính số đếm sau khi sửa (cần đo lại bằng `deck_lint.py`):

| Trang | Hiện tại | Sau đề xuất | Ghi chú |
|---|---|---|---|
| `s03-00` | 0 | 0 | lead viết lại, vẫn 23 âm tiết |
| `s03-01` | 29/30 | 30/30 | đổi câu Trực quan |
| `s03-05` | 27/30 | 27/30 | chỉ đổi nhãn hình (mỗi nhãn ≤ 5 âm tiết) |
| `s03-07` | 25/40 | 25/40 (38/40 nếu thêm dòng Nhắc lại) | D5, tùy chọn |
| `s03-10` | 29/30 | 29/30 | nhãn "1+1" nằm trong KaTeX; còn lại là nhãn hình |
| `s03-11` | 49/50 | 50/50 | thêm hình, công thức hiển thị, đổi đuôi gạch Có nghiệm; trần 50 giữ khi có hình |
| `s03-12` | 36/40 | khoảng 36–38/40 | công thức hiển thị không tính; +2 cho $\tau$, −2 ở Kết luận |

Thêm một hình mới (`co-hai-lan-chay-slide.svg`): tổng số hình của bài tăng từ 30 lên 31. Mọi số trong hình mới tôi đã tính tay ở mục 3, điểm 5; cần chạy lại bằng `diem_co_dinh.py`.

---

## 7. Chấm điểm

Bản này tiến bộ rõ so với lần trước. Cấu trúc mạch đã đúng NT-DSFA-14, có bài tập cuối mạch, có hình trước/sau, và chạy tay đi từng bước. Hai tiêu chí đầu vẫn dưới 9 vì mục Kể lại còn các chỗ "không rút ra được": ba chỗ hỏng chưa hiện ở đầu mạch, lý do của "5 bước", cơ chế "hết nhịp chẵn lẻ", nghĩa trực quan của "co", và gạch Có nghiệm. "Liên kết ví dụ–toán" dưới 9 vì ý 3 còn hở ở "≤ 2", ở $\Delta_{t+k}\le\beta^k\Delta_t$ và ở $1/(1-\beta)$. "Trực quan hóa" bị trừ vì hai bộ hình ▶ chưa có nội dung lớp và hình `co-l1` có nhãn sai.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |
