# Nhận xét của Claude CLI (thay Codex): mạch 3 "Chỉ mục có thứ tự và B+-Tree", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `471f385`; 17 trang (lec12-s03-00, lec12-s03-01, lec12-s03-01b, lec12-s03-03, lec12-s03-02, lec12-s03-04b, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11, lec12-s03-12, lec12-s03-13, lec12-s03-14).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-21-gd2-vong2.md`.
- Điểm: Ý đồ của mạch 8,6; Hiểu trực quan thuật toán 8,8; Mạch dẫn dắt 8,7; Trực quan hóa 9,0; Liên kết ví dụ–toán 8,9; Cân bằng trực giác–chứng minh 9,4; Từ lý thuyết đến thuật toán 9,3. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Tôi đọc 17 ảnh trong `trang/` theo thứ tự trình chiếu, rồi đối chiếu với `mach.md`, `cac-mach-khac.md` và `nhan-xet-truoc.md`. Tôi không truy cập web. `mach.md` không có dấu ⟨bấm k⟩, nên tôi nhận xét trạng thái cuối của mỗi trang.

**Những thay đổi thấy trên mặt trang so với bản trước:**

- `s03-00`: câu mở đầu nay là "Chỉ mục tĩnh không đổi khi chèn, nên bản ghi ở khối tràn bị sót; B+-Tree chèn khóa vào lá, tách nút đầy". Câu này khớp với hình ở `s03-01b`.
- `s03-01`: chữ "Tối đa:" đổi thành "Nhị phân:". Câu hỏi mở đầu viết lại thành "chỉ mục nào tự cập nhật khi chèn mà đường tìm vẫn ngắn?".
- `s03-01b`: đặt tên "Chỉ mục thưa khi chèn", thêm câu kết luận và nhãn "khối tràn ngoài chỉ mục".
- `s03-03`: thêm nhãn "lá kế" và câu "Mọi lá ở mức 3, gốc là mức 1: h_i = 3".
- `s03-04b`: thêm dòng dẫn "Tìm một khóa đọc h_i + 1 khối". Các số ①②③ được gắn lên chính cây cao 4, và nhánh dưới con trái của gốc được tô.
- `s03-04`: thêm dòng N_min(4) = 16 > 12 ⇒ h_i ≤ 3 < 4.
- `s03-06`: thêm nhãn "lá đầu / lá giữa / lá cuối" dưới ba lá.
- `s03-07`: chuỗi so sánh nay có thêm 44.
- `s03-10`: thêm ô "dừng" sau "tạo gốc mới".
- `s03-12`: nhãn "nối lá" dời xuống đúng mũi tên ngang giữa hai lá.

---

## I. Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 2, em thấy tìm nhị phân trên `takes` mất 36,9 ms, vượt ngân sách 10 ms. Em cũng thấy bản ghi chèn vào khối tràn thì bị tìm sót. Phần này tìm một chỉ mục **tự cập nhật khi chèn** mà **đường tìm vẫn ngắn**. Mạch đi từ chỉ mục nhiều mức tĩnh (3 lần đọc cho một triệu bản ghi) và chỉ mục thưa bị sót khi chèn, sang B+-Tree. Phần B+-Tree học lần lượt cấu trúc, cận chiều cao, tìm điểm và tìm khoảng, chi phí, chèn bằng tách nút, và kết bằng đường tìm Katz sau hai lần chèn.

**Chỗ không kể lại được:**

- **Vì sao B+-Tree hết bị sót.** Trang mở đầu và `s03-01b` nay nói cùng một điều, tốt hơn bản trước. Nhưng em không tự trả lời được câu "B+-Tree chữa tình huống Verdi thế nào?". Không trang nào nói lá B+-Tree có **một mục cho mỗi khóa**, trỏ thẳng tới bản ghi dù bản ghi nằm ở khối tràn. Ca Verdi cũng không được nhắc lại ở trang cuối: **không rút ra được từ trang chiếu** (`lec12-s03-03`, `lec12-s03-14`).
- **Vế "đường tìm vẫn ngắn".** Câu hỏi ở `s03-01` có hai vế, nhưng `s03-01b` chỉ cho thấy vế "không tự cập nhật". Vì sao không chỉ việc thêm mục (32222, khối tràn) vào chỉ mục thưa, và làm vậy thì đường tìm dài ra ra sao: **không rút ra được từ trang chiếu** (`lec12-s03-01`, `lec12-s03-01b`).
- **B+-Tree có đáp ứng ngân sách không.** Chuỗi "10 < 20,5" ở `s03-07` cho thấy B+-Tree với bộ đệm rỗng **vẫn vượt** ngân sách 10 ms. Trang không nói điều đó nghĩa là gì: **không rút ra được từ trang chiếu** (`lec12-s03-07`).

### 2. Các phương pháp và thuật toán

#### 2.1. Chỉ mục nhiều mức (`s03-01`)

- **Ý tưởng:** lập chỉ mục thưa cho chính chỉ mục. Mỗi mức chỉ đọc một khối.
- **Cách chạy:**
  - Mức dưới là chỉ mục dày, mỗi khóa một mục, gồm 10 000 khối. Trên đó là 100 khối, rồi 1 khối.
  - Em đọc khối trên cùng, chọn mốc lớn nhất không vượt khóa cần tìm, rồi đi xuống. Cả đường đọc 3 khối chỉ mục.
  - Khung phóng minh họa: tìm 58583 chọn mốc 45565 và đọc khối 3.
- **Vì sao giải được vấn đề:** mỗi lần đọc chọn 1 trong 100 nhánh, thay vì 1 trong 2.
- **Khác phương pháp trước:** tìm nhị phân trên chỉ mục dày cần 14 lần đọc.
- **Mức kể lại:** đủ.

#### 2.2. Chỉ mục thưa khi chèn (`s03-01b`)

- **Cách chạy:** 32222 nằm giữa hai mốc 22222 và 45565, nên thuộc khối 2. Khối 2 đầy, nên bản ghi vào khối tràn ở cuối tệp. Chỉ mục không đổi, nên khi tìm lại, mục (22222, 2) chỉ dẫn tới khối 2 và em không thấy 32222.
- **Mức kể lại:** kể được, và nay khớp với câu ở `s03-00`.
- **Không rút ra được từ trang chiếu** (`lec12-s03-01b`):
  - Cách sửa tự nhiên (thêm mục vào chỉ mục) phải trả giá gì.
  - Trang vẫn gần như lặp lại hình `s02-07`.

#### 2.3. Cấu trúc B+-Tree (`s03-03`, `s03-02`)

- **Ý tưởng:** một chỉ mục nhiều mức có chỗ trống trong mỗi nút, có độ đầy tối thiểu, mọi lá cùng mức, và các lá nối thành chuỗi.
- **Cách đọc cây:**
  - Gốc Mozart chia các tên thành hai nửa.
  - Nút Einstein | Gold có 3 con và 2 mốc, ứng với ba khoảng: < Einstein; [Einstein, Gold); [Gold, Mozart).
  - Lá chứa tên và con trỏ tới khối dữ liệu. Mỗi nút là một khối.
- **Định nghĩa với n = 4:** lá có 2 tới 3 khóa; nút trong có 2 tới 4 con; gốc có ít nhất 2 con.
- **Khác phương pháp trước:** chỉ mục tĩnh không có chỗ trống, và không có luật độ đầy.
- **Chỗ thiếu:**
  - Định nghĩa không nói khóa trong lá xếp tăng.
  - Không có nhãn "lá chứa mọi khóa (dày)". Đây chính là mắt xích nối với 2.2.

#### 2.4. Đếm cây ít khóa nhất để có cận chiều cao (`s03-04b`, `s03-04`, `s03-05`)

- **Ý tưởng:** dựng cây "gầy" nhất có chiều cao h rồi đếm số khóa. Nếu số khóa thật ít hơn số đó, cây không thể cao h.
- **Cách chạy:**
  - Gốc 2 con, mỗi nút trong 2 con, mỗi lá 2 khóa. Cây cao 2, 3, 4 cần ít nhất 4, 8, 16 khóa.
  - Các số ①②③ gắn trên cây cao 4 giúp em thấy ngay ba thừa số đếm cái gì.
  - 12 < 16, nên cây giảng viên cao nhiều nhất 3 mức.
  - Tổng quát hóa: thay 2 bằng ⌈n/2⌉ rồi lấy log.
  - Chiều ngược lại dùng cây "béo" nhất: cây 3 mức bậc 100 chứa nhiều nhất 990 000 khóa, ít hơn 10⁶, nên cần 4 mức.
  - Với bậc 3, mỗi lá chỉ cần 1 khóa, nên cận sai: có cây 4 khóa mà cao 3 mức.
- **Vì sao giải được vấn đề:** dòng "Tìm một khóa đọc h_i + 1 khối" ở đầu `s03-04b` cho em lý do quan tâm chiều cao.
- **Chỗ thiếu:**
  - Trang `s03-04` nay cho thấy định lý cho 4 trong khi đếm trực tiếp cho ≤ 3, nhưng không nói **vì sao** định lý thô hơn: **không rút ra được từ trang chiếu** (`lec12-s03-04`). Em đoán là do bước 2^{h_i} > 2^{h_i−1} ở dòng cuối `s03-04b`, nhưng trang không nói.
  - Vì sao B+-Tree bậc 100 cần 4 mức trong khi chỉ mục tĩnh ở `s03-01` cần 3, và đổi một mức lấy được gì: **không rút ra được từ trang chiếu** (`lec12-s03-01`, `lec12-s03-04`).

#### 2.5. Tìm một khóa (`s03-03`, `s03-06`, `s03-07`)

- **Ý tưởng:** ở mỗi nút, chọn nhánh duy nhất có thể chứa khóa, rồi đi xuống tới lá.
- **Cách chạy, ví dụ Katz:**
  1. Ở gốc Mozart: Katz < Mozart, nên đi trái.
  2. Ở nút Einstein | Gold: Katz ≥ Gold, nên đi nhánh 3.
  3. Ở lá Gold, Katz, Kim: thấy Katz.
  4. Theo con trỏ tới khối 3.

  Khóa trùng mốc thì đi sang phải mốc đó. Tới lá mà không thấy thì báo không có.
- **Vì sao đúng:** bất biến "v, nếu có, nằm dưới nút đang xét". Nhưng bất biến này đặt ở `s03-07`, cách hình đường tìm 6 trang.
- **Khác phương pháp trước:** tìm nhị phân chia đôi, còn mỗi nút chia khoảng khóa tới n phần.
- **Mức kể lại:** đủ.

#### 2.6. Tìm một khoảng (hình ở `s03-06`)

- **Ý tưởng:** đi xuống một lần tới lá đầu, rồi đi ngang theo con trỏ lá kế.
- **Cách chạy, khoảng [El Said, Kim]:**
  1. Xuống lá chứa El Said, bỏ Einstein, lấy El Said.
  2. Sang lá giữa, lấy Gold, Katz, Kim.
  3. Sang lá Mozart, Singh: Mozart vượt Kim, nên dừng.

  Kết quả có 4 khóa. Nhãn "lá đầu / lá giữa / lá cuối" mới thêm giúp em nối hình này với `s03-08`.
- **Không rút ra được từ trang chiếu** (`lec12-s03-06`):
  - Phần chữ vẫn chỉ mô tả tìm điểm. Thuật toán tìm khoảng chỉ nằm trong hình.
  - Đầu trái không có trong cây thì bắt đầu từ đâu? Câu "trả con trỏ hoặc không có" còn gợi ý rằng phải dừng.
  - Hết chuỗi lá thì làm gì?
  - Cạnh từ Einstein | Gold xuống lá Gold, Katz, Kim vẫn vẽ đậm như một bước đi, nên dễ hiểu nhầm là bước (c) quay lên nút cha.

#### 2.7. Chèn, tách lá (`s03-09`, `s03-10`)

- **Ý tưởng:** lá tràn thì chia đôi ngay tại mức lá, rồi **chép** khóa đầu của lá mới lên cha làm mốc.
- **Cách chạy, ví dụ Adams:**
  1. Lá Brandt, Califieri, Crick nhận Adams thành 4 khóa, vượt 3.
  2. Lá cũ giữ Adams, Brandt; lá mới chứa Califieri, Crick.
  3. Chép Califieri lên cha. Cha có "4/4 con, đầy, dừng".
- **Mức kể lại:** đủ.
- **Chỗ thiếu nhỏ:** lá tạm 4 khóa chỉ có trong chữ, không có trong hình. Việc nối lại con trỏ lá cũng không được làm nổi.

#### 2.8. Tách nút trong (`s03-11`, `s03-12`)

- **Ý tưởng:** cha tràn thì chia con thành hai nhóm, và mốc đứng giữa được **chuyển** lên, không phải chép.
- **Cách chạy, ví dụ Lamport:**
  1. Lá tạm Gold, Katz, Kim, Lamport tách thành [Gold, Katz] và [Kim, Lamport]; chép Kim lên.
  2. Cha tạm có "5 con > 4: tràn". Chia thành 3 con | 2 con.
  3. Gold rời nút trong, lên gốc; gốc thành [Gold | Mozart]. Gold và Kim "vẫn ở lá".
- **Mức kể lại:** đủ, và đây là phần mạnh nhất của mạch.

#### 2.9. Tạo gốc mới (`s03-10`, `s03-13`)

- **Mức kể lại:** em kể được bằng lời theo lưu đồ: nút vừa tách là gốc thì tạo gốc mới 2 con, rồi dừng; mọi lá cùng xuống thêm 1 mức.
- **Không rút ra được từ trang chiếu** (`lec12-s03-10`, `lec12-s03-13`): không có lần tạo gốc nào cụ thể. Cơ chế "cây chỉ cao lên ở gốc, nên lá luôn cùng mức" vẫn chỉ là chữ.

#### 2.10. Tìm lại sau khi chèn (`s03-14`)

- **Cách chạy:**
  1. Ở gốc [Gold | Mozart], đi nhánh giữa.
  2. Ở nút Kim, đi trái.
  3. Tới lá Gold, Katz.
  4. Theo con trỏ tới khối 3.

  Vẫn đọc 4 khối, mất 16,4 ms. Phép kẹp 12 < 14 < 16 cho thấy cây buộc phải cao đúng 3.
- **Không rút ra được từ trang chiếu** (`lec12-s03-14`): câu "chỉ mục không cần khối tràn" có trả lời được tình huống Verdi ở `s03-01b` không, nơi khối **dữ liệu** tràn.

### 3. Các công thức chính

#### 3.1. Tìm nhị phân trên chỉ mục dày (`s03-01`): ⌊log₂10⁴⌋ + 1 = 14 > 3

- 10⁴ là số khối của chỉ mục dày. Mỗi lần đọc bỏ đi một nửa.
- Dãy 10 000 → 5 000 → … → 1 là số khối còn phải xét trước mỗi lần đọc.
- So với 3 lần đọc của chỉ mục nhiều mức.

**Mức kể lại:** đủ.

#### 3.2. Bảng định nghĩa (`s03-02`)

- Cận dưới ⌈(n−1)/2⌉ khóa và ⌈n/2⌉ con nghĩa là "đầy ít nhất khoảng một nửa". Gốc là ngoại lệ.
- [K_{j−1}, K_j) là khoảng của cây con P_j.

**Mức kể lại:** đủ. K₀ và K_p phải tới `s03-06` mới được định nghĩa.

#### 3.3. Số khóa tối thiểu (`s03-04b`): N_min = 2 · 2^{h_i−2} · 2 = 2^{h_i}

- Thừa số 2 đầu: số con của gốc (①).
- 2^{h_i−2}: số lá dưới mỗi con của gốc (②, chính là nhánh được tô).
- Thừa số 2 cuối: số khóa mỗi lá (③).
- Dòng cuối nới về δ^{h_i−1} để dùng cho định lý.

**Mức kể lại:** đủ.

#### 3.4. Định lý (`s03-04`): h_i ≤ ⌈log_{⌈n/2⌉} N⌉

- Cơ số ⌈n/2⌉ là số nhánh tối thiểu. Logarit đổi số khóa ra số mức.
- 100² · 99 là sức chứa tối đa của cây 3 mức. Em phải tự hiểu 100² là số lá, vì không có nhãn.

**Mức kể lại:** đủ, trừ câu hỏi "vì sao định lý cho 4 mà đếm cho 3" (xem 2.4).

#### 3.5. Chứng minh (`s03-05`)

- 2δ^{h_i−2} là số lá tối thiểu; ⌈(n−1)/2⌉ là số khóa tối thiểu mỗi lá.
- Điều kiện 2⌈(n−1)/2⌉ > δ cho phép gộp thành δ^{h_i−1}.
- Với n = 3, hai vế bằng nhau, nên cận sai.

**Mức kể lại:** đủ.

#### 3.6. Quy tắc chọn con (`s03-06`): K_{j−1} ≤ v < K_j

Mốc trái không vượt v, mốc phải lớn hơn v; ±∞ dùng cho hai nhánh biên. **Mức kể lại:** đủ.

#### 3.7. Chi phí điểm (`s03-07`): (h_i + 1)(t_S + t_T)

- h_i − 1 lần đọc nút trong, 1 lần đọc lá, 1 lần đọc khối bản ghi. Mỗi lần gồm định vị và truyền, vì bộ đệm rỗng.
- Katz: 16,4 ms.
- `takes` bậc 20: cận trên 4; 20² · 19 = 7 600 < 10⁴ nên cây 3 mức không đủ chỗ. Vậy h_i = 4, mất 20,5 ms.
- **Chỗ thiếu:**
  - Chuỗi 10 < 20,5 < 36,9 < 44 không có nhãn. Em phải tự nhớ đó là ngân sách, B+-Tree, nhị phân và quét.
  - Ý nghĩa của "10 < 20,5" **không rút ra được từ trang chiếu**.

#### 3.8. Chi phí khoảng (`s03-08`): h_i + ⌊m/⌈(n−1)/2⌉⌋ + 1

- h_i: đọc từ gốc tới lá đầu. Số hạng giữa: số lá giữa tối đa, vì mỗi lá giữa toàn khóa khớp và có ít nhất ⌈(n−1)/2⌉ khóa. Số 1 cuối: lá cuối.
- Ví dụ: đọc thực tế 5 khối, cận là 6. m = 1 + 3 + 0 ứng với 1, 3, 0 khóa khớp ở lá đầu, lá giữa, lá cuối.
- Tổng: 20,5 ms cho chỉ mục và ≤ 16,4 ms cho bản ghi.
- **Không rút ra được từ trang chiếu** (`lec12-s03-08`):
  - El Said, Gold ở khối 2, Katz ở khối 3, Kim ở khối 4 là lấy từ đâu (trang không có mã).
  - Khối 2 chứa hai bản ghi, vậy có đọc hai lần không, mà vẫn tính 4 · 4,1.
  - b bằng bao nhiêu nếu chỉ mục phân cụm.
  - 36,9 ms trùng thời gian tìm nhị phân **một** khóa: trùng ngẫu nhiên hay có chủ ý.
- **Nhãn bị trùng nghĩa:** ở `s03-07`, nhãn (3) là "tìm trong lá" và (4) là "đọc khối bản ghi". Ở `s03-08`, nhãn (3) lại là "lá cuối". Hai trang liền nhau dùng cùng số với nghĩa khác nhau.

#### 3.9. Cách chia khi tách (`s03-09`, `s03-10`, `s03-13`)

- Lá chia 2 | 2 **khóa**; nút trong chia 3 | 2 **con**.
- Khóa thứ ⌈(n+1)/2⌉ = 3 được chuyển lên.
- [K_{j−1}, K') và [K', K_j) chia khoảng cũ thành hai khoảng liền nhau.

**Mức kể lại:** đủ. Bảng `s03-13` vẫn không ghi đơn vị (khóa hay con).

#### 3.10. Đếm mốc (`s03-12`): (3−1) + 1 + (2−1) = 4

Nhóm trái 3 con cần 2 mốc, Gold đứng giữa ngăn hai nhóm, nhóm phải 2 con cần 1 mốc. **Mức kể lại:** đủ.

#### 3.11. Kẹp chiều cao (`s03-14`): N_max(2) = 12 < 14 < 16 = N_min(4)

Cây 2 mức đầy nhất chỉ chứa 12 khóa; cây 4 mức gầy nhất cần 16 khóa. Vậy h_i = 3. **Mức kể lại:** đủ, nhưng ký hiệu N_max xuất hiện lần đầu ở đây mà chưa được đặt tên.

### 4. Tổng hợp những chỗ "không rút ra được từ trang chiếu"

| # | Trang | Nội dung |
|---|---|---|
| 1 | `s03-03`, `s03-14` | B+-Tree hết sót Verdi nhờ đâu (lá dày, trỏ thẳng bản ghi); ca Verdi không được khép lại |
| 2 | `s03-01`, `s03-01b` | Vế "đường tìm vẫn ngắn": giá của việc cập nhật chỉ mục tĩnh |
| 3 | `s03-07` | "10 < 20,5": B+-Tree với bộ đệm rỗng vẫn vượt ngân sách, rồi sao |
| 4 | `s03-06` | Thuật toán tìm khoảng bằng chữ; đầu trái vắng; hết chuỗi lá |
| 5 | `s03-08` | Tên → khối; khối 2 dùng chung; b; ý nghĩa 36,9 |
| 6 | `s03-04` | Vì sao định lý thô hơn phép đếm; 3 mức (tĩnh) so với 4 mức (B+-Tree) |
| 7 | `s03-10`, `s03-13` | Một lần tạo gốc mới cụ thể |

---

## II. Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Ưu tiên 1: mở đầu khớp với hình | `s03-00`, `s03-01`, `s03-01b` | **Một phần, hướng khác** | Tác giả không dựng ca tràn chỉ mục dày mà sửa câu mở đầu cho khớp hình. Mâu thuẫn đã hết, đây là cách sửa rẻ và đúng. Nhưng vế "đường tìm vẫn ngắn" vẫn chưa được minh họa, và trang vẫn lặp lại `s02-07` |
| Khép vòng Verdi ở trang cuối | `s03-14` | **Chưa làm** | Câu "chỉ mục không cần khối tràn" vẫn bỏ ngỏ phần dữ liệu |
| Ưu tiên 2: tìm khoảng bằng chữ, [Eklund, Lamport], làm mờ cạnh | `s03-06` | **Chưa làm** (chỉ thêm nhãn lá đầu/giữa/cuối) | Vẫn là thuật toán duy nhất chỉ có trong hình |
| Ưu tiên 3: mã cạnh tên, khối dùng chung, T₍₄₎ → T_dữ liệu, ý nghĩa 36,9 | `s03-08` | **Chưa làm** | Trang gần như giữ nguyên |
| Lý do quan tâm h_i | `s03-04b` | **Đã làm, tốt** | Dòng "Tìm một khóa đọc h_i + 1 khối" đặt đúng chỗ |
| Đặt tên số hạng N_min | `s03-04b` | **Đã làm theo cách khác, tốt** | Gắn ①②③ lên hình và tô nhánh: trực quan hơn cách đề xuất |
| Một dòng về cận lỏng | `s03-04` | Một phần | Có phép so 16 > 12 ⇒ h_i ≤ 3 < 4, nhưng thiếu câu "vì sao" |
| Đặt tên N_max cạnh N_min; khung 3 mức so với 4 mức | `s03-04` | Chưa làm | |
| Nhãn chuỗi so sánh, thêm 44 | `s03-07` | Một phần | Đã thêm 44, nhưng chưa có nhãn và câu kết |
| Dải 4 ô cạnh bảng; bất biến cạnh đường tìm; "giả sử bậc 20" | `s03-07` | Chưa làm | |
| Vẽ lá tạm khi chèn Adams | `s03-09` | Chưa làm | Chỉ có ô Adams nét đứt |
| Dời nhãn "nối lá" | `s03-12` | **Đã làm, tốt** | |
| Thêm ô "dừng" sau tạo gốc mới | `s03-10` | **Đã làm** | |
| Ví dụ tạo gốc mới | `s03-10` | Chưa làm | |
| Bảng tính đúng: đơn vị, kết thúc, thứ tự lá | `s03-13` | Chưa làm | |
| Thống nhất ký hiệu "mới / tạm / trống" | cả mạch | Chưa làm | Nét đứt vẫn có ba nghĩa: khóa vừa chèn, nút mới, ô trống |
| Nhãn lá kế, "Nhị phân:" | `s03-03`, `s03-01` | **Đã làm** | |
| K₀, K_p và khóa xếp tăng ngay ở định nghĩa | `s03-02` | Chưa làm | |
| Đặt cây n = 4 cạnh phản ví dụ n = 3 | `s03-05` | Chưa làm | |
| So sánh đường tìm Katz trước và sau | `s03-14` | Chưa làm | |

**Nhận định chung.** Vòng này sửa đúng lỗi nặng nhất của lần trước: câu mở đầu nói một đằng, hình cho thấy một nẻo. Vòng này cũng làm chuỗi trang về chiều cao chặt hơn: có lý do quan tâm h_i, hình được đánh số, có phép so cận lỏng. Tuy vậy, hai ưu tiên lớn về **tìm khoảng** (`s03-06`, `s03-08`) vẫn để nguyên. Vòng câu chuyện "bị sót → B+-Tree không sót" cũng chưa được khép.

---

## III. Những điểm cần sửa trước hết

### Ưu tiên 1. Khép vòng "bị sót → không sót" (`s03-03`, `s03-14`, `s03-01b`)

Đây là việc rẻ nhất mà nâng được nhiều nhất cho "Ý đồ của mạch". Cây theo tên có sẵn một ca hoàn hảo: **Verdi** nằm giữa Srinivasan và Wu, và lá [Srinivasan, Wu] còn một chỗ trống.

- **`s03-03`:** thêm nhãn dưới hàng lá: "lá: một mục mỗi khóa (như chỉ mục dày), con trỏ trỏ thẳng tới bản ghi".
- **`s03-14`:** thêm một khung nhỏ bên phải cây, tiêu đề "Trả lời câu hỏi ở `s03-01`: chèn (32222, Verdi)".
  - Lá [Srinivasan, Wu] nhận Verdi, thành [Srinivasan, Verdi, Wu]: 3 khóa, ≤ n − 1, nên không tách.
  - Con trỏ của Verdi vẽ màu cam, đi thẳng xuống **khối tràn** ở tầng dữ liệu, đặt cạnh khối 3.
  - Đường tìm Verdi đánh số: ① gốc [Gold | Mozart], đi nhánh phải → ② nút Srinivasan, đi nhánh phải → ③ lá → ④ khối tràn. Ghi "4 khối, 16,4 ms, không sót".
  - Một dòng kiểm: N = 15 < 16 = N_min(4), nên h_i vẫn bằng 3.
- **Sửa câu kết** thành: "Lá có một mục cho mỗi khóa, nên bản ghi nằm ở đâu cũng được tìm thấy; tách nút giữ lá cùng mức, nên đường tìm ≤ ⌈log_{⌈n/2⌉} N⌉ + 1 khối."
- **`s03-01b` (tùy chọn, lượt bấm thứ hai):** thêm một dòng "Sửa bằng cách thêm mục (32222, tràn)? Khối chỉ mục đã 4/4 mục, nên phải nối khối tràn **chỉ mục**, và mỗi lần tràn đường tìm dài thêm 1 khối." Dòng này minh họa vế "đường tìm vẫn ngắn" của câu hỏi mà không cần vẽ lại cả trang. Nó cũng soi chiếu với băm tĩnh ở `s04-02`.

### Ưu tiên 2. Thuật toán tìm khoảng phải đọc được từ chữ (`s03-06`)

- **Thêm Đầu vào/Đầu ra**, như các trang thuật toán khác: "khoảng [a, b]; mọi con trỏ bản ghi có khóa trong [a, b]".
- **Viết bốn bước tìm khoảng** dưới câu tìm điểm:
  1. Tìm như tìm điểm với v = a, tới lá có thể chứa a.
  2. Bỏ các khóa < a.
  3. Lấy các khóa ≤ b; hết lá thì theo con trỏ lá kế.
  4. Dừng khi gặp khóa > b hoặc hết chuỗi lá.
- **Sửa câu tìm điểm** thành "Tìm điểm: tới lá; có v thì trả con trỏ, không thì báo không có". Như vậy sinh viên không lẫn rằng tìm khoảng cũng dừng khi không thấy a.
- **Đổi khoảng thành [Eklund, Lamport]** (Eklund không có trong cây, Lamport chưa chèn). Kết quả vẫn là 4 khóa El Said, Gold, Katz, Kim, nên mọi số ở `s03-08` giữ nguyên. Sinh viên học được ca đầu mút vắng mặt.
- **Làm mờ cạnh** Einstein | Gold → lá Gold, Katz, Kim. Thêm câu dưới hình: "Xuống một lần, sau đó chỉ đi ngang."
- **Chuyển dòng bất biến** từ `s03-07` sang đây, đặt cạnh quy tắc chọn con.

### Ưu tiên 3. Trang chi phí khoảng (`s03-08`)

- **Ghi mã cạnh tên**, để sinh viên tự định vị bằng bốn khối đã thuộc từ `s02-04` và `s03-01b`: El Said 32343 và Gold 33456 → khối 2; Katz 45565 → khối 3; Kim 98345 → khối 4. Thêm nhãn "tệp xếp theo mã, cây theo tên: không phân cụm".
- **Một hình nhỏ:** ba lá đã đọc ở trên, ba khối dữ liệu 2, 3, 4 ở dưới, hai con trỏ (El Said, Gold) cùng đi vào khối 2. Ghi "4 bản ghi, 3 khối khác nhau; công thức tính mỗi bản ghi một lần định vị, nên ≤ 4 · 4,1". Thêm câu hỏi: "giữ khối 2 trong bộ đệm thì còn bao nhiêu?" (32,8 ms).
- **Bỏ trùng nhãn với `s03-07`:**
  - Ở `s03-08`, thay (1)(2)(3)(4) dưới ngoặc bằng tên ngắn: "tới lá đầu", "lá giữa", "lá cuối", "khối bản ghi".
  - Ở `s03-07`, thay (1, 2), (3), (4) bằng "nút trong", "lá", "khối bản ghi", hoặc thêm dải 4 ô (gốc, nút trong, lá, khối 3) ngay trên bảng.
- **Đổi T₍₄₎ thành T_dữ liệu.**
- **Một dòng kết:** "36,9 ms cho 4 bản ghi, bằng tìm nhị phân **một** bản ghi; mỗi bản ghi khớp thêm 4,1 ms, nên với m lớn thì quét (44 ms) thắng, xem `s06-03`."

### Ưu tiên 4. Nói rõ B+-Tree đứng ở đâu so với ngân sách 10 ms (`s03-07`)

- Gắn nhãn chuỗi so sánh: 10 (ngân sách) < 20,5 (B+-Tree, đệm rỗng) < 36,9 (nhị phân) < 44 (quét).
- Thêm câu kết: "Đệm rỗng thì vẫn vượt 10 ms. Giữ các mức trên trong bộ nhớ thì chỉ còn đọc lá và khối bản ghi: 2 · 4,1 = 8,2 ms (mạch 6)." Câu này nối thẳng với làn "2 khối rời … mức trên: bộ đệm" ở `s01-04b` và với `s06-03b`.
- Ghi "giả sử bậc n = 20" trong dòng Mô hình.

### Ưu tiên 5. Một lần tạo gốc mới cụ thể (`s03-10`, `s03-13`)

- **Cạnh nhánh "có" của lưu đồ**, thêm một hình nhỏ ba chặng bằng tên quen thuộc:
  1. Gốc đồng thời là lá: [Brandt, Crick, Katz].
  2. Chèn Gold, lá tạm thành [Brandt, Crick, Gold, Katz].
  3. Tách thành [Brandt, Crick] | [Gold, Katz]; gốc mới [Gold].

  Ngoặc bên phải ghi "cao 1 → 2: mọi lá cùng xuống một mức". Nếu muốn tránh trùng với bài tập ở `s07-02b`, có thể chỉ trỏ tới đó: "xem ca chèn 31 ở bài 12.9".
- **Bảng `s03-13`:**
  - Ghi đơn vị: "4 **khóa** → 2 + 2" và "5 **con** → 3 + 2".
  - Thêm cột "≥ tối thiểu ở `s03-02`?" với dấu ✓.
  - Thêm câu "mỗi lần lan lên đi lên một mức, nên dừng muộn nhất ở gốc".

### Ưu tiên 6. Hoàn tất chuỗi trang về chiều cao (`s03-04`)

- **Một dòng giải thích cận lỏng:** "Đếm cho h_i ≤ 3. Định lý cho 4 vì đã nới 2^{h_i} thành 2^{h_i−1} (dòng cuối `s03-04b`) để đúng với mọi n ≥ 4."
- **Đặt tên N_max(h) = n^{h−1}(n − 1)** ngay ở đây, cạnh N_min. Ghi nhãn "số lá tối đa" dưới 100². Khi đó `s03-07` (7 600 < 10⁴) và `s03-14` (12 < 14) dùng lại cùng một công cụ.
- **Một khung so sánh 3 mức và 4 mức:**
  - Chỉ mục tĩnh xếp kín: 100 · 100 · 100 = 10⁶, cần 3 mức.
  - B+-Tree 3 mức đầy nhất: 100² · 99 < 10⁶, nên cần 4 mức.
  - Câu kết: "Trả một mức và chỗ trống trong nút, đổi lấy việc chèn không bao giờ cần khối tràn chỉ mục."

---

## IV. Góp ý nhỏ theo trang

- **`s03-01`:** câu hỏi đặt trên trang về chỉ mục **tĩnh**, nên dễ hiểu nhầm rằng chỉ mục nhiều mức là câu trả lời. Thêm một chữ nhỏ "(trả lời ở cuối mạch)", hoặc chuyển câu hỏi sang `s03-01b`.
- **`s03-02`:** thêm "khóa trong lá xếp tăng; lá nối theo thứ tự", và K₀ = −∞, K_p = +∞ ngay tại định nghĩa.
- **`s03-03`:** đổi nhãn thành "lá kế (dùng khi tìm khoảng)".
- **`s03-05`:** đặt cạnh phản ví dụ n = 3 một cây n = 4 cùng hình dạng, mỗi lá 2 ô (ít nhất 8 khóa), chỉ làm nổi số ô trong mỗi lá.
- **`s03-09`:** dùng khuôn ba khung như `s03-12`: lá tạm 4 khóa → tách 2 | 2 → chép Califieri. Làm nổi hai mũi tên lá mới.
- **Ký hiệu cả mạch:** chọn một quy ước, ví dụ viền cam là mới, nét đứt là tạm hoặc vừa chèn, ô xám nhạt là trống. Áp dụng cho `s03-01b`, `s03-09`, `s03-12`, `s03-14`.
- **`s03-14`:** thêm dải nhỏ so sánh đường tìm Katz trước (Mozart → Einstein | Gold → lá) và sau (Gold | Mozart → Kim → lá). Ghi "đường đổi nút, không đổi độ dài".

---

## V. Chấm điểm

Điểm "Ý đồ của mạch" tăng nhẹ vì mâu thuẫn ở phần mở đầu đã được gỡ. Điểm "Mạch dẫn dắt" và "Trực quan hóa" tăng nhờ dòng dẫn và hình đánh số ở `s03-04b`, nhãn "nối lá" và ô "dừng". Ba tiêu chí có điều kiện vẫn dưới 9, vì mục Kể lại như sinh viên còn 7 chỗ không rút ra được từ trang chiếu:

- Ý 1 còn hổng ở chỗ khép vòng Verdi và ý nghĩa của mốc 10 ms.
- Ý 2 còn hổng ở tìm khoảng và tạo gốc mới.
- Ý 3 còn hổng ở `s03-08`.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,6 |
| Hiểu trực quan thuật toán | 8,8 |
| Mạch dẫn dắt | 8,7 |
| Trực quan hóa | 9,0 |
| Liên kết ví dụ–toán | 8,9 |
| Cân bằng trực giác–chứng minh | 9,4 |
| Từ lý thuyết đến thuật toán | 9,3 |
