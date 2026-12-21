# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `a1eccd9`; 14 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-21-gd2-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét sau chỉnh sửa: Mạch 7 «Bài tập trên lớp» (Bài 12)

Tôi đã đọc 14 ảnh trong `trang/` theo đúng thứ tự, dùng `mach.md` để đọc chính xác công thức, và dùng `cac-mach-khac.md` để biết sinh viên đã học gì trước phần này. Những điều sinh viên đã có từ trước:

- **Mạch 3:** quy tắc tách nút B+-Tree.
- **Mạch 4:** $g$, $g_j$, các bất biến (I1)–(I3), sơ đồ chèn có nhánh nối thùng tràn.
- **Mạch 5:** hai nội dung sinh viên sẽ gặp lại ở đây:
  - Bitmap «lương từ 80 000» trên cùng 12 bản ghi, kèm câu «lấy tên đọc khối 2, 4».
  - Bài «ít nhất k trong q» giải bằng trộn lần lượt. Câu kết của mạch 5 nói cách này «tốn tới $T(q+1)/2$ phép so».

Tôi đã chạy lại cả bốn bài và thấy mọi trạng thái trên trang đều đúng:

- B+-Tree sau 10 khóa và sau (b)–(d).
- Bảng băm qua các lần tách lúc chèn 7, 17, 19, 29, và bảng sau khi chèn 31.
- Các hàng bitmap.
- Dấu vết đống: 6 lần lấy ra, 3 lần đẩy vào.

---

## I. Kể lại như sinh viên

### 1. Ý đồ của phần này

Em chạy tay bốn cấu trúc vừa học trên dữ liệu nhỏ: B+-Tree, băm mở rộng, bitmap, chỉ mục đảo. Sau mỗi bước em kiểm một **bất biến**. Trang mở đầu (lec12-s07-00) báo trước «kiểm bất biến sau mỗi bước». Trang cuối (lec12-s07-10) gom lại thành bảng «bất biến, số kiểm».

Phần này đi theo thứ tự:
1. chia khóa theo độ lớn (cây);
2. chia theo bit đầu của mã băm (băm);
3. lọc nhiều điều kiện bằng phép AND trên bit;
4. đếm «ít nhất k» bằng một đống.

Có ba điều em chưa tự kể lại được:

- Bốn bài này liên quan gì tới việc đọc khối trên đĩa, tức là mỗi cấu trúc giúp tránh đọc khối nào: **không rút ra được từ trang chiếu** (lec12-s07-00, lec12-s07-10).
- Vì sao bài bitmap dùng bốn khoảng lương, khác bitmap «lương từ 80 000» ở mạch 5: **không rút ra được từ trang chiếu** (lec12-s07-06).
- Vì sao bài cuối phải dùng đống, trong khi mạch 5 đã có cách trộn lần lượt: **không rút ra được từ trang chiếu** (lec12-s07-08, lec12-s07-09).

### 2. Các phương pháp

#### 2.1. Dựng B+-Tree bậc 4 (lec12-s07-01 → lec12-s07-03)

- **Ý tưởng:** lá giữ mọi khóa theo thứ tự, nút trong chỉ giữ mốc chỉ đường. Nút nào tràn thì tách, và cây chỉ cao thêm ở gốc.
- **Các bước:**
  1. Lá [2, 3, 5] nhận 7 thì có 4 khóa, quá 3. Em tách thành [2, 3] | [5, 7] và chép 5 lên làm gốc.
  2. Cứ hai khóa mới thì lá cuối tràn một lần: chèn 17 thì chép 11 lên, chèn 23 thì chép 19 lên. Gốc thành [5 | 11 | 19].
  3. Chèn 31 thì lá [19, 23, 29] tràn, tách thành [19, 23] | [29, 31]. 29 được **chép** lên, vẫn nằm ở lá.
  4. Gốc tạm [5 | 11 | 19 | 29] có 5 con. Hình đánh số con trỏ 1–5 và có vạch đứt giữa con trỏ 3 và 4, ngay ở ô 19, ghi «$K_3$». Em giữ 3 con bên trái, 2 con bên phải, và **chuyển** 19 lên gốc mới. Cây cao thêm 1 mức.
  5. Câu (b)–(d):
     - (b) 9 vào lá [5, 7].
     - (c) 10 làm lá tràn, tách thành [5, 7] | [9, 10], cha nhận 9. Cha có 4 con, hình ghi «4 con: không tách», nên dừng.
     - (d) 8 < 9 nên đi nhánh [5, 9), vào lá [5, 7, 8].
- **Vì sao đúng:** các mốc chia khóa thành những khoảng liên tiếp, nên tìm một khóa chỉ đi đúng một nhánh. Cây chỉ cao thêm ở gốc, nên mọi lá luôn cùng mức.
- **Còn vướng:** không có chỗ nào em không kể lại được. Bài này giờ kể trọn vẹn được.

#### 2.2. Băm mở rộng (lec12-s07-04 → lec12-s07-05b)

- **Ý tưởng:** đổi mỗi khóa thành 3 bit và tra bảng bằng $g$ bit đầu. Thùng đầy thì dùng thêm một bit để chia thùng. Bảng chỉ nhân đôi khi thùng đầy chỉ có một mục trỏ tới.
- **Các bước:**
  1. Tính $x \bmod 8$ rồi viết thành 3 bit.
  2. Chèn 7 thì thùng duy nhất đầy. Em nhân đôi bảng lên $g = 1$: A(0) = [2, 3], B(1) = [5, 7].
  3. Chèn 17 thì A = [2, 3, 11] đầy. Em nhân đôi lên $g = 2$: A(00) = [17], C(01) = [2, 3, 11].
  4. Chèn 19 thì C đầy. Khung «trước 19: nhân đôi» ghi «1» cạnh mục 01 và «C: 0 bit tự do». Không còn bit để chia, nên em nhân đôi lên $g = 3$: C = [2], D = [3, 11, 19].
  5. Chèn 29 thì B = [5, 7, 23] đầy. Khung «trước 29: chỉ tách» ghi «4 mục, 2 bit tự do», nên em chỉ chia 4 mục thành 2 + 2: B = [5, 29], E = [7, 23]. Sau đó chèn 31 vào E.
  6. Kiểm: 2 + 1 + 1 + 2 + 2 = 8 mục.
- **Vì sao đúng:** mỗi thùng giữ các khóa có chung tiền tố bit, nên tra bảng một lần là tới đúng thùng. Cặp nhãn «0 bit tự do» và «2 bit tự do» trả lời câu hỏi khi nào phải nhân đôi bảng.
- **Khác B+-Tree:** cây gom khóa theo độ lớn, còn băm gom theo bit: 3, 11, 19 nằm chung thùng D. Điều này em tự nhận ra, trang không nói.
- **Còn vướng:**
  - Đề đặt quy ước «thùng đầy, $g_j = 3$: nối thùng tràn», nhưng trong bài không lần nào dùng tới. Thùng tràn trông thế nào: **không rút ra được từ trang chiếu** (lec12-s07-04, lec12-s07-05b).
  - Bảng ở s07-05 dừng ở lần chèn 19. Câu (c) «cấu trúc cuối» không có nhãn trên trang, em phải đoán đó là khung «sau 29» cộng với 31.

#### 2.3. Bitmap theo khoảng lương (lec12-s07-06, lec12-s07-07)

- **Ý tưởng:** mỗi khoảng lương là một hàng bit. AND với hàng Finance cho ra ứng viên. Sau đó kiểm lương thật, vì S4 (từ 70) rộng hơn điều kiện «từ 80».
- **Các bước:** xếp 12 người vào S1–S4 (S2 rỗng), rồi tính Finance AND S4 = {2, 9}. Đọc lương 90 và 80: cả hai đạt.
- **Vì sao đúng:** ai có lương từ 80 trở lên đều thuộc S4, nên phép AND không bỏ sót ai. Ô 75 và 72 được tô ở cột 7 và 10, cho em thấy S4 chứa cả người dưới 80.
- **Còn vướng:**
  - Hai người 7 và 10 đã bị **Finance** loại trước, nên bước kiểm lương vẫn không loại ai. Trường hợp có người qua được AND rồi bị loại khi kiểm lương: **không rút ra được từ trang chiếu** (lec12-s07-07).
  - Kiểm lương phải đọc bản ghi trên đĩa. Trang không nói điều này.

#### 2.4. Ít nhất k trong q từ khóa bằng đống (lec12-s07-08 → lec12-s07-09b)

- **Ý tưởng:** đặt mã đầu của mỗi danh sách vào một đống nhỏ nhất. Mỗi lượt, lấy hết các phần tử mang mã nhỏ nhất ra, và đếm xem bao nhiêu danh sách chứa mã đó.
- **Các bước** (hình s07-09b):
  1. Vun đống từ (1, d), (1, c), (2, b).
  2. Lượt 1: lấy (1, d) rồi đẩy (2, d); lấy (1, c) rồi đẩy (3, c). Đếm 2 nên xuất 1.
  3. Lượt 2: lấy (2, d), data hết; lấy (2, b) rồi đẩy (3, b). Đếm 2 nên xuất 2.
  4. Lượt 3: lấy (3, c), (3, b). Xuất 3, đống rỗng.
- **Vì sao đúng:** các danh sách tăng dần. Vì vậy mã nhỏ nhất $u$ trên đỉnh đống nằm ở đầu mọi danh sách còn chứa $u$, và lấy hết các phần tử bằng $u$ là đếm đủ.
- **Khác bitmap:** bitmap đòi mọi điều kiện cùng thỏa. Bài này chỉ cần $k$ điều kiện.
- **Còn vướng:** đề hỏi «thuật toán **hiệu quả**» mà không nói hiệu quả hơn cái gì. Trang không so với cách trộn lần lượt tốn $T(q+1)/2$ ở mạch 5. Vì sao cần đống: **không rút ra được từ trang chiếu** (lec12-s07-08, lec12-s07-09).

### 3. Các công thức

| Công thức (trang) | Em kể lại bằng lời |
|---|---|
| $n = 4$, quy ước 3 \| 2 (s07-01) | Mỗi nút có tối đa 4 con. Nút trong tràn (5 con) thì giữ 3 con bên trái, 2 con bên phải. |
| $t = \lceil(n+1)/2\rceil = 3$ (s07-02, s07-02b) | Vị trí cắt: nửa trái giữ 3 con trỏ. |
| $P_1, P_2, P_3 \mid P_4, P_5$ | Năm con trỏ của gốc tạm. Hình đánh số 1–5 và kẻ vạch đứt giữa con trỏ 3 và 4, khớp với dòng này. |
| $K_t = K_3 = 19$ | Khóa ở chỗ cắt được chuyển lên gốc mới. Trên hình, nhãn $K_3$ nằm ngay dưới ô 19. |
| $h_i = 2 \to 3$ | Mọi lá cùng xuống một mức, tức là chiều cao tăng 1 («cao thêm 1»). |
| $8 < 9$; $[5, 9)$, $[9, 11)$ (s07-03) | So với mốc 9 để chọn nhánh. Mỗi nhánh phụ trách một khoảng khóa. |
| $h(x) = x \bmod 8$, 3 bit; $g$, $g_j$ (s07-04) | Số dư khi chia 8, viết thành 3 bit. $g$ là số bit đầu dùng để tra bảng. $g_j$ không được nhắc lại trên đề; em phải nhớ lại mạch 4. |
| $g_j = g < 3 \Rightarrow 2^{g-g_j} = 1 \Rightarrow g \leftarrow g+1$ (s07-05) | Thùng chỉ có 1 mục trỏ tới mà bảng còn bit thì nhân đôi bảng. Công thức **thiếu «thùng đầy»**: lúc chèn 5 ta cũng có $g_A = g = 0$, nhưng khi đó chỉ chèn thẳng. Em chỉ đoán ra điều kiện này nhờ tên cột «Trước tách». |
| $g_B = 1 < g = 3$; $2^{3-1} = 4 \to 2^{3-2} = 2$ (s07-05b) | B có 4 mục. Sau khi tách, mỗi thùng còn 2 mục. Khớp với nhãn «4», «2», «bit tự do» trên hình. |
| $2+1+1+2+2 = 8 = 2^3$ | Cộng số mục của A, C, D, B, E, ra đủ 8 địa chỉ. Đây là phép kiểm (I2). |
| Finance AND S4 (s07-07) | Giữ những cột có bit 1 ở cả hai hàng. |
| $T = \sum_i \lvert L(x_i)\rvert$; $q = 3$, $k = 2$, $T = 6$ (s07-08) | $T$ là tổng số mã trong mọi danh sách. Có 3 từ khóa, cần ít nhất 2. |
| $O(q) + O(T\log(q+1))$ (s07-09b) | (1) vun đống; (2) mỗi lần lấy ra hoặc đẩy vào tốn cỡ log kích thước đống. |
| $q = 1$: $\log_2(1+1) = 1$ | Gợi ý rằng «+1» để chi phí không về 0 khi chỉ có một danh sách. Em phải tự suy ra rằng $\log 1 = 0$, trang không viết ra. |
| $6 + 3 = T + (T-q)$ | 6 lần lấy ra (mỗi mã một lần), 3 lần đẩy vào (vì $q$ mã đầu đã vào lúc vun đống). Khớp với «đẩy 2», «đẩy (3, b)», «đẩy 0» trên hình. |
| $\{d,c,b\}, \{d,b,c\}, \{c,b\}$ (s07-10) | Các danh sách có mặt trong đống trước mỗi lượt. Hai tập đầu bằng nhau nếu hiểu là tập hợp, nên em phải hiểu chúng là thứ tự trong đống. |

Ý 3 gần làm được trọn. Còn hai chỗ phải tự bù:
- điều kiện «thùng đầy» ở s07-05;
- lý do của «+1» ở s07-09b (chỉ có gợi ý bằng số).

---

## II. Đối chiếu với nhận xét lần trước

### Đã thực hiện

| Đề xuất trước | Bản hiện tại | Đánh giá |
|---|---|---|
| III.5 (s07-02b): đánh số $P_i$, vạch cắt, $K_3$ trên hình | Khung «tách lá» đánh số 1–5 trên con trỏ, có vạch đứt giữa 3 và 4, nhãn $K_3$ dưới ô 19. | **Tốt.** Ba dòng $t$ → $P$ → $K_3$ giờ chỉ được thẳng vào hình. |
| III.4 (s07-05b): nhãn thời điểm, «0 bit tự do» | «trước 19: nhân đôi», «C: 0 bit tự do», «trước 29: chỉ tách». | **Tốt.** Phép tương phản 0 / 2 bit tự do rõ ràng. |
| III.3 (s07-09b): ghi «đẩy (3, b)» | Lượt 2 ghi «đếm 2, đẩy (3, b)». | **Tốt.** |
| III.3 (s07-09b): giải thích «+1» | Thêm dòng $q = 1$: $\log_2(1+1) = 1$. | **Khá.** Có ví dụ số nhưng chưa nói vế còn lại: «$\log_2 1 = 0$ sẽ cho chi phí 0». |
| III.6 (s07-10): (I2) bằng lời; số kiểm 12.15 là bất biến thật | 12.11: «thùng $j$ nhận $2^{g-g_j}$ mục». 12.15: «đống giữ một mã mỗi danh sách còn mã», kiểm bằng $\{d,c,b\}, \{d,b,c\}, \{c,b\}$. | **Tốt.** Phép đếm chi phí $6+3$ không còn bị gọi là phép kiểm bất biến. Ký hiệu tập hợp hơi lệch, xem III.5. |
| III.1 (s07-07): tô cột 7, 10 | Ô S4 và ô lương 75, 72 ở cột 7, 10 có viền và tô nền. Câu lời giải nêu bản ghi 7, 10. | **Một phần.** Sinh viên thấy S4 thô hơn điều kiện. Nhưng hai người này đã bị Finance loại, nên bước kiểm lương vẫn không loại ai. |

### Chưa thực hiện

- **lec12-s07-06, s07-07:** chưa có trục lương, chưa có trường hợp bị loại khi kiểm lương, chưa nói vì sao dùng khoảng. Đây là **ưu tiên 1** cũ.
- **lec12-s07-08, s07-09:** chưa so với $T(q+1)/2$ ở mạch 5. Nửa phải s07-09 vẫn trống. Đây là **ưu tiên 2** cũ.
- **lec12-s07-09b:** câu bất biến vẫn là «đống giữ đầu chưa lấy của mỗi danh sách tăng». Câu này lệch với cách nói mới ở s07-10, «một mã mỗi danh sách còn mã».
- **lec12-s07-04, s07-05:** chưa có dòng «Nhắc lại» các nhánh khi thùng đầy. Công thức trên s07-05 vẫn thiếu «thùng đầy». Chưa có ca nối thùng tràn.
- Chưa có câu chuyển giữa bốn bài. Chưa nối với chi phí đọc đĩa.
- Tiêu đề vẫn in hoa «(A)», «(B)–(D)» (s07-02, s07-03), dễ lẫn với tên thùng A, B ngay sau đó.

**Tóm lại:** vòng này làm tốt các mục ưu tiên 3, 5, 6 và nửa mục 4. Hai mục ưu tiên đầu, bitmap và «vì sao đống», vẫn gần như nguyên. Đây chính là những chỗ còn ghi «không rút ra được».

---

## III. Những điểm cần sửa trước hết

### 1. lec12-s07-06, s07-07: cho bước kiểm lương loại được người, và nói vì sao dùng khoảng

- **s07-06, trước câu hỏi, thêm một dòng động cơ:** «12 bản ghi có 11 mức lương khác nhau. Bitmap theo từng giá trị cần 11 hàng gần rỗng; 4 khoảng chỉ cần 4 hàng.»
- **s07-06, thêm trục lương:**
  - Trục ngang 40–100, có vạch ở 50, 60, 70, 80.
  - Đặt 12 chấm đánh số bản ghi lên trục, tô nền bốn vùng S1–S4.
  - Vùng 70–80 tô cam, chứa chấm 7 (75) và 10 (72), ghi «thuộc S4 nhưng chưa tới 80».
  - Vạch 80 nét đậm, ghi «ngưỡng truy vấn không trùng mép khoảng».
- **s07-07, thêm câu (c) dùng đúng dữ liệu đang có:**
  > (c) Bỏ điều kiện khoa: S4 cho 8 ứng viên {2, 4, 6, 7, 9, 10, 11, 12}; kiểm lương loại 7, 10; còn {2, 4, 6, 9, 11, 12}.

  Tập này đúng bằng hàng «lương từ 80 000» ở lec12-s05-02. Sinh viên thấy được hai điều: bitmap theo khoảng thô hơn bitmap chính xác ở đúng chỗ nào, và bước kiểm lương thật sự loại được người.
- **Thêm một câu về chi phí đĩa,** nối với «lấy tên đọc khối 2, 4» ở s05-03:
  > AND không đọc khối nào. Kiểm lương phải đọc khối của từng ứng viên: (b) 2 ứng viên, (c) 8 ứng viên.

### 2. lec12-s07-08, s07-09: nói rõ «hiệu quả» là so với cái gì

- **s07-08, ngay dưới câu (a), thêm dòng:**
  > Mạch 5: trộn lần lượt so lại danh sách đếm mỗi lượt, tốn tới $T(q+1)/2$ phép so. Có cách nào để mỗi mã chỉ tốn cỡ $\log q$?
- **s07-09, dùng nửa phải đang trống cho hình «ba con trỏ, một đống»:**
  - Bên trái: ba danh sách data [1, 2], clean [1, 3], base [2, 3]. Mỗi danh sách có một mũi tên chỉ vào mã đầu chưa lấy.
  - Bên phải: một đống ba nút (1, d), (1, c), (2, b), đỉnh viền đậm.
  - Chú thích: «chỉ so q mã ở đầu, không đi lại danh sách đếm».
- **Thêm một dòng số liệu** (để ở s07-09b, cạnh công thức chi phí). Cần nói thẳng rằng với $q = 3$, $T = 6$ đống chưa thắng: trộn lần lượt chỉ tốn 5 phép so (s05-10). Với $q = 100$, $T = 10^5$ thì khác:
  - trộn lần lượt: $T(q+1)/2 \approx 5 \cdot 10^6$;
  - đống: $(2T - q)\log_2 101 \approx 1{,}3 \cdot 10^6$.

### 3. lec12-s07-09b: thống nhất câu bất biến, nói hết lý do «+1»

- Sửa câu bất biến cho khớp với s07-10:
  > Đống giữ **đúng một** mã, mã đầu chưa lấy, của mỗi danh sách **còn mã**.

  Giữ nguyên vế «nên đỉnh $u$ ở đầu mọi danh sách chứa $u$».
- Đổi dòng $q = 1$ thành: «$q = 1$: $\log_2 1 = 0$ sẽ cho chi phí 0, nên viết $\log_2(1+1) = 1$».

### 4. lec12-s07-04, s07-05, s07-05b: đủ ba nhánh của sơ đồ chèn

- **s07-04,** thêm dòng Nhắc lại, giống cách s07-02 đã làm:
  > **Nhắc lại:** còn chỗ thì chèn. Đầy và $g_j < g$: tách thùng. Đầy và $g_j = g < 3$: nhân đôi rồi tách. Đầy và $g_j = 3$: nối thùng tràn. Tách xong thì thử chèn lại.
- **s07-05,** đổi công thức thành «thùng đầy, $g_j = g < 3 \Rightarrow \dots$».
- **s07-05:** thêm hàng «29» vào bảng (b), ghi «$g_B = 1 < g = 3$; 3; B (100, 101) [5, 29] 2; E (110, 111) [7, 23] 2». Bảng sẽ trả lời trọn câu (b).
- **s07-05b:** ghi «(c) cấu trúc cuối» trên khung «sau 29».
- **s07-05b, thêm một khung nhỏ «chèn tiếp 27»:**
  - $h(27) = 27 \bmod 8 = 3 = 011$, dẫn tới D = [3, 11, 19]; D đầy và $g_D = 3$.
  - Vẽ thùng tràn [27] treo dưới D. Bảng vẫn 8 mục.
  - Ghi «hết bit: nối tràn, tra 27 đọc 2 khối».

  Khung này dùng tới quy ước mà chính đề đã nêu, và nối với hình băm tĩnh «98345 đọc 2 khối» ở mạch 4.

### 5. lec12-s07-10: sửa ký hiệu và nối với đĩa

- **Dòng 12.15:** viết «trước lượt 1: d, c, b · lượt 2: d, b, c · lượt 3: c, b (d hết)», không dùng ngoặc nhọn. Hai tập $\{d,c,b\}$ và $\{d,b,c\}$ là một tập hợp, nên viết bằng ngoặc nhọn dễ làm sinh viên nghĩ hai lượt đầu không có gì khác nhau.
- **Dòng 12.9:** «$h_i = 2 \to 3$» nên kèm chữ «cả 5 lá cùng xuống mức 3», để số kiểm nói đúng bất biến «lá cùng mức».
- **Thêm cột «Đọc đĩa»** để khép mạch với chủ đề của bài:

  | Bài | Đọc đĩa |
  |---|---|
  | 12.9 | tìm 8 đọc $h_i + 1 = 4$ khối |
  | 12.11 | tra 1 thùng, 1 khối; 2 khối nếu tràn |
  | 12.13 | AND không đọc; kiểm lương đọc khối của ứng viên |
  | 12.15 | đọc mỗi danh sách một lần |

### 6. Câu chuyển giữa các bài và chi tiết nhỏ

- **Cuối s07-03:** «Cùng mười khóa: cây gom 3, 5, 7 theo độ lớn; băm gom 3, 11, 19 vì chung bit 011.»
- **Cuối s07-07:** «AND ba danh sách data, clean, base cho tập rỗng, nhưng có 3 tài liệu chứa ít nhất 2 từ. Phải đếm, không chỉ AND.»
- **s07-02, s07-03:** giữ chữ thường «(a)», «(b)–(d)» trong tiêu đề, để không lẫn với thùng A, B.

---

## IV. Thứ tự ưu tiên

1. **lec12-s07-06, s07-07:** thêm động cơ «11 mức lương → 4 khoảng», trục lương, câu (c) loại 7 và 10, và một câu về chi phí đọc khối.
2. **lec12-s07-08, s07-09:** so với $T(q+1)/2$, thêm hình «ba con trỏ, một đống» và dòng số $q = 100$.
3. **lec12-s07-04, s07-05, s07-05b:** dòng Nhắc lại, thêm «đầy» vào công thức, thêm hàng 29, nhãn (c), khung «chèn 27».
4. **lec12-s07-09b:** thống nhất câu bất biến, nói hết lý do «+1».
5. **lec12-s07-10:** sửa ký hiệu dòng 12.15, thêm cột đọc đĩa.
6. Câu chuyển giữa các bài, sửa chữ thường ở tiêu đề.

**Nhận định chung:**

- **Hai bài đầu giờ kể lại trọn vẹn được.** B+-Tree đã có chuỗi $t$ → cắt con trỏ → $K_3$ chỉ thẳng vào hình. Băm mở rộng đã có phép tương phản «0 bit tự do / 2 bit tự do».
- **Hai bài sau vẫn yếu:**
  - Bitmap chỉ ra được rằng S4 thô hơn điều kiện, nhưng bước kiểm lương vẫn không có việc gì để làm.
  - Bài đống chạy đúng và có hình dấu vết tốt, nhưng không nói đống thắng cái gì, dù mạch 5 đã chuẩn bị sẵn con số $T(q+1)/2$.
- **Còn thiếu sợi chỉ «đọc bao nhiêu khối».** Cả mạch chưa nối với chủ đề của bài là dữ liệu ngoài bộ nhớ.

---

## V. Chấm điểm

Mục Kể lại vẫn còn các chỗ «không rút ra được từ trang chiếu»: s07-00/10, s07-04/05b, s07-06/07, s07-08/09. Vì vậy «Ý đồ của mạch» và «Hiểu trực quan thuật toán» chưa đạt 9. Ý 3 còn hai chỗ phải tự bù: «thùng đầy» ở s07-05 và lý do «+1» ở s07-09b. Vì vậy «Liên kết ví dụ–toán» cũng chưa đạt 9, dù đã sát.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
