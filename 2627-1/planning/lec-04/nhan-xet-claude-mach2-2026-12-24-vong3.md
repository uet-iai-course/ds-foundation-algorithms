# Nhận xét của Claude CLI (thay Codex): mạch 2 "Xếp hạng theo chủ đề: PageRank theo chủ đề", Bài 04 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d2561ad`; 11 trang (lec04-s02-00, lec04-s02-01, lec04-s02-02, lec04-s02-03, lec04-s02-04, lec04-s02-05, lec04-s02-06, lec04-s02-07, lec04-s02-08, lec04-s02-09, lec04-s02-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-23-vong2.md`.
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
Tôi đã đọc 11 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Báo cáo ở dưới.

# Nhận xét mạch 2 (lec04-s02-00 → lec04-s02-10): Xếp hạng theo chủ đề, PageRank theo chủ đề (vòng 3)

Tôi tính lại mọi số trên trang và tất cả đều đúng:
- $r^*_v=(9/35,\,59/210,\,19/105,\,59/210)$;
- bốn hàng của bảng chạy tay, cùng $\Delta_0=4/5$, $\Delta_1=4/25$, $\Delta_2=8/125$;
- $\lVert r^2-r^*_v\rVert_1=8/175$;
- $K_\varepsilon=86$ (vì $\ln(2\cdot10^8)/\ln1{,}25\approx85{,}7$);
- $86\cdot1{,}5\cdot10^{10}\approx1{,}3\cdot10^{12}$, tức khoảng 1290 s.

**Tóm tắt.** Vòng này sửa ít, giống vòng trước.
- **Sửa tốt:** nhãn cạnh nay ghi rõ "×β/3, ×β/2, ×β" ở lec04-s02-03 và lec04-s02-05.
- **Sửa một phần:** nhãn "cùng nguồn A, D" ở lec04-s02-05, và thang thời gian "⇒ 1300 s" ở lec04-s02-09.
- **Chưa làm:** đặt tính co và tính duy nhất đúng chỗ, các lượt bấm và chú giải của hình ở s02-05, câu nối sang mạch 3, ε và τ, trường hợp trung bình, gộp s02-06 với s02-07, hai trang gần trống (s02-06, s02-10).

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

- **Vấn đề:** PageRank chung cho mọi người cùng một bảng xếp hạng (A đầu; B, C, D cùng 0,226). Người tìm "jaguar" về xe muốn trang về xe (B, D) lên trước. Lưu sẵn một véc-tơ cho mỗi người thì cần $8\cdot10^{18}$ byte, không lưu nổi (mạch 1).
- **Cách làm:** giữ nguyên phép lặp PageRank, chỉ đổi nơi người lướt "nhảy ngẫu nhiên" tới: nhảy về tập chủ đề $S$.
- **Đường đi của mạch:** định nghĩa → giữ phân phối → ý tưởng → mã giả → chạy tay → cài đặt → bất biến → hội tụ → chi phí. Mạch kết bằng con số: một truy vấn tốn $1{,}3\cdot10^{12}$ phép toán, khoảng 1300 s.

Chỗ chưa kể lại được:
- **Không rút ra được từ trang chiếu (lec04-s02-00, lec04-s02-01):** thuật toán này tránh $8\cdot10^{18}$ byte bằng cách nào. Không trang nào nói "tính khi có truy vấn". Tới lec04-s02-09, chữ "Mỗi truy vấn" mới ngầm cho biết điều đó.
- **Không rút ra được từ trang chiếu (lec04-s02-09):** 1300 s là tốt hay xấu, và bước tiếp theo là gì. Trang chỉ ghi "⇒ 1300 s". Không có lời kết luận "quá chậm" (chữ này có ở bản trước, nay không còn), không so với thời gian chờ chấp nhận được, không có câu "→ mạch 3: tính trước theo chủ đề". Sinh viên phải tự đổi ra khoảng 22 phút và tự kết luận.

### 2. Thuật toán PAGERANK-THEO-CHỦ-ĐỀ

- **Ý tưởng trong một câu:** chạy PageRank như Bài 03, nhưng phần $1-\beta$ "nhảy ngẫu nhiên" chỉ đổ về các trang của $S$.
- **Từng bước, kể bằng lời** (lec04-s02-04, lec04-s02-03):
  1. Chia đều toàn bộ điểm cho các trang của $S$; trang ngoài $S$ được 0.
  2. Mỗi vòng, cộng tổng điểm đang nằm ở các nút cụt.
  3. Mỗi trang chia đều điểm của mình cho các trang nó trỏ tới.
  4. Điểm mới của mỗi trang gồm ba phần: phần nhận theo liên kết nhân β; phần bù nút cụt chia đều cho mọi trang; phần $1-\beta$ chia đều cho các trang của $S$.
  5. Đo tổng chênh lệch giữa điểm mới và điểm cũ. Dừng khi chênh lệch không quá τ, hoặc khi đã chạy đủ $K$ vòng.
- **Vì sao giải được vấn đề:** mỗi vòng B, D được bơm thêm 1/10, còn A, C không được gì. Kết quả B, D đạt 0,281, vượt A (0,257) và C (0,181). Nhờ nhãn "×β/…" mới, sinh viên tự tính được $r^1$ từ hình ở lec04-s02-03.
- **Khác Bài 03:** khởi tạo $r\leftarrow v$ thay cho $r\leftarrow u$, và phần dịch chuyển là $(1-\beta)v_i$ thay cho $(1-\beta)/n$. Hai chỗ này được đóng khung vàng ở s02-04 và tô cam ở s02-03.

**Chỗ chưa kể lại được:**
- **lec04-s02-05, chỗ quan trọng nhất về trực giác: vì sao B hơn C đúng 1/10 ở mọi vòng.** Hình có nhãn "cùng nguồn A, D" (mới) và "B hơn 1/10". Sinh viên phải tự ghép ba ý:
  - B và C cùng nhận từ A (×β/3) và từ D (×β/2), nên phần liên kết của B bằng đúng điểm của C;
  - vì vậy B = C + 1/10;
  - và ở vòng 1, $z=1/4$ ở cả bốn trang, nên chỉ riêng phần dịch chuyển tạo ra khác biệt.

  Không câu nào trên trang nói ra các ý này. "B hơn 1/10" vẫn không nói hơn ai.
- **lec04-s02-05, hình.** Chú giải chỉ có hai lớp (nhánh β, nhánh 1 − β), nhưng hình dùng thêm ba lớp không có chú giải: cạnh nâu đậm B→A, C→A; dải tô be vào B, C; vòng nâu quanh B, C. Màu nâu đậm lại gần màu cam của nhánh dịch chuyển. Ở trạng thái cuối, hình còn trộn ô $r^0$ (0, 1/2, 0, 1/2) với nhãn của vòng 1 ("$z_{\mathrm A}=1/4$", "không +1/10").
- **lec04-s02-05:** không có câu nào giải thích vì sao bảng gộp được cột "B = D".
- **lec04-s02-01:** không nói các số $r^*_v=(9/35,\dots)$ lấy từ đâu, cũng không nhắc rằng đó chính là 0,257/0,281/0,181 đã gặp ở lec04-s01-07.
- **lec04-s02-06, dòng "Ghi đè r giữa vòng":** không có số minh họa, nên sinh viên không thấy kết quả sai ra sao.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $F_v(r)_i$, ba số hạng (s02-01) | (1) mỗi trang trỏ tới $i$ gửi phần điểm chia theo bậc ra, nhân β. (2) Tổng điểm nút cụt nhân β, chia đều cho $n$ trang. (3) Phần $1-\beta$ đổ về các trang của $S$. | Đủ. Ba số hạng vẫn một màu, trong khi s02-03 đã tô xanh và cam. |
| $(v_S)_i$ (s02-01) | Mỗi trang của $S$ được $1/\lvert S\rvert$, trang khác được 0. | Đủ. |
| Dòng kiểm $r^*_{v,\mathrm B}=59/210$ (s02-01) | Điểm của B = β·(phần từ A + phần từ D) + 0 + 1/10. | Không nói các số $r^*_v$ lấy từ đâu. |
| $\sum_iF_v(r)_i=1$ (s02-02) | Liên kết và nút cụt chuyển đi β phần của tổng điểm; dịch chuyển góp $1-\beta$; tổng vẫn bằng 1. | Đủ. |
| $r'_i\leftarrow\beta z_i+\beta\delta/n+(1-\beta)v_i$ (s02-03, s02-04, s02-07) | Ba số hạng ứng với ba dòng mã giả; s02-07 đánh nhãn (1), (2), (3). | Đủ. |
| $\lVert r^t-r^*_v\rVert_1\le\beta^t\lVert r^0-r^*_v\rVert_1$, với $\lVert r^0-r^*_v\rVert_1\le1+1$ (s02-08) | Khoảng cách tới đáp số co ít nhất β lần mỗi vòng. Lúc đầu khoảng cách không quá 2 vì đó là hai phân phối. | **Một phần.** "Phần liên kết không giãn" chưa được giải thích bằng lời hay bằng số. Phần nút cụt (2) không được nhắc. "Duy nhất" không chỉ rõ suy ra từ đâu. |
| $\lVert r^{t+1}-r^*_v\rVert_1\le\frac{\beta}{1-\beta}\Delta_t$ (s02-08) | Sai số còn lại không vượt tổng các bước sau. Mỗi bước sau ngắn hơn bước trước ít nhất β lần, nên tổng không vượt $(\beta+\beta^2+\cdots)\Delta_t$. | **Một phần.** Thiếu bước $\Delta_{t+1}\le\beta\Delta_t$. Nhãn "$\Delta_1\ (t=2)$" ý nói hàng $t=2$ của bảng s02-05, nhưng trong định lý thì $t=1$, nên dễ đọc nhầm. |
| $\Delta_t\le\tau\Rightarrow$ sai số $\le4\tau$ (s02-08) | Với β = 4/5, hệ số $\beta/(1-\beta)$ bằng 4. | Không nói hệ quả ngược: muốn sai số ≤ ε thì chọn τ = ε/4. Đây là cầu nối sang s02-09. |
| $2\beta^K\le\varepsilon$, $K_\varepsilon=86$ (s02-09) | Số vòng đủ để sai số chắc chắn ≤ ε, với mọi $v$; số 2 lấy từ "≤ 1+1" ở s02-08. | **Không rút ra được từ trang chiếu (lec04-s02-09):** ε chỉ được ngầm cho qua dòng "$\lVert r^K-r^*_v\rVert_1\le10^{-8}$"; trang không nói ε khác τ thế nào. "20–23" đo với những tập $S$ nào cũng không rõ. |
| Bảng chi phí, $5n+\ell$ (s02-09) | $2n+(n+\ell)+2n$. | Không nói vì sao bước dịch chuyển tốn $2n$, trong khi Bài 03 chỉ tốn $n$. |
| $86(5n+\ell)\approx1{,}3\cdot10^{12}\Rightarrow1300\,$s (s02-09) | Một truy vấn trên Web tốn khoảng 22 phút. | Thiếu kết luận và hướng đi tiếp (xem ý 1). |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Nhãn cạnh nhân β | s02-03, s02-05 | **Đã làm, tốt** | "×β/3, ×β/2, ×β" xóa được lỗi "quên nhân 4/5". Còn thiếu "+1/10 = (1−β)·½" và dòng so sánh "PageRank chung: mỗi trang +1/20". |
| Câu chốt nối sang mạch 3, có thang thời gian | s02-09 | **Một phần** | Có "10⁹ phép/giây ⇒ 1300 s". Không còn chữ "quá chậm". Chưa có "≈ 22 phút", chưa so với $8\cdot10^{18}$ byte, chưa có "→ mạch 3". |
| Ghi rõ "B, C cùng nhận từ A, D" | s02-05 | **Một phần** | Có nhãn "cùng nguồn A, D". Chưa có câu "phần liên kết của B = điểm của C", chưa có "$z=1/4$ ở cả bốn trang", "B hơn 1/10" chưa nói hơn ai. |
| Đổi màu cạnh tính $z_{\mathrm A}$, thêm chú giải cho lớp tô be và vòng nâu | s02-05 | Chưa làm | |
| Kế hoạch lượt bấm tách $r^0$ khỏi vòng 1; câu kết "B, D lên đầu" | s02-05 | Chưa làm | |
| Cột "B − C" (bằng 1/10 ở mọi hàng); biểu đồ cột chồng $r^*_v$ | s02-05 | Chưa làm | |
| Tô màu $F_v$; nguồn gốc $r^*_v$; bỏ hoặc thay câu "Trực quan" | s02-01 | Chưa làm | |
| Tính co β và tính duy nhất có chứng minh, đặt ngay sau s02-02 | (mới) | Chưa làm, vòng thứ hai liên tiếp | Lệch trình tự chính vẫn còn. |
| Bước $\Delta_{t+1}\le\beta\Delta_t$; ví dụ tại điểm dừng $r^3$; biểu đồ sai số | s02-08 | Chưa làm | |
| Định nghĩa ε; nói "20–23" đo trên tập nào; lý do $2n$; ví dụ trường hợp tốt nhất; trường hợp trung bình | s02-09 | Chưa làm | |
| Gộp s02-06 và s02-07; số minh họa cho từng lỗi | s02-06, s02-07 | Chưa làm | |
| Hình và gợi ý cho bài tập | s02-10 | Chưa làm | |
| Thêm "tính khi truy vấn" vào dòng dẫn | s02-00 | Chưa làm | |

**Đánh giá chung:** 1 đề xuất làm tốt, 2 đề xuất làm một phần, khoảng 11 đề xuất chưa làm. Phần đã sửa đúng hướng nhưng nhỏ. Chưa có hình mới, chưa có lượt bấm mới, chưa có thay đổi trình tự.

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | s01-06, s01-07, s01-12 | ✓ Ứng dụng chỉ nêu một lần, ở mạch 1, đúng quy tắc. s02-00 không nhắc chiến lược "tính khi truy vấn", nên cái kết ở s02-09 thiếu điểm tựa. |
| Định nghĩa | s02-01 | **Lệch 1:** "$r^*_v$ là điểm cố định của $F_v$" ngầm cho rằng điểm cố định tồn tại và duy nhất, nhưng điều này chỉ được phát biểu ở s02-08 (phần đánh giá). Câu "Trực quan. Người lướt nhảy về S" (thuộc bước ý tưởng) đứng trước phần tính chất và trùng với s02-03. |
| Tính chất của bài toán, có chứng minh | s02-02 | ✓ Giữ phân phối, có chứng minh. **Lệch 2:** tính co β và tính duy nhất, vốn là tính chất của bài toán, nằm ở s02-08, chỉ có câu trực quan, không có chứng minh. |
| Ý tưởng | s02-03 | ✓ Có hình. |
| Mã giả, hàm con có tên | s02-04 | ✓ Gọi lại TỔNG-NÚT-CỤT, MỘT-VÒNG, ĐỘ-THAY-ĐỔI; dòng "Nhắc lại" là vòng rút gọn hợp lý. |
| Chạy tay ngay sau mã giả, hiện dần | s02-05 | ✓ Có 5 lượt bấm, câu hỏi đặt trước lời giải. **Lệch 3:** hình không hiện dần theo vòng: ở trạng thái cuối, ô $r^0$ nằm cạnh nhãn của vòng 1. Câu kết luận đối chiếu với bài toán không có. |
| Cài đặt, không có mã | s02-06 | ✓ Không có mã. Trang chỉ có ba dòng, không có số minh họa. |
| Đánh giá: bất biến | s02-07 | ✓ Đủ khởi tạo, duy trì, kết thúc. Lặp gần nguyên văn phần "Hệ quả" của s02-02. |
| Đánh giá: hội tụ, thời gian, bộ nhớ, tốt nhất, xấu nhất, trung bình | s02-08, s02-09 | **Lệch 4:** không có trường hợp trung bình ("đo trên bốn trang" chỉ là một ví dụ đo). Trường hợp tốt nhất không có ví dụ. |
| Cải tiến | mạch 3 | Chấp nhận được, vì mạch 3 đi vòng rút gọn. **Lệch 5:** s02-09 không trỏ sang mạch 3. |
| Bài tập cuối mạch | s02-10 | ✓ Có, nhưng không hình, không gợi ý. Đáp số đã lộ ở lec04-s03-08. |

---

## Vấn đề và đề xuất theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1: lec04-s02-05, để ví dụ tự nói ra cơ chế (0 trang)

Đây là trang sinh viên dùng để "thấy" thuật toán. Hiện các nhãn đã có, nhưng không câu nào nối chúng lại.

- **Thêm cột "B − C" vào bảng**, giá trị 1/10 ở mọi hàng:
  - $3/10-1/5$;
  - $41/150-26/150$;
  - $71/250-46/250$;
  - $0{,}281-0{,}181$.

  Ghi chú dưới cột: "B, C cùng nhận từ A (×β/3) và D (×β/2), nên phần liên kết của B = điểm của C; B hơn C đúng phần dịch chuyển 1/10". Đây là bằng chứng bằng số cho cả ý tưởng.
- **Kế hoạch lượt bấm cho hình**, để hình đi cùng bảng:
  1. Chỉ hiện ô $r^0$ (0, ½, 0, ½), hàng 0 của bảng.
  2. Sáng hai cạnh B→A, C→A, ghi "$z_{\mathrm A}=\tfrac12\cdot\tfrac12+0=\tfrac14$, ×4/5 = 1/5". Hiện lời giải (b), kèm "(c) là $z_{\mathrm A}$: quên nhân β".
  3. Sáng các cạnh vào B và vào C, ghi "$z=1/4$ ở cả bốn trang: khác biệt chỉ do +1/10". Các ô trên hình chuyển sang giá trị của $r^1$ (1/5, 3/10, 1/5, 3/10).
  4. Hàng 2 và hàng 3 của bảng.
  5. Hàng $r^*_v$ và hàng PageRank chung, cùng câu kết "Chủ đề {B, D}: B, D đầu; PageRank chung: A đầu".
- **Màu và chú giải:**
  - đổi cạnh nâu đậm (B→A, C→A) sang màu khác hẳn cam dịch chuyển, ví dụ xanh lá;
  - thêm hai mục chú giải: "cạnh tính $z_{\mathrm A}$" và "dải be: cạnh vào B và C, cùng nguồn A, D";
  - sửa "B hơn 1/10" thành "B = C + 1/10".
- **Thêm một dòng nhỏ:** "B = D: đối xứng, cùng khởi đầu 1/2".
- Hai dòng công thức $z_{\mathrm A}$, $z_{\mathrm B}$ dưới đáy chuyển lên gắn với lượt bấm 2–3. Chỗ trống ở đáy, nếu muốn, dùng cho biểu đồ cột chồng $r^*_v$ ở lượt cuối:
  - A: 0,257, toàn xanh;
  - B = D: 0,181 xanh + 0,100 cam;
  - C: 0,181 xanh.

### Ưu tiên 2: tính co β và tính duy nhất, đặt đúng chỗ (sửa Lệch 1 và Lệch 2)

Tác giả đã hai vòng không thêm trang mới cho ý này. Tôi đề xuất hai phương án.

- **Phương án A (khuyến nghị, 0 trang ròng):** thêm trang "$F_v$ co hệ số β, $r^*_v$ duy nhất" ngay sau s02-02 (+1), và gộp s02-06 với s02-07 (−1, xem Ưu tiên 5).
- **Phương án B (không đổi cấu trúc):** thêm lượt bấm thứ hai vào lec04-s02-02, trang này còn trống ở nửa dưới.

Dù chọn phương án nào, nội dung gồm:
- **Mệnh đề:** $\lVert F_v(r)-F_v(r')\rVert_1\le\beta\lVert r-r'\rVert_1$.
- **Hệ quả:** nếu có hai điểm cố định cách nhau $d$ thì $d\le\beta d$, nên $d=0$; vậy $r^*_v$ duy nhất.
- **Chứng minh bằng lời**, chuyển câu "Trực quan" hiện có ở s02-08 về đây và nói đủ:
  1. Phần (3) giống nhau ở hai vế nên triệt tiêu.
  2. Phần (1)+(2): mỗi trang gửi hết phần chênh lệch đi (theo liên kết, hoặc chia đều nếu là nút cụt). Số dương và số âm gặp nhau ở cùng một trang thì bù trừ, nên tổng trị tuyệt đối không tăng. Đây là nghĩa của "không giãn".
  3. Nhân β.
- **Ví dụ số trên đồ thị bốn trang**, mô tả hình:
  - hiệu $d=v-u=(-\tfrac14,+\tfrac14,-\tfrac14,+\tfrac14)$, tổng trị tuyệt đối bằng 1;
  - đẩy $d$ theo cạnh; cạnh mang số âm tô đỏ, cạnh mang số dương tô xanh. Kết quả $(-\tfrac18,+\tfrac1{24},+\tfrac1{24},+\tfrac1{24})$, tổng trị tuyệt đối $\tfrac14$;
  - nhãn ở B, C, D: "−1/12 gặp +1/8: bù trừ";
  - nhân 4/5 được $\tfrac15\le\tfrac45$;
  - một ô cam: "+1/10 vào B, D có ở cả hai vế, gạch đi".
- Ở s02-01, sửa thành "$r^*_v$: điểm cố định (duy nhất, xem trang sau)".

### Ưu tiên 3: lec04-s02-08, nối với số liệu của ví dụ (0 trang)

- **Ghi bước còn thiếu:** áp dụng tính co cho $r^{t+1}$ và $r^t$ được $\Delta_{t+1}\le\beta\Delta_t$, rồi cộng các bước sau: $(\beta+\beta^2+\cdots)\Delta_t$.
- **Minh họa bằng chính bảng s02-05:** "Δ: 4/5 → 4/25 → 8/125, mỗi vòng nhân 1/5 rồi 2/5, đều ≤ β = 4/5".
- **Thay ví dụ $r^2$ bằng đúng điểm dừng:** $\Delta_2=8/125\le\tau$ bảo đảm $\lVert r^3-r^*_v\rVert_1\le4\cdot\tfrac8{125}=0{,}256$; thực tế là $16/875\approx0{,}018$. Bỏ nhãn "$\Delta_1\ (t=2)$", vốn dễ đọc nhầm.
- **Hình nhỏ thang log, $t=0..3$:**
  - sai số thật: 0,876 → 0,114 → 0,046 → 0,018;
  - đường cận $\beta^t\cdot0{,}876$;
  - các điểm cận $4\Delta_{t-1}$: 3,2; 0,64; 0,256.
  - Chú thích: "cận đúng với mọi $v$; ở ví dụ này cận lỏng".
- **Thêm dòng nối sang s02-09:** "muốn sai số ≤ ε: chọn τ = ε/4".

### Ưu tiên 4: lec04-s02-09, khép lại ý đồ (0 trang)

- **Thêm dòng:** "ε: sai số muốn bảo đảm với mọi $v$; τ: ngưỡng dừng theo Δ; τ = ε/4 là đủ (s02-08)".
- **Câu chốt:** "1300 s ≈ 22 phút mỗi truy vấn: tránh được $8\cdot10^{18}$ byte nhưng quá chậm → mạch 3: tính trước theo chủ đề". lec04-s03-01 đã có hình ba phương án, nên chỉ cần câu này để nối.
- **Trường hợp tốt nhất, cho ví dụ cụ thể:** $v=(\tfrac13,\tfrac29,\tfrac29,\tfrac29)$ là phân phối dừng của bước đi theo liên kết, nên $F_v(v)=v$ và $\Delta_0=0$.
- **Trường hợp trung bình:** nói thẳng là chưa có cận tốt hơn trường hợp xấu nhất. Ghi rõ "20–23" đo với những tập $S$ nào.
- **Lý do của "2n (Bài 03: n)":** thêm một dòng, ví dụ "thêm một phép nhân $(1-\beta)v_i$ ở mỗi trang".

### Ưu tiên 5: các trang còn lại

- **lec04-s02-00.** Dòng dẫn thêm: "… không lưu sẵn cho mỗi người: **tính khi truy vấn**".
- **lec04-s02-01.**
  - Tô ba số hạng của $F_v$ cùng màu với s02-03: (1) xanh, (2) xám, (3) cam.
  - Ghi $r^*_v\approx(0{,}257;\,0{,}281;\,0{,}181;\,0{,}281)$, "đã gặp ở s01-07; tính bằng phép lặp ở s02-05".
  - Thay câu "Trực quan. Người lướt nhảy về S" (trùng s02-03) bằng chú thích "duy nhất: xem trang sau".
- **lec04-s02-03.**
  - Đổi nhãn thành "+1/10 = (1−β)·½".
  - Thêm một dòng so sánh: "PageRank chung: mỗi trang +1/20; theo chủ đề: B, D +1/10, A, C +0".
- **lec04-s02-06 + lec04-s02-07 → gộp thành "Cài đặt và bất biến".** Dùng bảng ba cột: lỗi | phần bất biến bị phá | số minh họa.
  - Quên chia $\lvert S\rvert$ → phá "là phân phối": $v=(0,1,0,1)$ cho tổng bằng 2 ở mọi vòng.
  - Ghi đè $r$ giữa vòng → phá "$r^{t+1}=F_v(r^t)$": cập nhật A trước thì $r_{\mathrm B}=\tfrac45(\tfrac1{15}+\tfrac14)+\tfrac1{10}=\tfrac{53}{150}\ne\tfrac3{10}$.
  - $v$ thiếu trang → phá bước khởi tạo.

  Phần $r^0=v$, $r^{t+1}=F_v(r^t)$ chỉ cần ghi "theo s02-02". Thêm dòng "lưu $v$ thưa: $\lvert S\rvert$ phần tử khác 0".
- **lec04-s02-10.**
  - Thêm hình nhỏ đồ thị bốn trang: A viền đôi, ô cam "+1/5 vào A".
  - Gợi ý: "B, C, D có bằng nhau không? Đáp số: bốn phân số, tổng 1".
  - Lưu ý: lec04-s03-08 công bố $r^*_{\{\mathrm A\}}=(3/7,4/21,4/21,4/21)$, nên nếu giao về nhà thì đáp số lộ ngay ở mạch sau. Nên đổi sang $S=\{\mathrm C\}$ hoặc nói rõ đây là bài làm trên lớp.

---

## Cân đối trang (trần 72 trang, NT-DSFA-16)

Theo `cac-mach-khac.md`, mạch 1–7 có 12 + 11 + 9 + 12 + 8 + 12 + 8 = **72 trang**. Phần giảng đã chạm trần (tôi giả định mạch 8, bài tập trên lớp, không tính vào phần giảng).

| Thay đổi | Số trang |
|---|---|
| Phương án A: thêm trang "$F_v$ co β, $r^*_v$ duy nhất" sau s02-02 | +1 |
| Gộp s02-06 và s02-07 thành "Cài đặt và bất biến" | −1 |
| (Phương án B thay cho hai dòng trên: thêm lượt bấm ở s02-02) | 0 |
| Mọi đề xuất khác: sửa trong trang hiện có, dùng lượt bấm | 0 |
| **Tổng mạch 2** | **11 → 11** |

---

## Chấm điểm

Mục Kể lại như sinh viên vẫn còn chỗ không rút ra được từ mặt trang: chiến lược "tính khi truy vấn" và lời kết (s02-00, s02-09), cơ chế "B = C + 1/10" và các lớp hình ở s02-05, nguồn gốc $r^*_v$ (s02-01), ε và τ (s02-09). Ý 3 cũng chưa làm được đầy đủ (s02-08, s02-09). Vì vậy ba tiêu chí có điều kiện đều dưới 9.

So với vòng trước, chỉ "Trực quan hóa" tăng, nhờ nhãn cạnh ×β. Thang thời gian 1300 s giúp một phần cho ý đồ, nhưng chữ "quá chậm" và câu nối sang mạch 3 không có, nên "Ý đồ của mạch" giữ nguyên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
