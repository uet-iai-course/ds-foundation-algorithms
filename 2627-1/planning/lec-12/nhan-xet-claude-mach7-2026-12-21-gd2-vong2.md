# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `471f385`; 14 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-21-gd2-vong1.md`.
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

Tôi đã đọc lần lượt 14 ảnh trong `trang/`, dùng `mach.md` để đọc chính xác công thức, và dùng `cac-mach-khac.md` để biết sinh viên đã học gì trước phần này. Những điều sinh viên đã có từ trước:

- **Mạch 3:** quy tắc tách nút B+-Tree (lá chia 2 | 2, nút trong chia 3 | 2, chuyển khóa thứ $\lceil(n+1)/2\rceil$).
- **Mạch 4:** $g$, $g_j$, các bất biến (I1)–(I3).
- **Mạch 5:** bitmap chính xác «lương từ 80 000» trên cùng 12 bản ghi, và bài «ít nhất k trong q» giải bằng cách trộn lần lượt, tốn tới $T(q+1)/2$ phép so.

Tôi đã tự chạy lại cả bốn bài. Mọi trạng thái trên trang đều đúng.

---

## I. Kể lại như sinh viên

### 1. Ý đồ của phần này

Em chạy tay bốn cấu trúc vừa học trên dữ liệu nhỏ: B+-Tree, băm mở rộng, bitmap và chỉ mục đảo. Sau mỗi bước em kiểm một **bất biến**. Trang mở đầu (lec12-s07-00) báo trước việc này: «kiểm bất biến sau mỗi bước». Trang cuối (lec12-s07-10) khép lại bằng bảng «bất biến, số kiểm». Phần này đi từ chia khóa theo thứ tự (cây), sang chia theo bit (băm), rồi sang kết hợp điều kiện bằng phép trên bit, và cuối cùng là đếm «ít nhất k» bằng đống.

Có ba điều em không tự kể lại được:

- Vì sao các bài này quan trọng với dữ liệu trên đĩa, tức mỗi cấu trúc giúp tránh đọc những khối nào. Điều này **không rút ra được từ trang chiếu** (lec12-s07-00, lec12-s07-10).
- Vì sao bài bitmap dùng bốn khoảng lương mà không dùng bitmap chính xác như ở mạch 5: **không rút ra được từ trang chiếu** (lec12-s07-06).
- Vì sao bài cuối phải dùng đống: **không rút ra được từ trang chiếu** (lec12-s07-08).

### 2. Các phương pháp

#### 2.1. Dựng B+-Tree bậc 4 (lec12-s07-01 → lec12-s07-03)

- **Ý tưởng:** lá giữ mọi khóa theo thứ tự, nút trong chỉ giữ mốc chỉ đường. Nút nào tràn thì tách đôi, và cây chỉ cao thêm ở gốc.
- **Các bước em làm:**
  1. Đưa 2, 3, 5 vào một lá. Thêm 7 thì lá có 4 khóa, quá 3. Em tách thành [2, 3] và [5, 7], chép 5 lên làm gốc.
  2. Thêm 11, 17 thì tách [5, 7] và [11, 17], chép 11 lên. Thêm 19, 23 thì tách tiếp, chép 19 lên. Gốc thành [5 | 11 | 19].
  3. Thêm 29 rồi 31 thì lá cuối tràn. Em tách thành [19, 23] và [29, 31], chép 29 lên. Hình ghi «chép 29»: 29 vẫn nằm ở lá.
  4. Gốc tạm [5 | 11 | 19 | 29] có 5 con, quá 4. Theo quy tắc «chuyển khóa thứ $t$» với $t = 3$, em giữ 3 con bên trái, 2 con bên phải, và đưa khóa thứ 3 là 19 lên gốc mới. 19 rời nút trong nhưng vẫn có mặt ở lá. Cây cao thêm 1, và mọi lá cùng xuống một mức.
  5. Chèn 9 vào lá [5, 7]. Chèn 10 thì lá [5, 7, 9] tách thành [5, 7] và [9, 10], cha nhận 9. Cha lúc này có 4 con, hình ghi «4 con: không tách», nên dừng. Chèn 8: vì 8 < 9 nên em đi nhánh [5, 9) và 8 vào lá [5, 7, 8].
- **Vì sao giải được:** các mốc chia khóa thành những khoảng liên tiếp, nên tìm một khóa chỉ cần đi đúng một nhánh. Tách nút giữ mọi lá cùng mức.
- **Chỗ còn vướng:** trên hình chặng «tách lá» (lec12-s07-02b), năm mũi tên của gốc tạm không đánh số $P_1$ đến $P_5$, và không có vạch cắt. Em phải tự đếm mũi tên để khớp với dòng $P_1, P_2, P_3 \mid P_4, P_5$. Vẫn kể lại được, nhưng tốn công.

#### 2.2. Băm mở rộng (lec12-s07-04 → lec12-s07-05b)

- **Ý tưởng:** đổi mỗi khóa thành 3 bit và tra bảng bằng $g$ bit đầu. Thùng đầy thì dùng thêm một bit để chia đôi thùng. Bảng chỉ nhân đôi khi thùng đầy đang có đúng một mục trỏ tới.
- **Các bước em làm:**
  1. Tính $x \bmod 8$ rồi viết thành 3 bit.
  2. Thêm 7 thì thùng duy nhất đầy, với $g_A = g = 0$. Em nhân đôi bảng thành $g = 1$: A(0) = [2, 3], B(1) = [5, 7].
  3. Thêm 17 thì A đầy và $g_A = g = 1$. Em nhân đôi thành $g = 2$: A(00) = [17], C(01) = [2, 3, 11].
  4. Thêm 19 thì C đầy. Hình đánh dấu «1» cạnh mục 01: C chỉ có 1 mục trỏ tới. Em nhân đôi thành $g = 3$ rồi tách C theo bit thứ ba (được gạch dưới): C = [2], D = [3, 11, 19].
  5. Thêm 23 vào B. Thêm 29 thì B đầy, nhưng B có 4 mục trỏ tới và «2 bit tự do». Em chỉ chia 4 mục đó thành 2 + 2: B = [5, 29], E = [7, 23].
  6. Thêm 31 vào E. Cộng số mục của các thùng: 2 + 1 + 1 + 2 + 2 = 8.
- **Vì sao giải được:** mỗi thùng giữ các khóa có chung tiền tố bit, nên tra bảng một lần là tới đúng thùng. Đặt «1» cạnh «4» ở hai khung đầu của lec12-s07-05b trả lời câu hỏi «khi nào nhân đôi».
- **Khác B+-Tree:** cây chia theo độ lớn của khóa, băm chia theo bit (3, 11, 19 nằm chung thùng D). Em tự nhận ra điều này, trang không nói.
- **Chỗ chưa rút ra được:** đề đặt quy ước «thùng đầy, $g_j = 3$: nối thùng tràn» nhưng trong bài không có lần nào xảy ra. Thùng tràn trông thế nào trong bài này **không rút ra được từ trang chiếu** (lec12-s07-04, lec12-s07-05b).

#### 2.3. Bitmap theo khoảng lương (lec12-s07-06, lec12-s07-07)

- **Ý tưởng:** mỗi khoảng lương là một hàng bit. AND với hàng Finance cho ra các ứng viên, rồi em kiểm lương thật, vì S4 rộng hơn điều kiện «từ 80».
- **Các bước em làm:** xếp 12 người vào S1–S4 (S2 rỗng). Lập hàng Finance (bản ghi 2, 9). Finance AND S4 còn bản ghi 2, 9. Đọc lương 90 và 80: cả hai đạt.
- **Vì sao đúng:** ai lương từ 80 trở lên cũng nằm trong S4, nên phép AND không bỏ sót ai.
- **Chỗ chưa rút ra được:**
  - Trong ví dụ, Finance = Finance AND S4 = kết quả, nên cả phép AND lẫn bước kiểm lương **không loại ai**. Trường hợp một người qua được AND rồi bị loại khi kiểm lương **không rút ra được từ trang chiếu** (lec12-s07-07).
  - Bước kiểm lương phải đọc bản ghi, tức tốn khối đĩa. Trang không nói điều này.

#### 2.4. Ít nhất k trong q từ khóa bằng đống (lec12-s07-08 → lec12-s07-09b)

- **Ý tưởng:** đặt mã đầu của mỗi danh sách vào một đống nhỏ nhất. Mỗi lượt lấy hết các phần tử mang mã nhỏ nhất và đếm xem bao nhiêu danh sách chứa mã đó.
- **Các bước em làm:**
  1. Vun đống từ (1, d), (1, c), (2, b).
  2. Lượt 1: lấy (1, d), đẩy (2, d); lấy (1, c), đẩy (3, c). Đếm 2, xuất tài liệu 1.
  3. Lượt 2: lấy (2, d), data hết; lấy (2, b), đẩy (3, b). Đếm 2, xuất 2.
  4. Lượt 3: lấy (3, c), (3, b). Đếm 2, xuất 3. Đống rỗng.
- **Vì sao đúng:** các danh sách tăng dần, nên mã nhỏ nhất $u$ ở đỉnh đống chắc chắn đang nằm ở đầu mọi danh sách còn chứa $u$. Lấy hết các phần tử bằng $u$ là đếm đủ.
- **Khác bài bitmap:** bitmap đòi mọi điều kiện cùng thỏa, bài này chỉ cần $k$ điều kiện.
- **Chỗ chưa rút ra được:**
  - Đề hỏi «thuật toán **hiệu quả**» mà không nói hiệu quả hơn cái gì. Mạch 5 đã có cách trộn lần lượt, tốn tới $T(q+1)/2$ phép so, nhưng trang không so hai cách. Vì sao phải dùng đống **không rút ra được từ trang chiếu** (lec12-s07-08, lec12-s07-09).
  - Vì sao viết $\log(q+1)$ chứ không phải $\log q$: **không rút ra được từ trang chiếu** (lec12-s07-09b).

### 3. Các công thức

| Công thức (trang) | Em kể lại bằng lời |
|---|---|
| $n = 4$; quy ước 3 \| 2 (s07-01) | Mỗi nút có tối đa 4 con. Nút trong bị tràn (5 con) thì chia 3 con bên trái, 2 con bên phải. |
| $t = \lceil(n+1)/2\rceil$ (s07-02); $t = \lceil(4+1)/2\rceil = 3$ (s07-02b) | Nút tràn có 5 con; chia đôi rồi làm tròn lên được 3, tức số con giữ ở nút trái. |
| $P_1, P_2, P_3 \mid P_4, P_5$ | Năm con trỏ của gốc tạm, vạch đứng là chỗ cắt. Hình không đánh số, nên em tự gán tên cho 5 mũi tên. |
| $K_t = K_3 = 19$ | Khóa nằm giữa $P_3$ và $P_4$ là 19, và khóa này được chuyển lên gốc. Trên hình, ô 19 ở chặng «tách lá» không được đánh dấu. |
| $h_i = 2 \to 3$ | Mức của mọi lá tăng từ 2 lên 3. Ngoặc «cao thêm 1» bao cả 5 lá. |
| $8 < 9$; $[5, 9)$, $[9, 11)$ (s07-03) | So 8 với mốc 9 để chọn nhánh trái của mốc. |
| $h(x) = x \bmod 8$, 3 bit; $g$, $g_j$ (s07-04) | Số dư khi chia 8, viết thành 3 bit. $g$ là số bit đầu dùng để tra bảng. $g_j$ không được giải thích trên đề, em phải nhớ lại mạch 4. |
| $g_j = g < 3 \Rightarrow 2^{g-g_j} = 1 \Rightarrow g \leftarrow g+1$ (s07-05) | Thùng chỉ có 1 mục trỏ tới mà bảng còn bit để dùng thì tăng $g$, tức nhân đôi bảng. Công thức thiếu điều kiện «thùng đầy». Ví dụ lúc chèn 5, ta cũng có $g_A = g = 0$, nhưng khi đó chỉ cần chèn thẳng. |
| $g_B = 1 < g = 3$; $2^{3-1} = 4 \to 2^{3-2} = 2$ (s07-05b) | B có 2 bit tự do nên có 4 mục. Sau khi tách, mỗi thùng có 2 mục. Khớp với nhãn «4», «2», «bit tự do» trên hình. |
| $2+1+1+2+2 = 8 = 2^3$ | Cộng số mục trỏ tới các thùng A, C, D, B, E, ra đủ 8 tổ hợp 3 bit. Đây là phép kiểm (I2). |
| Finance AND S4 (s07-07) | AND theo từng cột: giữ cột có bit 1 ở cả hai hàng. |
| $T = \sum_i \lvert L(x_i)\rvert$; $q = 3$, $k = 2$, $T = 6$ (s07-08) | Tổng số mã trong mọi danh sách; có 3 từ khóa, cần ít nhất 2. |
| $O(\log q)$, $O(q)$ | Chi phí một lần lấy hoặc chèn vào đống, và chi phí vun đống ban đầu. |
| $O(q) + O(T\log(q+1))$ (s07-09b) | (1) vun đống, (2) các lần lấy và đẩy, mỗi lần tốn cỡ log của kích thước đống. Lý do có «+1»: **không rút ra được từ trang chiếu**. |
| $6 + 3 = T + (T-q)$; $\lvert L(x_i)\rvert \ge 1$ | 6 lần lấy, mỗi mã một lần. 3 lần đẩy, vì $q$ mã đầu đã vào lúc vun đống (mỗi danh sách có ít nhất 1 mã). Khớp với hình: đẩy 2, 1, 0. |
| $90,\ 80 \ge 80$ (s07-10) | Lương của hai ứng viên đều đạt ngưỡng. |

---

## II. Đối chiếu với nhận xét lần trước

### Đã thực hiện

| Đề xuất trước | Bản hiện tại | Đánh giá |
|---|---|---|
| III.4: «khóa thứ $t$» thay cho «khóa giữa»; khôi phục $K_t = K_3 = 19$ | lec12-s07-02 ghi «chuyển khóa thứ $t = \lceil(n+1)/2\rceil$». lec12-s07-02b có lại ba dòng liên tiếp: $t$, chỗ cắt, $K_3 = 19$. | **Tốt.** Đã hết chỗ mơ hồ «khóa giữa». Hình vẫn chưa đánh số $P_i$ và chưa có vạch cắt, nên ba dòng công thức chưa chỉ được vào hình. |
| IV (s07-03): cha có tràn không, vì sao dừng | Thêm nhãn «4 con: không tách» cạnh nút [5 \| 9 \| 11], nhãn «tìm 8» với đường đi tô đậm, khoảng [5, 9), [9, 11), «tách ở (c)». | **Tốt.** Sinh viên kể được điểm dừng. Chưa vẽ trạng thái lá tạm [5, 7, 9, 10], nhưng không cấp bách. |
| III.1: ghi «1 mục» ở khung trước khi chèn 19 | lec12-s07-05b có ngoặc «1» cạnh mục 01, đối xứng với ngoặc «4» ở khung chèn 29. | **Khá.** Đã tương phản 1 với 4 bằng con số. Còn thiếu «0 bit tự do» (khung kia có «2 bit tự do») và nhãn thời điểm vẫn là «chèn 19: nhân đôi» trong khi hình vẽ trạng thái **trước** khi nhân đôi. |
| III.5: chú giải d/c/b; ghi «đếm 2, đẩy 2, xuất 1» ở lượt 1 | lec12-s07-09b có hàng chú giải riêng «d = data · c = clean · b = base · ↑ lấy ra · ↓ đẩy vào». Lượt 1 ghi «đếm 2, đẩy 2 … xuất 1», cùng dạng với lượt 2, 3. | **Tốt.** |
| IV: s07-00 báo trước chủ đề bất biến | lec12-s07-00: «… kiểm bất biến sau mỗi bước», thêm nhãn «bất biến». | **Đạt.** Hai đầu mạch đã khớp. Vẫn chưa nối với chi phí đọc đĩa. |
| IV: s07-10 thêm cột chỉ chỗ đã kiểm; sửa dòng 12.13 | Thêm cột «Số kiểm» có số cụ thể. Dòng 12.13 đổi thành «S4 chứa mọi lương từ 80». | **Khá.** Cột số làm trang tổng kết có nội dung. Nhưng dòng 12.11 vẫn chỉ ghi nhãn (I1)–(I3). Số kiểm ở dòng 12.15 ($6+3$) là đếm chi phí, không phải kiểm bất biến «đống giữ đầu mỗi danh sách». |

### Chưa thực hiện

- **lec12-s07-04, lec12-s07-05:** chưa có dòng «Nhắc lại» các nhánh xử lý thùng đầy. Công thức trên s07-05 vẫn thiếu «thùng đầy». Chưa có ca nối thùng tràn.
- **lec12-s07-06, lec12-s07-07:** chưa có trục lương, chưa có trường hợp có người bị loại.
- **lec12-s07-08, lec12-s07-09:** chưa nói «hiệu quả» là so với cách trộn lần lượt ở mạch 5. Nửa phải của s07-09 vẫn trống.
- **lec12-s07-09b:** $\log(q+1)$ chưa được giải thích. Bất biến vẫn ghi «đầu mỗi danh sách».
- Các câu chuyển giữa bốn bài: chưa có.

**Tóm lại:** vòng này làm tốt mục ưu tiên 3 (B+-Tree) và các chỉnh sửa nhỏ ở s07-03, s07-09b, s07-00, s07-10. Mục ưu tiên 1 chỉ làm được một phần. Mục ưu tiên 2 (vì sao cần đống) và 4 (bitmap có người bị loại) gần như chưa động tới. Đây cũng là hai chỗ còn ghi «không rút ra được».

---

## III. Những điểm cần sửa trước hết

### 1. lec12-s07-07 (và s07-06): cho bước kiểm lương có việc để làm, không cần thêm dữ liệu mới

Hiện tại bài bitmap là bài duy nhất mà thao tác chính không làm thay đổi gì. Có thể sửa ngay trên dữ liệu đang có:

- **Trên bảng s07-07:**
  - Tô cam hai ô của hàng S4 ở cột 7 (75) và cột 10 (72), chú thích «thuộc S4 nhưng dưới 80».
  - Thêm câu (b′): «Bỏ điều kiện Finance: S4 có 8 ứng viên {2, 4, 6, 7, 9, 10, 11, 12}; kiểm lương loại 7 và 10, còn {2, 4, 6, 9, 11, 12}.» Tập này đúng bằng hàng «lương từ 80 000» ở lec12-s05-02. Sinh viên thấy bitmap theo khoảng thô hơn bitmap chính xác ở chỗ nào, và thấy bước kiểm lương loại được người thật sự.
- **Trên s07-06:** thêm trục lương 40–100 có vạch ở 50, 60, 70, 80.
  - Đặt 12 chấm tròn đánh số bản ghi lên trục. Tô các vùng S1–S4.
  - Đánh dấu vùng 70–80 màu cam (chứa chấm 7 và chấm 10), ghi «S4 nhưng chưa đủ 80».
  - Ghi chú dưới trục: «4 bitmap phủ mọi ngưỡng, đổi lại phải kiểm phần dư».
- **Thêm một câu về chi phí:** «kiểm lương phải đọc khối của bản ghi 2, 9; phép AND không đọc khối nào». Câu này nối bài với chủ đề dữ liệu ngoài bộ nhớ.

### 2. lec12-s07-08, lec12-s07-09: nói rõ «hiệu quả» là so với cái gì

- **Trên s07-08,** ngay sau câu hỏi (a), thêm dòng:
  > Mạch 5: trộn lần lượt vào danh sách đếm tốn tới $T(q+1)/2$ phép so. Có cách nào để mỗi mã chỉ tốn cỡ $\log q$?
- **Dùng nửa phải đang trống của s07-09** cho một hình «ba con trỏ, một đống»:
  - Bên trái: ba danh sách data [1, 2], clean [1, 3], base [2, 3], mỗi danh sách có một mũi tên chỉ vào mã đầu chưa lấy.
  - Bên phải: đống chứa ba mã đó, đỉnh đống viền đậm.
  - Chú thích: «chỉ so các mã ở đầu, không so lại cả danh sách đếm».
- **Thêm một dòng số liệu,** vì ví dụ $q = 3$, $T = 6$ quá nhỏ để thấy khác biệt. Với $q = 100$, $T = 10^5$:
  - trộn lần lượt: $T(q+1)/2 \approx 5 \cdot 10^6$ phép so;
  - dùng đống: cỡ $2T\log_2 q \approx 1{,}4 \cdot 10^6$ phép so.

### 3. lec12-s07-09b: giải thích «+1», sửa bất biến, ghi rõ phần tử được đẩy

- Dưới ngoặc (2), ghi: «+1 để khi $q = 1$ mỗi lần lấy, đẩy vẫn tính 1 bước ($\log 1 = 0$)».
- Sửa bất biến thành:
  > Đống giữ đúng một **mã chưa lấy** đầu tiên của mỗi danh sách **còn phần tử**.

  Câu này cũng cho trang tổng kết một số kiểm thật, xem mục 6.
- Ở lượt 2, ghi «đẩy (3, b)» thay vì «đẩy 1», cùng dạng với «đẩy (3, c)» ở lượt 1. Hiện tại (3, b) chỉ xuất hiện ở hàng lượt 3, nên sinh viên phải đoán nó vào đống từ lúc nào.

### 4. lec12-s07-04, s07-05, s07-05b: đủ ba nhánh của sơ đồ chèn

- **s07-04:** thêm dòng Nhắc lại, giống trang B+-Tree đã làm:
  > **Nhắc lại:** còn chỗ thì chèn; đầy, $g_j < g$ thì tách thùng; đầy, $g_j = g < 3$ thì nhân đôi rồi tách; đầy, $g_j = 3$ thì nối thùng tràn. Tách xong thì thử chèn lại.
- **s07-05:** đổi công thức thành «thùng đầy, $g_j = g < 3 \Rightarrow \dots$».
- **s07-05b:**
  - Đổi nhãn hai khung đầu thành «trước 19 ($g = 2$): nhân đôi» và «trước 29 ($g = 3$): chỉ tách».
  - Dưới ngoặc «1» ghi «0 bit tự do: $2^{2-2} = 1$, cần 2 địa chỉ → nhân đôi».
  - Thêm một khung nhỏ «chèn tiếp 27»: $h(27) = 011$ dẫn tới D = [3, 11, 19], D đầy và $g_D = 3$. Vẽ thùng tràn [27] treo dưới D, bảng vẫn 8 mục, ghi «hết bit: nối tràn».

### 5. lec12-s07-02b: cho ba dòng công thức một chỗ trên hình để chỉ vào

Trong khung «tách lá»:

- đánh số năm mũi tên của gốc tạm từ 1 đến 5;
- kẻ vạch đứt giữa mũi tên 3 và 4, đi qua ô 19;
- ghi «$K_3$» trên ô 19 và tô nhạt ô này (hiện chỉ ô 29 được làm đậm).

Khi đó chuỗi «tính $t$ → cắt con trỏ → chọn khóa» khớp được từng bước với hình.

### 6. lec12-s07-10: làm cột «Số kiểm» thật sự kiểm bất biến

- **Dòng 12.11:** viết (I2) bằng lời: «thùng $j$ nhận $2^{g-g_j}$ mục». Giữ phép cộng $2+1+1+2+2 = 8$.
- **Dòng 12.15:** đổi số kiểm thành kiểm bất biến: «trước mỗi lượt, đống có đúng một mã của mỗi danh sách còn phần tử: d, c, b → d, b, c → c, b». Phép đếm $6 + 3$ chuyển sang một cột «chi phí» riêng hoặc bỏ đi.
- **Tùy chọn:** thêm một dòng kết nói mỗi cấu trúc tiết kiệm I/O ở đâu (cây đọc $h_i + 1$ khối; băm đọc 1 khối khi không tràn; bitmap chỉ đọc khối của các ứng viên).

### 7. Câu chuyển giữa các bài

- **Cuối s07-03:** «Cùng mười khóa: cây gom 3, 5, 7 theo độ lớn; băm lại gom 3, 11, 19 vì chung bit 011.»
- **Cuối s07-07:** «Ba điều kiện, cần thỏa 2: AND cả ba danh sách cho tập rỗng, nhưng kết quả đúng là {1, 2, 3}. Phải đếm, không chỉ AND.»

### Chi tiết nhỏ

Kiểu chữ in hoa ở tiêu đề đổi «(a)» thành «(A)» và «(b)–(d)» thành «(B)–(D)» (lec12-s07-02, lec12-s07-03). Ở bài băm ngay sau đó, A và B là tên thùng, nên dễ gây nhầm. Nên giữ chữ thường cho phần nhãn câu hỏi.

---

## IV. Thứ tự ưu tiên

1. **lec12-s07-07, s07-06:** dùng hai ô 72, 75 để bước kiểm lương loại được người, thêm trục lương.
2. **lec12-s07-08, s07-09:** so sánh với cách trộn lần lượt ở mạch 5, vẽ hình «ba con trỏ, một đống».
3. **lec12-s07-09b:** giải thích $\log(q+1)$, sửa bất biến, ghi «đẩy (3, b)».
4. **lec12-s07-04, s07-05, s07-05b:** dòng Nhắc lại, thêm «đầy» vào công thức, nhãn «trước 19», khung nối tràn 27.
5. **lec12-s07-02b:** đánh số $P_i$, vạch cắt, ghi $K_3$ trên hình.
6. **lec12-s07-10** và các câu chuyển.

**Nhận định chung.** Bài B+-Tree giờ đã kể lại trọn vẹn được: quy tắc, công thức và hình ăn khớp, kể cả điểm dừng ở câu (c). Bài băm đã có phép tương phản 1 / 4, nhưng chưa dùng tới quy ước nối thùng tràn mà chính đề nêu ra. Hai bài sau vẫn yếu hơn hẳn:

- ví dụ bitmap không loại ai, nên bước quan trọng nhất của bài không có việc gì để làm;
- bài đống không nói vì sao cần đống, trong khi mạch 5 đã chuẩn bị sẵn con số $T(q+1)/2$ để so.

---

## V. Chấm điểm

Mục Kể lại vẫn còn những chỗ «không rút ra được từ trang chiếu» (s07-00/10, s07-04/05b, s07-06/07, s07-08/09). Ý 3 vẫn còn chỗ $\log(q+1)$. Vì vậy ba tiêu chí có điều kiện chưa thể đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
