# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chia dải véc-tơ", Bài 02 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d2561ad` cộng thay đổi chưa commit; 5 trang (lec02-s05-00, lec02-s05-01, lec02-s05-02, lec02-s05-03, lec02-s05-04).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-23-vong3.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Lần sửa này chỉ đổi ba chỗ:
- lec02-s05-01: đầu câu bên phải thêm «PageRank: $v$ vượt bộ nhớ».
- lec02-s05-02: chú thích dưới CHIA-DẢI nay là «▷ không là tác vụ: không tính vào I».
- lec02-s05-04: câu Trực quan nay kết bằng «chọn $\beta$ nhỏ nhất vừa bộ nhớ», nhưng mất vế «ở ví dụ $H=4\beta$» mà bản trước đã có.

Phần còn lại của 5 trang giữ nguyên so với lần nhận xét trước.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Mạch 4 nói nhân theo hàng có giả thiết $v$ vừa bộ nhớ. Ở PageRank, $v$ có $10^{12}$ số, tức 8 TB, trong khi một máy chỉ có 64 GB, nên mỗi tác vụ không giữ được cả $v$. Ngay cả khi giữ được thì vẫn có đọc thừa: khối $A_{11}$ chỉ dùng $v_1, v_2$ (lec02-s05-01).

Phần này cắt cột của $A$ thành $\beta$ dải và cắt $v$ ở đúng chỗ đó. Mỗi tác vụ chỉ cần một đoạn $v$; với PageRank cần $\beta\ge125$. Phần đi từ ý tưởng, qua mã giả và chạy tay với $\beta=2$, tới chi phí. Ở chi phí, lượng đọc $I$ và bộ nhớ giảm, còn $H$ tăng.

- **Đã tốt hơn:** chữ «PageRank» ở lec02-s05-01 cho biết $10^{12}$ từ đâu ra. Đặt cạnh panel «theo hàng: cả v», sinh viên tự suy ra được rằng nhân theo hàng không chạy được.
- **Không rút ra được từ trang chiếu (lec02-s05-00):** phụ đề vẫn chỉ là chuỗi từ khóa, không nêu vấn đề. Sinh viên chỉ biết vấn đề khi sang trang sau.
- **Không rút ra được từ trang chiếu (lec02-s05-01):** hai động cơ hiện cùng lúc, không có lượt bấm nào. Hai động cơ đó là «đọc thừa» (ở ví dụ nhỏ) và «không vừa bộ nhớ» (ở PageRank). Chúng bị trộn thành một ý. Trang cũng không nói động cơ nào là chính: cái nào khiến thuật toán *không chạy được*, cái nào chỉ làm nó *chạy tốn hơn*.

### 2. Từng phương pháp

**Mốc so sánh: theo hàng (lec02-s05-01).** Kể lại được. Một tác vụ có bốn mũi tên tới bốn ô $v$; hai ô gạch chéo, nhãn «đọc thừa».

**CHIA-DẢI (lec02-s05-02)**
- Ý tưởng: gom các cột liền nhau thành $\beta$ dải, mỗi dải rộng $N/\beta$ cột, rồi cắt $v$ ở cùng chỗ.
- Các bước:
  1. Với từng số thứ tự dải, lấy các bản ghi có cột thuộc dải đó.
  2. Lấy các thành phần $v$ cùng dải.
  3. Trả về các cặp (phần ma trận, đoạn $v$).
- Vì sao giải được vấn đề: cột $j$ và $v_j$ được xếp dải bằng cùng một quy tắc, nên luôn rơi vào cùng một dải.
- **Không rút ra được từ trang chiếu (lec02-s05-02):** chú thích mới «không là tác vụ: không tính vào I» đã hết hai nghĩa, nhưng vẫn chỉ nêu *quy ước*. Bước này phải duyệt cả $A$ lẫn 8 TB $v$, vậy ai trả chi phí đó? Trang không nói dữ liệu đã được lưu sẵn theo dải. Sinh viên giỏi sẽ thấy $I=24$ là «gian lận».

**NHÂN-THEO-DẢI (lec02-s05-02)**
- Ý tưởng: vẫn là nhân theo hàng, nhưng mỗi tác vụ Map nằm trọn trong một dải và chỉ đọc đoạn $v$ của dải đó.
- Các bước:
  1. Chia dải.
  2. Trong mọi dải cùng lúc, chia bản ghi của dải cho $m_\delta$ tác vụ.
  3. Mỗi tác vụ nhân bản ghi với $v_j$ trong đoạn của dải, rồi Combine theo hàng.
  4. Gửi các cặp theo khóa hàng; Reduce cộng.
  5. Điền 0 cho hàng vắng.
- Vì sao đúng: các cặp phát ra giống như khi nhân theo hàng.
- Khác nhân theo hàng ở hai chỗ:
  - mỗi tác vụ đọc $N/\beta$ số thay vì $N$;
  - một hàng nhận cặp từ nhiều dải. Hình lec02-s05-03 cho thấy điều này qua $(4,3)$, $(4,8)$, $L_4$ viền đậm và nhãn «từ hai dải».
- **Không rút ra được từ trang chiếu (lec02-s05-02):**
  - MAP-TÍCH «đọc $v^{(\delta)}$ thay $v$» chỉ nhờ một chú thích. Sinh viên không biết MAP-TÍCH lấy $\delta$ từ đâu.
  - $X_p$, $Z_p$ được đánh số lại trong mỗi dải, nên «mọi $Z_p$» ở dòng 5 trùng tên giữa các dải.
  - $z$ ở dòng 6 không được lượng hóa.
  - Mã giả không có dòng Đầu ra.
  - Không có chỉ dẫn chọn $m_\delta$.

### 3. Các công thức

**$10^{12}\cdot8\,\mathrm B=8\,\mathrm{TB}$; $8\,\mathrm{TB}/\beta\le64\,\mathrm{GB}\iff\beta\ge125$ (lec02-s05-01)**
- Kể lại được: số thành phần nhân cỡ một số cho cỡ của $v$. Chia cho $\beta$ được cỡ một đoạn, và đoạn đó phải vừa một máy (hình: một ô tách ra, đi vào hộp «một máy 64 GB»).
- Chỗ lệch đơn vị: hình nói «một máy», còn Giả thiết ở s05-02 nói «mỗi *tác vụ* Map giữ được $N/\beta$ số».

**$\lceil j\beta/N\rceil=\delta$ (lec02-s05-02)**
- Kể lại được, nhờ chú thích «dải rộng $N/\beta$ cột» và phép thử $\lceil3\cdot2/4\rceil=2$ dưới cột 3 ở s05-03.

**$I=16+4\cdot2=24$ (lec02-s05-03)**
- Kể lại được: mỗi hộp tác vụ ghi «4 bản ghi» và một đoạn hai số.
- Hai chỗ còn vướng:
  - Ô đầu ma trận và các hộp tác vụ ghi «1, 2», «3, 4». Vì ví dụ có $v_j=j$, sinh viên không biết đó là chỉ số cột hay giá trị $v$.
  - Hình không đặt 24 cạnh 32 của nhân theo hàng.

**$I=n+m\cdot N/\beta$ (lec02-s05-04)**
- Kể lại được: mỗi bản ghi được đọc một lần (1), mỗi tác vụ (2) đọc thêm một đoạn $v$ (3).
- Trang không đặt công thức cạnh $n+mN$ (s04-06), để thấy chỉ số hạng thứ hai bị chia cho $\beta$.

**Bảng $\beta$ / $I$ / $H$ / Bộ nhớ (lec02-s05-04)**
- Cột $I$ và cột Bộ nhớ kể lại được.
- **Không rút ra được từ trang chiếu (lec02-s05-04):**
  - *Vì sao $H=4,8,16$.* Câu «ở ví dụ $H=4\beta$» của bản trước đã bị bỏ. Câu Trực quan còn lại («Hàng ở cả $\beta$ dải gửi $\ge\beta$ cặp») không nói Combine *không* gộp được các cặp đó vì chúng ở khác tác vụ (s03-05). Nó cũng không nói ví dụ lưu cả số 0, nên hàng nào cũng có bản ghi ở mọi dải.
  - *Vì sao mỗi $\beta$ đi với đúng một cách chia «hàng / khối 2×2 / cột».* Với $\beta=1$, s04-06 dùng cách chia khối và có $H=8$, không phải 4. Ở đây bảng ngầm chọn cách cắt mỗi dải theo hàng.
  - *Kết luận «chọn $\beta$ nhỏ nhất vừa bộ nhớ» chưa có lý do trên trang.* Sinh viên đã học $C=I+H$ ở s04-06. Nếu tự cộng theo bảng, họ được $C=36,\ 32,\ 36$, nhỏ nhất ở $\beta=2$ chứ không ở $\beta=1$. Ví dụ không cho giới hạn bộ nhớ nào, nên sinh viên không biết $\beta=1$ bị loại vì đâu. Kết luận và bảng đang nói hai điều khác nhau.

**$C=2n+mN/\beta=40$ (lec02-s05-04)**
- Phép tính kể lại được.
- **Không rút ra được từ trang chiếu (lec02-s05-04):**
  - đề của Bài tập 02.3: trang chỉ có «(không Combine). Lời giải:»;
  - lý do $H=n$: không có Combine thì mỗi bản ghi phát một cặp;
  - ý nghĩa của 40 so với 32 khi có Combine, và so với 40 của nhân theo hàng có Combine.

---

## Đề xuất lần trước đã được thực hiện đến đâu

| Trang | Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|---|
| s05-00 | Phụ đề nêu vấn đề, nối s04-03 và PageRank | **Một phần, đặt ở trang khác** | «PageRank» nay nằm ở s05-01, đủ để biết $10^{12}$ từ đâu. Phụ đề s05-00 vẫn là chuỗi từ khóa. |
| s05-01 | Ba lượt bấm | **Chưa** | Trang không có ⟨bấm⟩ nào. |
| s05-01 | Bỏ nhãn «giữ 2 số» khỏi đường cắt; vẽ lại $A_{11}$ trong dải 1 | **Chưa** | Nhãn vẫn đè lên vạch đậm. |
| s05-01 | «1 đoạn = 64 GB»; dòng chọn $\beta$ | **Chưa** | |
| s05-02 | Giả thiết lưu sẵn theo dải; dòng Đầu ra | **Một phần** | Chú thích mới hết hai nghĩa, nhưng vẫn là quy ước, chưa có lý do. Vẫn thiếu Đầu ra. |
| s05-02 | $\lceil j/(N/\beta)\rceil$ | **Một phần** | Không đổi so với lần trước. |
| s05-02 | $X_{\delta,p}$, $Z_{\delta,p}$; lượng hóa $z$ | **Chưa** | |
| s05-02 | MAP-TÍCH tra bảng $j\mapsto v_j$ của dải | **Chưa** | |
| s05-02 | Câu tính đúng trỏ về bất biến s04-05 | **Chưa** | |
| s05-03 | $v^{(1)}=(1,2)$, $v^{(2)}=(3,4)$; hàng chỉ số cột | **Chưa** | |
| s05-03 | Màu dải đậm; ngoặc dải; $L_4$ hai màu | **Một phần** | Không đổi: màu lam và lục vẫn quá nhạt để thấy trên máy chiếu. |
| s05-03 | «$4\times6=24$; theo hàng 32»; «y như s04-04» | **Chưa** | |
| s05-03 | Thu hộp Câu hỏi | **Chưa** | |
| s05-04 | Kết luận chọn $\beta$ | **Một phần** | Đã có «chọn $\beta$ nhỏ nhất vừa bộ nhớ», nhưng chưa có lý do và ngược với $C$ tính từ bảng (xem trên). |
| s05-04 | Nối câu Trực quan với cột $H$ | **Lùi lại** | Mất «ở ví dụ $H=4\beta$»; vẫn thiếu «dù có Combine» và «có bản ghi». |
| s05-04 | Lưới thu nhỏ cho từng cách chia; nhãn tốt nhất / xấu nhất; thời gian $n$ phép nhân | **Chưa** | |
| s05-04 | Đề Bài tập 02.3; lời giải sau lượt bấm | **Chưa** | |

**Tổng kết:**
- Không đề xuất nào được làm trọn trong lần này. Có ba đề xuất làm một phần: PageRank, chú thích về $I$, kết luận chọn $\beta$.
- Có một chỗ lùi: mất $H=4\beta$.
- Các đề xuất về hình và lượt bấm, vốn quyết định độ trực quan, đều chưa động tới. Đó là ba lượt bấm ở s05-01, màu dải và nhãn $v^{(\delta)}$ ở s05-03, lưới thu nhỏ ở s05-04.

---

## Đối chiếu trình tự NT-DSFA-14

Chia dải là cải tiến của nhân theo hàng, nên đi vòng rút gọn: ý tưởng → mã giả kèm chạy tay → độ phức tạp → bài tập cuối mạch.

| Bước | Trang | Nhận xét |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (s01-09, s01-11) | Đúng quy tắc nêu ứng dụng một lần. Nhắc PageRank ở s05-01 là trỏ về, không nêu lại: chấp nhận được. |
| Tính chất dùng được | s05-01 | «Bản ghi cột $j$ chỉ nhân với $v_j$»: đúng chỗ, ngay trước ý tưởng. |
| Ý tưởng | s05-01 | **Lệch:** không hiện dần; vấn đề (8 TB) và ý tưởng (cắt dải) hiện cùng lúc. Theo trình tự, vấn đề phải đến trước. |
| Mã giả, hàm con có tên, gọi lại | s05-02 | CHIA-DẢI có tên và được gọi lại; dùng lại các hàm của mạch 2–4. **Lệch:** thiếu Đầu ra; MAP-TÍCH đổi hành vi chỉ bằng chú thích; chỉ số $p$ trùng giữa các dải; $z$ không lượng hóa. |
| Tính đúng | s05-02, dòng cuối | Một câu, đặt trước ví dụ: được với vòng rút gọn. Nên trỏ về bất biến s04-05. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s05-03 | **Đạt:** bốn lớp hình, nhãn «dòng 1», «dòng 2–3»… khớp mã giả, lời giải ở lượt bấm 5. **Lệch nhỏ:** lớp Map và lớp Reduce trùng hệt s04-04 mà không nói ra, nên sinh viên không biết phải nhìn vào đâu. |
| Cài đặt | không có | Vòng rút gọn cho phép bỏ. Riêng «lưu sẵn theo dải» là điều kiện để công thức $I$ đúng, nên phải có, ít nhất ở dòng Giả thiết. |
| Độ phức tạp | s05-04 | Có $I$, $H$, bộ nhớ. **Lệch:** thiếu thời gian ($n$ phép nhân); thiếu nhãn tốt nhất / xấu nhất (s04-06 có); thiếu $C$, nên kết luận chọn $\beta$ treo. |
| Bài tập cuối mạch | s05-04 | **Lệch:** chung trang với chi phí, không có đề, lời giải hiện ngay. Mạch 4 dành một trang cho bài tập (s04-07). |

**Trần 72 trang:** mạch 1–8 đang dùng đủ 72 trang. Mọi đề xuất dưới đây giữ nguyên 5 trang; chỉ đổi nội dung trên trang và thêm lượt bấm.

---

## Còn cần sửa, theo thứ tự ưu tiên

### 1. lec02-s05-04: cho bảng tự nói ra cách chọn $\beta$, và khôi phục cầu nối $H$

Đây là chỗ hiện mâu thuẫn rõ nhất trên trang.

1. **Thêm cột $C=I+H$** với các giá trị 36, 32, 36, và cột «vừa 2 số?» với các giá trị ✗, ✓, ✓.
   - Ghi trên bảng: «ví dụ: mỗi tác vụ giữ 2 số của $v$».
   - Khi đó $\beta=1$ bị loại vì không vừa bộ nhớ. $\beta=2$ là $\beta$ nhỏ nhất vừa bộ nhớ, và cũng có $C$ nhỏ nhất. $\beta=4$ vừa bộ nhớ nhưng tốn $H$.
   - Kết luận «chọn $\beta$ nhỏ nhất vừa bộ nhớ» khi đó được bảng chứng minh, và khớp câu hỏi tự kiểm tra ở s08-04.
2. **Câu Trực quan** viết lại:
   > «Hàng có bản ghi ở cả $\beta$ dải gửi $\ge\beta$ cặp, dù có Combine (Combine không gộp qua tác vụ, s03-05); ở ví dụ $H=4\beta$. $\beta$ tăng: $I$, bộ nhớ giảm, $H$ tăng.»
3. **Cột đầu bảng:** thay chữ «hàng / khối / cột» bằng lưới 4×4 thu nhỏ.
   - Vạch dải vẽ đậm, các tác vụ tô theo màu dải.
   - $\beta=1$: bốn băng ngang. $\beta=2$: một vạch dọc, mỗi dải cắt đôi theo hàng. $\beta=4$: ba vạch dọc.
   - Gắn nhãn «tốt nhất $H$» và «tốt nhất $I$, bộ nhớ», như s04-06.
4. **Thêm một dòng ngắn:** «Thời gian: $n$ phép nhân, như theo hàng». Ghi nhỏ cạnh công thức: «theo hàng: $n+mN$».
5. **Bài tập 02.3:**
   - Ghi đề: «Không Combine: $C$ theo $n,m,N,\beta$? Thử với ví dụ.»
   - Lời giải hiện sau một lượt bấm, viết trên một dòng: $C=(n+mN/\beta)+n=2n+mN/\beta=40$ (không Combine: mỗi bản ghi một cặp, $H=n$).
   - Thêm nhận xét: «so với 32 khi có Combine».

### 2. lec02-s05-01: tách vấn đề khỏi ý tưởng bằng lượt bấm

1. **Ba lượt bấm:**
   - Lượt 0: panel «theo hàng: cả v» kèm dòng «PageRank: $v$ = 8 TB, một máy 64 GB → không chạy được». Thanh 8 TB và ba dòng công thức $\beta$ chưa hiện.
   - Lượt 1: panel «chia dải» kèm hai câu bên phải.
   - Lượt 2: thanh 125 đoạn và ba dòng công thức $\beta\ge125$.
2. **Ở panel «chia dải»:**
   - Vẽ lại khung $A_{11}$ đậm trong dải 1, với *một* mũi tên tới $(v_1,v_2)$ và nhãn «đọc 2 số thay 4».
   - Bỏ nhãn «giữ 2 số» đang đè lên đường cắt.
3. **Hộp «một máy 64 GB»:** đổi thành «một tác vụ ≤ 64 GB» cho khớp Giả thiết ở s05-02. Ghi dưới ô tách ra «1 đoạn = 8 TB/125».
4. **Phụ đề lec02-s05-00:** thay chuỗi từ khóa bằng một câu:
   > «Theo hàng cần $v$ vừa bộ nhớ; PageRank: $v$ = 8 TB.»

### 3. lec02-s05-03: phân biệt giá trị $v$ với chỉ số cột, và cho thấy màu dải

1. **Đầu ma trận:**
   - Thêm hàng «cột 1 2 | 3 4».
   - Ô trên đổi thành «$v^{(1)}=(1,2)$ | $v^{(2)}=(3,4)$».
   - Trong các hộp tác vụ cũng ghi «$v^{(1)}$», «$v^{(2)}$».
2. **Màu dải đủ đậm để thấy trên máy chiếu:**
   - Dải 1 (lam): $A_{11}$, $A_{21}$ và các cặp của chúng. Dải 2 (lục): $A_{12}$, $A_{22}$ và các cặp của chúng.
   - Thêm ngoặc dọc «dải 1», «dải 2».
   - Trong $L_4=[3,8]$, số 3 màu lam, số 8 màu lục.
3. **Thay nhãn «đọc đoạn»** bằng «mỗi tác vụ 4 + 2 = 6 số; $4\times6=24$ (theo hàng: $4\times8=32$)».
4. **Dưới cột Map:** «8 cặp, $y$ như s04-04: chia dải chỉ đổi lượng đọc». Câu này nói thẳng rằng lớp Map và lớp Reduce trùng s04-04, nên sinh viên tập trung vào lớp 1–2.
5. **Bố cục:** thu hộp Câu hỏi về một dòng để hình chạy tay rộng hơn.

### 4. lec02-s05-02: lý do $I$ bỏ qua CHIA-DẢI, và chỉ số

1. **Dòng Giả thiết:**
   > «$A$, $v$ lưu sẵn theo dải (mỗi đoạn một tệp); CHIA-DẢI chỉ chọn tệp, nên không tính vào $I$. Mỗi tác vụ giữ được $N/\beta$ số.»

   Thêm dòng «**Đầu ra:** $y=Av$».
2. **CHIA-DẢI:** gộp dòng 2–3 làm một để có chỗ cho Đầu ra.
3. **NHÂN-THEO-DẢI:**
   - Đổi $X_p$, $Z_p$ thành $X_{\delta,p}$, $Z_{\delta,p}$.
   - Dòng 6: «song song với $z=0,\dots,r-1$».
   - Chú thích dòng 4: «MAP-TÍCH tra bảng $j\mapsto v_j$ chỉ chứa $v^{(\delta)}$ (Lưu ý s04-03)».
4. **Làm nổi phần mới:**
   - Tô nền xám nhạt cho dòng 5–8, kèm nhãn «như theo hàng (s04-03)».
   - Dòng 1–4 giữ nền đậm: đó là toàn bộ cải tiến.
5. **Câu tính đúng:**
   > «Cột $j$ và $v_j$ cùng dải, nên mỗi $a_{ij}v_j$ vẫn phát một lần với khóa $i$: bất biến s04-05 giữ nguyên.»

---

## Chấm điểm

- **Tiến bộ lần này:** PageRank ở s05-01 gỡ được chỗ «$10^{12}$ từ đâu»; chú thích về $I$ hết hai nghĩa.
- **Chỗ lùi:** mất $H=4\beta$. Kết luận chọn $\beta$ mới thêm lại không có lý do, và ngược với $C$ mà sinh viên tự tính được từ bảng. Vì vậy «Liên kết ví dụ–toán» giảm nửa điểm.
- **Điều kiện cho điểm từ 9:** ý 1 và ý 2 của mục Kể lại chưa làm được đầy đủ từ mặt trang. Còn thiếu lý do $I$ không tính CHIA-DẢI, cách MAP-TÍCH biết dải, và trang không hiện dần. Ý 3 cũng chưa đầy đủ: thiếu vì sao $H=4\beta$, vì sao chọn $\beta$ nhỏ nhất, và đề bài tập. Do đó ba tiêu chí có điều kiện đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
