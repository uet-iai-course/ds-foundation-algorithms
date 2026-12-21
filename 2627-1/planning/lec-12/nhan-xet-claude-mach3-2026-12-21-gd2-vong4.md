# Nhận xét của Claude CLI (thay Codex): mạch 3 "Chỉ mục có thứ tự và B+-Tree", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `a1eccd9`; 17 trang (lec12-s03-00, lec12-s03-01, lec12-s03-01b, lec12-s03-03, lec12-s03-02, lec12-s03-04b, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11, lec12-s03-12, lec12-s03-13, lec12-s03-14).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-21-gd2-vong3.md`.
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

Tôi đã đọc 17 ảnh trong `trang/` theo thứ tự trình chiếu, rồi đối chiếu với `mach.md`, `cac-mach-khac.md` và `nhan-xet-truoc.md`. `mach.md` không có dấu ⟨bấm k⟩, nên tôi nhận xét trạng thái cuối của mỗi trang.

**Những thay đổi thấy trên mặt trang so với bản trước:**

- **`lec12-s03-04`:** thay dòng "N_min(4) = 16 > 12 ⇒ h_i ≤ 3 < 4" bằng hai bất đẳng thức đặt cạnh nhau: "12 ≥ 2^{h_i} ⇒ h_i ≤ 3; 12 > 2^{h_i−1} ⇒ h_i ≤ 4". Sinh viên nay thấy được con số 4 của định lý đến từ bất đẳng thức đã được nới.
- **`lec12-s03-14`:** thêm nhãn "+ Verdi: 3 khóa" dưới lá [Srinivasan, Wu]. Đây là lần đầu ca Verdi xuất hiện lại sau `s03-01b`.
- **`lec12-s03-03`:** dưới hàng lá có nhãn đậm "một mục mỗi khóa", trùng chữ với nhãn của chỉ mục dày ở `s03-01`. Nhãn này đã có một phần mắt xích "lá B+-Tree là một chỉ mục dày".
- Các trang còn lại (`s03-01b`, `s03-02`, `s03-06`, `s03-07`, `s03-08`, `s03-09`, `s03-10`, `s03-13`) về cơ bản giữ nguyên.

---

## I. Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 2, em đã thấy tìm nhị phân trên `takes` mất 36,9 ms, vượt ngân sách 10 ms. Em cũng thấy bản ghi chèn vào khối tràn thì bị tìm sót. Phần này đi tìm một chỉ mục **đọc ít khối** mà vẫn **tự cập nhật khi chèn**. Mạch đi theo các bước sau:

1. Chỉ mục nhiều mức: 3 lần đọc thay cho 14 lần.
2. Chỉ mục thưa tĩnh không đổi khi chèn, nên tìm 32222 bị sót.
3. B+-Tree: cấu trúc, cận chiều cao, tìm điểm và tìm khoảng, chi phí, chèn bằng tách nút.
4. Kết: sau hai lần chèn, lá vẫn cùng mức, tìm Katz vẫn đọc 4 khối.

**Chỗ không kể lại được:**

- **B+-Tree chữa ca Verdi thế nào.** Bài toán được đặt bằng **mã**: tìm 32222 ở `s03-01b`. Lời giải lại là cây theo **tên**. Trang cuối chỉ ghi "+ Verdi: 3 khóa", tức Verdi vào lá mà không gây tách. Trang không cho thấy con trỏ của Verdi đi tới **khối tràn**, cũng không nói tìm theo mã 32222 thì ra sao. Câu kết "chỉ mục không cần khối tràn" làm em lẫn: dữ liệu vẫn nằm ở khối tràn, chỉ chỉ mục là không tràn. **Không rút ra được từ trang chiếu** (`lec12-s03-01b`, `lec12-s03-14`).
- **Vế "đường tìm vẫn ngắn" của câu hỏi.** `s03-01b` chỉ cho thấy chỉ mục tĩnh không tự cập nhật. Nếu cứ thêm mục (32222, khối tràn) vào chỉ mục thì phải trả giá gì? **Không rút ra được từ trang chiếu** (`lec12-s03-01`, `lec12-s03-01b`).
- **B+-Tree có đạt ngân sách không.** Chuỗi "10 < 20,5" ở `s03-07` cho thấy B+-Tree với bộ đệm rỗng vẫn vượt 10 ms. Trang không nói điều đó có nghĩa gì, cũng không nói sẽ chữa ở đâu. **Không rút ra được từ trang chiếu** (`lec12-s03-07`).

### 2. Các phương pháp và thuật toán

#### 2.1. Chỉ mục nhiều mức (`s03-01`)

- **Ý tưởng:** lập chỉ mục thưa cho chính chỉ mục, nên mỗi mức chỉ phải đọc một khối.
- **Cách chạy:**
  - Mức dưới cùng là chỉ mục dày, mỗi khóa một mục, gồm 10 000 khối. Trên nó là 100 khối, rồi 1 khối.
  - Em đọc khối trên cùng, chọn mốc lớn nhất không vượt khóa cần tìm, rồi đi xuống. Cả đường đọc 3 khối chỉ mục.
  - Khung phóng minh họa: tìm 58583 thì chọn mốc 45565 và đọc khối 3.
- **Vì sao giải được vấn đề:** mỗi lần đọc chọn 1 trong 100 nhánh, chứ không phải 1 trong 2.
- **Khác phương pháp trước:** tìm nhị phân trên chỉ mục dày cần 14 lần đọc.
- **Mức kể lại:** đủ.

#### 2.2. Chỉ mục thưa khi chèn (`s03-01b`)

- **Cách chạy:** 32222 nằm giữa hai mốc 22222 và 45565, nên thuộc khối 2. Khối 2 đầy, nên bản ghi vào khối tràn ở cuối tệp. Chỉ mục không đổi. Khi tìm lại, mục (22222, 2) chỉ dẫn tới khối 2, và em không thấy 32222.
- **Mức kể lại:** đủ.
- **Chỗ thiếu:** trang gần như lặp lại hình `s02-07`. Lý do "sửa chỉ mục tĩnh thì đắt" vẫn vắng: **không rút ra được từ trang chiếu** (`lec12-s03-01b`).

#### 2.3. Cấu trúc B+-Tree (`s03-03`, `s03-02`)

- **Ý tưởng:** một chỉ mục nhiều mức mà mỗi nút còn chỗ trống, có độ đầy tối thiểu, mọi lá cùng mức, và các lá nối thành chuỗi.
- **Cách đọc cây:**
  - Gốc Mozart chia các tên thành hai phần.
  - Nút Einstein | Gold có 3 con và 2 mốc, ứng với ba khoảng: < Einstein; [Einstein, Gold); [Gold, Mozart).
  - Lá có "một mục mỗi khóa" và trỏ xuống khối dữ liệu. Mỗi nút là một khối.
- **Định nghĩa với n = 4:** lá có 2 tới 3 khóa; nút trong có 2 tới 4 con; gốc ít nhất 2 con.
- **Khác phương pháp trước:** chỉ mục tĩnh xếp kín, không có chỗ trống và không có luật độ đầy.
- **Mức kể lại:** đủ. Nhãn "một mục mỗi khóa" giúp em nhận ra hàng lá giống chỉ mục dày.
- **Chỗ thiếu:** định nghĩa không nói khóa trong lá xếp tăng; K₀, K_p phải đợi tới `s03-06`.

#### 2.4. Đếm cây ít khóa nhất để có cận chiều cao (`s03-04b`, `s03-04`, `s03-05`)

- **Ý tưởng:** dựng cây "gầy" nhất có chiều cao h, đếm số khóa của nó. Nếu số khóa thật ít hơn, cây không thể cao h.
- **Cách chạy:**
  - Gốc 2 con, mỗi nút trong 2 con, mỗi lá 2 khóa. Cây cao 2, 3, 4 cần ít nhất 4, 8, 16 khóa.
  - Các số ①②③ trên cây cao 4 cho thấy ba thừa số đếm cái gì.
  - 12 < 16, nên cây giảng viên cao nhiều nhất 3 mức.
  - Tổng quát: thay 2 bằng ⌈n/2⌉ rồi lấy log.
  - Chiều ngược lại dùng cây "béo" nhất: cây 3 mức bậc 100 chứa nhiều nhất 990 000 khóa, ít hơn 10⁶, nên cần 4 mức.
  - Với n = 3, mỗi lá chỉ cần 1 khóa, nên cận sai.
- **Đã cải thiện:** dòng "12 ≥ 2^{h_i} ⇒ h_i ≤ 3; 12 > 2^{h_i−1} ⇒ h_i ≤ 4" nay cho em tự giải thích được vì sao định lý cho 4 trong khi đếm trực tiếp cho 3: định lý dùng bất đẳng thức đã nới ở dòng cuối `s03-04b`. Trang vẫn không ghi nhãn "đếm chặt" và "định lý (đã nới)" cho hai vế, nên em phải tự nối với `s03-04b`.
- **Còn thiếu:** chỉ mục tĩnh ở `s03-01` cần 3 mức cho 10⁶ khóa, B+-Tree bậc 100 cần 4. Đổi một mức để được gì: **không rút ra được từ trang chiếu** (`lec12-s03-01`, `lec12-s03-04`).

#### 2.5. Tìm một khóa (`s03-03`, `s03-06`, `s03-07`)

- **Ý tưởng:** ở mỗi nút, chọn nhánh duy nhất có thể chứa khóa, rồi đi xuống tới lá.
- **Cách chạy, ví dụ Katz:**
  1. Katz < Mozart, nên đi trái.
  2. Katz ≥ Gold, nên đi nhánh 3.
  3. Thấy Katz ở lá.
  4. Theo con trỏ tới khối 3.

  Khóa trùng mốc thì đi sang phải. Tới lá mà không thấy thì báo không có.
- **Vì sao đúng:** nhờ bất biến "v, nếu có, nằm dưới nút đang xét". Nhưng bất biến này đặt ở `s03-07`, không nằm cạnh quy tắc chọn con ở `s03-06`.
- **Khác phương pháp trước:** tìm nhị phân chia đôi, còn mỗi nút B+-Tree chia khoảng khóa tới n phần.
- **Mức kể lại:** đủ.

#### 2.6. Tìm một khoảng (hình ở `s03-06`)

- **Ý tưởng:** đi xuống một lần tới lá đầu, rồi đi ngang theo con trỏ lá kế.
- **Cách chạy, khoảng [El Said, Kim]:**
  1. Xuống lá chứa El Said, bỏ Einstein, lấy El Said.
  2. Sang lá giữa, lấy Gold, Katz, Kim.
  3. Sang lá Mozart, Singh: Mozart vượt Kim, nên dừng.
- **Không rút ra được từ trang chiếu** (`lec12-s03-06`):
  - Phần chữ chỉ mô tả tìm điểm. Thuật toán tìm khoảng chỉ nằm trong hình, và không có Đầu vào/Đầu ra.
  - Nếu đầu trái không có trong cây thì sao? Câu "trả con trỏ hoặc không có" còn gợi ý rằng phải dừng.
  - Hết chuỗi lá thì làm gì?
  - Cạnh từ Einstein | Gold xuống lá Gold, Katz, Kim vẫn đậm như một bước đi xuống, nên dễ đọc nhầm là bước (c) quay lên nút cha.

#### 2.7. Chèn, tách lá (`s03-09`, `s03-10`)

- **Ý tưởng:** lá tràn thì chia đôi ngay ở mức lá, rồi **chép** khóa đầu của lá mới lên cha làm mốc.
- **Cách chạy, ví dụ Adams:**
  1. Lá Brandt, Califieri, Crick nhận Adams thành 4 khóa, vượt 3.
  2. Tách thành [Adams, Brandt] và [Califieri, Crick].
  3. Chép Califieri lên cha. Cha có "4/4 con, đầy, dừng".
- **Mức kể lại:** đủ.
- **Chỗ thiếu nhỏ:** lá tạm 4 khóa chỉ có trong chữ, không có trong hình. Trang cũng không nói bản ghi của Adams nằm ở khối dữ liệu nào.

#### 2.8. Tách nút trong (`s03-11`, `s03-12`)

- **Ý tưởng:** cha tràn thì chia con thành hai nhóm. Mốc đứng giữa được **chuyển** lên, không phải chép.
- **Cách chạy, ví dụ Lamport:**
  1. Lá tạm Gold, Katz, Kim, Lamport tách thành [Gold, Katz] và [Kim, Lamport]; chép Kim lên.
  2. Cha tạm có 5 con, nhiều hơn 4, nên tràn. Chia thành 3 con | 2 con.
  3. Gold rời nút trong, lên gốc. Gốc thành [Gold | Mozart].
- **Mức kể lại:** đủ. Đây là phần mạnh nhất của mạch.

#### 2.9. Tạo gốc mới (`s03-10`, `s03-13`)

- **Mức kể lại:** em kể được theo lưu đồ: nút vừa tách là gốc thì tạo gốc mới 2 con, rồi dừng; mọi lá xuống thêm 1 mức.
- **Không rút ra được từ trang chiếu** (`lec12-s03-10`): không có ví dụ cụ thể nào. Ý "cây chỉ cao lên ở gốc, nên lá luôn cùng mức" vẫn chỉ là chữ.

#### 2.10. Tìm lại sau khi chèn (`s03-14`)

- **Cách chạy:**
  1. Ở gốc Gold | Mozart, đi nhánh giữa.
  2. Ở nút Kim, đi trái.
  3. Tới lá Gold, Katz.
  4. Theo con trỏ tới khối 3.

  Cả đường đọc 4 khối, mất 16,4 ms. Phép kẹp 12 < 14 < 16 cho thấy cây phải cao đúng 3.
- **Nhãn "+ Verdi: 3 khóa":** em hiểu là Verdi vào lá còn chỗ, nên không tách.
- **Không rút ra được từ trang chiếu** (`lec12-s03-14`):
  - Verdi đã nằm trong cây chưa? Nếu rồi thì N = 15, nhưng phép tính lại dùng 14.
  - Con trỏ của Verdi trỏ đi đâu?
  - Ca này trả lời câu "tìm 32222" như thế nào?

### 3. Các công thức chính

| # | Trang | Công thức | Kể lại bằng lời | Mức |
|---|---|---|---|---|
| 3.1 | `s03-01` | ⌊log₂10⁴⌋ + 1 = 14 > 3 | 10⁴ khối chỉ mục dày; mỗi lần đọc bỏ một nửa; dãy 10 000 → … → 1 là số khối còn xét trước mỗi lần đọc; so với 3 lần đọc của chỉ mục nhiều mức | đủ |
| 3.2 | `s03-02` | ⌈(n−1)/2⌉…n−1 khóa; ⌈n/2⌉…n con; [K_{j−1}, K_j) | Mỗi nút đầy ít nhất khoảng một nửa, gốc là ngoại lệ; cây con P_j giữ một khoảng khóa | đủ (K₀, K_p ở trang sau) |
| 3.3 | `s03-04b` | N_min = 2 · 2^{h_i−2} · 2 = 2^{h_i} | (1) số con của gốc; (2) số lá dưới mỗi con (nhánh được tô); (3) số khóa mỗi lá. Dòng cuối nới về δ^{h_i−1} để dùng cho định lý | đủ |
| 3.4 | `s03-04` | h_i ≤ ⌈log_{⌈n/2⌉} N⌉; 100² · 99 < 10⁶ | Cơ số là số nhánh tối thiểu; log đổi số khóa ra số mức. Hai dòng 2^{h_i} và 2^{h_i−1} giải thích được vì sao ra 3 hay 4. 100² là số lá tối đa của cây 3 mức, nhưng trang không có nhãn nên em phải tự hiểu | gần đủ |
| 3.5 | `s03-05` | N ≥ 2δ^{h_i−2}⌈(n−1)/2⌉ > δ^{h_i−1} | Số lá tối thiểu nhân số khóa tối thiểu mỗi lá; điều kiện 2⌈(n−1)/2⌉ > δ cho phép gộp thành δ^{h_i−1}; với n = 3 hai vế bằng nhau, nên cận sai | đủ |
| 3.6 | `s03-06` | K_{j−1} ≤ v < K_j | Mốc trái không vượt v, mốc phải lớn hơn v; ±∞ dùng cho hai nhánh biên | đủ |
| 3.7 | `s03-07` | (h_i + 1)(t_S + t_T) | Mỗi mức một lần định vị và truyền, cộng một khối bản ghi; Katz 16,4 ms; `takes` 7 600 < 10⁴ nên cần 4 mức, 20,5 ms. Chuỗi "10 < 20,5 < 36,9 < 44" không có nhãn: em phải tự nhớ đó là ngân sách, B+-Tree, nhị phân, quét. Ý nghĩa của vế "10 < 20,5": **không rút ra được từ trang chiếu** (`lec12-s03-07`) | thiếu |
| 3.8 | `s03-08` | h_i + ⌊m/⌈(n−1)/2⌉⌋ + 1 | Gốc tới lá đầu, số lá giữa tối đa (lá giữa toàn khóa khớp và đầy từ một nửa), rồi lá cuối; đọc thực tế 5, cận 6; m = 1 + 3 + 0. Không rút ra được: El Said và Gold cùng khối 2 mà vẫn tính 4 · 4,1; b bằng bao nhiêu khi chỉ mục phân cụm; 36,9 trùng thời gian tìm nhị phân **một** khóa thì có ý gì (`lec12-s03-08`) | thiếu |
| 3.9 | `s03-13` | ⌈n/2⌉, ⌈(n−1)/2⌉; ⌈(n+1)/2⌉, ⌈n/2⌉ | Lá chia 2 \| 2 **khóa**, nút trong chia 3 \| 2 **con**; bảng không ghi đơn vị. Cùng biểu thức ⌈(n+1)/2⌉ ở `s03-10` lại là **thứ tự khóa** được chuyển lên | gần đủ |
| 3.10 | `s03-12` | (3−1) + 1 + (2−1) = 4 | Nhóm trái 3 con cần 2 mốc, Gold đứng giữa, nhóm phải 2 con cần 1 mốc | đủ |
| 3.11 | `s03-14` | N_max(2) = 12 < 14 < 16 = N_min(4) | Cây 2 mức đầy nhất chứa 12 khóa, cây 4 mức gầy nhất cần 16, nên cao đúng 3. Ký hiệu N_max xuất hiện lần đầu ở đây mà chưa được đặt tên | gần đủ |

### 4. Tổng hợp những chỗ "không rút ra được từ trang chiếu"

| # | Trang | Nội dung |
|---|---|---|
| 1 | `s03-01b`, `s03-14` | B+-Tree chữa ca Verdi/32222 thế nào: con trỏ lá tới khối tràn; bài toán đặt bằng mã nhưng cây theo tên; N = 14 hay 15 |
| 2 | `s03-01b` | Giá của việc cập nhật chỉ mục tĩnh (vế "đường tìm vẫn ngắn") |
| 3 | `s03-07` | "10 < 20,5": vẫn vượt ngân sách, rồi sao |
| 4 | `s03-06` | Thuật toán tìm khoảng viết bằng chữ; đầu trái vắng mặt; hết chuỗi lá |
| 5 | `s03-08` | Khối 2 dùng chung; b; ý nghĩa của 36,9 |
| 6 | `s03-01`, `s03-04` | 3 mức (tĩnh) so với 4 mức (B+-Tree): đổi một mức lấy gì |
| 7 | `s03-10` | Một lần tạo gốc mới cụ thể |

So với lần trước, mục "vì sao định lý thô hơn phép đếm" đã ra khỏi danh sách. Mục Verdi chuyển từ "vắng hẳn" sang "có nhắc nhưng chưa khép".

---

## II. Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Ưu tiên 1: nhãn lá "một mục mỗi khóa (như chỉ mục dày)" | `s03-03` | **Một phần** | Có nhãn "một mục mỗi khóa", trùng chữ với `s03-01`: rẻ mà hiệu quả. Thiếu vế "con trỏ trỏ thẳng tới bản ghi, dù ở đâu" |
| Ưu tiên 1: khung Verdi ở trang cuối (lá 3 khóa, con trỏ tới khối tràn, đường tìm, N = 15 < 16) | `s03-14` | **Một phần, mới chỉ là nhãn** | Chỉ có "+ Verdi: 3 khóa". Không có con trỏ tới khối tràn, không có đường tìm, không giải quyết 14 hay 15 |
| Ưu tiên 1: sửa câu kết trang cuối | `s03-14` | Chưa làm | "chỉ mục không cần khối tràn" vẫn để ngỏ phần dữ liệu |
| Ưu tiên 1: dòng "sửa bằng cách thêm mục thì sao" | `s03-01b` | Chưa làm | |
| Ưu tiên 2: tìm khoảng bằng chữ, Đầu vào/Đầu ra, làm mờ cạnh, chuyển bất biến | `s03-06` | Chưa làm | Vẫn là thuật toán duy nhất chỉ nằm trong hình |
| Ưu tiên 3: khối dùng chung, T₍₄₎ → T_dữ liệu, ý nghĩa 36,9, bỏ trùng nhãn | `s03-08` | Chưa làm | |
| Ưu tiên 4: nhãn chuỗi so sánh, câu về ngân sách, "giả sử bậc 20" | `s03-07` | Chưa làm | |
| Ưu tiên 5: ví dụ tạo gốc mới; đơn vị trong bảng tính đúng | `s03-10`, `s03-13` | Chưa làm | |
| Ưu tiên 6: một dòng về cận lỏng | `s03-04` | **Đã làm, khá tốt** | Hai bất đẳng thức cạnh nhau là cách trực quan; chỉ thiếu nhãn "đếm chặt / định lý" |
| Ưu tiên 6: đặt tên N_max; khung 3 mức so với 4 mức | `s03-04` | Chưa làm | |
| Lá tạm khi chèn Adams | `s03-09` | Chưa làm | |
| K₀, K_p và khóa xếp tăng trong định nghĩa | `s03-02` | Chưa làm | |
| Cây n = 4 cạnh phản ví dụ n = 3 | `s03-05` | Chưa làm | |
| Thống nhất ký hiệu mới / tạm / trống | cả mạch | Chưa làm | Nét đứt vẫn có ba nghĩa: khóa chờ chèn (`s03-09`), nút mới (Kim ở `s03-12`), ô trống |
| So sánh đường tìm Katz trước và sau | `s03-14` | Chưa làm | |

**Nhận định chung.** Vòng này sửa ít và đúng hướng ở ba chỗ:

- trang về cận lỏng (`s03-04`);
- nhãn lá dày (`s03-03`);
- lần đầu gọi lại Verdi (`s03-14`).

Nhưng cả ba đều dừng ở mức nhãn. Bốn ưu tiên lớn còn lại (tìm khoảng, chi phí khoảng, ngân sách 10 ms, tạo gốc mới) giữ nguyên. Nhãn "+ Verdi: 3 khóa" còn đặt ra một câu hỏi mới: N là 14 hay 15.

---

## III. Những điểm cần sửa trước hết

### Ưu tiên 1. Khép hẳn vòng Verdi, và nói rõ chuyện mã và tên (`s03-14`, `s03-03`, `s03-01b`)

Nhãn đã có. Giờ cần biến nó thành một lần tìm thật.

- **`s03-14`, thêm một lượt bấm:**
  - Lá [Srinivasan, Wu] thành [Srinivasan, **Verdi**, Wu], ô Verdi viền cam.
  - Ở tầng dữ liệu, cạnh "Katz 45565, khối 3", vẽ thêm ô **"khối tràn: Verdi 32222"**, tô nhạt như ở `s03-01b`.
  - Một mũi tên cam đi từ ô Verdi ở lá xuống khối tràn, nhãn "lá trỏ thẳng bản ghi, kể cả ở khối tràn".
  - Đường tìm Verdi đánh số bằng chữ cam: ① Gold | Mozart, nhánh phải → ② Srinivasan, nhánh phải → ③ lá → ④ khối tràn. Ghi "4 khối, 16,4 ms, **không sót**".
  - Thêm một dòng ở cột trái: "+ Verdi: N = 15 < 16 = N_min(4), vẫn 3 mức". Dòng này giải luôn câu hỏi 14 hay 15.
- **Nói rõ mã và tên.** Thêm một câu ngắn dưới hình: "Cây trên mã cũng vậy: lá có mục 32222 nằm giữa 22222 và 32343, trỏ tới khối tràn." Nếu không, sinh viên sẽ hỏi: bài toán ở `s03-01b` là tìm **mã** 32222, vậy cây **tên** trả lời câu ấy thế nào?
- **Sửa câu kết:** "Lá có một mục cho mỗi khóa, nên bản ghi nằm ở đâu cũng tìm thấy. Nút đầy thì tách, nên chỉ mục không cần khối tràn và đường tìm ≤ ⌈log_{⌈n/2⌉} N⌉ + 1 khối."
- **`s03-03`:** nối dài nhãn thành "một mục mỗi khóa, như chỉ mục dày (`s03-01`); trỏ thẳng bản ghi".
- **`s03-01b` (lượt bấm thứ hai, tùy chọn):** thêm một dòng: "Thêm mục (32222, tràn) vào chỉ mục dày? Khối chỉ mục đã đầy, nên chính chỉ mục phải tràn; mỗi lần tràn, đường tìm dài thêm 1 khối." Dòng này minh họa vế "đường tìm vẫn ngắn" và báo trước ý "tách nút thay cho nối tràn".

### Ưu tiên 2. Tìm khoảng phải đọc được từ chữ (`s03-06`)

- **Đầu vào/Đầu ra:** "khoảng [a, b]; mọi con trỏ bản ghi có khóa trong [a, b]".
- **Bốn bước, viết dưới quy tắc chọn con:**
  1. Đi xuống như tìm điểm với v = a, tới lá **có thể** chứa a.
  2. Bỏ các khóa < a.
  3. Lấy các khóa ≤ b; hết lá thì theo con trỏ lá kế.
  4. Dừng khi gặp khóa > b hoặc hết chuỗi lá.
- **Sửa câu tìm điểm:** "Tìm điểm: tới lá; có v thì trả con trỏ, không thì báo không có." Như vậy sinh viên không nghĩ tìm khoảng cũng dừng khi không thấy a.
- **Ca đầu mút vắng mặt:** đổi khoảng thành [Eklund, Lamport]. Eklund không có trong cây, Lamport chưa chèn, nhưng kết quả vẫn là El Said, Gold, Katz, Kim, nên mọi số ở `s03-08` giữ nguyên. Nếu muốn giữ [El Said, Kim], thêm một dòng: "a không có trong cây: vẫn tới lá có thể chứa a."
- **Hình:**
  - Làm mờ cạnh Einstein | Gold → lá Gold, Katz, Kim, để chỉ còn một đường đi xuống và hai mũi tên ngang đậm.
  - Ghi dưới hình: "xuống một lần, sau đó chỉ đi ngang".
- **Chuyển dòng "Bất biến"** từ `s03-07` sang đây, đặt cạnh K_{j−1} ≤ v < K_j.

### Ưu tiên 3. Trang chi phí khoảng (`s03-08`)

- **Một hình nhỏ** ở bên phải, nhìn vào là thấy tại sao 4 bản ghi lại tốn 16,4 ms:
  - Ba lá đã đọc nằm trên: [El Said], [Gold, Katz, Kim], [Mozart: dừng].
  - Ba khối dữ liệu 2, 3, 4 nằm dưới.
  - Hai con trỏ El Said và Gold cùng đi vào khối 2.
  - Ghi chú: "4 bản ghi, 3 khối khác nhau; đệm rỗng, đếm mỗi bản ghi một lần định vị, nên ≤ 4 · 4,1". Thêm câu hỏi: "giữ khối 2 trong bộ đệm thì còn bao nhiêu?" (đáp: 3 · 4,1 = 12,3 ms).
- **Đổi T₍₄₎ thành T_bản ghi.** Thay (1)…(4) dưới ngoặc bằng chữ ngắn ("tới lá đầu", "lá giữa", "lá cuối", "khối bản ghi"), để không trùng với (1, 2), (3), (4) ở `s03-07`. Ở `s03-07`, các số đó lấy từ đường tìm Katz của `s03-03`.
- **Bảng phân cụm:** ghi ví dụ b, như "tệp xếp theo tên: 4 bản ghi khớp nằm trong 2 khối, b = 2".
- **Dòng kết:** "36,9 ms cho 4 bản ghi, bằng tìm nhị phân **một** bản ghi. Mỗi bản ghi khớp thêm 4,1 ms, nên m lớn thì quét (44 ms) thắng (xem `s06-03`: m ≤ 6)."

### Ưu tiên 4. B+-Tree đứng ở đâu so với 10 ms (`s03-07`)

- **Gắn nhãn dưới bốn số:** 10 (ngân sách) < 20,5 (B+-Tree, đệm rỗng) < 36,9 (nhị phân) < 44 (quét).
- **Một câu kết:** "Đệm rỗng thì vẫn vượt 10 ms. Giữ ba mức trên trong bộ nhớ thì chỉ còn đọc lá và khối bản ghi: 2 · 4,1 = 8,2 ms (mạch 6)."
- **Hình:** thêm một dải 5 ô ngay trên bảng: gốc, nút trong, nút trong, lá, khối bản ghi. Ba ô đầu có ngoặc nét đứt ghi "giữ trong bộ nhớ ⇒ còn 2 khối". Dải này trùng với hình bên phải ở `s06-03b`, nên sinh viên sẽ nhận ra khi tới đó.
- **Dòng Mô hình:** ghi "giả sử bậc n = 20 (khóa và con trỏ vừa một khối)".

### Ưu tiên 5. Một lần tạo gốc mới cụ thể (`s03-10`, `s03-13`)

- **Hình nhỏ ba chặng** cạnh nhánh "có" của lưu đồ, dùng tên quen thuộc:
  1. Cây một nút, gốc đồng thời là lá [Brandt, Crick, Katz].
  2. Chèn Gold, lá tạm [Brandt, Crick, Gold, Katz].
  3. Tách thành [Brandt, Crick] → [Gold, Katz]; gốc mới [Gold] có 2 con.

  Ngoặc bên phải ghi "cao 1 → 2: mọi lá cùng xuống một mức". Hoặc tối thiểu, ghi một dòng trỏ tới `s07-02b`: "xem chèn 31 ở Bài 12.9".
- **Bảng `s03-13`:**
  - Ghi đơn vị: "4 **khóa** → 2 + 2", "5 **con** → 3 + 2".
  - Thêm dòng: "⌈(n+1)/2⌉ con bên trái, nên khóa thứ ⌈(n+1)/2⌉ được chuyển lên (`s03-10`)". Dòng này giải đáp việc một biểu thức mang hai nghĩa.
  - Thêm câu "mỗi lần lan truyền đi lên một mức, nên muộn nhất dừng ở gốc".

### Ưu tiên 6. Hoàn tất trang chiều cao (`s03-04`)

- **Nhãn hai vế** của dòng mới: "đếm chặt: h_i ≤ 3" và "định lý (đã nới, dòng cuối `s03-04b`): h_i ≤ 4". Bỏ phần "n = 4, N = 12:" bị lặp ở đầu dòng.
- **Đặt tên N_max(h) = n^{h−1}(n − 1).** Ghi nhãn "số lá tối đa" dưới 100² và "khóa mỗi lá tối đa" dưới 99. Khi đó 7 600 < 10⁴ ở `s03-07` và 12 < 14 ở `s03-14` dùng lại cùng một công cụ đã có tên.
- **Một khung so sánh nhỏ:**
  - Chỉ mục tĩnh xếp kín: 100 · 100 · 100 = 10⁶, nên 3 mức đủ.
  - B+-Tree 3 mức đầy nhất: 100² · 99 < 10⁶, nên cần 4 mức.
  - Câu kết: "trả một mức và chỗ trống trong nút để chèn không bao giờ cần khối tràn chỉ mục."

---

## IV. Góp ý nhỏ theo trang

- **`s03-01`:** câu hỏi nằm trên trang chỉ mục **tĩnh**, nên dễ hiểu nhầm rằng chỉ mục nhiều mức là câu trả lời. Thêm "(trả lời ở cuối mạch)", hoặc chuyển câu hỏi sang `s03-01b`.
- **`s03-02`:** thêm "khóa trong lá xếp tăng; lá nối theo thứ tự" và "K₀ = −∞, K_p = +∞".
- **`s03-03`:** đổi nhãn "lá kế" thành "lá kế (dùng khi tìm khoảng)".
- **`s03-05`:** đặt cạnh phản ví dụ n = 3 một cây n = 4 cùng hình dạng, mỗi lá 2 ô (ít nhất 8 khóa). Chỉ làm nổi số ô trong mỗi lá.
- **`s03-06`:** nhãn (a) "lá chứa El Said" đang đặt cạnh gốc; nên dời xuống cạnh lá Einstein, El Said.
- **`s03-09`:** dùng khuôn ba khung như `s03-12`: lá tạm 4 khóa → tách 2 | 2 → chép Califieri. Ghi một dòng "bản ghi Adams: khối còn chỗ hoặc khối tràn; lá trỏ thẳng tới đó". Dòng này chuẩn bị luôn cho Ưu tiên 1.
- **Ký hiệu cả mạch:** chọn một quy ước, ví dụ viền cam là mới, nét đứt là tạm hoặc chờ chèn, ô xám nhạt là trống. Áp dụng cho `s03-01b`, `s03-09`, `s03-12`, `s03-14`.
- **`s03-14`:** thêm một dải nhỏ so sánh đường tìm Katz trước (Mozart → Einstein | Gold → lá) và sau (Gold | Mozart → Kim → lá). Ghi "đường đổi nút, không đổi độ dài".

---

## V. Chấm điểm

Mức tăng nhỏ, đến từ `s03-04` (sinh viên nay tự giải thích được 3 so với 4) và từ nhãn lá dày cùng nhãn Verdi. Ba tiêu chí có điều kiện vẫn dưới 9, vì mục Kể lại như sinh viên còn 7 chỗ không rút ra được từ trang chiếu:

- Ý 1 hổng ở ca Verdi (mã hay tên, con trỏ tới khối tràn) và ở mốc 10 ms.
- Ý 2 hổng ở tìm khoảng và tạo gốc mới.
- Ý 3 hổng ở `s03-07` và `s03-08`.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,7 |
| Hiểu trực quan thuật toán | 8,8 |
| Mạch dẫn dắt | 8,8 |
| Trực quan hóa | 9,0 |
| Liên kết ví dụ–toán | 8,9 |
| Cân bằng trực giác–chứng minh | 9,5 |
| Từ lý thuyết đến thuật toán | 9,3 |
