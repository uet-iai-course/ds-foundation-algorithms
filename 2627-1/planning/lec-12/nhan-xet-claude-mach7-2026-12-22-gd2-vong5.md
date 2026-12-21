# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `fe77637`; 14 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-22-gd2-vong4.md`.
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

Tôi đã đọc 14 ảnh trong `trang/` theo thứ tự trình chiếu, đối chiếu công thức với `mach.md` và dùng `cac-mach-khac.md` để biết sinh viên đã học gì trước phần này. Sinh viên đã có:
- quy tắc tách lá và tách nút trong của B+-Tree (s03-10, s03-13);
- $g$, $g_j$, bất biến (I1)–(I3) và nhánh nối thùng tràn của băm mở rộng (s04-04b, s04-05);
- truy vấn bitmap «lương từ 80 000» trên cùng 12 bản ghi, cùng phép so «8,2 ms > 4,4 ms» (s05-03);
- cách trộn lần lượt cho bài «ít nhất k trong q», tốn tới $\frac{q+1}{2}T$ phép so (s05-10).

Tôi đã chạy lại cả bốn bài và mọi trạng thái trên trang đều đúng:
- B+-Tree: cây sau mười khóa và sau các câu (b), (c), (d).
- Băm mở rộng: mã 3 bit, ba lần nhân đôi ở 7, 17, 19, lần chỉ tách ở 29, cấu trúc sau 31.
- Bitmap: các hàng S1–S4 và hàng Finance AND S4.
- Đống: dấu vết 6 lần lấy ra, 3 lần đẩy vào, ba trạng thái đầu lượt.

---

## I. Kể lại như sinh viên

### 1. Ý đồ của phần này

Em chạy tay bốn cấu trúc vừa học trên dữ liệu nhỏ: B+-Tree, băm mở rộng, bitmap, chỉ mục đảo. Sau mỗi bước em kiểm một bất biến để chắc rằng cấu trúc vẫn đúng (lec12-s07-00). Bốn bài đi đúng thứ tự các mạch 3–5:
1. gom khóa theo độ lớn (cây);
2. gom theo bit đầu của mã băm;
3. kết hợp hai điều kiện bằng AND trên bit;
4. đếm «ít nhất k» bằng đống.

Bảng ở lec12-s07-10 gom lại bốn bất biến và số kiểm của từng bài.

Có hai chỗ em chưa kể lại được:
- **Bốn bài này giúp đọc ít khối hơn thế nào.** Chủ đề cả bài là dữ liệu ngoài bộ nhớ, nhưng trong cả mạch chỉ có một công thức chạm tới đĩa, ở s07-07. Trang mở đầu và bảng tổng kết không nhắc tới khối: **không rút ra được từ trang chiếu** (lec12-s07-00, lec12-s07-10).
- **Bài cuối dùng đống để hơn cách nào.** **Không rút ra được từ trang chiếu** (lec12-s07-08, lec12-s07-09b). Xem mục 2.4.

### 2. Các phương pháp

#### 2.1. Dựng B+-Tree bậc 4 (lec12-s07-01 → s07-03)

- **Ý tưởng:** lá giữ mọi khóa theo thứ tự, nút trong chỉ giữ mốc. Nút nào tràn thì tách, và cây chỉ cao thêm ở gốc.
- **Các bước:**
  1. Lá [2, 3, 5] nhận 7 thì có 4 khóa. Em tách thành [2, 3] | [5, 7] và chép 5 lên làm gốc.
  2. Chèn 17 thì tách và chép 11 lên. Chèn 23 thì tách và chép 19 lên. Gốc thành [5 | 11 | 19], đủ 4 con.
  3. Chèn 31 thì lá [19, 23, 29] tràn, tách thành [19, 23] | [29, 31]. Em **chép** 29 lên, 29 vẫn nằm ở lá.
  4. Gốc tạm có 5 con. Vạch đứt cắt sau con trỏ 3, đúng ô 19. Em **chuyển** 19 lên gốc mới, và cây cao thêm 1.
  5. Câu (b): 9 vào lá [5, 7].
  6. Câu (c): lá [5, 7, 9] nhận 10 thì tách, cha nhận 9. Hình ghi «4 con: không tách» và «tách ở (c)».
  7. Câu (d): vì 8 < 9, em đi nhánh [5, 9) và vào lá [5, 7, 8].
- **Vì sao đúng:** các mốc chia khóa thành những khoảng liền nhau, và cây chỉ cao thêm ở gốc, nên mọi lá luôn cùng mức.
- **Còn vướng:** không có. Bài này kể lại trọn vẹn được.

#### 2.2. Băm mở rộng (lec12-s07-04 → s07-05b)

- **Ý tưởng:** tra bảng bằng $g$ bit đầu của mã băm. Thùng đầy thì dùng thêm một bit để chia thùng. Bảng chỉ nhân đôi khi thùng đầy chỉ có một mục trỏ tới.
- **Các bước:**
  1. Chèn 7: nhân đôi lên $g=1$.
  2. Chèn 17: nhân đôi lên $g=2$. Cả 2, 3, 11 đều có bit thứ hai là 1 nên dồn sang C, còn A chỉ nhận 17.
  3. Chèn 19: C đầy, «0 bit tự do», nên nhân đôi lên $g=3$ rồi tách C thành C và D.
  4. Chèn 29: B có 4 mục, «2 bit tự do», nên chỉ tách thành B và E, mỗi thùng 2 mục.
  5. Chèn 31: vào E.
  6. Kiểm: 2 + 1 + 1 + 2 + 2 = 8 mục, đúng $2^3$.
- **Vì sao đúng:** mỗi thùng giữ các khóa có chung tiền tố, nên tra bảng một lần là tới đúng thùng.
- **Khác B+-Tree:** cây gom 5, 7 vào một lá theo độ lớn, còn băm gom 3, 11, 19 vào D vì chung bit 011. Điều này em tự nhận ra, trang không nói.
- **Còn vướng:**
  - Đề đặt quy ước «thùng đầy, $g_j=3$: nối thùng tràn», nhưng bài không lần nào dùng tới. Khi nào quy ước này xảy ra, và lúc đó tra tốn mấy khối: **không rút ra được từ trang chiếu** (lec12-s07-04, s07-05b).
  - Nhãn «(b) Thùng đầy, tách:» đứng trên một công thức nhân đôi (s07-05).
  - Câu (c) «cấu trúc cuối» không có nhãn nào chỉ tới. Em phải tự hiểu đó là khung «sau 29» cộng thêm ô 31 nét đứt.

#### 2.3. Bitmap theo bốn khoảng lương (lec12-s07-06, s07-07)

- **Ý tưởng:** mỗi khoảng lương là một hàng bit. AND với hàng Finance cho ra ứng viên mà không đọc khối nào. Sau đó đọc bản ghi để kiểm lương thật, vì S4 («từ 70») rộng hơn điều kiện «từ 80».
- **Các bước:**
  1. Xếp 12 người vào S1–S4. S2 rỗng.
  2. Tính Finance AND S4, được bản ghi 2 và 9.
  3. Đọc hai bản ghi đó: lương 90 và 80, cả hai đạt.
- **Vì sao đúng:** ai có lương từ 80 trở lên đều nằm trong S4, nên AND không bỏ sót ai. Hai ô 75 và 72 được tô cho thấy S4 chứa cả người dưới 80. Dòng «11 mức lương; theo khoảng: 4 bitmap» cho em biết cái được là ít hàng bit hơn.
- **Khác bài trước:** bài này không tìm một khóa mà kết hợp hai điều kiện trước khi đọc bảng.
- **Còn vướng:**
  - Trang có công thức «$2(4+0{,}1)=8{,}2>4{,}4=4+4\cdot0{,}1$», nhưng không nói nó dẫn tới kết luận gì. Lời giải vừa bảo «đọc khối bản ghi 2, 9», vậy mà công thức lại cho thấy cách này chậm hơn quét. Rốt cuộc nên quét hay đọc rời: **không rút ra được từ trang chiếu** (lec12-s07-07).
  - Hai bản ghi 2 và 9 nằm ở hai khối nào, và vì sao bảng có 4 khối: trang không ghi.
  - Người 7 và 10 đã bị Finance loại trước, nên bước kiểm lương không loại ai. Trên ví dụ này, bước kiểm lương chưa cho thấy nó có việc để làm.

#### 2.4. Ít nhất k trong q từ khóa bằng đống (lec12-s07-08 → s07-09b)

- **Ý tưởng:** đặt mã đầu của mỗi danh sách vào một đống nhỏ nhất. Mỗi lượt, lấy hết các phần tử mang mã nhỏ nhất và đếm xem bao nhiêu danh sách chứa mã đó.
- **Các bước** (theo hình s07-09b):
  1. Vun đống từ (1, d), (1, c), (2, b).
  2. Lượt 1: lấy (1, d) rồi đẩy (2, d); lấy (1, c) rồi đẩy (3, c). Đếm được 2, nên xuất 1.
  3. Lượt 2: lấy (2, d), data hết; lấy (2, b) rồi đẩy (3, b). Đếm được 2, nên xuất 2.
  4. Lượt 3: lấy (3, c) và (3, b). Xuất 3, đống rỗng.
- **Vì sao đúng:** các danh sách tăng dần, nên mã nhỏ nhất $u$ trên đỉnh đống nằm ở đầu mọi danh sách còn chứa $u$. Lấy hết các phần tử bằng $u$ là đếm đủ.
- **Khác bitmap AND:** AND đòi mọi điều kiện cùng thỏa, còn bài này chỉ cần $k$ điều kiện.
- **Còn vướng:**
  - Vế «$\frac{q+1}{2}T$» là chi phí của cách nào thì trang không ghi. Em chỉ nhận ra đó là cách trộn lần lượt nếu tự nhớ kết luận ở s05-10: **không rút ra được từ trang chiếu** (lec12-s07-09b).
  - Trên chính ví dụ $q=3$, đống có nhanh hơn không: trang không cho số nào.
  - Không có hình cho thấy đống chỉ giữ một đầu của mỗi danh sách. Trang s07-09 chỉ có chữ, nửa phải để trống.

### 3. Các công thức

| Công thức (trang) | Em kể lại bằng lời |
|---|---|
| $t=\lceil(n+1)/2\rceil$ (s07-02) | Vị trí khóa được chuyển lên khi tách nút trong. |
| $t=3$; $P_1,P_2,P_3\mid P_4,P_5$; $K_3=19$ (s07-02b) | Gốc tạm có 5 con trỏ. Bên trái giữ 3, bên phải giữ 2, khóa ở chỗ cắt (19) lên gốc mới. Hình đánh số 1–5, kẻ vạch đứt và ghi $K_3$ đúng chỗ này. |
| $h_i=2\to3$ | Mọi lá cùng xuống một mức, tức chiều cao tăng 1 («cao thêm 1»). |
| $8<9$; $[5,9)$, $[9,11)$ (s07-03) | So với mốc 9 để chọn nhánh. Mỗi nhánh phụ trách một khoảng khóa. |
| $h(x)=x\bmod8$, 3 bit (s07-04) | Số dư khi chia 8, viết thành 3 bit. Chỉ có 3 bit nên $g$ không vượt 3. |
| $g_j=g<3\Rightarrow2^{g-g_j}=1\Rightarrow g\leftarrow g+1$ (s07-05) | Thùng đầy chỉ có 1 mục trỏ tới, mà bảng còn bit, thì nhân đôi bảng. Nhãn phía trên lại ghi «tách». |
| $g_B=1<g=3$; $2^{3-1}=4\to2^{3-2}=2$ (s07-05b) | B có 4 mục trỏ tới. Tách xong mỗi thùng còn 2 mục. Khớp với nhãn «4», «2», «bit tự do» trên hình. |
| $2+1+1+2+2=8=2^3$ | Cộng số mục của A, C, D, B, E, được đủ 8 địa chỉ. Đây là phép kiểm (I2). |
| Finance AND S4 (s07-07) | Giữ những cột có bit 1 ở cả hai hàng. |
| $2(4+0{,}1)=8{,}2>4{,}4=4+4\cdot0{,}1$ (s07-07) | Màu theo quy ước mạch 2: xanh là định vị, đỏ là truyền. Vế trái là 2 lần đọc rời, vế phải là quét 4 khối. Ba điều **không rút ra được từ trang chiếu**: vì sao là 2 khối, vì sao bảng có 4 khối, và bất đẳng thức này quyết định điều gì. Trang cũng không ghi đơn vị ms. |
| $T=\sum_i\lvert L(x_i)\rvert$; $q=3,k=2,T=6$ (s07-08) | $T$ là tổng số mã trong mọi danh sách. Có 3 từ khóa, cần ít nhất 2. |
| $O(q)+O(T\log(q+1))$ (s07-09b) | (1) vun đống; (2) mỗi lần lấy ra hoặc đẩy vào tốn cỡ log của kích thước đống. |
| $\underbrace{6}_{\uparrow}+\underbrace{3}_{\downarrow}=T+(T-q)$ | 6 lần lấy ra, mỗi mã một lần. 3 lần đẩy vào, vì $q$ mã đầu đã vào đống lúc vun. Mũi tên ↑ ↓ khớp với chú giải của hình, em đếm được. |
| $\lvert L(x_i)\rvert\ge1\Rightarrow T-q\ge0$ | Mỗi danh sách có ít nhất một mã, nên số lần đẩy không âm. Em kể được. |
| $\log_21=0,\ \log_2(1+1)=1$ | Viết $\log q$ thì khi $q=1$ chi phí thành 0, sai. Viết $\log(q+1)$ để mỗi thao tác vẫn tính ít nhất 1. |
| $\frac{q+1}{2}T\to O(T\log(q+1))$ | Vế phải là chi phí của đống. Vế trái là chi phí của cách nào: **không rút ra được từ trang chiếu**. Mũi tên «→» ở trang này cũng đang dùng với nghĩa «trạng thái kế», nên dễ đọc thành «biến thành». |
| s07-10, 12.13: $2,4,6,9,11,12\in$ S4 | Mọi người có lương từ 80 đều có bit S4 bằng 1. Số kiểm này đúng là kiểm bất biến. |
| s07-10, 12.15: $(1,d)(1,c)(2,b)\to\cdots$ | Ba trạng thái đầu lượt, mỗi cặp là mã đầu của một danh sách. Khớp với hình s07-09b. |

Ý 3 còn hai chỗ hở, đều nằm ở công thức chi phí: dòng 8,2 > 4,4 ở s07-07 và vế $\frac{q+1}{2}T$ ở s07-09b.

---

## II. Đối chiếu với nhận xét lần trước

### Đã thực hiện tốt

| Đề xuất trước | Bản hiện tại | Đánh giá |
|---|---|---|
| III.4 (s07-10): số kiểm 12.13 phải kiểm bất biến | «$2,4,6,9,11,12\in$ S4» | **Tốt.** Lỗi không khớp đã hết. |
| III.4 (s07-10): ghi đủ cặp ở dòng 12.15 | $(1,d)(1,c)(2,b)\to(2,d)(2,b)(3,c)\to(3,c)(3,b)$ | **Tốt.** Thấy ngay mỗi phần tử là mã đầu của một danh sách. |
| III.2 (s07-09b): ngoặc «lấy, đẩy» cho $6+3$ | Mũi tên ↑ dưới 6, ↓ dưới 3, khớp chú giải hình | **Tốt.** Công thức chỉ thẳng vào hình. |
| III.2 (s07-09b): nói lý do của $\lvert L(x_i)\rvert\ge1$ | «$\Rightarrow T-q\ge0$» | **Khá.** Đã có hệ quả. Ý «mỗi danh sách góp 1 mã lúc vun đống» vẫn để sinh viên tự ghép. |
| III.2 (s07-09b): chi tiết hình dấu vết | Ô lấy ra tô đậm, lượt 1 vẽ hai bước | **Khá.** Ô đẩy vào vẫn chưa có nét đứt, và chưa có vạch phân cách giữa lượt 2 và lượt 3. |

### Thực hiện một phần

- **III.2 (s07-09b), so với cách trộn ở mạch 5:** vế $O(Tq)$ đã đổi thành $\frac{q+1}{2}T$, đúng biểu thức ở s05-10. Liên kết vì thế tốt hơn, nhưng vẫn chưa có nhãn «trộn lần lượt» và chưa có dòng số liệu nào.
- **III.1 (s07-07), câu về đĩa:** đã thêm phép so 8,2 > 4,4. Nhưng thiếu ba thứ: hai khối là khối nào, bảng 4 khối từ đâu, và câu kết luận. Hiện lời giải và công thức còn mâu thuẫn ngầm: lời giải bảo đọc rời, công thức nói quét nhanh hơn.
- **III.1 (s07-06), dòng động cơ:** có «11 mức lương; theo khoảng: 4 bitmap». Dòng này mới nói cái được, chưa nói cái giá: ngưỡng truy vấn không trùng mép khoảng thì phải kiểm lại.
- **III.5 (s07-03), khung cho câu (c):** có nhãn «tách ở (c)» dưới lá [9, 10]. Chưa có khung trước/sau, nhưng nhãn này đủ dùng.

### Chưa thực hiện

- **s07-04, s07-05, s07-05b:** chưa có dòng Nhắc lại ba nhánh của sơ đồ chèn. Nhãn vẫn là «Thùng đầy, tách». Chưa có hàng 29 trong bảng, chưa có nhãn (c), quy ước thùng tràn vẫn treo.
- **s07-06, s07-07:** chưa có trục lương, chưa có câu (c) trong đó bước kiểm lương loại được người.
- **s07-08, s07-09:** chưa có dòng trỏ về s05-10 ngay ở đề. Chưa có hình «q đầu danh sách, một đống», nửa phải s07-09 vẫn trống.
- **s07-10, s07-00:** chưa có cột hay câu nào về đọc đĩa, kết luận vẫn chung chung.
- **Câu chuyển và tiêu đề:** chưa có câu chuyển giữa các bài. Tiêu đề s07-02, s07-03 vẫn hiện «(A)», «(B)–(D)».

**Tóm lại:** vòng này xử lý dứt điểm bảng tổng kết và phần lớn công thức chi phí của bài đống. Phần nối với đĩa cũng đã bắt đầu có. Còn lại hai mối: bài bitmap mới có nửa câu chuyện chi phí, và bài đống chưa gọi tên đối thủ mà nó thắng.

---

## III. Những điểm cần sửa trước hết

### 1. lec12-s07-07: khép câu chuyện chi phí của bitmap

- **Thêm một hàng «khối» dưới bảng**, giống s05-03: ô 1–3 ghi khối 1, ô 4–6 khối 2, ô 7–9 khối 3, ô 10–12 khối 4. Tô nhạt khối 1 và khối 3, nơi có bản ghi 2 và 9.
- **Thay câu hiện tại bằng:**
  > AND: 0 khối. Ứng viên 2, 9 nằm ở khối 1, 3: đọc rời $2(4+0{,}1)=8{,}2$ ms > quét 4 khối $4+4\cdot0{,}1=4{,}4$ ms, nên quét. Với takes 400 khối, tới 10 khối rời vẫn nhanh hơn quét (s05-03).

  Ghi «ms» sau hai số, và ghi hai nhãn nhỏ «đọc rời», «quét» dưới hai vế.
- **Thêm câu (c)**, chỉ cần một dòng, kèm hàng bitmap «S4 sau kiểm lương» trong đó ô 7 và 10 gạch chéo:
  > (c) Bỏ điều kiện khoa: S4 cho 8 ứng viên; kiểm lương loại 7 (75), 10 (72).

  Như vậy bước kiểm lương có việc để làm, và kết quả khớp hàng «lương từ 80 000» ở s05-02.
- **s07-06, chỗ trống dưới bảng khoảng:** vẽ trục lương 40–100. Vạch 50, 60, 70 là mép khoảng, vạch 80 đậm và ghi «ngưỡng truy vấn». Đặt 12 chấm có số bản ghi, khoanh chấm 2 và 9. Đoạn 70–80 tô cam, ghi «thuộc S4 nhưng < 80: 7, 10». Viết tiếp dòng động cơ: «… 4 bitmap; đổi lại ngưỡng 80 ≠ mép 70: phải kiểm lại».

### 2. lec12-s07-08, s07-09, s07-09b: gọi tên đối thủ và cho số

- **s07-09b**, viết lại dòng cuối thành hai hàng có nhãn:
  > trộn lần lượt (s05-10): tới $\frac{q+1}{2}T$ phép so
  > đống: $(2T-q)$ lần lấy/đẩy, mỗi lần $\le\log_2(q+1)$

  Bỏ mũi tên «→», vì trên trang này «→» đang mang nghĩa «trạng thái kế».
- **Thêm một dòng số liệu**, nói thẳng cả trường hợp đống chưa thắng:
  - $q=3$: trộn lần lượt chỉ tốn 5 phép so, đống chưa lợi.
  - $q=100,\ T=10^5$: trộn lần lượt tốn $\approx5{,}05\cdot10^6$, đống tốn $\approx(2\cdot10^5)\cdot6{,}7\approx1{,}3\cdot10^6$.
- **s07-08**, dưới câu (a), thêm một dòng:
  > Mạch 5: trộn lần lượt so lại danh sách đếm mỗi lượt. Muốn mỗi mã chỉ tốn cỡ $\log q$.
- **s07-09, nửa phải**, vẽ hình «q đầu danh sách, một đống»:
  - Bên trái là ba danh sách data [1, 2], clean [1, 3], base [2, 3], mỗi danh sách có mũi tên «đầu chưa lấy» chỉ vào ô đầu.
  - Bên phải là cây đống ba nút: đỉnh (1, d) viền đậm, hai con (1, c) và (2, b).
  - Ba nét đứt nối mỗi đầu danh sách với nút tương ứng trong đống.
  - Chú thích: «đống giữ đúng một mã của mỗi danh sách còn mã».
- **Câu bất biến ở s07-09b và s07-10:** thêm «đúng một mã, của mỗi danh sách **còn mã**». Lượt 3 chỉ có 2 phần tử, nên câu hiện tại «mỗi danh sách» nghe như thiếu d.
- **Hình dấu vết (s07-09b):**
  - Thêm vạch đứt giữa lượt 2 và lượt 3.
  - Vẽ ô vừa đẩy vào bằng viền nét đứt.
  - Nhãn «đếm 2, đẩy 2» đang nằm ở cột nhãn lượt; chuyển nó sang cột bên phải như lượt 2 và lượt 3.

### 3. lec12-s07-04, s07-05, s07-05b: khớp nhãn với bước

- **s07-04**, thêm dòng Nhắc lại, giống cách s07-02 đã làm:
  > Nhắc lại: còn chỗ: chèn. Đầy, $g_j<g$: tách. Đầy, $g_j=g<3$: nhân đôi rồi tách. Đầy, $g_j=3$: nối tràn.
- **s07-05**, đổi nhãn thành «(b) Thùng đầy, $g_j=g$: nhân đôi rồi tách:».
- **s07-05**, ở dòng chèn 17, ghi thêm «2, 3, 11 cùng bit 2 = 1: dồn hết sang C». Chỗ tách lệch này đáng chỉ ra, vì sinh viên dễ ngạc nhiên khi A chỉ còn 17.
- **s07-05**, thêm hàng 29 vào bảng để bảng trả lời trọn câu (b).
- **s07-05b**, đổi nhãn khung «sau 29» thành «(c) cấu trúc cuối, sau 31».
- **Quy ước thùng tràn**, chọn một trong hai cách:
  - Cách nhẹ: ghi «(không xảy ra với mười khóa này)».
  - Cách đầy đủ: thêm khung nhỏ «chèn 27». $27\bmod8=011$, nên 27 vào D; D đầy và $g_D=3$, phải nối tràn. Tra 27 đọc 2 khối, 8,2 ms, giống hình «98345 đọc 2 khối» ở s04-01.

### 4. lec12-s07-00, s07-10: sợi chỉ «đĩa»

- **s07-00:** viết thêm «… và đếm số khối phải đọc» vào câu mở đầu.
- **s07-10:** thêm cột «Đọc đĩa»:

  | Bài | Đọc đĩa |
  |---|---|
  | 12.9 | tìm 8: $h_i+1=4$ khối |
  | 12.11 | tra 1 thùng: 1 khối |
  | 12.13 | AND: 0 khối; 2 khối rời thua quét 4 khối |
  | 12.15 | đọc mỗi danh sách một lần |

- **Kết luận s07-10:** đổi thành «mỗi bước giữ bất biến, nên tra cứu vẫn chỉ đọc đúng các khối đã hứa».

### 5. Câu chuyển và tiêu đề

- **Tiêu đề s07-02, s07-03:** tiêu đề tự in hoa, nên đổi chữ thường không có tác dụng. Đặt tên theo nội dung, như s07-02b đã làm: «… dựng mười khóa» và «… chèn 9, 10, 8».
- **Cuối s07-03:**
  > Cùng mười khóa: cây gom 5, 7 theo độ lớn; băm gom 3, 11, 19 vì chung bit 011.
- **Cuối s07-07:**
  > AND cả ba danh sách data, clean, base cho tập rỗng, dù cả 3 tài liệu chứa ít nhất 2 từ: phải đếm, không chỉ AND.

---

## IV. Nhận định chung

- **Hai bài đầu vẫn là phần mạnh nhất.** Hình nhiều chặng và nhãn chỉ thẳng vào công thức, sinh viên kể lại được trọn.
- **Bài đống tiến rõ nhất vòng này.** Mũi tên ↑ ↓, dòng $T-q\ge0$ và vế $\frac{q+1}{2}T$ đã làm phần chi phí gần trọn. Chỉ còn thiếu nhãn tên đối thủ và một dòng số liệu.
- **Bảng tổng kết đã sạch lỗi.** Cả bốn số kiểm giờ khớp với bất biến ghi cạnh nó.
- **Bài bitmap vẫn yếu nhất.** Phép so 8,2 > 4,4 đã có, nhưng chưa có câu kết luận, và bước kiểm lương vẫn không loại ai.

## V. Chấm điểm

Mục Kể lại còn các chỗ «không rút ra được từ trang chiếu»:
- s07-00 và s07-10: bốn bài giúp đọc ít khối hơn thế nào;
- s07-07: phép so 8,2 > 4,4 dẫn tới kết luận gì;
- s07-09b: $\frac{q+1}{2}T$ là chi phí của cách nào;
- s07-04 và s07-05b: quy ước thùng tràn khi nào dùng tới.

Vì vậy «Ý đồ của mạch» và «Hiểu trực quan thuật toán» chưa được 9. Ý 3 còn hở ở hai công thức chi phí, nên «Liên kết ví dụ–toán» cũng chưa được 9. «Cân bằng trực giác–chứng minh» lên 9: mỗi bài giờ có cả bất biến lẫn số kiểm khớp nhau, và phần chi phí của bài đống đã có đủ các bước suy luận.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 9 |
| Từ lý thuyết đến thuật toán | 8,5 |
