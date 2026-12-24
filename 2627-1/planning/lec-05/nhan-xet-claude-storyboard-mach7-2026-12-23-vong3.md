# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Bài tập trên lớp", Bài 05 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-05/storyboard.md` tại `38d9d3b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach7-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Bài tập trên lớp", Bài 05: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét bản sửa vòng 3, storyboard mạch 7 "Bài tập trên lớp" (Bài 05), nhìn từ phía sinh viên

## Kể lại như sinh viên

Ở mục này tôi đóng vai sinh viên học lần đầu và chỉ đọc mục "Mặt trang" cùng hình dự kiến của `lec05-s07-00` … `lec05-s07-12`.

### 1. Ý đồ của phần này

Đây là buổi luyện tập sau phần giảng. Bốn bài đi lại con đường của bài giảng:
- tính Jaccard trực tiếp;
- đếm trên 120 hoán vị để thấy tỷ lệ hai MinHash trùng đúng bằng Jaccard;
- quét hàng bằng ba hàm băm, trong đó hai hàm không song ánh và làm ước lượng lệch;
- chia các hàng cho nhiều máy rồi gộp bằng min (`s07-00`).

Lead và keys của `s07-00` đủ để kể phần này đi từ đâu tới đâu. Trang `s07-04` nói rõ bài 05.12 kiểm Định lý 05.16, và `s07-07` nay gọi tên Mệnh đề 05.27. Hai chỗ còn thiếu:
- bài 05.17 kiểm kết quả nào (Hệ quả 05.25) **không rút ra được từ trang chiếu (`s07-12`)**: tên này chỉ nằm ở trường "Nguồn";
- vì sao phải chia hàng cho nhiều máy (kho lớn, một máy quét không xuể) cũng không có trên `s07-09`. Sinh viên đoán được nhờ mạch 5, nhưng trang không nói.

### 2. Từng phương pháp

**(a) Jaccard trực tiếp, Bài tập 05.7 (`s07-01`, `s07-02`).** Kể lại được đầy đủ.
- **Ý tưởng:** đếm phần tử chung, chia cho số phần tử của hợp.
- **Từng bước:** H20 cho đọc ngay trên ma trận 0/1. Với cặp $S_A,S_C$, hàng 2 và 4 thuộc cả hai tập (X), hàng 1, 3, 6 thuộc đúng một tập (Y), hàng 5 và 7 bị bỏ qua (Z), nên Jaccard là hai trên năm.
- **So với cách trước:** đây là định nghĩa, nên không có cách trước để so.

**(b) Đếm hoán vị, Bài tập 05.12 (`s07-03`, `s07-04`).** Gần như kể lại được hết.
- **Ý tưởng:** hai MinHash trùng đúng khi phần tử đứng đầu hợp thuộc giao.
- **Từng bước:**
  - lập hợp của hai tập;
  - mỗi phần tử của hợp đứng đầu cùng một số lần, tức 120 chia số phần tử của hợp;
  - lấy số đó nhân số phần tử của giao để được số hoán vị trùng;
  - chia cho 120 thì được Jaccard.
- **Vì sao chia đều:** H28 nay cho thấy lý do qua mũi tên "đổi chỗ a, d". Mỗi hoán vị có a đứng đầu hợp ghép được với một hoán vị có d đứng đầu, nên bốn phần tử a, b, d, e mỗi phần tử 30 lần.
- **Còn hở:**
  - Phần tử c chỉ có nhãn "ngoài hợp". Vì sao c đứng ở đâu cũng không đổi kết quả (ví dụ c đứng vị trí 1 thì sao?) **không rút ra được từ trang chiếu (`s07-04`)**.
  - Bước "nhân với số phần tử của giao" không có trên bảng. Sinh viên phải tự thấy $80=2\cdot40$.
- **Khác bài trước:** bài trước đếm giao và hợp. Bài này đếm một biến cố trên mọi hoán vị, và dòng "Trùng$/120=\mathrm{SIM}$" nối hai cách đếm.

**(c) TÍNH-CHỮ-KÝ với ba hàm modulo 6, Bài tập 05.14 (`s07-05` … `s07-08`).** Kể lại được gần trọn.
- **Ý tưởng:** mọi ô bắt đầu bằng vô cực; quét từng hàng, tính ba giá trị băm một lần, rồi ở các cột có ô 1 giữ giá trị nhỏ hơn theo từng tọa độ.
- **Từng bước (`s07-06`):** đủ để kể. Có hàng *khởi tạo*, tiêu đề cột $v=(f_1,f_2,f_3)(r)$, định nghĩa $K(r)$, ô vừa giảm in đậm, hàng *trả chữ ký*, và cột $r$, $v$, $K(r)$ hiện sẵn nên sinh viên đoán trước được ô nào giảm.
  - Còn một chỗ: ô thuộc $K(r)$ đã so mà không giảm (cột $S_4$ ở hàng 4, cột $S_1$ ở hàng 5) trông giống hệt ô không được xét. Vì vậy câu "hàng 5 không đổi ô nào" không *thấy* được trên bảng.
- **Vì sao cần song ánh (`s07-07`):** H21 cho thấy $f_1$ dồn sáu hàng vào ba ô, $f_2$ dồn vào hai ô, còn $f_3$ xếp sáu hàng thành một thứ tự, "đọc ra hoán vị" 2, 1, 0, 5, 4, 3, và hàng 2 đứng đầu trong $S_1$. Kể được.
  - Chỗ dễ nhầm: $f_3$ tự nghịch đảo, nên dãy giá trị $f_3(0..5)$ cũng là 2, 1, 0, 5, 4, 3. Sinh viên không phân biệt được "dãy giá trị" với "thứ tự hàng", trong khi hình chỉ ghi "đọc ra hoán vị".
  - Câu "Song ánh: giá trị nhỏ nhất là MinHash" lẫn giá trị với phần tử. Đúng ra hàng có giá trị nhỏ nhất mới là MinHash.
- **Độ lệch (`s07-08`):** bảng tách theo tọa độ cho thấy $f_2$ trùng ở cả sáu cặp và $f_3$ không bao giờ trùng ở cặp rời nhau. Kể được rằng hàm gộp hàng chỉ làm tăng số trùng.
  - Còn hở: trang không chặn kết luận sai "dùng song ánh thì hết lệch". Cột $f_3$ không trùng ở $S_2,S_4$ và $S_3,S_4$ dù $\mathrm{SIM}=1/4$, nhưng không câu nào nói phần lệch này là ngẫu nhiên, do $n$ nhỏ. Điều đó **không rút ra được từ trang chiếu (`s07-08`)**.
- **Khác bài trước:** `s07-05` nêu "song ánh thay được hoán vị". Kể được.

**(d) MapReduce theo khối hàng, Bài tập 05.17 (`s07-09` … `s07-12`).**
- **Ý tưởng (`s07-10`):** mỗi MAP chạy TÍNH-CHỮ-KÝ trên khối của mình và phát các giá trị hữu hạn theo khóa ô $(i,c)$; REDUCE lấy min. Kể được.
- **Chạy tay (`s07-11`, H22):** nay tự làm được, vì lead có $f_1$, $f_2$, $P_1$, $P_2$ và lớp 0 có giá trị băm cùng lưới chấm tập. Chi tiết "không phát", "3 cột × 2", "4 cột × 2" và dòng $6+8=14$ so với $nL=18$ đều rõ.
  - Chỗ gây hiểu sai: chỉ ô $(0,0)$ của $S_3$ có nhãn "từ hai hàng". Ô $(3,0)$ của $S_4$ cũng lấy tọa độ 1 từ hàng c và tọa độ 2 từ hàng d, nên sinh viên dễ tưởng ô này đến từ một hàng.
- **Ai đặt $+\infty$ (`s07-10`):** listing kết thúc ở REDUCE, không có bước ghép kết quả thành $\mathrm{SIG}$. Câu "khi ghép $\mathrm{SIG}$, ô đặt $+\infty$" nói về một bước không có trong mã giả. Ai ghép và khởi tạo ở đâu **không rút ra được từ trang chiếu (`s07-10`)**.
- **Vì sao đúng (`s07-12`):** xem công thức ở mục 3. Chú thích (2) gắn sai vế, nên sinh viên kể lại sẽ sai.
- **Khác phương pháp trước:** đây là TÍNH-CHỮ-KÝ chạy riêng trên từng khối rồi gộp. Kể được.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại từ mặt trang và hình | Chỗ không rút ra được |
|---|---|---|
| $\mathrm{SIM}=x/(x+y)$ (`s07-01`, `s07-02`) | $x$ đếm hàng thuộc cả hai tập, $y$ đếm hàng thuộc đúng một tập, hàng Z bỏ qua; H20 thay số $2/(2+3)$ | — |
| $120/\lvert S\cup T\rvert$ (`s07-04`) | mỗi phần tử của hợp đứng đầu hợp từng ấy lần; phép đổi chỗ a, d cho thấy vì sao chia đều | vì sao phần tử ngoài hợp không ảnh hưởng (`s07-04`) |
| Trùng$/120=\mathrm{SIM}$ (`s07-04`) | tỷ lệ hoán vị cho trùng bằng Jaccard ở sáu cặp | phép nhân "số phần tử giao × số lần mỗi phần tử đứng đầu" không có trên bảng (`s07-04`) |
| $\gcd(\alpha,6)$, thứ tự cảm sinh (`s07-07`) | $\gcd=2$ còn ba giá trị, $\gcd=3$ còn hai, $\gcd=1$ thì xếp được | dãy giá trị và thứ tự hàng của $f_3$ trùng nhau nên không phân biệt được (`s07-07`) |
| ô $\mathrm{SIG}$ là min theo tọa độ (`s07-06`) | mỗi tọa độ giữ giá trị băm nhỏ nhất đã gặp trên các hàng có ô 1 của cột | ô đã so mà giữ nguyên không phân biệt với ô không xét (`s07-06`) |
| $\widehat s$ = số trùng$/n$, $\widehat s-\mathrm{SIM}$ (`s07-08`) | đếm tọa độ trùng, chia 3, trừ Jaccard; $f_1$, $f_2$ chỉ thêm trùng | phần lệch của $f_3$ là ngẫu nhiên, không do hàm (`s07-08`) |
| $\min_j\underbrace{\mathrm{SIG}_j(i,c)}_{(1)}=\underbrace{\min_{r\in S_c}f_i(r)}_{(2)}$ (`s07-12`) | (1) min trong khối | chú thích (2) "min của các min" gắn vào vế phải, mà vế phải là min trên cả cột; "min của các min" là vế trái. Lý do của dấu "=" (các khối rời nhau, phủ mọi hàng) không có (`s07-12`) |
| $nL$ (`s07-11`) | phát riêng từng ô 1 thì mỗi ô $n$ cặp: $2\cdot9=18$ | — |
| $n\min(qC,L)$ (`s07-12`) | $q$ là số khối | $C$, $L$ không được định nghĩa trên mạch 7; vì sao số cột phát không quá $qC$ và không quá $L$, và khi nào cận này tốt hơn $nL$ (`s07-12`) |

**Các chỗ cần sửa trước hết:** `s07-12` (chú thích công thức và lý do của cận), `s07-10` (bước ghép và $+\infty$), `s07-08` (lệch ngẫu nhiên của $f_3$), `s07-11` (ô $S_4$ cũng lấy từ hai hàng), `s07-06` (ô đã so mà giữ nguyên).

---

## Đối chiếu với nhận xét trước

| # | Đề xuất vòng 2 | Trạng thái | Đánh giá |
|---|---|---|---|
| 1 | Đổi chỗ `s07-11` và `s07-12`; thêm $f_1$, $f_2$, $P_1$, $P_2$; nhãn giá trị băm và lưới chấm trên H22; "3 cột × 2"; dòng $14$ so với $18$; viết lại (c) của `s07-12` có lý do | phần lớn đã làm, tốt | Trang chạy tay nay đứng ngay sau mã giả, và sinh viên tự tính được chữ ký cục bộ. Lý do "vì mỗi khối có tối đa $C$ cột và mỗi cột phát cần riêng một ô 1" ở (c) đã bị bỏ, nên cận $n\min(qC,L)$ vẫn chỉ là một khẳng định. Chú thích (2) gắn sai vế; lỗi này có từ vòng trước và cả đề xuất vòng 2 cũng chưa phát hiện. |
| 2 | H28 ở `s07-04`, tô cột "Giao" bằng `\tA` | đã làm, tốt | Đúng đặc tả. Nhãn "không tính" cho c bị rút còn "ngoài hợp". Thiếu một hoán vị mẫu để thấy c bị bỏ qua. |
| 3 | `s07-08`: tách độ lệch theo tọa độ, ô "=" viền đậm | đã làm, tốt | Đúng bảng đề xuất. Còn câu chặn cách hiểu sai về $f_3$. |
| 4 | `s07-06`: tiêu đề cột $v$; $r$, $v$, $K(r)$ hiện sẵn; *trả chữ ký* | đã làm | *Trả chữ ký* thành hàng cuối của bảng, gọn hơn đề xuất. Mục 2 của phần chung **chưa** ghi ngoại lệ `td.fragment`; vẫn chỉ ghi `<tr class="fragment">`. |
| 5 | (dự phòng nếu không đổi chỗ) | không còn áp dụng | — |
| 6 | `s07-07`: gọi tên Mệnh đề 05.27; H21 xếp sáu ô của $f_3$; "$S_1$: hàng 2 đầu"; "hòa: không xếp" | đã làm, tốt | Câu "Song ánh: giá trị nhỏ nhất là MinHash" ngắn hơn đề xuất và mất chữ "hàng". Thêm chỗ nhầm dãy giá trị với thứ tự hàng (xem trên). |
| 7 | `s07-10`: câu ý tưởng, trường hợp biên | đã làm một phần | Lead rút còn "gom min cục bộ về REDUCE", mất ý "của một ô về một REDUCE". Trường hợp biên nhắc một bước ghép không có trong listing. |
| 8 | `s07-09` (c): "so với $nL$ cặp khi phát riêng mỗi ô 1" | một phần | Câu hiện tại "so với $nL$, phát mỗi ô 1" đọc như một mệnh lệnh. $C$, $L$ vẫn chưa được nhắc. |
| 9 | `s07-00` lead | đã làm nguyên văn | — |
| 10 | `s07-01` "phần tử (hàng)" | đã làm | Chữ "hàng" nay có H20 ở trang kế đỡ. |
| — | Phần chung: "năm trang listing", bảng 4.1 thiếu `s07-10` | đã sửa | Mục 0 ý 4 và bảng 4.1 đều có `s07-10`. |

Tóm lại: 7/9 đề xuất áp dụng được đã làm, 2 làm một phần. Mạch có 4 hình (H20, H21, H22, H28) và 2 trang ▶. Thứ tự 05.17 nay đúng: mã giả, chạy tay, rồi tính đúng.

## Kiểm số liệu

Tôi tính lại toàn bộ. Mọi số trên mặt trang và trong hình đều đúng.
- **05.7:** $1/3$, $2/5$, $1/6$; loại hàng của cặp $S_A,S_C$ đúng.
- **05.12:** hợp có 3, 4, 3, 4, 3, 5 phần tử; số hoán vị trùng 0, 30, 80, 0, 40, 24.
- **05.14:**
  - $f_1$ cho 1, 3, 5, 1, 3, 5; $f_2$ cho 2, 5, 2, 5, 2, 5; $f_3$ cho 2, 1, 0, 5, 4, 3;
  - sáu $v$, sáu $K(r)$ và mọi ô in đậm đúng;
  - $\mathrm{SIG}$ cuối là $(5,2,0)$, $(1,2,1)$, $(1,2,4)$, $(1,2,0)$;
  - bảng $\widehat s$ đúng; $f_2$ cho mọi cột giá trị 2.
- **05.17:**
  - $P_1$ cho $(1,1)$, $\infty$, $(2,4)$, $(1,1)$; $P_2$ cho $(4,0)$, $(3,2)$, $(0,0)$, $(3,0)$;
  - Reduce cho $(1,0)$, $(3,2)$, $(0,0)$, $(1,0)$, khớp Ví dụ 05.15;
  - phép đếm $14$, $16=2\min(8,9)$, $18=2\cdot9$.

Ba chỗ cần đối chiếu nguồn:
- **Nguồn của `s07-12`** dẫn "Mệnh đề 02.13". Ghi chú (dòng 43, 1111, 1114) chỉ dẫn Bổ đề 02.7(c) cho "min trên hợp bằng min của các min" và Mệnh đề 02.21 cho Combine. Cần kiểm lại với `exercises.md`.
- **Nhãn bước *chữ ký trên khối*, *phát cặp*, *gộp min*** (listing `s07-10`, fragment `s07-11`) vẫn không có trong danh sách nhãn của mục 2 phần chung và không có trong ghi chú. Thư mục làm việc không có `exercises.md`, nên tôi không kiểm được BT-DSFA-11.
- **Hàng H22 trong bảng hình của phần chung** vẫn ghi cả "6 cặp", "8 cặp" lẫn "3 cột × 2", "4 cột × 2", và ghi "trên trang: $14\le16$" dù $16$ nay nằm ở `s07-12`. Cần sửa cho khớp trang.

## Chỗ lệch trình tự NT-DSFA-14

Mạch 7 là mạch bài tập. Bài 05.17 là một thuật toán phụ (TÍNH-CHỮ-KÝ phân tán) nên đi vòng rút gọn: ý tưởng, mã giả, chạy tay ngay sau, độ phức tạp.

| # | Bước | Trang | Tình trạng |
|---|---|---|---|
| 1 | Chạy tay ngay sau mã giả | `s07-10` → `s07-11` | Đạt (đã sửa ở vòng này). |
| 2 | Mã giả đủ các bước | `s07-10` | **Lệch:** thiếu bước ghép kết quả REDUCE thành $\mathrm{SIG}$ và khởi tạo $+\infty$; dòng "Trường hợp biên" nói tới bước này mà listing không có. |
| 3 | Fragment gọi bước theo tên | `s07-11` | **Lệch nhẹ:** nhãn *chữ ký trên khối*, *gộp min* không có trong danh sách nhãn của phần chung (mục 2) và không có trong ghi chú. |
| 4 | Đánh giá: chi phí, xấu nhất | `s07-12` | **Lệch:** có cận số cặp nhưng không có lý do của hai vế trong $\min(qC,L)$ và không nói khi nào cận chạm $nL$ (mỗi cột có đúng một ô 1 trong mỗi khối). Bộ nhớ mỗi MAP ($nC$ ô) không nhắc; với vòng rút gọn thì chấp nhận được. |
| 5 | Tính chất có lý do | `s07-12` | **Lệch:** dấu "=" của công thức không có lý do trên mặt trang; Hệ quả 05.25 chỉ nằm ở "Nguồn". `s07-04` nay đạt nhờ H28. |
| 6 | Số liệu hiện dần, phần đổi được tô | `s07-06` | Đạt phần lớn. Ô đã so mà giữ nguyên chưa được đánh dấu. |
| 7 | Ứng dụng chỉ ở mạch 1 | cả mạch | Đạt. |
| 8 | Không mã cài đặt trên trang | cả mạch | Đạt (`s07-10` là mã giả). |
| 9 | Bài tập theo thứ tự mục | cả mạch | Đạt (§1, §4, §5, §5). |

## Đề xuất theo trang

Không đề xuất nào thêm trang. Mọi thay đổi nằm trên trang có sẵn, trong hình (nhãn ≤ 5 âm tiết không tính vào số đếm) hoặc trong `<pre>`. Người viết deck đo lại bằng `deck_lint.py`.

### Ưu tiên 1: những chỗ sinh viên chưa tự kể lại được

**1. `s07-12`: sửa chú thích công thức, thêm lý do của cận** (trần 40, hiện 37).
- Công thức hiển thị:
  $\underbrace{\min_j\underbrace{\mathrm{SIG}_j(i,c)}_{(1)}}_{(2)}\overset{(3)}{=}\min_{r\in S_c}f_i(r)=\mathrm{SIG}(i,c)$
- `.formula-legend`: "(1) MAP: min trên $P_j\cap S_c$; (2) min của các min; (3) khối rời, phủ mọi hàng."
- Dòng (c): "(c) Mỗi cột phát trong khối giữ riêng một ô 1: tổng $\le n\min(qC,L)$."
- Dòng cuối: "Bốn tập: $16\ge14$." Câu này thay "$2\min(8,9)=16$, không dưới 14"; cụm "không dưới 14" đọc ngược nghĩa.
- Tên Hệ quả 05.25 và câu "cận bằng $nL$ khi mỗi cột có đúng một ô 1 trong mỗi khối; khối nhiều hàng thì $qC$ nhỏ hơn $L$ nhiều" đưa vào ghi chú diễn giả. Nếu đo còn dưới 40 thì đưa "(Hệ quả 05.25)" lên cuối chú thích (3).

**2. `s07-10`: đưa bước ghép vào listing** (chữ trong `<pre>` không tính; listing từ 8 lên 11 dòng, dưới 14).

```
GHÉP-SIG(các cặp ((i, c), m) từ REDUCE)
  SIG ← +∞ ở mọi ô        ▷ khởi tạo +∞
  với mỗi cặp: SIG[i][c] ← m
```

Dòng "Trường hợp biên" thành: "cột không có ô 1 không nhận khóa, giữ $+\infty$ của GHÉP-SIG." Nếu lời giải trong `exercises.md` không có thủ tục này thì đừng đặt tên mới; thay bằng một dòng chú thích "▷ ngoài REDUCE: SIG khởi tạo +∞, ghi min V vào ô (i, c)". Lead nên lấy lại ý "khóa $(i,c)$ gom các min cục bộ *của một ô* về *một* REDUCE".

**3. `s07-08`: chặn cách hiểu "song ánh thì hết lệch"** (trần 40, hiện 39).
- Dòng hai thay bằng: "$f_2$: mọi cột nhận 2; $f_3$: chỉ lệch do $n$ nhỏ."
- Nếu vượt 40, bỏ chữ "cột" ở dòng một ("Ba cặp rời nhau: $f_3$ không trùng lần nào.").
- Trên bảng, tô cả cột $f_2$ (sáu ô "$2=2$") bằng nền nhạt để thấy ngay một hàm hằng trên mọi cột.

**4. `s07-11` (H22): ô $S_4$ của $P_2$ cũng lấy từ hai hàng.**
- Viền đậm cả ô $(3,0)$ của $S_4$, cùng nhãn "từ hai hàng" như ô $(0,0)$ của $S_3$; hoặc ghi dưới mỗi tọa độ của hai ô này tên hàng cho giá trị đó ("e", "d"; "c", "d").
- Thêm hai nhãn ở lớp 0: "$C=4$ cột", "$L=9$ ô 1" (≤ 5 âm tiết, không tính). Nhờ đó $nL=2\cdot9$ của dòng cuối và $qC$ của `s07-12` có chỗ dựa mà không thêm chữ trên trang (hiện 28/30).

**5. `s07-06`: đánh dấu ô đã so mà giữ nguyên.**
- Ô thuộc $K(r)$ không giảm có nền nhạt, ô vừa giảm giữ in đậm và viền đậm. Cụ thể là $S_4$ ở hàng 4 và $S_1$ ở hàng 5; hàng 1 không có ô nào như vậy vì $K(1)=\{2\}$ và $S_2$ giảm.
- Dưới bảng thêm chú thích "nền nhạt: đã so, giữ" (khoảng 5 âm tiết; trang từ 30 lên khoảng 35, dưới 40). Sinh viên sẽ thấy CẬP-NHẬT-HÀNG so mọi cột trong $K(r)$ nhưng chỉ ghi khi nhỏ hơn, giống nhãn "so, giữ" của H14 ở mạch 5.
- Phần chung, mục 2, thêm ngoại lệ: "`s07-06`: cột $r$, $v$, $K(r)$ hiện sẵn; bốn ô $S_1..S_4$ của mỗi hàng là `td.fragment`, một lượt cho mỗi CẬP-NHẬT-HÀNG."

### Ưu tiên 2: nối ví dụ với kết quả, dẫn dắt

**6. `s07-04`: cho thấy phép nhân và vai trò của phần tử ngoài hợp** (trần 30, hiện 29).
- Bảng thêm một cột giữa "Hợp" và "Trùng", tiêu đề viết bằng KaTeX $120/\lvert S\cup T\rvert$ (1 token): 40, 30, 40, 30, 40, 24. Khi đó Trùng = số phần tử của Giao × cột này đọc được ngay ($2\cdot40=80$, $1\cdot24=24$). Trang lên 30, đúng trần.
- H28 thêm dải hoán vị mẫu "c, d, b, a, e" (năm `<text>`), ô c gạch nhạt có nhãn "bỏ qua", ô d viền `\tA` có nhãn "đầu hợp: trùng". Sinh viên thấy cụ thể "đứng đầu hợp" khác "đứng đầu hoán vị" (đứng đầu hoán vị thì mỗi phần tử chỉ 24 lần), và thấy c đứng đầu cũng không đổi kết quả.

**7. `s07-07`: tách dãy giá trị khỏi thứ tự hàng.**
- Nhãn "đọc ra hoán vị" thành "thứ tự hàng" đặt trên dãy 2, 1, 0, 5, 4, 3 đọc từ ô 0 tới ô 5. Ghi chú diễn giả nói $f_3$ tự nghịch đảo ($f_3(f_3(r))=r$), nên dãy giá trị trùng thứ tự; với hàm khác hai dãy khác nhau.
- Dòng "Song ánh: giá trị nhỏ nhất là MinHash." thành "Song ánh: hàng có giá trị nhỏ nhất là MinHash." (+1, lên 28/30).

**8. `s07-09` (c):** "(c) Đếm cặp Map phát; so với $nL$ cặp khi phát từng ô 1." Trần 60, hiện 58; đo lại. Nếu vượt thì bỏ "Đếm cặp Map phát;" và viết "(c) Map phát bao nhiêu cặp, so với $nL$ khi phát từng ô 1?"

**9. Phần chung:**
- mục 2, danh sách nhãn bước: thêm *chữ ký trên khối*, *phát cặp*, *gộp min* và ghi nguồn (lời giải Bài tập 05.17 trong `exercises.md`);
- bảng hình, hàng H22: bỏ "6 cặp", "8 cặp"; thêm "$C=4$ cột", "$L=9$ ô 1", ô $S_4$ "từ hai hàng"; cột khẳng định ghi "trên trang: 14 cặp, $nL=18$";
- `s07-12` "Nguồn": đổi "Mệnh đề 02.13" thành Bổ đề 02.7(c), trừ khi `exercises.md` dẫn khác.

## Cân đối số trang

- Phần giảng giữ 72 trang; không đề xuất nào chạm mạch 1–6.
- Mạch 7 giữ 13 trang (≤ 14). Không thêm hay gộp trang. Đề xuất 2 chỉ thêm dòng trong `<pre>`. Đề xuất 4, 6, 7 dồn phần lớn vào nhãn hình và ô công thức.
- Ba trang chạm trần cần đo lại: `s07-04` (30/30), `s07-08` (khoảng 40/40), `s07-09` (khoảng 60/60).

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
