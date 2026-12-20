# Nhận xét của Codex: mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `40efb49` cộng thay đổi chưa commit; 5 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach1-2026-12-20.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 4,0; Mạch dẫn dắt 6,0; Trực quan hóa 4,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 4,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/1

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 5 trang của phần này, đúng thứ tự trình chiếu (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-05), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét sau chỉnh sửa — Bài 12, mạch 1
## Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ

*Báo cáo dựa trên năm ảnh chụp hiện tại, đối chiếu công thức với `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được bản trực tuyến. Năm trang trong `mach.md` đều không có lượt bấm riêng được ghi nhận.*

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Em hiểu rằng khi tìm một bản ghi trong bảng dữ liệu nằm ngoài bộ nhớ, đọc cả bảng có thể mất quá nhiều thời gian. Chẳng hạn, bảng đăng ký học cần phục vụ 100 lượt tìm mỗi giây, nhưng quét cả bảng cho từng lượt thì cần tới 4.400 mili giây. Bài học sẽ đi từ cách tính thời gian đọc dữ liệu đến các loại chỉ mục giúp giảm số khối cần đọc, rồi học cách chọn cấu trúc phù hợp với truy vấn.

### 1.2. Các phương pháp và thuật toán

#### Quét toàn bộ bảng — `lec12-s01-03`, `lec12-s01-05`

- **Ý tưởng:** Đọc hết bảng để tìm bản ghi cần thiết.
- **Cách chạy:** Em hiểu là định vị đến bảng, sau đó đọc lần lượt 400 khối nằm liền nhau.
- **Vì sao tìm được:** Nếu đọc hết các khối thì sẽ không bỏ sót nơi chứa bản ghi cần tìm.
- **Hạn chế:** Một lần quét mất 44 mili giây, quá lâu so với số lượt tìm cần phục vụ.

Cách kiểm tra các bản ghi trong từng khối, khi nào có thể dừng sớm và vì sao tìm theo khóa chính trong ví dụ lại phải quét đủ 400 khối thì **không rút ra được từ trang chiếu** (`lec12-s01-05`).

#### Tìm kiếm nhị phân — `lec12-s01-02`, `lec12-s01-03`

- **Ý tưởng:** Tận dụng thứ tự của dữ liệu để mỗi lần so sánh loại bỏ một nửa phạm vi tìm kiếm.
- **Cách chạy:** Chọn phần tử giữa dãy, so sánh với giá trị cần tìm, bỏ một nửa rồi tiếp tục trên phần còn lại.
- **Vì sao hữu ích:** Sau mỗi lần so sánh, số phần tử còn phải xét giảm nhanh.
- **Khác với quét:** Có thể bỏ qua nhiều phần tử mà không cần kiểm tra từng phần tử.

Quy tắc chọn nửa cần giữ, điều kiện kết thúc, cách áp dụng cho bảng gồm nhiều khối và cách tính số lần định vị khi tìm nhị phân thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

#### Chỉ mục nói chung — `lec12-s01-01`, `lec12-s01-05`

- **Ý tưởng:** Chỉ mục cho biết cần đọc khối nào để tìm bản ghi.
- **Cách chạy:** Em hình dung là tra chỉ mục, xác định khối cần đọc, sau đó đọc khối ấy để tìm bản ghi.
- **Vì sao hữu ích:** Nếu chỉ phải đọc vài khối thì có thể tránh việc quét cả bảng.

Chỉ mục chứa thông tin gì, làm thế nào từ khóa tìm kiếm xác định được địa chỉ khối, bản thân việc đọc chỉ mục tốn bao nhiêu thời gian và nó khác tìm nhị phân trực tiếp trên bảng ra sao thì **không rút ra được từ trang chiếu** (`lec12-s01-01`, `lec12-s01-05`).

#### Chỉ mục có thứ tự và B+-Tree — `lec12-s01-03`, `lec12-s01-04`

Em biết B+-Tree liên quan đến chỉ mục có thứ tự, có thể dùng để tìm một giá trị, tìm theo khoảng và chèn dữ liệu. Chiều cao của cây là một đại lượng cần nghiên cứu.

Cách tổ chức các nút, cách chọn đường đi trong cây, cách tìm theo khoảng, cách chèn, vì sao chiều cao ảnh hưởng đến thời gian tìm kiếm và sự khác biệt với tìm nhị phân thì **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

#### Băm tĩnh và băm mở rộng — `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`

- **Ý tưởng:** Dùng hàm băm để xác định thùng tương ứng với một khóa.
- **Cách chạy:** Lấy khóa cần tìm, đưa qua hàm băm rồi đến thùng mà hàm băm chỉ ra.
- **Vì sao hữu ích:** Em hình dung có thể đến ngay một thùng, tránh dò cả bảng.
- **Khác với tìm nhị phân:** Băm dùng một hàm để xác định nơi tìm, còn tìm nhị phân dựa vào thứ tự và so sánh.

Cách tìm tiếp trong thùng, cách xử lý nhiều khóa cùng vào một thùng, cách chèn khi thùng đầy, sự khác nhau giữa băm tĩnh và băm mở rộng cũng như bất biến cần chứng minh thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`).

#### Bitmap Index — `lec12-s01-03`, `lec12-s01-04`

Em biết có thể dùng các phép toán bitmap để trả lời truy vấn.

Mỗi bit biểu diễn điều gì, cách tạo và kết hợp các bitmap, vì sao kết quả cho biết những bản ghi cần tìm và phương pháp này khác băm ở đâu thì **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

#### Chỉ mục đảo — `lec12-s01-03`, `lec12-s01-04`

Em biết phương pháp này sử dụng các danh sách và có thao tác trộn danh sách để trả lời truy vấn.

Một danh sách chứa gì, cách trộn từng bước, tại sao kết quả trộn trả lời được truy vấn và sự khác nhau giữa danh sách đảo với bitmap thì **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

### 1.3. Các công thức chính

#### Hàm băm \(h(v)\) — `lec12-s01-02`

- \(v\) là khóa được đưa vào hàm băm.
- \(h\) là hàm băm.
- \(h(v)\) cho biết thùng tương ứng với khóa.

Em dùng kết quả để xác định nơi cần tìm. Cách tính một giá trị băm cụ thể và một thùng tương ứng với bao nhiêu khối dữ liệu thì **không rút ra được từ trang chiếu** (`lec12-s01-02`).

#### Số lần so sánh tối đa khi tìm nhị phân — `lec12-s01-02`

\[
\lfloor\log_2 s\rfloor+1
\]

- \(s\) là số phần tử trong dãy.
- Logarit cơ số hai gắn với việc liên tục chia đôi phạm vi tìm kiếm.
- Dấu ngoặc lấy phần nguyên dưới có nghĩa là làm tròn xuống.
- Sau khi cộng thêm một, em được số lần so sánh tối đa.

Vì sao phải cộng một, trường hợp nào đạt số lần so sánh tối đa và cách chuyển số lần so sánh thành số lần đọc khối thì **không rút ra được từ trang chiếu** (`lec12-s01-02`).

#### Chi phí truyền và định vị — `lec12-s01-02`

\[
t_T=0{,}1\ \text{ms},\qquad t_S=4\ \text{ms}
\]

- \(t_T\) là thời gian truyền một khối.
- \(t_S\) là thời gian một lần định vị.
- Em thấy định vị tốn thời gian bằng truyền 40 khối.

Đến trang cuối, em nhận ra hai số này được dùng để tính thời gian quét bảng.

Định vị cụ thể là thao tác gì, truyền dữ liệu từ đâu đến đâu và khi nào cần định vị lại thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

#### Số khối của bảng `takes` — `lec12-s01-02`

\[
\underbrace{10\,000}_{n_r}/
\underbrace{25}_{f_r}
=\underbrace{400}_{b_r}
\]

- \(n_r\) là tổng số bản ghi của bảng.
- \(f_r\) là số bản ghi chứa trong một khối.
- \(b_r\) là số khối chứa bảng.

Em lấy 10.000 bản ghi chia cho 25 bản ghi mỗi khối, được 400 khối. Kết quả này cho biết phải truyền bao nhiêu khối nếu quét hết bảng.

Đây là công thức em có thể kể lại đầy đủ nhất.

#### Thời gian quét một lần — `lec12-s01-05`

\[
400\cdot0{,}1+4=44\ \text{ms}
\]

- 400 là số khối của bảng.
- 0,1 mili giây là thời gian truyền một khối.
- Nhân hai số này được 40 mili giây truyền dữ liệu.
- Cộng thêm 4 mili giây định vị được 44 mili giây cho một lần quét.

Em dùng 44 mili giây để tính thời gian phục vụ nhiều lượt tìm.

Em đoán vì 400 khối nằm liền nhau nên chỉ cần định vị một lần. Quy tắc giải thích vì sao chỉ cộng 4 mili giây một lần và trường hợp nào phải cộng nhiều lần thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

#### Thời gian phục vụ 100 lượt tìm — `lec12-s01-05`

\[
100\cdot44=4\,400\ \text{ms}>1\,000\ \text{ms}
\]

- 100 là số lượt tìm cần phục vụ trong một giây.
- 44 mili giây là thời gian một lần quét.
- 4.400 mili giây là tổng thời gian của 100 lần quét.
- 1.000 mili giây là thời gian có trong một giây.

Em hiểu rằng quét cả bảng cho từng lượt tìm sẽ không đáp ứng được yêu cầu.

Giả thiết nào cho phép cộng trực tiếp thời gian của 100 lượt tìm, dữ liệu có được giữ lại trong bộ nhớ sau lần đọc đầu hay không và một phương pháp mới được phép tốn bao nhiêu thời gian mỗi lượt thì **không rút ra được từ trang chiếu** (`lec12-s01-05`).

---

## 2. Đánh giá việc tiếp thu nhận xét lần trước

**Bản chỉnh sửa đã khắc phục được một bước tính quan trọng trên trang cuối. Các đề xuất về trình tự dẫn dắt, hình minh họa và cơ chế hoạt động của chỉ mục vẫn gần như nguyên trạng.**

Điểm tiến bộ có thể nhận thấy ngay trong mục Kể lại như sinh viên là lần này sinh viên đã giải thích được nguồn gốc số 44 ms bằng các dữ kiện cụ thể.

### 2.1. Bổ sung phép tính 44 ms — Đã thực hiện tốt phần tính toán

**Trang `lec12-s01-05`.**

Lần trước, sinh viên gặp ngay phép tính \(100\cdot44\) mà chưa được thấy cách suy ra 44.

Bản hiện tại đã bổ sung:

\[
400\cdot0{,}1+4=44\ \text{ms}.
\]

Đây là thay đổi đúng trọng tâm và có giá trị sư phạm rõ rệt.

- Số 400 liên kết trực tiếp với ví dụ `takes` ở `lec12-s01-02`.
- Hai số 0,1 và 4 đã được phân biệt bằng màu.
- Hai dòng công thức tạo thành chuỗi suy luận từ một lần quét đến 100 lần quét.
- Phép tính đủ lớn, dễ đọc và nằm ở vị trí nổi bật.

**Mức hoàn thành:** Tốt về số học, một phần về giải thích mô hình.

Sinh viên đã biết **tính thế nào**, nhưng vẫn phải tự suy ra **vì sao đếm như vậy**.

### 2.2. Minh họa định vị và truyền khối — Mới thực hiện một phần nhỏ

**Trang `lec12-s01-02`, `lec12-s01-05`.**

Việc tô màu 0,1 và 4 là một bước cải thiện. Tuy nhiên, màu chưa được gắn với hình ảnh thao tác hoặc nhãn giải thích ngay cạnh công thức.

Các đề xuất lần trước còn thiếu gồm:

- Dãy 400 khối liên tiếp.
- Mũi tên định vị đến khối đầu tiên.
- Mũi tên truyền dữ liệu qua các khối.
- Thanh thời gian gồm 4 ms định vị và 40 ms truyền.
- Giả thiết về bộ nhớ đệm và cách phục vụ yêu cầu.

Do đó, hiệu quả trực quan của thay đổi còn hạn chế.

### 2.3. Đưa bài toán trung tâm lên đầu — Chưa thực hiện

**Trang `lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04`, `lec12-s01-05`.**

Trình tự vẫn là:

> Giới thiệu → Tiên quyết → Mục tiêu → Nội dung → Bài toán.

Sinh viên vẫn phải đi qua hai danh sách khá dài trước khi biết vì sao cần nghiên cứu các cấu trúc đã được liệt kê.

Đặc biệt, `lec12-s01-02` đã đưa ra đúng những con số cần để giải bài toán, nhưng phải qua hai trang khác mới sử dụng. Khoảng cách này làm yếu liên kết giữa dữ kiện và câu hỏi.

### 2.4. Chuyển yêu cầu thành ngân sách 10 ms mỗi lượt — Chưa thực hiện

**Trang `lec12-s01-05`.**

Trang hiện tại kết thúc bằng câu hỏi:

> Cấu trúc nào chỉ đọc vài khối?

Câu hỏi vẫn gợi mở tốt, nhưng sinh viên chưa có tiêu chuẩn để đánh giá một cấu trúc cụ thể.

Đọc ba khối, năm khối hay mười khối có đủ nhanh không? Điều này còn phụ thuộc vào số lần định vị.

Đề xuất lần trước về ngân sách 10 ms mỗi lượt vẫn rất cần thiết.

### 2.5. Cho sinh viên nhìn thấy một chỉ mục hoạt động — Chưa thực hiện

**Trang `lec12-s01-01`, `lec12-s01-05`.**

Câu giới thiệu công dụng của chỉ mục vẫn được giữ lại, đây là điểm tốt. Tuy nhiên, cả năm trang vẫn chưa có hình minh họa một mục chỉ mục gồm khóa và địa chỉ khối.

Vì vậy, sau phần mở đầu, sinh viên có thể nói được **chỉ mục có ích gì**, nhưng chưa thể tự minh họa **chỉ mục giúp tìm một bản ghi bằng cách nào**.

Đây hiện là thiếu sót lớn nhất của mạch.

### 2.6. Gộp mục tiêu và nội dung thành bản đồ bài học — Chưa thực hiện

**Trang `lec12-s01-03`, `lec12-s01-04`.**

Hai danh sách vẫn tồn tại riêng biệt. Các thuật ngữ B+-Tree, băm mở rộng, bitmap và danh sách đảo tiếp tục xuất hiện trước khi sinh viên có hình dung về chúng.

Cụm “nêu giả thiết làm nó hỏng” cũng chưa được sửa, vẫn dễ gây nhầm lẫn giữa tính đúng đắn và hiệu năng.

### 2.7. Gắn kiến thức tiên quyết với ví dụ trực quan — Chưa thực hiện

**Trang `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`.**

Các đề xuất về ví dụ tìm nhị phân trên tám khối, băm vào bốn thùng, cây có các mốc phân chia, bitmap và danh sách đảo trả lời cùng một truy vấn chưa xuất hiện.

Cách đặt dấu ngoặc dưới các số 10.000, 25 và 400 vẫn được giữ lại. Đây là một điểm mạnh đã có từ bản trước và nên tiếp tục phát huy.

---

## 3. Những vấn đề cần sửa trước hết

### 3.1. Làm cho sinh viên nhìn thấy vì sao chỉ định vị một lần

**Trang `lec12-s01-02`, `lec12-s01-05` — ưu tiên cao nhất.**

Hiện tại, sinh viên nhìn thấy:

\[
400\cdot0{,}1+4=44.
\]

Một câu hỏi rất tự nhiên của người mới học là:

> Mỗi khối đều cần định vị và truyền, vậy tại sao không tính \(400\times(4+0{,}1)\)?

Câu hỏi này chạm đúng bản chất của mô hình chi phí I/O. Nếu giải thích được ngay ở đây, sinh viên sẽ có cơ sở để hiểu những thuật toán tiếp theo.

#### Hình đề xuất cho `lec12-s01-05`

Vẽ một dãy khối nằm ngang:

\[
\boxed{B_1}\ \boxed{B_2}\ \boxed{B_3}\ \cdots\ \boxed{B_{399}}\ \boxed{B_{400}}
\]

- Một mũi tên **xanh** từ vị trí ban đầu đến \(B_1\), ghi “Định vị một lần — 4 ms”.
- Một mũi tên **cam** chạy dọc từ \(B_1\) đến \(B_{400}\), ghi “Truyền liên tiếp 400 khối — 40 ms”.
- Dưới dãy khối, đặt một thanh thời gian gồm đoạn xanh chiếm khoảng 9% và đoạn cam chiếm khoảng 91% chiều dài.

Giữ màu của hai đại lượng giống với công thức hiện tại, đồng thời dùng chính các màu ấy trên `lec12-s01-02`.

Công thức nên được viết thành:

\[
\underbrace{1\times4}_{\text{định vị}}
+
\underbrace{400\times0{,}1}_{\text{truyền khối}}
=
44\ \text{ms}.
\]

Đặt một câu giải thích ngay dưới hình:

> Trong mô hình này, các khối nằm liền nhau nên sau khi định vị đến khối đầu, thiết bị có thể đọc tiếp các khối còn lại.

Sinh viên lúc này có thể chỉ vào hình và giải thích nguồn gốc từng số.

### 3.2. Làm rõ giả thiết của bài toán 100 lượt tìm

**Trang `lec12-s01-05` — ưu tiên cao nhất.**

Cách diễn đạt hiện tại dễ khiến sinh viên thắc mắc về ba vấn đề.

- Tìm theo khóa chính có nhất thiết đọc hết bảng không?
- Sau lần quét đầu tiên, dữ liệu có còn trong bộ nhớ không?
- Vì sao thời gian của 100 lượt tìm được cộng trực tiếp?

Nên bổ sung một dòng giả thiết ngắn:

> Giả sử một thiết bị phục vụ lần lượt các yêu cầu, dữ liệu chưa có trong bộ nhớ đệm và mỗi lượt tìm đều quét đủ 400 khối.

Có thể chọn tình huống cụ thể hơn để giải thích việc quét đủ bảng:

> Xét trường hợp khóa cần tìm không tồn tại trong bảng chưa được sắp xếp và chưa có chỉ mục.

Điều này giúp sinh viên hiểu 44 ms là chi phí của trường hợp đang xét.

Sau đó có thể đặt câu hỏi phụ:

> Nếu tìm thấy bản ghi sau khi đọc 200 khối thì đã đủ nhanh chưa?

\[
4+200\times0{,}1=24\ \text{ms}.
\]

Ngay cả trong tình huống này, thời gian vẫn vượt ngân sách trung bình 10 ms mỗi lượt.

Đây cũng là một cách thực hiện mục tiêu học tập về nhận diện giả thiết ngay từ ví dụ đầu tiên.

### 3.3. Biến “vài khối” thành mục tiêu có thể kiểm tra

**Trang `lec12-s01-05` — ưu tiên cao.**

Bổ sung phép tính:

\[
\frac{1\,000\ \text{ms}}{100\ \text{lượt}}
=10\ \text{ms/lượt}.
\]

Sinh viên lập tức có một chuẩn để so sánh các phương pháp.

#### Hình đề xuất

Vẽ bốn thanh ngang trên cùng một trục thời gian, có đường thẳng đứng tại 10 ms.

- Quét 400 khối liên tiếp — **44 ms**.
- Đọc ba khối rời rạc — **12,3 ms**.
- Đọc hai khối rời rạc — **8,2 ms**.
- Đọc một khối — **4,1 ms**.

Các thanh đọc khối rời rạc được tính với giả thiết mỗi khối cần một lần định vị mới.

Tô nổi bật hai thanh nằm trong ngân sách.

Có thể kết trang bằng câu hỏi:

> Nếu mỗi lần đọc đều phải định vị lại, làm thế nào tìm được bản ghi với hai lần đọc khối?

Đặc biệt, nên cho sinh viên so sánh thêm hai trường hợp cùng đọc ba khối:

\[
\begin{aligned}
\text{Ba khối liên tiếp}&:\quad 4+3\times0{,}1=4{,}3\ \text{ms},\\
\text{Ba khối rời rạc}&:\quad 3\times(4+0{,}1)=12{,}3\ \text{ms}.
\end{aligned}
\]

Đây là một ví dụ rất đáng giá. Cùng đọc ba khối nhưng một trường hợp đáp ứng yêu cầu, trường hợp kia vượt ngân sách.

Sinh viên sẽ tự nhận ra lý do phải đếm cả số lần truyền lẫn số lần định vị.

### 3.4. Minh họa một chỉ mục thực sự hoạt động

**Trang `lec12-s01-01`, `lec12-s01-05` — ưu tiên cao.**

Nên dành riêng một trang trong năm trang hiện có cho ví dụ này, bằng cách gộp trang mục tiêu và nội dung.

#### Hình đề xuất — Tìm bản ghi có khóa 138

Dùng một bảng thu nhỏ gồm tám khối, mỗi khối chứa 25 bản ghi, khóa được sắp xếp tăng dần.

Vẽ tám hình chữ nhật nằm ngang:

- \(B_1\) chứa khóa 1–25.
- \(B_2\) chứa khóa 26–50.
- \(B_3\) chứa khóa 51–75.
- \(B_4\) chứa khóa 76–100.
- \(B_5\) chứa khóa 101–125.
- \(B_6\) chứa khóa 126–150.
- \(B_7\) chứa khóa 151–175.
- \(B_8\) chứa khóa 176–200.

Phía trên đặt câu hỏi **Khóa 138 nằm ở đâu?**

Cho sinh viên xem lần lượt ba cách tìm trên cùng dãy khối.

**Cách 1 — Quét từ đầu**

Tô sáng lần lượt từ \(B_1\) đến \(B_6\), sau đó khoanh khóa 138.

Chú thích “Đã đọc 6 khối dữ liệu”.

**Cách 2 — Tìm nhị phân**

- Đọc \(B_4\), thấy khóa lớn nhất là 100.
- Vì 138 lớn hơn 100, làm mờ bốn khối đầu.
- Đọc \(B_6\), tìm thấy khóa 138.

Chú thích “Đã đọc 2 khối dữ liệu”.

**Cách 3 — Tra chỉ mục**

Vẽ thêm một khối chỉ mục chứa các mốc khóa đầu tiên và địa chỉ khối dữ liệu:

\[
1\to B_1,\quad26\to B_2,\quad\ldots,\quad
126\to B_6,\quad151\to B_7,\quad176\to B_8.
\]

Tô sáng hai mốc 126 và 151. Vẽ mũi tên từ mục 126 đến \(B_6\).

Chú thích:

> 138 nằm từ mốc 126 đến trước mốc 151. Đọc \(B_6\) và kiểm tra bản ghi 138.

Kết quả là đọc một khối chỉ mục và một khối dữ liệu.

**Một chi tiết nên khai thác:** Trong ví dụ này, tìm nhị phân và tra chỉ mục đều tình cờ cần hai lần đọc. Đây là cơ hội tốt để hỏi sinh viên liệu hai phương pháp có luôn tương đương hay không.

Thử đổi khóa cần tìm thành 188:

- Tìm nhị phân theo quy ước chọn giữa bên trái sẽ đọc \(B_4,B_6,B_7,B_8\).
- Chỉ mục vẫn dẫn đến \(B_8\) sau khi đọc khối chỉ mục.

Qua đó, sinh viên thấy rõ lợi ích của việc lưu các mốc vào một cấu trúc nhỏ hơn.

Cần ghi rõ giả thiết toàn bộ chỉ mục của **ví dụ tám khối** nằm vừa một khối. Chưa thể kết luận điều tương tự cho bảng `takes` 400 khối khi chưa biết kích thước mỗi mục chỉ mục.

Kết trang bằng câu hỏi:

> Nếu bản thân chỉ mục cũng lớn đến mức phải đọc nhiều khối thì sao?

Đây là bước dẫn rất tự nhiên đến chỉ mục nhiều mức và B+-Tree.

---

## 4. Góp ý cụ thể theo từng trang

### `lec12-s01-01` — Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ

**Điểm tốt**

Câu “Chỉ mục cho biết cần đọc khối nào để tìm bản ghi, khỏi đọc cả bảng” vẫn là một câu giới thiệu ngắn gọn, dễ nhớ.

**Điểm cần sửa**

Tiêu đề và thông tin hành chính chiếm phần lớn sự chú ý. Sinh viên chưa nhìn thấy vấn đề cụ thể và cũng chưa hình dung được dữ liệu ngoài bộ nhớ được đọc như thế nào.

**Đề xuất**

Giữ tên bài, thu gọn thông tin học phần xuống chân trang, đưa yêu cầu của `lec12-s01-05` lên ngay dưới tiêu đề:

> Bảng đăng ký học có 10.000 bản ghi. Mỗi giây cần tìm 100 bản ghi theo khóa chính. Đọc cả bảng có kịp không?

Dùng khoảng trống bên phải để vẽ:

- Một thiết bị lưu trữ gồm nhiều khối.
- Một vùng RAM nhỏ.
- Một khối đang được chuyển vào RAM.
- Một bản ghi được tô nổi bật bên trong khối đó.

Chú thích:

> Muốn kiểm tra một bản ghi chưa có trong RAM, hệ thống phải đọc khối chứa nó.

Hình này sẽ giúp sinh viên hiểu ngay vì sao bài giảng đo chi phí bằng khối.

### `lec12-s01-02` — Tiên quyết và quy ước

**Điểm tốt**

Phép tính có dấu ngoặc dưới từng số vẫn là phần trình bày toán học tốt nhất của mạch. Nên giữ nguyên cách liên kết giữa số liệu và ký hiệu này.

**Điểm cần sửa**

Trang đang đặt cạnh nhau ba nội dung có chức năng khác nhau:

1. Mô hình chi phí đọc dữ liệu.
2. Hàm băm và tìm kiếm nhị phân.
3. Cách tính số khối của bảng.

Riêng hàng “\(s\) phần tử” đứng tách khỏi hàng “Nhị phân” khiến người học khó thấy ngay công thức thuộc phương pháp nào.

**Đề xuất**

Đổi tiêu đề thành **Một bảng dữ liệu được lưu và đọc như thế nào?**

Chia trang thành hai vùng:

- Bên trái minh họa 10.000 bản ghi được xếp thành 400 khối, phóng to một khối có 25 ô nhỏ.
- Bên phải minh họa thao tác định vị 4 ms và truyền một khối 0,1 ms.

Bên dưới giữ phép tính hiện có và có thể bổ sung quy tắc tổng quát khi các khối được lấp đầy tối đa:

\[
b_r=\left\lceil\frac{n_r}{f_r}\right\rceil.
\]

Đặt câu hỏi kiểm tra:

> Nếu có 10.001 bản ghi thì cần 400 hay 401 khối?

Chuyển nhị phân và hàm băm đến gần nơi sử dụng. Nếu cần giữ cả hai trên trang này, nên gộp công thức số lần so sánh vào cùng hàng với tìm nhị phân.

Đối với công thức \(\lfloor\log_2s\rfloor+1\), có thể minh họa trường hợp xấu nhất trên tám phần tử:

\[
8\longrightarrow4\longrightarrow2\longrightarrow1.
\]

Đánh số lần so sánh từ 1 đến 4 dưới bốn phạm vi. Vòng cuối cùng vẫn cần kiểm tra phần tử còn lại, từ đó sinh viên hiểu được số cộng một.

### `lec12-s01-03` — Mục tiêu học tập

**Điểm tốt**

Các động từ tính, tra cứu, chèn, chứng minh và lựa chọn đều thể hiện được yêu cầu học tập cụ thể. Nên giữ mức độ học thuật này.

**Điểm cần sửa**

Sinh viên phải tiếp nhận nhiều tên cấu trúc và nhiệm vụ chứng minh trước khi biết chúng dùng để trả lời câu hỏi nào.

**Đề xuất viết lại**

1. **Đọc dữ liệu tốn bao lâu?** Tính chi phí quét và tìm nhị phân theo số lần truyền, định vị.
2. **Tìm một khóa hoặc một khoảng khóa thế nào?** Tra cứu, chèn trên B+-Tree và chứng minh cận chiều cao.
3. **Có thể tính trực tiếp nơi cần tìm không?** Tra cứu, chèn trên băm tĩnh và băm mở rộng, chứng minh bất biến.
4. **Tìm bản ghi thỏa nhiều điều kiện thế nào?** Kết hợp bitmap, trộn danh sách đảo và tính chi phí.
5. **Nên chọn cấu trúc nào?** So sánh chi phí và chỉ ra điều kiện khiến mỗi phương pháp mất hiệu quả.

Câu thứ năm cũng giải quyết sự mơ hồ của cụm “làm nó hỏng”. Nếu giảng viên muốn đề cập cả tính đúng đắn, có thể viết rõ “phân biệt điều kiện bảo đảm tính đúng đắn và điều kiện bảo đảm hiệu năng”.

### `lec12-s01-04` — Nội dung

**Điểm tốt**

Danh sách đầy đủ, có tài liệu đọc trước và thể hiện rõ phạm vi của bài giảng.

**Điểm cần sửa**

Bảy mục đều được trình bày với mức nhấn gần tương đương. Trang này có nhiều nội dung trùng với `lec12-s01-03` và chưa giúp sinh viên hiểu quan hệ giữa các phương pháp.

**Đề xuất**

Gộp với `lec12-s01-03` thành sơ đồ lựa chọn theo truy vấn.

Phía trên là một ô chung:

> Đếm số lần định vị và truyền khối.

Bên dưới chia thành ba nhánh:

- **Tìm một khóa hoặc một khoảng khóa** → Chỉ mục có thứ tự, B+-Tree.
- **Tìm chính xác một khóa** → Băm tĩnh, băm mở rộng.
- **Kết hợp nhiều điều kiện** → Bitmap, chỉ mục đảo.

Ba nhánh cùng dẫn đến ô cuối:

> So sánh chi phí, kiểm tra giả thiết và chọn cấu trúc.

Giữ tài liệu đọc trước ở dải dưới cùng. Có thể tiếp tục dùng các nhánh làm liên kết điều hướng đến từng phần của bài giảng.

Sơ đồ nên thể hiện đây là những hướng giải quyết tiêu biểu. Chẳng hạn, B+-Tree cũng hỗ trợ tìm chính xác một khóa.

### `lec12-s01-05` — Vấn đề trung tâm

**Đây là trang tiến bộ nhất sau chỉnh sửa.**

Phép tính mới làm cho ví dụ có tính liên tục và thuyết phục hơn. Tuy nhiên, cả bài toán và lời giải hiện cùng xuất hiện trong một khung, khiến sinh viên ít có cơ hội tự dự đoán.

Nên tổ chức thành các lượt bấm sau:

1. Hiện bảng `takes` gồm 400 khối liên tiếp và yêu cầu 100 lượt tìm mỗi giây.
2. Hiện dãy khối, đặt câu hỏi cần định vị bao nhiêu lần và truyền bao nhiêu khối.
3. Hiện hình thời gian 4 ms cộng 40 ms và kết quả 44 ms.
4. Hiện phép tính 4.400 ms so với 1.000 ms.
5. Hiện ngân sách 10 ms mỗi lượt, sau đó đặt câu hỏi về hai lần đọc khối rời rạc.

Có thể đổi tiêu đề thành câu hỏi cụ thể hơn:

> **Quét cả bảng có đáp ứng được 100 lượt tìm mỗi giây?**

Sinh viên sẽ biết ngay mình cần tìm câu trả lời gì khi trang xuất hiện.

---

## 5. Minh họa tối thiểu cho các phương pháp được giới thiệu

**Trang `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`.**

Đây là mạch mở đầu nên chưa cần trình bày đầy đủ thuật toán chèn, tách nút hoặc chứng minh bất biến. Tuy nhiên, mỗi tên phương pháp nên đi kèm ít nhất một thao tác đặc trưng mà sinh viên có thể kể lại.

### 5.1. B+-Tree — Chọn đường theo các mốc khóa

**Trang `lec12-s01-03`, `lec12-s01-04`.**

Vẽ một cây nhỏ gồm:

- Nút gốc có hai mốc 76 và 151.
- Ba nút lá tương ứng với ba miền khóa.
- Các lá nối với nhau bằng mũi tên ngang.

Với khóa 138, tô sáng đường từ gốc đến lá giữa.

Với khoảng 138–160, giữ đường đi trên rồi tô thêm liên kết từ lá giữa sang lá phải.

Chú thích:

> Tìm một khóa bằng cách đi xuống cây. Tìm một khoảng bằng cách đi tiếp qua các lá.

Nếu mỗi nút chiếm một khối, sinh viên cũng bắt đầu hiểu vì sao chiều cao cây có liên quan đến chi phí I/O.

### 5.2. Băm — Tính nơi cần tìm

**Trang `lec12-s01-02`, `lec12-s01-03`.**

Vẽ bốn thùng đánh số từ 0 đến 3.

Đưa khóa 138 qua một hộp ghi “Lấy phần dư khi chia cho 4”, vẽ mũi tên đến thùng 2.

Đưa tiếp khóa 142 vào cùng thùng.

Đặt câu hỏi:

> Hai khóa cùng vào thùng 2. Nếu thùng đã đầy thì làm thế nào?

Hình này tạo động cơ cho việc nghiên cứu xử lý tràn và băm mở rộng.

### 5.3. Bitmap — Giữ các cột thỏa đồng thời hai điều kiện

**Trang `lec12-s01-03`, `lec12-s01-04`.**

Sử dụng sáu bản ghi đăng ký học, đánh số từ 1 đến 6.

```text
Mã bản ghi       1  2  3  4  5  6

Môn CSDL         1  0  1  1  0  0
Học kỳ 1         0  1  1  1  0  1
                 ─────────────────
Thỏa cả hai      0  0  1  1  0  0
```

Ghi chú mỗi cột ứng với một bản ghi, bit 1 nghĩa là thỏa điều kiện. Tô nổi bật hai cột 3 và 4.

Sinh viên có thể nhìn hình và tự thực hiện phép AND theo từng cột.

### 5.4. Chỉ mục đảo — Tìm mã bản ghi chung

**Trang `lec12-s01-03`, `lec12-s01-04`.**

Giữ nguyên dữ liệu của hình bitmap.

- Danh sách môn CSDL gồm `[1, 3, 4]`.
- Danh sách học kỳ 1 gồm `[2, 3, 4, 6]`.

Vẽ hai con trỏ trên hai danh sách đã sắp xếp. Khi hai số khác nhau, dịch con trỏ đang chỉ vào số nhỏ hơn. Khi hai số bằng nhau, giữ số đó rồi dịch cả hai con trỏ.

Kết quả thu được là `[3, 4]`.

Đặt hình này cạnh hình bitmap để sinh viên thấy cùng một truy vấn và cùng một kết quả có thể được xử lý bằng hai cách biểu diễn dữ liệu khác nhau.

---

## 6. Phương án sắp xếp lại trong đúng năm trang

Có thể giữ nguyên số trang và phần lớn nội dung hiện tại. Thay đổi quan trọng nhất là dành một trang để sinh viên thực sự nhìn thấy chỉ mục hoạt động.

### Trang 1 — Đọc cả bảng có kịp không?

*Nguồn từ `lec12-s01-01` và `lec12-s01-05`.*

Giới thiệu 10.000 bản ghi đăng ký học, yêu cầu 100 lượt tìm mỗi giây và hình dữ liệu được chuyển từ thiết bị lưu trữ vào RAM.

### Trang 2 — Một lần đọc dữ liệu tốn bao lâu?

*Nguồn từ `lec12-s01-02`.*

Giải thích 25 bản ghi mỗi khối, 400 khối, định vị 4 ms và truyền một khối 0,1 ms.

Kết thúc bằng câu hỏi “Đọc hết 400 khối liên tiếp mất bao lâu?”.

### Trang 3 — Quét bảng có đáp ứng được yêu cầu?

*Nguồn từ `lec12-s01-05`.*

Giữ phép tính mới bổ sung, thêm dãy khối và thanh thời gian. So sánh 44 ms với ngân sách 10 ms mỗi lượt, sau đó đặt mục tiêu hai lần đọc khối rời rạc.

### Trang 4 — Làm sao biết cần đọc khối nào?

*Phát triển từ `lec12-s01-01` và `lec12-s01-02`.*

Minh họa tìm khóa 138 trên tám khối bằng quét, tìm nhị phân và tra chỉ mục. Đổi sang khóa 188 để sinh viên nhận ra sự khác biệt giữa các phương pháp.

Kết trang bằng câu hỏi về trường hợp chỉ mục quá lớn để nằm trong một khối.

### Trang 5 — Chọn cấu trúc theo truy vấn

*Gộp `lec12-s01-03` và `lec12-s01-04`.*

Đưa sơ đồ các hướng giải quyết, mỗi hướng có một hình nhỏ và một câu hỏi đặc trưng. Giữ yêu cầu phân tích chi phí, chứng minh và lựa chọn cấu trúc.

Sau năm trang, sinh viên nên có thể tự kể lại:

> Bảng có 400 khối. Vì các khối nằm liền nhau, quét hết cần một lần định vị và 400 lần truyền, tổng cộng 44 ms. Trong khi đó, mỗi lượt tìm chỉ có ngân sách trung bình 10 ms. Nếu có một chỉ mục đủ nhỏ, em có thể đọc chỉ mục để biết địa chỉ rồi đọc khối chứa bản ghi. Phần tiếp theo sẽ nghiên cứu cách tổ chức những chỉ mục như vậy khi dữ liệu lớn và truy vấn đa dạng.

Đây là mức hiểu phù hợp để kết thúc phần mở đầu.

---

## 7. Thứ tự ưu tiên cho lần chỉnh sửa tiếp theo

1. **`lec12-s01-02`, `lec12-s01-05` — Hoàn thiện phần vừa sửa.** Giữ phép tính 44 ms, bổ sung hình định vị, truyền khối và các giả thiết. Đây là thay đổi nhỏ có thể đem lại hiệu quả ngay.
2. **`lec12-s01-01`, `lec12-s01-05` — Minh họa cơ chế chỉ mục.** Cho sinh viên thực hiện một lần tra cứu từ khóa đến địa chỉ khối và tìm thấy bản ghi.
3. **`lec12-s01-05` — Bổ sung ngân sách 10 ms.** Dùng hai và ba khối rời rạc để sinh viên có tiêu chuẩn đánh giá phương pháp.
4. **`lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04`, `lec12-s01-05` — Đưa vấn đề lên đầu, gộp hai danh sách.** Tạo chỗ cho ví dụ chỉ mục mà vẫn giữ năm trang.
5. **`lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04` — Hoàn thiện trực quan thuật toán.** Bổ sung các hình nhỏ về tìm nhị phân, cây, băm, bitmap và danh sách đảo tại nơi phù hợp.

## 8. Chấm điểm

So với bản trước, tiến bộ rõ nhất nằm ở tiêu chí **Liên kết ví dụ–toán**, từ 5,5 lên 7,5. Việc bổ sung phép tính 44 ms cũng cải thiện phần nào mạch suy luận và sự cân bằng giữa trực giác với phân tích định lượng.

Các tiêu chí về hiểu trực quan thuật toán và chuyển từ lý thuyết đến thuật toán vẫn còn thấp vì sinh viên chưa được quan sát một lần tra cứu chỉ mục hoàn chỉnh. Phần mở đầu chưa cần triển khai đầy đủ từng thuật toán, nhưng cần đủ hình ảnh để người học hình dung được cơ chế chung.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 4,0 |
| Mạch dẫn dắt | 6,0 |
| Trực quan hóa | 4,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 4,5 |
