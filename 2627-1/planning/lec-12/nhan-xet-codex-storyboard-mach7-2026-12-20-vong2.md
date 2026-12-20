# Nhận xét của Codex: storyboard mạch 7 "— Bài tập trên lớp", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-storyboard-mach7-2026-12-20.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Bài tập trên lớp", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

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
# Nhận xét storyboard sau chỉnh sửa — Bài 12, mạch 7. Bài tập trên lớp

## 1. Kể lại như sinh viên

*Trong mục này, em chỉ đọc phần “Mặt trang” và mô tả hình dự kiến trong `storyboard-mach.md`. Những gì em phải suy đoán từ kết quả được phân biệt với những gì trang chiếu thực sự giải thích.*

### 1.1. Ý đồ của phần này

Em sẽ thực hành cách tổ chức dữ liệu khi chèn thêm khóa và cách tìm những bản ghi thỏa nhiều điều kiện. Hai bài đầu dùng cùng mười khóa để dựng cây và bảng băm, hai bài sau chuyển sang lọc bản ghi theo lương và tìm tài liệu theo từ khóa.

Vì sao bốn bài này được đặt cạnh nhau, chúng giúp giảm công việc tìm kiếm như thế nào và em cần rút ra điều gì để lựa chọn cấu trúc phù hợp thì **không rút ra được từ trang chiếu** (`lec12-s07-00`).

### 1.2. Các phương pháp và thuật toán

#### Bài 1. Chèn vào B+-Tree — `lec12-s07-01` đến `lec12-s07-03`

**Ý tưởng.** Em giữ các khóa theo thứ tự trong những lá của cây, dùng các mốc ở nút cha để tìm đúng lá và chia lá khi nó quá đầy.

Em thực hiện như sau.

1. Chèn các khóa vào cây rỗng theo thứ tự đề bài.
2. Khi chèn 7, em chia thành hai lá `[2, 3]` và `[5, 7]`, tạo gốc chứa mốc 5.
3. Khi chèn 17 và 23, em tiếp tục chia lá, lần lượt đưa 11 và 19 lên gốc.
4. Khi chèn 31, em chia lá thành `[19, 23]` và `[29, 31]`, chép 29 lên cha. Sau đó 19 được chuyển lên thành gốc mới.
5. Chèn 9 vào lá `[5, 7]` thì vẫn còn chỗ.
6. Chèn 10 khiến lá này tách thành `[5, 7]` và `[9, 10]`. Cha nhận thêm mốc 9.
7. Khi chèn 8, em đi theo nhánh từ 5 đến dưới 9, đến lá `[5, 7]` và thêm 8.

**Vì sao cách này có tác dụng?** Các lá vẫn giữ thứ tự khóa sau khi tách. Các mốc ở cha phân chia các khoảng giá trị, nên em có thể tìm đúng lá mà không phải xem tất cả các lá.

Đây là phương pháp đầu tiên của phần thực hành.

Em vẫn chưa tự giải thích được những điểm sau.

- Vì sao một nút có tối đa bốn con trỏ nhưng lá nhận khóa thứ tư đã phải tách? **Không rút ra được từ trang chiếu** (`lec12-s07-01`).
- Ngay sau khi chép 29 lên cha, cha có những mốc nào và vì sao phải tách tiếp? Em có thể dựng lại bằng cách ghép các dòng của bảng, nhưng trạng thái trung gian chưa được thể hiện trực tiếp (`lec12-s07-02`).
- Vì sao chọn 19 thay vì 11 để chuyển lên gốc mới, và quy tắc nào quyết định lúc chép, lúc chuyển? **Không rút ra được từ trang chiếu** (`lec12-s07-02`).

#### Bài 2. Băm mở rộng — `lec12-s07-04`, `lec12-s07-05`, `lec12-s07-05b`

**Ý tưởng.** Em biến mỗi khóa thành một mã nhị phân rồi dùng một phần của mã để tìm thùng chứa khóa.

Em thực hiện như sau.

1. Chia mỗi khóa cho tám, lấy số dư và viết thành ba bit. Chẳng hạn, khóa 11 cho mã `011`.
2. Ban đầu em dùng một thùng. Khi chèn 7, thùng đầy nên chia thành A chứa 2, 3 và B chứa 5, 7.
3. Khi chèn 17, em chia A thành hai thùng. Thùng B vẫn giữ nguyên.
4. Khi chèn 19, em tiếp tục chia thùng chứa 2, 3, 11. Khóa 2 ở riêng, còn 3, 11, 19 ở chung.
5. Chèn 23 vào B. Khi chèn tiếp 29, B đã đầy nhưng có bốn địa chỉ cùng trỏ tới nó. Em chia các địa chỉ thành hai nhóm, mỗi nhóm trỏ tới một thùng, giữ nguyên kích thước bảng.
6. Cuối cùng, em chèn 31 vào E, được thùng `[7, 23, 31]`.

**Vì sao cách này có tác dụng?** Nhìn bảng mã, em nhận ra các khóa trong cùng thùng có những bit đầu giống nhau. Khi cần tìm lại một khóa, em có thể tính mã và lần theo địa chỉ tương ứng.

**Khác B+-Tree ở đâu?** Cây giữ thứ tự các khóa. Bảng băm có thể xếp những khóa cách xa nhau như 3, 11 và 19 vào cùng một thùng vì chúng có cùng mã băm.

Em có thể suy ra từ bảng rằng mã được đọc từ trái sang phải. Tuy nhiên, các quy tắc sau **không rút ra được từ trang chiếu** một cách đầy đủ.

- Khi bắt đầu làm bài, em phải lấy những bit nào để tra bảng? (`lec12-s07-04`)
- Khi thùng đầy, điều kiện tổng quát nào buộc em nhân đôi bảng trước khi tách? (`lec12-s07-05`)
- Khi không còn bit để tách, em phải làm gì với bản ghi mới? (`lec12-s07-04`)

#### Bài 3. Bitmap Index theo khoảng lương — `lec12-s07-06`, `lec12-s07-07`

**Ý tưởng.** Em dùng một hàng bit cho mỗi khoảng lương, mỗi cột ứng với một bản ghi, rồi kết hợp các hàng để tìm những bản ghi thỏa nhiều điều kiện.

Em thực hiện như sau.

1. Đọc lương của từng bản ghi và xác định khoảng lương tương ứng.
2. Đánh dấu bản ghi 3 ở S1. Không có bản ghi nào thuộc S2.
3. Đánh dấu các bản ghi 1, 5, 8 ở S3 và tám bản ghi còn lại ở S4.
4. Lập hàng Finance, đánh dấu bản ghi 2 và 9.
5. Giữ những cột có dấu ở cả hàng Finance và hàng S4.
6. Kiểm tra lương thật của hai bản ghi còn lại. Bản ghi 2 có lương 90 nghìn, bản ghi 9 có lương 80 nghìn, nên cả hai đều đạt.

**Vì sao cách này có tác dụng?** Mọi người có lương từ 80 nghìn đều thuộc nhóm từ 70 nghìn trở lên. Em có thể dùng nhóm này để loại trước những bản ghi chắc chắn không đạt, rồi kiểm tra chính xác những người còn lại.

**Khác bảng băm ở đâu?** Bảng băm giúp em xác định thùng cần tìm. Bitmap giúp em kết hợp các điều kiện trên cùng một tập bản ghi.

Đây là bài em có thể tự kể lại đầy đủ nhất. Việc nhìn từng cột giúp em hiểu cả cách tạo bitmap lẫn cách sử dụng kết quả.

#### Bài 4. Tài liệu chứa ít nhất k trong q từ khóa — `lec12-s07-08`, `lec12-s07-09`, `lec12-s07-09b`

**Ý tưởng.** Em trộn các danh sách tài liệu theo thứ tự mã, đếm xem một mã xuất hiện trong bao nhiêu danh sách rồi giữ những mã đạt ngưỡng yêu cầu.

Từ bất biến và ba lượt trong hình, em hình dung cách chạy như sau.

1. Lấy phần tử đầu của mỗi danh sách còn dữ liệu để tạo đống.
2. Xét mã nhỏ nhất đang có.
3. Lấy hết những phần tử mang mã đó và đếm.
4. Mỗi lần lấy một phần tử, đưa phần tử kế tiếp của chính danh sách ấy vào đống nếu còn.
5. Nếu đếm đủ số từ khóa yêu cầu, xuất mã tài liệu.
6. Tiếp tục với mã nhỏ nhất tiếp theo.

Trong ví dụ, em thấy ba lượt.

- Hai số 1 đến từ `data` và `clean`, nên xuất 1.
- Hai số 2 đến từ `data` và `base`, nên xuất 2.
- Hai số 3 đến từ `clean` và `base`, nên xuất 3.

**Vì sao cách này có tác dụng?** Vì các danh sách đã được sắp tăng, em chỉ cần nhìn phần tử đầu chưa xử lý của từng danh sách để tìm mã nhỏ nhất còn lại.

**Khác Bitmap Index ở đâu?** Bài trước bắt buộc thỏa đồng thời hai điều kiện. Bài này chấp nhận tài liệu chỉ thỏa một phần các điều kiện, nên em phải đếm số từ khóa khớp.

Em hiểu được ví dụ, nhưng vẫn còn ba khoảng trống.

- Trang thuật toán chưa nói rõ cách khởi tạo, cách xử lý danh sách đã hết và lúc nào dừng. Em phải suy ngược từ hình ở trang sau. Các bước này **không rút ra được từ trang chiếu** `lec12-s07-09` nếu đọc riêng trang thuật toán.
- Vì sao đếm số phần tử lấy ra lại chính xác bằng số **từ khóa khác nhau**? Một danh sách có được chứa cùng mã hai lần không? **Không rút ra được từ trang chiếu** (`lec12-s07-08`, `lec12-s07-09b`).
- Em chưa thấy một lượt nào có mã được xét nhưng bị loại vì không đủ số từ khóa (`lec12-s07-09b`).

### 1.3. Các công thức và ký hiệu chính

#### B+-Tree — `lec12-s07-01`, `lec12-s07-02`

- **\(n=4\)** cho biết số con trỏ tối đa của một nút. Nếu một nút trong cần năm con trỏ, em phải tách nó.
- Quan hệ giữa bốn con trỏ với số khóa tối đa ở lá **không rút ra được từ trang chiếu** (`lec12-s07-01`). Em chỉ suy đoán giới hạn ba khóa từ những lần tách trong lời giải.

#### Băm mở rộng — `lec12-s07-04`, `lec12-s07-05`, `lec12-s07-05b`

- **\(h(x)=x\bmod 8\)** lấy số dư khi chia khóa \(x\) cho tám. Em viết kết quả từ 0 đến 7 thành ba bit để phân thùng.
- **\(g=0\)** cho biết trạng thái ban đầu. Từ các hàng tiếp theo, em suy ra \(g\) là số bit dùng để đánh địa chỉ bảng.
- **\(g_j\)** có vẻ là số bit đầu mà các địa chỉ cùng trỏ tới thùng \(j\) phải giống nhau.
- **\(g_B=1<g=3\)** cho thấy bảng đang phân biệt ba bit trong khi thùng B chỉ cần một bit chung. Vì vậy B có thể tách mà bảng vẫn giữ nguyên kích thước.
- **\(2^{3-1}=4\)** cho biết trước khi tách có bốn địa chỉ cùng trỏ tới B. Sau khi tách, **\(2^{3-2}=2\)** cho biết mỗi thùng mới nhận hai địa chỉ.
- **\(2+1+1+2+2=8=2^3\)** cộng số địa chỉ của năm thùng để kiểm tra có đủ tám mục của bảng ba bit.

Em hiểu ý nghĩa của hai kết quả 4 và 2 nhờ hình dự kiến. Tuy nhiên, vì sao phải lấy hiệu hai độ sâu làm số mũ và vì sao mỗi bit còn tự do làm số địa chỉ tăng gấp đôi thì **không rút ra được từ trang chiếu** (`lec12-s07-05b`) một cách trực tiếp.

#### Bitmap Index — `lec12-s07-06`, `lec12-s07-07`

- **S1–S4** chia lương thành bốn khoảng. Mỗi bản ghi có đúng một bit 1 trong bốn hàng này.
- **Finance AND S4** giữ một vị trí nếu cả hai hàng đều có bit 1 tại vị trí đó.
- **`010000001000`** là kết quả trung gian. Hai bit 1 cho em biết cần kiểm tra lương thật của bản ghi 2 và 9.

Em hiểu được mỗi thành phần đo gì và làm gì với kết quả.

#### Trộn danh sách đảo — `lec12-s07-08`, `lec12-s07-09`, `lec12-s07-09b`

- **\(L(x_i)\)** là danh sách mã tài liệu chứa từ khóa thứ \(i\).
- **\(q\)** là số từ khóa được hỏi. **\(k\)** là số từ khóa tối thiểu một tài liệu phải chứa.
- **\(k\le q\)** cho biết số từ khóa yêu cầu không vượt quá số từ khóa được hỏi.
- **\(T=\sum_i|L(x_i)|\)** cộng độ dài của tất cả danh sách. Một tài liệu xuất hiện trong nhiều danh sách được tính nhiều lần.
- **\(\text{đếm}\ge k\)** quyết định có xuất mã tài liệu đang xét hay không.
- **\(O(q)\)** là chi phí vun đống ban đầu từ các đầu danh sách.
- **\(O(\log q)\)** là chi phí một lần lấy hoặc chèn vào đống có quy mô tối đa bằng số danh sách.
- **\(O(q)+O(T\log q)\)** cộng chi phí khởi tạo với chi phí xử lý các phần tử của tất cả danh sách.

Từ bất biến, em hiểu vì sao đống không cần lớn hơn số danh sách. Tuy nhiên, chú thích “\(T\) lần lấy, đẩy” khiến em chưa biết có đúng \(T\) lần đẩy thêm sau khi khởi tạo hay không. Số lần lấy và số lần bổ sung trong chính ví dụ **không rút ra được từ trang chiếu** (`lec12-s07-09b`) một cách rõ ràng.

---

## 2. Đánh giá tổng thể sau chỉnh sửa

**Bản sửa có tiến bộ rõ rệt về khả năng theo dõi trạng thái của thuật toán.** Hai trang bổ sung cho bài băm và bài trộn danh sách đã được sử dụng đúng vào những phần khó nhất của mạch.

Tôi đã đối chiếu `nhan-xet-truoc.md`, `storyboard-chung.md`, `ghi-chu.md` và chạy lại cả bốn ví dụ. Các trạng thái cây, mã băm, nội dung thùng, hàng bitmap và ba lượt trộn đều cho kết quả đúng.

Điểm còn hạn chế là sinh viên có thể lần theo lời giải của bộ dữ liệu hiện tại nhưng chưa chắc tự thực hiện được khi thay dữ liệu. Một số quy tắc quyết định vẫn phải suy ngược từ ví dụ.

### 2.1. Những đề xuất lần trước đã được thực hiện

**Đã thực hiện tốt**

- `lec12-s07-03` — Bổ sung đường tìm khóa 8 và nhãn khoảng dưới nút trong. Hình dự kiến giải thích được tác dụng của mốc 9.
- `lec12-s07-05` — Bổ sung đầy đủ mười mã băm, các mục của bảng địa chỉ và độ sâu từng thùng sau ba lần tách đầu.
- `lec12-s07-05b` — Bổ sung sơ đồ địa chỉ, phép tính số mục cùng trỏ tới một thùng và phép kiểm tra tổng số mục.
- `lec12-s07-06`, `lec12-s07-07` — Căn thẳng dữ liệu lương, số bản ghi và từng ô bitmap.
- `lec12-s07-05b`, `lec12-s07-09b` — Thực hiện đề xuất tăng từ 10 lên 12 trang, giữ thời lượng 60 phút. Đây là quyết định hợp lý.

**Đã thực hiện một phần**

- `lec12-s07-02` — Có thêm trạng thái gốc sau mỗi lần chèn gây tách và hai nhãn “chép 29”, “chuyển 19”. Vẫn thiếu gốc tạm có năm con.
- `lec12-s07-05b` — Có hình trước và sau, nhưng khung sau đã bao gồm cả lần chèn 31, làm mờ tác dụng riêng của lần chèn 29.
- `lec12-s07-07` — Đã chỉ ra hai cột 7 và 10 có lương dưới ngưỡng dù thuộc S4. Chưa có tình huống một ứng viên qua phép AND rồi bị loại.
- `lec12-s07-09`, `lec12-s07-09b` — Đã bổ sung thao tác cập nhật đúng danh sách nguồn, bất biến, ba lượt chạy và chú thích chi phí. Phần khởi tạo, kết thúc và lập luận đếm đúng vẫn chưa hoàn chỉnh.

**Chưa thực hiện**

- `lec12-s07-00` — Câu hỏi xuyên suốt buổi thực hành.
- `lec12-s07-01` — Sức chứa thực tế của lá.
- `lec12-s07-04` — Quy ước đọc mã từ trái sang phải và hành động khi hết khả năng tách.
- `lec12-s07-06` — Thống nhất đơn vị lương và trục số thể hiện vị trí ngưỡng truy vấn.
- `lec12-s07-08` — Đầu vào cụ thể và điều kiện danh sách tăng nghiêm ngặt. Storyboard ghi rõ đã bỏ đề xuất đầu vào mẫu vì trang đạt trần số từ.
- `lec12-s07-03` đến `lec12-s07-05b`, `lec12-s07-07` đến `lec12-s07-08` — Các câu hỏi chuyển tiếp giúp so sánh những phương pháp liên tiếp.

### 2.2. Điều cần ưu tiên ở vòng sửa tiếp theo

Theo storyboard chung, Thuật toán 12.39 được dành riêng cho sinh viên tự xây dựng trong buổi bài tập. Vì vậy, **`lec12-s07-09` và `lec12-s07-09b` hiện là hai trang cần ưu tiên nhất**. Đây là lần đầu sinh viên được tiếp cận lời giải hoàn chỉnh của thuật toán này.

Tiếp theo là lần tách lan lên gốc ở `lec12-s07-02` và quy tắc lựa chọn giữa tách thùng với nhân đôi bảng ở `lec12-s07-04`, `lec12-s07-05`.

Có thể giải quyết các vấn đề này trong 12 trang hiện tại bằng cách thay một số câu kể kết quả bằng quy tắc và hình trung gian.

---

## 3. Góp ý cụ thể từng trang

### 3.1. `lec12-s07-00` — Cho buổi thực hành một câu hỏi chung

Dòng dẫn hiện tại vẫn chủ yếu liệt kê tên bốn hoạt động. Bảng mạch trong `storyboard-chung.md` cũng chưa có câu hỏi riêng cho mạch 7.

Sinh viên cần biết sau khi chạy tay bốn bài, mình phải hiểu thêm điều gì về câu hỏi trung tâm của Bài 12.

**Đề xuất thay dòng dẫn**

> Khi dữ liệu tăng, chỉ mục thay đổi thế nào? Khi truy vấn, nhờ chỉ mục ta bỏ qua được những gì?

**Hình đề xuất**

Chia trang thành hai nhóm nhỏ.

- **Khi chèn** — Một lá chứa ba khóa và một thùng chứa ba bản ghi. Bên dưới ghi “Cùng mười khóa”.
- **Khi tìm** — Một dải mười hai ô có hai ô được khoanh và ba danh sách có các mã trùng nhau.

Dưới nhóm thứ nhất đặt câu hỏi “Tách ở đâu?”. Dưới nhóm thứ hai đặt câu hỏi “Cần kiểm tra gì?”.

Bố cục này cũng giúp sinh viên nhận ra cấu trúc hai nửa của buổi học.

### 3.2. `lec12-s07-01` — Giúp sinh viên quyết định đúng ngay lần chèn 7

**Đề xuất cũ chưa được thực hiện và vẫn cần sửa.**

Theo Định nghĩa 12.13 trong ghi chú, lá của B+-Tree bậc 4 chứa tối đa ba khóa. Con trỏ cuối được dành để nối sang lá tiếp theo.

Câu hiện tại dễ khiến sinh viên cho phép lá chứa bốn khóa, dẫn đến sai toàn bộ bài.

**Đề xuất thay câu mở đầu**

> B+-Tree rỗng, bậc 4. Nút trong tối đa 4 con. Lá tối đa 3 khóa, nối sang lá kế.

**Hình đề xuất**

Vẽ một lá gồm ba ô khóa `[2 | 3 | 5]` và một ô con trỏ riêng có mũi tên sang phải. Đặt khóa 7 phía trên lá, kèm dấu hỏi.

Không cần vẽ sẵn hai lá kết quả. Sinh viên vẫn phải tự quyết định cách chia và chọn mốc đưa lên cha.

### 3.3. `lec12-s07-02` — Bổ sung đúng trạng thái khó nhất của bài cây

Cột “Gốc sau khi chèn” là một cải tiến tốt. Ba dòng đầu hiện đủ để sinh viên lần theo sự phát triển của gốc.

Dòng chèn 31 vẫn đi thẳng từ gốc `[5 | 11 | 19]` đến gốc `[19]`. Khoảnh khắc giải thích vì sao chiều cao cây tăng bị bỏ qua.

**Đề xuất giữ bảng hiện tại và sửa phần hình thành hai trạng thái liên tiếp.**

**Khung trái — Sau khi tách lá**

- Lá `[19, 23, 29]` nhận thêm 31.
- Hai lá mới là `[19, 23]` và `[29, 31]`.
- Dùng nét đứt nối số 29 ở lá phải tới nút cha.
- Nút cha tạm thời chứa `[5 | 11 | 19 | 29]`.
- Vẽ đủ năm con trỏ, khoanh con trỏ thứ năm và ghi “5 con, tối đa 4”.

**Khung phải — Sau khi tách gốc**

- Chia năm con thành nhóm ba con bên trái và hai con bên phải.
- Nút trong bên trái chứa `[5 | 11]`.
- Nút trong bên phải chứa `[29]`.
- Chuyển mốc 19 phân cách hai nhóm lên gốc mới `[19]`.

Giữ số 29 ở lá phải và ở nút trong. Với số 19, làm rõ nó rời mức nút trong cũ nhưng vẫn tồn tại ở lá chứa khóa dữ liệu.

Dưới hình chỉ cần hai nhãn ngắn.

> Tách lá — Chép đầu lá phải.
> Tách nút trong — Chuyển mốc phân cách.

Cách trình bày này giúp sinh viên tự giải thích cả việc chọn 19 lẫn sự khác nhau giữa hai thao tác của Thuật toán 12.20.

Ngoài ra, đề ở `lec12-s07-01` yêu cầu ghi cây sau mỗi lần tách nút. Bổ sung trạng thái tạm trên cũng giúp lời giải đáp ứng sát hơn yêu cầu này.

### 3.4. `lec12-s07-03` — Giữ hình mới, tinh chỉnh câu trả lời

**Đây là một trong những đề xuất cũ được thực hiện tốt nhất.**

Việc vẽ đường tìm 8 qua nút `[5 | 9 | 11]` và ghi khoảng dưới các nhánh giúp sinh viên hiểu được vai trò của mốc vừa xuất hiện sau khi chèn 10.

Khi dựng hình, nên ghi rõ bốn khoảng dưới nút này.

- Nhỏ hơn 5.
- Từ 5 đến dưới 9.
- Từ 9 đến dưới 11.
- Từ 11 đến dưới 19.

Đặc biệt cần thể hiện rõ khóa bằng 9 thuộc nhánh bên phải của mốc 9.

Có thể thay dòng (d) bằng câu có thêm nguyên nhân.

> (d) 8 nhỏ hơn 9, vào `[5, 7]`, không tách.

Không cần thêm trang hoặc thêm một cây hoàn chỉnh nữa.

### 3.5. `lec12-s07-04` — Đưa quy tắc cần để làm bài lên ngay đề bài

Trang đã chạm trần 60 từ. Vì vậy nên rút gọn phần liệt kê yêu cầu, dành chỗ cho quy ước mà sinh viên cần trước khi bắt đầu tính.

Có ba thông tin quan trọng.

- Đọc mã băm từ trái sang phải.
- Bảng dùng \(g\) bit đầu, thùng \(j\) có chung \(g_j\) bit đầu.
- Khi không thể phân biệt thêm bằng bit, sử dụng thùng tràn.

Cụm “luật dừng khi \(g_j=3\)” hiện chưa nói rõ dừng thao tác nào. Sinh viên có thể hiểu nhầm rằng cần dừng cả quá trình chèn ngay khi một thùng đạt độ sâu ba.

**Hình đề xuất**

Dùng riêng khóa 11 làm mẫu.

- Viết `11 mod 8 = 3`.
- Bên cạnh là ba ô `0 | 1 | 1`.
- Đặt ba ngoặc dưới lần lượt một, hai và ba ô đầu.
- Ghi các tiền tố tương ứng `0`, `01`, `011`.

Sinh viên sẽ thấy ngay vì sao cùng một khóa có thể được tra bằng những địa chỉ dài khác nhau trong quá trình bảng phát triển.

Theo Thuật toán 12.28, nếu thùng đầy và tất cả mã băm của thùng cùng mã mới trùng hoàn toàn thì cũng có thể phải dùng thùng tràn dù chưa dùng hết số bit. Dãy khóa của bài này không phát sinh trường hợp đó. Có thể nêu quy tắc đầy đủ trong ghi chú diễn giả và giữ trên mặt trang một câu ngắn về việc hết khả năng phân biệt.

### 3.6. `lec12-s07-05` — Từ bảng kết quả đến quyết định nhân đôi

**Trang này đã khắc phục phần lớn thiếu sót của lần trước.**

Bảng mã băm đúng và đầy đủ. Các trạng thái sau 7, 17, 19 cũng đúng. Việc viết `1*`, `00*`, `1**` giúp tiết kiệm diện tích đáng kể.

Còn hai điểm nên sửa.

#### Giải thích dấu sao

Ngay dưới bảng mã hoặc trong tiêu đề cột, thêm chú thích ngắn.

> `*` là 0 hoặc 1.

Nếu không có chú thích, sinh viên có thể hiểu `1**` là một địa chỉ duy nhất hoặc một cách viết tắt chưa rõ nghĩa.

#### Làm nổi bật điều kiện nhân đôi

Bảng hiện cho thấy độ sâu tăng từ 1 lên 2 rồi 3, nhưng chưa giải thích tại sao.

Đề xuất thêm một cột hẹp “Trước tách”, chứa ba phép so sánh.

- Chèn 7, thùng ban đầu có độ sâu `0 = 0`.
- Chèn 17, A có độ sâu `1 = 1`.
- Chèn 19, C có độ sâu `2 = 2`.

Ghi một dòng kết luận dưới bảng.

> Thùng đầy, độ sâu bằng bảng, cần nhân đôi trước khi tách.

Quy tắc này áp dụng sau khi đã kiểm tra khả năng tiếp tục phân biệt bằng bit.

Khi chuyển sang `lec12-s07-05b`, sinh viên sẽ tự nhận ra một trường hợp khác vì độ sâu thùng B nhỏ hơn độ sâu bảng.

### 3.7. `lec12-s07-05b` — Tách riêng tác dụng của 29 và 31

Trang mới rất có giá trị. Đây là lần đầu trong lời giải sinh viên có thể nhìn thấy sự khác nhau giữa số thùng và số mục của bảng địa chỉ.

Điểm cần sửa nằm ở hai nhãn hình hiện tại.

- Khung trái ghi “trước 29”.
- Khung phải ghi “sau 31”.

Hai khung bao gồm hai phép chèn. Sinh viên khó xác định khóa 31 có tham gia vào việc tách thùng hay không.

**Đề xuất đổi khung phải thành “sau 29”, sau đó đánh dấu riêng bước chèn 31.**

Trong khung trái, giữ bốn đường nối từ `100`, `101`, `110`, `111` tới B `[5, 7, 23]`.

Trong khung phải, thể hiện hai nhóm.

- `100`, `101` cùng trỏ tới B `[5, 29]`.
- `110`, `111` cùng trỏ tới E `[7, 23]`.

Vẽ khóa 31 trong một ô nét đứt ở cuối E, có nhãn “Chèn tiếp 31”. Như vậy một hình tĩnh vẫn chở được cả kết quả sau 29 và cấu trúc cuối.

#### Làm cho công thức có thể đọc bằng mắt

Đặt cạnh sơ đồ hai chuỗi.

- `1**` có hai bit tự do, tạo bốn địa chỉ.
- `10*` và `11*` mỗi nhóm có một bit tự do, tạo hai địa chỉ.

Sau đó đặt công thức tổng quát ngay trên hai phép tính đã có.

\[
\text{Số mục trỏ tới thùng }j=2^{g-g_j}.
\]

\[
\underbrace{2^{3-1}=4}_{\text{trước khi tách}}
\qquad
\underbrace{2^{3-2}=2}_{\text{mỗi thùng sau tách}}
\]

Như vậy sinh viên có thể tự kể rằng lấy số bit của địa chỉ trừ số bit đã cố định sẽ được số bit còn tự do.

Giữ nguyên phép kiểm tra tổng số mục ở cuối trang. Nên đặt tên thùng dưới từng số hạng để người học đối chiếu ngay với hình.

\[
\underbrace{2}_{A}+
\underbrace{1}_{C}+
\underbrace{1}_{D}+
\underbrace{2}_{B}+
\underbrace{2}_{E}
=8=2^3.
\]

### 3.8. `lec12-s07-06` — Thống nhất đơn vị và làm rõ vị trí ngưỡng 80

Việc chuyển dãy lương sang bảng hai hàng đã giải quyết được khó khăn đếm vị trí bản ghi.

Trang vẫn sử dụng các số 65, 90, 40 trong bảng dữ liệu nhưng lại dùng 50 000, 60 000, 70 000 trong bảng khoảng. Sinh viên phải tự đổi đơn vị trong lúc làm bài.

**Đề xuất dùng đơn vị nghìn cho toàn bộ trang.**

Thay bảng khoảng bằng một trục số nằm ngang, ghi ba mốc 50, 60, 70, tương ứng bốn đoạn S1–S4.

Đặt thêm một đường nét đứt tại 80, nằm bên trong S4. Đánh dấu hai khoảng nhỏ trong S4.

- Từ 70 đến dưới 80.
- Từ 80 trở lên.

Đặt câu hỏi cạnh mốc 80.

> S4 có đủ để trả lời chính xác không?

Hình này giúp sinh viên dự đoán nhu cầu kiểm tra lại lương trước khi xem lời giải.

### 3.9. `lec12-s07-07` — Cho thấy một ứng viên thực sự bị loại

Bảng bit mới là cải tiến trực quan rất tốt. Tôi đã kiểm tra lại cả sáu hàng và chúng đều đúng.

Viền đứt ở cột 7 và 10 cũng có ý nghĩa, vì lương 75 và 72 đều thuộc S4 nhưng thấp hơn ngưỡng truy vấn.

Tuy nhiên, hai bản ghi này không thuộc Finance. Chúng đã bị loại ngay ở phép AND. Vì thế chúng chưa minh họa trực tiếp tình huống phải loại một ứng viên sau khi đọc lại lương.

**Nên dùng lại câu hỏi thay đổi ngưỡng đã đề xuất ở vòng trước.**

> Nếu tăng ngưỡng lên 85 nghìn, hàng AND có đổi không?

Giữ nguyên bảng hiện tại và kẻ viền đậm xuyên suốt hai cột 2 và 9. Dưới bảng đặt hai dòng ngắn.

- Ngưỡng 80 — Bản ghi 2 và 9.
- Ngưỡng 85 — Chỉ bản ghi 2.

Hai truy vấn có cùng bitmap ứng viên nhưng khác kết quả cuối.

Đây là một cách rất tiết kiệm để sinh viên tự giải thích vì sao chỉ mục theo khoảng cần bước kiểm tra lại. Không phải thay dữ liệu gốc hay thêm một trang lời giải.

### 3.10. `lec12-s07-08` — Tạo cơ hội để sinh viên tự nghĩ ra thuật toán

Việc bỏ dữ liệu mẫu vì trang đã đạt 60 từ là một quyết định có lý do về bố cục. Tuy nhiên, xét về học tập, bài cuối cần ví dụ cụ thể hơn ba bài trước vì sinh viên phải tự đề xuất thuật toán mới.

Có thể giải quyết bằng việc rút gọn câu chữ và sử dụng bảng số.

**Đề xuất mặt trang**

> Cho các danh sách đảo tăng nghiêm ngặt. Tìm tài liệu chứa ít nhất \(k\) trong \(q\) từ khóa.

Đặt bên dưới ba danh sách, mỗi danh sách trên một dòng, các mã tài liệu nằm trong từng ô.

```text
data       [1] [2]
clean      [1] [3]
base       [2] [3]

q = 3       k = 2       T = 6
```

Giữ công thức định nghĩa \(T\), yêu cầu giải thích tính đúng và tính chi phí. Có thể rút gọn dòng nhắc về đống thành công thức với nhãn ngắn.

Câu hỏi gợi mở phù hợp nhất là:

> Muốn tìm mã nhỏ nhất còn lại, cần nhìn vị trí nào của mỗi danh sách?

Câu hỏi này chưa cho sẵn thuật toán, vẫn giữ được mục tiêu để sinh viên tự xây dựng lời giải.

**Cần ưu tiên cụm “tăng nghiêm ngặt”.** Đây là giả thiết được nêu trong Thuật toán 12.39 và cần thiết để chứng minh mỗi danh sách đóng góp tối đa một lần cho mỗi mã tài liệu.

### 3.11. `lec12-s07-09` — Viết thành thuật toán có thể tự chạy được

Đây là trang cần sửa nhiều nhất trong phiên bản hiện tại.

Hai bước đang có đã mô tả được phần lõi của vòng lặp, đặc biệt là việc bổ sung phần tử từ cùng danh sách. Tuy nhiên, sinh viên vẫn chưa có đủ hướng dẫn để bắt đầu và kết thúc thuật toán.

Ngoài ra, cách đặt bước xuất kết quả trước câu mô tả cập nhật đống khiến thứ tự thao tác chưa thật rõ.

**Đề xuất thay toàn bộ danh sách bước bằng phiên bản ngắn sau.**

1. Vun đống nhỏ nhất từ đầu mỗi danh sách khác rỗng.
2. Lấy, đếm mọi phần tử cùng mã nhỏ nhất.
3. Mỗi lần lấy, bổ sung từ cùng danh sách nếu còn.
4. Đủ \(k\), xuất mã. Lặp tới khi rỗng.

Khi dựng trang, có thể gộp bước 2 và 3 bằng thụt dòng để thể hiện rằng thao tác bổ sung diễn ra sau mỗi lần lấy. Đếm lại số từ theo quy ước của deck và rút gọn nhãn nếu cần.

Nên đặt một hình nhỏ hoặc một dòng minh họa cho cấu tạo phần tử đống.

\[
(\underbrace{1}_{\text{mã tài liệu}},
 \underbrace{\mathrm{data}}_{\text{danh sách nguồn}})
\]

Sinh viên cần nhận ra vai trò của cả hai thành phần. Mã tài liệu dùng để so sánh và đếm, còn danh sách nguồn cho biết phải lấy phần tử kế tiếp ở đâu.

### 3.12. `lec12-s07-09b` — Hoàn thiện tính đúng và liên kết với chi phí

Trang mới đã có ba lượt đống, bất biến và hai số hạng chi phí. Đây là tiến bộ lớn so với phiên bản chỉ có trạng thái đầu.

Ba việc sau sẽ giúp trang này thực sự trả lời được câu hỏi “vì sao đúng” của đề bài.

#### A. Thể hiện sự thay đổi giữa hai lượt

Mô tả hình hiện tại liệt kê ba đống liên tiếp. Khi dựng hình, cần cho sinh viên nhìn thấy phần tử nào bị lấy ra, phần tử nào được đưa vào thay thế.

**Khung 1**

Đống chứa `(1,d)`, `(1,c)`, `(2,b)`. Khoanh hai số 1, ghi “đếm 2”. Dùng nét đứt chỉ tới hai phần tử bổ sung `(2,d)` và `(3,c)`.

**Khung 2**

Đống chứa `(2,d)`, `(2,b)`, `(3,c)`. Khoanh hai số 2. Đặt nhãn “d hết” và chỉ ra phần tử bổ sung duy nhất `(3,b)`.

**Khung 3**

Đống chứa `(3,c)`, `(3,b)`. Khoanh hai số 3. Sau khi lấy, vẽ ký hiệu đống rỗng.

Giữ ba khung tĩnh, với các ký hiệu `d`, `c`, `b` được giải thích ngay trên hình.

#### B. Đưa bất biến đến kết luận đếm đúng

Bất biến hiện tại đúng về ý tưởng, nhưng nên bổ sung điều kiện “còn phần tử”.

> Đống giữ đầu chưa xét của mỗi danh sách còn phần tử.

Sau đó cần một câu nối từ bất biến tới kết luận.

> Mã nhỏ nhất chỉ có thể nằm ở đầu, mỗi danh sách góp tối đa một lần.

Đây là phần cốt lõi của chứng minh Mệnh đề 12.40.

Có thể minh họa ngay trong khung đầu. Hai danh sách `data` và `clean` đang có đầu là 1. Danh sách `base` đã bắt đầu bằng 2, nên chắc chắn không còn số 1 nào phía sau.

Sinh viên sẽ hiểu vì sao có thể kết thúc việc đếm mã 1 và chuyển sang mã 2.

Một câu hỏi phụ rất hiệu quả là:

> Vẫn ba danh sách này, nếu cần đủ ba từ khóa thì xuất mã nào?

Đáp án là không có mã nào. Ví dụ hiện tại nhờ đó kiểm tra được cả trường hợp bị loại mà không cần thay hình.

#### C. Gắn công thức chi phí với chính ba lượt chạy

Công thức hiện tại đúng.

\[
O(q)+O(T\log q).
\]

Điểm cần sửa là chú thích “\(T\) lần lấy, đẩy”. Cách ghi này dễ khiến sinh viên nghĩ có đúng \(T\) lần lấy và đúng \(T\) lần đẩy thêm sau khi vun đống.

Trong ví dụ, số thao tác thực tế là:

- Vun đống từ ba phần tử đầu.
- Lấy ra sáu phần tử trong ba lượt.
- Bổ sung hai phần tử ở lượt đầu, một phần tử ở lượt thứ hai và không bổ sung ở lượt cuối.

Tổng cộng có **sáu lần lấy và ba lần bổ sung sau khởi tạo**.

Đề xuất đặt dưới hình công thức sau.

\[
\underbrace{O(q)}_{\text{vun đống}}
+
\underbrace{O(T\log q)}_{\text{xử lý }T\text{ phần tử}}
\]

Ngay dưới hai phần tương ứng, đặt hai nhãn số.

- `q = 3`, đống tối đa 3 phần tử.
- `T = 6`, lấy 6, bổ sung 3.

Cần ghi rõ đây là chi phí phép toán. Bài tập đang yêu cầu tính theo \(q,T\), nên không cần đưa thêm công thức thời gian đọc đĩa lên trang này.

Nếu không đủ chỗ trong giới hạn 30 từ của trang có hình, chuyển phần định nghĩa cấu tạo đống và bất biến khởi tạo sang `lec12-s07-09`, để `lec12-s07-09b` tập trung vào ba lượt chạy, lý do đếm đúng và chi phí.

---

## 4. Cải thiện mạch dẫn dắt giữa bốn bài

### 4.1. `lec12-s07-02`, `lec12-s07-05b` — Khai thác việc dùng cùng mười khóa

Đề xuất lần trước về so sánh hai cấu trúc vẫn chưa được thực hiện. Đây là cơ hội tốt để nối phần thực hành với câu hỏi trung tâm của Bài 12.

Sau khi hoàn thành bảng băm, đặt câu hỏi:

> Với mười khóa ban đầu, muốn tìm các khóa từ 5 đến 11 thì phải xem những lá hoặc thùng nào?

Theo đúng dữ liệu của hai bài, kết quả cần tìm là 5, 7, 11.

- Trên cây sau câu (a), ba khóa nằm trong hai lá liên tiếp `[5, 7]` và `[11, 17]`.
- Trong bảng băm cuối, chúng nằm ở ba thùng B, E và D.

Có thể đặt hai hình thu nhỏ cạnh nhau. Hình cây khoanh hai lá liền nhau, hình băm khoanh ba thùng chứa kết quả.

Cần dùng cây sau câu (a) ở `lec12-s07-02` để bảo đảm hai bên có cùng bộ dữ liệu. Cây ở `lec12-s07-03` đã có thêm 8, 9 và 10.

Qua ví dụ này, sinh viên thấy được giá trị của thứ tự khóa khi truy vấn khoảng. Không nên suy trực tiếp số lần đọc đĩa chỉ từ số lá và số thùng được khoanh, vì còn phải xét đường tìm và cách xác định các thùng cần tra.

### 4.2. `lec12-s07-07`, `lec12-s07-08` — Từ phép AND đến đếm số điều kiện

Hai bài cuối có một liên hệ rất tự nhiên.

Bài bitmap vừa yêu cầu bản ghi thuộc Finance và đồng thời đạt ngưỡng lương. Bài danh sách đảo cho phép một tài liệu chỉ cần khớp một số từ khóa.

Có thể kết thúc `lec12-s07-07` bằng câu hỏi chuyển tiếp:

> Có ba điều kiện, chỉ cần thỏa hai. AND cả ba có được không?

Sau đó, tại `lec12-s07-08`, cho sinh viên nhìn ba danh sách và đếm trực tiếp số lần mỗi mã xuất hiện.

Sinh viên sẽ thấy nhu cầu dùng bộ đếm trước khi bắt đầu nghĩ đến cấu trúc đống. Điều này làm cho việc xây dựng thuật toán tự nhiên hơn.

### 4.3. `lec12-s07-05b`, `lec12-s07-09b` — Phân bổ dung lượng hình

Tôi đề nghị **giữ nguyên 12 trang và 60 phút**. Hai trang bổ sung đã giải quyết đúng nhu cầu của mạch.

Khi dựng ở kích thước 1280 × 720 theo storyboard chung, cần kiểm tra đặc biệt hai trang có mật độ thông tin cao.

- `lec12-s07-05b` có tám địa chỉ, năm thùng, hai trạng thái và hai phép tính. Nên giữ cố định tám địa chỉ, chỉ vẽ lại những đường nối bị thay đổi.
- `lec12-s07-09b` có ba trạng thái đống, bất biến và công thức chi phí. Nên dùng ba khung ngang đồng dạng, nhãn lấy và bổ sung thật ngắn.

Các hình cần được đánh giá lại sau khi dựng thực tế về cỡ chữ, khoảng cách đường nối và khả năng theo dõi từ cuối lớp. Hiện chỉ có thể đánh giá chất lượng theo mô tả storyboard.

---

## 5. Thứ tự ưu tiên chỉnh sửa

1. **`lec12-s07-08`, `lec12-s07-09`, `lec12-s07-09b`** — Bổ sung giả thiết tăng nghiêm ngặt, khởi tạo và kết thúc thuật toán, lý do đếm đúng và số thao tác thực tế. Đây là phần duy nhất sinh viên phải tự xây dựng một thuật toán chưa được giảng hoàn chỉnh.
2. **`lec12-s07-01`, `lec12-s07-02`** — Làm rõ sức chứa của lá và vẽ gốc tạm có năm con khi chèn 31.
3. **`lec12-s07-04`, `lec12-s07-05`, `lec12-s07-05b`** — Nêu quy ước đọc bit, điều kiện nhân đôi, ý nghĩa bit tự do và trạng thái ngay sau khi chèn 29.
4. **`lec12-s07-00`, `lec12-s07-05b`, `lec12-s07-07`, `lec12-s07-08`** — Bổ sung câu hỏi xuyên suốt và hai điểm chuyển giữa các bài.
5. **`lec12-s07-06`, `lec12-s07-07`** — Thống nhất đơn vị lương và thử thay ngưỡng từ 80 lên 85 để làm rõ bước kiểm tra lại ứng viên.

## 6. Chấm điểm bản sau chỉnh sửa

So với lần trước, tiến bộ lớn nhất nằm ở trực quan hóa và liên kết ví dụ với công thức. Các bảng và hình mới đã giúp sinh viên theo được nhiều bước mà trước đây phải dựa vào lời giảng.

Ba tiêu chí về ý đồ, hiểu trực quan thuật toán và liên kết ví dụ–toán vẫn dưới 9 vì mục Kể lại như sinh viên còn những khoảng trống cụ thể. Điểm trực quan hóa phản ánh chất lượng hình dự kiến ở giai đoạn storyboard, chưa bao gồm kiểm tra trang chiếu đã dựng.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8,0 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8,0 |
