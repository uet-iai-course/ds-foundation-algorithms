# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Tổng kết", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `168253a` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach7-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 6,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Tổng kết", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 7 "Tổng kết", Bài 04 (vòng 3)

**Tóm tắt.** Bản này sửa được lỗi nặng nhất của vòng trước: bản đồ ở `lec04-s07-03` không còn lộ đáp án của bài tập `lec04-s07-04`. Bản đồ có thêm nhãn "vì sao cần" và nhãn ý tưởng cho cả năm phương án, nên sinh viên đã kể lại được ý đồ và ý tưởng chính. Lời giải bài tập có số liệu làm lý do. Giả thiết của hàng "khối lượng rác" đã đúng. Còn năm chỗ cần sửa:

1. **Mất định nghĩa $s_i=1-\rho_i/r^*_i$** (`s07-01`). Không trang nào của mạch 7 còn cho biết khối lượng rác được tính ra sao. Đây là lỗi mới do bản sửa gây ra.
2. **Câu hỏi trung tâm đứng sau hai bảng ký hiệu dày** (`s07-01` và `s07-02` đứng trước `s07-03`), lệch thứ tự "bài toán trước" của NT-DSFA-14.
3. **Bản đồ chưa cho thấy cải tiến gọi thuật toán chính thế nào.** Chỉ có một mũi tên "dùng lại". Các ký hiệu $S$, $T$, $h$, $a$, $\rho$, $N$ dùng trên mạch 7 chưa được giải thích ở đâu.
4. **Hai hàng lời giải ở `s07-04` còn yếu.** Hàng (a) thiếu "$w$ dồn vào «thể thao»", nên sinh viên chọn PageRank theo chủ đề tính trước sẽ tưởng mình sai. Hàng (c) không có lý do. Danh sách "trang tổng hợp" thiếu "cho truy vấn".
5. **Phần chung còn mô tả cũ của hình:** bảng §5 của `storyboard-chung.md` vẫn ghi "ô được chọn, chi phí trên Web".

---

## 1. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" của `lec04-s07-00` đến `lec04-s07-06` và mô tả hình `ban-do-chuong-tra-loi-slide.svg`.)*

### 1.1 Ý đồ của phần này

Phần này trả lời câu hỏi: ngoài PageRank chung, liên kết còn cho những điểm nào (`s07-03`)? Bản đồ nêu ba lý do một điểm PageRank chung chưa đủ: người dùng có sở thích khác nhau, cụm trang có thể thổi điểm, và một trang có thể vừa dẫn đường vừa mang nội dung. Ứng với mỗi lý do là một cột, gồm một thuật toán chính, có khi thêm một cải tiến, và một giả thiết ở đáy cột phải còn giữ. Phần đi từ bảng kết quả, sang bảng thuật toán, tới bản đồ, rồi bài chọn phương pháp theo đầu ra, câu tự kiểm tra và tài liệu.

- **Kể lại được:** vấn đề và lý do cần giải quyết. Đây là tiến bộ so với vòng trước, nhờ nhãn "vì sao cần".
- **Vướng ở thứ tự đọc:** sinh viên gặp hai bảng 58 đơn vị toàn ký hiệu ($\Delta_t$, $x$, $m$, $y_\rho$, $\psi_1$) trước khi biết các bảng ấy trả lời câu hỏi nào (`s07-01`, `s07-02`).
- **Nhãn "dẫn đường, nội dung"** chỉ gợi ý. Không rút ra được từ trang chiếu rằng hai vai trò này cần *hai điểm* cho mỗi trang (`s07-03`).

### 1.2 Từng phương pháp

| Phương pháp | Ý tưởng (một câu) | Các bước bằng lời | Vì sao giải được | Khác phương pháp trước |
|---|---|---|---|---|
| PageRank theo chủ đề | Bước dịch chuyển chỉ nhảy về các trang của chủ đề ("dịch chuyển về S", `s07-03`). Rút ra được, nhưng $S$ là gì thì **không rút ra được từ trang chiếu** (`s07-03`). | Chỉ đoán được là một phép lặp có dừng sớm (`s07-02`: "tối đa $K$ vòng, dừng sớm khi $\Delta\le\tau$"). Từng bước **không rút ra được** (`s07-02`). | Gợi được: điểm dồn về vùng gần các trang mình thích. | Ô trên cùng "PageRank chung" không ghi "dịch chuyển đều", nên sự khác biệt chỉ đoán được. Chi phí $5n+\ell$ không có số nào để so (`4n+ℓ` không xuất hiện). |
| Ghép véc-tơ | Tính sẵn $k$ véc-tơ chủ đề rồi cộng theo trọng số ("cộng k véc-tơ"; công thức tuyến tính ở `s07-01`). Rút ra được. | Rút ra được phần lớn: tính trước $k$ véc-tơ; khi có truy vấn, cộng có trọng số trên từng trang của $C$. **Không rút ra được** $C$, $c$ là gì (`s07-02`). | Rút ra được từ `s07-04`: $31\,000\ll1{,}3\cdot10^{12}$. Nhưng $1{,}3\cdot10^{12}$ là chi phí của việc gì thì không ghi. | Chuyển việc tính sang trước. Cần "cùng β, bù theo u" (đáy cột). Rút ra được. |
| TrustRank | Như PageRank theo chủ đề nhưng dịch chuyển về $T$ (mũi tên "dùng lại", nhãn "dịch chuyển về T"). Rút ra được. $T$ là "trang đã kiểm" chỉ đoán được từ "T không trỏ vào cụm". | Rút ra được ở mức "gọi PageRank theo chủ đề với $S=T$". | Một phần: "điểm 0 ngoài tầm T" (`s07-01`). Câu "thêm trang hỗ trợ không tăng $y_\rho$" (`s07-02`) dùng $y_\rho$ chưa được giải thích. | Cụm không nhận phần dịch chuyển: chỉ suy được nếu đặt hai công thức $y$ và $y_\rho$ cạnh nhau và thấy công thức sau không còn $m$. |
| Khối lượng rác | So TrustRank với PageRank của chính trang ("so ρ với r*"). Rút ra được nếu biết $\rho$ là TrustRank. | **Không rút ra được từ trang chiếu** (`s07-01`, `s07-02`, `s07-03`): không trang nào nói thủ tục này gọi PageRank, gọi TrustRank rồi tính $1-\rho/r^*$. Định nghĩa $s_i$ đã mất khỏi `s07-01`. | Rút ra được từ `s07-04`: $\rho_{\mathrm Y}\approx\rho_{\mathrm A}$ nhưng $s_{\mathrm Y}=0{,}53$, $s_{\mathrm A}=-0{,}40$. Ngưỡng $s>0$ có ở câu 2 của `s07-05`. | Rút ra được: TrustRank không tách được Y khỏi A, khối lượng rác tách được theo dấu. |
| HITS | Hai điểm $h$, $a$ tính lẫn nhau. Rút ra được, nhưng $h$ là trung tâm và $a$ là uy tín thì **không rút ra được** (`s07-03`, `s07-04`). | Đoán được: lặp $a$ từ $h$, rồi $h$ từ $a$. Bước chuẩn hóa ($N$) **không rút ra được** (`s07-01`). | Hai vai trò thì cần hai điểm. Gợi được. | Rút ra được: không có bước dịch chuyển, không có cận sai số từ $\Delta$, cần "λ₁ đơn", chạy trên đồ thị con (`s07-02`, `s07-04`). |

### 1.3 Các công thức chính

- **$\lVert r^{t+1}-r^*_v\rVert_1\le\frac{\beta}{1-\beta}\Delta_t$ (`s07-01`).** Đọc được: sai số sau một vòng bị chặn bởi một hệ số nhân với $\Delta_t$. Ghép với "dừng sớm khi $\Delta\le\tau$" (`s07-02`), sinh viên đoán được $\Delta$ là đại lượng dùng để dừng. Nhưng $\Delta$ là *thay đổi giữa hai vòng* thì **không rút ra được** (`s07-01`, `s07-02`). Độ lớn của hệ số (bằng 4 khi $\beta=4/5$) cũng không có.
- **$r^*_{\sum_qw_qv_q}=\sum_qw_qr^*_{v_q}$ (`s07-01`).** Kể lại được: trộn sở thích thì trộn điểm. $w$ là trọng số của truy vấn chỉ suy được từ cột đầu vào ở `s07-02`.
- **$y=\frac{x}{1-\beta^2}+\frac{\beta}{1+\beta}\frac mn+\frac1{n(1+\beta)}$ (`s07-01`).** Tên hàng "hệ số khuếch đại" cho biết $1/(1-\beta^2)$ phóng to một thứ gì đó. $y$ là điểm trang đích, $x$ là phần nhận từ ngoài cụm, $m$ là số trang hỗ trợ: **không rút ra được từ trang chiếu** (`s07-01`). Sinh viên chỉ đoán được $m$ gắn với trang hỗ trợ, nhờ đối chiếu với `s07-02`.
- **$y_\rho=x_\rho/(1-\beta^2)$ (`s07-01`).** Thấy công thức không còn $m$, khớp với "thêm trang hỗ trợ không tăng $y_\rho$" (`s07-02`). Phần "vẫn bị nhân $1/(1-\beta^2)$, nên cần $x_\rho$ nhỏ, tức $T$ không trỏ vào cụm" thì không được nói ra.
- **$\sum_ir^*_is_i=0$: luôn có trang $s\le0$ (`s07-01`).** Kể lại được hệ quả. Vì sao tổng bằng 0 thì **không rút ra được** (`s07-01`): thiếu $s_i=1-\rho_i/r^*_i$, nên không thấy $1-1=0$, dù cột giả thiết đã ghi "$r^*$, $\rho$ là phân phối".
- **$h^*=N(\psi_1)$, $\psi_1$ của $LL^{\mathsf T}$ (`s07-01`).** Biết $\psi_1$ gắn với $LL^{\mathsf T}$. Còn "$\psi_1$ là véc-tơ riêng ứng với trị riêng lớn nhất", "$N$ là chia cho phần tử lớn nhất" và $L$ là gì: **không rút ra được** (`s07-01`).
- **Chi phí ở `s07-02`.** So được với nhau vì cùng đơn vị "mỗi vòng", và có trường hợp tốt nhất (dừng sớm) lẫn xấu nhất ($K$ vòng). Riêng "cộng $n$", "cộng $2n$" đứng trong cột "mỗi vòng" dễ bị đọc thành chi phí mỗi vòng, trong khi đó là chi phí trả một lần.
- **Số liệu ở `s07-04`.** Kể lại được: $31\,000$ phép toán so với $1{,}3\cdot10^{12}$; $\rho$ của Y ngang A, còn $s$ khác dấu.

**Kết luận.** Ý đồ và ý tưởng của cả năm phương pháp đã kể lại được, hơn hẳn vòng trước (khi đó bốn trên năm phương pháp không kể lại được). Các bước chạy của khối lượng rác và HITS, cùng ý nghĩa các thành phần của ba công thức ($y$, $s$, $h^*$), vẫn chưa rút ra được. Phần lớn chỗ thiếu sửa được bằng nhãn ≤ 5 âm tiết trên bản đồ (số đếm 0) và một ô công thức ở `s07-01` (mục 4).

---

## 2. Đối chiếu với nhận xét trước

| Đề xuất vòng trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| 4.1 Gộp bản đồ và bài tập, hoặc phương án dự phòng "giữ 7 trang": bỏ lớp "chọn" khỏi bản đồ, chuyển lời giải về `s07-04` | `s07-03`, `s07-04` | **Đã làm theo phương án dự phòng** | Đạt mục chính: bản đồ không còn lộ đáp án, không ô nào bị làm nhạt, không còn nhãn chi phí khác đơn vị. Lời giải mang số lý do. Còn thiếu: mũi tên "tính trước" và "gọi"; cặp cột Y/A ở dạng hình (hiện chỉ là chữ trong ô bảng); "$w$ dồn vào thể thao". |
| Nhãn "vì sao cần" và nhãn ý tưởng trên bản đồ | `s07-03` | Đã làm | Đạt. Đây là thay đổi đem lại nhiều nhất cho mục Kể lại. |
| "HITS trên đồ thị con" | `s07-04` | Đã làm | Đạt. Nhưng hàng này vẫn không có lý do chọn $h$. |
| 4.2 Hàng khối lượng rác: giả thiết "$r^*$, $\rho$ là phân phối", hệ quả "luôn có trang $s\le0$" | `s07-01` | Đã làm, **mất một vế** | Giả thiết và hệ quả đã đúng theo Mệnh đề 04.21. Nhưng định nghĩa $s_i=1-\rho_i/r^*_i$ (có trong đề xuất) đã bị bỏ, và không trang nào của mạch 7 còn định nghĩa $s$. |
| 4.2 HITS: "$\psi_1$ của $LL^{\mathsf T}$" | `s07-01` | Đã làm | Đạt một phần: chưa nói $\psi_1$ là véc-tơ riêng, $N$ vẫn chưa được giải thích. "Cụm dạng đơn giản" chưa được rút gọn (không quan trọng). |
| 4.3 "mỗi vòng" lên tiêu đề cột; "dừng sớm khi $\Delta\le\tau$" | `s07-02` | Đã làm | Đạt. Bảng giờ có cả trường hợp tốt nhất và xấu nhất. |
| 4.3 Ô "Bảo đảm" của TrustRank viết bằng lời | `s07-02` | Làm một phần | "thêm trang hỗ trợ không tăng $y_\rho$": vế đầu đã bằng lời, nhưng $y_\rho$ vẫn là ký hiệu chưa giải thích. |
| 4.4 Câu 3 tự kiểm tra; nhãn mục tiêu "1, 4, 6" | `s07-05` | Đã làm | Đạt. Câu mới không tra thẳng được trên trang nào; muốn trả lời phải lấy $9n+2\ell$ trừ $5n+\ell$. |
| 4.5 `p.strand-keys` | `s07-00` | Đã làm | Đạt, khớp bố cục 7 trang. |
| Sửa mục Chức năng (bỏ "chi phí trên Web") | `s07-03` | Đã làm | Đạt ở trang. Nhưng bảng §5 của `storyboard-chung.md` vẫn ghi "ô được chọn, chi phí trên Web" (mục 4.6). |
| Cột "Trên ví dụ" ở bảng kết quả | `s07-01` | Chưa làm | Hợp lý vì trang đã 58/60. Có cách đưa hai số của Y vào mà không tăng số đếm (mục 4.2). |

---

## 3. Trình tự trình bày (NT-DSFA-14, NT-DSFA-16)

Mạch 7 không có thuật toán mới, nên không có các bước mã giả, chạy tay và cài đặt. Các bước còn áp dụng được: bài toán → ví dụ → tính chất → ý tưởng → đánh giá → cải tiến → bài tập.

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| 1 | **Bài toán đứng sau tính chất và đánh giá.** Thứ tự hiện tại: bảng kết quả (tính chất), bảng thuật toán (đánh giá), rồi mới đến câu hỏi trung tâm (bài toán) và bài tập (ví dụ). Sinh viên đọc 116 đơn vị ký hiệu trước khi biết chúng trả lời câu hỏi nào. | `s07-01`–`s07-03` | vừa |
| 2 | **Định nghĩa của khối lượng rác bị mất**, nên không kể lại được cải tiến này làm gì và vì sao $\sum_ir^*_is_i=0$. | `s07-01` | vừa |
| 3 | **Cải tiến chưa nối với thuật toán chính.** Bước 9 yêu cầu cải tiến "lặp lại từ ý tưởng" của thuật toán chính. Trên bản đồ, Ghép và Khối lượng rác chỉ đứng dưới thuật toán chính, không có mũi tên cho thấy Ghép gọi PageRank theo chủ đề $k$ lần, và Khối lượng rác gọi PageRank chung cùng TrustRank. | `s07-03` | vừa |
| 4 | **Giả thiết ở đáy cột trái thuộc về cải tiến, không thuộc thuật toán chính.** "cùng β, bù theo u" là điều kiện của Ghép (Mệnh đề 04.8). PageRank theo chủ đề không cần điều kiện này. Dòng "Mỗi cột đúng khi giả thiết ở đáy cột còn giữ" khiến sinh viên tưởng cả cột cần nó. | `s07-03` | nhẹ |
| 5 | **Lời giải của ví dụ tổng hợp chưa đủ.** Hàng (a) thiếu "$w$ dồn vào «thể thao»". Theo lời giải của ghi chú, chọn "$r^*_v$ của chủ đề đó" cũng đúng. Hàng (c) không có lý do chọn $h$. Danh sách (c) thiếu "cho một truy vấn", là căn cứ để chạy HITS trên đồ thị con. | `s07-04` | vừa |
| 6 | **Ví dụ chưa nối với công thức ở bảng kết quả.** Các số Y $0{,}310$ / $0{,}146$ chưa xuất hiện cạnh hai công thức $y$, $y_\rho$. | `s07-01` | nhẹ |
| 7 | **Đánh giá chưa nêu bất biến** (giữ tổng 1; $\max h=1$). Chấp nhận được với trang tổng kết. | `s07-02` | nhẹ |
| 8 | **Chi phí trả một lần lẫn trong cột "mỗi vòng"** ("cộng $n$", "cộng $2n$"). | `s07-02` | nhẹ |
| 9 | **Ứng dụng.** Mạch 7 không nêu lại hệ thống nào; "cổng thông tin" ở `s07-04` là tình huống của bài tập. | — | đạt |
| 10 | **Bài tập cuối mạch.** Câu 1 và câu 2 buộc vận dụng; câu 3 buộc suy ra $4n+\ell$ từ bảng. | `s07-05` | đạt |

---

## 4. Đề xuất

### 4.1 Đổi thứ tự trang (sửa lỗi 1; không thêm trang)

| Trang mới | Nội dung | Bước NT-DSFA-14 |
|---|---|---|
| `s07-01` | Vấn đề trung tâm (bản đồ, hiện là `s07-03`) | bài toán, ý tưởng, cải tiến |
| `s07-02` | Bài tập: chọn phương pháp theo đầu ra (hiện là `s07-04`, có fragment) | ví dụ |
| `s07-03` | Bảng tổng kết (hiện là `s07-01`) | tính chất |
| `s07-04` | Bảng tổng kết (tiếp) (hiện là `s07-02`) | đánh giá |
| `s07-05`, `s07-06` | giữ nguyên | bài tập, tài liệu |

**Vì sao nên đổi:**

- Sinh viên thấy câu hỏi và bức tranh tổng thể trước, rồi tự chọn phương pháp ngay trên bản đồ vừa xem.
- Dòng cuối bản đồ ("đúng khi giả thiết ở đáy cột còn giữ") dẫn thẳng sang cột "Giả thiết cần giữ" của bảng kết quả.
- Câu 3 tự kiểm tra (chi phí) đứng ngay sau bảng chi phí.

**Việc phải sửa kèm:**

- Đổi `data-handrun="true"` sang trang mới `s07-02`.
- Sửa các chỗ nhắc tới `s07-04` ở `storyboard-chung.md`: §0 mục 5, 8, 9; §2 "Fragment"; §5 bảng hình.
- Sửa danh mục `p.strand-keys` thành "bản đồ chương · chọn phương pháp · bảng kết quả · bảng thuật toán · tự kiểm tra".

*Nếu NT15 cố định thứ tự khung* (kết quả, thuật toán, vấn đề trung tâm), giữ thứ tự hiện tại. Khi đó thêm vào đầu `s07-01` một dòng dẫn "Câu hỏi: mỗi kết quả cần giả thiết nào?". Dòng này cần khoảng 7 đơn vị, nên phải lấy lại chỗ theo cách ở 4.3.

### 4.2 Bản đồ `ban-do-chuong-tra-loi-slide.svg` (sửa lỗi 3, 4; mục 1.2)

Mọi nhãn ≤ 5 âm tiết, nên số đếm vẫn là 22/30. Các nhãn thêm vào trung tính, không chỉ ra danh sách nào dùng phương pháp nào, nên bài tập vẫn còn tác dụng.

- **Quan hệ gọi (mũi tên nét liền, khác mũi tên nét đứt "dùng lại"):**
  - từ ô "Ghép véc-tơ" lên ô "PageRank theo chủ đề", nhãn "tính trước k lần";
  - từ ô "Khối lượng rác" lên ô "TrustRank", nhãn "gọi";
  - từ ô "Khối lượng rác" lên ô trên cùng "PageRank chung", nhãn "gọi" (mũi tên vòng qua lề trái cột giữa).

  Với các mũi tên này, sinh viên kể lại được các bước của Khối lượng rác: gọi PageRank chung, gọi TrustRank, rồi so hai kết quả.
- **Ký hiệu đặt cạnh ô** (phần tử `<text>` riêng, như quy ước đã có):
  - cạnh "dịch chuyển về S": "S: trang chủ đề";
  - cạnh "dịch chuyển về T": "T: trang đã kiểm";
  - dưới "so ρ với r*": "s = 1 − ρ/r*";
  - trong ô HITS: "h: trung tâm", "a: uy tín", "N: chia cho max".
- **Ô trên cùng:** thêm nhãn phụ "dịch chuyển đều", để "về S", "về T" có cái để so.
- **Đáy cột trái:** nối ô "cùng β, bù theo u" với ô Ghép bằng một vạch ngắn, kèm nhãn "ghép cần:". Hoặc sửa dòng cuối mặt trang thành "Mỗi cột đúng khi giả thiết ở đáy cột còn giữ; cột trái: phần ghép." (khoảng +4, vẫn dưới 30).
- **Tùy chọn:** đặt nhãn "vì sao cần" trên ba mũi tên từ ô "PageRank chung" xuống ba cột, thay vì đặt trên ô bài toán. Khi đó hình đọc được thành câu: "PageRank chung → không phân biệt sở thích → Theo chủ đề".

### 4.3 Bảng kết quả (hiện là `s07-01`) (sửa lỗi 2, 6; số đếm gần như không đổi, cần đo lại)

- **Gộp hàng "hệ số khuếch đại" và hàng "TrustRank" thành một hàng "cụm thao túng"**, để hai công thức đứng cạnh nhau:
  - Giả thiết: "cụm đơn giản, không nút cụt, $T$ ngoài cụm; $x$: từ ngoài, $m$: số trang hỗ trợ".
  - Công thức: "$y=\frac{x}{1-\beta^2}+\frac{\beta}{1+\beta}\frac mn+\frac1{n(1+\beta)}$ (Y: 0,310); $y_\rho=\frac{x_\rho}{1-\beta^2}$ (Y: 0,146); điểm 0 ngoài tầm $T$".

  Sinh viên thấy ngay hai số hạng theo dịch chuyển (một trong hai chứa $m$) biến mất, và điểm của Y giảm còn một nửa. Đó là lý do TrustRank chống được cụm. Số đếm ước tương đương hai hàng cũ: bỏ "hệ số khuếch đại", "tới được từ T", thêm $x$, $m$ và hai nhãn Y. Bảng còn năm hàng.
- **Hàng "khối lượng rác":** thêm "$s_i=1-\rho_i/r^*_i$" vào ô công thức, trước "$\sum_ir^*_is_i=0$". Số đếm tăng khoảng 1.
- **Hàng "giới hạn HITS":** giữ nguyên, vì $N$ và vai trò của $h$ đã được giải thích trên bản đồ (4.2).

### 4.4 Bảng thuật toán (hiện là `s07-02`) (sửa lỗi 8; mục 1.3)

- Chú thích dưới bảng: "Tối đa $K$ vòng, dừng sớm khi thay đổi $\Delta\le\tau$; «cộng»: một lần; bộ nhớ tính bằng byte." (khoảng +4).
- Để bù: bỏ "có" trong "không có cận sai số từ $\Delta$" (−1), và bỏ "cộng $v$" ở hai hàng (−2; phần bộ nhớ cho $v$ chuyển xuống ghi chú diễn giả).
- Ô "Bảo đảm" của TrustRank: "thêm trang hỗ trợ không tăng $y_\rho$" giờ đọc được nếu hàng gộp ở 4.3 đã giải thích $y$ và $m$. Giữ nguyên.

Cả trang phải đo lại, trần 60.

### 4.5 Bài tập chọn phương pháp (hiện là `s07-04`) (sửa lỗi 5)

- **Hàng (a), lời giải:** "ghép, $w$ dồn vào «thể thao», $g$: $31\,000\ll1{,}3\cdot10^{12}$ nếu tính lại". Bỏ "véc-tơ" và "mỗi truy vấn"; câu hỏi đã nói danh sách được lập theo truy vấn.
- **Hàng (c), danh sách:** "trang tổng hợp cho truy vấn" (+2).
- **Hàng (c), lời giải:** "HITS trên đồ thị con, $h$: tổng hợp là trung tâm" (+3).
- **Bù:** câu hỏi "chọn phương pháp, đầu ra" (−2); bỏ "nhưng" ở hàng (b) (−1).

Số đếm ước 37 + 5 − 3 ≈ 39, trần 40; cần đo lại.

**Vì sao không thêm hình vào trang này:** cặp cột Y/A sẽ trực quan hơn, nhưng thêm hình thì trần hạ xuống 30, buộc phải cắt chữ của lời giải. Cặp cột ấy đã có ở `hai-truc-nguong-slide.svg` của mạch 5, nên giữ dạng bảng.

**Cần kiểm thêm:** §2 quy định fragment trên bảng dùng `<tr class="fragment">`, còn trang này dùng fragment trên ô (`td`). Cần chạy `deck_lint.py` xem có chấp nhận không. Nếu không, đổi thành hai `<tr>` cho mỗi danh sách, hoặc ghi ngoại lệ vào §2.

### 4.6 Các trang còn lại và phần chung

- **`s07-05`:** đạt. Câu 3 có thể hiểu là so với "gọi KHỐI-LƯỢNG-RÁC hai lần", đáp án $K(4n+\ell)\approx1{,}2\cdot10^{12}$. Không cần sửa trang; ghi chú diễn giả nên nêu rõ phép so ấy.
- **`s07-06`:** đạt, ở đúng 60/60. Thiếu Blum, Hopcroft, Kannan (nguồn cho chứng minh Định lý 04.28 có trên deck). Đây là chỗ sửa nhỏ, chỉ làm nếu thay được một dòng.
- **`storyboard-chung.md` §5:** sửa hàng `ban-do-chuong-tra-loi-slide.svg` thành "bản đồ chương thêm nhãn vì sao cần, nhãn ý tưởng, ký hiệu, mũi tên gọi, giả thiết ở đáy cột; không lớp chọn, không chi phí".

### 4.7 Ngân sách

Không thêm hay bỏ trang: mạch 7 vẫn 7 trang, phần giảng 71/72. Mọi nhãn hình mới ≤ 5 âm tiết, nên số đếm bằng 0. Ba trang `s07-01`, `s07-02`, `s07-04` (đánh số hiện tại) phải đo lại sau khi sửa.

---

## 5. Điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 6 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8 |
