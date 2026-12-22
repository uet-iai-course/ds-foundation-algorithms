# Nhận xét của Claude CLI (thay Codex): mạch 2 "Tìm bản ghi theo khóa trên đĩa và B+-Tree", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `5d4c169` cộng thay đổi chưa commit; 19 trang (lec12-s02-00, lec12-s02-01, lec12-s02-02, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07, lec12-s02-08, lec12-s02-09, lec12-s02-10, lec12-s02-11, lec12-s02-12, lec12-s02-13, lec12-s02-14, lec12-s02-15, lec12-s02-16, lec12-s02-17, lec12-s02-18).
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tìm bản ghi theo khóa trên đĩa và B+-Tree" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/2

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 19 trang của phần này, đúng thứ tự trình chiếu (lec12-s02-00, lec12-s02-01, lec12-s02-02, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07, lec12-s02-08, lec12-s02-09, lec12-s02-10, lec12-s02-11, lec12-s02-12, lec12-s02-13, lec12-s02-14, lec12-s02-15, lec12-s02-16, lec12-s02-17, lec12-s02-18), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s02-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý: Mạch 2 — Tìm bản ghi theo khóa trên đĩa và B+-Tree (lec12-s02-00 … lec12-s02-18)

## Kể lại như sinh viên

*Tôi chỉ dựa vào ảnh và chữ trên 19 trang, cộng với những gì mạch 1 đã dạy: t_S, t_T, b_r, bảng takes 400 khối, ví dụ 76766, mục tiêu 10 ms.*

### 1. Ý đồ của phần này

Ta cần tìm bản ghi theo một khóa hoặc một khoảng khóa trong bảng `takes` nằm trên đĩa (400 khối), và bảng còn nhận thêm bản ghi. Quét cả bảng tốn 44 ms, tìm nhị phân tốn 36,9 ms. Mục tiêu là khoảng 10 ms mỗi truy vấn. Trang đầu chỉ ghi "tiến tới 10 ms"; con số 10 ms có từ 1000/100 ở lec12-s01-04b, còn trong mạch này **không rút ra được từ trang chiếu (lec12-s02-00)**.

Mạch đi từ bốn tính chất của đĩa và tệp: định vị đắt; tệp xếp theo khóa thì tìm nhị phân được; một khối chỉ mục chứa 100 mục nên mỗi lần đọc chọn một trong 100 nhánh; chèn làm tệp lệch thứ tự. Bốn tính chất này ghép lại thành B+-Tree. Sau đó mạch trình bày tìm một khóa, tìm khoảng, chèn có tách nút, chứng minh cận chiều cao và tính chi phí: đệm rỗng 20,5 ms, giữ ba mức trên trong bộ đệm thì 8,2 ms, dưới mục tiêu 10 ms.

### 2. Các phương pháp

**QUÉT (lec12-s02-02)**
- *Ý tưởng:* định vị một lần ở khối đầu rồi đọc liền mọi khối.
- *Từng bước:* định vị khối 1; lần lượt đọc từng khối và lấy các bản ghi thỏa điều kiện; nếu điều kiện là "khóa chính bằng v" thì dừng ngay khi đã thấy một bản ghi.
- *Vì sao giải được:* chỉ tốn một lần định vị, mà định vị là phần đắt (tính chất 1).
- *Khác cách khác:* đây là mốc so sánh.

**TÌM-NHỊ-PHÂN-KHỐI (lec12-s02-02, lec12-s02-03)**
- *Ý tưởng:* đọc khối giữa, so v với khóa nhỏ nhất và lớn nhất của khối, rồi bỏ cả nửa không chứa v.
- *Từng bước:* giữ một đoạn khối [lo, hi]. Mỗi vòng định vị và đọc khối giữa. Nếu v nằm trong khoảng khóa của khối đó thì tìm trong khối và kết thúc. Nếu v nhỏ hơn thì dời hi xuống, ngược lại dời lo lên.
- *Vì sao giải được:* số khối phải đọc giảm từ 400 xuống 9.
- *Khác QUÉT:* đọc ít khối hơn, nhưng mỗi khối tốn một lần định vị. Với 4 khối thì thua quét (12,3 > 4,4), với 400 khối thì thắng (36,9 < 44).
- Ví dụ chạy tay 76766 kể lại được hoàn toàn từ hình: vòng 1 đọc khối 2, vòng 2 đọc khối 3, vòng 3 đọc khối 4.

**Chỉ mục thưa và chỉ mục nhiều mức (lec12-s02-04)**
- *Ý tưởng:* làm chỉ mục cho chỉ mục. Mỗi khối chỉ mục chứa 100 mục, nên mỗi lần đọc thu hẹp phạm vi 100 lần thay vì 2 lần.
- *Từng bước:* trong khối chỉ mục, chọn mục có khóa lớn nhất ≤ v, đi theo con trỏ của mục đó xuống mức dưới, lặp lại cho tới khi tới tệp. Hình bên phải cho thấy bước này khi tìm 58583: mục (45565, 3) dẫn tới khối 3.
- *Vì sao giải được:* tệp 10⁶ bản ghi chỉ cần 3 mức, 12,3 ms, so với 14 lần đọc khi tìm nhị phân.
- *Khác tìm nhị phân:* phân nhánh 100 thay vì 2.
- *Kể lại không được:*
  - Vì sao mức đáy là chỉ mục **dày** còn hai mức trên là **thưa**: **không rút ra được từ trang chiếu (lec12-s02-04)**.
  - Vì sao đổi sang tệp 10⁶ bản ghi thay vì dùng `takes`: **không rút ra được từ trang chiếu (lec12-s02-04)**.
  - Chỉ mục nhiều mức được cập nhật thế nào khi chèn: **không rút ra được từ trang chiếu (lec12-s02-04, lec12-s02-05)**.

**Khối tràn (lec12-s02-05)**
- Đây không phải thuật toán mà là triệu chứng. Khối 2 đầy nên 32222 bị đưa vào khối tràn ở cuối tệp. Tìm 32222 phải đi theo con trỏ, tốn thêm một lần đọc rời. Chèn nhiều thì phải sắp lại tệp. Từ đó sinh nhu cầu tách nút.

**B+-Tree: TÌM, CHỌN-CON, TÌM-LÁ, TÌM-KHOẢNG (lec12-s02-06 … lec12-s02-09)**
- *Ý tưởng:* chỉ mục nhiều mức trong đó mỗi nút là một khối và có tới n con; các lá chứa mọi khóa và nối với nhau theo thứ tự.
- *Từng bước:* từ gốc, tại mỗi nút trong chọn con ứng với khoảng chứa v (khóa lớn nhất ≤ v), đọc nút con, lặp lại cho tới lá. Ở lá, nếu có khóa bằng v thì trả con trỏ bản ghi. Với truy vấn khoảng thì xuống lá của lb rồi đi dọc chuỗi lá, lấy các khóa ≥ lb và dừng khi gặp khóa > ub.
- *Vì sao giải được:* chỉ đọc một nút mỗi mức, cây thấp, nên ít lần định vị.
- *Khác chỉ mục nhiều mức:* cây tự tách nút khi đầy nên không cần sắp lại tệp, và lá nối nhau nên truy vấn khoảng không phải đi lại từ gốc.
- Ví dụ Katz (đường 1–2–3) và [El Said, Kim] (đường a–b–c–d) kể lại được từ hình.
- Định nghĩa h_i chỉ suy ra được qua nhãn "h_i = 3, 3 nút" (lec12-s02-06): trang không định nghĩa thẳng đây là số nút trên đường từ gốc tới lá.

**CHÈN, TÁCH-LÁ, TÁCH-NÚT-TRONG, TẠO-GỐC-MỚI (lec12-s02-10 … lec12-s02-12)**
- *Ý tưởng:* chèn vào lá; nút nào thừa một mục thì tách đôi và đẩy một khóa lên cha, lặp lại dọc đường đi lên.
- *Từng bước:* tìm lá như khi tìm kiếm và nhớ đường đi. Đặt v vào lá theo thứ tự. Nếu lá còn đủ chỗ thì ghi và dừng. Nếu thừa thì tách: lá cũ giữ nửa đầu, lá mới nhận nửa sau và được nối vào chuỗi lá; khóa đầu của lá mới được **chép** lên cha. Nếu cha thừa con trỏ thì tách cha: khóa giữa K_t được **chuyển** lên và rời khỏi nút. Nếu nút vừa tách là gốc thì tạo gốc mới có 2 con.
- *Vì sao giải được:* không cần khối tràn, mọi nút vẫn đầy ít nhất một nửa.
- Ví dụ Lamport (lec12-s02-12) kể lại được từng hàng.
- *Kể lại không được:*
  - Vì sao mọi lá luôn cùng mức: cây chỉ cao thêm khi tạo gốc mới. Trang chỉ có hai chữ "cùng mức" trong bảng lec12-s02-14. Chỉ suy ra được một phần, **chưa đủ rút ra từ trang chiếu (lec12-s02-10, lec12-s02-14)**.
  - Bước "Adams: tách lá" chỉ có trạng thái sau khi tách, sinh viên phải tự dựng lại (lec12-s02-12).

### 3. Các công thức chính

| Trang | Công thức | Kể lại bằng lời | Thiếu |
|---|---|---|---|
| s02-01 | 400·0,1 + 1·4 = 44; 400·0,1 + 400·4 = 1640; t_S + t_T = 41 t_T | Thời gian truyền 400 khối cộng với số lần định vị nhân 4 ms. Một lần đọc rời đắt bằng 41 lần truyền. | Nhãn (1), (2) trên thanh thời gian không có chú giải trên chính trang này. |
| s02-02 | t_S + b_r t_T | Một lần định vị cộng thời gian truyền mọi khối. | Không ghi đây là trường hợp xấu nhất. |
| s02-03 | (⌊log₂ b_r⌋ + 1)(t_S + t_T) | (1) số vòng chia đôi, (2) giá một lần đọc rời. Với 4 khối ra 12,3 > 4,4; với 400 khối ra 36,9 < 44. | Số 4,4 phải tự tính từ công thức QUÉT ở trang trước. |
| s02-04 | (⌊log₂ 10 000⌋ + 1)·4,1 = 57,4 > 3·4,1 | Tìm nhị phân trên 10 000 khối chỉ mục dày tốn 14 lần đọc; chỉ mục 3 mức tốn 3 lần đọc. | Vì sao so với tìm nhị phân trên chỉ mục dày chứ không trên tệp: **không rút ra được (lec12-s02-04)**. Không có công thức log₁₀₀ 10⁶ = 3. |
| s02-09 | 4·4,1 = 16,4 | 3 nút cộng 1 khối bản ghi. | — |
| s02-14 | ghi 1 tới 2h_i + 1 nút | — | Vì sao mỗi mức ghi 2 nút cộng 1 gốc mới: **không rút ra được (lec12-s02-14)**. |
| s02-15 | N ≥ 2·⌈n/2⌉^{h_i−2}·⌈(n−1)/2⌉ > ⌈n/2⌉^{h_i−1} | (1) gốc có ít nhất 2 con; (2) mỗi mức nút trong nhân số nhánh lên ít nhất ⌈n/2⌉; (3) mỗi lá có ít nhất ⌈(n−1)/2⌉ khóa. Tích là số khóa ít nhất. | Bước lấy log để ra h_i ≤ ⌈log N⌉, và vì sao dấu ">" cần n ≥ 4 trong khi định nghĩa chỉ cần n ≥ 3: **không rút ra được (lec12-s02-15)**. |
| s02-16 | h_i + 1; (h_i + 1)(t_S + t_T); 2(t_S + t_T); 1 + n + n² | Đọc mỗi mức một nút cộng một khối bản ghi. Giữ 3 mức trên trong bộ đệm thì chỉ còn đọc lá và bản ghi. Ba mức trên có tối đa 421 nút, vừa bộ đệm. | Vì sao `takes` lấy n = 20 trong khi lec12-s02-06 ghi "thực tế n ≈ 100": **không rút ra được (lec12-s02-16)**. |
| s02-17 | h_i + ⌊m/⌈(n−1)/2⌉⌋ + 1 | (1) đi từ gốc tới lá đầu; (2) các lá giữa, mỗi lá chứa ít nhất ⌈(n−1)/2⌉ khóa khớp; (3) lá cuối. Ví dụ ra 5 ≤ 6. | Ký hiệu b trong t_S + b t_T không được định nghĩa trên trang. Dòng `takes` (4 + m)·4,1 ≤ 44 bỏ số hạng (3) của chính công thức "đọc tối đa" vừa nêu: theo công thức thì phải là (5 + m) và ra m ≤ 5. **Không rút ra được (lec12-s02-17)**. |

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Vị trí | Nhận xét / lệch |
|---|---|---|
| Bài toán | lec12-s01-06 (mạch 1) | Mạch 2 không nhắc lại bài toán. Trang lec12-s02-00 chỉ nói "36,9 ms → 10 ms", không nêu đủ ba yêu cầu (một khóa, khoảng, chèn) và nguồn gốc 10 ms. **Lệch nhẹ.** |
| Ví dụ | lec12-s01-07/08; dùng lại ở lec12-s02-03 | Ổn. Tuy vậy lec12-s02-01 và lec12-s02-03 lặp gần nguyên số liệu của lec12-s01-06 và lec12-s01-08 (44 ms; 12,3 > 4,4). |
| Ứng dụng thực tế | lec12-s01-10 (mạch 1) | Mạch 2 không có câu nào về vai trò của B+-Tree trong hệ thật (chỉ mục khóa chính, kiểm trùng khi chèn, n ≈ 100). Trang ý tưởng lec12-s02-06 không nối lại với lec12-s01-10. **Lệch.** |
| Tính chất của bài toán | lec12-s02-01 … s02-05 | Đúng chỗ và dẫn dắt tốt. Nhưng tính chất 2 (lec12-s02-02, s02-03) nhúng cả một vòng thuật toán phụ, nên mạch bị lồng hai tầng. Tính chất 3 (lec12-s02-04) giới thiệu một cấu trúc phụ (chỉ mục nhiều mức) mà không có dòng ý tưởng hay mã giả. Theo vòng rút gọn thì cần đủ ý tưởng, mã giả, độ phức tạp. **Lệch.** |
| Ý tưởng | lec12-s02-06 | Tốt: bốn tính chất ứng với bốn quyết định thiết kế. Nhưng hình không đánh số ①–④ theo danh sách, và ý "cây chỉ cao lên ở gốc nên lá cùng mức" chưa xuất hiện. |
| Mã giả + ví dụ ngay sau, hiện dần | Tìm: s02-08 → s02-09 (8 lượt hiện). Chèn: s02-10, s02-11 → s02-12 (7 lượt hiện) | **Đúng trình tự.** Hàm con có tên và được gọi lại (TÌM-LÁ, CHỌN-CON, CHÈN-VÀO-CHA đệ quy). Định nghĩa lec12-s02-07 chen giữa ý tưởng và mã giả là hợp lý. Có hai chỗ hở: ví dụ chèn không vẽ cây cuối đầy đủ, và bước Adams không được chạy tay. |
| Cài đặt | lec12-s02-13 | Đúng vị trí nhưng quá mỏng (xem góp ý). |
| Đánh giá | s02-14 (tính đúng của chèn), s02-15 (cận chiều cao), s02-16, s02-17 (chi phí) | **Lệch nhiều chỗ:** (a) bất biến của TÌM nằm ở trang chi phí lec12-s02-16, còn trang tính đúng chỉ bàn về chèn; (b) lec12-s02-14 nêu "Kết luận" trước, lập luận chỉ gói trong một chữ "độ đầy"; (c) thiếu bộ nhớ (số nút, độ đầy ≥ 50 %); (d) thiếu thời gian chèn tính ra ms và các trường hợp tốt nhất, xấu nhất, trung bình của chèn và của truy vấn khoảng (chỉ có "đọc tối đa"). |
| Cải tiến | Không có | **Thiếu hẳn.** "Đệm ba mức trên", chính là bước đạt mục tiêu 10 ms mà trang đầu hứa, chỉ là một dòng trong bảng lec12-s02-16. Kết luận "cần cấu trúc khác" đẩy sang mạch 3. |
| Bài tập cuối mạch | lec12-s02-18 | Đúng: bài 12.2 nối trực tiếp với TÁCH-LÁ. |
| Thuật toán phụ, vòng rút gọn | QUÉT, TÌM-NHỊ-PHÂN-KHỐI: có ý tưởng, mã giả, độ phức tạp (thậm chí đủ hơn mức cần). Chỉ mục nhiều mức: thiếu mã giả. | QUÉT thiếu dòng ý tưởng. Chỉ mục nhiều mức có thể dẫn chiếu tới CHỌN-CON, nhưng trang không làm việc đó. |

---

## Góp ý theo trang

### lec12-s02-00 — mở mạch
- Thêm một dòng nhắc lại bài toán: "takes 400 khối, 100 truy vấn/giây ⇒ ≤ 10 ms; cần: một khóa, một khoảng, và vẫn nhanh khi chèn."
- **Hình đề xuất, "thước tiến độ":** một trục ngang 0–50 ms có vạch đứt 10 ms ("mục tiêu"). Hai cột đã biết: quét 44 ms, nhị phân 36,9 ms. Một ô "B+-Tree: ?" để trống. Thu nhỏ thước này đặt ở góc phải các trang lec12-s02-03, s02-04, s02-16; mỗi trang thêm một cột (chỉ mục 3 mức 12,3; B+-Tree đệm rỗng 20,5; đệm ba mức 8,2). Sinh viên sẽ luôn thấy mình đang ở đâu so với mục tiêu.

### lec12-s02-01 — tính chất 1
- Trang lặp gần nguyên lec12-s01-06. Nên rút lại còn thông điệp mới, "1 lần đọc rời = 41 lần truyền", và dùng hình.
- Trên hình, các nhãn (1), (2) không có chú giải, lại xếp (2) trước (1). Đề xuất ghi chữ thẳng trên đoạn thanh ("định vị", "truyền") thay cho số.

### lec12-s02-02, s02-03 — tính chất 2
- Thêm một dòng ý tưởng cho QUÉT ("một lần định vị, đọc liền").
- Ghi "t_S + b_r t_T: xấu nhất; tìm khóa chính trung bình đọc b_r/2 khối".
- Cuối lec12-s02-03 thêm câu chuyển ý: "9 lần đọc rời vẫn > 10 ms. Muốn ít vòng hơn, mỗi lần đọc phải loại nhiều hơn một nửa → tính chất 3."

### lec12-s02-04 — tính chất 3
- **Đảo thứ tự hình:** đặt chỉ mục thưa trên 4 khối giảng viên (tìm 58583) lên trước làm phép toán cơ bản, rồi mới tới chỉ mục nhiều mức.
- **Giữ cùng dữ liệu `takes`:** 400 khối → chỉ mục thưa 400 mục = 4 khối → 1 khối gốc, tổng 3 lần đọc = 12,3 ms. Thêm cột "12,3" vào thước tiến độ. Nếu vẫn giữ ví dụ 10⁶ bản ghi thì phải giải thích vì sao mức đáy là chỉ mục dày (ví dụ: tệp không xếp theo khóa này).
- Thêm công thức so sánh trực tiếp: "⌈log₁₀₀ 10⁶⌉ = 3 so với ⌊log₂ 10 000⌋ + 1 = 14: phân nhánh 100 thay cho 2."
- Ghi rõ "chọn khóa lớn nhất ≤ v" chính là CHỌN-CON sẽ gặp ở lec12-s02-08. Như vậy thuật toán phụ có đủ mã giả theo vòng rút gọn.

### lec12-s02-05 — tính chất 4
- Hình tốt. Thêm một dòng định lượng, ví dụ: "k khối tràn nối nhau → +k·4,1 ms; sắp lại 400 khối ≈ đọc + ghi 2·44 ms."

### lec12-s02-06 — ý tưởng
- **Sửa lỗi hiển thị:** nhãn "h_i = 3" đè lên "3 nút".
- **Định nghĩa h_i:** "số nút trên đường gốc → lá".
- **Gắn hình với danh sách bằng huy hiệu ①–④:**
  - ① viền mỗi nút kèm chú "1 khối = 1 lần đọc";
  - ② mũi tên chuỗi lá;
  - ③ khung phóng nút Einstein | Gold, ghi "tới n con";
  - ④ một hình nhỏ "trước/sau tách": lá [Gold, Katz, Kim] + Lamport → [Gold, Katz] [Kim, Lamport], gắn cùng nhãn "đầy từ nửa".
- Thêm câu ý tưởng then chốt: "Tách lan lên theo đường; cây chỉ cao lên khi tách gốc ⇒ mọi lá luôn cùng mức."
- Thêm một dòng ứng dụng: "B+-Tree là chỉ mục mặc định của hệ CSDL (lec12-s01-10)."

### lec12-s02-07 — định nghĩa
- Trang chỉ có chữ, nửa trên bỏ trống. **Hình đề xuất:** sơ đồ một nút trong (P₁ K₁ P₂ … K_{n−1} P_n, dưới mỗi P_j ghi khoảng [K_{j−1}, K_j)) và một nút lá (K₁…K_{n−1} kèm con trỏ bản ghi, con trỏ cuối "→ lá kế"), cạnh đó là hình thu nhỏ cây n = 4 của lec12-s02-06 có ghi số khóa của từng nút (3, 2, 3, 2, 2).
- Nói rõ "bậc n = số con trỏ tối đa trong một nút" và định nghĩa K₀ = −∞, K_p = +∞ ngay tại đây.

### lec12-s02-08, s02-09 — tìm
- Thêm chú giải kiểu nét ngay trên hình: "nét liền: TÌM Katz; nét đứt: TÌM-KHOẢNG".
- Đổi chú "Katz, nếu có" thành **bất biến**: "nếu Katz có thì nó nằm trong cây con đang tô". Chuyển bất biến này từ lec12-s02-16 về đây, để sinh viên thấy bất biến ngay khi nhìn ví dụ.

### lec12-s02-10, s02-11 — chèn
- Hai trang chỉ có mã. Thêm hai hình nhỏ dùng đúng số liệu của Lamport:
  - **chép lên:** lá tạm [Gold, Katz, Kim, Lamport] → [Gold, Katz] | [Kim, Lamport], mũi tên "Kim ↑ (còn ở lá)";
  - **chuyển lên:** nút tạm [Califieri | Einstein | Gold | Kim] có 5 con trỏ, vạch cắt sau P₃, ghi "Gold ↑ (rời nút)".
- Ghi chú rằng "đặt v vào C" là đặt cả v và con trỏ bản ghi, và lá tạm vượt dung lượng khối chỉ tồn tại trong bộ nhớ.

### lec12-s02-12 — ví dụ Lamport
- Thêm một hàng hiện trước, "chèn Adams: lá [Adams, Brandt, Califieri, Crick] → tách → chép Califieri", để bước Adams cũng được chạy tay.
- Ở lượt bấm cuối, vẽ **cây đầy đủ sau khi chèn**: gốc Gold | Mozart; ba nút trong Califieri | Einstein, Kim, Srinivasan; bảy lá. Đánh dấu lá mới [Kim, Lamport].
- Thêm dòng đếm: "đọc 3 nút; ghi 2 lá + 2 nút trong + gốc = 5 ≤ 2h_i + 1 = 7". Dòng này giúp sinh viên hiểu công thức ở lec12-s02-14.

### lec12-s02-13 — cài đặt
Quá mỏng. Đề xuất các mục:
- nút tạm n khóa / n + 1 con trỏ trong bộ nhớ;
- khóa trùng: ghép định danh bản ghi vào khóa, vì định nghĩa đòi khóa khác nhau;
- vì sao dùng đường đi thay cho con trỏ cha: cha đổi khi tách, lưu con trỏ cha thì phải ghi lại nhiều khối;
- cập nhật con trỏ lá kế khi tách;
- mã giả đánh chỉ số từ 1, Python đánh từ 0.

Kèm khoảng 8 dòng mã `tach_la` làm mẫu.

### lec12-s02-14 — tính đúng của chèn
- Đổi "Kết luận" thành "Định lý" và đặt lập luận ngay dưới.
- Viết điều kiện cho n tổng quát thay vì chỉ n = 4:
  - TÁCH-LÁ: ⌈n/2⌉ và ⌊n/2⌋ đều ≥ ⌈(n−1)/2⌉;
  - TÁCH-NÚT-TRONG: ⌈(n+1)/2⌉ và ⌊(n+1)/2⌋ đều ≥ ⌈n/2⌉.
- **Hình đề xuất:** đường gốc → lá vẽ dọc, một thẻ "thừa 1" đi lên từng mức. Mỗi mức ghi "tách: ghi 2 nút", trên cùng ghi "gốc mới: +1 nút, mọi lá cùng xuống 1 mức". Hình giải thích luôn 2h_i + 1 và tính chất "cùng mức".
- Thêm tính đúng của TÌM và TÌM-KHOẢNG, chuyển từ lec12-s02-16 về.

### lec12-s02-15 — cận chiều cao
Thêm hai dòng:
- "⌈n/2⌉^{h_i−1} < N ⇒ h_i − 1 < log N ⇒ h_i ≤ ⌈log_{⌈n/2⌉} N⌉".
- "Cần n ≥ 4 vì 2⌈(n−1)/2⌉ > ⌈n/2⌉; với n = 3 thì 2 = 2."

### lec12-s02-16 — chi phí truy vấn điểm
- Giải thích con số n = 20 cho `takes`, ví dụ "khóa ghép dài ⇒ khoảng 20 mục mỗi khối", và nói thêm với n = 100 thì h_i ≤ 3.
- Bổ sung:
  - **bộ nhớ:** số lá ≤ N/⌈(n−1)/2⌉, mỗi nút đầy ≥ 50 %;
  - **chèn:** đọc h_i nút, ghi từ 1 tới 2h_i + 1 nút, tính ra ms. Tốt nhất là ghi 1 nút, xấu nhất là tách tới gốc. Có thể nhắc thêm: với khóa ngẫu nhiên, độ đầy trung bình của lá khoảng 69 %.

### lec12-s02-17 — chi phí truy vấn khoảng
- Sửa chỗ vênh giữa (4 + m) và công thức "đọc tối đa". Hoặc ghi rõ giả thiết "các bản ghi khớp nằm gọn trong lá đầu", hoặc dùng (5 + m) ⇒ m ≤ 5.
- Định nghĩa b ngay trên trang.
- **Hình đề xuất:** chuỗi lá; lá đầu gắn nhãn (1), các lá giữa tô đậm gắn nhãn (2), lá cuối gắn nhãn (3). Bên dưới vẽ hai trường hợp: chỉ mục phân cụm có mũi tên tới một dải khối liền, chỉ mục không phân cụm có m mũi tên tới các khối rời.
- Kết bằng câu: "m ≥ 7: quét rẻ hơn."

### Trang "Cải tiến" — thêm mới
Đặt giữa lec12-s02-17 và lec12-s02-18. Chạy một vòng rút gọn cho cải tiến "giữ ba mức trên trong bộ đệm":
- *ý tưởng:* ba mức trên chỉ khoảng 421 nút, vừa bộ nhớ;
- *mã giả:* TÌM-LÁ kiểm bộ đệm trước khi đọc;
- *chi phí:* 2 lần đọc = 8,2 ms < 10, đạt mục tiêu của mạch.

Có thể kèm một dòng về nạp hàng loạt (bulk loading) làm gợi ý cho bài 12.2.

---

## Ưu tiên sửa

1. **Thêm trang cải tiến** (đệm ba mức → 8,2 ms). Đây là đích của mạch mà hiện chỉ nằm trong một dòng bảng.
2. **lec12-s02-14:** lập luận cho n tổng quát, hình "thẻ thừa đi lên", giải thích 2h_i + 1 và "lá cùng mức".
3. **lec12-s02-17:** sửa chỗ vênh (4 + m) và định nghĩa b. **lec12-s02-16:** giải thích n = 20.
4. **lec12-s02-04:** dùng dữ liệu `takes`, thêm log₁₀₀, giải thích mức đáy dày.
5. **lec12-s02-06 và s02-07:** định nghĩa h_i, gắn huy hiệu ①–④, vẽ sơ đồ nút, sửa nhãn đè.
6. **lec12-s02-12:** vẽ cây cuối đầy đủ và dòng đếm số lần ghi.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8 |
