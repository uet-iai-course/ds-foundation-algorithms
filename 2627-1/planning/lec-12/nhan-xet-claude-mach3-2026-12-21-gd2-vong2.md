# Nhận xét của Claude CLI (thay Codex): mạch 3 "Chỉ mục có thứ tự và B+-Tree", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `96006cd`; 17 trang (lec12-s03-00, lec12-s03-01, lec12-s03-01b, lec12-s03-03, lec12-s03-02, lec12-s03-04b, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11, lec12-s03-12, lec12-s03-13, lec12-s03-14).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach3-2026-12-21-gd2-vong1.md`.
- Điểm: Ý đồ của mạch 8,4; Hiểu trực quan thuật toán 8,8; Mạch dẫn dắt 8,6; Trực quan hóa 8,9; Liên kết ví dụ–toán 8,9; Cân bằng trực giác–chứng minh 9,4; Từ lý thuyết đến thuật toán 9,3. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục có thứ tự và B+-Tree" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/3

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 17 trang của phần này, đúng thứ tự trình chiếu (lec12-s03-00, lec12-s03-01, lec12-s03-01b, lec12-s03-03, lec12-s03-02, lec12-s03-04b, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11, lec12-s03-12, lec12-s03-13, lec12-s03-14), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s03-01b). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sau chỉnh sửa: Mạch 3 "Chỉ mục có thứ tự và B+-Tree" (Bài 12)

Tôi dựa vào 17 ảnh trong `trang/`, `mach.md`, `cac-mach-khac.md` và `nhan-xet-truoc.md`, không truy cập web. `mach.md` không có dấu ⟨bấm k⟩, nên tôi đánh giá trạng thái cuối của mỗi trang.

So với bản được nhận xét lần trước, những thay đổi thấy trên mặt trang gồm:

- **Thứ tự trang:** trang đếm cây `s03-04b` nay đứng trước định lý `s03-04`.
- **`s03-00`:** câu mở đầu được viết lại.
- **`s03-01`:** thêm nhãn "một mục mỗi khóa" và "chưa tính dữ liệu".
- **`s03-07`:** suy ra chiều cao 4 mức của cây `takes` từ bậc n = 20.
- **`s03-09` và `s03-11`:** thêm nhãn "4/4 con".
- **`s03-12`:** thêm khung lá tạm, nhãn "5 con > 4: tràn", mũi tên Gold đi đúng chỗ và nhãn "vẫn ở lá".
- **`s03-14`:** thêm phép kẹp 12 < 14 < 16, và hình chỉ vẽ khối 3.

---

## I. Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 2, em thấy tìm nhị phân trên 400 khối mất 36,9 ms, vượt ngân sách 10 ms. Bản ghi chèn vào khối tràn thì bị bỏ sót. Phần này tìm một chỉ mục vừa có đường tìm ngắn, chỉ vài khối, vừa chịu được phép chèn. Mạch đi từ chỉ mục nhiều mức tĩnh (đọc 3 khối cho một triệu bản ghi nhưng hỏng khi chèn) sang B+-Tree. Phần B+-Tree học lần lượt cấu trúc, cận chiều cao, tìm điểm và tìm khoảng, chi phí, chèn bằng tách nút, rồi kiểm tra lại đường tìm Katz sau hai lần chèn.

**Chỗ không kể lại được:**

- Trang mở đầu nói "chèn nhiều thì khối **chỉ mục** đầy, phải thêm khối tràn". Nhưng hình minh họa ở `s03-01b` cho thấy khối **dữ liệu** 2 đầy, chỉ mục giữ nguyên, và hậu quả là **tìm không thấy**, không phải đường tìm dài ra. Khối chỉ mục đầy trông ra sao, vì sao khối tràn làm đường tìm dài, và tách nút chữa đúng chỗ đó thế nào: **không rút ra được từ trang chiếu** (`lec12-s03-00`, `lec12-s03-01`, `lec12-s03-01b`).
- Trang cuối không quay lại ca Verdi (mã 32222), nên em không kể được B+-Tree xử lý chính tình huống mở đầu ra sao: **không rút ra được từ trang chiếu** (`lec12-s03-14`).

### 2. Các phương pháp và thuật toán

#### 2.1. Chỉ mục nhiều mức (`s03-01`)

- **Ý tưởng:** lập chỉ mục cho chính chỉ mục. Mỗi mức chỉ đọc một khối.
- **Cách chạy:**
  - Mức dưới cùng là chỉ mục dày: mỗi khóa một mục, gồm 10 000 khối.
  - Trên đó là chỉ mục thưa 100 khối: mỗi khối mức dưới có một mục. Trên cùng là 1 khối.
  - Khi tìm, em đọc khối trên cùng, chọn mốc lớn nhất không vượt khóa cần tìm, rồi xuống khối tương ứng ở mức dưới. Lặp lại như vậy, em đọc 3 khối chỉ mục rồi tới dữ liệu.
  - Trong khung phóng, tìm 58583 thì chọn mốc 45565 và đọc khối 3.
- **Vì sao giải được vấn đề:** mỗi lần đọc chọn 1 trong 100 nhánh thay vì 1 trong 2, nên chỉ cần 3 lần đọc thay vì 14.
- **Khác phương pháp trước:** tìm nhị phân trên 10 000 khối chỉ mục dày cần 14 lần định vị.
- **Mức kể lại:** đủ. Chữ "Tối đa:" đứng trơ trọi; em chỉ hiểu nó nói về tìm nhị phân nhờ nhãn "chỉ mục dày 14 lần" trong hình.

#### 2.2. Chỉ mục thưa khi chèn (`s03-01b`)

- **Cách chạy:**
  - 32222 nằm giữa hai mốc 22222 và 45565, nên thuộc khối 2.
  - Khối 2 đầy, nên bản ghi vào khối tràn ở cuối tệp. Chỉ mục giữ nguyên.
  - Khi tìm lại, mục (22222, 2) dẫn tới khối 2, và em không thấy 32222.
- **Khác phương pháp trước:** trang này gần như lặp lại hình `s02-07` (cùng mã 32222, cùng khối tràn), chỉ thêm tầng chỉ mục thưa ở trên.
- **Không rút ra được từ trang chiếu** (`lec12-s03-01b`):
  - Cách sửa tự nhiên là gì (nối khối tràn vào khối 2, hay thêm mục chỉ mục?) và cái giá của cách sửa đó.
  - Trang này liên quan thế nào tới câu hỏi "khối chỉ mục đầy" ở `s03-01`.

#### 2.3. Cấu trúc B+-Tree (`s03-03`, `s03-02`)

- **Ý tưởng:** đây là một chỉ mục nhiều mức, nhưng mỗi nút có chỗ trống và được phép tách. Mọi lá cùng mức, và các lá nối thành chuỗi.
- **Cách đọc cây trong ví dụ:**
  - Gốc Mozart chia các tên thành hai phần: trước Mozart, và từ Mozart trở đi.
  - Nút Einstein, Gold có 3 con và 2 mốc, ứng với ba khoảng: trước Einstein; từ Einstein tới trước Gold; từ Gold tới trước Mozart.
  - Lá chứa tên và con trỏ tới khối dữ liệu. Mỗi nút là một khối.
- **Định nghĩa với n = 4:** lá khác gốc có 2 tới 3 khóa; nút trong khác gốc có 2 tới 4 con; gốc có ít nhất 2 con.
- **Vì sao giải được vấn đề:** nút có chỗ trống và có độ đầy tối thiểu, các lá cùng mức, nên mọi đường tìm dài bằng nhau và bị chặn trên.
- **Khác phương pháp trước:** nút có p con chỉ cần p − 1 mốc (nhãn "3 con, 2 mốc" cho thấy điều này). Chỉ mục thưa không có ràng buộc độ đầy tối thiểu.
- **Chỗ thiếu nhỏ:** mũi tên ngang giữa các lá dùng để làm gì thì phải tới `s03-06` mới hiểu. Định nghĩa cũng không nói khóa trong lá xếp tăng.

#### 2.4. Đếm cây ít khóa nhất để có cận chiều cao (`s03-04b`, `s03-04`, `s03-05`)

- **Ý tưởng:** dựng cây "gầy" nhất có chiều cao h rồi đếm số khóa. Nếu số khóa thật ít hơn số đó, cây không thể cao h.
- **Cách chạy:**
  - Gốc 2 con, mỗi nút trong 2 con, mỗi lá 2 khóa. Cây cao 2, 3, 4 cần ít nhất 4, 8, 16 khóa.
  - Cây giảng viên có 12 khóa, ít hơn 16, nên cao nhiều nhất 3 mức.
  - Tổng quát: thay số 2 bằng số nhánh tối thiểu, đổi bất đẳng thức về một lũy thừa, rồi lấy log.
  - Chiều ngược lại dùng cây "béo" nhất. Cây 3 mức bậc 100 chứa nhiều nhất 990 000 khóa, ít hơn 10⁶, nên cần 4 mức.
  - Với bậc 3, mỗi lá chỉ cần 1 khóa. Có cây 4 khóa mà cao 3 mức, nên định lý sai.
- **Vì sao giải được vấn đề:** chi phí tìm phụ thuộc chiều cao, nên chặn được chiều cao là chặn được chi phí.
- **Không rút ra được từ trang chiếu:**
  - Vì sao định lý cho cận 4 với 12 khóa, trong khi trang ngay trước vừa đếm được "≤ 3". Cận thô hơn ở bước nào? (`lec12-s03-04`)
  - Vì sao B+-Tree bậc 100 cần 4 mức cho một triệu khóa, trong khi chỉ mục nhiều mức ở `s03-01` chỉ cần 3. Đổi lại thêm một mức, ta được gì? (`lec12-s03-01`, `lec12-s03-04`)

#### 2.5. Tìm một khóa (`s03-03`, `s03-06`, `s03-07`)

- **Ý tưởng:** ở mỗi nút, chọn đúng một nhánh có thể chứa khóa, rồi xuống tới lá.
- **Cách chạy, ví dụ tìm Katz:**
  1. Ở gốc Mozart, Katz đứng trước Mozart nên đi trái.
  2. Ở nút Einstein, Gold, Katz đứng sau Gold nên đi nhánh thứ ba.
  3. Ở lá Gold, Katz, Kim, thấy Katz.
  4. Theo con trỏ tới khối 3.

  Nếu tới lá mà không thấy khóa thì báo không có. Nếu khóa trùng một mốc thì đi sang phải của mốc đó.
- **Vì sao đúng:** bất biến "v, nếu có, nằm dưới nút đang xét".
- **Khác phương pháp trước:** tìm nhị phân chia đôi; nút B+-Tree chia khoảng khóa tới n phần.
- **Mức kể lại:** đủ, nhưng em phải ghép ba trang nằm xa nhau: đường tìm ở `s03-03` (trang 4), quy tắc chọn con ở `s03-06` (trang 9), bất biến ở `s03-07` (trang 10).

#### 2.6. Tìm một khoảng (hình ở `s03-06`)

- **Ý tưởng:** đi xuống từ gốc một lần tới lá đầu, rồi đi ngang theo con trỏ lá kế.
- **Cách chạy, khoảng [El Said, Kim]:**
  1. Đi xuống lá chứa El Said.
  2. Bỏ Einstein vì đứng trước El Said, lấy El Said.
  3. Sang lá kế, lấy Gold, Katz, Kim.
  4. Sang lá Mozart, Singh: Mozart vượt Kim nên dừng. Kết quả có 4 khóa.
- **Vì sao đúng:** các lá được xếp và nối theo thứ tự, nên các khóa thuộc khoảng nằm liền nhau.
- **Khác phương pháp trước:** không phải đi lại từ gốc cho mỗi khóa.
- **Không rút ra được từ trang chiếu** (`lec12-s03-06`):
  - Phần chữ chỉ mô tả tìm điểm ("tới lá: trả con trỏ hoặc không có"); thuật toán tìm khoảng chỉ nằm trong hình.
  - Nếu đầu trái không có trong cây thì bắt đầu từ đâu? Câu "hoặc không có" còn gợi ý sai.
  - Hết chuỗi lá thì làm gì?
  - Cạnh từ Einstein, Gold xuống lá Gold, Katz, Kim vẫn vẽ đậm, nên em tưởng bước (c) quay lên nút cha.

#### 2.7. Chèn và tách lá (`s03-09`, `s03-10`)

- **Ý tưởng:** lá tràn thì chia đôi ngay tại mức đó, rồi chép khóa đầu của lá mới lên cha làm mốc chỉ đường.
- **Cách chạy, ví dụ chèn Adams:**
  1. Lá Brandt, Califieri, Crick nhận Adams và có 4 khóa, vượt mức tối đa 3.
  2. Lá cũ giữ Adams, Brandt. Lá mới chứa Califieri, Crick. Nối lá lại.
  3. Chép Califieri lên cha. Cha có 4 trên 4 con: đầy nhưng chưa tràn, nên dừng.
- **Vì sao giải được vấn đề:** bản ghi mới không bị đẩy ra "ngoài chỉ mục" như ở `s03-01b`. Lá mới cùng mức với các lá khác và có mốc ở cha trỏ tới.
- **Chỗ thiếu nhỏ:** hình không vẽ lá tạm 4 khóa (chỉ nói bằng lời), trong khi `s03-12` có vẽ. Hai mũi tên lá được nối lại không được làm nổi.

#### 2.8. Tách nút trong (`s03-11`, `s03-12`, `s03-10`)

- **Ý tưởng:** cha tràn thì chia các con thành hai nhóm, và mốc đứng giữa được **chuyển** lên trên, không phải chép.
- **Cách chạy, ví dụ chèn Lamport:**
  1. Lá tạm Gold, Katz, Kim, Lamport tách thành [Gold, Katz] và [Kim, Lamport]. Chép Kim lên cha.
  2. Cha tạm có 5 con, vượt 4, nên chia thành nhóm 3 con và nhóm 2 con.
  3. Nhóm trái giữ mốc Califieri, Einstein. Nhóm phải giữ mốc Kim. Gold đứng giữa nên được chuyển lên gốc; gốc thành Gold, Mozart.
  4. Gold và Kim vẫn còn ở lá.
- **Mức kể lại:** đủ. Đây là phần mạnh nhất của mạch.

#### 2.9. Tạo gốc mới (`s03-10`, `s03-13`)

- **Mức kể lại:** kể được bằng lời từ lưu đồ: nếu nút vừa tách là gốc thì tạo gốc mới có 2 con, và mọi lá cùng xuống thêm một mức.
- **Không rút ra được từ trang chiếu** (`lec12-s03-10`, `lec12-s03-13`): không có một lần tạo gốc mới cụ thể nào. Cả hai ví dụ trong mạch đều không làm cây cao thêm. Vì vậy cơ chế "cây chỉ cao lên ở gốc nên mọi lá luôn cùng mức", tức chính lời hứa ở `s03-00`, chỉ xuất hiện dưới dạng chữ.

#### 2.10. Tìm lại sau khi chèn (`s03-14`)

- **Cách chạy:**
  1. Ở gốc Gold, Mozart, Katz nằm giữa hai mốc nên đi nhánh giữa.
  2. Ở nút Kim, Katz đứng trước Kim nên đi trái.
  3. Tới lá Gold, Katz.
  4. Theo con trỏ tới khối 3.

  Vẫn đọc 4 khối, mất 16,4 ms. Với 14 khóa, cây buộc phải cao đúng 3 mức.
- **Không rút ra được từ trang chiếu** (`lec12-s03-14`): bản ghi Adams và Lamport nằm ở khối dữ liệu nào, và có cần khối tràn dữ liệu không. Câu "chỉ mục không cần khối tràn" bỏ ngỏ đúng tình huống của `s03-01b`, nơi khối **dữ liệu** đầy.

### 3. Các công thức chính

#### 3.1. Tìm nhị phân trên chỉ mục dày (`s03-01`)

$\lfloor\log_2 10^4\rfloor+1=14>3$

- 10⁴ là số khối của chỉ mục dày.
- Mỗi lần đọc khối giữa thì bỏ đi một nửa.
- Làm tròn xuống rồi cộng 1 cho số lần đọc tối đa, như đã học ở `s02-06`.
- Dãy 10 000 → 5 000 → … → 1 là số khối còn phải xét trước mỗi lần đọc.
- Kết quả 14 được so với 3 lần đọc của chỉ mục nhiều mức.

**Mức kể lại:** đủ.

#### 3.2. Bảng định nghĩa (`s03-02`)

- ⌈(n−1)/2⌉ tới n−1 khóa nghĩa là lá phải đầy ít nhất khoảng một nửa.
- ⌈n/2⌉ tới n con là giới hạn cho nút trong. Gốc là ngoại lệ.
- [K_{j−1}, K_j) nghĩa là cây con P_j chứa các khóa từ mốc trái (tính cả mốc) tới trước mốc phải.

**Chỗ thiếu nhỏ:** K₀ và K_p chưa được định nghĩa ở trang này, phải tới `s03-06` mới có.

#### 3.3. Số khóa tối thiểu theo chiều cao (`s03-04b`)

$N_{\min}=2\cdot2^{h_i-2}\cdot2=2^{h_i}$

- Thừa số 2 đầu: gốc có ít nhất 2 con.
- 2^{h_i−2}: số lá dưới mỗi con của gốc; mỗi mức nhân đôi.
- Thừa số 2 cuối: mỗi lá có ít nhất 2 khóa.
- Cho ra 4, 8, 16 khóa. Vì 12 < 16 nên cây cao nhiều nhất 3 mức.
- Dòng $N\ge2^{h_i}>2^{h_i-1}=\delta^{h_i-1}$ nới kết quả về dạng dùng được cho định lý.

**Mức kể lại:** đủ, nhưng chú thích (1)(2)(3) nằm xa công thức.

#### 3.4. Định lý cận chiều cao (`s03-04`)

$h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$

- ⌈n/2⌉ là số nhánh tối thiểu của nút trong khác gốc, nên làm cơ số.
- Logarit đổi số khóa ra số mức. Làm tròn lên vì chiều cao là số nguyên.
- $100^2\cdot 99$ là sức chứa tối đa của cây 3 mức: gốc có 100 con, có 100² lá, mỗi lá 99 khóa. Con số này nhỏ hơn 10⁶, nên cây cần đúng 4 mức.

**Chỗ thiếu:** em phải tự hiểu 100² là số lá vì không có nhãn. Vì sao cận 4 lỏng hơn kết quả đếm "≤ 3" thì **không rút ra được từ trang chiếu** (`lec12-s03-04`).

#### 3.5. Chứng minh (`s03-05`)

- 2δ^{h_i−2}: số lá tối thiểu.
- ⌈(n−1)/2⌉: số khóa tối thiểu mỗi lá.
- Điều kiện 2⌈(n−1)/2⌉ > δ cho phép gộp tích thành δ^{h_i−1}. Trường hợp h_i = 1 xét riêng.
- Với n = 3: 2⌈2/2⌉ = 2 = δ, nên mất dấu lớn hơn nghiêm ngặt và định lý không còn đúng.

**Mức kể lại:** đủ.

#### 3.6. Quy tắc chọn con (`s03-06`)

$K_{j-1}\le v<K_j$: chọn nhánh có mốc trái không vượt v và mốc phải lớn hơn v. Hai giá trị ±∞ dùng cho nhánh đầu và nhánh cuối.

**Mức kể lại:** đủ.

#### 3.7. Chi phí truy vấn điểm (`s03-07`)

$(h_i+1)(t_S+t_T)$

- h_i − 1 lần đọc cho nút trong, 1 cho lá, 1 cho khối bản ghi.
- Mỗi lần đọc gồm một lần định vị và một lần truyền, vì bộ đệm rỗng.
- Tìm Katz mất 16,4 ms.
- Với `takes`, bậc 20: ⌈log₁₀ 10⁴⌉ = 4 là cận trên; 20²·19 = 7 600 < 10⁴ nghĩa là cây 3 mức không chứa đủ. Vậy h_i = 4, mất 20,5 ms.
- Chuỗi 10 < 20,5 < 36,9: em phải tự nhớ 10 ms là ngân sách ở `s01-05` và 36,9 ms là tìm nhị phân ở `s02-06`.

**Chỗ thiếu:**

- Bậc 20 là giả thiết hay số liệu thật: **không rút ra được từ trang chiếu** (`lec12-s03-07`).
- Các nhãn bước (1, 2), (3), (4) trỏ về hình ở `s03-03`, cách đó 6 trang.

#### 3.8. Chi phí truy vấn khoảng (`s03-08`)

$h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$

- h_i: số khối đọc từ gốc tới lá đầu, kể cả lá đầu.
- Số hạng giữa: số lá giữa tối đa. Mỗi lá giữa toàn khóa khớp và có ít nhất ⌈(n−1)/2⌉ khóa.
- Số 1 cuối: lá cuối, nơi phát hiện khóa vượt đầu phải.
- Ví dụ: đọc thực tế 5 khối, cận là 6; m = 1 + 3 + 0.
- Chi phí lấy bản ghi T₍₄₎ ≤ 4 · 4,1: mỗi bản ghi khớp một lần định vị.

**Không rút ra được từ trang chiếu** (`lec12-s03-08`):

- El Said và Gold ở khối 2, Kim ở khối 4 là lấy từ đâu. `s03-03` chỉ cho biết Katz ở khối 3, và trang không có bảng tên–mã.
- Hai bản ghi cùng nằm ở khối 2 thì có phải đọc khối đó hai lần không.
- Trong ví dụ, b trong công thức $t_S+b\,t_T$ bằng bao nhiêu.
- Kết quả 36,9 ms trùng đúng với tìm nhị phân một khóa là ngẫu nhiên hay có chủ ý.

#### 3.9. Cách chia khi tách (`s03-09`, `s03-10`, `s03-13`)

- Tách lá: lá cũ giữ ⌈n/2⌉ khóa, lá mới ⌈(n−1)/2⌉ khóa; với n = 4 là 2 và 2.
- Tách nút trong: ⌈(n+1)/2⌉ con và ⌈n/2⌉ con; với n = 4 là 3 và 2.
- Khóa thứ ⌈(n+1)/2⌉ = 3, tức Gold, được chuyển lên cha.
- [K_{j−1}, K') và [K', K_j): mốc mới chia khoảng cũ thành hai khoảng liền nhau.

**Chỗ thiếu:** bảng `s03-13` không ghi đơn vị (khóa hay con). Muốn kiểm tra cột "Giữ: độ đầy", em phải tự đối chiếu với bảng ở `s03-02`, cách đó 11 trang.

#### 3.10. Đếm mốc khi tách cha (`s03-12`)

$(3-1)+1+(2-1)=4$

Nhóm trái 3 con cần 2 mốc, Gold đứng giữa ngăn hai nhóm, nhóm phải 2 con cần 1 mốc. Tổng đúng bằng 4 khóa của cha tạm.

**Mức kể lại:** đủ, nhờ nhãn "3 con, 2 mốc" ở `s03-03`.

#### 3.11. Chiều cao sau hai lần chèn (`s03-14`)

$N_{\max}(2)=12<14<16=N_{\min}(4)$

- Cây 2 mức đầy nhất chỉ chứa 12 khóa, nên 14 khóa cần ít nhất 3 mức.
- Cây 4 mức gầy nhất cần 16 khóa, nên 14 khóa không thể cao 4 mức. Vậy h_i = 3.

**Mức kể lại:** đủ. Tuy nhiên ký hiệu N_max chưa được đặt tên ở `s03-04` và `s03-07`, dù hai trang đó đã dùng cùng ý tưởng.

### 4. Tổng hợp những chỗ "không rút ra được từ trang chiếu"

| # | Trang | Nội dung |
|---|---|---|
| 1 | `s03-00`, `s03-01`, `s03-01b` | Câu mở đầu nói khối **chỉ mục** đầy và đường tìm dài ra; hình cho thấy khối **dữ liệu** đầy và tìm hụt |
| 2 | `s03-14` | Không khép lại ca Verdi; không rõ bản ghi Adams, Lamport nằm ở đâu |
| 3 | `s03-01`, `s03-04` | Vì sao chỉ mục tĩnh cần 3 mức còn B+-Tree cần 4; đổi lại được gì |
| 4 | `s03-04` | Cận 4 so với kết quả đếm "≤ 3" |
| 5 | `s03-06` | Thuật toán tìm khoảng bằng chữ; đầu trái không có trong cây; hết chuỗi lá |
| 6 | `s03-07` | Nguồn gốc của bậc 20 |
| 7 | `s03-08` | Địa chỉ của các bản ghi; khối dùng chung; giá trị b |
| 8 | `s03-10`, `s03-13` | Một lần tạo gốc mới cụ thể |

---

## II. Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Sửa lời hứa mở đầu | `s03-00` | Một phần | Đã bỏ lời hứa "tìm khoảng bằng vài lần đọc". Câu mới nói rõ vấn đề và lời giải, nhưng lại **mâu thuẫn với `s03-01b`**: câu nói khối chỉ mục đầy, hình cho thấy khối dữ liệu đầy |
| Định nghĩa chỉ mục dày | `s03-01` | Một phần, tốt | Nhãn "một mục mỗi khóa" và "chưa tính dữ liệu" đủ để hiểu. Chữ "Tối đa:" vẫn trơ trọi |
| Cho tràn lan lên mức trên | `s03-01b` | **Chưa làm** | Vẫn là khoảng trống lớn nhất về ý đồ của mạch |
| Đếm cây trước định lý (`04b` → `04` → `05`) | `s03-04b` | **Đã làm, tốt** | Trang đếm nay đứng ngay sau định nghĩa và có thêm điều kiện h_i ≥ 2. Chưa có câu hỏi mở đầu và chưa có dòng giải thích vì sao cần quan tâm h_i |
| Hai hướng đếm (tối thiểu và tối đa) | `s03-04`, `s03-14` | Một phần | Trang cuối đã kẹp 12 < 14 < 16, rất tốt. Ở `s03-04` hướng "đầy nhất" vẫn chưa có tên và chưa đặt cạnh hướng "vơi nhất" |
| So sánh 3 mức và 4 mức | `s03-04` | Chưa làm | |
| Đặt cây n = 3 cạnh cây n = 4 | `s03-05` | Chưa làm | |
| Tách tìm điểm khỏi tìm khoảng; đổi sang khoảng [Eklund, Lamport]; làm mờ cạnh | `s03-06` | **Chưa làm** | Trang giữ nguyên |
| Giải thích chiều cao của `takes` | `s03-07` | **Đã làm, tốt** | Chọn phương án "luyện tập" (n = 20), sinh viên tự suy ra được h_i = 4. Cũng khớp với `s04-00` và `s06-03` |
| Trả lời câu hỏi 10 ms | `s03-07` | Một phần | Có chuỗi 10 < 20,5 < 36,9 nhưng không có nhãn, thiếu 44 ms và không có câu kết |
| Đưa bất biến lên cạnh đường tìm | `s03-07` | Chưa làm | |
| Phân biệt 4, 5, 6, 3; khối dùng chung; hai cách bố trí tệp | `s03-08` | **Chưa làm** | Trang giữ nguyên |
| Vẽ lá tạm 4 khóa khi chèn Adams | `s03-09` | Một phần | Có ô Adams nét đứt đi vào lá, nhưng không có lá tạm như `s03-12` |
| Phân biệt "đầy" và "tràn" | `s03-09`, `s03-11`, `s03-12` | **Đã làm, tốt** | Có các nhãn "4/4 con, đầy, dừng", "4/4 con", "5 con > 4: tràn" |
| Làm nổi việc nối lại lá | `s03-09`, `s03-10` | Chưa làm | |
| Sửa mũi tên "rời nút trong"; nhãn "vẫn ở lá" | `s03-12` | **Đã làm, tốt** | Mũi tên nay đi từ ô Gold được khoanh. Lá tạm có khung riêng |
| Đặt tên dưới các số hạng | `s03-12`, `s03-04b`, `s03-08` | Chưa làm | Vẫn dùng số (1)(2)(3) và T₍₄₎ |
| Ví dụ tạo gốc mới | `s03-10`, `s03-13` | Chưa làm | |
| Bảng tính đúng: đơn vị, thứ tự, liên kết lá, sự kết thúc | `s03-13` | Chưa làm | |
| Kẹp 12 < 14 < 16 | `s03-14` | **Đã làm, rất tốt** | Đây là phép tính có giá trị nhất của vòng sửa này |
| Phạm vi của câu "không cần khối tràn" | `s03-14` | Một phần | Chỉ còn vẽ khối 3, tránh được chuyện thiếu khối. Câu kết vẫn bỏ ngỏ phần dữ liệu |
| Đặt đường tìm Katz trước và sau cạnh nhau; tìm lại khoảng | `s03-14` | Chưa làm | |
| Thêm câu hỏi dự đoán | nhiều trang | Chưa làm | Ngoài `s03-11` |

**Nhận định chung.** Vòng này sửa tốt các điểm "cục bộ": thứ tự trang về chiều cao, chiều cao của `takes`, hình Lamport và phép kẹp ở trang cuối. Cả ba ưu tiên lớn nhất của lần trước vẫn còn nguyên: phần mở đầu, thuật toán tìm khoảng và trang chi phí khoảng. Riêng phần mở đầu còn xấu đi một chút, vì câu mới ở `s03-00` nói khác điều hình ở `s03-01b` cho thấy.

---

## III. Những điểm cần sửa trước hết

### Ưu tiên 1. Cho phần mở đầu chứng kiến đúng điều câu dẫn hứa (`s03-00`, `s03-01`, `s03-01b`, `s03-14`)

Lần trước đề xuất tách **khối dữ liệu**. Tôi đề nghị một phương án khác, khớp hơn với câu mở đầu "khối chỉ mục đầy, phải thêm khối tràn": làm việc trên **mức chỉ mục dày**, đúng mức "một mục mỗi khóa" ở `s03-01`. Mức này chính là tầng lá của B+-Tree, nên tách một khối của nó là xem trước phép tách lá.

**Hình đề xuất cho `s03-01b`**, đặt tên "Chỉ mục nhiều mức khi chèn". Đây là bản thu nhỏ của hình một triệu bản ghi, dùng 12 mã của bảng giảng viên:

- **Hàng trên:** một khối chỉ mục thưa, sức chứa 4 mục: 10101 | 22222 | 45565 | 76766. Khối này đầy.
- **Hàng dưới:** 4 khối chỉ mục dày, mỗi khối 3 mục, mỗi mục trỏ tới một bản ghi: [10101, 12121, 15151], [22222, 32343, 33456], [45565, 58583, 76543], [76766, 83821, 98345].
- **Lượt 1, cách tĩnh:**
  - Chèn 32222. Khối dày 2 đầy, nên nối thêm một **khối tràn chỉ mục** [32222] bằng mũi tên đi ra từ khối 2.
  - Đánh số đường tìm 32222: khối trên → khối dày 2 → khối tràn → bản ghi. Ghi "3 khối chỉ mục thay vì 2".
  - Chèn thêm ba mã khác thuộc khoảng [22222, 45565). Chuỗi tràn dài thêm một khối; ghi "+2".
  - Câu kết của lượt: "Chỉ mục tĩnh: đường tìm dài theo số lần chèn."
- **Lượt 2, cách tách:**
  - Thay vì nối tràn, tách khối dày 2 thành [22222, 32222] và [32343, 33456].
  - Chép mốc 32343 lên khối trên. Khối trên có 5 mục trên 4 chỗ; ô thứ năm thò ra khỏi khung, viền cam.
  - Câu hỏi: "Tách tiếp khối trên thì cần thêm gì ở phía trên? Đường tìm của **mọi** khóa dài thêm bao nhiêu?"
- **Nhãn phụ:** "Bản ghi Verdi đặt ở khối dữ liệu nào cũng được: mục dày trỏ thẳng tới nó."

Phương án này giải quyết ba việc:

1. Câu mở đầu ở `s03-00` và câu hỏi ở `s03-01` trở nên đúng với điều sinh viên nhìn thấy.
2. Trang không còn lặp lại hình `s02-07`.
3. Sinh viên thấy trước hai thao tác "chép mốc lên cha" và "cha tràn", nên `s03-09` và `s03-12` thành sự tiếp nối chứ không phải điều mới.

Chuỗi tràn ngày càng dài cũng là cùng một câu chuyện với băm tĩnh ở mạch 4 (`s04-02`: "thùng cố định thì chuỗi tràn dài theo bảng"). Hai mạch sẽ soi chiếu lẫn nhau.

**Khép vòng ở `s03-14`:** thêm một dòng "Chèn 32222 vào B+-Tree theo mã: lá [22222, 32343, 33456] tách, mốc 32343 lên cha; không có khối tràn, tìm 32222 vẫn đọc h_i + 1 khối." Sửa câu kết thành: "chỉ mục không cần **khối tràn chỉ mục**; bản ghi đặt ở đâu thì lá vẫn trỏ thẳng tới nó."

### Ưu tiên 2. Thuật toán tìm khoảng phải đọc được từ chữ (`s03-06`)

Phần này giữ nguyên đề xuất lần trước. Đây vẫn là thuật toán duy nhất sinh viên phải tự rút ra từ một hình không có lời.

- **Viết bốn bước bên trái:**
  1. Tìm lá có thể chứa đầu trái.
  2. Bỏ các khóa nhỏ hơn đầu trái.
  3. Lấy các khóa chưa vượt đầu phải; hết lá thì theo con trỏ sang lá kế.
  4. Dừng khi gặp khóa vượt đầu phải hoặc hết chuỗi lá.
- **Sửa câu tìm điểm** thành "Tìm điểm: tới lá, có v thì trả con trỏ, không có thì báo không có". Để riêng câu này, không đứng ngay trên hình tìm khoảng.
- **Đổi khoảng thành [Eklund, Lamport].** Kết quả và mọi số liệu ở `s03-08` giữ nguyên, nhưng sinh viên học được ca đầu trái không có trong cây, và có lý do để đọc lá Mozart, Singh.
- **Làm mờ cạnh** từ Einstein, Gold xuống lá Gold, Katz, Kim. Thêm câu dưới hình: "Đi xuống một lần, sau đó chỉ đi ngang."

### Ưu tiên 3. Trang chi phí khoảng (`s03-08`)

Ngoài các đề xuất lần trước vẫn còn hiệu lực (bốn con số 4 khóa khớp / 5 khối đọc / cận 6 khối / 3 khối dữ liệu; chuỗi 41 → 36,9 → 32,8 ms), tôi bổ sung:

- **Ghi mã cạnh tên** để địa chỉ rút ra được từ trang: El Said 32343 → khối 2; Gold 33456 → khối 2; Katz 45565 → khối 3; Kim 98345 → khối 4. Thêm nhãn "tệp xếp theo mã, cây theo tên: không phân cụm". Sinh viên đã thuộc bốn khối dữ liệu từ mạch 2, nên chỉ cần mã là tự định vị được.
- **Một hình nhỏ:** ba lá đã đọc ở trên, ba khối dữ liệu ở dưới, hai con trỏ cùng đi vào khối 2. Câu hỏi: "Có 4 bản ghi, 3 khối khác nhau; có cần đọc khối 2 hai lần không?"
- **Đổi T₍₄₎ thành T_dữ liệu.** Thay các số (1)(2)(3) dưới ngoặc bằng tên ngắn: "tới lá đầu", "lá giữa", "lá cuối".
- **Một dòng so sánh:** 36,9 ms bằng đúng thời gian tìm nhị phân **một** khóa, và gần mức quét 44 ms. Đây là cầu nối sang kết luận "từ m = 7, quét nhanh hơn" ở `s06-03`.

### Ưu tiên 4. Mạch dẫn dắt về chiều cao (`s03-04b`, `s03-04`, `s03-07`)

- **Lý do để quan tâm chiều cao.** Hiện ba trang về chiều cao đứng trước thuật toán tìm và chi phí, nên sinh viên chưa biết vì sao h_i quan trọng. Cách rẻ nhất: thêm một dòng đầu `s03-04b`: "Tìm Katz đọc h_i + 1 khối (`s03-03`). Với N khóa, h_i lớn tới đâu? Với 12 khóa, cây bậc 4 có thể cao 4 mức không?" Cách triệt để hơn là chuyển phần tìm điểm của `s03-06` và trang `s03-07` lên ngay sau `s03-02`.
- **Biến phép kẹp thành công cụ chung ở `s03-04`.** Đặt tên $N_{\max}(h)=n^{h-1}(n-1)$ ("cây đầy nhất") cạnh $N_{\min}(h)$ ("cây vơi nhất") ở `s03-04b`, rồi dùng cùng ký hiệu ở `s03-07` và `s03-14`. Ví dụ bậc 100 có thể kẹp hai phía: $N_{\max}(3)=990\,000<10^6<12\,500\,000=N_{\min}(5)$, nên h_i = 4. Cây `takes`: $N_{\max}(3)=7\,600<10^4<20\,000=N_{\min}(5)$, nên h_i = 4. Như vậy ba trang dùng cùng một công cụ.
- **Một dòng về cận lỏng ở `s03-04`:** "Đếm trực tiếp cho h_i ≤ 3; định lý cho 4 vì đã nới 2^{h_i} thành 2^{h_i−1} để áp dụng được cho mọi n."
- **Một khung so sánh 3 mức và 4 mức:**
  - Chỉ mục tĩnh xếp đầy: 100 · 100 · 100 = 10⁶, cần 3 mức.
  - B+-Tree 3 mức đầy nhất: 100 · 100 · 99 < 10⁶, nên cần 4 mức.
  - Câu kết: "Đổi một mức (và chỗ trống trong nút) lấy việc không bao giờ cần chuỗi tràn." Câu này khép lại Ưu tiên 1.
- **Ở `s03-07`:**
  - Thêm một dải 4 ô (gốc, nút trong, lá, khối 3) có ngoặc ghi "h_i − 1 / 1 / 1", thay cho việc trỏ về hình cách 6 trang. Đưa bất biến lên cạnh dải này.
  - Ghi "giả sử bậc 20".
  - Gắn nhãn chuỗi so sánh: 10 (ngân sách) < 20,5 (B+-Tree) < 36,9 (nhị phân) < 44 (quét). Kết bằng câu hỏi: "Còn 2 lần đọc thừa: bỏ bằng cách nào?" Câu hỏi này dẫn sang việc giữ các mức trên trong bộ nhớ ở `s06-03b`.

### Ưu tiên 5. Hoàn thiện chuỗi trang về phép chèn (`s03-09` tới `s03-13`)

- **`s03-09` theo cùng khuôn ba khung của `s03-12`:** (1) lá tạm [Adams, Brandt, Califieri, Crick] trong khung 3 ô, ô thứ tư thò ra; (2) tách 2 | 2; (3) chép Califieri lên cha. Làm nổi hai mũi tên lá mới bằng màu, làm mờ mũi tên cũ.
- **Nhãn "nối lá" ở khung (3) của `s03-12`** đang đặt cạnh con trỏ từ nút Kim xuống lá Kim, Lamport, nên dễ nhầm con trỏ cây con với liên kết lá. Dời nhãn xuống mũi tên ngang giữa hai lá.
- **Thống nhất ký hiệu "mới".** Hiện `s03-09` dùng viền đậm cho lá mới, `s03-12` dùng nét đứt cho nút Kim mới, còn ở `s03-01b` nét đứt lại là ô trống. Chọn một quy ước, ví dụ viền cam là mới, nét đứt là tạm hoặc trống, và giữ quy ước đó cho cả mạch.
- **Một ví dụ tạo gốc mới cạnh nhánh "có" của lưu đồ ở `s03-10`,** dùng tên quen thuộc:
  - Gốc đồng thời là lá: [Brandt, Crick, Katz].
  - Chèn Gold, lá tạm thành [Brandt, Crick, Gold, Katz].
  - Tách thành [Brandt, Crick] và [Gold, Katz]; gốc mới [Gold].
  - Ngoặc bên phải ghi "cao 1 → 2: mọi lá cùng xuống một mức".

  Cũng thêm ô "dừng" sau "tạo gốc mới" trong lưu đồ.
- **Bảng `s03-13`:**
  - Ghi đơn vị: "4 **khóa** → 2 + 2" và "5 **con** → 3 + 2".
  - Thêm cột "So với tối thiểu ở `s03-02`" với dấu ✓: ⌈(n−1)/2⌉ ≥ ⌈(n−1)/2⌉ và ⌈n/2⌉ ≥ ⌈n/2⌉.
  - Thêm "khóa vẫn tăng, lá mới đúng chỗ trong chuỗi" vào cột "Giữ".
  - Thêm một câu về sự kết thúc: "mỗi lần lan lên đi lên một mức, nên dừng muộn nhất ở gốc."
- **Đặt tên dưới các số hạng ở `s03-12`:** (3−1) là "mốc nhóm trái", 1 là "Gold", (2−1) là "mốc nhóm phải".

---

## IV. Góp ý nhỏ theo trang

- **`s03-01`:** đổi "Tối đa:" thành "Tìm nhị phân trên chỉ mục dày, tối đa:".
- **`s03-03`:** ghi nhãn "con trỏ lá kế (dùng khi tìm khoảng)" cho các mũi tên ngang. Thêm một câu hỏi nhanh: "Tìm Gold đi nhánh nào?", đáp án nằm ngay ở khoảng [Gold, Mozart) trong khung phóng.
- **`s03-02`:** thêm "khóa trong lá xếp tăng; lá nối theo thứ tự" và định nghĩa K₀ = −∞, K_p = +∞ ngay tại trang này.
- **`s03-04b`:** đặt tên trực tiếp dưới ngoặc ("con của gốc", "lá dưới một con", "khóa mỗi lá") thay vì phải tra chú thích ở dưới.
- **`s03-05`:** hình phản ví dụ vẽ bằng mũi tên TeX còn nhỏ. Nên đặt cạnh nó một cây n = 4 cùng hình dạng, với lá 2 ô (ít nhất 8 khóa), chỉ làm nổi số ô trong mỗi lá.
- **`s03-14`:** nhắc lại điều kiện n ≥ 4, N ≥ 2 và bộ đệm rỗng ở câu kết. Thêm một dải nhỏ so sánh đường tìm Katz trước (Mozart → Einstein, Gold → Gold, Katz, Kim) và sau (Gold, Mozart → Kim → Gold, Katz).

---

## V. Chấm điểm

Điểm tăng ở mạch dẫn dắt (trang đếm cây đã lên trước định lý) và ở cân bằng trực giác–chứng minh (phép kẹp 12 < 14 < 16, chiều cao `takes` được suy ra). Ba tiêu chí có điều kiện vẫn dưới 9, vì mục Kể lại như sinh viên còn 8 chỗ không rút ra được từ trang chiếu. Trong đó ý 1 (ý đồ của mạch) và ý 3 (trang chi phí khoảng `s03-08`) còn hổng. Điểm "Ý đồ của mạch" không tăng: câu mở đầu mới rõ hơn nhưng hình minh họa không chứng minh được nó.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,4 |
| Hiểu trực quan thuật toán | 8,8 |
| Mạch dẫn dắt | 8,6 |
| Trực quan hóa | 8,9 |
| Liên kết ví dụ–toán | 8,9 |
| Cân bằng trực giác–chứng minh | 9,4 |
| Từ lý thuyết đến thuật toán | 9,3 |
