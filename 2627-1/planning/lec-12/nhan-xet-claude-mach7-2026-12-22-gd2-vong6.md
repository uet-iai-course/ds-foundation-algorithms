# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `e1baaca`; 14 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-22-gd2-vong5.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/7

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sau chỉnh sửa: mạch 7 «Bài tập trên lớp» (Bài 12)

Tôi đã đọc 14 ảnh trong `trang/` theo thứ tự trình chiếu, đọc công thức chính xác trong `mach.md`, và dùng `cac-mach-khac.md` để biết sinh viên đã học gì trước phần này:
- quy tắc tách lá và tách nút trong (s03-10, s03-13);
- $g$, $g_j$, bất biến (I1)–(I3) của băm mở rộng (s04-04b, s04-05);
- truy vấn «lương từ 80 000» trên 12 bản ghi, kèm phép so 8,2 > 4,4 và dòng «takes: tối đa 10 khối rời» (s05-03);
- cách trộn lần lượt tốn tới $\frac{q+1}{2}T$ phép so (s05-10).

Tôi đã chạy lại cả bốn bài và mọi trạng thái trên trang đều đúng:
- **B+-Tree:** bốn lần tách khi chèn 7, 17, 23, 31; lần tách gốc ở 31; các câu (b), (c), (d).
- **Băm mở rộng:** mã 3 bit; nhân đôi ở 7, 17, 19; chỉ tách ở 29; 31 vào E; tổng $2+1+1+2+2=8$.
- **Bitmap:** các hàng S1–S4 và Finance AND S4 = {2, 9}.
- **Đống:** 6 lần lấy ra, 3 lần đẩy vào, đúng $T$ và $T-q$.

---

## I. Kể lại như sinh viên

### 1. Ý đồ của phần này

Sau khi học bốn cấu trúc ở các mạch 3–5, em tự chạy tay chúng trên dữ liệu nhỏ: dựng B+-Tree (12.9), băm mở rộng (12.11), bitmap theo khoảng lương (12.13), và tìm tài liệu chứa ít nhất $k$ trong $q$ từ khóa bằng đống (12.15). Sau mỗi bước em kiểm một bất biến để chắc cấu trúc vẫn đúng (lec12-s07-00). Bảng ở lec12-s07-10 gom bước chạy tay, bất biến và số kiểm của từng bài.

Có một chỗ em chưa kể lại được. Cả bài nói về đọc ít khối đĩa, nhưng giữ bất biến thì giúp đọc ít khối thế nào? Trang mở đầu và bảng tổng kết không nhắc tới khối. Chỉ có s07-07 có một phép so thời gian: **không rút ra được từ trang chiếu** (lec12-s07-00, lec12-s07-10).

### 2. Các phương pháp

#### 2.1. Dựng B+-Tree bậc 4 (lec12-s07-01 → s07-03)

- **Ý tưởng:** lá giữ mọi khóa theo thứ tự, nút trong chỉ giữ mốc. Nút tràn thì tách, và cây chỉ cao thêm ở gốc.
- **Các bước:**
  1. Lá [2, 3, 5] nhận 7 thì thành 4 khóa. Em tách thành [2, 3] | [5, 7] và chép 5 lên làm gốc.
  2. Chèn 17 thì tách và chép 11 lên. Chèn 23 thì tách và chép 19 lên. Gốc thành [5 | 11 | 19], đủ 4 con.
  3. Chèn 31 thì lá [19, 23, 29] tách. Em **chép** 29 lên, và 29 vẫn nằm ở lá.
  4. Gốc tạm có 5 con trỏ. Vạch đứt cắt sau con trỏ 3, đúng ô 19. Em **chuyển** 19 lên gốc mới, cây cao thêm 1.
  5. Câu (b): 9 vào lá [5, 7].
  6. Câu (c): lá [5, 7, 9] nhận 10 thì tách, cha nhận 9 và có 4 con, nên không tách.
  7. Câu (d): vì 8 < 9, em đi nhánh [5, 9) và vào lá [5, 7, 8].
- **Vì sao đúng:** mốc chia khóa thành các khoảng liền nhau, và cây chỉ cao thêm ở gốc, nên mọi lá luôn cùng mức.
- **Còn vướng:** không có. Bài này kể lại trọn vẹn được.

#### 2.2. Băm mở rộng (lec12-s07-04 → s07-05b)

- **Ý tưởng:** tra bảng bằng $g$ bit đầu của $h(x)$. Thùng đầy thì dùng thêm một bit để chia. Bảng chỉ nhân đôi khi thùng đầy có đúng một mục trỏ tới.
- **Các bước:**
  1. Chèn 7: A đầy, $g_A=g=0$, nên nhân đôi lên $g=1$ và tách thành A, B.
  2. Chèn 17: A [2, 3, 11] đầy, nhân đôi lên $g=2$. Cả ba khóa đều có bit thứ hai bằng 1 nên dồn hết sang C, còn A chỉ nhận 17.
  3. Chèn 19: C đầy, hình ghi «0 bit tự do», nên nhân đôi lên $g=3$. C tách thành C [2] và D [3, 11, 19]; bảng gạch dưới bit thứ ba.
  4. Chèn 29: B có 4 mục trỏ tới, hình ghi «2 bit tự do», nên chỉ tách thành B và E, mỗi thùng 2 mục.
  5. Chèn 31: vào E. Không thùng nào phải nối tràn.
  6. Kiểm: $2+1+1+2+2=8=2^3$.
- **Vì sao đúng:** mỗi thùng giữ các khóa chung tiền tố $g_j$ bit, nên tra bảng một lần là tới đúng thùng.
- **Khác B+-Tree:** cây gom khóa theo độ lớn, còn băm gom 3, 11, 19 vào D vì chung bit 011. Điều này em tự nhận ra, trang không nói.
- **Còn vướng (nhẹ):** câu (c) «cấu trúc cuối» không có nhãn nào chỉ tới. Em tự hiểu đó là khung «sau 29» cộng ô 31 nét đứt.

#### 2.3. Bitmap theo bốn khoảng lương (lec12-s07-06, s07-07)

- **Ý tưởng:** mỗi khoảng lương là một hàng bit, nên chỉ cần 4 bitmap thay vì 11. AND với hàng Finance cho ra ứng viên mà không đọc khối nào. Sau đó em kiểm lương thật, vì S4 («từ 70») rộng hơn điều kiện «từ 80».
- **Các bước:**
  1. Xếp 12 người vào S1–S4; S2 rỗng.
  2. Tính Finance AND S4, được bản ghi 2 và 9.
  3. Kiểm lương: 90 và 80, cả hai đạt.
  4. Đọc rời 2 khối tốn 8,2 ms, quét 4 khối tốn 4,4 ms, nên quét.
- **Vì sao đúng:** mọi lương từ 80 đều nằm trong S4, nên AND không bỏ sót ai. Hai ô 75, 72 được tô cho thấy S4 chứa cả người dưới 80.
- **Khác bài trước:** bài này kết hợp hai điều kiện trước khi đọc bảng, chứ không tra một khóa.
- **Còn vướng:**
  - Vì sao bảng có 4 khối, và bản ghi 2, 9 nằm ở hai khối khác nhau: **không rút ra được từ trang chiếu** (lec12-s07-07).
  - Kết luận cuối là «quét cả 4 khối». Vậy bitmap được lợi gì về đọc đĩa? Trên trang, bitmap chỉ thắng ở số hàng bit; nó thắng quét khi nào: **không rút ra được từ trang chiếu** (lec12-s07-06, s07-07).
  - Bản ghi 7 và 10 đã bị Finance loại trước, nên bước kiểm lương không loại ai. Trên ví dụ này, bước kiểm chưa cho thấy nó có việc để làm.

#### 2.4. Ít nhất k trong q từ khóa bằng đống (lec12-s07-08 → s07-09b)

- **Ý tưởng:** đặt mã đầu của mỗi danh sách vào một đống nhỏ nhất. Mỗi lượt, em lấy hết các phần tử mang mã nhỏ nhất và đếm xem bao nhiêu danh sách chứa mã đó.
- **Các bước** (theo hình s07-09b):
  1. Vun đống từ (1, d), (1, c), (2, b).
  2. Lượt 1: lấy (1, d) rồi đẩy (2, d); lấy (1, c) rồi đẩy (3, c). Đếm 2, xuất 1.
  3. Lượt 2: lấy (2, d), data hết; lấy (2, b) rồi đẩy (3, b). Xuất 2.
  4. Lượt 3: lấy (3, c) và (3, b). Xuất 3, đống rỗng.
- **Vì sao đúng:** các danh sách tăng dần, nên mã nhỏ nhất trên đỉnh nằm ở đầu mọi danh sách còn chứa nó. Lấy hết các phần tử bằng $u$ là đếm đủ.
- **Khác bitmap AND:** AND đòi mọi điều kiện cùng thỏa, còn bài này chỉ cần $k$ điều kiện.
- **Còn vướng:**
  - Đống hơn cách nào, và hơn bao nhiêu? Vế $\frac{q+1}{2}T$ không có tên. Em chỉ đoán được đó là cách trộn lần lượt nếu tự nhớ s05-10: **không rút ra được từ trang chiếu** (lec12-s07-08, s07-09b).
  - Đọc đĩa của bài này (mỗi danh sách đọc một lần) không có trên trang.

### 3. Các công thức

| Công thức (trang) | Em kể lại bằng lời |
|---|---|
| $t=\lceil(n+1)/2\rceil$ (s07-02) | Vị trí khóa được chuyển lên khi tách nút trong. |
| $t=3$; $P_1,P_2,P_3\mid P_4,P_5$; $K_3=19$ (s07-02b) | Gốc tạm có 5 con trỏ. Bên trái giữ 3, bên phải giữ 2, và khóa ở chỗ cắt (19) lên gốc mới. Hình đánh số 1–5 và kẻ vạch đứt đúng ô 19. |
| $h_i=2\to3$ | Mọi lá cùng xuống một mức («cao thêm 1»). |
| $8<9$; $[5,9)$, $[9,11)$ (s07-03) | So với mốc 9 để chọn nhánh. Mỗi nhánh phụ trách một khoảng khóa. |
| $h(x)=x\bmod 8$, 3 bit (s07-04) | Số dư khi chia 8, viết thành 3 bit. Vì chỉ có 3 bit nên $g$ không vượt 3, và thùng có $g_j=3$ mà đầy thì phải nối tràn. |
| $g_j=g<3\Rightarrow2^{g-g_j}=1\Rightarrow g\leftarrow g+1$ (s07-05) | Thùng đầy có đúng 1 mục trỏ tới, mà bảng còn bit, thì nhân đôi. Nhãn «nhân đôi, tách» nay khớp với công thức. |
| $g_B=1<g=3$; $2^{3-1}=4\to2^{3-2}=2$ (s07-05b) | B có 4 mục trỏ tới; tách xong mỗi thùng còn 2. Khớp với nhãn «4», «2», «bit tự do» trên hình. |
| $2+1+1+2+2=8=2^3$ | Số mục của A, C, D, B, E cộng lại đủ 8 địa chỉ, tức là kiểm (I2). |
| $2(4+0{,}1)=8{,}2\text{ ms}>4{,}4\text{ ms}=4+4\cdot0{,}1$ (s07-07) | Màu theo mạch 2: xanh là định vị, cam là truyền. Vế trái là đọc rời 2 khối, vế phải là quét 4 khối, và câu ngay trên kết luận quét rẻ hơn. Số «4 khối» lấy từ đâu thì **không rút ra được từ trang chiếu**. |
| $T=\sum_i\lvert L(x_i)\rvert$; $q=3,k=2,T=6$ (s07-08) | $T$ là tổng số mã trong mọi danh sách. Có 3 từ khóa, cần ít nhất 2. |
| $O(q)+O(T\log(q+1))$ (s07-09b) | (1) vun đống; (2) mỗi lần lấy hoặc đẩy tốn cỡ log của cỡ đống. |
| $\underbrace{6}_{\uparrow}+\underbrace{3}_{\downarrow}=T+(T-q)$ | 6 lần lấy ra, mỗi mã một lần; 3 lần đẩy, vì $q$ mã đầu đã vào đống lúc vun. Em đếm ↑ ↓ trên hình và khớp. |
| $\lvert L(x_i)\rvert\ge1\Rightarrow T-q\ge0$ | Mỗi danh sách có ít nhất một mã, nên số lần đẩy không âm. |
| $\log_21=0,\ \log_2(1+1)=1$ | Viết $\log(q+1)$ để khi $q=1$ mỗi thao tác vẫn tính ít nhất 1. |
| $\frac{q+1}{2}T\to O(T\log(q+1))$ | Vế phải là chi phí của đống. Vế trái là chi phí của cách nào: **không rút ra được từ trang chiếu**. Mũi tên «→» ở trang này cũng dùng với nghĩa «trạng thái kế» (s07-10), nên dễ đọc thành «biến thành». |
| s07-10: $2,4,6,9,11,12\in$ S4; $(1,d)(1,c)(2,b)\to\cdots$ | Mọi người có lương từ 80 đều có bit S4 bằng 1. Ba trạng thái đầu lượt khớp với hình s07-09b. |

Ý 3 còn hai chỗ hở: «4 khối» ở s07-07 (nhẹ), và vế $\frac{q+1}{2}T$ ở s07-09b (nặng).

---

## II. Đối chiếu với nhận xét lần trước

Vòng này sửa ít: khoảng 3 trong gần 20 mục đề xuất. Các sửa đổi đều đúng hướng, nhưng chỉ đóng được một trong bốn chỗ «không rút ra được».

### Đã thực hiện

| Đề xuất trước | Bản hiện tại | Đánh giá |
|---|---|---|
| III.1 (s07-07): câu kết luận cho phép so 8,2 > 4,4, ghi «ms» | «AND không đọc khối nào; kiểm bản ghi 2, 9: cả hai thỏa; quét 4 khối rẻ hơn», hai vế đều có ms | **Tốt.** Mâu thuẫn ngầm «lời giải bảo đọc rời, công thức nói quét» đã hết. Câu vẫn đặt «kiểm» trước «quét», nên dễ hiểu là kiểm bằng cách đọc rời rồi mới quyết định quét. |
| III.3 (s07-05b): quy ước thùng tràn còn treo (cách nhẹ) | «Mười khóa: không thùng nào phải nối tràn.» | **Tốt.** Đủ để sinh viên không đi tìm chỗ nối tràn. |
| III.3 (s07-05): nhãn «Thùng đầy, tách» đặt trên công thức nhân đôi | «(b) Thùng đầy, nhân đôi, tách:» | **Khá.** Nhãn đã khớp với công thức. Điều kiện $g_j=g$ nằm ngay trong công thức bên dưới nên không cần lặp lại. |

### Chưa thực hiện

- **s07-07:** chưa có hàng «khối». Chưa có nhãn «đọc rời», «quét» dưới hai vế. Chưa có dòng takes 400 khối, chưa có câu (c) để bước kiểm lương loại được người.
- **s07-06:** chưa có trục lương. Dòng động cơ vẫn mới nói cái được, chưa nói cái giá.
- **s07-08, s07-09, s07-09b:**
  - chưa gọi tên «trộn lần lượt» và chưa có dòng số liệu;
  - chưa có dòng trỏ về s05-10 ở đề;
  - nửa phải s07-09 vẫn trống;
  - câu bất biến vẫn là «mỗi danh sách», chưa thành «mỗi danh sách còn mã»;
  - chưa có vạch giữa lượt 2 và lượt 3;
  - nhãn «đếm 2, đẩy 2» vẫn nằm ở cột nhãn lượt.
- **s07-04, s07-05, s07-05b:** chưa có dòng Nhắc lại ba nhánh, chưa có ghi chú «2, 3, 11 dồn hết sang C», chưa có nhãn «(c)».
- **s07-00, s07-10:** chưa có sợi chỉ «đọc đĩa».
- **Tiêu đề và câu chuyển:**
  - s07-02, s07-03 vẫn hiện «LỜI GIẢI (A)», «(B)–(D)»: chữ cái câu hỏi bị in hoa nên trông như tên khác;
  - chưa có câu chuyển giữa các bài.

---

## III. Những điểm cần sửa trước hết

Nhiều đề xuất đã lặp lại qua hai vòng mà chưa làm. Vì vậy tôi xếp theo mức cần thiết: ba mục đầu là **tối thiểu** để sinh viên kể lại trọn mạch; các mục sau làm mạch trực quan hơn.

### 1. lec12-s07-09b: gọi tên đối thủ (chỗ hở nặng nhất của ý 3)

Thay dòng cuối «$\frac{q+1}{2}T\to O(T\log(q+1))$» bằng hai hàng có nhãn, cùng cột:

> trộn lần lượt (s05-10): tới $\frac{q+1}{2}\,T$ phép so
> đống: $2T-q$ lần lấy/đẩy, mỗi lần $\le\log_2(q+1)$

Thêm một dòng số liệu, nói thẳng cả trường hợp đống chưa thắng:

> $q=3,\ T=6$: trộn 5 phép so, đống $9\cdot2=18$: chưa lợi. $q=100,\ T=10^5$: trộn $\approx5\cdot10^6$, đống $\approx2\cdot10^5\cdot6{,}7\approx1{,}3\cdot10^6$.

Ở **s07-08**, dưới câu (b), thêm một dòng: «Mạch 5: trộn lần lượt so lại cả danh sách đếm mỗi lượt, tới $\frac{q+1}{2}T$. Mục tiêu: mỗi mã chỉ tốn cỡ $\log q$.»

### 2. lec12-s07-07: khép câu chuyện chi phí của bitmap

- **Thêm hàng «khối» dưới hàng Lương**, giống s05-03: ô 1–3 ghi khối 1, ô 4–6 khối 2, ô 7–9 khối 3, ô 10–12 khối 4. Tô nhạt khối 1 và khối 3, nơi có bản ghi 2 và 9.
- **Viết lại câu theo đúng thứ tự suy luận:**
  > AND: 0 khối, ứng viên 2, 9 ở khối 1, 3. Đọc rời 2 khối $8{,}2$ ms > quét 4 khối $4{,}4$ ms: quét và kiểm lương 90, 80, cả hai đạt.

  Dưới hai vế, đặt hai nhãn nhỏ «đọc rời» và «quét».
- **Thêm một dòng trả lời câu «bitmap lợi gì»:**
  > Bảng 4 khối nên quét thắng; takes 400 khối: 2 khối rời 8,2 ms ≪ quét 44 ms, tới 10 khối rời vẫn nhanh hơn (s05-03).

### 3. lec12-s07-00, s07-10: sợi chỉ «đọc đĩa»

- **s07-00:** viết thêm vào câu mở đầu «… kiểm bất biến sau mỗi bước, và đếm số khối phải đọc».
- **s07-10:** thêm cột «Đọc đĩa»:

  | Bài | Đọc đĩa |
  |---|---|
  | 12.9 | tìm 8: $h_i+1=4$ khối |
  | 12.11 | tra 1 thùng: 1 khối (không tràn) |
  | 12.13 | AND: 0 khối; 2 khối rời thua quét 4 khối |
  | 12.15 | mỗi danh sách đọc một lần |

- **Kết luận s07-10:** đổi thành «mỗi bước giữ bất biến, nên tra cứu vẫn đúng và chỉ đọc đúng số khối đã tính».

Làm xong ba mục này, mọi chỗ «không rút ra được» ở mục I đều được đóng.

### 4. Trực quan hóa bài đống (lec12-s07-09, s07-09b)

- **s07-09, nửa phải đang trống**, vẽ hình «q đầu danh sách, một đống»:
  - Bên trái là ba hàng ô: data [1, 2], clean [1, 3], base [2, 3]. Ô đầu mỗi hàng viền đậm, có mũi tên nhỏ ghi «đầu chưa lấy».
  - Bên phải là cây đống ba nút: đỉnh (1, d) và hai con (1, c), (2, b).
  - Ba nét đứt nối mỗi ô đầu với nút tương ứng.
  - Chú thích: «đống giữ đúng một mã của mỗi danh sách còn mã; đỉnh = mã nhỏ nhất».
- **Hình dấu vết s07-09b:**
  - Thêm vạch đứt giữa lượt 2 và lượt 3.
  - Chuyển «đếm 2, đẩy 2» sang cột bên phải như lượt 2 và lượt 3.
  - Mũi tên ↓ đang đặt trên ô ở hàng của lượt **sau** (ví dụ ↓ trên (3, c) ở hàng lượt 2, dù (3, c) được đẩy ở lượt 1). Nên vẽ ô vừa đẩy bằng viền nét đứt ngay ở hàng của lượt đẩy nó, hoặc ghi chú giải «↓: vào đống bằng phép đẩy».
- **Câu bất biến ở s07-09b và s07-10:** sửa thành «đống giữ đúng một mã chưa lấy của mỗi danh sách **còn mã**». Ở lượt 3, đống chỉ còn 2 phần tử, nên câu hiện tại nghe như thiếu d.

### 5. Bitmap: cho bước kiểm lương có việc làm (lec12-s07-06, s07-07)

- **s07-06, chỗ trống dưới bảng khoảng**, vẽ trục lương:
  - trục từ 40 tới 100; vạch 50, 60, 70 là mép khoảng S1–S4;
  - vạch 80 đậm, ghi «ngưỡng truy vấn»;
  - 12 chấm có số bản ghi, khoanh chấm 2 và 9;
  - đoạn 70–80 tô cam, ghi «thuộc S4 nhưng < 80: 7, 10».

  Viết tiếp dòng động cơ: «… 4 bitmap; đổi lại, ngưỡng 80 không trùng mép 70: phải kiểm lại».
- **Thêm câu (c)** một dòng, kèm hàng «S4 sau kiểm lương» trong đó ô 7 và 10 gạch chéo:
  > (c) Bỏ điều kiện khoa: S4 cho 8 ứng viên, kiểm lương loại 7 (75) và 10 (72).

  Kết quả còn 6 người, khớp hàng «lương từ 80 000» ở s05-02.

### 6. Băm mở rộng: khớp nhãn với câu hỏi (lec12-s07-04, s07-05, s07-05b)

- **s07-04**, thêm dòng Nhắc lại, giống s07-02:
  > Nhắc lại: còn chỗ: chèn. Đầy, $g_j<g$: tách. Đầy, $g_j=g<3$: nhân đôi rồi tách. Đầy, $g_j=3$: nối tràn.
- **s07-05**, ở dòng chèn 17, ghi thêm «2, 3, 11 cùng bit 2 = 1: dồn hết sang C». Sinh viên dễ ngạc nhiên khi A chỉ còn 17.
- **s07-05b**, đổi nhãn khung «sau 29» thành «(c) cấu trúc cuối, sau 31».

### 7. Tiêu đề và câu chuyển

- **s07-02, s07-03:** đặt tên theo nội dung, như s07-02b đã làm: «…, dựng mười khóa» và «…, chèn 9, 10, 8». Tiêu đề tự in hoa nên «(a)» luôn hiện thành «(A)».
- **Cuối s07-03:** «Cùng mười khóa: cây gom 5, 7 theo độ lớn; băm gom 3, 11, 19 vì chung bit 011.»
- **Cuối s07-07:** «AND cả ba danh sách data, clean, base cho tập rỗng, dù cả 3 tài liệu chứa ít nhất 2 từ: phải đếm, không chỉ AND.»

---

## IV. Nhận định chung

- **Hai bài đầu vẫn là phần mạnh nhất.** Hình nhiều chặng, nhãn «bit tự do», số mục và vạch $K_3$ chỉ thẳng vào công thức. Sinh viên kể lại được trọn.
- **Bài bitmap tiến một bước.** Phép so 8,2 > 4,4 nay có kết luận và đơn vị. Còn thiếu hàng khối, và thiếu câu cho biết bitmap thắng quét khi nào.
- **Bài đống đứng yên.** Phần chi phí gần trọn, nhưng vẫn chưa gọi tên đối thủ, và nửa phải s07-09 vẫn trống.
- **Mạch chưa nối với chủ đề đĩa.** Trang mở đầu và bảng tổng kết chỉ nói bất biến, không nói khối.

Vòng sau nên ưu tiên ba mục III.1–III.3. Chúng nhỏ, chủ yếu là chữ và một hàng bảng, nhưng đóng được cả ba chỗ hở đang giữ điểm dưới 9.

## V. Chấm điểm

Mục Kể lại còn ba chỗ «không rút ra được từ trang chiếu»:
- s07-00 và s07-10: bốn bài giúp đọc ít khối thế nào;
- s07-07: «4 khối» lấy từ đâu, và bitmap thắng quét khi nào;
- s07-08 và s07-09b: $\frac{q+1}{2}T$ là chi phí của cách nào.

Vì vậy «Ý đồ của mạch» và «Hiểu trực quan thuật toán» chưa được 9. Ý 3 còn hở ở vế $\frac{q+1}{2}T$, nên «Liên kết ví dụ–toán» cũng chưa được 9. Câu kết luận mới ở s07-07 cải thiện đúng chỗ, nhưng chưa đủ để nâng bậc điểm nào.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 9 |
| Từ lý thuyết đến thuật toán | 8,5 |
