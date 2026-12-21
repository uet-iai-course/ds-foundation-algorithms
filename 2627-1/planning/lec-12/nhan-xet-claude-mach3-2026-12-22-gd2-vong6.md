# Nhận xét của Claude CLI (thay Codex): mạch 3 "Chỉ mục có thứ tự và B+-Tree", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `fe77637`; 17 trang (lec12-s03-00, lec12-s03-01, lec12-s03-01b, lec12-s03-03, lec12-s03-02, lec12-s03-04b, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11, lec12-s03-12, lec12-s03-13, lec12-s03-14).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-22-gd2-vong5.md`.
- Điểm: Ý đồ của mạch 8,8; Hiểu trực quan thuật toán 8,9; Mạch dẫn dắt 9,0; Trực quan hóa 9,1; Liên kết ví dụ–toán 8,9; Cân bằng trực giác–chứng minh 9,5; Từ lý thuyết đến thuật toán 9,4. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Tôi đã đọc lần lượt 17 ảnh trong `trang/`, rồi đối chiếu với `mach.md`, `cac-mach-khac.md` và `nhan-xet-truoc.md`. `mach.md` không có dấu ⟨bấm k⟩, nên tôi nhận xét theo trạng thái cuối của từng trang.

**Những gì đã đổi so với bản được nhận xét lần trước:**

| Trang | Thay đổi |
|---|---|
| lec12-s03-06 | Thêm dòng chữ "Tìm [lb, ub]: xuống lá với v = lb, đi ngang tới khóa > ub". Cạnh Einstein\|Gold → lá [Gold, Katz, Kim] đã làm mờ. Nhãn xếp lại theo thứ tự đi: (a) trên lá đầu, (b) "hết lá, sang kế" trên mũi tên ngang, (c) "> Kim: dừng" trên lá cuối. Einstein bị gạch ngang, kèm nhãn "bỏ khóa trước El Said". |
| lec12-s03-14 | Nhãn đổi thành "+ Verdi (32222): 3 khóa", nối tên với mã. Câu kết mới: "lá trỏ thẳng cả bản ghi ở khối tràn; khối chỉ mục không cần khối tràn". |
| lec12-s03-03 | Nhãn lá đổi thành "một mục mỗi khóa / như chỉ mục dày". |
| lec12-s03-01b | Thêm dòng đầu: "Chèn nhiều lần: khối chỉ mục cũng đầy, phải thêm khối tràn." |
| lec12-s03-09 | Ô Adams nét đứt đã dời xuống ngang hàng lá, có mũi tên chỉ vào lá [Brandt, Califieri, Crick]. Nó không còn trông như một ô khóa của cha. |

Các trang lec12-s03-01, -02, -04b, -04, -05, -07, -08, -10, -11, -12, -13 không có thay đổi mà tôi nhận ra.

So với ba vòng trước, vòng này thay đổi thật hơn. Thuật toán tìm khoảng đã kể lại được từ chữ, và vòng Verdi đã khép bằng lời. Ba lỗ hổng lớn vẫn còn nguyên: mốc 10 ms ở lec12-s03-07, trang chi phí khoảng lec12-s03-08, và chưa có lần tạo gốc mới cụ thể nào.

---

## I. Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 2, em thấy tìm nhị phân trên `takes` mất 36,9 ms, vượt ngân sách 10 ms, tức tối đa 2 khối rời. Em cũng thấy bản ghi 32222 nằm ở khối tràn thì bị tìm sót. Phần này đi tìm một chỉ mục vừa **đọc ít khối** vừa **tự cập nhật khi chèn**.

Mạch đi như sau:
- chỉ mục nhiều mức: đọc 3 khối thay cho 14 (lec12-s03-01);
- chỉ mục thưa tĩnh không đổi khi chèn nên sót 32222 (lec12-s03-01b);
- B+-Tree: cấu trúc, cận chiều cao, tìm điểm và tìm khoảng, chi phí, chèn bằng tách nút;
- trang kết: sau hai lần chèn, lá vẫn ở mức 3, và Verdi (32222) có mục riêng ở lá, trỏ thẳng tới bản ghi nên không bị sót (lec12-s03-14).

**Không rút ra được từ trang chiếu:**
- **B+-Tree đứng ở đâu so với 10 ms** (lec12-s03-07). Chuỗi "10 < 20,5 < 36,9 < 44" không có nhãn. Em đoán 20,5 ms vẫn vượt ngân sách, nhưng trang không nói điều đó nghĩa là gì và sẽ chữa ở đâu (giữ ba mức trên trong bộ nhớ, như làn "2 khối rời" ở lec12-s01-04b).
- **Vì sao chấp nhận thêm một mức** (lec12-s03-01, lec12-s03-04). Chỉ mục tĩnh cần 3 mức cho 10⁶ khóa, B+-Tree bậc 100 cần 4. Trang không nói thêm một mức thì đổi lại được gì.

### 2. Các phương pháp và thuật toán

**2.1. Chỉ mục nhiều mức (lec12-s03-01).** *Đủ.*
- Ý tưởng: lập chỉ mục thưa cho chính chỉ mục, để mỗi mức chỉ đọc một khối.
- Cách chạy: các mức có 1 khối, 100 khối, rồi 10 000 khối chỉ mục dày. Ở mỗi khối, em chọn mốc lớn nhất không vượt khóa cần tìm. Khung phóng minh họa: tìm 58583 thì chọn mốc 45565, đọc khối 3.
- Khác tìm nhị phân: mỗi lần đọc chọn 1 trong 100 nhánh chứ không phải 1 trong 2, nên chỉ đọc 3 khối thay cho 14.

**2.2. Chỉ mục thưa khi chèn (lec12-s03-01b).** *Hình đủ; dòng mới gây lẫn.*
- Cách chạy: 32222 thuộc khoảng của mốc 22222 nên phải vào khối 2. Khối 2 đầy, bản ghi vào khối tràn cuối tệp, chỉ mục giữ nguyên. Khi tìm, mục (22222, 2) dẫn tới khối 2 và không thấy 32222.
- Dòng mới "khối chỉ mục cũng đầy, phải thêm khối tràn" đặt ngay trên một hình mà chỉ mục **không đổi**, và khối tràn trong hình là khối tràn **dữ liệu**. Em không biết dòng này nói về phương án nào.
- **Không rút ra được từ trang chiếu** (lec12-s03-01b): nếu sửa chỉ mục thì đường tìm dài thêm bao nhiêu. Đây là vế "đường tìm vẫn ngắn" của câu hỏi ở lec12-s03-01.

**2.3. Cấu trúc B+-Tree (lec12-s03-03, lec12-s03-02).** *Đủ.*
- Ý tưởng: chỉ mục nhiều mức chừa chỗ trống trong mỗi nút, nhưng mỗi nút (trừ gốc) đầy ít nhất khoảng một nửa. Mọi lá cùng mức, lá có một mục cho mỗi khóa như chỉ mục dày và trỏ thẳng bản ghi, các lá nối thành chuỗi.
- Khung phóng của nút Einstein|Gold cho ba khoảng: < Einstein; [Einstein, Gold); [Gold, Mozart).
- Khác chỉ mục tĩnh: chỉ mục tĩnh xếp kín, không có luật độ đầy.
- Còn thiếu:
  - chưa nói khóa trong lá xếp tăng;
  - K₀ = −∞ và K_p = +∞ phải đợi tới lec12-s03-06;
  - chưa nói nhãn "lá kế" dùng để làm gì.

**2.4. Đếm cây ít khóa nhất để chặn chiều cao (lec12-s03-04b, -04, -05).** *Đủ.*
- Cây gầy nhất cao 2, 3, 4 chứa 4, 8, 16 khóa, và mỗi lần thêm một mức thì số khóa tối thiểu gấp đôi. Vì 12 < 16, cây giảng viên cao không quá 3.
- Tổng quát hóa: thay 2 bằng ⌈n/2⌉ rồi lấy log.
- Chiều ngược lại dùng cây béo nhất: cây 3 mức bậc 100 chứa nhiều nhất 990 000 khóa, ít hơn 10⁶, nên cần 4 mức.
- Với n = 3, mỗi lá chỉ cần 1 khóa nên cận sai. Phản ví dụ 4 khóa cao 3 mức minh họa điều đó.
- Chỗ gợn: hai vế "h_i ≤ 3" và "h_i ≤ 4" trên cùng một dòng chưa có nhãn "đếm chặt" và "định lý".

**2.5. Tìm một khóa (lec12-s03-03, -06, -07).** *Đủ.*
- Ví dụ Katz:
  1. Katz < Mozart, nên đi nhánh trái.
  2. Gold ≤ Katz, nên đi nhánh 3.
  3. Thấy Katz ở lá.
  4. Theo con trỏ tới khối 3.
- Dòng bất biến "v, nếu có, nằm dưới nút đang xét" lý giải vì sao đúng, nhưng vẫn nằm ở trang chi phí lec12-s03-07 chứ không cạnh quy tắc chọn con.

**2.6. Tìm một khoảng (lec12-s03-06).** *Nay kể lại được; mục lớn nhất đã khép trong vòng này.*
- Ý tưởng: đi xuống một lần tới lá đầu, rồi chỉ đi ngang theo con trỏ lá kế.
- Cách chạy với [El Said, Kim]:
  1. Đi xuống theo El Said tới lá [Einstein, El Said]. Bỏ Einstein, lấy El Said.
  2. Hết lá, sang lá kế, lấy Gold, Katz, Kim.
  3. Sang lá [Mozart, Singh]: Mozart > Kim nên dừng.
- Hình nay chỉ còn một đường đi xuống đậm và hai mũi tên ngang. Nhãn "lá đầu / lá giữa / lá cuối" khớp với (1)(2)(3) ở lec12-s03-08, rất tốt.
- **Không rút ra được từ trang chiếu** (lec12-s03-06):
  - Nếu lb không có trong cây thì sao? Dòng "Tìm điểm, tới lá: trả con trỏ hoặc không có" khiến em nghĩ phải dừng. Nhãn (a) ghi "lá **chứa** El Said".
  - Hết chuỗi lá mà chưa gặp khóa > ub thì làm gì?

**2.7. Chèn có tách lá (lec12-s03-09, -10).** *Đủ.*
- Ví dụ Adams:
  1. Lá [Brandt, Califieri, Crick] nhận Adams, thành 4 khóa, vượt 3.
  2. Tách thành [Adams, Brandt] và [Califieri, Crick].
  3. **Chép** Califieri lên cha. Cha có 4/4 con, đầy nhưng không tràn, nên dừng.
- Ô Adams nay đặt đúng cạnh lá. Lá tạm 4 khóa vẫn chỉ có trong chữ, chưa có trong hình.

**2.8. Tách nút trong (lec12-s03-11, -12).** *Đủ; phần mạnh nhất của mạch.*
- Câu hỏi trắc nghiệm buộc em dự đoán trước. Ba khung trả lời từng bước:
  1. Lá tạm 4 khóa tách 2 | 2, chép Kim lên.
  2. Cha tạm có 5 con, nhiều hơn 4, nên tràn. Chia 3 | 2.
  3. Gold **rời** nút trong, lên gốc.

**2.9. Tạo gốc mới (lec12-s03-10, -13).**
- Lưu đồ cho em biết: nếu nút vừa tách là gốc thì tạo gốc mới 2 con, mọi lá xuống thêm một mức.
- **Không rút ra được từ trang chiếu** (lec12-s03-10): mạch không có lần tạo gốc mới cụ thể nào. Ý "cây chỉ cao lên ở gốc, nên lá luôn cùng mức" vẫn chỉ là chữ trong bảng lec12-s03-13. Lần chèn 31 ở lec12-s07-02b có đúng ví dụ này, nhưng trang không trỏ tới đó.

**2.10. Kiểm lại sau chèn (lec12-s03-14).** *Gần đủ.*
- Đường tìm Katz: gốc [Gold | Mozart] đi nhánh giữa, nút Kim đi trái, tới lá [Gold, Katz], rồi khối 3. Cả đường đọc 4 khối, 16,4 ms. Phép kẹp 12 < 14 < 16 cho thấy cây cao đúng 3.
- Verdi (32222) vào lá [Srinivasan, Wu], thành 3 khóa, không tách. Theo câu kết, lá trỏ thẳng tới bản ghi kể cả ở khối tràn, nên không sót. Em đã tự kể được ý này.
- Còn vướng (lec12-s03-14):
  - Hình không vẽ ô Verdi, cũng không vẽ khối tràn, nên câu kết nói về một thứ không có trên hình.
  - Cột trái tính với N = 14, còn "N = 15 < 16" nằm dưới vạch "dữ liệu", như thể nó đếm bản ghi chứ không đếm khóa ở lá.
  - Bài toán ở lec12-s03-01b là tìm theo **mã**, còn cây ở đây theo **tên**. Nhãn "(32222)" đã nối hai thứ, nhưng chưa có câu nào nói "cây trên mã cũng vậy".

### 3. Các công thức chính

| # | Trang | Công thức | Kể lại bằng lời | Mức |
|---|---|---|---|---|
| 3.1 | lec12-s03-01 | ⌊log₂10⁴⌋ + 1 = 14 > 3 | Chỉ mục dày có 10⁴ khối, mỗi lần đọc bỏ một nửa; dãy 10 000 → … → 1 là số khối còn xét trước mỗi lần đọc. So với 3 lần đọc của chỉ mục nhiều mức | đủ |
| 3.2 | lec12-s03-02 | ⌈(n−1)/2⌉…n−1 khóa; ⌈n/2⌉…n con; [K_{j−1}, K_j) | Mỗi nút (trừ gốc) đầy ít nhất khoảng một nửa; cây con P_j giữ một khoảng khóa | đủ |
| 3.3 | lec12-s03-04b | N_min = 2 · 2^{h_i−2} · 2 = 2^{h_i} | (1) số con của gốc, (2) số lá dưới mỗi con (nhánh tô đậm), (3) số khóa mỗi lá; dòng cuối nới về δ^{h_i−1} để dùng cho định lý | đủ |
| 3.4 | lec12-s03-04 | h_i ≤ ⌈log_{⌈n/2⌉} N⌉; 100² · 99 < 10⁶ | Cơ số là số nhánh tối thiểu, log đổi số khóa ra số mức. 100² là số lá tối đa của cây 3 mức nhưng không có nhãn; chỉ 99 có nhãn (n − 1). Hai vế ≤ 3 và ≤ 4 không có nhãn | gần đủ |
| 3.5 | lec12-s03-05 | N ≥ 2δ^{h_i−2}⌈(n−1)/2⌉ > δ^{h_i−1} | Số lá tối thiểu nhân số khóa tối thiểu mỗi lá. Điều kiện 2⌈(n−1)/2⌉ > δ cho phép gộp; với n = 3 hai vế bằng nhau nên cận sai | đủ |
| 3.6 | lec12-s03-06 | K_{j−1} ≤ v < K_j | Mốc trái không vượt v, mốc phải lớn hơn v; ±∞ cho hai nhánh biên | đủ |
| 3.7 | lec12-s03-07 | (h_i + 1)(t_S + t_T); 20² · 19 < 10⁴ | Mỗi mức một lần định vị và truyền, cộng một khối bản ghi; `takes` bậc 20 cần 4 mức, 20,5 ms. **Không rút ra được từ trang chiếu** (lec12-s03-07): ý nghĩa của "10 < 20,5 < 36,9 < 44" | thiếu |
| 3.8 | lec12-s03-08 | h_i + ⌊m/⌈(n−1)/2⌉⌋ + 1; 5 · 4,1 + T₍₄₎ ≤ 36,9 | Gốc tới lá đầu, số lá giữa tối đa, lá cuối; thực tế 5, cận 6. **Không rút ra được từ trang chiếu** (lec12-s03-08), xem I.4 số 2 | thiếu |
| 3.9 | lec12-s03-12 | (3−1) + 1 + (2−1) = 4 | Nhóm trái 3 con cần 2 mốc, Gold đứng giữa, nhóm phải 2 con cần 1 mốc | đủ |
| 3.10 | lec12-s03-13 | ⌈n/2⌉, ⌈(n−1)/2⌉; ⌈(n+1)/2⌉, ⌈n/2⌉ | Lá chia 2 \| 2 **khóa**, nút trong chia 3 \| 2 **con**, nhưng bảng không ghi đơn vị. Cùng biểu thức ⌈(n+1)/2⌉ ở lec12-s03-10 lại chỉ **thứ tự khóa** được chuyển lên | gần đủ |
| 3.11 | lec12-s03-14 | N_max(2) = 4·3 = 12 < 14 < 16 = N_min(4) | Cây 2 mức đầy nhất chứa 12 khóa, cây 4 mức gầy nhất cần 16, nên cây cao đúng 3. N_max chưa từng được đặt tên; N = 15 không nằm trong chuỗi này | gần đủ |

Ba điểm vướng ở hàng 3.8:
- Ngoặc "2" gom El Said và Gold vào cùng khối 2, tức chỉ có 3 khối, vậy mà vẫn tính 4 · 4,1.
- Chỉ mục phân cụm thì b bằng bao nhiêu?
- 36,9 ms trùng với thời gian tìm nhị phân **một** khóa thì có ý gì?

Thêm một chỗ dễ lẫn: 20,5 ở đây là 5 nút của cây giảng viên, còn ở lec12-s03-07 là truy vấn điểm trên `takes`.

### 4. Tổng hợp những chỗ "không rút ra được từ trang chiếu"

| # | Trang | Nội dung | So với lần trước |
|---|---|---|---|
| 1 | lec12-s03-07 | "10 < 20,5": vẫn vượt ngân sách, rồi sao | giữ nguyên |
| 2 | lec12-s03-08 | khối 2 dùng chung; giá trị b; ý nghĩa của 36,9 | giữ nguyên |
| 3 | lec12-s03-10 | một lần tạo gốc mới cụ thể | giữ nguyên |
| 4 | lec12-s03-01b, lec12-s03-04 | giá của việc sửa chỉ mục tĩnh; 3 mức so với 4 mức | thu hẹp một phần, dòng mới còn mơ hồ |
| 5 | lec12-s03-06 | lb không có trong cây; hết chuỗi lá | **thu hẹp mạnh**: phần chính đã có chữ |
| 6 | lec12-s03-14 | Verdi chưa vẽ; N = 14 hay 15 | **thu hẹp mạnh**: câu kết đã nói ý chính |

---

## II. Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Ưu tiên 1: sửa câu kết trang cuối | lec12-s03-14 | **Đã làm, tốt** | "lá trỏ thẳng cả bản ghi ở khối tràn" là đúng mảnh then chốt. Vế "khối chỉ mục không cần khối tràn" còn thiếu lý do ("vì nút đầy thì tách") |
| Ưu tiên 1: nói rõ mã và tên | lec12-s03-14 | **Một phần, hiệu quả** | Nhãn "(32222)" nối tên Verdi với mã trong bài toán. Chưa có câu "cây trên mã cũng vậy" |
| Ưu tiên 1: vẽ ô Verdi, con trỏ tới khối tràn, đường tìm | lec12-s03-14 | Chưa làm | Câu kết nói về một khối tràn không có trên hình |
| Ưu tiên 1: chuyển N = 15 < 16 lên cột trái | lec12-s03-14 | Chưa làm | Nhãn vẫn nằm dưới vạch "dữ liệu" |
| Ưu tiên 1: nhãn lá "như chỉ mục dày" | lec12-s03-03 | **Đã làm** | |
| Ưu tiên 6: dòng "thêm mục vào chỉ mục tĩnh thì sao" | lec12-s03-01b | **Một phần** | Có dòng mới, nhưng không nói đó là phương án "nếu sửa chỉ mục", không nói đường tìm dài thêm, và đứng trên một hình mô tả phương án ngược lại |
| Ưu tiên 2: tìm khoảng bằng chữ | lec12-s03-06 | **Đã làm, gọn** | Một dòng đủ để kể lại. Chưa có Đầu vào/Đầu ra, chưa xử lý lb vắng mặt, chưa xử lý hết chuỗi lá |
| Ưu tiên 2: làm mờ cạnh, xếp lại nhãn a–b–c | lec12-s03-06 | **Đã làm, tốt** | |
| Ưu tiên 2: chuyển dòng bất biến sang trang tìm | lec12-s03-06 | Chưa làm | |
| Ưu tiên 3: nhãn chuỗi so sánh, câu về ngân sách | lec12-s03-07 | Chưa làm | |
| Ưu tiên 4: khối dùng chung, b, ý nghĩa 36,9, đổi (1)…(4) | lec12-s03-08 | Chưa làm | |
| Ưu tiên 5: ví dụ tạo gốc mới; đơn vị trong bảng | lec12-s03-10, -13 | Chưa làm | |
| Ưu tiên 6: nhãn đếm chặt/định lý; tên N_max; 3 mức so với 4 mức | lec12-s03-04 | Chưa làm | |
| Góp ý nhỏ: dời ô Adams | lec12-s03-09 | **Đã làm** | |
| Góp ý nhỏ khác: câu hỏi ở -01; K₀ và khóa xếp tăng ở -02; "lá kế (dùng khi tìm khoảng)"; cây n = 4 cạnh phản ví dụ; quy ước nét đứt; so sánh đường Katz | nhiều trang | Chưa làm | Nét đứt nay thêm một nghĩa nữa: ô Mozart ở lec12-s03-06 |

**Nhận định chung.** Vòng này sửa đúng hai mục ưu tiên cao nhất ở mức chữ: tìm khoảng và câu kết Verdi. Sinh viên giờ kể lại được cả hai. Phần hình của hai mục này vẫn chưa xong. Các ưu tiên 3, 4, 5 chưa được động tới; đó là các trang chi phí và trang tạo gốc mới.

---

## III. Những điểm cần sửa trước hết

### Ưu tiên 1. Nối B+-Tree với mốc 10 ms (lec12-s03-07; I.4 số 1)

Đây là lỗ hổng lớn nhất còn lại về ý đồ. Bài mở đầu bằng ngân sách 10 ms, nhưng trang chi phí của B+-Tree không nói đã đạt hay chưa.

**Bản tối thiểu, hai sửa đổi:**
1. Ghi nhãn nhỏ dưới bốn số: "10 (ngân sách) < 20,5 (B+-Tree, đệm rỗng) < 36,9 (nhị phân) < 44 (quét)".
2. Thêm một câu: "Đệm rỗng vẫn vượt 10 ms; giữ ba mức trên trong bộ nhớ thì chỉ còn đọc lá và khối bản ghi: 2 · 4,1 = 8,2 ms ≤ 10 (mạch 6)."

**Bản đầy đủ:** thêm một dải 5 ô ngang (gốc, nút trong, nút trong, lá, khối bản ghi). Ba ô đầu nằm trong ngoặc nét đứt ghi "trong bộ nhớ", và hai ô cuối tô đậm, ghi "2 khối rời = 8,2 ms". Dải này trùng với hình bên phải ở lec12-s06-03b, nên sinh viên sẽ nhận ra khi tới đó.

### Ưu tiên 2. Trang chi phí khoảng (lec12-s03-08; I.4 số 2)

**Bản tối thiểu, hai dòng:**
1. Sau dòng T₍₄₎, thêm: "Cận ≤ m khối, mỗi khóa một khối. Ở đây El Said, Gold cùng khối 2 nên thực tế đọc 3 khối, 12,3 ms."
   - Ngoặc "2" hiện đã cho thấy khối dùng chung, nên nếu thiếu dòng này, phép tính 4 · 4,1 trông như sai.
2. Thêm dòng kết: "36,9 ms cho 4 bản ghi, bằng tìm nhị phân **một** bản ghi. Mỗi khóa khớp thêm 4,1 ms, nên m lớn thì quét (44 ms) thắng (lec12-s06-03: m ≤ 6)."

**Sửa thêm:**
- Ghi "5 khối chỉ mục" dưới 5 · 4,1, để không lẫn với 20,5 ms của `takes` ở lec12-s03-07.
- Trong bảng phân cụm, thêm một ví dụ b. Chẳng hạn: "tệp xếp theo tên: 4 khóa khớp nằm trong 2 khối, b = 2 → 4 + 0,2 = 4,2 ms."

### Ưu tiên 3. Một lần tạo gốc mới cụ thể (lec12-s03-10, -13; I.4 số 3)

**Bản tối thiểu:** cạnh nhánh "có" của lưu đồ, thêm một hình nhỏ ba hàng:
1. Gốc đồng thời là lá [Brandt, Crick, Katz].
2. Chèn Gold, được lá tạm [Brandt, Crick, Gold, Katz].
3. Tách thành [Brandt, Crick] và [Gold, Katz]; gốc mới [Gold] có 2 con.

Ngoặc bên phải ghi "h_i: 1 → 2, mọi lá cùng xuống một mức". Nếu không đủ chỗ, tối thiểu ghi "ví dụ: chèn 31, lec12-s07-02b". Hình ở lec12-s07-02b đã có ngoặc "cao thêm 1".

**Bảng lec12-s03-13:**
- Ghi đơn vị: "4 **khóa** → 2 + 2" và "5 **con** → 3 + 2".
- Thêm dòng "⌈(n+1)/2⌉ con bên trái, nên khóa thứ ⌈(n+1)/2⌉ lên cha". Dòng này nối hai nghĩa của cùng một biểu thức ở lec12-s03-10 và lec12-s03-13.

### Ưu tiên 4. Hoàn tất phần hình của vòng Verdi (lec12-s03-14; I.4 số 6)

1. **Hình:** đổi lá cuối thành [Srinivasan, **Verdi**, Wu], ô Verdi viền đậm. Từ ô Verdi kẻ một mũi tên qua vạch "chỉ mục / dữ liệu", tới ô "khối tràn: Verdi 32222", tô nhạt đúng như ở lec12-s03-01b. Khi đó câu kết chỉ được vào một thứ có trên hình.
2. **Cột trái:** dưới dòng 14 < 16, thêm "+ Verdi: N = 15 < 16 = N_min(4), vẫn h_i = 3". Bỏ nhãn N = 15 khỏi tầng dữ liệu.
3. **Câu kết:** nối thêm lý do: "…; nút đầy thì tách, nên khối chỉ mục không cần khối tràn."
4. **Một câu dưới hình:** "Cây theo mã cũng vậy: lá có mục 32222 giữa 22222 và 32343."

### Ưu tiên 5. Dòng mới ở lec12-s03-01b và lý do của mức thứ tư (I.4 số 4)

**lec12-s03-01b.** Viết lại dòng đầu thành hai phương án đối lập, đặt quanh hình:
- Dưới hình (phương án không sửa chỉ mục, như hình): "Không sửa chỉ mục → tìm 32222 sót."
- Thêm dòng: "Sửa chỉ mục → thêm (32222, tràn), khối chỉ mục đầy cũng phải tràn: mỗi lần tràn, đường tìm thêm 1 khối."
- Có thể thêm vào hình một ô nhạt gắn bên phải khối chỉ mục, ghi "(32222, tràn) · +1 lần đọc".

Hai dòng này trả lời đủ hai vế của câu hỏi ở lec12-s03-01 ("tự cập nhật", "đường tìm vẫn ngắn"). Chúng cũng nói rõ "khối tràn" là khối dữ liệu hay khối chỉ mục.

**lec12-s03-04.** Thêm một dòng: "Chỉ mục tĩnh xếp kín: 100³ = 10⁶, 3 mức đủ. B+-Tree chừa chỗ trống nên cần 4 mức, đổi lại chèn không bao giờ cần khối tràn chỉ mục."

Kèm theo, sửa ba chỗ nhỏ:
- ghi nhãn hai vế "đếm chặt: h_i ≤ 3" và "định lý (đã nới): h_i ≤ 4";
- ghi "số lá tối đa" dưới 100²;
- đặt tên N_max(h) = n^{h−1}(n − 1), để lec12-s03-07 và lec12-s03-14 dùng lại.

### Ưu tiên 6. Hai trường hợp biên của tìm khoảng (lec12-s03-06; I.4 số 5)

- Đổi nhãn (a) thành "lá **có thể** chứa El Said".
- Thêm vào dòng chữ: "…đi ngang tới khóa > ub **hoặc hết lá**; lb không có vẫn đi tiếp".
- Đổi dòng tìm điểm thành "Tìm điểm: tới lá; có v thì trả con trỏ, không thì báo không có."
- Chuyển dòng "Bất biến" từ lec12-s03-07 sang đây, đặt cạnh K_{j−1} ≤ v < K_j.

---

## IV. Góp ý nhỏ theo trang

- **lec12-s03-01:** câu hỏi đặt trên trang chỉ mục tĩnh, nên dễ hiểu nhầm rằng chỉ mục nhiều mức là câu trả lời. Thêm "(trả lời: B+-Tree)" hoặc chuyển câu hỏi sang lec12-s03-01b.
- **lec12-s03-02:** thêm "khóa trong lá xếp tăng" và "K₀ = −∞, K_p = +∞".
- **lec12-s03-03:** đổi "lá kế" thành "lá kế (dùng khi tìm khoảng, lec12-s03-06)".
- **lec12-s03-05:** đặt cạnh phản ví dụ n = 3 một cây n = 4 cùng hình dạng, mỗi lá 2 ô, ít nhất 8 khóa.
- **lec12-s03-06:** Einstein (bị bỏ) được gạch ngang, còn Mozart (đọc rồi dừng) lại vẽ nét đứt. Nên dùng cùng một kiểu "đọc nhưng không lấy" cho cả hai, ví dụ chữ xám kèm dấu ✗.
- **Quy ước nét đứt cả mạch:** nét đứt hiện mang bốn nghĩa:
  - khóa chờ chèn (Adams, Lamport);
  - nút mới (Kim ở lec12-s03-12);
  - ô trống trong lá;
  - khóa vượt ub (Mozart ở lec12-s03-06).

  Đề xuất quy ước: viền đậm cho mới, nét đứt cho chờ chèn hoặc tạm, ô xám nhạt cho trống.
- **lec12-s03-09:** dùng khuôn ba khung như lec12-s03-12: lá tạm 4 khóa → tách 2 | 2 → chép Califieri.
- **lec12-s03-14:** thêm một dải nhỏ so sánh đường tìm Katz:
  - trước: Mozart → Einstein|Gold → lá;
  - sau: Gold|Mozart → Kim → lá;
  - nhãn: "đường đổi nút, không đổi độ dài".

---

## V. Chấm điểm

Vòng này tiến bộ rõ ở hai chỗ:
- Tìm khoảng giờ đọc được từ chữ, và hình chỉ còn một đường đi xuống.
- Câu kết ở trang cuối, cùng nhãn "(32222)", đã khép ý chính của bài toán mở đầu.

Nhờ vậy, Mạch dẫn dắt, Trực quan hóa và Từ lý thuyết đến thuật toán tăng nhẹ.

Mục Kể lại như sinh viên vẫn còn chỗ "không rút ra được từ trang chiếu", nên ba tiêu chí có điều kiện vẫn dưới 9:
- Ý 1 hổng ở mốc 10 ms (lec12-s03-07).
- Ý 2 hổng ở tạo gốc mới (lec12-s03-10) và hai trường hợp biên của tìm khoảng.
- Ý 3 hổng ở lec12-s03-07 và lec12-s03-08.

Phần cận chiều cao (lec12-s03-04b tới -05) và phần tách nút (lec12-s03-11, -12) vẫn là điểm mạnh của mạch.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,8 |
| Hiểu trực quan thuật toán | 8,9 |
| Mạch dẫn dắt | 9,0 |
| Trực quan hóa | 9,1 |
| Liên kết ví dụ–toán | 8,9 |
| Cân bằng trực giác–chứng minh | 9,5 |
| Từ lý thuyết đến thuật toán | 9,4 |
