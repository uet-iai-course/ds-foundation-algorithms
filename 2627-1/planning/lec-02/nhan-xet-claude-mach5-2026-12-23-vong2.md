# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chia dải véc-tơ", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d163b2b` cộng thay đổi chưa commit; 5 trang (lec02-s05-00, lec02-s05-01, lec02-s05-02, lec02-s05-03, lec02-s05-04).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chia dải véc-tơ" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/5

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 5 trang của phần này, đúng thứ tự trình chiếu (lec02-s05-00, lec02-s05-01, lec02-s05-02, lec02-s05-03, lec02-s05-04), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa mạch 5 «Chia dải véc-tơ» (lec02-s05-00 … lec02-s05-04)

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Một véc-tơ có một nghìn tỷ thành phần chiếm 8 TB. Một máy chỉ có 64 GB (lec02-s05-01), nên không thể giữ cả $v$ như cách làm «trước». Phần này cắt cột của $A$ thành $\beta$ dải và cắt $v$ ở đúng chỗ đó, để mỗi tác vụ chỉ giữ một đoạn $v$; muốn vậy cần $\beta\ge125$. Thứ tự trình bày: chỗ yếu của «trước» (đọc thừa, $v$ quá lớn) → ý tưởng dải → mã giả → chạy tay với $\beta=2$ → chi phí. Ở phần chi phí, lượng đọc $I$ và bộ nhớ giảm, còn $H$ khi có Combine thì tăng.

- **Không rút ra được từ trang chiếu (lec02-s05-00, lec02-s05-01):** «trước» là thuật toán nào và giả thiết nào của nó bị phá vỡ. Trang không ghi «theo hàng, mạch 4» và không nhắc «giả thiết: $v$ vừa bộ nhớ» (lec02-s04-03). Sinh viên phải tự nối. Con số $10^{12}$ cũng không được chỉ về PageRank ở lec02-s01-11.

### 2. Từng phương pháp

**Mốc so sánh («trước», lec02-s05-01).** Khối $A_{11}$ đọc cả bốn ô $v$, nhưng chỉ dùng $v_1, v_2$; hai ô $v_3, v_4$ gạch xám, ghi «đọc thừa». Phần này kể lại được.

**CHIA-DẢI (lec02-s05-02)**
- Ý tưởng: gom các cột liền nhau thành $\beta$ dải cùng bề rộng, và cắt $v$ ở cùng chỗ.
- Các bước, kể bằng lời:
  1. Với mỗi số thứ tự dải, lấy mọi bản ghi có cột rơi vào dải đó.
  2. Lấy các thành phần $v$ có cùng số dải.
  3. Trả về từng cặp (phần ma trận, đoạn $v$).
- Vì sao giải được vấn đề: bản ghi ở cột $j$ chỉ nhân với $v_j$, và $v_j$ được xếp vào cùng dải với cột $j$ (cả hai dùng chung một công thức số dải).

**NHÂN-THEO-DẢI (lec02-s05-02)**
- Ý tưởng: vẫn là nhân theo hàng, nhưng mỗi tác vụ Map nằm trọn trong một dải và chỉ đọc đoạn $v$ của dải đó.
- Các bước, kể bằng lời:
  1. Chia dải.
  2. Ở mọi dải *cùng lúc*, chia bản ghi của dải cho $m_\delta$ tác vụ.
  3. Mỗi tác vụ nhân từng bản ghi với $v_j$ lấy từ đoạn của dải, rồi Combine theo hàng.
  4. Gửi các cặp theo khóa hàng.
  5. Reduce cộng.
  6. Hàng nào vắng thì điền 0.
- Vì sao đúng: các cặp phát ra giống như khi nhân theo hàng (dòng cuối trang).
- Khác nhân theo hàng: tác vụ không vắt qua hai dải; mỗi tác vụ đọc $N/\beta$ số thay vì $N$; một hàng nhận cặp từ nhiều dải (lec02-s05-03 ghi «từ hai dải»).
- Bản sửa đã ghi rõ «song song với mọi δ», nên câu hỏi «các dải chạy lần lượt hay cùng lúc» của lần trước không còn.
- **Không rút ra được từ trang chiếu (lec02-s05-02, lec02-s05-04):** bước CHIA-DẢI tự nó cũng phải đọc cả $A$ và $v$, vậy vì sao $I$ không tính bước này. Giả thiết «$A$, $v$ đã lưu sẵn theo dải» vẫn chưa được viết ra.
- **Không rút ra được từ trang chiếu (lec02-s05-02):** chọn $m_\delta$ thế nào. Ví dụ ngầm dùng $m_1=m_2=2$ nhưng không ghi ra.
- **Không rút ra được từ trang chiếu (lec02-s05-02):** chỉ số $p$ đánh lại từ 1 trong mỗi dải, nên «mọi $Z_p$» ở dòng 5 bị trùng tên giữa các dải.

### 3. Các công thức

**$10^{12}\cdot8\,\mathrm B=8\,\mathrm{TB}$; $8\,\mathrm{TB}/\beta\le64\,\mathrm{GB}\iff\beta\ge125$ (lec02-s05-01)**
- Số thành phần nhân với cỡ một số cho ra cỡ $v$. Chia cho $\beta$ cho ra cỡ một đoạn; đoạn đó phải vừa một máy. Nhãn «một máy 64 GB» nay đã rõ. Kể lại được.
- **Không rút ra được từ trang chiếu (lec02-s05-01, lec02-s05-04):** nên chọn $\beta$ nào trong các giá trị $\ge125$, và vì sao chọn số nhỏ nhất. Câu tự kiểm tra ở lec02-s08-05 ($\beta=10$) đòi đúng suy luận này.

**$\lceil j\beta/N\rceil=\delta$ (lec02-s05-02)**
- Dùng được, nhờ phép thử $\lceil3\cdot2/4\rceil=2$ dưới cột 3 ở lec02-s05-03.
- Nhưng dạng viết không cho thấy ý «$j$ chia cho bề rộng dải $N/\beta$, làm tròn lên».

**$\sum_\delta m_\delta=m$ (lec02-s05-02)**
- Tổng số tác vụ của các dải bằng $m$. Kể lại được.

**$I=n+m\cdot N/\beta$ (lec02-s05-04)**
- Ba nhãn (1) bản ghi, (2) tác vụ, (3) đoạn $v$: mọi bản ghi đọc một lần, và mỗi tác vụ đọc thêm một đoạn $v$. Kể lại được.
- Trang vẫn không đặt công thức này cạnh $n+mN$ (lec02-s04-06), để thấy chỉ số hạng thứ hai bị chia cho $\beta$.

**$I=16+4\cdot2=24$ (lec02-s05-03)**
- 16 bản ghi, cộng 4 tác vụ, mỗi tác vụ đọc 2 số $v$. Kể lại được.

**Bảng (lec02-s05-04)**
- Cột «Bộ nhớ» $=N/\beta$: kể lại được.
- Cột «$H$, Combine» (4, 8, 16): nhờ câu «Trực quan» đã sửa, sinh viên *có thể* đoán $H\ge\beta\cdot4$ hàng. Nhưng trang không nói các số 4, 8, 16 chính là $4\beta$.
- **Không rút ra được từ trang chiếu (lec02-s05-04):** các cách chia «hàng / khối 2×2 / cột» trông thế nào, và vì sao mỗi $\beta$ đi với đúng một cách chia. Với $\beta=1$ vẫn có thể chia theo khối.
- Hai cột hằng (32 và 16) không chở thông tin gì.

**$C=2n+mN/\beta=40$ (lec02-s05-04)**
- Phần tính kể lại được.
- **Không rút ra được từ trang chiếu (lec02-s05-04):** đề của Bài tập 02.3.

---

## Đề xuất lần trước đã được thực hiện đến đâu

| Trang | Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|---|
| s05-00 | Câu dẫn nối với giả thiết của s04-03 và PageRank ở s01-11 | **Chưa** | Câu dẫn giữ nguyên. |
| s05-01 | Ba lượt bấm (trước → sau → 8 TB) | **Chưa** | `mach.md` không có ⟨bấm⟩ nào; cả trang hiện cùng lúc. |
| s05-01 | Chuyển nhãn «giữ 2 số» khỏi đường cắt | **Chưa** | Trên ảnh, nhãn vẫn nằm đè lên đường cắt. |
| s05-01 | Ghi rõ 64 GB là của ai | **Đã, tốt** | «một máy 64 GB» khớp với «mỗi tác vụ một máy» ở s01-02. |
| s05-01 | Ghi «mỗi đoạn 64 GB» trên thanh 125 ô | Chưa | |
| s05-02 | Ghi «song song» cho các dải | **Đã, phần lớn** | Dòng 2 và dòng 4 có «song song». Dòng 6 (Reduce) vẫn chỉ ghi «nối CHẠY-REDUCE(G_z, …)», $z$ không được lượng hóa. |
| s05-02 | Viết $\lceil j/(N/\beta)\rceil$ kèm chú thích bề rộng dải | Chưa | |
| s05-02 | Hàm MAP-TÍCH-DẢI, hoặc chỉ về «Lưu ý» ở s04-03 | Chưa | Vẫn chỉ có chú thích «đọc $v^{(\delta)}$ thay $v$». |
| s05-02 | Thêm Đầu ra và giả thiết lưu trữ theo dải | Chưa | |
| s05-02 | «Đúng vì…» chỉ về bất biến ở s04-05 | Chưa | |
| s05-03 | Ghi $v^{(1)}=(1,2)$, $v^{(2)}=(3,4)$ và hàng chỉ số cột | Chưa | Ô trên ma trận vẫn chỉ ghi «1, 2» và «3, 4», dễ bị đọc thành chỉ số cột vì $v_j=j$. |
| s05-03 | Tô màu tác vụ theo dải, thêm ngoặc «dải 1 / dải 2», tô màu $L_4$ | Chưa | Bốn hộp tác vụ cùng một màu nền. Chỉ thứ tự $A_{11}, A_{21}, A_{12}, A_{22}$ gợi ra việc nhóm theo dải. |
| s05-03 | Dòng so sánh 16 số ↔ 8 số; nhãn «cặp, $y$ như s04-04» | Chưa | Vẫn là nhãn «đọc đoạn». |
| s05-04 | Bỏ hai cột hằng, thêm lưới thu nhỏ cho từng cách chia | Chưa | |
| s05-04 | Sửa câu «Trực quan» cho chính xác | **Đã, tốt** | «Hàng có bản ghi ở cả $\beta$ dải» nay đúng cả với hàng thưa. Còn thiếu vế «dù có Combine» và dòng kết luận chọn $\beta$. |
| s05-04 | Thời gian ($n$ phép nhân); nhãn tốt nhất / xấu nhất | Chưa | |
| s05-04 | Đề Bài tập 02.3; lời giải sau một lượt bấm | Chưa | |

**Tổng kết:** đã làm 2 đề xuất trọn vẹn và 1 đề xuất phần lớn, trên khoảng 17 đề xuất. Cả ba chỗ đã sửa đều chính xác và đúng chỗ (nhãn bộ nhớ, «song song», câu Trực quan). Những chỗ có tác động lớn nhất tới việc sinh viên tự kể lại thì vẫn chưa sửa: nối với giả thiết của mạch 4, giả thiết lưu trữ theo dải, cách chọn $\beta$, đề bài tập, và màu theo dải ở hình chạy tay.

---

## Đối chiếu trình tự NT-DSFA-14

Chia dải là cải tiến của nhân theo hàng, nên đi vòng rút gọn: ý tưởng → mã giả → độ phức tạp, rồi bài tập cuối mạch.

| Bước | Trang | Nhận xét |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (s01-09, s01-11) | Đúng: ứng dụng không lặp lại. Chỉ thiếu một chỉ dẫn ngắn «$N\approx10^{12}$: PageRank, s01-11» ở s05-00. |
| Ý tưởng | s05-01 | Đúng vị trí. **Lệch:** không hiện dần theo lượt bấm. |
| Mã giả, hàm con có tên | s05-02 | CHIA-DẢI có tên và được gọi lại; các hàm của mạch 2–3 được dùng lại. **Lệch:** thiếu Đầu ra; MAP-TÍCH đổi hành vi chỉ bằng một chú thích; dòng 6 chưa ghi song song; chỉ số $p$ trùng giữa các dải. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s05-03 | Đạt: bốn lớp hình, lời giải ở lượt bấm 5. |
| Cài đặt (điểm cần lưu ý) | không có | Vòng rút gọn cho phép bỏ. Riêng giả thiết «$A$, $v$ lưu sẵn theo dải» là điều kiện để công thức $I$ đúng, nên phải có mặt, ít nhất ở dòng Giả thiết. |
| Tính đúng | s05-02, dòng cuối | Đứng trước ví dụ, tức đánh giá nằm trước chạy tay. Chấp nhận được với vòng rút gọn, nhưng cần chỉ rõ là dựa trên bất biến ở s04-05. |
| Độ phức tạp | s05-04 | **Lệch:** thiếu thời gian; không gắn nhãn tốt nhất / xấu nhất (s04-06 có gắn); không rút ra cách chọn $\beta$. |
| Bài tập cuối mạch | s05-04 | **Lệch:** nằm chung trang chi phí, không có đề, lời giải hiện cùng lúc. |

**Trần 72 trang:** mạch 1–8 có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = 72 trang, tức đã chạm trần. Mọi đề xuất dưới đây giữ nguyên 5 trang.

---

## Còn cần sửa, theo thứ tự ưu tiên

### lec02-s05-00

Đổi câu dẫn, không thêm dòng:

> «Theo hàng giả thiết $v$ vừa bộ nhớ (s04-03); PageRank có $N\approx10^{12}$ (s01-11): $v$ cần 8 TB, một máy 64 GB. Chia dải để mỗi tác vụ chỉ giữ một đoạn.»

Câu này gỡ cả hai chỗ «không rút ra được» ở ý 1.

### lec02-s05-01

1. **Ba lượt bấm.** Lượt 1 là «trước», kèm dòng «theo hàng: mỗi tác vụ đọc cả $v$». Lượt 2 là «sau», kèm câu «Bản ghi cột $j$ chỉ nhân với $v_j$». Lượt 3 là thanh 8 TB kèm ba dòng công thức. Như vậy hai động cơ (đọc thừa, vượt bộ nhớ) đến lần lượt, không lẫn vào nhau.
2. **Đổi nhãn «trước» thành «trước: theo hàng (mạch 4)».**
3. **Vẽ lại chính khối $A_{11}$ ở panel «sau».** Khung đậm nằm trong dải 1, một mũi tên duy nhất tới ô $(v_1,v_2)$. Đặt nhãn «đọc 2 số thay 4» ngay dưới ô $(v_1,v_2)$, cùng màu lam của dải, rồi bỏ nhãn «giữ 2 số» đang đè lên đường cắt. Sinh viên sẽ thấy *cùng một tác vụ* trước và sau khi cắt, và hiểu thêm rằng một dải vẫn có thể gồm nhiều tác vụ. Đây chính là điều s05-03 cần (dải 1 gồm $A_{11}$, $A_{21}$).
4. **Thanh 125 đoạn:** ghi «mỗi đoạn 64 GB» trên ô tách ra. Thêm một dòng dưới công thức: «chọn $\beta$ nhỏ nhất vừa một máy: $\beta=125$ (vì sao: s05-04)».

### lec02-s05-02

1. **Giả thiết:** «mỗi tác vụ Map giữ được $N/\beta$ số; $A$, $v$ lưu sẵn theo dải, nên CHIA-DẢI không đọc thêm». Thêm dòng «Đầu ra: $y=Av$».
2. **CHIA-DẢI:** gộp dòng 2–3 thành «$X^{(\delta)}$, $v^{(\delta)}$ ← bản ghi, thành phần có $\lceil j/(N/\beta)\rceil=\delta$ ▷ bề rộng dải $N/\beta$». Dòng tiết kiệm được dùng cho Đầu ra.
3. **NHÂN-THEO-DẢI:**
   - Đổi $X_p$, $Z_p$ thành $X_{\delta,p}$, $Z_{\delta,p}$, và dòng 5 ghi «mọi $Z_{\delta,p}$».
   - Dòng 6 ghi «song song với $z$: $Y_z$ ← CHẠY-REDUCE(…); $Y$ ← nối».
   - Thay chú thích ở dòng 4 bằng «▷ MAP-TÍCH với bảng $j\mapsto v_j$ chỉ chứa $v^{(\delta)}$, như Lưu ý s04-03».
4. **Dòng tính đúng:** «Bản ghi cột $j$ và $v_j$ cùng dải $\lceil j/(N/\beta)\rceil$, nên cặp phát ra như theo hàng, và bất biến s04-05 giữ nguyên.»

### lec02-s05-03

1. **Nhãn trên ma trận:** đổi thành «$v^{(1)}=(1,2)$ | $v^{(2)}=(3,4)$». Thêm một hàng nhỏ «cột 1 2 | 3 4» phía trên.
2. **Màu theo dải:**
   - Nền hộp $A_{11}$, $A_{21}$ và các cặp của chúng màu lam; $A_{12}$, $A_{22}$ màu lục, khớp với s05-01.
   - Thêm ngoặc «dải 1», «dải 2» ở cột chia đầu vào.
   - Trong $L_4=[\,3,\ 8\,]$, số 3 màu lam và số 8 màu lục, để nhãn «từ hai dải» được thấy bằng màu.
3. **Nối hình với câu hỏi về $I$:**
   - Thay nhãn «đọc đoạn» bằng nhãn trên mỗi hộp: «4 bản ghi + 2 số $v$ = 6». Dưới cột ghi «$4\times6=24$; theo hàng: $4\times(4+4)=32$».
   - Khi đó câu hỏi (A) 32, (B) 24 được trả lời ngay trên hình, và số hạng $m\cdot N/\beta$ có chỗ đứng cụ thể.
4. **Nhãn nhỏ ở cột Map:** «cặp và $y$ như s04-04: chia dải chỉ đổi lượng đọc».

### lec02-s05-04

1. **Bảng:**
   - Bỏ hai cột hằng «$I$ theo hàng» và «$H$». Thay bằng một ghi chú: «theo hàng: $I=32$ mọi cách chia; không Combine: $H=n=16$».
   - Thêm cột «cách chia» gồm ba lưới 4×4 thu nhỏ, có vạch dải đậm, bốn phần tô theo màu dải:
     - $\beta=1$: chia theo hàng, không có vạch;
     - $\beta=2$: chia khối 2×2, một vạch;
     - $\beta=4$: chia theo cột, ba vạch.
   - Đổi tiêu đề cột đầu thành «$\beta$; cách chia ít $H$ nhất».
2. **Câu Trực quan:** nối với cột $H$: «Hàng có bản ghi ở cả $\beta$ dải gửi $\ge\beta$ cặp dù có Combine (Combine không gộp qua tác vụ, s03-05): 4 hàng × $\beta$ = 4, 8, 16». Thêm dòng kết luận: «$\beta$ tăng: $I$ và bộ nhớ giảm, $H$ tăng ⇒ chọn $\beta$ nhỏ nhất vừa bộ nhớ».
3. **Thời gian và trường hợp:** thêm «$n$ phép nhân, như theo hàng». Gắn nhãn «$H$ nhỏ nhất» cho $\beta=1$ và «$I$, bộ nhớ nhỏ nhất; $H$ lớn nhất» cho $\beta=4$.
4. **Bài tập:**
   - Ghi đề: «Bài tập 02.3: không Combine, tính $C$ theo $n,m,N,\beta$; thử với ví dụ».
   - Đưa lời giải ra sau một lượt bấm, thu về một dòng: $C=2n+mN/\beta=32+8=40$.
   - Phần chữ bỏ ra từ bảng đủ chỗ cho dòng đề.

---

## Chấm điểm

Lần này nhích lên ở hai tiêu chí, nhờ «song song» và câu Trực quan đã chính xác. Các tiêu chí khác giữ nguyên vì những chỗ «không rút ra được» quan trọng nhất vẫn còn. Ý 1 và ý 2 của mục Kể lại chưa làm được đầy đủ chỉ từ mặt trang, nên «Ý đồ của mạch» và «Hiểu trực quan thuật toán» dưới 9. Ý 3 cũng chưa đầy đủ (chọn $\beta$, cột $H$, đề bài tập), nên «Liên kết ví dụ–toán» dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8 |
