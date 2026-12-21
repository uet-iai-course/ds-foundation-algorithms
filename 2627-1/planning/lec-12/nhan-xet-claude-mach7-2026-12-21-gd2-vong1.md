# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `96006cd`; 14 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach7-2026-12-21-vong5.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Tôi đã đọc 14 ảnh trong `trang/`, dùng `mach.md` để đọc chính xác công thức và `cac-mach-khac.md` để biết sinh viên đã học gì trước đó. Ký hiệu $g$, $g_j$, (I1)–(I3), $h_i$, $\lceil(n+1)/2\rceil$ và quy tắc chia 3 | 2 đã có ở mạch 3–4. Bài «ít nhất k trong q» đã được giải ở mạch 5 bằng cách trộn lần lượt, tốn tới $T(q+1)/2$ phép so. Tôi đã tự chạy lại cả bốn bài. Mọi trạng thái trên trang đều đúng.

---

## I. Kể lại như sinh viên

### 1. Ý đồ của phần này

Em chạy tay bốn cấu trúc đã học: chèn khóa vào B+-Tree, chèn khóa vào bảng băm mở rộng, kết hợp bitmap, và trộn danh sách đảo bằng đống. Sau mỗi bước em kiểm xem cấu trúc có còn đúng không. Trang tổng kết (lec12-s07-10) cho em biết sợi chỉ chung là **bất biến**: mỗi bước giữ bất biến thì cấu trúc và kết quả vẫn đúng.

Có hai điều em không biết từ trang mở đầu. Thứ nhất, vì sao bốn bài này quan trọng với dữ liệu nằm trên đĩa: mỗi cấu trúc giúp tránh đọc những khối nào. Thứ hai, ngay từ đầu, bài tập này muốn em kiểm điều gì. Hai điều này **không rút ra được từ trang chiếu** (lec12-s07-00). Trang mở đầu chỉ liệt kê bốn thao tác và không báo trước chủ đề bất biến mà trang cuối dùng để kết luận.

### 2. Các phương pháp

#### 2.1. Dựng B+-Tree bậc 4 (lec12-s07-01 → lec12-s07-03)

- **Ý tưởng:** lá giữ mọi khóa theo thứ tự. Nút trong chỉ giữ mốc để chỉ đường. Nút nào tràn thì tách, và cây chỉ cao lên ở gốc.
- **Các bước em làm:**
  1. Đưa 2, 3, 5 vào một lá.
  2. Thêm 7 thì lá có 4 khóa, quá 3. Em tách thành [2, 3] và [5, 7], chép 5 lên làm gốc.
  3. Thêm 11, 17 thì lá phải tách thành [5, 7] và [11, 17], 11 lên gốc. Thêm 19, 23 thì tách tiếp, 19 lên gốc. Gốc lúc này là [5 | 11 | 19].
  4. Thêm 29 rồi 31 thì lá cuối [19, 23, 29] tràn. Em tách thành [19, 23] và [29, 31], chép 29 lên. Trên hình: 29 vẫn ở lá.
  5. Gốc tạm [5 | 11 | 19 | 29] có 5 con, quá 4. Em chia 3 con trái, 2 con phải. 19 rời nút trong, lên gốc mới. Cây cao thêm 1 và mọi lá cùng xuống một mức.
  6. Chèn 9 vào [5, 7]. Chèn 10 thì lá [5, 7, 9] tách thành [5, 7] và [9, 10], cha nhận 9. Chèn 8: vì 8 < 9 nên em đi nhánh [5, 9) và vào [5, 7, 8].
- **Vì sao giải được:** các mốc chia khóa thành các khoảng liên tiếp, nên tìm khóa chỉ cần đi đúng một nhánh. Tách nút giữ mọi lá cùng mức. Hình ba chặng ở lec12-s07-02b cho em thấy rất rõ điều này.
- **Chỗ chưa rút ra được:**
  - Câu «tách nút trong chuyển **khóa giữa**» khi nút có 4 khóa 5, 11, 19, 29 thì «giữa» là 11 hay 19? Em chỉ biết là 19 vì nhìn hình. Quy tắc «khóa thứ $t$» **không rút ra được từ trang chiếu** (lec12-s07-02, lec12-s07-02b).
  - Ở câu (c), sau khi cha nhận 9 thì cha có tràn không, vì sao dừng ở đó: **không rút ra được từ trang chiếu** (lec12-s07-03). Em phải tự đếm và thấy cha có 4 con.
  - Quy tắc chia lá 2 | 2 không ghi trên đề (lec12-s07-01). Em phải nhớ lại từ mạch 3.

#### 2.2. Băm mở rộng (lec12-s07-04 → lec12-s07-05b)

- **Ý tưởng:** đổi mỗi khóa thành 3 bit và tra bảng bằng $g$ bit đầu. Thùng đầy thì đọc thêm một bit để chia đôi. Chỉ khi thùng đã «dùng hết» địa chỉ của nó thì mới nhân đôi bảng.
- **Các bước em làm:**
  1. Tính $x \bmod 8$ rồi viết thành 3 bit.
  2. Thêm 7 thì thùng duy nhất đầy, và độ sâu của nó bằng $g = 0$. Em nhân đôi bảng thành $g = 1$, được A(0) = [2, 3] và B(1) = [5, 7].
  3. Thêm 11 vào A. Thêm 17 thì A đầy và $g_A = g$. Em nhân đôi thành $g = 2$: A(00) = [17], C(01) = [2, 3, 11], còn B nhận hai mục 10, 11.
  4. Thêm 19 (011) thì C đầy, $g_C = g = 2$. Em nhân đôi thành $g = 3$ và tách C thành C(010) = [2] và D(011) = [3, 11, 19]. Bit mới được gạch dưới trên bảng.
  5. Thêm 23 vào B. Thêm 29 thì B đầy, nhưng B đang có 4 mục trỏ tới. Em chỉ chia 4 mục đó thành 2 + 2, không nhân đôi: B = [5, 29], E = [7, 23].
  6. Thêm 31 vào E. Cộng số mục của các thùng được 8, đúng $2^3$.
- **Vì sao giải được:** khóa được phân nhóm theo tiền tố mã băm, nên tra bảng một lần là tới đúng thùng. Hình «chèn 19: nhân đôi» đặt cạnh «chèn 29: chỉ tách» trả lời câu «khi nào nhân đôi»: C chỉ có 1 mục trỏ tới, còn B có 4.
- **Khác B+-Tree:** cây chia theo độ lớn của khóa, còn băm chia theo bit. Ví dụ 3, 11, 19 nằm chung thùng D. Điều này em tự nhận ra, trang không nói.
- **Chỗ chưa rút ra được:**
  - Đề đặt quy ước «thùng đầy, $g_j = 3$: nối thùng tràn», nhưng trong lời giải trường hợp này không xảy ra lần nào. Thùng tràn trông thế nào trong bài này: **không rút ra được từ trang chiếu** (lec12-s07-04, lec12-s07-05b).
  - Khung «chèn 19: nhân đôi» thực ra vẽ trạng thái **trước** khi nhân đôi, và không ghi «1 mục, 0 bit tự do» như khung bên cạnh ghi «4 mục, 2 bit tự do». Em phải tự đếm mũi tên. Bảng sau khi nhân đôi (8 mục) thì chỉ thấy ở khung sau, lúc 23 đã vào B. Lý do «một mục thì không đủ địa chỉ để phân biệt hai thùng» **không rút ra được từ trang chiếu** (lec12-s07-05b).

#### 2.3. Bitmap theo khoảng lương (lec12-s07-06, lec12-s07-07)

- **Ý tưởng:** mỗi khoảng lương là một hàng bit. Em AND với hàng Finance để có ứng viên, rồi kiểm lương thật vì S4 thô hơn điều kiện «từ 80».
- **Các bước em làm:** xếp 12 người vào S1–S4 (S2 rỗng). Lập hàng Finance (2, 9). Lấy Finance AND S4 thì còn 2, 9. Đọc lương 90 và 80: cả hai đạt.
- **Vì sao đúng:** ai lương từ 80 cũng thuộc S4, nên phép AND không bỏ sót ai. S4 có cả người dưới 80, nên phải kiểm lương.
- **Khác bài trước:** đây là kết hợp nhiều điều kiện trên một tập bản ghi, không còn là tìm một khóa.
- **Chỗ chưa rút ra được:** trong ví dụ này, phép AND và bước kiểm lương **không loại ai cả**: Finance = Finance AND S4 = kết quả. Trường hợp một người qua được AND mà bị loại khi kiểm lương **không rút ra được từ trang chiếu** (lec12-s07-07).

#### 2.4. Ít nhất k trong q từ khóa bằng đống (lec12-s07-08 → lec12-s07-09b)

- **Ý tưởng:** đặt mã đầu của mỗi danh sách vào một đống nhỏ nhất. Lần nào em cũng lấy hết các phần tử bằng mã nhỏ nhất và đếm xem có bao nhiêu danh sách chứa mã đó.
- **Các bước em làm:**
  1. Vun đống từ (1, d), (1, c), (2, b).
  2. Lấy (1, d), đẩy (2, d). Đỉnh vẫn là 1, nên lấy (1, c), đẩy (3, c). Đếm được 2, xuất tài liệu 1.
  3. Lượt 2: lấy (2, d) thì data hết; lấy (2, b), đẩy (3, b). Đếm 2, xuất 2.
  4. Lượt 3: lấy (3, c), (3, b). Đếm 2, xuất 3. Đống rỗng.
- **Vì sao đúng:** các danh sách tăng, nên mã nhỏ nhất $u$ chắc chắn đang nằm ở đầu mọi danh sách còn chứa $u$. Lấy hết các đầu bằng $u$ là đếm đủ.
- **Khác bài trước:** bitmap đòi mọi điều kiện cùng thỏa, bài này chỉ cần $k$ điều kiện thỏa.
- **Chỗ chưa rút ra được:**
  - Đề hỏi «thuật toán **hiệu quả**», nhưng hiệu quả hơn cái gì? Mạch 5 đã có cách trộn lần lượt, tốn tới $T(q+1)/2$ phép so. Trang không so sánh hai cách, nên vì sao phải dùng đống **không rút ra được từ trang chiếu** (lec12-s07-08, lec12-s07-09).
  - Vì sao viết $\log(q+1)$ chứ không phải $\log q$: **không rút ra được từ trang chiếu** (lec12-s07-09b).

### 3. Các công thức

| Công thức (trang) | Em kể lại bằng lời |
|---|---|
| $n = 4$; quy ước 3 \| 2 (s07-01) | Mỗi nút có tối đa 4 con trỏ. Nút trong bị tràn (5 con) thì chia 3 con trái, 2 con phải. |
| $t = \lceil(4+1)/2\rceil = 3$ (s07-02b) | Số con sau khi tràn là 5. Em chia đôi rồi làm tròn lên, được 3 con giữ ở nút trái. |
| $P_1, P_2, P_3 \mid P_4, P_5$ | Năm con trỏ của gốc tạm, vạch đứng là chỗ cắt. Trên hình, các con trỏ không được đánh số $P_i$, nên em tự đặt tên cho 5 mũi tên. Trang cũng không nói khóa nằm giữa $P_3$ và $P_4$ là khóa được chuyển lên. Bản trước có $K_t = K_3 = 19$, bản này đã bỏ. |
| $h_i = 2 \to 3$ | Mức của lá tăng từ 2 lên 3. Ngoặc «cao thêm 1» bao cả 5 lá, cho thấy mọi lá xuống cùng một mức. |
| $8 < 9$; $[5, 9)$, $[9, 11)$ (s07-03) | So 8 với mốc 9 để chọn nhánh trái của mốc. |
| $h(x) = x \bmod 8$, 3 bit; $g$ (s07-04) | Số dư khi chia 8, viết thành 3 bit. $g$ là số bit đầu dùng để tra bảng (trang ghi «tra $g$ bit đầu»). Riêng $g_j$ không được giải thích trên đề, em phải nhớ lại mạch 4. |
| $g_j = g < 3 \Rightarrow 2^{g-g_j} = 1 \Rightarrow g \leftarrow g+1$ (s07-05) | Thùng chỉ có 1 mục trỏ tới mà bảng vẫn còn bit để dùng, thì em tăng $g$ (nhân đôi). Công thức thiếu điều kiện «thùng đầy». Ví dụ trước khi chèn 5, ta cũng có $g_A = g = 0$, nhưng chỉ cần chèn thẳng. |
| $g_B = 1 < g = 3$; $2^{3-1} = 4 \to 2^{3-2} = 2$ (s07-05b) | Bảng đọc 3 bit, còn B chỉ cố định 1 bit, nên dư 2 bit tự do và B có 4 mục. Sau khi tách, mỗi thùng cố định 2 bit và nhận 2 mục. Hình có khoanh bit, ghi «4», «2 bit tự do» nên khớp với công thức. |
| $2+1+1+2+2 = 8 = 2^3$ | Cộng số mục trỏ tới A, C, D, B, E, ra đủ 8 tổ hợp 3 bit. Đây là cách kiểm (I2). |
| S1–S4; Finance AND S4 (s07-06/07) | Bốn khoảng lương. AND theo từng cột: giữ cột có bit 1 ở cả hai hàng. |
| $T = \sum_i \lvert L(x_i)\rvert$; $q$, $k$; $1 \le k \le q$ (s07-08) | Tổng số ô của các danh sách (6). Có 3 từ khóa, cần ít nhất 2. Ngưỡng nằm từ 1 đến $q$. |
| $O(\log q)$, $O(q)$ | Chi phí một lần lấy hoặc chèn vào đống, và chi phí vun đống ban đầu. |
| $O(q) + O(T\log(q+1))$ (s07-09b) | Phần (1) là vun đống, phần (2) là các lần lấy và đẩy, mỗi lần tốn cỡ log của kích thước đống. Lý do có «+1» không rút ra được từ trang. |
| $6 + 3 = T + (T - q)$, $\lvert L(x_i)\rvert \ge 1$ | 6 lần lấy, mỗi phần tử một lần. 3 lần đẩy bổ sung, vì $q$ phần tử đầu đã vào lúc vun đống. Em khớp được với hình: đẩy 2, 1, 0. Ở lượt 1, hình không ghi «đẩy 2» trong khi lượt 2, 3 có ghi «đẩy 1/0». |

---

## II. Đối chiếu với nhận xét lần trước

### Đã thực hiện

| Đề xuất trước | Bản hiện tại | Mức độ |
|---|---|---|
| III.2 / IV.2: tách riêng trạng thái chèn 31; phân biệt **chép** với **chuyển**; «19 vẫn ở lá» | Thêm hẳn trang **lec12-s07-02b** với hình ba chặng: trước → tách lá (gốc tạm viền đậm, «5 con», «chép 29») → tách gốc («chuyển 19», «19 vẫn ở lá», ngoặc «cao thêm 1»). Thêm hai câu chữ: «29 chép lên cha, vẫn ở lá; lá giữ mọi khóa» và «nút trong chỉ giữ mốc». | **Tốt.** Đây là cải tiến rõ nhất của vòng này. Sinh viên giờ kể lại được lần tràn dây chuyền. Còn thiếu: chặng tách lá đầu tiên (chèn 7) và cây sau mỗi lần tách. Đã bỏ mất $K_t = K_3 = 19$, xem mục III. |
| IV.2: ghi quy ước chia nút trong ngay trên đề | lec12-s07-01: «Quy ước: nút trong tách 3 \| 2 con trỏ». | Đạt một phần. Chưa có quy ước tách lá 2 \| 2 và chưa có cây mẫu. |
| IV.3: đặt cạnh nhau «vì sao chèn 19 nhân đôi, chèn 29 thì không» | lec12-s07-05b có ba khung: «chèn 19: nhân đôi» / «chèn 29: chỉ tách» / «sau 29». Khung đầu ghi $h(19) = 011$, $g = 2$, C đầy viền đậm. | **Khá.** Bố cục đúng ý, nhưng khung đầu thiếu chú thích đếm mục («1 mục, 0 bit tự do») tương ứng với «4», «2 bit tự do» ở khung giữa. Vì vậy hai khung chưa thật sự tương phản bằng con số. |
| Làm rõ bit mới khi tách | lec12-s07-05: gạch dưới bit thứ ba ở C (01<u>0</u>), D (01<u>1</u>). | Tốt, chi tiết nhỏ. |
| V.4: trang tổng kết chung | Thêm **lec12-s07-10** «Bất biến được kiểm»: bảng bài / bước chạy tay / bất biến, kèm kết luận. | Đạt một phần. Trang có mặt và gom được cả mạch về một chủ đề. Nhưng cột «bất biến» chủ yếu là nhãn ((I1)–(I3), «bit $j$ ứng bản ghi $j$»), chưa chỉ ra **chỗ nào trong lời giải đã kiểm**. Trang mở đầu s07-00 cũng chưa báo trước chủ đề này. |
| IV.5: trường hợp biên $q = 1$ | Đổi thành $O(T\log(q+1))$. | Đúng về toán và gọn, nhưng không giải thích. Sinh viên sẽ thấy «+1» như một chi tiết lạ. |
| IV.2 (s07-03): làm rõ lá tách ở (c) | Thêm nhãn «tách ở (c)» dưới lá [9, 10]. | Tối thiểu. Chưa có trạng thái lá 4 khóa [5, 7, 9, 10]. |

### Chưa thực hiện

- **lec12-s07-00:** chưa có câu hỏi xuyên suốt, chưa nối với dữ liệu ngoài bộ nhớ, chưa báo trước chủ đề «bất biến».
- **lec12-s07-04 / s07-05:** chưa có dòng «Nhắc lại» các trường hợp xử lý thùng đầy (trang B+ thì có). Công thức trên s07-05 vẫn thiếu tiền đề «thùng đầy». Chưa có ví dụ nối thùng tràn (chèn 27). Vẫn vẽ sẵn 31 nét đứt trong khung «sau 29».
- **lec12-s07-06 / s07-07:** chưa có trục lương, chưa có biến thể có người bị loại. Ví dụ vẫn không phân biệt được ba tập Finance, ứng viên và kết quả.
- **lec12-s07-08 / s07-09:** chưa giải thích vì sao cần đống, chưa chuyển lượt 1 sang nửa trống của s07-09.
- **lec12-s07-09b:** bất biến vẫn ghi «đầu mỗi danh sách», chưa sửa thành «đầu **chưa lấy** của mỗi danh sách **còn phần tử**». Chú giải d/c/b vẫn đặt trên đầu cột như thể mỗi cột thuộc một danh sách cố định.
- Các câu chuyển giữa bài: chưa có.

---

## III. Những điểm cần sửa trước hết

### 1. lec12-s07-05b (và s07-05): làm cho hai quyết định «nhân đôi / chỉ tách» tương phản bằng con số

- Sửa nhãn ba khung cho nhất quán thời điểm: «**trước** 19 ($g = 2$)», «**trước** 29 ($g = 3$)», «sau 29».
- Dưới C ở khung 1, ghi như khung 2 đang làm:
  - «1 mục (01), 0 bit tự do: $2^{2-2} = 1$»;
  - thêm một mũi tên nhỏ sang hai ô 010, 011 tô nhạt, ghi «cần 2 địa chỉ → nhân đôi».
- Lúc đó công thức $g_j = g < 3 \Rightarrow 2^{g-g_j} = 1 \Rightarrow g \leftarrow g+1$ của s07-05 có chỗ để chỉ vào. Trong công thức, thêm «C đầy,» vào đầu cho khớp với câu «B đầy và $g_B < g$» ở s07-05b.
- Để ô thứ ba của E trống trong khung «sau 29». Thêm khung nhỏ thứ tư «sau 31, thêm 27»:
  - 27 có $h = 011$, đi tới D = [3, 11, 19], D đầy và $g_D = 3$;
  - vẽ thùng tràn [27] nối dưới D bằng mũi tên, bảng giữ nguyên 8 mục, ghi «hết bit: nối tràn».
- Như vậy bài tập dùng tới quy ước mà chính đề đã nêu, và sinh viên thấy đủ ba nhánh của sơ đồ chèn ở mạch 4.

### 2. lec12-s07-04: thêm một dòng «Nhắc lại» như trang B+-Tree

> **Nhắc lại:** còn chỗ thì chèn; đầy, $g_j < g$ thì tách thùng; đầy, $g_j = g < 3$ thì nhân đôi rồi tách; đầy, $g_j = 3$ thì nối thùng tràn. Sau mỗi lần tách, thử lại.

Chỉ một dòng, nhưng nó sửa được phản ví dụ «chèn 5» và cho sinh viên một quy tắc tự chạy được.

### 3. lec12-s07-08 / s07-09: nói rõ «hiệu quả» là so với cái gì

- Trên s07-08, thay hoặc bổ sung dòng «Nhắc lại»:

  > Mạch 5: trộn lần lượt từng danh sách vào danh sách đếm tốn tới $T(q+1)/2$ phép so. Có cách nào để mỗi phần tử chỉ tốn cỡ $\log q$?

- Thêm một phép tính bằng số, vì ví dụ $q = 3$, $T = 6$ quá nhỏ để thấy khác biệt. Với $q = 100$ danh sách, mỗi danh sách 1 000 mã, ta có $T = 10^5$:
  - trộn lần lượt: $T(q+1)/2 \approx 5 \cdot 10^6$ phép so;
  - dùng đống: cỡ $T\log_2 q \approx 10^5 \cdot 7 = 7 \cdot 10^5$.
- Nửa phải đang trống của s07-09 là chỗ hợp lý để đặt phép so sánh này, hoặc đặt lượt 1 phóng to như đã đề xuất lần trước.

### 4. lec12-s07-02 / s07-02b: khôi phục quy tắc chọn khóa chuyển lên

- Câu «tách nút trong chuyển **khóa giữa**» là mơ hồ khi nút có 4 khóa. Nên sửa thành «chuyển **khóa thứ $t$**», tức khóa ngăn $P_t$ và $P_{t+1}$.
- Trên hình chặng «tách lá» của s07-02b:
  - đánh số 5 mũi tên của gốc tạm từ $P_1$ đến $P_5$;
  - kẻ vạch giữa $P_3$ và $P_4$;
  - ghi dưới ô 19 «$K_3$».
- Thêm một dòng công thức $K_t = K_3 = 19$ dưới $P_1, P_2, P_3 \mid P_4, P_5$. Ba dòng công thức khi đó nối thành một chuỗi: tính $t$ → cắt con trỏ → chọn khóa.

### 5. lec12-s07-09b: giải thích $\log(q+1)$ và sửa bất biến

- Ghi chú dưới ngoặc (2): «+1 để khi $q = 1$ mỗi lần lấy, đẩy vẫn tính 1 bước ($\log 1 = 0$)».
- Sửa bất biến thành:

  > Đống giữ đúng một **đầu chưa lấy** của mỗi danh sách còn phần tử; mọi danh sách tăng, nên đỉnh $u$ nằm ở đầu mọi danh sách còn chứa $u$.

- Trên hình:
  - chuyển «d = data, c = clean, b = base» sang chú giải ở góc, thêm «ô viền đậm = đỉnh đống»;
  - ở lượt 1, ghi «đếm 2, đẩy 2, xuất 1» cho đồng dạng với lượt 2, 3.

---

## IV. Đề xuất trực quan hơn theo cụm trang

### lec12-s07-00 và lec12-s07-10: hai đầu của mạch phải khớp nhau

- **s07-00:** thêm một dòng nhiệm vụ:

  > Mỗi bài: chạy tay, rồi chỉ ra bất biến nào giữ cấu trúc đúng, và nhờ đó tra cứu tránh đọc những khối nào.

- **s07-10:** thêm cột «Kiểm ở đâu», với số liệu cụ thể:

  | Bài | Kiểm ở đâu |
  |---|---|
  | 12.9 | $h_i = 2 \to 3$, cả 5 lá xuống cùng mức (s07-02b) |
  | 12.11 | $2+1+1+2+2 = 8 = 2^3$ (s07-05b) |
  | 12.13 | S4 chứa mọi lương ≥ 80, nên AND không bỏ sót; kiểm lương loại phần dư (s07-07) |
  | 12.15 | 6 lần lấy + 3 lần đẩy (s07-09b) |

- Ở dòng 12.11, viết rõ bằng lời ít nhất (I2) «$2^{g-g_j}$ mục trỏ tới thùng $j$», thay vì chỉ ghi nhãn (I1)–(I3).
- Ở dòng 12.13, nên ghi bất biến thật sự dùng để giải bài: S4 ⊇ {lương ≥ 80}. Dòng hiện tại ghi quy ước đánh số «bit $j$ ứng bản ghi $j$».

### lec12-s07-03: chặng (c) và điểm dừng

Vẽ một dải nhỏ phía trên cây:

1. Lá [5, 7, 9] nhận 10 thành [5, 7, 9, 10], viền đỏ, ghi «4 > 3».
2. Tách thành [5, 7] và [9, 10], chép 9 lên.
3. Cha [5 | 9 | 11] có 4 con ≤ 4, ghi «dừng».

Kết thúc bằng câu hỏi: «Tìm 9 thì đi nhánh nào?» Đáp án là [9, 11), để kiểm dấu bằng tại mốc.

### lec12-s07-06 / s07-07: cho bước kiểm lương có việc để làm

- **s07-06:** thêm trục lương với các vạch 50, 60, 70, 80. Tô vùng 70–80 màu cam, ghi «thuộc S4 nhưng chưa đủ». Đặt 72 (bản ghi 10) và 75 (bản ghi 7) vào vùng cam.
- **s07-07:** thêm biến thể Finance = {2, 5, 9, 10}:
  - Finance AND S4 = {2, 9, 10}; bản ghi 5 (lương 60) bị loại ở bước AND;
  - kiểm lương: bản ghi 10 (72) bị gạch, còn {2, 9};
  - vẽ thành chuỗi ba tập có mũi tên, gạch bỏ trên chính các cột của bảng.
- Thêm một câu nối với chi phí I/O: «bitmap thu hẹp từ 12 bản ghi xuống 3 bản ghi cần đọc».

### Câu chuyển giữa các bài (cuối s07-03, s07-05b, s07-07)

- **s07-03 → s07-04:** «Cùng mười khóa: 11 vào nhóm [5, 7] trong cây (vì 11 > 5), nhưng vào nhóm [2, 3] trong băm (bit đầu là 0).» Có thể vẽ hai khung nhỏ cạnh nhau.
- **s07-07 → s07-08:** «Ba điều kiện, cần thỏa 2: $\{1,2\} \cap \{1,3\} \cap \{2,3\} = \varnothing$, trong khi kết quả đúng là $\{1, 2, 3\}$. Phép AND không đủ, phải đếm.»

---

## V. Thứ tự ưu tiên

1. **lec12-s07-05b, s07-05, s07-04:** chú thích «1 mục» cho khung trước 19, sửa nhãn thời điểm, thêm «đầy» vào công thức, thêm dòng «Nhắc lại», thêm ca 27 nối tràn.
2. **lec12-s07-08, s07-09, s07-09b:** so sánh với cách trộn lần lượt ở mạch 5, giải thích $\log(q+1)$, sửa bất biến và chú giải.
3. **lec12-s07-02, s07-02b:** «khóa thứ $t$», đánh số $P_i$, khôi phục $K_3 = 19$.
4. **lec12-s07-07:** biến thể có người bị loại.
5. **lec12-s07-00 ↔ s07-10:** khớp hai đầu mạch, thêm cột «Kiểm ở đâu».

**Nhận định chung.** Vòng này có ba cải tiến thật:

- hình ba chặng chèn 31 (s07-02b) đã biến chỗ khó nhất của bài B+-Tree thành một chuỗi kể lại được;
- bố cục «nhân đôi / chỉ tách» (s07-05b) đặt đúng câu hỏi;
- trang tổng kết (s07-10) đã cho cả mạch một điểm kết.

Ba chỗ vẫn khiến sinh viên chỉ kiểm được đáp án mà chưa tự chạy được:

- khung «trước 19» chưa có con số «1 mục»;
- ví dụ bitmap không loại ai;
- bài đống không nói vì sao cần đống.

---

## VI. Chấm điểm

Các phần «không rút ra được từ trang chiếu» vẫn còn ở mục Kể lại (s07-00, s07-05b, s07-07, s07-08/09, s07-09b) và ở ý 3 ($\log(q+1)$, khóa thứ $t$). Vì vậy ba tiêu chí có điều kiện chưa đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
