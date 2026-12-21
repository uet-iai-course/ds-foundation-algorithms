# Nhận xét của Claude CLI (thay Codex): mạch 3 "Chỉ mục có thứ tự và B+-Tree", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `0df0fbf`; 17 trang (lec12-s03-00, lec12-s03-01, lec12-s03-01b, lec12-s03-03, lec12-s03-02, lec12-s03-04b, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11, lec12-s03-12, lec12-s03-13, lec12-s03-14).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-21-gd2-vong4.md`.
- Điểm: Ý đồ của mạch 8,7; Hiểu trực quan thuật toán 8,8; Mạch dẫn dắt 8,8; Trực quan hóa 9,0; Liên kết ví dụ–toán 8,9; Cân bằng trực giác–chứng minh 9,5; Từ lý thuyết đến thuật toán 9,3. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Tôi đã đọc 17 ảnh trong `trang/` theo thứ tự trình chiếu. Sau đó tôi đối chiếu với `mach.md`, `cac-mach-khac.md` và `nhan-xet-truoc.md`. `mach.md` không có dấu ⟨bấm k⟩, nên tôi nhận xét trạng thái cuối của mỗi trang.

**Những thay đổi thấy trên mặt trang so với bản được nhận xét lần trước:**

- **`lec12-s03-14`:** thêm nhãn "N = 15 < 16" dưới nhãn "+ Verdi: 3 khóa". Nhãn này nằm dưới vạch nét đứt, tức ở phía "dữ liệu".
- **`lec12-s03-06`:** nhãn (a) "lá chứa El Said" đã dời xuống ngay trên lá [Einstein, El Said]. Lần trước nhãn này nằm gần gốc.
- **`lec12-s03-03`:** cạnh con trỏ bản ghi của Katz nay có nhãn "trỏ thẳng bản ghi", thêm "một nút, một khối". Vế "trỏ thẳng bản ghi" là vế mà nhận xét trước ghi là còn thiếu.
- Các trang còn lại, kể cả `s03-04`, `s03-07`, `s03-08`, `s03-10` và `s03-13`, tôi không thấy khác so với mô tả trong nhận xét trước.

Đây là vòng thứ ba liên tiếp chỉ sửa ở mức nhãn. Những lỗ hổng lớn còn lại (Verdi, tìm khoảng, mốc 10 ms, tạo gốc mới) không vá được bằng nhãn: chúng cần thêm một thành phần hình hoặc một dòng lập luận. Vì vậy ở mục III, mỗi ưu tiên có kèm một **bản tối thiểu**, đủ để khép lỗ hổng với ít công sửa nhất.

---

## I. Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 2, em thấy tìm nhị phân trên `takes` mất 36,9 ms, vượt ngân sách 10 ms (tức tối đa 2 khối rời, theo `s01-05`). Em cũng thấy bản ghi chèn vào khối tràn thì bị tìm sót. Phần này đi tìm một chỉ mục **đọc ít khối** mà vẫn **tự cập nhật khi chèn**. Mạch đi theo các chặng sau:

1. Chỉ mục nhiều mức: 3 lần đọc thay cho 14 (`s03-01`).
2. Chỉ mục thưa tĩnh không đổi khi chèn, nên tìm 32222 bị sót (`s03-01b`).
3. B+-Tree: cấu trúc, cận chiều cao, tìm điểm và tìm khoảng, chi phí, chèn bằng tách nút.
4. Kết: sau hai lần chèn, lá vẫn ở mức 3, tìm Katz vẫn đọc 4 khối (`s03-14`).

**Không rút ra được từ trang chiếu:**

- **B+-Tree chữa ca 32222/Verdi thế nào** (`lec12-s03-01b`, `lec12-s03-14`).
  - Bài toán được đặt bằng **mã**, còn lời giải là cây theo **tên**.
  - Trang cuối chỉ ghi "+ Verdi: 3 khóa" và "N = 15 < 16". Không có ô Verdi trong lá, không có con trỏ tới khối tràn, không có đường tìm.
  - Câu kết "chỉ mục không cần khối tràn" làm em lẫn: bản ghi Verdi vẫn nằm ở khối tràn của tệp dữ liệu. Em không biết vì sao lần này nó không bị sót.
  - Mảnh then chốt đã có rải rác: lá có "một mục mỗi khóa" và con trỏ "trỏ thẳng bản ghi" (`s03-03`). Nhưng không trang nào nối hai mảnh này với 32222.
- **Vế "đường tìm vẫn ngắn"** (`lec12-s03-01b`). Nếu cứ thêm mục (32222, khối tràn) vào chỉ mục tĩnh thì phải trả giá gì? Trang không nói.
- **B+-Tree có đạt 10 ms không** (`lec12-s03-07`). Chuỗi "10 < 20,5 < 36,9 < 44" không có nhãn và không có câu kết. Em đoán được rằng B+-Tree với bộ đệm rỗng vẫn vượt ngân sách. Nhưng trang không nói điều đó có nghĩa gì, cũng không nói sẽ chữa ở đâu (mạch 6, `s06-03b`).
- **Vì sao chấp nhận 4 mức** (`lec12-s03-01`, `lec12-s03-04`). Chỉ mục tĩnh cần 3 mức cho 10⁶ khóa, còn B+-Tree bậc 100 cần 4. Trang không nói đổi thêm một mức thì được gì.

### 2. Các phương pháp và thuật toán

#### 2.1. Chỉ mục nhiều mức (`s03-01`)

- **Ý tưởng:** lập chỉ mục thưa cho chính chỉ mục, để mỗi mức chỉ đọc một khối.
- **Cách chạy:**
  - Đáy là chỉ mục dày, một mục mỗi khóa, gồm 10 000 khối. Trên đó là 100 khối, rồi 1 khối.
  - Ở mỗi khối, em chọn mốc lớn nhất không vượt khóa cần tìm rồi đi xuống. Khung phóng minh họa: tìm 58583 thì chọn mốc 45565, đọc khối 3.
  - Cả đường đọc 3 khối chỉ mục. Nhãn "chưa tính dữ liệu" cho em biết cả 3 và 14 đều chưa gồm khối dữ liệu.
- **Vì sao giải được:** mỗi lần đọc chọn 1 trong 100 nhánh, chứ không phải 1 trong 2.
- **Khác phương pháp trước:** tìm nhị phân trên chỉ mục dày cần 14 lần đọc.
- **Mức kể lại:** đủ.

#### 2.2. Chỉ mục thưa khi chèn (`s03-01b`)

- **Cách chạy:** 32222 thuộc khoảng của mốc 22222, nên phải vào khối 2. Khối 2 đầy, nên bản ghi vào khối tràn ở cuối tệp, và chỉ mục giữ nguyên. Khi tìm lại, mục (22222, 2) dẫn tới khối 2, và em không thấy 32222.
- **Mức kể lại:** đủ. Hình đánh số ① ② rõ, nhãn "ngoài chỉ mục" đúng chỗ.
- **Còn thiếu:** vì sao không sửa chỉ mục cho xong. **Không rút ra được từ trang chiếu** (`lec12-s03-01b`).

#### 2.3. Cấu trúc B+-Tree (`s03-03`, `s03-02`)

- **Ý tưởng:** một chỉ mục nhiều mức có các đặc điểm sau:
  - mỗi nút chừa chỗ trống nhưng đầy ít nhất khoảng một nửa;
  - mọi lá cùng mức;
  - lá chứa một mục mỗi khóa, trỏ thẳng tới bản ghi;
  - các lá nối thành chuỗi.
- **Cách đọc cây:**
  - Gốc Mozart chia các tên làm hai phần.
  - Khung phóng của nút Einstein | Gold cho ba khoảng: < Einstein; [Einstein, Gold); [Gold, Mozart).
  - Ô trống nét đứt trong lá cho em thấy chỗ dành cho khóa sẽ chèn.
- **Với n = 4:** lá có 2 tới 3 khóa; nút trong có 2 tới 4 con; gốc ít nhất 2 con.
- **Khác phương pháp trước:** chỉ mục tĩnh xếp kín, không có chỗ trống, không có luật độ đầy.
- **Mức kể lại:** đủ.
- **Còn thiếu:**
  - Định nghĩa không nói khóa trong lá xếp tăng.
  - K₀ = −∞ và K_p = +∞ phải đợi tới `s03-06`.
  - Nhãn "lá kế" chưa nói dùng để làm gì.

#### 2.4. Đếm cây ít khóa nhất để chặn chiều cao (`s03-04b`, `s03-04`, `s03-05`)

- **Ý tưởng:** dựng cây "gầy" nhất cao h rồi đếm số khóa của nó. Nếu bảng có ít khóa hơn thế, cây không thể cao h.
- **Cách chạy:**
  - Dòng đầu `s03-04b` ("tìm một khóa đọc h_i + 1 khối") cho em biết vì sao phải quan tâm tới chiều cao.
  - Cây gầy nhất có gốc 2 con, mỗi nút trong 2 con, mỗi lá 2 khóa. Cây cao 2, 3, 4 cần ít nhất 4, 8, 16 khóa, và mỗi lần thêm một mức thì số đó gấp đôi.
  - 12 < 16, nên cây giảng viên cao không quá 3.
  - Tổng quát hóa: thay 2 bằng ⌈n/2⌉ rồi lấy log.
  - Hai bất đẳng thức đặt cạnh nhau ở `s03-04` giải thích vì sao định lý cho 4 trong khi đếm trực tiếp cho 3: định lý dùng bất đẳng thức đã nới.
  - Chiều ngược lại dùng cây "béo" nhất: cây 3 mức bậc 100 chứa nhiều nhất 990 000 khóa, ít hơn 10⁶, nên cần 4 mức.
  - Với n = 3, mỗi lá chỉ cần 1 khóa, nên cận sai. Phản ví dụ 4 khóa cao 3 mức minh họa điều đó.
- **Mức kể lại:** đủ.
- **Chỗ gợn:** hai vế "h_i ≤ 3" và "h_i ≤ 4" chưa có nhãn "đếm chặt" và "định lý". Em phải tự nối chúng với dòng cuối của `s03-04b`.

#### 2.5. Tìm một khóa (`s03-03`, `s03-06`, `s03-07`)

- **Ý tưởng:** ở mỗi nút, đi vào nhánh duy nhất có thể chứa khóa.
- **Cách chạy, ví dụ Katz:**
  1. Katz < Mozart, nên đi trái.
  2. Katz ≥ Gold, nên đi nhánh 3.
  3. Thấy Katz ở lá.
  4. Theo con trỏ tới khối 3.
- **Vì sao đúng:** nhờ bất biến "v, nếu có, nằm dưới nút đang xét". Nhưng dòng bất biến nằm ở trang chi phí `s03-07`, không nằm cạnh quy tắc chọn con.
- **Khác phương pháp trước:** tìm nhị phân chia đôi, còn mỗi nút chia khoảng khóa tới n phần.
- **Mức kể lại:** đủ.

#### 2.6. Tìm một khoảng (hình `s03-06`)

- **Ý tưởng:** đi xuống một lần tới lá đầu, rồi chỉ đi ngang theo con trỏ lá kế.
- **Cách chạy, khoảng [El Said, Kim]:**
  1. Xuống lá chứa El Said, bỏ Einstein, lấy El Said.
  2. Sang lá giữa, lấy Gold, Katz, Kim.
  3. Sang lá Mozart, Singh: Mozart vượt Kim, nên dừng.

  Nhãn (a) nay đặt đúng cạnh lá.
- **Không rút ra được từ trang chiếu** (`lec12-s03-06`):
  - Phần chữ chỉ mô tả tìm điểm. Thuật toán tìm khoảng chỉ nằm trong hình và không có Đầu vào/Đầu ra. Đây là thuật toán duy nhất của mạch không có lời.
  - Câu "trả con trỏ hoặc không có" gợi ý rằng nếu đầu trái không có trong cây thì phải dừng.
  - Trang không nói hết chuỗi lá thì làm gì.
  - Nhãn (b) "lấy tới Kim" nằm dưới lá đầu, còn (c) "hết lá, sang kế" nằm dưới lá giữa. Thứ tự đọc a → b → c không khớp thứ tự đi trên lá. "Lấy tới Kim" thực ra là quy tắc áp cho mọi lá.
  - Cạnh Einstein | Gold → lá Gold, Katz, Kim vẫn vẽ đen, không làm mờ như các cạnh không đi. Em dễ hiểu nhầm rằng thuật toán quay lên cha rồi đi xuống lá giữa.

#### 2.7. Chèn có tách lá (`s03-09`, `s03-10`)

- **Ý tưởng:** lá tràn thì chia đôi ngay ở mức lá, rồi **chép** khóa đầu của lá mới lên cha làm mốc.
- **Cách chạy, ví dụ Adams:**
  1. Lá [Brandt, Califieri, Crick] nhận Adams thành 4 khóa, vượt 3.
  2. Tách thành [Adams, Brandt] và [Califieri, Crick].
  3. Chép Califieri lên cha. Cha có 4/4 con, đầy nhưng không tràn, nên dừng.
- **Mức kể lại:** đủ.
- **Chỗ gợn trên hình:**
  - Ở khung "trước", ô Adams nét đứt nằm sát bên trái nút cha [Einstein | Gold]. Ô này trông như một ô khóa của cha.
  - Lá tạm 4 khóa chỉ có trong chữ, không có trong hình.

#### 2.8. Tách nút trong (`s03-11`, `s03-12`)

- **Ý tưởng:** cha tràn thì chia con thành hai nhóm. Mốc đứng giữa được **chuyển** lên, không phải chép.
- **Cách chạy, ví dụ Lamport:**
  1. Lá tạm [Gold, Katz, Kim, Lamport] tách thành [Gold, Katz] và [Kim, Lamport]; chép Kim lên.
  2. Cha tạm có 5 con, nhiều hơn 4, nên tràn. Chia 3 | 2.
  3. Gold rời nút trong, lên gốc. Gốc thành [Gold | Mozart].
- **Mức kể lại:** đủ. Đây vẫn là phần mạnh nhất của mạch: câu hỏi trắc nghiệm ở `s03-11` buộc em dự đoán, và ba khung ở `s03-12` trả lời từng bước.

#### 2.9. Tạo gốc mới (`s03-10`, `s03-13`)

- **Mức kể lại:** theo lưu đồ, nếu nút vừa tách là gốc thì tạo gốc mới 2 con rồi dừng, và mọi lá xuống thêm 1 mức.
- **Không rút ra được từ trang chiếu** (`lec12-s03-10`): mạch không có lần tạo gốc mới cụ thể nào. Ý "cây chỉ cao lên ở gốc, nên lá luôn cùng mức" là lý do của "cùng mức" trong bảng `s03-13`, nhưng vẫn chỉ là chữ.

#### 2.10. Tìm lại sau khi chèn (`s03-14`)

- **Cách chạy:**
  1. Ở gốc [Gold | Mozart], đi nhánh giữa.
  2. Ở nút Kim, đi trái.
  3. Tới lá [Gold, Katz].
  4. Theo con trỏ tới khối 3.

  Cả đường đọc 4 khối, mất 16,4 ms. Phép kẹp 12 < 14 < 16 cho thấy cây cao đúng 3.
- **Nhãn mới "N = 15 < 16":** em hiểu là "thêm Verdi thì vẫn chưa tới 16, nên vẫn 3 mức".
- **Không rút ra được từ trang chiếu** (`lec12-s03-14`):
  - Cột trái tính với N = 14, còn hình ghi N = 15. Vậy Verdi đã ở trong cây chưa?
  - Nhãn N nằm dưới vạch "dữ liệu", như thể nó đếm bản ghi chứ không đếm khóa ở lá.
  - Con trỏ của Verdi trỏ đi đâu?
  - Ca này trả lời câu "tìm 32222" như thế nào?

### 3. Các công thức chính

| # | Trang | Công thức | Kể lại bằng lời | Mức |
|---|---|---|---|---|
| 3.1 | `s03-01` | ⌊log₂10⁴⌋ + 1 = 14 > 3 | Chỉ mục dày có 10⁴ khối; mỗi lần đọc bỏ một nửa; dãy 10 000 → … → 1 là số khối còn xét trước mỗi lần đọc; so với 3 lần đọc của chỉ mục nhiều mức | đủ |
| 3.2 | `s03-02` | ⌈(n−1)/2⌉…n−1 khóa; ⌈n/2⌉…n con; [K_{j−1}, K_j) | Mỗi nút đầy ít nhất khoảng một nửa, trừ gốc; cây con P_j giữ một khoảng khóa | đủ (K₀, K_p ở trang sau) |
| 3.3 | `s03-04b` | N_min = 2 · 2^{h_i−2} · 2 = 2^{h_i}; N ≥ 2^{h_i} > δ^{h_i−1} | (1) số con của gốc, (2) số lá dưới mỗi con (nhánh tô đậm), (3) số khóa mỗi lá; dòng cuối nới về δ^{h_i−1} để dùng cho định lý | đủ |
| 3.4 | `s03-04` | h_i ≤ ⌈log_{⌈n/2⌉} N⌉; 100² · 99 < 10⁶ | Cơ số là số nhánh tối thiểu, log đổi số khóa ra số mức; hai vế 2^{h_i} và 2^{h_i−1} giải thích 3 so với 4. 100² là số lá tối đa của cây 3 mức, 99 là số khóa tối đa mỗi lá, nhưng chỉ 99 có nhãn (n − 1) | gần đủ |
| 3.5 | `s03-05` | N ≥ 2δ^{h_i−2}⌈(n−1)/2⌉ > δ^{h_i−1} | Số lá tối thiểu nhân số khóa tối thiểu mỗi lá; điều kiện 2⌈(n−1)/2⌉ > δ cho phép gộp; với n = 3 hai vế bằng nhau, nên cận sai | đủ |
| 3.6 | `s03-06` | K_{j−1} ≤ v < K_j, K₀ = −∞, K_p = +∞ | Mốc trái không vượt v, mốc phải lớn hơn v; ±∞ cho hai nhánh biên | đủ |
| 3.7 | `s03-07` | (h_i + 1)(t_S + t_T); 20² · 19 < 10⁴ | Mỗi mức một lần định vị và truyền, cộng một khối bản ghi; Katz 16,4 ms; `takes` bậc 20 cần 4 mức, 20,5 ms. Chuỗi "10 < 20,5 < 36,9 < 44" không có nhãn, và ý nghĩa của vế "10 < 20,5" **không rút ra được từ trang chiếu** (`lec12-s03-07`) | thiếu |
| 3.8 | `s03-08` | h_i + ⌊m/⌈(n−1)/2⌉⌋ + 1; 5 · 4,1 + T₍₄₎ ≤ 36,9 | Gốc tới lá đầu, số lá giữa tối đa (lá giữa toàn khóa khớp, đầy từ một nửa), lá cuối; đọc thực tế 5, cận 6. **Không rút ra được từ trang chiếu** (`lec12-s03-08`): El Said và Gold cùng khối 2 mà vẫn tính 4 · 4,1; b bằng bao nhiêu khi chỉ mục phân cụm; 36,9 trùng thời gian tìm nhị phân **một** khóa thì có ý gì | thiếu |
| 3.9 | `s03-13` | ⌈n/2⌉, ⌈(n−1)/2⌉; ⌈(n+1)/2⌉, ⌈n/2⌉ | Lá chia 2 \| 2 **khóa**, nút trong chia 3 \| 2 **con**, nhưng bảng không ghi đơn vị. Cùng biểu thức ⌈(n+1)/2⌉ ở `s03-10` lại là **thứ tự khóa** được chuyển lên | gần đủ |
| 3.10 | `s03-12` | (3−1) + 1 + (2−1) = 4 | Nhóm trái 3 con cần 2 mốc, Gold đứng giữa, nhóm phải 2 con cần 1 mốc | đủ |
| 3.11 | `s03-14` | N_max(2) = 4 · 3 = 12 < 14 < 16 = N_min(4) | Cây 2 mức đầy nhất chứa 12 khóa, cây 4 mức gầy nhất cần 16, nên cây cao đúng 3. N_max lần đầu xuất hiện ở đây mà chưa được đặt tên; "N = 15" trong hình không khớp với 14 ở cột trái | gần đủ |

### 4. Tổng hợp những chỗ "không rút ra được từ trang chiếu"

| # | Trang | Nội dung |
|---|---|---|
| 1 | `s03-01b`, `s03-14` | B+-Tree chữa ca 32222/Verdi thế nào: con trỏ lá tới khối tràn; mã hay tên; N = 14 hay 15 |
| 2 | `s03-01b` | Giá của việc cập nhật chỉ mục tĩnh |
| 3 | `s03-07` | "10 < 20,5": vẫn vượt ngân sách, rồi sao |
| 4 | `s03-06` | Tìm khoảng bằng chữ; đầu trái vắng mặt; hết chuỗi lá |
| 5 | `s03-08` | Khối 2 dùng chung; giá trị b; ý nghĩa của 36,9 |
| 6 | `s03-01`, `s03-04` | 3 mức (tĩnh) so với 4 mức (B+-Tree) |
| 7 | `s03-10` | Một lần tạo gốc mới cụ thể |

Danh sách vẫn đủ 7 mục như lần trước. Mục 1 đã gần hơn một bước: con số 15 xuất hiện, nhưng vòng Verdi chưa khép.

---

## II. Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Ưu tiên 1: khung Verdi ở trang cuối (lá 3 khóa, con trỏ tới khối tràn, đường tìm, N = 15 < 16) | `s03-14` | **Một phần nhỏ** | Thêm "N = 15 < 16", nhưng đặt dưới vạch "dữ liệu" và không ghi "vẫn 3 mức". Cột trái vẫn dùng 14, nên câu hỏi 14 hay 15 chỉ đổi dạng chứ chưa hết. Chưa có ô Verdi trong lá, con trỏ tới khối tràn, đường tìm |
| Ưu tiên 1: câu nói rõ mã và tên | `s03-14` | Chưa làm | |
| Ưu tiên 1: sửa câu kết trang cuối | `s03-14` | Chưa làm | "chỉ mục không cần khối tràn" vẫn để ngỏ phần dữ liệu |
| Ưu tiên 1: nhãn lá "như chỉ mục dày; trỏ thẳng bản ghi" | `s03-03` | **Gần đủ** | Có "một mục mỗi khóa" và "trỏ thẳng bản ghi". Thiếu chữ "như chỉ mục dày (`s03-01`)". Đây là mảnh then chốt cho ca Verdi, nhưng chưa được dùng ở trang cuối |
| Ưu tiên 1: dòng "thêm mục vào chỉ mục tĩnh thì sao" | `s03-01b` | Chưa làm | |
| Ưu tiên 2: tìm khoảng bằng chữ, Đầu vào/Đầu ra, làm mờ cạnh, chuyển bất biến | `s03-06` | Chưa làm | Chỉ phần nhãn (a) đã dời đúng chỗ (góp ý nhỏ) |
| Ưu tiên 3: hình khối dùng chung, đổi T₍₄₎, giá trị b, ý nghĩa 36,9 | `s03-08` | Chưa làm | |
| Ưu tiên 4: nhãn chuỗi so sánh, câu về ngân sách, dải 5 ô | `s03-07` | Chưa làm | |
| Ưu tiên 5: ví dụ tạo gốc mới; đơn vị trong bảng tính đúng | `s03-10`, `s03-13` | Chưa làm | |
| Ưu tiên 6: nhãn "đếm chặt / định lý"; đặt tên N_max; khung 3 mức so với 4 mức | `s03-04` | Chưa làm | |
| Góp ý nhỏ: dời nhãn (a) | `s03-06` | **Đã làm, tốt** | |
| Góp ý nhỏ khác: câu hỏi ở `s03-01`; K₀ và khóa xếp tăng ở `s03-02`; "lá kế (dùng khi tìm khoảng)"; cây n = 4 cạnh phản ví dụ; ba khung ở `s03-09`; thống nhất ký hiệu; so sánh đường Katz | nhiều trang | Chưa làm | |

**Nhận định chung.** Vòng này có ba sửa đổi nhỏ và đều đúng hướng:

- `s03-03` đã có đủ hai mảnh "một mục mỗi khóa" và "trỏ thẳng bản ghi". Đây chính là lý do B+-Tree không sót Verdi.
- `s03-14` đã có con số 15.
- Nhãn (a) ở `s03-06` đã đặt đúng chỗ.

Mảnh đã có nhưng chưa được lắp vào chỗ cần. Sinh viên vẫn không tự kể được "B+-Tree tìm thấy 32222 vì lá có mục riêng trỏ thẳng tới khối tràn". Sáu ưu tiên lớn còn lại giữ nguyên.

---

## III. Những điểm cần sửa trước hết

Mỗi ưu tiên có một **bản tối thiểu** (1–2 dòng chữ hoặc một thành phần hình), đủ để gạch một mục khỏi bảng I.4. Bản đầy đủ là tùy chọn.

### Ưu tiên 1. Khép vòng Verdi (`s03-14`, mục I.4 số 1)

**Bản tối thiểu, ba sửa đổi:**

1. **Hình, lá cuối:** đổi lá [Srinivasan, Wu] thành [Srinivasan, **Verdi**, Wu], ô Verdi viền đậm. Từ ô Verdi kẻ một mũi tên xuống tầng dữ liệu, tới ô **"khối tràn: Verdi"**, tô nhạt giống `s03-01b`. Nhãn của mũi tên: "trỏ thẳng bản ghi, kể cả ở khối tràn".
2. **Chuyển "N = 15 < 16" lên cột trái**, ngay dưới dòng 14 < 16, viết thành "+ Verdi: N = 15 < 16 = N_min(4), vẫn h_i = 3". Bỏ nhãn này khỏi tầng dữ liệu, vì N đếm khóa ở lá chứ không đếm bản ghi.
3. **Câu kết:** "Lá có một mục cho mỗi khóa, trỏ thẳng bản ghi, nên bản ghi ở khối tràn vẫn được tìm thấy. Nút đầy thì tách, nên chỉ mục không bao giờ cần khối tràn, và tìm một khóa đọc h_i + 1 ≤ ⌈log_{⌈n/2⌉} N⌉ + 1 khối."

**Bổ sung nên có, một câu dưới hình:** "Cây trên **mã** cũng vậy: lá có mục 32222 giữa 22222 và 32343, trỏ tới khối tràn." Thiếu câu này, sinh viên sẽ hỏi: bài toán ở `s03-01b` là tìm **mã** 32222, vậy cây **tên** trả lời câu ấy thế nào?

**Bản đầy đủ (tùy chọn):**

- Đánh số đường tìm Verdi bằng màu khác: ① [Gold | Mozart], nhánh phải → ② Srinivasan, nhánh phải → ③ lá → ④ khối tràn. Ghi "4 khối, 16,4 ms, không sót".
- Ở `s03-03`, nối dài nhãn thành "một mục mỗi khóa, như chỉ mục dày (`s03-01`)".

### Ưu tiên 2. Tìm khoảng phải đọc được từ chữ (`s03-06`, mục I.4 số 4)

**Bản tối thiểu**, ba dòng chữ dưới "Tìm điểm":

> **Tìm khoảng [a, b]:** đi xuống như tìm điểm với v = a, tới lá **có thể** chứa a (kể cả khi a không có). Bỏ khóa < a; lấy khóa ≤ b, hết lá thì theo con trỏ lá kế. Dừng khi gặp khóa > b hoặc hết chuỗi lá.

Sửa luôn câu tìm điểm thành "Tìm điểm: tới lá; có v thì trả con trỏ, không thì báo không có". Như vậy sinh viên không nghĩ tìm khoảng cũng phải dừng khi không thấy a.

**Sửa hình:**

- Làm mờ cạnh Einstein | Gold → lá [Gold, Katz, Kim], để chỉ còn **một** đường đi xuống và hai mũi tên ngang đậm. Ghi dưới hình: "xuống một lần, sau đó chỉ đi ngang".
- Đặt lại nhãn theo thứ tự trên lá:
  - (a) "xuống lá có thể chứa El Said", đặt trên lá đầu;
  - (b) "hết lá, sang kế", đặt trên mũi tên ngang thứ nhất;
  - (c) "gặp Mozart > Kim: dừng", đặt trên lá cuối.

  Quy tắc "lấy khóa ≤ Kim" đã nằm trong chữ, không cần nhãn riêng.
- Chuyển dòng "Bất biến" từ `s03-07` sang đây, đặt cạnh K_{j−1} ≤ v < K_j.

### Ưu tiên 3. B+-Tree đứng ở đâu so với 10 ms (`s03-07`, mục I.4 số 3)

**Bản tối thiểu:**

- Ghi nhãn nhỏ dưới bốn số: 10 (ngân sách) < 20,5 (B+-Tree, đệm rỗng) < 36,9 (nhị phân) < 44 (quét).
- Thêm một câu: "Đệm rỗng thì vẫn vượt 10 ms. Giữ ba mức trên trong bộ nhớ thì chỉ còn đọc lá và khối bản ghi: 2 · 4,1 = 8,2 ms (mạch 6)."

Câu này nối thẳng với `s01-04b`: sinh viên đã thấy làn "2 khối rời" kèm nhãn "mức trên trong bộ nhớ" ngay từ mạch 1.

**Bản đầy đủ (tùy chọn):** thêm một dải 5 ô ngang (gốc, nút trong, nút trong, lá, khối bản ghi) ngay trên bảng. Ba ô đầu có ngoặc nét đứt, ghi "giữ trong bộ nhớ ⇒ còn 2 khối". Dải này trùng với hình bên phải ở `s06-03b`, nên sinh viên sẽ nhận ra khi tới đó.

### Ưu tiên 4. Trang chi phí khoảng (`s03-08`, mục I.4 số 5)

**Bản tối thiểu, hai dòng:**

1. Dưới dòng T₍₄₎: "El Said và Gold cùng khối 2; ≤ vì đệm rỗng, mỗi bản ghi tính một lần định vị. Giữ khối 2 trong bộ đệm thì còn 3 · 4,1 = 12,3 ms."
2. Dòng kết: "36,9 ms cho 4 bản ghi, bằng tìm nhị phân **một** bản ghi. Mỗi bản ghi khớp thêm 4,1 ms, nên m lớn thì quét (44 ms) thắng (`s06-03`: m ≤ 6)."

**Sửa thêm:**

- Thay (1)…(4) dưới ngoặc bằng chữ ngắn ("tới lá đầu", "lá giữa", "lá cuối", "khối bản ghi"), để không trùng nghĩa với (1, 2), (3), (4) ở `s03-07`.
- Trong bảng phân cụm, ghi một ví dụ b, như "tệp xếp theo tên: 4 bản ghi khớp nằm trong 2 khối, b = 2 → 4 + 0,2 = 4,2 ms".

### Ưu tiên 5. Một lần tạo gốc mới cụ thể (`s03-10`, `s03-13`, mục I.4 số 7)

**Bản tối thiểu:** cạnh nhánh "có" của lưu đồ `s03-10`, thêm một hình nhỏ ba chặng, mỗi chặng một hàng:

1. Gốc đồng thời là lá: [Brandt, Crick, Katz].
2. Chèn Gold, thành lá tạm [Brandt, Crick, Gold, Katz].
3. Tách thành [Brandt, Crick] → [Gold, Katz]; gốc mới [Gold] có 2 con.

Ngoặc bên phải ghi "h_i: 1 → 2, mọi lá cùng xuống một mức". Nếu không còn chỗ, tối thiểu ghi "ví dụ: chèn 31, `s07-02b`".

**Bảng `s03-13`:**

- Ghi đơn vị: "4 **khóa** → 2 + 2" và "5 **con** → 3 + 2".
- Thêm dòng "⌈(n+1)/2⌉ con bên trái, nên khóa thứ ⌈(n+1)/2⌉ được chuyển lên". Dòng này giải đáp chuyện một biểu thức mang hai nghĩa giữa `s03-10` và `s03-13`.

### Ưu tiên 6. Trang chiều cao và lý do của mạch (`s03-04`, `s03-01b`, mục I.4 số 2 và 6)

- **`s03-04`, nhãn hai vế:** "đếm chặt: h_i ≤ 3" và "định lý (đã nới): h_i ≤ 4". Bỏ phần "n = 4, N = 12:" bị lặp ở đầu dòng.
- **`s03-04`, đặt tên N_max(h) = n^{h−1}(n − 1):** ghi "số lá tối đa" dưới 100². Khi đó 7 600 < 10⁴ ở `s03-07` và 12 < 14 ở `s03-14` dùng lại cùng một công cụ đã có tên.
- **`s03-04`, một dòng so sánh:** "Chỉ mục tĩnh xếp kín: 100³ = 10⁶, 3 mức đủ. B+-Tree chừa chỗ trống: cần 4 mức, đổi lại chèn không bao giờ cần khối tràn chỉ mục."
- **`s03-01b`, một dòng sau Kết luận:** "Thêm mục (32222, tràn) vào chỉ mục? Khối chỉ mục cũng đầy, nên chỉ mục phải tràn; mỗi lần tràn, đường tìm dài thêm 1 khối." Dòng này minh họa vế "đường tìm vẫn ngắn" và báo trước ý "tách nút thay cho nối tràn".

---

## IV. Góp ý nhỏ theo trang

- **`s03-01`:** câu hỏi đặt trên trang chỉ mục **tĩnh**, nên dễ hiểu nhầm rằng chỉ mục nhiều mức là câu trả lời. Thêm "(trả lời: B+-Tree, cuối mạch)", hoặc chuyển câu hỏi sang `s03-01b`.
- **`s03-02`:** thêm "khóa trong lá xếp tăng; lá nối theo thứ tự" và "K₀ = −∞, K_p = +∞".
- **`s03-03`:** đổi nhãn "lá kế" thành "lá kế (dùng khi tìm khoảng)".
- **`s03-05`:** đặt cạnh phản ví dụ n = 3 một cây n = 4 cùng hình dạng, mỗi lá 2 ô (ít nhất 8 khóa). Chỉ cần làm nổi số ô trong mỗi lá.
- **`s03-09`:**
  - Dời ô Adams nét đứt ra khỏi hàng của nút cha, đặt bên trái lá đầu, nhãn "chèn Adams". Hiện ô này trông như một ô khóa của cha.
  - Nếu còn chỗ, dùng khuôn ba khung như `s03-12`: lá tạm 4 khóa → tách 2 | 2 → chép Califieri.
- **Ký hiệu cả mạch:** nét đứt hiện có ba nghĩa:
  - khóa chờ chèn: Adams ở `s03-09`, Lamport ở `s03-12`;
  - nút mới: Kim ở `s03-12`;
  - ô trống: trong lá.

  Nên chọn một quy ước, ví dụ viền đậm cho mới, nét đứt cho tạm hoặc chờ chèn, ô xám nhạt cho trống.
- **`s03-14`:** thêm một dải nhỏ so sánh đường tìm Katz trước (Mozart → Einstein | Gold → lá) và sau (Gold | Mozart → Kim → lá), ghi "đường đổi nút, không đổi độ dài".

---

## V. Chấm điểm

Mức thay đổi rất nhỏ:

- Con số 15 làm rõ một nửa câu hỏi 14 hay 15, nhưng lại đặt sai tầng.
- Nhãn (a) ở `s03-06` đã đúng chỗ.
- Nhãn "trỏ thẳng bản ghi" ở `s03-03` đủ nguyên liệu cho ca Verdi, nhưng chưa được dùng.

Mục Kể lại như sinh viên còn 7 chỗ không rút ra được từ trang chiếu, nên ba tiêu chí có điều kiện vẫn dưới 9:

- Ý 1 hổng ở ca Verdi và mốc 10 ms.
- Ý 2 hổng ở tìm khoảng và tạo gốc mới.
- Ý 3 hổng ở `s03-07` và `s03-08`.

Các tiêu chí khác giữ mức cũ. Phần tách nút (`s03-11`, `s03-12`) và phần cận chiều cao (`s03-04b` tới `s03-05`) vẫn là điểm mạnh rõ của mạch.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,7 |
| Hiểu trực quan thuật toán | 8,8 |
| Mạch dẫn dắt | 8,8 |
| Trực quan hóa | 9,0 |
| Liên kết ví dụ–toán | 8,9 |
| Cân bằng trực giác–chứng minh | 9,5 |
| Từ lý thuyết đến thuật toán | 9,3 |
