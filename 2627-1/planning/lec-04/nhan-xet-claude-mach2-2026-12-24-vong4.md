# Nhận xét của Claude CLI (thay Codex): mạch 2 "Xếp hạng theo chủ đề: PageRank theo chủ đề", Bài 04 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d2561ad` cộng thay đổi chưa commit; 11 trang (lec04-s02-00, lec04-s02-01, lec04-s02-02, lec04-s02-03, lec04-s02-04, lec04-s02-05, lec04-s02-06, lec04-s02-07, lec04-s02-08, lec04-s02-09, lec04-s02-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-24-vong3.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét mạch 2 (lec04-s02-00 → lec04-s02-10): Xếp hạng theo chủ đề, PageRank theo chủ đề (vòng 4)

Tôi đã đọc 11 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`, rồi tính lại mọi số trên trang. Tất cả đều đúng:
- $r^*_v=(9/35,\,59/210,\,19/105,\,59/210)$; dòng kiểm $r^*_{v,\mathrm B}$ cũng đúng.
- Bốn hàng của bảng chạy tay đúng, cùng $\Delta_0=4/5$, $\Delta_1=4/25$, $\Delta_2=8/125$.
- Số mới ở lec04-s02-08 đúng: $\lVert r^3-r^*_v\rVert_1=8/875+2\cdot8/2625+8/2625=16/875\approx0{,}018$.
- $K_\varepsilon=86$ đúng, vì $\ln(2\cdot10^8)/\ln1{,}25\approx85{,}7$.
- $86\cdot1{,}5\cdot10^{10}\approx1{,}3\cdot10^{12}$ phép toán, tức khoảng 1290 s, khoảng 22 phút.

**Tóm tắt.** Vòng này chỉ có một thay đổi, và thay đổi đó tốt:
- **Đã sửa:** ví dụ ở lec04-s02-08 nay đặt đúng tại điểm dừng ($\Delta_2=8/125\le\tau\Rightarrow\lVert r^3-r^*_v\rVert_1=16/875\le0{,}256$). Nhãn "$\Delta_1\ (t=2)$" gây nhầm đã bỏ.
- **Vẫn chưa làm:** mọi đề xuất khác. Hai việc đã sang vòng thứ ba liên tiếp chưa làm:
  - đặt tính co và tính duy nhất đúng chỗ, có chứng minh;
  - lời kết "quá chậm → mạch 3".
- Bốn ô có điều kiện ở phần Kể lại vẫn còn trống: "tính khi truy vấn", cơ chế B = C + 1/10, nghĩa của "không giãn", và ε khác τ.

Vì vậy tôi đề xuất một **gói sửa tối thiểu** (mục "Gói sửa tối thiểu" bên dưới). Gói này chủ yếu thêm hoặc đổi một dòng chữ, không thêm trang, và đủ để lấp các chỗ trên.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

- **Vấn đề:** PageRank chung cho mọi người cùng một bảng xếp hạng: A đầu; B, C, D cùng 0,226. Người tìm "jaguar" về xe lại muốn trang về xe (B, D) lên trước. Lưu sẵn một véc-tơ cho mỗi người thì cần $8\cdot10^{18}$ byte (lec04-s01-06).
- **Cách làm:** giữ nguyên phép lặp PageRank. Chỉ đổi chỗ người lướt "nhảy ngẫu nhiên" tới: thay vì nhảy đều mọi trang, chỉ nhảy về tập chủ đề $S$.
- **Đường đi của mạch:** định nghĩa → tổng điểm luôn bằng 1 → ý tưởng → mã giả → chạy tay → lỗi cài đặt → bất biến → hội tụ → chi phí. Mạch kết bằng con số: mỗi truy vấn tốn khoảng 1300 s.

Chỗ chưa kể lại được:
- **Không rút ra được từ trang chiếu (lec04-s02-00, lec04-s02-01):** thuật toán này tránh $8\cdot10^{18}$ byte bằng cách nào. Không trang nào nói "không lưu, tính khi có truy vấn". Chữ "Mỗi truy vấn" ở lec04-s02-09 chỉ ngầm cho biết điều đó.
- **Không rút ra được từ trang chiếu (lec04-s02-09):** 1300 s là tốt hay xấu, và bước tiếp theo là gì.
  - Trang không viết "≈ 22 phút", không viết "quá chậm", không trỏ sang mạch 3.
  - Sinh viên chỉ gặp lời kết luận ở trang sau, lec04-s03-01 ("quá nhiều phép toán"). Như vậy mạch 2 không tự khép.

### 2. Các phương pháp

**a) PAGERANK-THEO-CHỦ-ĐỀ (thuật toán chính)**

- **Ý tưởng một câu:** chạy PageRank như Bài 03, nhưng phần $1-\beta$ "nhảy ngẫu nhiên" chỉ rót vào các trang của $S$.
- **Từng bước, kể bằng lời** (lec04-s02-04, lec04-s02-03):
  1. Chia đều toàn bộ điểm cho các trang của $S$; trang ngoài $S$ được 0.
  2. Mỗi vòng, cộng điểm đang kẹt ở các nút cụt.
  3. Mỗi trang chia đều điểm của mình cho các trang nó trỏ tới.
  4. Điểm mới của một trang gồm ba phần: phần nhận theo liên kết nhân β; phần nút cụt nhân β, chia đều cho mọi trang; phần $1-\beta$ chia đều cho các trang của $S$.
  5. Đo tổng chênh lệch giữa điểm mới và điểm cũ. Dừng khi chênh lệch không quá τ, hoặc khi đã chạy đủ $K$ vòng.
- **Vì sao giải được vấn đề:** mỗi vòng B, D được cộng thêm 1/10, còn A, C không được gì. Kết quả B, D đạt 0,281, vượt A (0,257) và C (0,181) (lec04-s02-05).
- **Khác Bài 03:** khởi tạo $r\leftarrow v$ thay cho $r\leftarrow u$; số hạng dịch chuyển là $(1-\beta)v_i$ thay cho $(1-\beta)/n$. Hai chỗ này đóng khung vàng ở lec04-s02-04 và tô cam ở lec04-s02-03, nên dễ thấy.

Chỗ chưa kể lại được:
- **Không rút ra được từ trang chiếu (lec04-s02-05): vì sao B hơn C đúng 1/10 ở mọi vòng, và vì sao B = D.** Đây là chỗ quan trọng nhất về trực giác, vì nó cho thấy cơ chế của ý tưởng.
  - Hình chỉ có hai nhãn rời: "cùng nguồn A, D" và "B hơn 1/10".
  - Sinh viên phải tự ghép ba ý: B, C, D đều nhận ⅓ điểm của A; B và C nhận ½ của D, còn D nhận ½ của B; vì vậy ba trang có cùng phần liên kết, và chỉ B, D có thêm 1/10.
  - "B hơn 1/10" không nói hơn ai. Bảng gộp cột "B = D" mà không giải thích vì sao gộp được.
- **lec04-s02-05, hình:**
  - Chú giải chỉ có hai lớp (nhánh β, nhánh 1 − β). Hình còn ba lớp không có chú giải: cạnh nâu đậm B→A, C→A; dải be trên bốn cạnh A→B, A→C, D→B, D→C; vòng nâu quanh B và C.
  - Màu nâu đậm gần với màu cam của nhánh dịch chuyển.
  - Ở trạng thái cuối, các ô $r^0$ (0, ½, 0, ½) đứng cạnh nhãn của vòng 1 ("$z_{\mathrm A}=1/4$", "không +1/10").
- **lec04-s02-01:** các số $r^*_v=(9/35,\dots)$ lấy từ đâu. Trang không nhắc rằng đó chính là 0,257 / 0,281 / 0,181 đã gặp ở lec04-s01-07.
- **lec04-s02-06:** "Ghi đè r giữa vòng" sai ra sao. Trang không có số minh họa.

**b) Quy tắc dừng và cách chọn số vòng (lec04-s02-08, lec04-s02-09)**

- **Ý tưởng:** mỗi vòng, khoảng cách tới đáp số co ít nhất β lần. Vì vậy chênh lệch đo được Δ cho biết còn sai bao nhiêu, và cũng tính trước được số vòng đủ dùng.
- **Từng bước:** dừng khi Δ ≤ τ; khi đó sai số không quá 4τ. Nếu chưa dừng, sau 86 vòng sai số chắc chắn ≤ $10^{-8}$.

Chỗ chưa kể lại được:
- **Không rút ra được từ trang chiếu (lec04-s02-08):** vì sao khoảng cách co β lần. Câu "phần liên kết không giãn" không được giải thích bằng lời hay bằng số. Bước $\Delta_{t+1}\le\beta\Delta_t$, cần để suy ra hệ số $\beta/(1-\beta)$, cũng không có.
- **Không rút ra được từ trang chiếu (lec04-s02-09):**
  - ε khác τ thế nào. Bảng lại ghi "τ = $10^{-8}$" ngay dưới dòng "bảo đảm ε" với ε = $10^{-8}$, nên sinh viên dễ đồng nhất hai đại lượng.
  - "20–23" đo với những tập $S$ nào.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $F_v(r)_i$, ba số hạng (s02-01) | (1) Mỗi trang trỏ tới $i$ gửi điểm của nó chia cho bậc ra, nhân β. (2) Điểm nút cụt nhân β, chia đều $n$ trang. (3) Phần $1-\beta$ đổ về $S$ theo $v$. | Đủ. Ba số hạng vẫn một màu, trong khi s02-03 đã tô xanh và cam. |
| $(v_S)_i$ (s02-01) | Trang trong $S$ được $1/\lvert S\rvert$, trang ngoài được 0. | Đủ. |
| Dòng kiểm $r^*_{v,\mathrm B}=59/210$ (s02-01) | B nhận β·(⅓ của A + ½ của D), cộng 0 từ nút cụt, cộng 1/10 dịch chuyển. | Không nói $r^*_v$ lấy từ đâu. |
| $\sum_iF_v(r)_i=1$ (s02-02) | Liên kết và nút cụt chuyển đi β phần của tổng; dịch chuyển góp $1-\beta$; tổng vẫn 1. | Đủ. |
| $r'_i\leftarrow\beta z_i+\beta\delta/n+(1-\beta)v_i$ (s02-03, s02-04, s02-07) | Ba số hạng ứng với ba dòng mã giả. | Đủ. Ở s02-07, chữ "*dịch chuyển* cộng đủ ba số hạng" dễ đọc nhầm thành "số hạng dịch chuyển". Ý ở đây là vòng lặp có nhãn ▷ dịch chuyển trong mã giả. |
| $\lVert r^t-r^*_v\rVert_1\le\beta^t\lVert r^0-r^*_v\rVert_1$, với $\le1+1$ (s02-08) | Khoảng cách tới đáp số co ít nhất β lần mỗi vòng. Lúc đầu khoảng cách không quá 2, vì đó là hai phân phối. | **Một phần.** "Không giãn" và tính duy nhất không rút ra được từ trang. |
| $\lVert r^{t+1}-r^*_v\rVert_1\le\frac{\beta}{1-\beta}\Delta_t$ (s02-08) | Sai số còn lại không vượt tổng các bước sau: $(\beta+\beta^2+\cdots)\Delta_t$. | **Một phần.** Thiếu $\Delta_{t+1}\le\beta\Delta_t$. |
| Dòng ví dụ $\Delta_2=8/125\Rightarrow16/875\le0{,}256$ (s02-08) | Tại điểm dừng của bảng, cận bảo đảm sai số ≤ 0,256; sai số thật là 0,018. | **Đủ (mới).** Trang không bình luận rằng cận lỏng khoảng 14 lần, và 0,256 lớn hơn cả khoảng cách giữa các điểm. |
| $2\beta^K\le\varepsilon$, $K_\varepsilon=86$ (s02-09) | Số vòng đủ để sai số chắc chắn ≤ ε với mọi $v$. Số 2 lấy từ "≤ 1+1". | **Một phần.** ε chỉ được định nghĩa ngầm. Quan hệ τ = ε/4 không được nói. |
| Bảng chi phí $5n+\ell$ (s02-09) | $2n+(n+\ell)+2n$. | Không nói vì sao bước dịch chuyển tốn $2n$, trong khi Bài 03 chỉ tốn $n$. |
| $86(5n+\ell)\Rightarrow1300$ s (s02-09) | Một truy vấn trên Web. | Thiếu kết luận (xem ý 1). |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Ví dụ đúng tại điểm dừng $r^3$; bỏ nhãn "$\Delta_1\ (t=2)$" | s02-08 | **Đã làm, tốt** | Chỉ số nay khớp định nghĩa $\Delta_t=\lVert r^{t+1}-r^t\rVert_1$, và cận gắn với đúng điểm dừng của bảng. Còn thiếu câu "(hàng t = 3 ở s02-05)" để sinh viên nối ngay hai trang. |
| Bước $\Delta_{t+1}\le\beta\Delta_t$; minh họa bằng Δ của bảng; biểu đồ sai số; câu "τ = ε/4" | s02-08 | Chưa làm | |
| Tính co β và tính duy nhất, có chứng minh, đặt sau s02-02 | (mới) | **Chưa làm, vòng thứ ba** | Lệch trình tự chính vẫn còn. |
| Câu chốt "≈ 22 phút, quá chậm → mạch 3" | s02-09 | Chưa làm (vẫn như vòng 3) | |
| Định nghĩa ε; nói "20–23" đo trên tập nào; lý do $2n$; ví dụ trường hợp tốt nhất; trường hợp trung bình | s02-09 | Chưa làm | |
| Cột B − C; lượt bấm của hình theo vòng; màu và chú giải; sửa "B hơn 1/10" | s02-05 | Chưa làm | |
| Tô màu $F_v$; nguồn gốc $r^*_v$; bỏ câu "Trực quan" trùng s02-03 | s02-01 | Chưa làm | |
| "+1/10 = (1−β)·½"; dòng so sánh với PageRank chung | s02-03 | Chưa làm | |
| Gộp s02-06 với s02-07; số minh họa cho từng lỗi | s02-06, s02-07 | Chưa làm | |
| "Tính khi truy vấn" ở dòng dẫn | s02-00 | Chưa làm | |
| Hình và gợi ý cho bài tập | s02-10 | Chưa làm | |

**Đánh giá chung:** 1 đề xuất làm tốt, khoảng 10 đề xuất chưa làm. Chưa có hình mới, lượt bấm mới hay thay đổi trình tự.

**Đính chính nhận xét trước:**
- Cột "B − C" không bằng 1/10 ở *mọi* hàng. Hàng 0 bằng ½; từ hàng 1 trở đi mới bằng 1/10.
- Lý do B = D không phải "đối xứng": đồ thị không đối xứng giữa B và D. Lý do đúng là B và D cùng nhận ⅓ của A và nhận ½ của nhau.

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | s01-06, s01-07, s01-12 | ✓ Ứng dụng nêu một lần ở mạch 1, mạch 2 không lặp lại: đúng quy tắc. Tuy vậy s02-00 không nhắc chiến lược "tính khi truy vấn", nên lời kết ở s02-09 không có điểm tựa. |
| Định nghĩa | s02-01 | **Lệch 1:** "$r^*_v$ là điểm cố định của $F_v$" ngầm cho rằng điểm cố định tồn tại và duy nhất, nhưng điều này chỉ được nêu ở s02-08. Câu "Trực quan. Người lướt nhảy về S" thuộc bước ý tưởng, đứng trước phần tính chất và trùng với s02-03. |
| Tính chất, có chứng minh | s02-02 | ✓ Giữ phân phối, có chứng minh. **Lệch 2:** tính co β và tính duy nhất (tính chất của bài toán) nằm ở s02-08, phần đánh giá, và chỉ có một câu trực quan, không có chứng minh. Phần "Hệ quả" của s02-02 lặp lại bất biến ở s02-07. |
| Ý tưởng | s02-03 | ✓ Có hình, có so sánh với Bài 03. |
| Mã giả, hàm con có tên | s02-04 | ✓ Có tên hàm con và dòng "Nhắc lại" cho các hàm gọi lại. |
| Chạy tay ngay sau mã giả, hiện dần | s02-05 | ✓ Có 5 lượt bấm, câu hỏi đặt trước lời giải. **Lệch 3:** hình không đổi theo vòng; ở trạng thái cuối, ô $r^0$ nằm cạnh nhãn của vòng 1. Không có câu kết luận đối chiếu lại với bài toán. |
| Cài đặt, không có mã | s02-06 | ✓ Không có mã. Trang chỉ có ba dòng, không có số minh họa, gần trống. |
| Đánh giá: bất biến | s02-07 | ✓ Đủ khởi tạo, duy trì, kết thúc. Phần kết thúc chưa nói khi Δ ≤ τ nhưng Δ > 0 thì được bảo đảm gì; cần trỏ sang s02-08. |
| Đánh giá: hội tụ, thời gian, bộ nhớ, tốt nhất, xấu nhất, trung bình | s02-08, s02-09 | **Lệch 4:** không có trường hợp trung bình; trường hợp tốt nhất không có ví dụ; ε và τ lẫn nhau. |
| Cải tiến | mạch 3 | Chấp nhận được. **Lệch 5:** s02-09 không trỏ sang mạch 3. |
| Bài tập cuối mạch | s02-10 | ✓ Có, nhưng không hình, không gợi ý. |

---

## Gói sửa tối thiểu (0 trang, ưu tiên làm ngay)

Sáu sửa đổi này đủ để lấp các chỗ "không rút ra được" ở phần Kể lại. Mỗi việc chỉ là một hoặc hai dòng chữ, hoặc thay một câu.

1. **lec04-s02-00:** thêm vào dòng từ khóa "· tính khi có truy vấn".
2. **lec04-s02-09:** thêm câu chốt dưới phép tính 1300 s: "≈ 22 phút mỗi truy vấn: tránh được $8\cdot10^{18}$ byte nhưng quá chậm → mạch 3: tính trước theo chủ đề."
3. **lec04-s02-09:** thêm dòng "ε: sai số muốn bảo đảm; τ: ngưỡng dừng theo Δ; τ = ε/4 là đủ (s02-08); K: trần số vòng, 86 vòng bảo đảm ε ngay cả khi chưa dừng." Sửa dòng cuối của bảng thành "đo trên bốn trang, τ = $10^{-8}$, mọi $S$ khác rỗng: 20–23" (hoặc ghi đúng tập $S$ đã đo).
4. **lec04-s02-05:** thay nhãn "B hơn 1/10" bằng "B, C, D: cùng phần liên kết (⅓ của A + ½ của D hoặc B); B, D thêm 1/10 ⇒ B = D = C + 1/10".
5. **lec04-s02-08:** thay câu "Trực quan" hiện có bằng hai dòng lấy số từ chính bảng s02-05:
   - "$r^{t+1}-r^t=\beta M(r^t-r^{t-1})$: phần dịch chuyển giống nhau nên triệt tiêu."
   - "$r^1-r^0=(+\tfrac15,-\tfrac15,+\tfrac15,-\tfrac15)$, tổng trị tuyệt đối 4/5. Đẩy theo cạnh: tại B, +1/15 từ A gặp −1/10 từ D, còn −1/30 (số âm và dương bù trừ, tổng không tăng). Được $(\tfrac1{10},-\tfrac1{30},-\tfrac1{30},-\tfrac1{30})$, tổng 1/5; nhân 4/5 được $4/25=\Delta_1$. Vậy $\Delta_{t+1}\le\beta\Delta_t$."

   Tôi đã kiểm: $r^2-r^1=(\tfrac2{25},-\tfrac2{75},-\tfrac2{75},-\tfrac2{75})=\tfrac45\cdot(\tfrac1{10},-\tfrac1{30},-\tfrac1{30},-\tfrac1{30})$.
6. **lec04-s02-02:** bỏ dòng "Hệ quả" (đã có ở s02-07). Dùng chỗ trống cho một lượt bấm: "**Mệnh đề (co).** $\lVert F_v(r)-F_v(r')\rVert_1\le\beta\lVert r-r'\rVert_1$, nên $r^*_v$ duy nhất: hai điểm cố định cách nhau $d$ thì $d\le\beta d$, suy ra $d=0$. Chứng minh: (3) triệt tiêu; (1)+(2) chỉ chuyển chênh lệch đi, số âm và dương bù trừ; rồi nhân β. Ví dụ số: s02-08." Đồng thời sửa s02-01 thành "$r^*_v$: điểm cố định (duy nhất, s02-02)".

   Tiêu đề s02-02 hiện đặt giữa trang, nửa trên còn trống khoảng 180 px. Kéo tiêu đề lên như các trang khác là đủ chỗ.

Mục 5 và 6 cùng sửa Lệch 1 và Lệch 2 mà không cần thêm trang.

---

## Các đề xuất khác, theo thứ tự ưu tiên

### Ưu tiên 2: lec04-s02-05, để ví dụ tự nói ra cơ chế (0 trang)

**Kế hoạch lượt bấm, giữ nguyên 5 lượt hiện có:**
1. Hàng 0 của bảng. Hình chỉ hiện các ô $r^0$: A 0, B ½, C 0, D ½.
2. Hàng 1, lời giải (b), hai dòng công thức $z_{\mathrm A}$ và $z_{\mathrm B}$.
   - Trên hình, các ô chuyển sang $r^1$ = (1/5, 3/10, 1/5, 3/10). Sáng hai cạnh B→A, C→A, nhãn "$z_{\mathrm A}=\tfrac14$".
   - Thêm "(c) 1/4 là $z_{\mathrm A}$: quên nhân β".
   - Thêm "(δ = 0: không có nút cụt)".
3. Hàng 2. Hiện dải be và nhãn ở mục 4 của gói tối thiểu. Thêm cột "B − C": ½, 1/10, 1/10, 1/10, 0,100.
4. Hàng 3, dừng.
5. Hàng $r^*_v$ và hàng PageRank chung, kèm câu kết: "PageRank chung: B = C = D vì cùng phần liên kết, cùng +1/20. Theo chủ đề chỉ đổi +1/20 thành +1/10 cho B, D và 0 cho C, nên B, D vượt A, C." Câu này nối thẳng về lec04-s01-07.

**Màu và chú giải:**
- Đổi cạnh nâu đậm B→A, C→A sang màu khác hẳn cam dịch chuyển, ví dụ xanh lá.
- Thêm hai mục chú giải: "cạnh tính $z_{\mathrm A}$" và "dải be: cạnh vào B, C, cùng nguồn A, D".
- Bỏ vòng nâu quanh B, C, hoặc chú giải cho nó.

### Ưu tiên 3: lec04-s02-08, nối cận với việc xếp hạng (0 trang)

- Ghi "(hàng t = 3 ở s02-05)" cạnh dòng $\Delta_2$.
- Thêm một dòng trả lời câu hỏi sinh viên sẽ hỏi: sai số bao nhiêu thì đủ để xếp hạng đúng?
  - "B − A = 5/210 ≈ 0,024. Sai số $\ell_1$ dưới 0,024 thì chắc chắn B > A, nên cần 4τ < 0,024, tức τ < 0,006. Với τ = 1/10, cận 0,256 không bảo đảm được thứ tự, nhưng $r^3$ thực tế đã đúng thứ tự (sai số 0,018): cận đúng với mọi $v$ nên lỏng."
  - Câu này giải thích vì sao τ ở s02-09 phải nhỏ hơn nhiều so với τ = 1/10 trong ví dụ.
- Nếu còn chỗ, thêm hình nhỏ thang log, $t=0..3$:
  - sai số thật: 0,876 → 0,114 → 0,046 → 0,018;
  - đường cận $\beta^t\cdot0{,}876$.

### Ưu tiên 4: lec04-s02-09, phần còn lại của đánh giá (0 trang)

- **Lý do của $2n$:** "$(1-\beta)v_i$: thêm một phép nhân mỗi trang".
- **Trường hợp tốt nhất, có ví dụ:** $v=(\tfrac13,\tfrac29,\tfrac29,\tfrac29)$ là phân phối dừng của bước đi theo liên kết. Khi đó $F_v(v)=v$ và $\Delta_0=0$; dừng sau 1 vòng.
- **Trường hợp trung bình:** nói thẳng "không có cận chung tốt hơn 86; tốc độ thật phụ thuộc đồ thị (bốn trang: Δ giảm ×1/5, rồi ×2/5)".

### Ưu tiên 5: các trang còn lại

- **lec04-s02-01:**
  - Tô ba số hạng của $F_v$ cùng màu với s02-03: (1) xanh, (2) xám, (3) cam.
  - Ghi $r^*_v\approx(0{,}257;\,0{,}281;\,0{,}181;\,0{,}281)$, kèm "đã gặp ở s01-07; tính bằng phép lặp ở s02-05".
  - Bỏ câu "Trực quan. Người lướt nhảy về S", vì trùng s02-03.
- **lec04-s02-03:**
  - Đổi nhãn thành "+1/10 = (1−β)·½".
  - Thêm một dòng: "PageRank chung: mỗi trang +1/20".
- **lec04-s02-06:** thêm số cho hai lỗi:
  - quên chia $\lvert S\rvert$: $v=(0,1,0,1)$, tổng điểm bằng 2 ở mọi vòng;
  - ghi đè $r$ giữa vòng: cập nhật A trước thì $r_{\mathrm B}=\tfrac45(\tfrac1{15}+\tfrac14)+\tfrac1{10}=\tfrac{53}{150}\ne\tfrac3{10}$.

  Nếu muốn có thêm một trang cho hình minh họa tính co, gộp s02-06 với s02-07 thành bảng "lỗi | phần bất biến bị phá | số" (−1 trang).
- **lec04-s02-07:**
  - Viết "vòng ▷ dịch chuyển (s02-04) cộng đủ ba số hạng".
  - Thêm vào ý kết thúc: "Δ ≤ τ ⇒ sai số ≤ 4τ (s02-08)".
- **lec04-s02-10:**
  - Thêm hình nhỏ đồ thị bốn trang: A viền đôi, mũi tên cam "+1/5 vào A".
  - Gợi ý: "B, C, D có cùng phần liên kết không? (xem s02-05)". Với $S=\{\mathrm A\}$ thì đúng là B = C = D, nên bài tập luyện được chính cơ chế đã học.
  - Đáp số xuất hiện ở lec04-s03-08 làm dữ liệu cho Bài tập 04.2. Đây là chuỗi bài tập có chủ ý nên chấp nhận được.

---

## Cân đối trang (trần 72 trang, NT-DSFA-16)

Theo `cac-mach-khac.md`, mạch 1–7 có 12 + 11 + 9 + 12 + 8 + 12 + 8 = 72 trang, đã chạm trần.

| Thay đổi | Số trang |
|---|---|
| Gói sửa tối thiểu: tính co ở s02-02 (thay dòng Hệ quả), minh họa ở s02-08 (thay câu Trực quan) | 0 |
| Ưu tiên 2–5: sửa trong trang hiện có, dùng lượt bấm | 0 |
| (Tùy chọn) thêm trang hình tính co (+1), bù bằng gộp s02-06 với s02-07 (−1) | 0 |
| **Tổng mạch 2** | **11 → 11** |

---

## Chấm điểm

- Phần Kể lại vẫn còn chỗ "không rút ra được": s02-00 và s02-09 (tính khi truy vấn, lời kết), s02-05 (cơ chế B = D = C + 1/10, các lớp hình), s02-08 ("không giãn", tính duy nhất), s02-09 (ε và τ). Vì vậy ba tiêu chí có điều kiện vẫn dưới 9.
- Sửa đổi ở s02-08 làm phần nối ví dụ với cận chặt hơn, nhưng chưa đủ để đổi bậc điểm của tiêu chí nào.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
