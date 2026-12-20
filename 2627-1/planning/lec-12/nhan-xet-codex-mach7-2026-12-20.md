# Nhận xét của Codex: mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `40efb49` cộng thay đổi chưa commit; 12 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/7

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Đánh giá mạch 7 – Bài tập trên lớp

*Bài 12 – Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ*

## I. Kể lại như sinh viên

### 1. Ý đồ của phần này

Em được học cách chạy tay bốn bài toán để kiểm tra xem chỉ mục tổ chức dữ liệu như thế nào và làm sao tìm đúng kết quả truy vấn. Hai bài đầu yêu cầu em tự xây dựng cấu trúc chỉ mục khi dữ liệu được chèn vào, hai bài sau yêu cầu em sử dụng thông tin trong chỉ mục để tìm những bản ghi hoặc tài liệu thỏa điều kiện. (`lec12-s07-00`)

Vì sao bốn bài này được chọn để đi cùng nhau, chúng giúp giải quyết khó khăn nào khi dữ liệu nằm ngoài bộ nhớ và sau khi làm xong em cần biết lựa chọn phương pháp nào cho từng tình huống — **không rút ra được từ trang chiếu** (`lec12-s07-00`).

### 2. Các phương pháp và cách chúng hoạt động

#### 2.1. Dựng B+-Tree bậc 4

`lec12-s07-01`, `lec12-s07-02`, `lec12-s07-03`

**Ý tưởng.** Em giữ các khóa theo thứ tự trong những lá có sức chứa giới hạn, dùng các khóa ở tầng trên để xác định đường đi đến lá cần tìm.

**Em chạy tay như sau.**

1. Ban đầu cây rỗng. Em lần lượt đưa 2, 3, 5 vào một lá.
2. Khi chèn 7, lá không chứa thêm được nữa. Em chia thành hai lá `[2, 3]` và `[5, 7]`, đưa 5 lên làm mốc phân chia.
3. Chèn tiếp các khóa. Khi chèn 17 và 23, em lại tách lá, lần lượt đưa 11 và 19 lên cha.
4. Khi chèn 31, em tách lá cuối thành `[19, 23]` và `[29, 31]`, chép 29 lên cha. Lúc này gốc có năm con, vượt quá sức chứa.
5. Em chia năm con thành hai nhóm, bên trái ba con, bên phải hai con. Em chuyển 19 lên làm gốc mới.
6. Chèn 9 vào lá `[5, 7]`. Khi chèn thêm 10, lá này phải tách và cha nhận thêm mốc 9.
7. Cuối cùng, em tìm đường cho 8. Vì 8 nằm giữa 5 và 9 nên nó vào lá `[5, 7]`, tạo thành `[5, 7, 8]`.

**Vì sao cách này có tác dụng?** Các mốc ở nút cha chia khóa thành từng khoảng. Nhìn vào mốc, em có thể đi đến đúng nhóm khóa. Khi một nhóm quá đầy, việc tách giúp các nút tiếp tục tuân thủ giới hạn sức chứa.

**Điều em chưa tự giải thích được.**

- Quy tắc tổng quát để chọn khóa đưa lên cha khi tách lá và khi tách nút trong khác nhau thế nào — **không rút ra được từ trang chiếu** (`lec12-s07-02`). Em thấy hình phân biệt *chép 29* và *chuyển 19*, nhưng mới biết hai thao tác trong ví dụ này.
- Vì sao chọn chia ba con bên trái, hai con bên phải thay vì cách ngược lại — **không rút ra được từ trang chiếu** (`lec12-s07-01`, `lec12-s07-02`).
- Vì sao tổ chức cây như vậy giúp giảm số lần đọc dữ liệu ngoài bộ nhớ — **không rút ra được từ trang chiếu** (`lec12-s07-01`–`lec12-s07-03`).

Đây là phương pháp đầu tiên của phần bài tập nên em chưa có phương pháp trước để so sánh.

#### 2.2. Băm mở rộng

`lec12-s07-04`, `lec12-s07-05`, `lec12-s07-05b`

**Ý tưởng.** Em biến mỗi khóa thành một dãy bit, dùng những bit đầu để tìm thùng chứa khóa và tách thùng khi cần thêm chỗ.

**Em chạy tay như sau.**

1. Với mỗi khóa, em chia cho 8, lấy phần dư rồi viết thành ba bit.
2. Ban đầu em có một thùng. Khi chèn 7, thùng đầy nên em chia các khóa thành hai nhóm theo bit đầu tiên.
3. Khi chèn 17, em phải nhìn thêm một bit để chia thùng A. Khi chèn 19, em lại nhìn thêm một bit để chia thùng C.
4. Đến đây bảng tra có tám mục nhưng nhiều mục có thể cùng trỏ đến một thùng.
5. Chèn 23 vào B. Đến khi chèn 29, B đã đầy. Em thấy đang có bốn mục cùng trỏ đến B nên có thể chia chúng thành hai nhóm, mỗi nhóm hai mục, mà vẫn giữ nguyên bảng tra.
6. Bây giờ B giữ 5 và 29, thùng mới E giữ 7 và 23. Em chèn tiếp 31 vào E.

**Vì sao cách này có tác dụng?** Các khóa có chung phần đầu của mã băm được đưa đến cùng thùng. Khi cần chia nhỏ một nhóm, em dùng thêm một bit để phân biệt các khóa trong nhóm đó.

**Khác bài trước thế nào?** B+-Tree hướng dẫn em đi theo khoảng giá trị của khóa. Băm mở rộng hướng dẫn em đi theo các bit của mã băm. Chẳng hạn 3, 11 và 19 cách nhau khá xa về giá trị nhưng lại cùng nằm trong thùng D.

**Điều em chưa tự giải thích được.**

- Ý nghĩa chính xác của độ sâu chung và độ sâu riêng của từng thùng ngay khi đọc đề — **không rút ra được từ trang chiếu** (`lec12-s07-04`). Em phải nhìn các ví dụ sau rồi suy đoán.
- Quy tắc quyết định khi nào phải nhân đôi bảng tra, vì sao hai độ sâu bằng nhau thì cần nhân đôi — **không rút ra được từ trang chiếu** (`lec12-s07-05`, `lec12-s07-05b`). Em thấy các trường hợp cụ thể nhưng chưa thấy lý do tổng quát.
- Cách xử lý một lần chèn khi đã dùng hết ba bit mà thùng vẫn đầy — **không rút ra được từ trang chiếu** (`lec12-s07-04`). Đề có nói nối thùng tràn nhưng không có hình hoặc lượt chạy minh họa.

#### 2.3. Bitmap Index theo khoảng lương

`lec12-s07-06`, `lec12-s07-07`

**Ý tưởng.** Em dùng một hàng bit cho mỗi khoảng lương, sau đó kết hợp các hàng bit để tìm nhanh những bản ghi có khả năng thỏa truy vấn.

**Em chạy tay như sau.**

1. Em đánh số 12 bản ghi và chia lương thành bốn khoảng.
2. Với từng bản ghi, em ghi 1 vào hàng ứng với khoảng lương của nó, ghi 0 vào các hàng còn lại.
3. Em lập thêm một hàng cho khoa Finance, chỉ đánh dấu bản ghi 2 và 9.
4. Em giữ những cột vừa thuộc Finance vừa thuộc khoảng lương từ 70 nghìn trở lên.
5. Còn lại hai bản ghi 2 và 9. Em kiểm tra lương thực tế là 90 nghìn và 80 nghìn. Cả hai đều đạt yêu cầu.

**Vì sao cách này có tác dụng?** Mọi người có lương từ 80 nghìn đều thuộc nhóm từ 70 nghìn trở lên. Vì vậy, bước lọc đầu tiên giữ được những người cần tìm. Sau đó phải kiểm tra lương thật vì trong nhóm này vẫn có người hưởng dưới 80 nghìn.

**Khác bài trước thế nào?** Bài băm đưa một khóa đến một thùng. Bài này cho em xét đồng thời nhiều bản ghi bằng cách kết hợp các hàng bit và tìm những vị trí cùng được đánh dấu.

**Điều em chưa tự giải thích được.**

- Ý nghĩa của các đường kẻ dọc nét liền và nét đứt trong bảng — **không rút ra được từ trang chiếu** (`lec12-s07-07`).
- Nếu bỏ bước kiểm tra lương thật thì một kết quả sai cụ thể sẽ xuất hiện như thế nào trong truy vấn đang cho — **không rút ra được từ trang chiếu** (`lec12-s07-07`). Cả hai ứng viên đều tình cờ đạt yêu cầu.

#### 2.4. Tìm tài liệu chứa ít nhất k trong q từ khóa

`lec12-s07-08`, `lec12-s07-09`, `lec12-s07-09b`

**Ý tưởng.** Em trộn các danh sách mã tài liệu đã sắp tăng, gom những mã giống nhau và đếm xem mỗi mã xuất hiện trong bao nhiêu danh sách.

**Em chạy tay như sau.**

1. Em lấy mã tài liệu đầu tiên của mỗi danh sách, đặt vào một đống nhỏ nhất và ghi nhớ mã đó đến từ danh sách nào.
2. Em xem mã nhỏ nhất đang có, lấy ra tất cả những phần tử mang mã đó.
3. Mỗi lần lấy một phần tử, em tăng số đếm và đưa mã tiếp theo của chính danh sách vừa lấy vào đống, nếu còn.
4. Khi không còn phần tử nào mang mã đang xét ở đỉnh, em kiểm tra số đếm. Nếu đủ số từ khóa yêu cầu, em xuất mã tài liệu.
5. Em lặp lại cho đến khi đống rỗng.

Trong ví dụ:

- Tài liệu 1 xuất hiện trong `data` và `clean`, nên được chọn.
- Tài liệu 2 xuất hiện trong `data` và `base`, nên được chọn.
- Tài liệu 3 xuất hiện trong `clean` và `base`, nên được chọn.

**Vì sao cách này có tác dụng?** Mỗi danh sách đã tăng nghiêm ngặt. Khi em đang xét mã nhỏ nhất, những danh sách còn chứa mã ấy phải đưa nó ra đầu. Mỗi danh sách chỉ đóng góp một lần vào số đếm của mã đó. Vì vậy số đếm cho biết tài liệu chứa bao nhiêu từ khóa.

**Khác bài trước thế nào?** Bitmap xét các điều kiện bằng những vị trí bit tương ứng. Bài này xét những danh sách mã tài liệu và chấp nhận tài liệu khi có đủ số lần xuất hiện, kể cả khi tài liệu không chứa tất cả từ khóa.

**Điều em chưa tự giải thích được.**

- Vì sao nên nghĩ đến đống nhỏ nhất từ yêu cầu tìm tài liệu, thay vì duyệt các danh sách theo một cách đơn giản hơn — **không rút ra được từ trang chiếu** (`lec12-s07-08`, `lec12-s07-09`).
- Đống thay đổi ra sao sau từng lần lấy ra và đẩy vào trong một lượt — **không rút ra được từ trang chiếu** (`lec12-s07-09b`). Hình cho em thấy ba lượt tổng hợp.
- Trường hợp một tài liệu bị loại vì không đủ số từ khóa — **không rút ra được từ trang chiếu** (`lec12-s07-08`, `lec12-s07-09b`). Cả ba tài liệu đều được xuất.

### 3. Em hiểu các công thức trên trang như thế nào?

#### B+-Tree — `lec12-s07-01`–`lec12-s07-03`

- **\(n=4\).** Đây là giới hạn số con trỏ của một nút theo đề bài. Khi gốc tạm có năm con, em biết phải tách. Lá có giới hạn riêng là ba khóa.
- **\(8<9\), \([5,9)\), \([9,11)\).** Hai khoảng cho biết những khóa nào đi theo hai nhánh cạnh mốc 9. Khoảng bên trái nhận 5 nhưng không nhận 9, khoảng bên phải nhận 9 nhưng không nhận 11. Vì vậy 8 đi vào nhánh trái của mốc 9.

Em chưa thấy công thức hoặc quy tắc tổng quát liên hệ số con trỏ, số khóa phân cách và vị trí tách — **không rút ra được từ trang chiếu** (`lec12-s07-01`, `lec12-s07-02`).

#### Băm mở rộng — `lec12-s07-04`–`lec12-s07-05b`

- **\(h(x)=x\bmod 8\).** \(x\) là khóa, phép chia lấy dư tạo ra một số từ 0 đến 7. Em viết số đó bằng ba bit rồi dùng những bit đầu để tra thùng.
- **\(g=0\).** Ban đầu chưa cần dùng bit nào để phân biệt các thùng. Qua các lần tách, em thấy \(g\) tăng dần đến 3.
- **\(g_A=g=0,\ g_A=g=1,\ g_C=g=2\).** Em đọc được độ sâu riêng của thùng sắp tách đang bằng độ sâu chung. Sau mỗi lần tách trong bảng, độ sâu chung tăng một.
- **\(g_B=1<g=3\).** Bảng tra dùng ba bit, còn thùng B mới được phân biệt bằng một bit đầu. Em có thể tách B mà không cần nhân đôi bảng tra.
- **\(2^{g-g_B}=2^{3-1}=4\).** Lấy số bit bảng tra sử dụng trừ đi số bit đã cố định cho B, em còn hai bit tự do. Hai bit này tạo được bốn tổ hợp, tương ứng bốn mục cùng trỏ đến B.
- **\(2^{3-2}=2\).** Sau khi tách, mỗi thùng cố định hai bit, còn một bit tự do nên mỗi thùng nhận hai mục.
- **\(2+1+1+2+2=8=2^3\).** Em cộng số mục trỏ đến A, C, D, B và E. Tổng bằng tám, đúng bằng số tổ hợp của ba bit. Đây là cách kiểm tra số lượng mục trong bảng tra.

Ý nghĩa của các số mũ có thể suy ra khá tốt từ hình cuối. Lý do tổng quát của điều kiện nhân đôi bảng tra vẫn **không rút ra được từ trang chiếu** (`lec12-s07-05`).

#### Bitmap — `lec12-s07-06`, `lec12-s07-07`

- **S1–S4.** Bốn khoảng phân loại lương. Chẳng hạn 60 nghìn thuộc S3, còn 80 nghìn thuộc S4.
- **Finance AND S4.** Em xét từng cột, giữ giá trị 1 khi cả hai hàng cùng bằng 1. Kết quả là những bản ghi thuộc Finance và có lương từ 70 nghìn.
- **Ngưỡng 80 nghìn.** Em dùng ngưỡng này để kiểm tra lại giá trị lương của các bản ghi vừa được chọn. Đây mới là kết quả cuối của truy vấn.

#### Danh sách đảo và đống nhỏ nhất — `lec12-s07-08`–`lec12-s07-09b`

- **\(L(x_i)\).** Danh sách mã tài liệu chứa từ khóa thứ \(i\). Các mã được sắp tăng và không lặp trong cùng một danh sách.
- **\(T=\sum_i|L(x_i)|\).** Em đếm số phần tử của từng danh sách rồi cộng lại. Ví dụ ba danh sách, mỗi danh sách có hai phần tử, tổng cộng sáu phần tử cần xử lý. Chỉ có ba tài liệu khác nhau.
- **\(q=3,\ k=2,\ T=6\).** Em có ba từ khóa, cần tìm tài liệu chứa ít nhất hai từ, có sáu lần xuất hiện của mã tài liệu trong dữ liệu đầu vào.
- **\(1\leq k\leq q\).** Số từ khóa yêu cầu ít nhất là một và nhiều nhất là toàn bộ số từ khóa.
- **\(\text{Đếm}\geq k\).** Em so số danh sách chứa tài liệu đang xét với ngưỡng yêu cầu để quyết định có xuất tài liệu đó hay không.
- **\(O(\log q)\).** Chi phí của một lần lấy ra hoặc chèn vào đống có \(q\) phần tử.
- **\(O(q)\).** Chi phí tạo đống ban đầu từ các đầu danh sách.
- **\(O(q)+O(T\log q)\).** Em cộng chi phí khởi tạo với chi phí xử lý các phần tử qua các thao tác lấy và đẩy.

Lập luận chi tiết nối sáu phần tử trong ví dụ với tổng số thao tác đống, từ đó suy ra chính xác vì sao có thành phần \(T\log q\) — **không rút ra được từ trang chiếu** (`lec12-s07-09b`). Em có thể suy luận thêm bằng cách tự đếm các mũi tên.

---

## II. Nhận xét tổng thể từ góc nhìn sinh viên

**Điểm mạnh nhất của mạch là đã có những ví dụ đủ nhỏ để chạy tay và đủ phong phú để xuất hiện các tình huống quan trọng. Điểm yếu lớn nhất là sinh viên thường được nhìn thấy kết quả của một quyết định trước khi hiểu cách tự đưa ra quyết định ấy.**

Bốn thời điểm đáng giá nhất về mặt sư phạm là:

- `lec12-s07-02` — Vì sao chép 29 nhưng chuyển 19?
- `lec12-s07-05b` — Vì sao lần này tách thùng mà không nhân đôi bảng tra?
- `lec12-s07-07` — Vì sao đã AND hai bitmap mà vẫn phải đọc lương thật?
- `lec12-s07-09b` — Vì sao có thể kết luận đã đếm đủ một tài liệu và chuyển sang mã tiếp theo?

Nếu sinh viên tự trả lời được bốn câu hỏi này, phần bài tập sẽ giúp củng cố đáng kể kiến thức thuật toán. Hiện tại, câu thứ ba được giải thích rõ nhất, còn ba câu kia cần thêm bước dẫn dắt.

### Những điểm nên giữ

- **Dùng lại cùng mười khóa** cho cây và băm (`lec12-s07-01`, `lec12-s07-04`). Đây là cơ hội rất tốt để so sánh hai cách tổ chức cùng một tập dữ liệu.
- **Hình gốc tạm khi chèn 31** (`lec12-s07-02`). Hình đã thể hiện được tình trạng vượt sức chứa, cách chia con và sự khác nhau giữa chép với chuyển khóa.
- **Hình trước và sau khi chèn 29** (`lec12-s07-05b`). Đây là hình liên kết ví dụ với công thức tốt nhất của cả mạch.
- **Bước kiểm tra lại lương** (`lec12-s07-07`). Chi tiết này giúp sinh viên hiểu giới hạn của chỉ mục theo khoảng.
- **Bất biến đi cùng ví dụ chạy đống** (`lec12-s07-09b`). Cách kết thúc bằng giải thích tính đúng và chi phí là phù hợp với mục tiêu môn học.

## III. Đề xuất sửa theo từng cụm trang

### 1. Mở đầu bằng hai câu hỏi xuyên suốt

**Trang `lec12-s07-00` — Ưu tiên cao**

Trang hiện tại nêu đủ tên bốn bài nhưng chưa tạo được một lộ trình học rõ ràng. Cụm “ít nhất k trong q” cũng khó hình dung với người chưa biết đối tượng đang được đếm.

Nên thay phần mô tả bằng hai câu hỏi:

> **Khi dữ liệu tăng lên, chỉ mục thay đổi thế nào để vẫn tìm được đúng chỗ?**
>
> **Khi truy vấn có nhiều điều kiện, chỉ mục giúp chúng ta tìm đúng kết quả thế nào?**

**Hình đề xuất:** Chia trang thành hai nửa, mỗi nửa có hai hình nhỏ.

- Bên trái, tiêu đề **Tổ chức dữ liệu**. Vẽ một lá đầy tách thành hai lá và một thùng đầy tách thành hai thùng. Phía dưới ghi “Cùng mười khóa, hai cách chia”.
- Bên phải, tiêu đề **Tìm kết quả**. Vẽ hai hàng bit được AND với nhau và ba danh sách mã tài liệu cùng trỏ vào một mã. Phía dưới ghi “Lọc ứng viên, đếm điều kiện thỏa”.

Dòng kết trang:

> Sau mỗi bài, hãy giải thích vì sao thao tác vừa thực hiện vẫn bảo đảm tìm đúng dữ liệu.

Câu này tạo một nhiệm vụ xuyên suốt để sinh viên biết mình cần quan sát gì khi chạy tay.

### 2. B+-Tree — Cho sinh viên nhìn thấy khoảnh khắc phải tách

#### `lec12-s07-01` — Đưa quy tắc và hình mẫu vào đề bài

Trang còn nhiều khoảng trắng, có thể tận dụng để đặt một cây nhỏ bên phải.

**Hình đề xuất:**

- Một nút trong chứa mốc 5 với hai mũi tên xuống.
- Lá trái `[2, 3, □]`, lá phải `[5, 7, □]`.
- Nhánh trái ghi “khóa nhỏ hơn 5”, nhánh phải ghi “khóa từ 5 trở lên”.
- Một ô trống được vẽ nét đứt để biểu thị sức chứa còn lại.

Đặt bên cạnh hình ba quy ước ngắn, thống nhất với lời giải hiện có:

- Nút trong có tối đa bốn con, tương ứng tối đa ba khóa phân cách.
- Lá tràn thì chia đều và **chép khóa nhỏ nhất của lá phải lên cha**.
- Nút trong có năm con thì chia ba con bên trái, hai con bên phải và **chuyển khóa phân cách lên cha**.

Việc nêu quy ước đặc biệt quan trọng vì có nhiều cách chọn phía nhận thêm một con khi chia nút.

#### `lec12-s07-02` — Tách hai tình huống tràn thành hai lượt giải thích

Trang này chứa cả bảng tổng kết bốn lần tách và một sơ đồ khá chi tiết. Hình phía dưới có chữ nhỏ hơn đáng kể so với phần văn bản phía trên, trong khi đây lại là phần cần quan sát kỹ nhất.

**Đề xuất chia thành hai trang hoặc hai trạng thái trình chiếu lớn.**

**Trạng thái thứ nhất — Khi lá đầy**

Dùng lần chèn 7 làm ví dụ đầu tiên.

1. Hiện lá `[2, 3, 5]` và khóa 7 đang chờ chèn.
2. Hiện lá tạm `[2, 3, 5, 7]`, ô thứ tư có viền cam, ghi “4 khóa, tối đa 3”.
3. Tách thành `[2, 3]` và `[5, 7]`.
4. Vẽ mũi tên nét đứt từ 5 ở lá phải lên gốc mới `[5]`. Giữ nguyên số 5 dưới lá.

Chú thích trực tiếp:

> 5 vẫn nằm ở lá. Cha cần một bản sao để biết từ đâu bắt đầu nhánh phải.

Sau đó mới hiện bảng rút gọn cho các lần chèn 17 và 23.

**Trạng thái thứ hai — Khi cha cũng đầy**

Giữ hình hiện có của lần chèn 31, phóng lớn thành nội dung chính.

- Hiện cây ngay trước khi chèn 31.
- Tô lá `[19, 23, 29]` và thêm 31.
- Chép 29 lên cha, làm xuất hiện gốc tạm `[5 | 11 | 19 | 29]`.
- Đếm trực tiếp năm mũi tên con.
- Chia chúng thành nhóm ba và nhóm hai.
- Chuyển 19 lên gốc mới, làm biến mất 19 khỏi nút trong cũ.

Dùng cùng một quy ước màu trên cả hai hình: cam cho khóa vừa chèn, xanh cho khóa được chép, tím cho khóa được chuyển. Giữ kiểu mũi tên khác nhau để người xem vẫn phân biệt được khi không nhìn rõ màu.

**Câu hỏi dừng lớp nên đặt trước khi hiện cây cuối:**

> 29 có còn ở lá không? Sau khi 19 lên gốc mới, 19 còn ở nút trong bên trái không?

Đây là cách kiểm tra trực tiếp sinh viên đã hiểu hai thao tác hay mới chỉ nhớ hình dạng cây.

#### `lec12-s07-03` — Phóng lớn nhánh thay đổi

Hình cây hiện tại nhỏ, đặc biệt là các khoảng `[5,9)` và `[9,11)`. Ba lần chèn được mô tả bằng chữ nhưng chỉ có một hình cuối.

Nên vẽ ba trạng thái liên tiếp của nhánh trái:

- **Chèn 9:** `[5, 7, □]` thành `[5, 7, 9]`.
- **Chèn 10:** `[5, 7, 9, 10]` tách thành `[5, 7]` và `[9, 10]`, mốc 9 xuất hiện ở cha.
- **Chèn 8:** tô khoảng `[5,9)`, cho 8 đi xuống lá `[5, 7]`.

Phần cây không thay đổi được thu nhỏ và làm nhạt. Cuối lượt mới hiện lại toàn cây.

Bổ sung câu hỏi ngắn:

> Nếu tìm khóa 9, ta đi cùng nhánh với 8 hay với 10?

Câu này kiểm tra đúng điểm dễ nhầm về dấu bằng tại khóa phân cách.

### 3. Băm mở rộng — Làm rõ hai loại độ sâu trước khi tính số mục

#### `lec12-s07-04` — Giới thiệu trực quan \(g\) và \(g_j\)

Đây là một trong những trang cần sửa trước hết. Sinh viên phải thực hiện nhiều thao tác với hai đại lượng chưa được định nghĩa rõ trên mặt trang.

**Hình đề xuất:** Vẽ bảng tra nhỏ có bốn mục `00`, `01`, `10`, `11`.

- `00` và `01` cùng trỏ đến thùng A.
- `10` và `11` cùng trỏ đến thùng B.
- Tô bit đầu tiên trong mỗi cặp.
- Đặt ngoặc bao quanh hai bit của một mục, ghi “Bảng tra đọc 2 bit, \(g=2\)”.
- Đặt ngoặc bao quanh bit đầu chung của các mục trỏ đến B, ghi “Thùng B chỉ cần phân biệt 1 bit, \(g_B=1\)”.

Dưới hình ghi:

> \(g\) cho biết bảng tra đọc bao nhiêu bit đầu.
> \(g_j\) cho biết bao nhiêu bit đầu được dùng để xác định thùng \(j\).

Đưa thêm một phép tính mẫu:

\[
19\bmod 8=3=(011)_2.
\]

Tô `0`, rồi `01`, rồi `011` để cho thấy cùng một khóa được tra như thế nào khi độ sâu chung tăng.

#### `lec12-s07-05` — Thay bảng trạng thái dài bằng một lần tách được diễn giải đầy đủ

Dòng như `A (00) [17] 2; C (01) [2,3,11] 2; B (10,11) [5,7] 1` yêu cầu sinh viên giải mã nhiều thành phần cùng lúc.

Nên giữ bảng mã băm ở trên, bên dưới minh họa riêng lần chèn 17.

**Hình trước khi chèn 17:**

- Mục `0` trỏ đến A `[2, 3, 11]`.
- Mục `1` trỏ đến B `[5, 7, □]`.
- Khóa 17 có mã `001` đang đi đến A.
- A được đánh dấu đầy.

**Hình sau khi nhân đôi:**

- `00` trỏ đến A `[17]`.
- `01` trỏ đến C `[2, 3, 11]`.
- `10`, `11` cùng trỏ đến B `[5, 7]`.

Dùng màu để làm nổi bật bit thứ hai của `001`, `010`, `011`, `011`.

Chú thích quan trọng nhất:

> Trước khi tách, A chỉ có một mục trỏ đến nó. Muốn phân biệt hai thùng mới, bảng tra phải đọc thêm một bit.

Sau khi sinh viên đã hiểu lần chèn 17, dùng lần chèn 19 làm bài dự đoán. Bảng tổng hợp hiện tại có thể giữ lại để đối chiếu cuối lượt.

#### `lec12-s07-05b` — Làm nổi bật sự khác biệt giữa chèn 19 và chèn 29

Đây là trang trực quan tốt nhất của cụm băm. Đáng giữ hình trước–sau và cách khoanh các bit chung. Tuy nhiên, các số và đường nối còn nhỏ, và công thức chiếm nhiều diện tích hơn chính cấu trúc mà nó giải thích.

**Đề xuất đổi tiêu đề thành:**

> Vì sao chèn 29 chỉ cần tách B?

Phóng lớn nhóm bốn mục `100`, `101`, `110`, `111`, làm nhạt A, C và D.

- Trước tách, tô chung bit `1` và ghi `1** → B`.
- Sau tách, tô `10` và `11`, ghi `10* → B`, `11* → E`.
- Ghi rõ dấu `*` là bit có thể nhận 0 hoặc 1.

Đặt công thức ngay dưới từng hình:

\[
\underbrace{2^{3-1}}_{\text{2 bit tự do}}=4
\qquad\longrightarrow\qquad
\underbrace{2^{3-2}}_{\text{1 bit tự do}}=2
\quad\text{mục mỗi thùng.}
\]

Tách việc chèn 31 thành lượt hiện riêng. Hình hiện nay có tiêu đề “sau 29” nhưng đã có 31 trong ô nét đứt, nên sinh viên phải đọc chú thích nhỏ mới phân biệt được hai thời điểm.

Cuối trang, chốt quy tắc bằng ba nhánh:

- Thùng đầy và \(g_j<g\) → tách thùng, giữ nguyên bảng tra.
- Thùng đầy và \(g_j=g<3\) → nhân đôi bảng tra rồi tách thùng.
- Thùng đầy và \(g_j=3\) → nối thùng tràn theo quy ước của bài.

**Bài kiểm tra nhanh đề xuất:** Chèn thêm 27, có mã `011`. Thùng D `[3, 11, 19]` đã đầy và đã dùng đủ ba bit. Vẽ một thùng tràn nối với D, chứa 27.

Ví dụ bổ sung này giúp khép kín cả ba trường hợp của thuật toán.

### 4. Bitmap — Làm cho sinh viên nhìn thấy một ứng viên bị loại

#### `lec12-s07-06` — Giúp nhìn thấy sự lệch giữa khoảng chỉ mục và ngưỡng truy vấn

Trang đề bài có đủ dữ liệu, nhưng điểm khó nhất đang nằm trong hai con số 70 và 80 ở hai vùng khác nhau trên trang.

**Hình đề xuất:** Vẽ một trục lương nằm ngang, đơn vị nghìn, có các mốc 50, 60, 70 và 80.

- Chia trục thành bốn vùng S1, S2, S3, S4.
- Vẽ đường thẳng đứng tại 80, ghi “Ngưỡng truy vấn”.
- Tô màu cam vùng từ 70 đến dưới 80, ghi “Thuộc S4 nhưng chưa đạt yêu cầu”.
- Đánh dấu 72, 75 trong vùng cam và 80, 90 trong vùng đạt yêu cầu.

Đặt câu hỏi trước khi chuyển sang lời giải:

> Chỉ biết một người thuộc S4, ta đã kết luận được lương của người đó từ 80 nghìn trở lên chưa?

Sinh viên có thể tự phát hiện nhu cầu kiểm tra lại lương trước khi nhìn thấy lời giải.

#### `lec12-s07-07` — Biến bảng bit thành quá trình lọc có thể quan sát

Hạn chế lớn nhất là trong ví dụ hiện tại, ba tập hợp sau đều giống nhau:

- Bản ghi thuộc Finance.
- Bản ghi thuộc Finance và S4.
- Bản ghi thuộc Finance có lương từ 80 nghìn.

Vì vậy, sinh viên dễ cảm thấy phép AND và bước kiểm tra lương không thực sự làm thay đổi kết quả.

**Giữ nguyên bài gốc**, sau đó thêm một biến thể nhỏ để thấy tác dụng của từng bước.

Giả sử Finance gồm các bản ghi **2, 5, 9, 10**.

- Bản ghi 2 có lương 90.
- Bản ghi 5 có lương 60.
- Bản ghi 9 có lương 80.
- Bản ghi 10 có lương 72.

Hình thể hiện quá trình lọc từ trên xuống:

\[
\underbrace{\{2,5,9,10\}}_{\text{Finance}}
\xrightarrow{\text{AND S4}}
\underbrace{\{2,9,10\}}_{\text{Ứng viên}}
\xrightarrow{\text{Kiểm tra lương}}
\underbrace{\{2,9\}}_{\text{Kết quả}}.
\]

Ở bảng bitmap, làm nổi bật bốn cột tương ứng:

- Gạch bản ghi 5 tại bước AND vì không thuộc S4.
- Giữ bản ghi 10 đến bước đọc lương rồi gạch vì 72 nhỏ hơn 80.
- Tô xanh bản ghi 2 và 9 đến cuối.

Sinh viên sẽ nhìn thấy cả hai cơ chế loại bản ghi chỉ với một thay đổi nhỏ trong dữ liệu truy vấn.

Ngoài ra, nên bỏ các đường kẻ dọc nét đứt và nét liền hiện tại nếu chúng không mang ý nghĩa thuật toán. Nếu chúng biểu thị cách chia nhóm bit để xử lý, cần ghi rõ chức năng ngay trên hình.

### 5. Danh sách đảo — Dẫn từ bài toán đến nhu cầu sử dụng đống

#### `lec12-s07-08` — Cho sinh viên tự phát hiện thao tác cần tối ưu

Trang đặt bài toán rồi nhắc chi phí của đống. Khoảng suy luận giữa hai nội dung này còn lớn đối với sinh viên lần đầu học.

Nên sắp ba danh sách thành ba hàng ngang:

- `data` → `[1] [2]`
- `clean` → `[1] [3]`
- `base` → `[2] [3]`

Khoanh các ô đầu tiên, tức 1, 1, 2. Đặt ba câu hỏi theo thứ tự:

1. Mã tài liệu nhỏ nhất đang nhìn thấy là gì?
2. Có bao nhiêu danh sách đang bắt đầu bằng mã đó?
3. Sau khi bỏ hai số 1, làm thế nào tìm nhanh mã nhỏ nhất tiếp theo nếu có hàng nghìn danh sách?

Lúc này mới giới thiệu đống nhỏ nhất.

> Ta cần một cấu trúc luôn cho biết đầu danh sách nhỏ nhất và cập nhật nhanh khi một đầu danh sách thay đổi.

Câu này tạo được lý do sử dụng đống trước khi trình bày chi phí của nó.

Nên bổ sung một dòng giải thích trực tiếp ký hiệu:

> \(q\) là số danh sách, \(k\) là số từ khóa tối thiểu và \(T\) là tổng số ô trong tất cả danh sách.

Dùng ngoặc hoặc màu để nối \(T=6\) với đúng sáu ô trên hình.

#### `lec12-s07-09` — Minh họa chi tiết một lượt thay vì chỉ mô tả vòng lặp

Trang hiện tại có nhiều khoảng trắng, đủ để bổ sung hình mà không cần thu nhỏ chữ.

**Bên trái:** giữ các bước thuật toán, diễn đạt gần với thao tác trên hình hơn.

1. Đưa đầu của mỗi danh sách còn phần tử vào đống.
2. Chọn mã nhỏ nhất đang có.
3. Lấy hết các phần tử có mã này, mỗi lần lấy thì bổ sung phần tử tiếp theo từ cùng danh sách.
4. Đủ số lần xuất hiện thì xuất mã.
5. Lặp lại cho đến khi đống rỗng.

**Bên phải:** thể hiện đầy đủ lượt xử lý mã 1.

- Ban đầu đống có `(1, data)`, `(1, clean)`, `(2, base)`.
- Lấy `(1, data)`, bộ đếm thành 1. Đẩy `(2, data)`.
- Lấy `(1, clean)`, bộ đếm thành 2. Đẩy `(3, clean)`.
- Mã nhỏ nhất tiếp theo là 2. Dừng đếm mã 1 và xuất tài liệu 1.

Nếu dùng hình cây đống, cần cho thấy phần tử nhỏ nhất ở gốc. Nếu dùng các ô nằm ngang, nên ghi rõ đây là các phần tử đang có trong đống, tránh tạo ấn tượng rằng toàn bộ đống luôn được sắp tăng.

**Điểm nên nhấn mạnh:** Chỉ tăng con trỏ của danh sách vừa lấy phần tử. Những danh sách khác giữ nguyên vị trí.

#### `lec12-s07-09b` — Tách trực giác về tính đúng khỏi phép tính chi phí

Trang cuối đang gánh ba nhiệm vụ có độ khó cao cùng lúc: giải thích bất biến, minh họa ba lượt chạy và phân tích độ phức tạp.

Nên chia thành hai trạng thái trình chiếu.

**Trạng thái thứ nhất — Vì sao đếm đủ?**

Phóng lớn ba danh sách, dùng con trỏ chỉ phần tử đầu chưa xử lý. Sau lượt đầu, làm mờ hai số 1 đã lấy và giữ ba đầu danh sách còn lại là 2, 3, 2.

Đặt câu hỏi:

> Danh sách đang bắt đầu bằng 3 có thể còn số 2 ở phía sau không?

Từ câu trả lời, đưa ra lập luận theo ba bước:

1. Mỗi danh sách tăng nghiêm ngặt nên một mã chỉ xuất hiện nhiều nhất một lần trong mỗi danh sách.
2. Khi mã nhỏ nhất hiện tại là \(u\), danh sách có đầu lớn hơn \(u\) không thể còn \(u\) phía sau.
3. Lấy hết các đầu bằng \(u\) sẽ đếm đúng số danh sách chứa \(u\).

Đây là cách chuyển từ trực giác nhìn hình sang bất biến và chứng minh tính đúng.

**Trạng thái thứ hai — Chi phí đến từ đâu?**

Tận dụng đúng số liệu trên hình hiện có:

- Khởi tạo từ ba đầu danh sách.
- Lượt 1 lấy hai, đẩy hai.
- Lượt 2 lấy hai, đẩy một.
- Lượt 3 lấy hai, không đẩy.

Cộng lại có sáu lần lấy và ba lần đẩy sau khởi tạo.

Sau đó mới tổng quát hóa:

- Có tối đa \(q\) phần tử cùng tồn tại trong đống.
- Mỗi phần tử đầu vào được lấy ra đúng một lần, tổng cộng \(T\) lần.
- Mỗi phần tử được đưa vào đống nhiều nhất một lần.
- Chi phí một thao tác đống là \(O(\log q)\) khi \(q\geq2\).

\[
\underbrace{O(q)}_{\text{Khởi tạo}}
+
\underbrace{O(T\log q)}_{\text{Xử lý }T\text{ phần tử}}.
\]

Có thể ghi thêm bộ nhớ phụ \(O(q)\), vì mỗi danh sách chỉ cần giữ tối đa một đại diện trong đống.

Về độ chặt chẽ, nếu muốn bao quát cả trường hợp đề bài cho phép \(q=1\), có thể viết \(O(q+T\log(q+1))\) hoặc nói riêng trường hợp một danh sách chỉ cần duyệt tuyến tính.

**Bài kiểm tra nhanh cuối trang:** Thêm tài liệu 4 vào cuối danh sách `base`, giữ nguyên ngưỡng hai từ khóa. Sinh viên phải giải thích vì sao mã 4 vẫn được lấy ra nhưng không được xuất.

## IV. Đề xuất cải thiện mạch dẫn dắt giữa bốn bài

### 1. Dùng câu chuyển bài có nội dung thuật toán

Hiện tại, mỗi bài kết thúc rồi chuyển ngay sang đề bài tiếp theo. Có thể thêm một câu ở cuối mỗi cụm để sinh viên thấy quan hệ giữa các phương pháp.

**Từ cây sang băm — `lec12-s07-03` → `lec12-s07-04`**

> Với cùng mười khóa, nếu chỉ cần tìm đúng một khóa, liệu có thể xác định nơi chứa nó mà không đi qua các mốc so sánh của cây?

**Từ băm sang bitmap — `lec12-s07-05b` → `lec12-s07-06`**

> Nếu cần tìm cả một nhóm bản ghi thỏa nhiều điều kiện, ta có thể biểu diễn tập bản ghi bằng cách nào để kết hợp chúng nhanh?

**Từ bitmap sang danh sách đảo — `lec12-s07-07` → `lec12-s07-08`**

> Nếu có nhiều điều kiện và chỉ cần thỏa một số điều kiện trong đó, ta sẽ đếm số điều kiện mà mỗi tài liệu thỏa như thế nào?

Ba câu này giúp sinh viên chuyển từ tìm một vị trí, sang lọc một tập, rồi sang đếm mức độ thỏa mãn của từng phần tử.

### 2. Thống nhất nhịp trình bày cho mỗi bài

Áp dụng cho toàn bộ `lec12-s07-01`–`lec12-s07-09b`.

Mỗi bài nên đi qua năm bước dễ nhận biết:

1. **Dự đoán** — Đưa sinh viên đến tình huống cần quyết định.
2. **Quan sát** — Cho thấy trạng thái ngay trước thao tác.
3. **Thực hiện** — Làm nổi bật phần thay đổi và giữ nguyên phần còn lại.
4. **Giải thích** — Nêu quy tắc hoặc bất biến khiến thao tác đúng.
5. **Kiểm tra** — Thay đổi một dữ kiện nhỏ để sinh viên tự áp dụng.

Các lượt bấm nên phục vụ đúng năm bước này. Đặc biệt, sinh viên cần có thời gian nhìn trạng thái trước khi kết quả xuất hiện.

### 3. Thêm một trang kết thúc mạch

**Đề xuất thêm sau `lec12-s07-09b`, mã dự kiến `lec12-s07-10`.**

Tiêu đề:

> Sau bốn bài, ta đã học được bốn cách thu hẹp phạm vi tìm kiếm

Vẽ bốn hình nhỏ, mỗi hình kèm một câu mà sinh viên có thể tự kể lại:

- **B+-Tree:** Dùng mốc phân cách để chọn nhánh chứa khóa.
- **Băm mở rộng:** Dùng tiền tố mã băm để chọn thùng.
- **Bitmap:** Kết hợp các tập ứng viên rồi kiểm tra điều kiện còn thiếu.
- **Danh sách đảo:** Gom các mã giống nhau để đếm số từ khóa thỏa mãn.

Cuối trang đặt câu hỏi liên hệ với chủ đề của Bài 12:

> Trong mỗi phương pháp, ta đã tránh phải đọc hoặc xét những dữ liệu nào?

Câu hỏi này nối phần chạy tay trở lại động cơ xây dựng chỉ mục trên dữ liệu ngoài bộ nhớ.

## V. Thứ tự ưu tiên chỉnh sửa

Nếu thời gian biên tập có hạn, tôi đề xuất thực hiện theo thứ tự sau.

1. **`lec12-s07-04`, `lec12-s07-05`, `lec12-s07-05b`** — Định nghĩa trực quan hai độ sâu và giải thích điều kiện nhân đôi bảng tra. Đây là chỗ có nguy cơ lớn nhất khiến sinh viên chỉ biết chép lại lời giải.
2. **`lec12-s07-08`, `lec12-s07-09`, `lec12-s07-09b`** — Cho thấy nhu cầu sử dụng đống, chạy chi tiết một lượt và đếm thao tác trước khi tổng quát hóa chi phí.
3. **`lec12-s07-01`, `lec12-s07-02`, `lec12-s07-03`** — Nêu quy ước tách, minh họa riêng chép khóa và chuyển khóa, phóng lớn những nhánh thay đổi.
4. **`lec12-s07-06`, `lec12-s07-07`** — Bổ sung biến thể có ứng viên bị loại ở từng bước lọc. Đây là thay đổi nhỏ nhưng đem lại hiệu quả trực quan lớn.
5. **`lec12-s07-00` và sau `lec12-s07-09b`** — Bổ sung câu hỏi xuyên suốt, câu chuyển bài và trang tổng kết.

---

*Phạm vi đánh giá: Báo cáo dựa trên 12 ảnh chụp được cung cấp và nội dung `mach.md`. Tôi đã đối chiếu các trạng thái, mã băm, bitmap và lượt xử lý danh sách với dữ liệu của bài. Đường dẫn trực tuyến không truy cập được qua công cụ duyệt web. Bản `mach.md` được cung cấp không có dấu `⟨bấm k⟩`, nên các nhận xét về trình bày dựa trên trạng thái cuối của trang và các lượt bấm được mô tả ở trên là đề xuất. Các ví dụ bổ sung được ghi riêng để phân biệt với đề bài gốc.*

## VI. Chấm điểm

Điểm phản ánh khả năng sinh viên lần đầu học có thể tự hiểu và kể lại từ mặt trang hiện tại, trước khi áp dụng các đề xuất chỉnh sửa.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
