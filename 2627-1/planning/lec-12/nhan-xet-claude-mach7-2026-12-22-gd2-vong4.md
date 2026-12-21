# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `0df0fbf`; 14 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-21-gd2-vong3.md`.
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
# Nhận xét bản sau chỉnh sửa: mạch 7 «Bài tập trên lớp» (Bài 12)

Tôi đã đọc 14 ảnh trong `trang/` theo thứ tự trình chiếu, dùng `mach.md` để đọc chính xác công thức, và dùng `cac-mach-khac.md` để biết sinh viên đã học gì trước phần này. Sinh viên đã có:
- quy tắc tách nút B+-Tree (mạch 3);
- $g$, $g_j$, các bất biến (I1)–(I3) và nhánh nối thùng tràn của băm mở rộng (mạch 4);
- bitmap «lương từ 80 000» trên cùng 12 bản ghi, kèm câu «lấy tên đọc khối 2, 4, chậm hơn quét cả 4 khối» (s05-03);
- cách trộn lần lượt cho bài «ít nhất k trong q», tốn tới $T(q+1)/2$ phép so (s05-10).

Tôi đã chạy lại cả bốn bài và thấy các trạng thái trên trang đều đúng:
- **B+-Tree:** cây sau 10 khóa, và sau các câu (b), (c), (d).
- **Băm mở rộng:** mã băm 3 bit; các lần nhân đôi khi chèn 7, 17, 19; lần chỉ tách khi chèn 29; cấu trúc sau khi chèn 31.
- **Bitmap:** các hàng S1–S4 và hàng Finance AND S4.
- **Đống:** dấu vết gồm 6 lần lấy ra, 3 lần đẩy vào.

---

## I. Kể lại như sinh viên

### 1. Ý đồ của phần này

Em chạy tay bốn cấu trúc vừa học trên dữ liệu nhỏ: B+-Tree, băm mở rộng, bitmap, chỉ mục đảo. Sau mỗi bước em kiểm một **bất biến**. Trang mở đầu báo trước «kiểm bất biến sau mỗi bước» (lec12-s07-00), và trang cuối gom lại thành bảng «bất biến, số kiểm» (lec12-s07-10).

Phần này đi qua bốn bài theo thứ tự:
1. gom khóa theo độ lớn (cây);
2. gom theo bit đầu của mã băm (băm);
3. lọc hai điều kiện bằng phép AND trên bit;
4. đếm «ít nhất k» bằng một đống.

Có ba chỗ em vẫn chưa kể lại được:
- **Bốn bài này giúp đọc ít khối hơn thế nào.** Chủ đề của cả bài là dữ liệu ngoài bộ nhớ, nhưng trên cả mạch chỉ có một câu về đọc khối, ở s07-07. Trang mở đầu và bảng tổng kết không nhắc tới đĩa: **không rút ra được từ trang chiếu** (lec12-s07-00, lec12-s07-10).
- **Vì sao bài bitmap dùng bốn khoảng lương,** trong khi mạch 5 đã có bitmap «lương từ 80 000» chính xác: **không rút ra được từ trang chiếu** (lec12-s07-06).
- **Vì sao bài cuối dùng đống.** Trang s07-09b có viết «$O(Tq)\to O(T\log(q+1))$», nhưng không nói $O(Tq)$ là chi phí của cách nào: **không rút ra được từ trang chiếu** (lec12-s07-08, lec12-s07-09b). Em chỉ đoán được đó là cách trộn lần lượt ở mạch 5 nếu tự nhớ ra con số $T(q+1)/2$.

### 2. Các phương pháp

#### 2.1. Dựng B+-Tree bậc 4 (lec12-s07-01 → lec12-s07-03)

- **Ý tưởng:** lá giữ mọi khóa theo thứ tự, nút trong chỉ giữ mốc chỉ đường. Nút nào tràn thì tách, và cây chỉ cao thêm ở gốc.
- **Các bước:**
  1. Lá [2, 3, 5] nhận 7 thì có 4 khóa, quá 3. Em tách thành [2, 3] | [5, 7] và chép 5 lên làm gốc.
  2. Chèn 17 thì tách và chép 11 lên. Chèn 23 thì tách và chép 19 lên. Gốc thành [5 | 11 | 19], có 4 con.
  3. Chèn 31 thì lá [19, 23, 29] tràn. Em tách thành [19, 23] | [29, 31] và **chép** 29 lên; 29 vẫn nằm ở lá.
  4. Gốc tạm [5 | 11 | 19 | 29] có 5 con. Hình đánh số con trỏ 1–5 và kẻ vạch đứt cắt qua ô 19, ghi $K_3$. Em giữ 3 con bên trái, 2 con bên phải, và **chuyển** 19 lên gốc mới. Cây cao thêm 1.
  5. Câu (b): 9 vào lá [5, 7].
  6. Câu (c): 10 làm lá [5, 7, 9] tràn. Lá tách thành [5, 7] | [9, 10], cha nhận 9. Hình ghi «4 con: không tách», nên dừng.
  7. Câu (d): vì 8 < 9, em đi nhánh [5, 9) và vào lá [5, 7, 8].
- **Vì sao đúng:** các mốc chia khóa thành những khoảng liên tiếp, nên tìm một khóa chỉ đi đúng một nhánh. Cây chỉ cao thêm ở gốc, nên mọi lá luôn cùng mức.
- **Còn vướng:** không có. Bài này kể lại trọn vẹn được.

#### 2.2. Băm mở rộng (lec12-s07-04 → lec12-s07-05b)

- **Ý tưởng:** đổi mỗi khóa thành 3 bit và tra bảng bằng $g$ bit đầu. Thùng đầy thì dùng thêm một bit để chia thùng. Bảng chỉ nhân đôi khi thùng đầy chỉ có một mục trỏ tới.
- **Các bước:**
  1. Tính $x \bmod 8$ rồi viết thành 3 bit.
  2. Chèn 7: thùng duy nhất đầy. Em nhân đôi lên $g = 1$, được A(0) = [2, 3] và B(1) = [5, 7].
  3. Chèn 17: A = [2, 3, 11] đầy. Em nhân đôi lên $g = 2$, được A(00) = [17] và C(01) = [2, 3, 11].
  4. Chèn 19: C đầy. Khung «trước 19: nhân đôi» ghi «C: 0 bit tự do», tức là không còn bit để chia mà không nhân đôi. Em lên $g = 3$, được C = [2] và D = [3, 11, 19].
  5. Chèn 29: B = [5, 7, 23] đầy, nhưng B có 4 mục trỏ tới, khung ghi «2 bit tự do». Em chỉ chia 4 mục thành 2 + 2, được B = [5, 29] và E = [7, 23]. Sau đó 31 vào E.
  6. Kiểm: 2 + 1 + 1 + 2 + 2 = 8 mục, đủ $2^3$.
- **Vì sao đúng:** mỗi thùng giữ các khóa có chung tiền tố bit, nên tra bảng một lần là tới đúng thùng.
- **Khác B+-Tree:** cây gom khóa theo độ lớn, còn băm gom theo bit, nên 3, 11, 19 nằm chung thùng D. Điều này em tự nhận ra, trang không nói.
- **Còn vướng:**
  - Đề đặt quy ước «thùng đầy, $g_j = 3$: nối thùng tràn», nhưng trong bài không lần nào dùng tới. Thùng tràn trông thế nào và tốn bao nhiêu khối khi tra: **không rút ra được từ trang chiếu** (lec12-s07-04, lec12-s07-05b).
  - Câu (c) «cấu trúc cuối» không được đánh nhãn. Em phải tự hiểu đó là khung «sau 29» cộng thêm 31.

#### 2.3. Bitmap theo khoảng lương (lec12-s07-06, lec12-s07-07)

- **Ý tưởng:** mỗi khoảng lương là một hàng bit. AND với hàng Finance cho ra ứng viên. Sau đó đọc bản ghi để kiểm lương thật, vì S4 («từ 70») rộng hơn điều kiện «từ 80».
- **Các bước:**
  1. Xếp 12 người vào S1–S4. S2 rỗng.
  2. Tính Finance AND S4, được {2, 9}.
  3. Phép AND không đọc khối nào. Em đọc khối của bản ghi 2 và 9: lương 90 và 80, cả hai đạt.
- **Vì sao đúng:** ai có lương từ 80 trở lên đều thuộc S4, nên phép AND không bỏ sót ai. Ô 75 và 72 ở cột 7 và 10 được tô, cho em thấy S4 chứa cả người dưới 80.
- **Khác bài trước:** bài này không tìm một khóa mà kết hợp hai điều kiện trước khi đọc bảng.
- **Còn vướng:**
  - Người 7 và 10 đã bị **Finance** loại trước, nên bước kiểm lương không loại ai. Một trường hợp có người qua được AND rồi bị loại khi kiểm lương: **không rút ra được từ trang chiếu** (lec12-s07-07).
  - Đọc khối của bản ghi 2 và 9 thì tốn bao nhiêu, và có đáng hơn quét không: **không rút ra được từ trang chiếu** (lec12-s07-07). Mạch 5 đã chỉ ra rằng đọc 2 khối rời còn chậm hơn quét 4 khối.

#### 2.4. Ít nhất k trong q từ khóa bằng đống (lec12-s07-08 → lec12-s07-09b)

- **Ý tưởng:** đặt mã đầu của mỗi danh sách vào một đống nhỏ nhất. Mỗi lượt, lấy hết các phần tử mang mã nhỏ nhất ra, và đếm xem bao nhiêu danh sách chứa mã đó.
- **Các bước** (hình s07-09b):
  1. Vun đống từ (1, d), (1, c), (2, b).
  2. Lượt 1: lấy (1, d) rồi đẩy (2, d); lấy (1, c) rồi đẩy (3, c). Đếm được 2, nên xuất 1.
  3. Lượt 2: lấy (2, d), data hết; lấy (2, b) rồi đẩy (3, b). Đếm được 2, nên xuất 2.
  4. Lượt 3: lấy (3, c) và (3, b). Xuất 3, đống rỗng.
- **Vì sao đúng:** các danh sách tăng dần, nên mã nhỏ nhất $u$ trên đỉnh đống nằm ở đầu mọi danh sách còn chứa $u$. Lấy hết các phần tử bằng $u$ là đếm đủ.
- **Khác bitmap:** bitmap AND đòi mọi điều kiện cùng thỏa, còn bài này chỉ cần $k$ điều kiện.
- **Còn vướng:**
  - Không có hình nào cho thấy «đống chỉ so các đầu danh sách». Trang s07-09 chỉ có chữ, nửa phải để trống.
  - Đống hiệu quả hơn cách nào: chỉ có dòng «$O(Tq)\to\ldots$» không chú thích (xem mục 1).

### 3. Các công thức

| Công thức (trang) | Em kể lại bằng lời |
|---|---|
| $n=4$; quy ước 3 \| 2 (s07-01) | Mỗi nút có tối đa 4 con. Nút trong tràn (5 con) thì giữ 3 con bên trái, 2 con bên phải. |
| $t=\lceil(n+1)/2\rceil=3$ (s07-02, s07-02b) | Chỗ cắt: nửa trái giữ 3 con trỏ. |
| $P_1,P_2,P_3\mid P_4,P_5$ | Năm con trỏ của gốc tạm. Hình đánh số 1–5 và kẻ vạch đứt đúng chỗ này. |
| $K_t=K_3=19$ | Khóa ở chỗ cắt được chuyển lên gốc mới. Nhãn $K_3$ nằm ngay dưới ô 19 trên hình. |
| $h_i=2\to3$ | Mọi lá cùng xuống một mức, tức chiều cao tăng 1 («cao thêm 1»). |
| $8<9$; $[5,9)$, $[9,11)$ (s07-03) | So với mốc 9 để chọn nhánh. Mỗi nhánh phụ trách một khoảng khóa. |
| $h(x)=x\bmod 8$, 3 bit (s07-04) | Số dư khi chia 8, viết thành 3 bit. Chỉ có 3 bit, nên $g$ không vượt 3. |
| $g_j=g<3\Rightarrow2^{g-g_j}=1\Rightarrow g\leftarrow g+1$ (s07-05) | Thùng đầy chỉ có 1 mục trỏ tới, mà bảng còn bit, thì nhân đôi bảng. Điều kiện «thùng đầy» giờ nằm ở nhãn «(b) Thùng đầy, tách:» ngay trước công thức. Nhưng nhãn nói «tách», còn công thức là bước **nhân đôi**. |
| $g_B=1<g=3$; $2^{3-1}=4\to2^{3-2}=2$ (s07-05b) | B có 4 mục trỏ tới. Tách xong, mỗi thùng còn 2 mục. Khớp với nhãn «4», «2», «bit tự do» trên hình. |
| $2+1+1+2+2=8=2^3$ | Cộng số mục của A, C, D, B, E, được đủ 8 địa chỉ. Đây là phép kiểm (I2). |
| Finance AND S4 (s07-07) | Giữ những cột có bit 1 ở cả hai hàng. |
| $T=\sum_i\lvert L(x_i)\rvert$; $q=3$, $k=2$, $T=6$ (s07-08) | $T$ là tổng số mã trong mọi danh sách. Có 3 từ khóa, cần ít nhất 2. |
| $O(q)+O(T\log(q+1))$ (s07-09b) | (1) vun đống; (2) mỗi lần lấy ra hoặc đẩy vào tốn cỡ log kích thước đống. |
| $\log_21=0$, $\log_2(1+1)=1$ | Nếu viết $\log q$ thì khi $q=1$ chi phí thành 0, sai. Viết $\log(q+1)$ để mỗi thao tác vẫn tính ít nhất 1. Dòng này đã đủ để em suy ra. |
| $6+3=T+(T-q)$ | 6 lần lấy ra (mỗi mã một lần) và 3 lần đẩy vào (vì $q$ mã đầu đã vào lúc vun đống). Em phải đếm mũi tên ↑, ↓ trên hình mới ghép được: công thức không ghi vế nào là lấy, vế nào là đẩy. |
| $\lvert L(x_i)\rvert\ge1$ | Vai trò của dòng này: **không rút ra được từ trang chiếu** (s07-09b). Em đoán nó bảo đảm mỗi danh sách góp đúng 1 mã lúc vun đống, nên số lần đẩy $T-q$ không âm. |
| $O(Tq)\to O(T\log(q+1))$ | Vế phải là chi phí của đống. Vế trái là chi phí của cách nào: **không rút ra được từ trang chiếu** (s07-09b). |
| s07-10, 12.13: «S4 chứa mọi lương từ 80», số kiểm $90,\ 80\ge80$ | Số kiểm này chỉ cho thấy hai ứng viên đạt điều kiện, chứ không kiểm bất biến. Muốn kiểm bất biến phải chỉ ra rằng mọi người có lương ≥ 80 (bản ghi 2, 4, 6, 9, 11, 12) đều có bit S4 = 1. |
| s07-10, 12.15: $d,c,b\to d,b,c\to c,b$ | Các danh sách có mặt trong đống trước mỗi lượt. Dấu ngoặc nhọn đã bỏ, nên không còn bị hiểu thành tập hợp. Nhưng chỉ ghi tên danh sách thì chưa thấy được phần tử trong đống là **mã đầu** của danh sách đó. |

Ý 3 gần làm được trọn. Còn ba chỗ hở:
- $O(Tq)$ chưa có chú thích;
- vai trò của $\lvert L(x_i)\rvert\ge1$;
- số kiểm của dòng 12.13 không khớp với bất biến ghi cạnh nó.

---

## II. Đối chiếu với nhận xét lần trước

### Đã thực hiện

| Đề xuất trước | Bản hiện tại | Đánh giá |
|---|---|---|
| III.3 (s07-09b): nói hết lý do «+1» | Thêm $\log_21=0,\ \log_2(1+1)=1$ | **Tốt.** Hai vế đặt cạnh nhau, sinh viên tự suy ra được. |
| III.5 (s07-10): bỏ ký hiệu tập hợp ở dòng 12.15 | $d,c,b\to d,b,c\to c,b$ | **Tốt.** Hết hiểu lầm «hai tập bằng nhau». |
| III.5 (s07-10): kèm «cả 5 lá» ở dòng 12.9 | «$h_i=2\to3$, cả 5 lá» | **Tốt.** Số kiểm giờ nói đúng bất biến «lá cùng mức». |
| III.3 (s07-09b, s07-10): thống nhất câu bất biến | Cả hai trang cùng nói «đống giữ đầu chưa lấy (của) mỗi danh sách» | **Khá.** Hai trang đã khớp, nhưng chữ «**đúng một** mã mỗi danh sách **còn mã**» đã mất. Chính ý đó giải thích vì sao số lần đẩy là $T-q$. |
| III.1 (s07-07): một câu về chi phí đĩa | «AND không đọc khối nào; đọc khối bản ghi 2, 9 để kiểm lương» | **Một phần.** Đây là câu đầu tiên nối với đĩa. Nhưng câu chưa nói 2 khối này tốn bao nhiêu và có đáng hơn quét không, dù s05-03 đã có sẵn phép so «8,2 > 4,4 ms». |
| III.4 (s07-05): thêm «thùng đầy» vào công thức | Nhãn «(b) Thùng đầy, tách:» đặt trước công thức | **Một phần.** Có điều kiện «đầy», nhưng nhãn ghi «tách» trong khi công thức là bước nhân đôi. |
| III.2 (s07-09b): so với cách trộn ở mạch 5 | Thêm «$O(Tq)\to O(T\log(q+1))$» | **Một phần.** Đã có phép so, nhưng vế trái không có chú thích, không trỏ về $T(q+1)/2$ ở s05-10, và không có ví dụ số nào cho thấy đống thắng. |
| III.6 (s07-02, s07-03): chữ thường «(a)», «(b)–(d)» trong tiêu đề | Mã nguồn đã đổi, nhưng ảnh vẫn hiện «LỜI GIẢI (A)», «(B)–(D)» | **Chưa có tác dụng.** Kiểu tiêu đề tự in hoa toàn bộ, nên sửa trong mã nguồn không đổi được mặt trang. |

### Chưa thực hiện

- **lec12-s07-06, s07-07** (ưu tiên 1 cũ): chưa có dòng động cơ «11 mức lương → 4 khoảng», chưa có trục lương, chưa có câu (c) trong đó bước kiểm lương loại được người.
- **lec12-s07-08, s07-09** (ưu tiên 2 cũ): chưa có dòng trỏ về $T(q+1)/2$ ngay ở đề, chưa có hình «ba con trỏ, một đống», chưa có dòng số $q=100$. Nửa phải s07-09 vẫn trống.
- **lec12-s07-04, s07-05, s07-05b:** chưa có dòng Nhắc lại ba nhánh, chưa thêm hàng 29 vào bảng, chưa có nhãn «(c)», chưa có ca nối thùng tràn.
- **lec12-s07-10:** chưa có cột «Đọc đĩa».
- Chưa có câu chuyển giữa các bài.

**Tóm lại:** vòng này làm xong phần lớn các sửa nhỏ (ưu tiên 4, 5) và nhích một chút ở ưu tiên 1, 3. Hai chỗ lớn nhất, bitmap và «vì sao cần đống», vẫn gần như nguyên. Đó cũng chính là những chỗ còn ghi «không rút ra được». Thêm nữa, sửa ở s07-10 làm lộ một lỗi mới: số kiểm của dòng 12.13 không khớp với bất biến của chính dòng đó.

---

## III. Những điểm cần sửa trước hết

### 1. lec12-s07-06, s07-07: cho bước kiểm lương có việc để làm, và nói vì sao dùng khoảng

- **s07-06, ngay trên «Câu hỏi», thêm dòng động cơ:**
  > 12 bản ghi có 11 mức lương khác nhau: bitmap theo từng giá trị cần 11 hàng gần toàn 0; theo 4 khoảng chỉ cần 4 hàng, đổi lại phải kiểm lại khi ngưỡng truy vấn không trùng mép khoảng.
- **s07-06, thay chỗ trống dưới bảng khoảng bằng hình «trục lương»:**
  - Trục ngang 40–100 (nghìn), có vạch ở 50, 60, 70, 80.
  - Bốn dải nền nhạt ghi S1, S2 (rỗng, viết chữ «rỗng»), S3, S4.
  - 12 chấm đặt theo lương, trên mỗi chấm ghi số bản ghi. Hai chấm 2 và 9 (Finance) có vòng tròn.
  - Đoạn 70–80 tô cam, chứa chấm 7 (75) và 10 (72), ghi «thuộc S4 nhưng < 80».
  - Vạch 80 nét đậm, ghi «ngưỡng truy vấn ≠ mép khoảng 70».
- **s07-07, thêm câu (c)** dùng đúng dữ liệu đang có, kèm một hàng bitmap «kiểm lương», trong đó ô 7 và 10 gạch chéo:
  > (c) Bỏ điều kiện khoa: S4 cho 8 ứng viên {2, 4, 6, 7, 9, 10, 11, 12}; kiểm lương loại 7, 10; còn {2, 4, 6, 9, 11, 12}, đúng hàng «lương từ 80 000» ở s05-02.
- **s07-07, viết tiếp câu về đĩa cho đủ:**
  > 3 bản ghi một khối (s05-03): bản ghi 2, 9 ở khối 1, 3 → $2(4+0{,}1)=8{,}2$ ms > quét 4 khối $4{,}4$ ms. Câu (c): 8 ứng viên rải trên cả 4 khối → quét.

  Câu này khép đúng bài học «bitmap thô thì phải đọc lại, và đọc rời có thể thua quét» mà mạch 5 đã gieo.

### 2. lec12-s07-08, s07-09, s07-09b: nói rõ đống thắng cái gì

- **s07-08, ngay dưới câu (a), thêm dòng:**
  > Mạch 5: trộn lần lượt so lại danh sách đếm mỗi lượt, tới $T(q+1)/2$ phép so. Muốn mỗi mã chỉ tốn cỡ $\log q$.
- **s07-09, dùng nửa phải trống cho hình «q con trỏ, một đống»:**
  - Bên trái: ba danh sách data [1, 2], clean [1, 3], base [2, 3], mỗi danh sách có một mũi tên «đầu chưa lấy» chỉ vào ô đầu.
  - Bên phải: cây đống ba nút. Đỉnh (1, d) viền đậm; hai con là (1, c) và (2, b).
  - Ba nét đứt nối từng đầu danh sách với nút tương ứng trong đống.
  - Chú thích: «đống chỉ chứa $q$ đầu danh sách; đỉnh là mã nhỏ nhất còn lại».
- **s07-09b, chú thích hai vế:**
  - Dưới $O(Tq)$ ghi «trộn lần lượt, s05-10: $\le T(q+1)/2$».
  - Đặt ngoặc dưới cho «6» (ghi «lấy ra ↑») và «3» (ghi «đẩy vào ↓»), để công thức chỉ thẳng vào mũi tên trên hình.
  - Đổi «$\lvert L(x_i)\rvert\ge1$» thành câu có lý do: «mỗi danh sách góp 1 mã lúc vun đống, nên đẩy vào $T-q\ge0$ lần».
- **s07-09b, thêm một dòng số liệu** và nói thẳng rằng trên ví dụ nhỏ đống chưa thắng:
  - $q=3$, $T=6$: trộn lần lượt chỉ tốn 5 phép so (s05-10).
  - $q=100$, $T=10^5$: trộn lần lượt tốn tới $T(q+1)/2\approx5{,}05\cdot10^6$, còn đống tốn cỡ $(2T-q)\log_2101\approx1{,}3\cdot10^6$.
- **s07-09b, câu bất biến:** khôi phục ý «**đúng một** mã, là mã đầu chưa lấy, của mỗi danh sách **còn mã**». Sửa cả ở s07-10 cho khớp.
- **Hình dấu vết (chi tiết nhỏ):** mũi tên ↓ hiện nằm lơ lửng giữa hai hàng. Nên vẽ phần tử vừa đẩy vào bằng ô viền nét đứt, và phần tử lấy ra bằng ô tô đậm. Thêm vạch phân cách giữa lượt 2 và lượt 3 giống như giữa lượt 1 và lượt 2.

### 3. lec12-s07-04, s07-05, s07-05b: đủ ba nhánh của sơ đồ chèn

- **s07-04,** thêm dòng Nhắc lại, giống cách s07-02 đã làm:
  > **Nhắc lại:** còn chỗ: chèn. Đầy, $g_j<g$: tách. Đầy, $g_j=g<3$: nhân đôi rồi tách. Đầy, $g_j=3$: nối thùng tràn. Tách xong thử chèn lại.
- **s07-05,** đổi nhãn thành «(b) Thùng đầy, $g_j=g<3$: nhân đôi rồi tách:» cho khớp với công thức.
- **s07-05,** thêm hàng 29 vào bảng: «$g_B=1<g=3$ | 3 | B (100, 101) [5, 29] 2; E (110, 111) [7, 23] 2». Như vậy bảng trả lời trọn câu (b), và khung hình ở s07-05b trở thành phần minh họa cho bảng.
- **s07-05b,** đổi nhãn khung «sau 29» thành «(c) cấu trúc cuối (sau 31)».
- **s07-05b, thêm khung nhỏ «chèn tiếp 27»:**
  - $27\bmod8=3=011$, nên 27 vào D = [3, 11, 19]. D đầy và $g_D=3$.
  - Vẽ thùng tràn [27] treo dưới D. Bảng vẫn 8 mục.
  - Ghi «hết bit: nối tràn; tra 27 đọc 2 khối, 8,2 ms», nối với hình «98345 đọc 2 khối» ở s04-01.

  Khung này dùng tới quy ước mà chính đề đã đặt ra.

### 4. lec12-s07-10: sửa số kiểm và nối với đĩa

- **Dòng 12.13:** đổi số kiểm thành «lương ≥ 80: bản ghi 2, 4, 6, 9, 11, 12, đều có S4 = 1». Như vậy số kiểm kiểm đúng bất biến «S4 chứa mọi lương từ 80». Hai số 90 và 80 hiện tại chỉ là kết quả lọc.
- **Dòng 12.15:** ghi đủ cặp: «(1,d) (1,c) (2,b) → (2,d) (2,b) (3,c) → (3,c) (3,b)». Mỗi cặp là mã đầu của một danh sách, nên bất biến «đúng một đầu mỗi danh sách» hiện ra ngay.
- **Thêm cột «Đọc đĩa»:**

  | Bài | Đọc đĩa |
  |---|---|
  | 12.9 | tìm 8: $h_i+1=4$ khối |
  | 12.11 | tra 1 thùng, 1 khối; 2 khối nếu tràn (27) |
  | 12.13 | AND: 0 khối; kiểm lương: khối 1, 3 |
  | 12.15 | đọc mỗi danh sách một lần |

- **Kết luận:** viết cụ thể hơn, ví dụ «mỗi bước giữ bất biến, nên tra cứu vẫn đọc đúng các khối đã hứa».

### 5. Câu chuyển và tiêu đề

- **Tiêu đề s07-02, s07-03:** đổi chữ thường không có tác dụng, vì tiêu đề tự in hoa. Nên đặt tên theo nội dung: «… lời giải: dựng mười khóa» và «… lời giải: chèn 9, 10, 8».
- **Cuối s07-03:**
  > Cùng mười khóa: cây gom 3, 5, 7 theo độ lớn; băm gom 3, 11, 19 vì chung bit 011.
- **Cuối s07-07:**
  > AND cả ba danh sách data, clean, base cho tập rỗng, nhưng cả 3 tài liệu chứa ít nhất 2 từ: phải đếm, không chỉ AND.
- **s07-00:** thêm vế «… và đếm số khối phải đọc» vào câu mở đầu, để sợi chỉ «đĩa» xuất hiện ngay từ đầu.
- **s07-03 (tùy chọn):** thêm khung nhỏ cho câu (c): lá tạm [5, 7, 9, 10] → [5, 7] | [9, 10], mũi tên «chép 9». Hiện hình chỉ vẽ trạng thái sau câu (d).

---

## IV. Thứ tự ưu tiên

1. **lec12-s07-06, s07-07:** dòng động cơ, trục lương, câu (c) loại 7 và 10, phép so 8,2 ms với 4,4 ms.
2. **lec12-s07-08, s07-09, s07-09b:** trỏ về $T(q+1)/2$, chú thích $O(Tq)$, hình «q con trỏ, một đống», dòng số $q=100$, ngoặc «lấy, đẩy» cho $6+3$.
3. **lec12-s07-10:** sửa số kiểm 12.13 và 12.15, thêm cột đọc đĩa.
4. **lec12-s07-04, s07-05, s07-05b:** dòng Nhắc lại, đổi nhãn «nhân đôi rồi tách», thêm hàng 29, nhãn (c), khung «chèn 27».
5. Câu chuyển giữa các bài, tiêu đề theo nội dung.

## Nhận định chung

- **Hai bài đầu vẫn là phần mạnh nhất.** B+-Tree và băm mở rộng có hình nhiều chặng, nhãn chỉ thẳng vào công thức, sinh viên kể lại được trọn.
- **Bài đống tiến thêm một bước:** lý do của «+1» đã rõ, ký hiệu ở bảng tổng kết đã sửa. Nhưng câu hỏi «đống hiệu quả hơn cái gì» vẫn chỉ có một vế không chú thích.
- **Bài bitmap vẫn yếu nhất:** bước kiểm lương không loại ai, và câu về đĩa dừng ở nửa chừng.
- **Bảng tổng kết có thêm một lỗi:** số kiểm dòng 12.13 không khớp với bất biến của chính dòng đó.

---

## V. Chấm điểm

Mục Kể lại còn các chỗ «không rút ra được từ trang chiếu»: s07-00 và s07-10 (đĩa), s07-04 và s07-05b (thùng tràn), s07-06 và s07-07 (vì sao dùng khoảng, ca bị loại), s07-08 và s07-09b (vế $O(Tq)$). Vì vậy «Ý đồ của mạch» và «Hiểu trực quan thuật toán» chưa đạt 9.

Ý 3 còn ba chỗ hở: vế $O(Tq)$, vai trò của $\lvert L(x_i)\rvert\ge1$, và số kiểm 12.13. Vì vậy «Liên kết ví dụ–toán» cũng chưa đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
