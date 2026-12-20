# Nhận xét của Codex: mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `13ce00c`; 5 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach1-2026-12-20-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 4,5; Mạch dẫn dắt 6,5; Trực quan hóa 4,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 5,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

*Báo cáo dựa trên năm ảnh chụp hiện tại, đối chiếu công thức với `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được bản trực tuyến. Cả năm trang trong `mach.md` đều không có lượt bấm riêng được ghi nhận.*

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Khi dữ liệu nằm ngoài bộ nhớ, tìm một bản ghi bằng cách đọc cả bảng có thể mất quá nhiều thời gian. Chẳng hạn, bảng đăng ký học cần phục vụ 100 lượt tìm mỗi giây, tức là trung bình chỉ có 10 mili giây cho mỗi lượt, trong khi quét cả bảng mất 44 mili giây. Em sẽ học cách tính chi phí đọc dữ liệu, tìm hiểu các loại chỉ mục giúp giảm số khối phải đọc, rồi lựa chọn cấu trúc phù hợp với từng truy vấn.

### 1.2. Các phương pháp và thuật toán

#### Quét toàn bộ bảng — `lec12-s01-03`, `lec12-s01-05`

**Ý tưởng.** Đọc lần lượt các khối của bảng để tìm bản ghi cần thiết.

**Cách chạy em hình dung được:**

1. Định vị đến đầu bảng.
2. Đọc lần lượt 400 khối nằm liền nhau.
3. Tìm bản ghi có khóa cần tìm trong dữ liệu đã đọc.

Nếu đọc hết bảng thì em sẽ không bỏ sót nơi có thể chứa bản ghi. Đây là cách đầu tiên để so sánh với những phương pháp tìm kiếm khác.

Tuy nhiên, tại sao tìm theo khóa chính lại phải đọc đủ 400 khối, có được dừng khi tìm thấy bản ghi hay không và khi nào phải định vị lại thì **không rút ra được từ trang chiếu** (`lec12-s01-05`).

#### Tìm kiếm nhị phân — `lec12-s01-02`, `lec12-s01-03`

**Ý tưởng.** Tận dụng thứ tự của dữ liệu để loại bỏ một nửa phạm vi tìm kiếm sau mỗi lần so sánh.

**Cách chạy em hình dung được:**

1. Bắt đầu với một dãy đã sắp xếp.
2. So sánh khóa cần tìm với phần tử giữa.
3. Bỏ một nửa dãy.
4. Tiếp tục trên phần còn lại.

Phạm vi tìm kiếm nhỏ đi nhanh chóng. So với quét, em có thể bỏ qua nhiều phần tử mà không cần đọc từng phần tử.

Quy tắc chọn nửa cần giữ, trường hợp tìm thấy hoặc kết luận không có khóa, cách thực hiện trên các khối dữ liệu và số lần định vị tương ứng thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

#### Chỉ mục nói chung — `lec12-s01-01`, `lec12-s01-05`

**Ý tưởng.** Dùng một cấu trúc cho biết cần đọc khối nào để tìm bản ghi.

**Cách chạy em hình dung được:**

1. Đưa khóa cần tìm vào chỉ mục.
2. Tìm ra khối cần đọc.
3. Đọc khối đó để tìm bản ghi.

Cách này có thể giúp tránh đọc cả bảng. Em hiểu rằng thay vì lần lượt thử các khối, mình có thông tin hướng dẫn đến nơi cần tìm.

Chỉ mục lưu những gì, làm thế nào từ một khóa tìm ra địa chỉ khối, bản thân việc tra chỉ mục cần bao nhiêu lần đọc và cách này khác tìm nhị phân trực tiếp trên bảng ra sao thì **không rút ra được từ trang chiếu** (`lec12-s01-01`, `lec12-s01-05`).

#### Chỉ mục có thứ tự và B+-Tree — `lec12-s01-03`, `lec12-s01-04`

Em biết B+-Tree thuộc phần chỉ mục có thứ tự, hỗ trợ tìm một khóa, tìm theo khoảng và chèn dữ liệu. Chiều cao của cây là một đại lượng cần nghiên cứu.

Ý tưởng tổ chức cây, cách chọn đường đi, cách tìm một khoảng khóa, cách chèn, lý do chiều cao liên quan đến thời gian tìm kiếm và sự khác biệt với tìm nhị phân thì **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

#### Băm tĩnh và băm mở rộng — `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`

**Ý tưởng.** Dùng hàm băm để xác định thùng tương ứng với một khóa.

**Cách chạy em hình dung được:**

1. Lấy khóa cần tìm.
2. Đưa khóa qua hàm băm.
3. Đến thùng mà hàm băm chỉ ra.

Em hình dung cách này giúp thu hẹp nơi cần tìm ngay từ đầu. Tìm nhị phân dựa vào thứ tự và so sánh, còn băm dùng một hàm để xác định nơi tìm.

Cách tìm tiếp trong thùng, xử lý nhiều khóa cùng vào một thùng, chèn khi thùng đầy, sự khác nhau giữa băm tĩnh và băm mở rộng cũng như bất biến cần chứng minh thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`).

#### Bitmap Index — `lec12-s01-03`, `lec12-s01-04`

Em biết có thể sử dụng các phép toán bitmap để trả lời truy vấn và tính chi phí thực hiện.

Một bit biểu diễn điều gì, cách kết hợp các bitmap, tại sao kết quả cho biết những bản ghi cần tìm và phương pháp này khác băm ở đâu thì **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

#### Chỉ mục đảo — `lec12-s01-03`, `lec12-s01-04`

Em biết phương pháp này sử dụng các danh sách và có thao tác trộn danh sách để trả lời truy vấn.

Mỗi danh sách chứa gì, cách trộn từng bước, vì sao kết quả trộn trả lời được truy vấn và sự khác nhau giữa chỉ mục đảo với bitmap thì **không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).

### 1.3. Các công thức chính

#### Hàm băm \(h(v)\) — `lec12-s01-02`

- \(v\) là khóa cần xét.
- \(h\) là hàm băm.
- \(h(v)\) cho biết thùng tương ứng với khóa đó.

Em dùng kết quả để biết cần tìm ở thùng nào.

Cách tính một giá trị băm cụ thể và quan hệ giữa một thùng với các khối dữ liệu thì **không rút ra được từ trang chiếu** (`lec12-s01-02`).

#### Số lần so sánh tối đa khi tìm nhị phân — `lec12-s01-02`

\[
\lfloor\log_2s\rfloor+1
\]

- \(s\) là số phần tử đã được sắp xếp.
- Logarit cơ số hai gắn với việc liên tục chia đôi phạm vi tìm kiếm.
- Dấu ngoặc lấy phần nguyên dưới có nghĩa là làm tròn xuống.
- Cộng thêm một để được số lần so sánh tối đa.

Em có thể dùng kết quả để đánh giá số lần so sánh mà tìm kiếm nhị phân cần thực hiện.

Vì sao phải cộng một, trường hợp nào đạt mức tối đa và một lần so sánh có tương ứng với một lần đọc khối hay không thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-03`).

#### Thời gian truyền và định vị — `lec12-s01-02`

\[
t_T=0{,}1\ \text{ms},\qquad t_S=4\ \text{ms}
\]

- \(t_T\) là thời gian truyền một khối dữ liệu.
- \(t_S\) là thời gian của một lần định vị.

Em nhận thấy một lần định vị tốn thời gian bằng truyền 40 khối. Hai số này được dùng ở trang cuối để tính thời gian quét bảng.

Định vị là thao tác gì, truyền dữ liệu từ đâu đến đâu và khi nào phải định vị thêm một lần thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

#### Số khối của bảng `takes` — `lec12-s01-02`

\[
\underbrace{10\,000}_{n_r}/
\underbrace{25}_{f_r}
=\underbrace{400}_{b_r}
\]

- \(n_r\) là tổng số bản ghi trong bảng.
- \(f_r\) là số bản ghi trong một khối.
- \(b_r\) là số khối chứa bảng.

Em lấy 10.000 bản ghi chia cho 25 bản ghi mỗi khối, được 400 khối. Nếu quét toàn bộ bảng thì em biết mình cần truyền 400 khối.

Đây là công thức em có thể kể lại đầy đủ nhất.

#### Thời gian quét một lần — `lec12-s01-05`

\[
400\cdot0{,}1+1\cdot4=44\ \text{ms}
\]

- 400 là số khối được truyền.
- 0,1 mili giây là thời gian truyền mỗi khối.
- Tổng thời gian truyền là 40 mili giây.
- 1 là số lần định vị.
- 4 mili giây là thời gian mỗi lần định vị.
- Cộng hai khoản thời gian được 44 mili giây cho một lần quét.

Em thấy bảng có 400 khối liền nhau và công thức tính một lần định vị. Em đoán hai điều này có liên quan.

Quy tắc giải thích vì sao đọc liên tiếp chỉ cần định vị một lần và trường hợp nào cần nhiều lần định vị hơn thì **không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

#### Thời gian phục vụ 100 lượt tìm — `lec12-s01-05`

\[
100\cdot44=4\,400\ \text{ms}>1\,000\ \text{ms}
\]

- 100 là số lượt tìm cần phục vụ mỗi giây.
- 44 mili giây là thời gian quét bảng một lần.
- 4.400 mili giây là tổng thời gian của 100 lần quét.
- 1.000 mili giây là thời gian có trong một giây.

Em hiểu rằng nếu mỗi lượt tìm đều quét hết bảng và cộng thời gian các lượt lại thì không đáp ứng được yêu cầu.

Vì sao được cộng trực tiếp thời gian của 100 lượt, các lượt có thể thực hiện đồng thời hay không và dữ liệu có được giữ lại trong bộ nhớ sau lần đọc đầu tiên hay không thì **không rút ra được từ trang chiếu** (`lec12-s01-05`).

#### Thời gian có thể dành cho mỗi lượt tìm — `lec12-s01-05`

\[
1\,000/100=10\ \text{ms}
\]

Em lấy thời gian có trong một giây chia cho 100 lượt cần phục vụ. Như vậy trung bình mỗi lượt có 10 mili giây.

Em có thể dùng con số này để so sánh với 44 mili giây của phương án quét bảng và đánh giá phương pháp tìm kiếm tiếp theo.

Với 10 mili giây, em có thể đọc tối đa bao nhiêu khối, việc đọc các khối liền nhau và rời nhau có khác nhau hay không thì **không rút ra được từ trang chiếu** (`lec12-s01-05`).

---

## 2. Đánh giá việc tiếp thu nhận xét lần trước

**Bản chỉnh sửa đã cải thiện rõ phần tính toán, đặc biệt là việc chuyển yêu cầu 100 lượt tìm mỗi giây thành ngân sách 10 ms mỗi lượt. Phần cần cải thiện nhất hiện nay là cho sinh viên nhìn thấy một lần tra cứu chỉ mục thực sự diễn ra.**

So với `nhan-xet-truoc.md`, có ba thay đổi cụ thể đáng ghi nhận.

### 2.1. Viết rõ số lần định vị trong công thức quét — Đã thực hiện khá tốt

**Trang `lec12-s01-05`.**

Bản được nhận xét lần trước sử dụng:

\[
400\cdot0{,}1+4=44\ \text{ms}.
\]

Bản hiện tại sử dụng:

\[
400\cdot0{,}1+1\cdot4=44\ \text{ms}.
\]

Việc thêm hệ số 1 tuy nhỏ nhưng có ý nghĩa sư phạm.

- Hai khoản chi phí đã có cùng cấu trúc gồm số lần thực hiện nhân với thời gian mỗi lần.
- Sinh viên có thể nhận ra 400 lần truyền và một lần định vị.
- Màu cam và xanh tiếp tục liên kết công thức với ký hiệu trên `lec12-s01-02`.

Điểm còn thiếu là hình hoặc lời giải thích khiến sinh viên có thể tự suy ra hệ số 1 trước khi nhìn thấy đáp án.

**Mức hoàn thành:** Tốt về biểu diễn toán học, một phần về giải thích cơ chế.

### 2.2. Bổ sung ngân sách 10 ms mỗi lượt — Đã thực hiện tốt

**Trang `lec12-s01-05`.**

Đây là thay đổi có giá trị nhất trong lần chỉnh sửa này.

Bản trước kết thúc phần tính toán ở việc chứng minh quét bảng không đáp ứng yêu cầu. Bản hiện tại đã có thêm:

\[
1\,000/100=10\ \text{ms}.
\]

Sinh viên có được một tiêu chuẩn định lượng để đánh giá những phương pháp tiếp theo.

Chuỗi suy luận hiện tại tương đối hoàn chỉnh:

> Quét một lần mất 44 ms → 100 lần quét cần 4.400 ms → mỗi lượt chỉ có trung bình 10 ms.

Tuy nhiên, dòng cuối vẫn chưa ghi rõ **10 ms/lượt**, và câu hỏi kết trang vẫn dừng ở “vài khối”.

Đề xuất lần trước về so sánh hai hoặc ba khối rời rạc với ngân sách 10 ms chưa được thực hiện. Vì vậy, kết quả mới bổ sung chưa được khai thác hết.

**Mức hoàn thành:** Tốt ở bước xác định mục tiêu, còn thiếu bước sử dụng mục tiêu để đánh giá thuật toán.

### 2.3. Gộp công thức với dòng tìm nhị phân — Đã thực hiện tốt

**Trang `lec12-s01-02`.**

Ở bản trước, dòng nói về số phần tử đứng tách khỏi dòng tìm nhị phân. Bản hiện tại đã đặt cùng một hàng:

> Nhị phân, \(s\) phần tử đã xếp — so giữa, bỏ nửa; tối đa \(\lfloor\log_2s\rfloor+1\) lần so.

Cách đặt này giúp người học nhận ra ngay:

- Điều kiện áp dụng là dữ liệu đã được sắp xếp.
- Thao tác cơ bản là so sánh với phần tử giữa và loại bỏ một nửa.
- Công thức đang đánh giá số lần so sánh của chính thuật toán đó.

Đây là chỉnh sửa đúng chỗ và nên giữ.

Phần minh họa trên tám phần tử để giải thích số cộng một vẫn chưa có.

### 2.4. Minh họa định vị và truyền khối — Mới thực hiện một phần

**Trang `lec12-s01-02`, `lec12-s01-05`.**

Màu sắc và hệ số 1 giúp phân biệt hai khoản chi phí tốt hơn. Tuy nhiên, các thành phần trực quan được đề xuất lần trước vẫn còn thiếu:

- Hình một khối dữ liệu được chuyển vào RAM.
- Dãy 400 khối liên tiếp.
- Mũi tên định vị đến khối đầu tiên.
- Mũi tên thể hiện quá trình đọc liên tiếp.
- Thanh thời gian gồm 4 ms định vị và 40 ms truyền.

Sinh viên vẫn nhìn thấy kết quả tính toán trước khi hiểu hoạt động vật lý mà phép tính mô tả.

### 2.5. Làm rõ giả thiết của bài toán — Chưa thực hiện

**Trang `lec12-s01-05`.**

Trang đã cung cấp điều kiện 400 khối liền nhau. Các giả thiết quan trọng khác vẫn chưa được nêu:

- Một thiết bị phục vụ lần lượt các yêu cầu.
- Mỗi lượt tìm phải đọc lại dữ liệu từ thiết bị lưu trữ.
- Mỗi lượt đang xét đều quét đủ bảng.
- Chi phí đang tính chỉ bao gồm các thao tác I/O trong mô hình.

Đây là thiếu sót đáng chú ý vì mục tiêu cuối trên `lec12-s01-03` yêu cầu sinh viên nhận diện giả thiết ảnh hưởng đến phương pháp.

### 2.6. Đưa vấn đề trung tâm lên đầu — Chưa thực hiện

**Trang `lec12-s01-01`, `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`, `lec12-s01-05`.**

Trình tự vẫn là:

> Giới thiệu → Tiên quyết → Mục tiêu → Nội dung → Bài toán.

Sinh viên gặp các con số 10.000, 25, 400, 0,1 và 4 ở trang thứ hai, sau đó phải đi qua hai trang danh sách mới biết cần sử dụng chúng để làm gì.

Điều này làm giảm hiệu quả của ví dụ xuyên suốt, dù bản thân ví dụ đã được lựa chọn khá tốt.

### 2.7. Minh họa một chỉ mục hoạt động — Chưa thực hiện

**Trang `lec12-s01-01`, `lec12-s01-05`.**

Câu giới thiệu công dụng của chỉ mục trên trang đầu vẫn ngắn gọn và dễ hiểu. Tuy nhiên, sau năm trang, sinh viên chưa được nhìn thấy:

- Một mục chỉ mục gồm khóa và địa chỉ khối.
- Một khóa cụ thể được đưa vào tra cứu.
- Một đường đi từ chỉ mục đến khối dữ liệu.
- Chi phí đọc chính chỉ mục đó.

Đây vẫn là khoảng trống lớn nhất giữa tên bài giảng và trải nghiệm học tập trong mạch mở đầu.

### 2.8. Gộp mục tiêu và nội dung thành sơ đồ bài học — Chưa thực hiện

**Trang `lec12-s01-03`, `lec12-s01-04`.**

Hai danh sách vẫn tồn tại riêng biệt với nhiều nội dung trùng nhau. Các thuật ngữ B+-Tree, băm mở rộng, bitmap và danh sách đảo xuất hiện liên tiếp mà chưa có hình minh họa đặc trưng.

Cụm “nêu giả thiết làm nó hỏng” cũng vẫn được giữ nguyên, chưa phân biệt rõ trường hợp thuật toán trả lời sai với trường hợp phương pháp vẫn đúng nhưng trở nên chậm.

### 2.9. Tổ chức các lượt bấm để sinh viên dự đoán — Chưa thực hiện

**Trang `lec12-s01-05`.**

Theo `mach.md`, chưa có lượt bấm riêng cho dữ kiện, phép tính và kết luận.

Câu hỏi, ba dòng công thức và câu hỏi kết thúc cùng xuất hiện trong một khung. Sinh viên có thể đọc ngay đáp án trước khi tự suy nghĩ về số lần truyền và định vị.

---

## 3. Những vấn đề cần sửa trước hết

### 3.1. Cho sinh viên tự đếm số lần truyền và định vị

**Trang `lec12-s01-02`, `lec12-s01-05` — ưu tiên rất cao.**

Một câu hỏi tự nhiên của người học là:

> Mỗi lần đọc một khối đều cần định vị và truyền, vậy tại sao không lấy 400 nhân với 4,1 ms?

Việc bổ sung hệ số 1 đã làm cho câu hỏi này dễ nhận ra hơn. Bước tiếp theo là giúp sinh viên tự trả lời.

#### Hình đề xuất cho `lec12-s01-02`

Vẽ ba thành phần từ trái sang phải:

- **Thiết bị lưu trữ** gồm một dãy khối dữ liệu.
- **Đường truyền** nối thiết bị lưu trữ với RAM.
- **RAM** chứa một khối vừa đọc, chia thành 25 ô nhỏ đại diện cho 25 bản ghi.

Tô nổi bật một bản ghi cần tìm trong khối.

Dùng hai chú thích thống nhất với màu hiện tại:

- Màu xanh — định vị đến nơi bắt đầu đọc, 4 ms.
- Màu cam — truyền một khối vào RAM, 0,1 ms.

Ghi dưới hình:

> Muốn kiểm tra một bản ghi chưa có trong RAM, hệ thống phải đọc khối chứa bản ghi ấy.

Hình này giải thích ngay tại sao đơn vị tính chi phí là khối, dù mục tiêu tìm kiếm chỉ là một bản ghi.

#### Hình đề xuất cho `lec12-s01-05`

Vẽ dãy khối:

\[
\boxed{B_1}\ \boxed{B_2}\ \boxed{B_3}\ \cdots\
\boxed{B_{399}}\ \boxed{B_{400}}
\]

- Một mũi tên xanh đi đến \(B_1\), ghi **Định vị 1 lần**.
- Một mũi tên cam chạy dọc dãy, ghi **Truyền 400 khối liên tiếp**.
- Bên dưới là thanh thời gian có đoạn xanh dài 4 ms và đoạn cam dài 40 ms, vẽ theo đúng tỷ lệ.

Sau đó mới hiện:

\[
\underbrace{1\cdot4}_{\text{định vị}}
+
\underbrace{400\cdot0{,}1}_{\text{truyền khối}}
=44\ \text{ms}.
\]

Nên đặt khoản định vị trước khoản truyền để thứ tự trong công thức trùng với thứ tự thao tác trên hình.

Bổ sung một câu giải thích:

> Trong mô hình này, sau khi định vị đến khối đầu tiên, thiết bị đọc tiếp các khối liền nhau mà không phải định vị lại.

Khi đó sinh viên có thể chỉ vào hình và giải thích nguồn gốc của từng số trong công thức.

### 3.2. Khai thác ngân sách 10 ms vừa bổ sung

**Trang `lec12-s01-05` — ưu tiên rất cao.**

Đây là cơ hội cải thiện lớn nhất với lượng nội dung bổ sung tương đối nhỏ.

Câu hỏi hiện tại là:

> Cấu trúc nào chỉ đọc vài khối mỗi lượt?

Từ “vài” có thể khiến sinh viên nghĩ rằng cứ đọc ít khối là đủ nhanh. Chính các số liệu trên trang cho phép kiểm tra nhận định này.

#### Hình đề xuất

Vẽ bốn thanh thời gian ngang cùng tỷ lệ, đặt một đường thẳng đứng tại 10 ms. Mỗi thanh gồm các đoạn xanh biểu diễn định vị và các đoạn cam biểu diễn truyền.

- **Quét 400 khối liên tiếp:** 44 ms.
- **Đọc 3 khối rời rạc:** 12,3 ms.
- **Đọc 2 khối rời rạc:** 8,2 ms.
- **Đọc 3 khối liên tiếp:** 4,3 ms.

Giả sử mỗi khối rời rạc cần một lần định vị riêng.

Đặc biệt, nên đặt hai trường hợp cùng đọc ba khối cạnh nhau:

\[
\begin{aligned}
\text{Ba khối liên tiếp}&:\quad 4+3\cdot0{,}1=4{,}3\ \text{ms},\\
\text{Ba khối rời rạc}&:\quad 3\cdot(4+0{,}1)=12{,}3\ \text{ms}.
\end{aligned}
\]

Một trường hợp đáp ứng ngân sách, trường hợp kia vượt ngân sách gần 23%.

**Đây là trực giác quan trọng nhất mà ví dụ có thể đem lại:** cùng đọc ba khối nhưng chi phí khác nhau đáng kể do số lần định vị.

Có thể thay câu hỏi kết trang bằng:

> Nếu mỗi khối cần đọc nằm ở một vị trí khác nhau, làm thế nào tìm được bản ghi chỉ với hai lần đọc?

Câu hỏi này dẫn trực tiếp đến một lần đọc chỉ mục và một lần đọc dữ liệu.

### 3.3. Làm rõ ý nghĩa của 44 ms và 10 ms

**Trang `lec12-s01-05` — ưu tiên cao.**

Có ba khái niệm sinh viên dễ hiểu lẫn:

- Thời gian quét toàn bộ bảng.
- Thời gian trung bình của một lượt tìm theo khóa chính.
- Ngân sách phục vụ trung bình để đạt 100 lượt mỗi giây.

44 ms là chi phí quét đủ 400 khối trong mô hình đã chọn. Nếu tìm một khóa duy nhất và được phép dừng ngay khi tìm thấy, một lượt tìm có thể kết thúc sớm hơn.

Nên bổ sung dòng giả thiết:

> Xét một thiết bị phục vụ lần lượt các yêu cầu. Mỗi lượt đọc lại dữ liệu từ thiết bị lưu trữ. Trước hết, xét trường hợp phải quét đủ bảng.

Có thể giải thích trường hợp quét đủ bảng bằng ví dụ tìm một khóa không tồn tại trong bảng chưa sắp xếp và chưa có chỉ mục.

Tiếp đó đặt câu hỏi kiểm tra:

> Nếu tìm thấy bản ghi sau khi đọc 200 khối thì đã đủ nhanh chưa?

\[
4+200\cdot0{,}1=24\ \text{ms}.
\]

Ngay cả trường hợp này vẫn vượt 10 ms.

Đồng thời, nên viết rõ:

\[
\frac{1\,000\ \text{ms}}{100\ \text{lượt}}
=10\ \text{ms/lượt}.
\]

Đây là ngân sách thời gian phục vụ trung bình trong mô hình một thiết bị xử lý nối tiếp. Yêu cầu 100 lượt mỗi giây tự nó chưa quy định rằng mọi truy vấn đều phải trả lời trong vòng 10 ms.

### 3.4. Cho sinh viên thực hiện một lần tra chỉ mục hoàn chỉnh

**Trang `lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04`, `lec12-s01-05` — ưu tiên rất cao.**

Nên dành một trang cho ví dụ này bằng cách gộp mục tiêu và nội dung.

Bản trước đã đề xuất ví dụ tìm khóa 138 trên tám khối. Ví dụ đó vẫn phù hợp. Có thể điều chỉnh các mốc khóa để tránh việc sinh viên tưởng rằng luôn tính được địa chỉ khối bằng cách chia khóa cho 25.

#### Hình đề xuất — Khóa 268 nằm ở đâu?

Vẽ tám khối dữ liệu đã sắp xếp theo khóa, mỗi khối chứa 25 bản ghi. Khóa không nhất thiết liên tiếp.

Ghi khóa nhỏ nhất của từng khối:

\[
\begin{array}{c|rrrrrrrr}
\text{Khối}&B_1&B_2&B_3&B_4&B_5&B_6&B_7&B_8\\
\hline
\text{Khóa đầu}&5&36&70&102&140&172&208&250
\end{array}
\]

Trong \(B_8\), vẽ một số bản ghi và tô nổi bật khóa 268.

Ban đầu chỉ hiện các khối dữ liệu, che nội dung bên trong. Đặt câu hỏi:

> Làm thế nào biết cần đọc khối nào trước?

#### Cách 1 — Quét từ đầu

Tô sáng lần lượt các khối từ \(B_1\) đến \(B_8\).

Chú thích:

> Đọc 8 khối dữ liệu mới tìm thấy khóa 268.

#### Cách 2 — Tìm nhị phân trên các khối đã sắp xếp

Theo quy ước chọn khối giữa bên trái khi còn số chẵn khối:

1. Đọc \(B_4\), thấy mọi khóa đều nhỏ hơn 268. Loại bốn khối đầu.
2. Đọc \(B_6\), tiếp tục loại \(B_5,B_6\).
3. Đọc \(B_7\), loại \(B_7\).
4. Đọc \(B_8\), tìm thấy khóa 268.

Làm mờ những khối bị loại sau từng bước.

Chú thích:

> Đọc 4 khối dữ liệu. Mỗi lần so sánh giúp loại bỏ một phần phạm vi tìm kiếm.

#### Cách 3 — Tra chỉ mục

Vẽ thêm một khối chỉ mục phía trên tám khối dữ liệu. Khối này chứa các cặp mốc khóa và địa chỉ:

\[
5\to B_1,\quad36\to B_2,\quad\ldots,\quad
208\to B_7,\quad250\to B_8.
\]

Cho hiện lần lượt:

1. Đọc khối chỉ mục vào RAM.
2. Tìm mốc lớn nhất không vượt quá 268, được 250.
3. Theo địa chỉ của mục 250 đến \(B_8\).
4. Đọc \(B_8\) và kiểm tra khóa 268.

Vẽ mũi tên từ mục 250 đến \(B_8\), làm mờ bảy khối còn lại.

Chú thích:

> Đọc 1 khối chỉ mục và 1 khối dữ liệu.

Nếu hai khối này nằm ở hai vị trí rời nhau:

\[
2(4+0{,}1)=8{,}2\ \text{ms}<10\ \text{ms}.
\]

Đến đây, sinh viên đã có thể tự kể lại cơ chế chung của chỉ mục và sử dụng ngay ngân sách thời gian của `lec12-s01-05`.

#### Hai lưu ý quan trọng khi trình bày ví dụ

**Thứ nhất**, cần ghi rõ tám mục chỉ mục của ví dụ thu nhỏ nằm vừa trong một khối. Với bảng `takes` gồm 400 khối, cần biết kích thước mỗi mục chỉ mục và dung lượng khối trước khi kết luận điều tương tự.

**Thứ hai**, nếu tám khối dữ liệu nằm liền nhau thì quét hết chỉ mất:

\[
4+8\cdot0{,}1=4{,}8\ \text{ms}.
\]

Trong ví dụ nhỏ này, quét tuần tự thậm chí có thể nhanh hơn hai lần đọc rời rạc của chỉ mục.

Đây là một tình huống đáng khai thác về mặt sư phạm. Sinh viên sẽ nhận ra rằng quy mô dữ liệu và cách bố trí khối đều ảnh hưởng đến lựa chọn thuật toán.

Kết thúc hình bằng câu hỏi:

> Khi bảng tăng lên 400 khối, rồi 400.000 khối, nếu bản thân chỉ mục cũng quá lớn để đọc trong một lần thì ta tổ chức nó thế nào?

Câu hỏi tạo động cơ tự nhiên cho chỉ mục nhiều mức và B+-Tree.

---

## 4. Góp ý cụ thể theo từng trang

### `lec12-s01-01` — Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ

**Điểm tốt**

Câu sau vẫn là một lời giới thiệu dễ nhớ:

> Chỉ mục cho biết cần đọc khối nào để tìm bản ghi, khỏi đọc cả bảng.

Câu này phù hợp với sinh viên lần đầu tiếp xúc với chủ đề.

**Điểm cần sửa**

Thông tin hành chính chiếm phần đáng kể diện tích trang, trong khi sinh viên chưa gặp tình huống cụ thể khiến việc đọc cả bảng trở thành vấn đề.

Khái niệm “ngoài bộ nhớ” cũng chưa được minh họa.

**Đề xuất**

Đưa bài toán từ `lec12-s01-05` lên ngay dưới tiêu đề:

> Bảng đăng ký học có 10.000 bản ghi. Mỗi giây cần thực hiện 100 lượt tìm theo khóa chính. Đọc cả bảng có kịp không?

Thu gọn thông tin học phần xuống chân trang. Dành phần bên phải cho hình thiết bị lưu trữ, một khối dữ liệu đang được đọc vào RAM và một bản ghi được tô sáng.

Giữ câu giới thiệu chỉ mục như lời gợi mở cuối trang.

Như vậy sinh viên gặp được cả vấn đề và hướng giải quyết ngay trong phút đầu tiên.

### `lec12-s01-02` — Tiên quyết và quy ước

**Điểm tốt**

- Các ký hiệu \(n_r,f_r,b_r\) được gắn trực tiếp với số liệu thông qua dấu ngoặc dưới.
- Hai loại thời gian được phân biệt bằng màu.
- Công thức tìm nhị phân đã nằm đúng hàng với thuật toán.

**Điểm cần sửa**

Trang đang thực hiện đồng thời ba nhiệm vụ:

1. Nhắc lại mô hình đọc khối.
2. Nhắc lại hai thuật toán.
3. Giới thiệu số liệu của ví dụ xuyên suốt.

Trong khi đó, nội dung thiết yếu nhất cho bài toán sắp tới là khối, định vị và truyền dữ liệu lại chỉ được dành một hàng ngắn.

**Đề xuất**

Đổi tiêu đề thành:

> **Một bảng dữ liệu được lưu và đọc như thế nào?**

Chia trang thành hai vùng:

- Bên trái là 10.000 bản ghi được tổ chức thành 400 khối, phóng to một khối chứa 25 bản ghi.
- Bên phải là hình định vị và truyền khối vào RAM.

Giữ nguyên phép tính có dấu ngoặc dưới. Có thể bổ sung quy tắc tổng quát khi các khối được lấp đầy tối đa:

\[
b_r=\left\lceil\frac{n_r}{f_r}\right\rceil.
\]

Đặt câu hỏi ngắn:

> Nếu có 10.001 bản ghi thì cần 400 hay 401 khối?

Nên chuyển băm và tìm nhị phân đến gần nơi sử dụng. Nếu vẫn giữ tìm nhị phân trên trang này, bổ sung hình tám phần tử với phạm vi còn phải xét:

\[
8\longrightarrow4\longrightarrow2\longrightarrow1.
\]

Đánh số lần so sánh từ 1 đến 4 dưới từng phạm vi. Phần tử cuối cùng vẫn cần được kiểm tra, qua đó giải thích số cộng một trong công thức.

### `lec12-s01-03` — Mục tiêu học tập

**Điểm tốt**

Các mục tiêu sử dụng động từ cụ thể như tính, tra cứu, chèn, chứng minh và lựa chọn. Đây là những yêu cầu có thể đánh giá được sau bài học.

**Điểm cần sửa**

Người học phải tiếp nhận nhiều tên cấu trúc, thao tác và yêu cầu chứng minh trước khi biết từng cấu trúc giải quyết câu hỏi gì.

Một số cách viết quá cô đọng, đặc biệt là “tra cứu điểm, khoảng” và “nêu giả thiết làm nó hỏng”.

**Đề xuất viết lại**

1. **Đọc dữ liệu tốn bao lâu?** Tính chi phí quét và tìm nhị phân theo số lần truyền, định vị.
2. **Tìm một khóa hoặc một khoảng khóa thế nào?** Tra cứu, chèn trên B+-Tree và chứng minh cận chiều cao.
3. **Có thể tính trực tiếp nơi cần tìm không?** Tra cứu, chèn trên băm tĩnh và băm mở rộng, giải thích và chứng minh bất biến.
4. **Tìm các bản ghi thỏa nhiều điều kiện thế nào?** Kết hợp bitmap, trộn danh sách đảo và tính chi phí.
5. **Nên chọn cấu trúc nào?** So sánh chi phí, xác định điều kiện bảo đảm tính đúng đắn và điều kiện ảnh hưởng đến hiệu năng.

Mỗi mục bắt đầu bằng một câu hỏi giúp sinh viên có lý do để học phần thuật toán tương ứng.

### `lec12-s01-04` — Nội dung

**Điểm tốt**

Danh sách đầy đủ, thứ tự các chủ đề hợp lý, có tài liệu đọc trước cụ thể.

**Điểm cần sửa**

Bảy mục có mức nhấn gần như nhau. Trang này cũng có tiêu đề và cỡ chữ lớn hơn đáng kể so với các trang nội dung xung quanh.

Về trải nghiệm học tập, sinh viên vừa đọc năm mục tiêu lại tiếp tục đọc bảy đề mục có nhiều từ khóa giống nhau.

**Đề xuất**

Gộp với `lec12-s01-03` thành sơ đồ lựa chọn theo truy vấn.

Phía trên là một ô chung:

> Đếm số lần định vị và truyền khối.

Bên dưới chia thành ba nhánh:

- **Tìm một khóa hoặc một khoảng khóa** → Chỉ mục có thứ tự, B+-Tree.
- **Tìm chính xác một khóa** → Băm tĩnh, băm mở rộng.
- **Kết hợp nhiều điều kiện** → Bitmap, chỉ mục đảo.

Ba nhánh cùng dẫn đến ô cuối:

> So sánh chi phí, kiểm tra giả thiết và lựa chọn cấu trúc.

Mỗi nhánh có một hình nhỏ thể hiện thao tác đặc trưng. Giữ tài liệu đọc trước ở chân trang và duy trì khả năng điều hướng đến từng phần bài giảng.

Nên chú thích rằng các nhánh là những hướng giải quyết tiêu biểu. Chẳng hạn, B+-Tree cũng hỗ trợ tìm chính xác một khóa.

### `lec12-s01-05` — Vấn đề trung tâm

**Đây là trang tiến bộ nhất trong lần chỉnh sửa này.**

Ba dòng công thức hiện đã đủ để sinh viên tính chi phí quét và xác định ngân sách mỗi lượt tìm.

Tuy nhiên, cả ba dòng có hình thức trình bày gần như nhau. Sinh viên phải tự phân biệt đâu là chi phí hiện tại, đâu là tổng nhu cầu và đâu là mục tiêu cần đạt.

**Đề xuất đổi tiêu đề**

> **Quét cả bảng có đáp ứng được 100 lượt tìm mỗi giây?**

**Đề xuất tổ chức lượt bấm**

1. Hiện yêu cầu 100 lượt tìm mỗi giây cùng hình bảng có 400 khối liên tiếp.
2. Hỏi sinh viên cần bao nhiêu lần định vị, bao nhiêu lần truyền.
3. Hiện mũi tên và thanh thời gian, sau đó hiện kết quả 44 ms.
4. Hiện phép tính 4.400 ms so với 1.000 ms.
5. Hiện ngân sách **10 ms/lượt**, đặt cạnh chi phí **44 ms/lượt**.
6. Hiện hai phương án đọc hai và ba khối rời rạc, yêu cầu sinh viên chọn phương án đáp ứng ngân sách.

Đặt câu hỏi cuối:

> Làm thế nào biết chính xác hai khối cần đọc?

Đây là câu hỏi dẫn sang hình minh họa chỉ mục ở trang tiếp theo.

---

## 5. Minh họa tối thiểu cho các phương pháp được giới thiệu

**Trang `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`.**

Mạch mở đầu chưa cần triển khai đầy đủ thuật toán chèn, tách nút hay chứng minh bất biến. Mục tiêu phù hợp ở đây là mỗi tên phương pháp gắn với một thao tác sinh viên có thể nhìn thấy và kể lại.

### 5.1. B+-Tree — Chọn đường theo các mốc khóa

**Trang `lec12-s01-03`, `lec12-s01-04`.**

Vẽ một cây nhỏ gồm:

- Nút gốc có hai mốc 76 và 151.
- Ba nút lá tương ứng với ba miền khóa dưới 76, từ 76 đến dưới 151, và từ 151 trở lên.
- Các lá được nối với nhau bằng mũi tên ngang.

Với khóa 138, tô sáng đường từ gốc đến lá giữa.

Với khoảng 138–160, giữ đường đi trên rồi tô thêm liên kết từ lá giữa sang lá phải.

Chú thích:

> Tìm một khóa bằng cách đi xuống cây. Tìm một khoảng bằng cách đi tiếp qua các lá.

Nếu mỗi nút chiếm một khối, sinh viên có thể bắt đầu hiểu vì sao cần nghiên cứu chiều cao cây.

### 5.2. Băm — Tính nơi cần tìm

**Trang `lec12-s01-02`, `lec12-s01-03`.**

Vẽ bốn thùng đánh số từ 0 đến 3.

- Đưa khóa 138 qua một hộp ghi “Lấy phần dư khi chia cho 4”.
- Vẽ mũi tên đến thùng 2.
- Đưa tiếp khóa 142 vào cùng thùng.
- Tô sáng thao tác kiểm tra khóa bên trong thùng.

Đặt câu hỏi:

> Nếu thùng 2 đã đầy thì chèn khóa tiếp theo vào đâu?

Có thể minh họa hai hướng bằng hình nhỏ bên cạnh. Băm tĩnh giữ số thùng chính cố định và có thể sử dụng khối tràn. Băm mở rộng có thể tách thùng và điều chỉnh thư mục khi cần.

Như vậy, sinh viên có lý do để phân biệt hai phương pháp ngay từ lúc gặp tên.

### 5.3. Bitmap — Kết hợp điều kiện theo từng bản ghi

**Trang `lec12-s01-03`, `lec12-s01-04`.**

Sử dụng sáu bản ghi đăng ký học, đánh số từ 1 đến 6.

```text
Mã bản ghi       1  2  3  4  5  6

Môn CSDL         1  0  1  1  0  0
Học kỳ 1         0  1  1  1  0  1
                 ─────────────────
Thỏa cả hai      0  0  1  1  0  0
```

Ghi chú mỗi cột tương ứng với một bản ghi. Bit 1 cho biết bản ghi thỏa điều kiện.

Tô nổi bật hai cột 3 và 4.

Sinh viên có thể tự thực hiện phép AND và xác định kết quả bằng cách nhìn theo từng cột.

### 5.4. Chỉ mục đảo — Giữ những mã bản ghi xuất hiện trong cả hai danh sách

**Trang `lec12-s01-03`, `lec12-s01-04`.**

Giữ nguyên dữ liệu của hình bitmap:

- Danh sách môn CSDL gồm `[1, 3, 4]`.
- Danh sách học kỳ 1 gồm `[2, 3, 4, 6]`.

Vẽ hai con trỏ trên hai danh sách đã sắp xếp.

1. So sánh hai mã hiện tại.
2. Nếu khác nhau, tiến con trỏ đang chỉ vào mã nhỏ hơn.
3. Nếu bằng nhau, giữ mã đó và tiến cả hai con trỏ.
4. Dừng khi một danh sách đã hết.

Kết quả thu được là `[3, 4]`.

Đặt hình này cạnh hình bitmap để sinh viên thấy cùng một truy vấn, cùng một kết quả nhưng hai cách biểu diễn và xử lý dữ liệu khác nhau.

Các hình trên có thể xuất hiện lần lượt theo lượt bấm hoặc được đưa đến đầu từng phần chuyên sâu, tránh dồn quá nhiều chi tiết lên một trang mở đầu.

---

## 6. Phương án sắp xếp lại trong đúng năm trang

Có thể giữ nguyên số trang và tận dụng phần lớn nội dung hiện tại. Thay đổi quan trọng nhất là đưa bài toán lên đầu, dành một trang cho cơ chế tra chỉ mục và gộp hai danh sách thành sơ đồ định hướng.

### Trang 1 — Đọc cả bảng có kịp không?

*Nguồn từ `lec12-s01-01` và `lec12-s01-05`.*

Giới thiệu bảng đăng ký học gồm 10.000 bản ghi, yêu cầu 100 lượt tìm mỗi giây và hình một khối dữ liệu được chuyển từ thiết bị lưu trữ vào RAM.

### Trang 2 — Một lần đọc dữ liệu tốn bao lâu?

*Nguồn từ `lec12-s01-02`.*

Giải thích 25 bản ghi mỗi khối, 400 khối, định vị 4 ms và truyền mỗi khối 0,1 ms.

Kết thúc bằng câu hỏi:

> Đọc hết 400 khối liên tiếp cần bao nhiêu lần định vị?

### Trang 3 — Quét bảng có đáp ứng được yêu cầu?

*Nguồn từ `lec12-s01-05`.*

Giữ ba công thức hiện tại, bổ sung dãy khối, thanh thời gian và giả thiết của mô hình.

So sánh 44 ms với 10 ms mỗi lượt. Cho sinh viên thử phương án đọc hai và ba khối rời rạc.

### Trang 4 — Làm sao biết cần đọc khối nào?

*Phát triển từ `lec12-s01-01`, `lec12-s01-02` và diện tích dành được khi gộp `lec12-s01-03`, `lec12-s01-04`.*

Minh họa tìm khóa 268 trên tám khối bằng quét, tìm nhị phân và tra chỉ mục.

Cho sinh viên đếm riêng số khối chỉ mục, số khối dữ liệu và số lần định vị.

Kết thúc bằng câu hỏi về trường hợp bản thân chỉ mục quá lớn để nằm trong một khối.

### Trang 5 — Chọn cấu trúc nào cho truy vấn?

*Gộp `lec12-s01-03` và `lec12-s01-04`.*

Đưa sơ đồ các hướng giải quyết theo loại truy vấn. Mỗi hướng có một hình nhỏ, một thao tác đặc trưng và một câu hỏi cần giải quyết.

Giữ các yêu cầu phân tích chi phí, chứng minh và lựa chọn cấu trúc.

Sau năm trang, sinh viên nên có thể tự kể lại:

> Bảng có 400 khối. Vì chúng nằm liền nhau, quét toàn bộ cần một lần định vị và 400 lần truyền, tổng cộng 44 ms. Trong khi đó, mỗi lượt tìm chỉ có ngân sách trung bình 10 ms. Nếu chỉ mục đủ nhỏ để đọc trong một khối, em có thể đọc chỉ mục để biết địa chỉ rồi đọc khối dữ liệu. Hai lần đọc rời rạc mất 8,2 ms. Vấn đề tiếp theo là tổ chức chỉ mục thế nào khi dữ liệu lớn hơn và truy vấn đa dạng hơn.

Đây là mức hiểu phù hợp để kết thúc mạch mở đầu.

---

## 7. Thứ tự ưu tiên cho lần chỉnh sửa tiếp theo

1. **`lec12-s01-02`, `lec12-s01-05` — Giải thích cách đếm chi phí.** Bổ sung hình định vị, truyền khối và giả thiết của mô hình. Giữ các công thức vừa chỉnh sửa.
2. **`lec12-s01-05` — Sử dụng ngân sách 10 ms.** Cho sinh viên so sánh hai khối rời rạc, ba khối rời rạc và ba khối liên tiếp.
3. **`lec12-s01-01`, `lec12-s01-05` — Minh họa một lần tra chỉ mục.** Thể hiện đầy đủ đường đi từ khóa đến mục chỉ mục, địa chỉ khối và bản ghi.
4. **`lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04` — Điều chỉnh trình tự.** Đưa bài toán lên đầu và gộp hai danh sách để tạo chỗ cho ví dụ.
5. **`lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04` — Hoàn thiện trực quan thuật toán.** Bổ sung hình tìm nhị phân, cây, băm, bitmap và danh sách đảo tại nơi phù hợp.

Nếu chỉ thực hiện được một thay đổi lớn trong vòng tới, tôi đề nghị dành một trang cho sinh viên **tự tra một khóa bằng chỉ mục rồi tính chi phí của chính lần tra đó**. Ví dụ này sẽ kết nối trực tiếp tên bài, mô hình toán học, yêu cầu hiệu năng và thuật toán.

## 8. Chấm điểm

So với lần nhận xét trước, tiêu chí **Liên kết ví dụ–toán** tiến bộ rõ nhất, từ 7,5 lên 8,5. Hệ số một lần định vị và ngân sách 10 ms giúp sinh viên kể lại chuỗi tính toán đầy đủ hơn.

Điểm **Ý đồ của mạch** cũng tăng nhờ mục tiêu định lượng rõ ràng hơn. Tuy nhiên, phần kể lại vẫn còn thiếu cơ chế chọn khối, cách sử dụng ngân sách thời gian và giả thiết của mô hình nên chưa đủ điều kiện đạt 9.

Các tiêu chí về trực quan thuật toán và chuyển từ lý thuyết đến thuật toán ít thay đổi. Việc gộp dòng tìm nhị phân giúp đọc dễ hơn, nhưng sinh viên vẫn chưa quan sát được một lần tra cứu chỉ mục hoàn chỉnh.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 4,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 4,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,0 |
| Từ lý thuyết đến thuật toán | 5,0 |
