# Nhận xét của Claude CLI (thay Codex): mạch 2 "Tìm bản ghi theo khóa trên đĩa và B+-Tree", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9`; 19 trang (lec12-s02-00, lec12-s02-01, lec12-s02-02, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07, lec12-s02-08, lec12-s02-09, lec12-s02-10, lec12-s02-11, lec12-s02-12, lec12-s02-13, lec12-s02-14, lec12-s02-15, lec12-s02-16, lec12-s02-17, lec12-s02-18).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-gd3-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tìm bản ghi theo khóa trên đĩa và B+-Tree" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/2

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Nhận xét bản sau chỉnh sửa: Mạch 2, "Tìm bản ghi theo khóa trên đĩa và B+-Tree" (lec12-s02-00 … lec12-s02-18)

## Kể lại như sinh viên

*Tôi chỉ đọc ảnh và chữ trên 19 trang. Từ mạch 1, tôi đã biết: t_S = 4 ms, t_T = 0,1 ms, bảng `takes` 400 khối xếp theo khóa chính, mục tiêu 10 ms = 1 000/100, ví dụ tìm 76766, bộ đệm (lec12-s01-04b), và bốn làn thời gian 44 / 36,9 / 20,5 / 8,2 ms.*

### 1. Ý đồ của phần này

Bảng `takes` nằm trên đĩa. Ta cần tìm bản ghi theo một khóa hoặc một khoảng khóa, trong khi bảng vẫn nhận thêm bản ghi. Tìm nhị phân tốn 36,9 ms, chưa đạt mục tiêu 10 ms mỗi truy vấn.

Mạch nêu bốn tính chất:
- đọc rời đắt;
- tệp xếp theo khóa thì tìm nhị phân được;
- một khối chứa nhiều mục, nên làm được chỉ mục nhiều mức;
- chèn làm tệp lệch thứ tự.

Bốn tính chất ghép thành B+-Tree. Sau đó mạch trình bày tìm điểm, tìm khoảng, chèn có tách nút, chứng minh tính đúng và cận chiều cao, rồi tính chi phí. Mạch khép lại ở lec12-s02-16: "đệm ba mức trên: 2 khối, 8,2 ms, dưới 10 ms". **Lần này tôi kể lại được trọn lời hứa của lec12-s02-00.**

Còn hai chỗ chưa trôi:
- 8,2 ms chỉ là một dòng trong bảng. Tôi không thấy nó là một cải tiến có cách làm riêng.
- **Không rút ra được từ trang chiếu (lec12-s02-04, lec12-s02-16):** vì sao chỉ mục 3 mức trên 10⁶ bản ghi chỉ tốn 12,3 ms, còn B+-Tree trên `takes`, nhỏ hơn 100 lần, lại tốn 20,5 ms. Như vậy B+-Tree "tiến tới 10 ms" hay lùi lại?

### 2. Các phương pháp

**QUÉT (lec12-s02-02)**
- *Ý tưởng:* trang không có câu ý tưởng cho QUÉT. Câu "Một lần so loại cả một phía" là của tìm nhị phân. Tôi tự suy ra: định vị một lần rồi đọc liền mọi khối.
- *Từng bước:* định vị tới khối 1. Đọc lần lượt từng khối và xuất bản ghi thỏa điều kiện. Nếu tìm theo khóa chính thì dừng ngay khi thấy bản ghi.
- *Vì sao giải được:* chỉ tốn một lần định vị, mà tính chất 1 nói định vị là phần đắt.
- *Vai trò:* mốc so sánh, 44 ms (xấu nhất).

**TÌM-NHỊ-PHÂN-KHỐI (lec12-s02-02, lec12-s02-03)**
- *Ý tưởng:* một lần so loại cả một phía.
- *Từng bước:* giữ đoạn khối [lo, hi]. Mỗi vòng định vị và đọc khối giữa, lấy khóa nhỏ nhất và lớn nhất của khối. Nếu v nằm trong khoảng đó thì tìm trong khối và kết thúc. Nếu v nhỏ hơn thì kéo hi xuống, ngược lại đẩy lo lên.
- *Ví dụ 76766:* kể được trọn nhờ ba ngoặc [lo, hi] co dần và ba vòng ① ② ③.
- *Vì sao giải được:* số khối phải đọc giảm từ 400 xuống 9.
- *Khác QUÉT:* đọc ít khối hơn, nhưng mỗi khối tốn một lần định vị. Với 4 khối thì thua quét (12,3 > 4,4), với 400 khối thì thắng (36,9 < 44).
- *Còn thiếu:* trang không nói 36,9 ms vẫn trên 10 ms và không có câu nối sang tính chất 3. Tôi chỉ đoán được lý do chuyển trang nhờ tiêu đề lec12-s02-04 ("chọn một trong 100 nhánh").

**Chỉ mục thưa, chỉ mục nhiều mức (lec12-s02-04)**
- *Ý tưởng:* làm chỉ mục cho chỉ mục. Mỗi lần đọc một khối chỉ mục, ta chọn một trong 100 nhánh.
- *Từng bước:* trong khối chỉ mục, lấy mục có khóa lớn nhất ≤ v rồi đi theo con trỏ xuống mức dưới. Hình phải minh họa: tìm 58583 thì mục (45565, 3) dẫn tới khối 3.
- *Vì sao giải được:* 3 lần đọc (12,3 ms) thay cho 14 lần đọc (57,4 ms).
- *Khác tìm nhị phân:* phân nhánh 100 thay cho 2.
- *Không rút ra được từ trang chiếu (lec12-s02-04):*
  - vì sao mức đáy là chỉ mục **dày**;
  - vì sao đối thủ là "tìm nhị phân trên 10 000 khối chỉ mục dày" chứ không phải tìm nhị phân trên tệp;
  - vì sao 3 mức chỉ tính 3 lần đọc, không tính khối bản ghi. Ở lec12-s02-09 và lec12-s02-16, chi phí lại luôn cộng "+1 khối bản ghi".

**Khối tràn (lec12-s02-05)**
- Chèn 32222 vào khối 2 đã đầy, nên bản ghi bị đưa xuống khối tràn ở cuối tệp. TÌM-NHỊ-PHÂN-KHỐI ở khối 2 báo "không có", phải đi theo con trỏ, tốn thêm 4,1 ms. Chèn nhiều thì phải sắp lại tệp.
- Kể lại được trọn.

**B+-Tree: TÌM-LÁ, CHỌN-CON, TÌM (lec12-s02-06 … lec12-s02-09)**
- *Ý tưởng:* mỗi nút là một khối và có tới n con. Lá chứa mọi khóa và nối với nhau theo khóa. Nút đầy thì tách đôi. Nút trong hoạt động như chỉ mục thưa.
- *Huy hiệu ①–④* nối từng quyết định thiết kế với từng tính chất.
- *Từng bước:* bắt đầu từ gốc. Ở mỗi nút trong, chọn con ứng với khoảng chứa v, đọc con đó và ghi nó vào "đường". Tới lá thì tìm khóa bằng v và trả con trỏ bản ghi.
- *Ví dụ Katz:* kể được theo ①–③ (< Mozart, ≥ Gold, trả P₂).
- *Vì sao giải được:* mỗi mức chỉ đọc một nút, cây thấp, nên ít lần định vị.
- *Khác chỉ mục nhiều mức:* có tách nút nên không cần khối tràn; lá nối nhau.
- *Mờ:* "bậc n" chỉ được hiểu ngầm qua bảng ở lec12-s02-07 ("tới n con"), không có câu "n = số con trỏ tối đa của một nút".

**TÌM-KHOẢNG (lec12-s02-08, lec12-s02-09)**
- *Ý tưởng:* xuống lá chứa lb, rồi đi ngang dọc chuỗi lá.
- *Từng bước:* quét khóa của lá theo thứ tự tăng, xuất khóa nào ≥ lb, dừng khi gặp khóa > ub. Hết lá thì sang lá kế.
- *Ví dụ [El Said, Kim]:* kể được theo a–d (Einstein gạch, Mozart gạch, dừng).
- *Khác TÌM:* không quay lại gốc cho từng khóa.

**CHÈN, CHÈN-VÀO-CHA, TÁCH-LÁ, TÁCH-NÚT-TRONG, TẠO-GỐC-MỚI (lec12-s02-10 … lec12-s02-12)**
- *Ý tưởng:* đặt khóa vào lá. Nút nào thừa một mục thì tách đôi và đưa một khóa lên cha, lặp lại dọc đường đi lên.
- *Từng bước:*
  - tìm lá như khi tìm kiếm và nhớ đường đi; đặt v vào lá theo thứ tự; lá còn chỗ thì ghi rồi dừng;
  - lá thừa thì tách: khóa đầu của lá mới được **chép** lên cha và vẫn ở lá;
  - cha thừa con trỏ thì tách tại K_t: K_t **chuyển** lên và rời nút;
  - nút vừa tách là gốc thì tạo gốc mới.
- *Hình ở lec12-s02-11:* hai sơ đồ "chép lên, vẫn ở lá" và "chuyển lên, rời nút" giúp tôi phân biệt hai kiểu tách chỉ bằng một cái nhìn.
- *Ví dụ Lamport:* kể được từng hàng, và giờ thấy được cả cây cuối với 7 lá. Đáp án là Gold; 5 nút được ghi = 2 lá + 2 nút trong + 1 gốc.
- *Vì sao giải được:* không cần khối tràn, mọi nút vẫn đầy từ nửa trở lên (lec12-s02-14).
- *Không rút ra được từ trang chiếu:*
  - số 7 trong "ghi 5 nút ≤ 7" (lec12-s02-12). Số này chỉ được giải thích ngầm ở trang sau, qua "2h_i + 1", và cũng không có lập luận (lec12-s02-14);
  - bước Adams chỉ là trạng thái có sẵn kèm nhãn, chưa được chạy tay (lec12-s02-12).

**Đệm ba mức trên (lec12-s02-16)**
- *Ý tưởng tôi đoán được:* giữ các nút trong trong bộ nhớ, mỗi truy vấn chỉ còn đọc lá và bản ghi.
- **Không rút ra được từ trang chiếu (lec12-s02-16):**
  - bộ đệm lớn bao nhiêu để nói "421: vừa bộ đệm";
  - vì sao n = 20 (ghi "giả định"), trong khi lec12-s02-04 dùng 100 mục mỗi khối và lec12-s02-06 ghi "thực tế n ≈ 100";
  - TÌM-LÁ phải đổi gì để dùng bộ đệm.

### 3. Các công thức chính

| Trang | Công thức | Kể lại bằng lời | Thiếu |
|---|---|---|---|
| s02-01 | 400·0,1 + 1·4 = 44; 400·0,1 + 400·4 = 1 640; t_S + t_T = 41 t_T = 4,1 ms | Truyền 400 khối mất 40 ms, cộng 1 hay 400 lần định vị 4 ms. Màu số khớp màu thanh trên hình. Một lần đọc rời bằng 41 lần truyền. | Đủ. |
| s02-02 | t_S + b_r t_T | Một lần định vị cộng truyền mọi khối. | Đủ; thiếu trường hợp trung bình. |
| s02-03 | (⌊log₂ b_r⌋+1)(t_S+t_T); 12,3 > 4,4; 36,9 < 44 | (1) số vòng chia đôi; (2) giá một lần đọc rời. | Đủ. Số 4,4 phải tự nhớ là giá quét 4 khối (lec12-s01-08). |
| s02-04 | ⌈log₁₀₀ 10⁶⌉ = 3; 14·4,1 = 57,4 > 12,3 | Mỗi mức chia 100 nhánh, 3 mức đủ cho 10⁶. Tìm nhị phân trên 10 000 khối chỉ mục dày cần 14 lần đọc. | Vì sao đối thủ là nhị phân trên chỉ mục dày, và vì sao không cộng khối bản ghi: **không rút ra được (lec12-s02-04)**. |
| s02-07 | ⌈(n−1)/2⌉…n−1 khóa; ⌈n/2⌉…n con | Lá và nút trong đầy từ nửa. Cột "n = 4, cây" kiểm trên cây thật. | Đủ. |
| s02-09 | 4·4,1 = 16,4; m = 4 | 3 nút cộng 1 khối bản ghi; 4 tên khớp. | Đủ. |
| s02-12 | t = ⌈5/2⌉ = 3; ghi 5 = 2 + 2 + 1 ≤ 7 | Nút tạm 5 con giữ 3 con; ghi 2 lá, 2 nút trong, 1 gốc. | Số 7 từ đâu: **không rút ra được (lec12-s02-12)**. |
| s02-14 | ⌊n/2⌋ ≥ ⌈(n−1)/2⌉; ⌊(n+1)/2⌋ ≥ ⌈n/2⌉; ghi 1 tới 2h_i+1 | Nửa nhỏ hơn sau khi tách vẫn đạt độ đầy tối thiểu, nên tách không phá định nghĩa. | Hai bất đẳng thức giờ đọc được. Vì sao 2h_i + 1: **không rút ra được (lec12-s02-14)**. |
| s02-15 | N ≥ 2·⌈n/2⌉^{h_i−2}·⌈(n−1)/2⌉ > ⌈n/2⌉^{h_i−1} ⇒ h_i ≤ ⌈log N⌉ | (1) gốc ít nhất 2 con; (2) mỗi mức nút trong nhân ít nhất ⌈n/2⌉; (3) mỗi lá ít nhất ⌈(n−1)/2⌉ khóa. Hình 4 → 8 → 16 khóa khớp từng thừa số. | Bước "⇒" (lấy log, làm tròn) **không rút ra được (lec12-s02-15)**. Dòng "n = 3: 2 = ⌈3/2⌉" chỉ cho thấy dấu ">" thành "=". Nó **không** nói định lý sai với n = 3, và không có phản ví dụ. |
| s02-16 | (h_i+1)(t_S+t_T); 2(t_S+t_T); 1 + n + n² | Mỗi mức đọc một nút, cộng một khối bản ghi. Có đệm thì chỉ còn đọc lá và bản ghi. Ba mức trên có 1 + n + n² nút. | n = 20 và dung lượng bộ đệm: **không rút ra được (lec12-s02-16)**. |
| s02-17 | h_i + ⌊m/⌈(n−1)/2⌉⌋ + 1; t_S + b t_T; m(t_S+t_T); (4+m)·4,1 ≤ t_S + 400 t_T = 44 ⟺ m ≤ 6 | (1) gốc tới lá; (2) các lá giữa; (3) lá cuối. Ví dụ ra 3_a + 1_c + 1_d = 5 ≤ 6, khớp nhãn a, c, d ở s02-09. Vế phải 44 giờ thấy rõ là giá quét. | Chưa định nghĩa b. Số hạng (2) cần tự suy ra "mỗi lá giữa có ít nhất ⌈(n−1)/2⌉ khóa khớp". Chỉ mục không phân cụm trên thuộc tính nào của `takes`: **không rút ra được (lec12-s02-17)**. |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất trước | Trang | Hiện trạng | Đánh giá |
|---|---|---|---|
| Sửa Kết luận mâu thuẫn với bảng (ưu tiên 1) | s02-16 | Kết luận mới: "đệm rỗng: 5 khối, 20,5 ms; đệm ba mức trên: 2 khối, 8,2 ms, dưới 10 ms". | **Tốt.** Lời hứa ở s02-00 đã khép lại. |
| Trang "Cải tiến" đi vòng rút gọn (ưu tiên 1) | sau s02-17 | Chưa có. | **Chưa.** Đệm vẫn chỉ là một dòng bảng. |
| Giải thích n = 20, dung lượng bộ đệm, bộ nhớ, chi phí chèn | s02-16 | Vẫn chỉ có "(giả định)" và "421: vừa bộ đệm". | Chưa. |
| Cột "Giữ" ghi bất đẳng thức (ưu tiên 2) | s02-14 | Đã có ⌊n/2⌋ ≥ ⌈(n−1)/2⌉ và ⌊(n+1)/2⌋ ≥ ⌈n/2⌉. Kết luận đặt sau bảng. | **Tốt.** Còn thiếu số kiểm n = 4 (2 ≥ 2). |
| Hình "thẻ thừa đi lên", giải thích 2h_i + 1, tính đúng TÌM / TÌM-KHOẢNG | s02-14 | Chưa. | Chưa. |
| Đặt câu "Một triệu bản ghi" trước công thức | s02-04 | Đã đặt trước. | Tốt, hết nhầm 10 000 với n_r. |
| Lý do mức đáy dày; chuyển sang `takes` | s02-04 | Chưa. | Chưa. Phát sinh mâu thuẫn mới: 12,3 ms ở đây so với 20,5 ms của B+-Tree (xem góp ý dưới). |
| Ghi rõ 44 là giá quét; giả thiết không phân cụm | s02-17 | Có "t_S + 400 t_T = 44" và nhãn rời "không phân cụm, một lá". | Một phần, làm tốt. Còn thiếu: định nghĩa b, "m ≥ 7: quét rẻ hơn", thuộc tính được đánh chỉ mục, hình chuỗi lá. |
| Cây cuối đầy đủ, tách 5 = 2 + 2 + 1 | s02-12 | Cây cuối có đủ 7 lá, 5 nút được ghi viền đậm, dòng "ghi 5 = 2 + 2 + 1". | **Tốt.** Số 7 vẫn chưa giải thích; bước Adams chưa chạy tay. |
| Hình chép lên / chuyển lên | s02-10, s02-11 | Đã thêm hai sơ đồ K₁…K₄ ở s02-11. | **Tốt.** Sơ đồ nút trong chưa vẽ con trỏ, nên chưa thấy "n + 1 con trỏ, giữ t". |
| Hình giải phẫu nút; K₀ = −∞, K_p = +∞ | s02-07 | Chưa. Nửa trên trang vẫn trống. | Chưa. |
| Bổ sung cài đặt, mã mẫu | s02-13 | Không đổi (5 dòng). | Chưa. |
| Bước lấy log; phản ví dụ n = 3; chú thích nút tô | s02-15 | Có dòng "n = 3: 2·1 = 2 = ⌈3/2⌉"; nhãn (2), (3) gắn vào nút tô. | Một phần. Chưa có bước log, chưa nói rõ hệ quả của dòng n = 3. |
| Bất biến TÌM hiện dần trên ví dụ | s02-09 | Chưa. "Bất biến" vẫn nằm ở trang chi phí s02-16. | Chưa. |
| Định nghĩa h_i; "cao lên ở gốc ⇒ lá cùng mức"; dòng ứng dụng | s02-06 | Có nhãn "h_i = 3, nút gốc–lá" và nhãn "lá cùng mức", nhưng chưa nối với ④ bằng quan hệ nhân quả. Không có dòng ứng dụng. | Một phần. |
| Câu chuyển ý sang tính chất 3 | s02-03 | Chưa. | Chưa. |
| Nhắc bài toán, thước tiến độ | s02-00 | Chưa. | Chưa (nhẹ, vì s01-04b đã có bốn làn). |
| Ý tưởng QUÉT, trường hợp trung bình | s02-02 | Chưa. | Chưa. |
| Giá sắp lại tệp | s02-05 | Chưa. | Chưa. |

**Tóm lại:** vòng này sửa đúng chỗ đau nhất (s02-16) và thêm được hai hình có giá trị (s02-11, cây cuối ở s02-12). Các đề xuất về cấu trúc vẫn chưa làm: trang Cải tiến, lập luận 2h_i + 1, hình nút ở s02-07, phần cài đặt, chuyển bất biến TÌM về trang tính đúng.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Vị trí | Lệch |
|---|---|---|
| Bài toán | lec12-s01-06; s02-00 chỉ có phụ đề | Lệch nhẹ. s02-00 không nhắc đầu vào, đầu ra và ba yêu cầu (điểm, khoảng, chèn). Chấp nhận được vì s01-04b vừa trình bày. |
| Ví dụ | s01-07/08; dùng lại ở s02-03 | Ổn. |
| Ứng dụng thực tế | chỉ ở lec12-s01-10 | **Lệch:** mạch 2 không có câu nào về vai trò của B+-Tree trong hệ CSDL thật. |
| Tính chất | s02-01 … s02-05 | Đúng chỗ. Lệch: s02-04 dùng mô hình chi phí khác các trang sau (không cộng khối bản ghi). |
| Ý tưởng | s02-06 | Tốt. |
| Định nghĩa | s02-07 | Đúng chỗ, nhưng chỉ có chữ. |
| Mã giả + ví dụ ngay sau, hiện dần | TÌM s02-08 → s02-09 (8 lớp); CHÈN s02-10, s02-11 → s02-12 (7 lớp) | **Đúng trình tự.** Hàm con có tên, CHÈN-VÀO-CHA gọi lại chính nó. |
| Cài đặt | s02-13 | Đúng chỗ nhưng mỏng: không có mã, không nêu điểm dễ sai. |
| Đánh giá | s02-14 tính đúng chèn; s02-15 chiều cao; s02-16, s02-17 chi phí | **Lệch:** (a) bất biến TÌM nằm ở trang chi phí s02-16, không ở trang tính đúng; tính đúng TÌM-KHOẢNG không có. (b) 2h_i + 1 không có lập luận. (c) Thiếu bộ nhớ (số nút, độ đầy ≥ 50 %). (d) Chèn chỉ có số lần ghi: không có số lần đọc h_i, không ra ms. (e) Truy vấn điểm có "mọi trường hợp", nhưng chưa nói khóa vắng thì chỉ đọc h_i khối. Truy vấn khoảng chỉ có "đọc tối đa". |
| Cải tiến | — | **Thiếu hẳn.** Đệm ba mức là kết quả then chốt của mạch nhưng không đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). |
| Bài tập cuối mạch | s02-18 | Đúng: bài 12.2 nối với TÁCH-LÁ. |
| Thuật toán phụ, vòng rút gọn | QUÉT (thiếu câu ý tưởng); TÌM-NHỊ-PHÂN-KHỐI (đủ); chỉ mục nhiều mức (không mã giả, nhưng được CHỌN-CON bao hàm); TÌM-KHOẢNG (đủ ý tưởng, mã giả, ví dụ, chi phí; thiếu tính đúng) | Lệch nhẹ. |

---

## Góp ý theo trang (những gì còn cần sửa)

### lec12-s02-04 (ưu tiên cao)
- **Mâu thuẫn mà sinh viên sẽ gặp:**
  - Trang này: chỉ mục 3 mức trên 10⁶ bản ghi tốn 12,3 ms.
  - lec12-s02-16: B+-Tree trên `takes` (10⁴ bản ghi) tốn 20,5 ms.
  - Sinh viên sẽ hỏi: "vậy dùng chỉ mục tĩnh chẳng tốt hơn sao?". Chênh lệch đến từ ba chỗ: s02-04 không cộng khối bản ghi; 100 mục so với n = 20; chỉ mục tĩnh không chịu được chèn.
- **Đề xuất, giữ nguyên dữ liệu `takes`:**
  - `takes` xếp theo khóa, nên chỉ mục thưa có 400 mục.
  - Với 20 mục mỗi khối, 400 mục nằm trong 20 khối chỉ mục, cộng 1 khối gốc. Tra cứu: gốc → khối chỉ mục → khối dữ liệu = 3 lần đọc = 12,3 ms, so với 9 lần đọc (36,9 ms) của tìm nhị phân. Con số 12,3 trên hình giữ nguyên.
  - Thêm một dòng: "nhanh hơn B+-Tree (20,5 ms) nhưng hỏng khi chèn (s02-05): B+-Tree trả thêm 2 lần đọc để chèn mà không sắp lại tệp". Dòng này cho mạch một lý do rõ để đi tiếp sang B+-Tree.
- Nếu giữ ví dụ 10⁶ bản ghi:
  - ghi "3 mức + 1 khối bản ghi = 4 lần đọc = 16,4 ms" cho cùng mô hình với s02-09;
  - thêm lý do mức đáy dày: "tệp không xếp theo khóa này, nên mỗi bản ghi cần một mục".

### lec12-s02-16 và trang mới "Cải tiến: giữ ba mức trên trong bộ đệm" (ưu tiên cao)
- **Ở s02-16:** thay chữ "(giả định)" bằng lý do có số liệu. Ví dụ: "khóa `takes` ghép 5 thuộc tính, mục ≈ 200 byte; khối 4 096 byte ⇒ n ≈ 20". Câu này cũng giải thích vì sao khác "n ≈ 100" ở s02-06.
- **Trang mới** đặt giữa s02-17 và s02-18, đi vòng rút gọn:
  - **Ý tưởng:** ba mức trên chỉ có 1 + 20 + 400 = 421 nút, và mọi truy vấn đều đi qua chúng ⇒ giữ chúng trong bộ nhớ.
  - **Mã giả:** `ĐỌC-NÚT(C)`: nếu C trong bộ đệm thì lấy ra, 0 ms; ngược lại đọc đĩa, và giữ lại nếu C ở ba mức trên. TÌM-LÁ gọi ĐỌC-NÚT thay cho "đọc C".
  - **Chi phí:** 2(t_S + t_T) = 8,2 ms < 10. Bộ nhớ: 421 × 4 KB ≈ 1,7 MB.
  - **Hình:** cây ba mức trên tô nền "trong bộ nhớ", hai mức dưới ("lá", "bản ghi") viền đậm. Bên cạnh là hai làn lấy từ s01-04b: 5 ô 4,1 ms so với 2 ô 4,1 ms, có vạch đứt 10 ms.
  - Thêm một dòng nạp hàng loạt (bulk loading) để dẫn sang bài 12.2.
- Thêm hai dòng đánh giá:
  - **bộ nhớ:** số lá ≤ N/⌈(n−1)/2⌉, mọi nút đầy ≥ 50 %;
  - **chèn:** đọc h_i nút, ghi 1 tới 2h_i + 1 nút. Với `takes`: tốt nhất 4·4,1 + 4,1 ms; xấu nhất thêm 8 lần ghi.

### lec12-s02-14
- **Hình "thẻ thừa đi lên"**, đường gốc → lá vẽ dọc, h_i = 3:
  - ở lá: "4 khóa > 3" tách 2 | 2, ghi "ghi 2";
  - ở mức trên: "5 con > 4" tách 3 | 2, ghi "ghi 2";
  - ở gốc: tách, ghi 2, cộng gốc mới 1;
  - tổng bên phải: 2 + 2 + 2 + 1 = 7 = 2h_i + 1.
  - Đặt cạnh trường hợp Lamport (gốc không tách): 2 + 2 + 1 = 5, để số 7 ở s02-12 có nguồn gốc.
- Thêm cột số kiểm n = 4: TÁCH-LÁ 2 ≥ 2, TÁCH-NÚT-TRONG 2 ≥ 2.
- **Chuyển về đây** dòng "Bất biến: v có thì nằm dưới C" từ s02-16. Thêm tính đúng TÌM-KHOẢNG: "lá nối theo khóa, nên đi ngang không bỏ sót khóa nào trong [lb, ub]".

### lec12-s02-15
- Thêm bước lấy log: "⌈n/2⌉^{h_i−1} < N ⇒ h_i − 1 < log_{⌈n/2⌉} N ⇒ h_i ≤ ⌈log_{⌈n/2⌉} N⌉ (h_i nguyên)".
- Viết dòng n = 3 thành phản ví dụ có hệ quả: "n = 3: gốc 2 con, mỗi lá 1 khóa, N = 2, h_i = 2 > ⌈log₂ 2⌉ = 1: định lý sai, nên cần n ≥ 4". Có thể vẽ cây 3 nút này cạnh hình.
- Ghi giả thiết ngầm "h_i ≥ 2; h_i = 1 hiển nhiên", vì số mũ h_i − 2 cần h_i ≥ 2.

### lec12-s02-17
- Định nghĩa b ngay trên trang: "b: số khối chứa bản ghi khớp, nằm liền nhau".
- Thay nhãn rời "không phân cụm, một lá" bằng câu đầy đủ, ví dụ: "chỉ mục không phân cụm trên `course_id`: m bản ghi khớp nằm rải rác, mỗi bản ghi một lần đọc rời; m con trỏ nằm trong một lá. Với m ≥ 7 thì quét rẻ hơn."
- **Hình đề xuất:**
  - chuỗi lá; lá đầu gắn (1) cùng đường từ gốc; các lá giữa tô đậm gắn (2), ghi "≥ ⌈(n−1)/2⌉ khóa khớp mỗi lá"; lá cuối gắn (3);
  - dưới chuỗi lá, hai cách lấy bản ghi: phân cụm thì 1 mũi tên tới một dải b khối liền; không phân cụm thì m mũi tên tới m khối rời.

### lec12-s02-07
- Nửa trên trang vẫn trống. **Hình giải phẫu nút:**
  - nút trong `P₁ | K₁ | P₂ | K₂ | P₃`, dưới mỗi P_j ghi khoảng [K_{j−1}, K_j), hai đầu ghi K₀ = −∞, K_p = +∞;
  - lá `K₁→bản ghi | K₂→bản ghi | K₃→bản ghi | →lá kế`;
  - chú thích "bậc n = số con trỏ tối đa của một nút".

### lec12-s02-11
- Sơ đồ tách nút trong: vẽ thêm 5 con trỏ P₁…P₅ dưới K₁…K₄ và vạch cắt sau P₃, ghi "t = 3". Khi đó hình khớp với mã giả "C giữ P₁..P_t".

### lec12-s02-13
- Bổ sung các dòng:
  - nút tạm n khóa / n + 1 con trỏ chỉ tồn tại trong bộ nhớ;
  - khóa trùng: ghép định danh bản ghi vào khóa;
  - vì sao không lưu con trỏ cha: tách nút làm đổi cha của nhiều nút con, nên phải ghi lại các nút con đó;
  - cập nhật con trỏ lá kế khi tách;
  - chỉ số từ 1 trong mã giả, từ 0 trong Python.
- Kèm 6–8 dòng mã `tach_la` làm mẫu, như cách mạch 4 trình bày `tron`.

### lec12-s02-09
- Biến khung "nếu có, Katz ở đây" thành bất biến hiện dần. Mỗi lượt bấm hiện một khung đứt nhỏ dần: cả cây → cây con trái → lá Gold, Katz, Kim. Kèm dòng "Bất biến: nếu v có thì v nằm dưới C".

### lec12-s02-03, lec12-s02-06, lec12-s02-02, lec12-s02-12 (nhẹ)
- **s02-03:** thêm câu chuyển ý: "36,9 > 10 ms: mỗi lần đọc chỉ loại một nửa; muốn ít lần đọc hơn thì mỗi lần đọc phải loại nhiều hơn → tính chất 3". Ghi "4,4 (quét)" thay cho "4,4".
- **s02-06:** nối "④ cao lên ở gốc" với "lá cùng mức" bằng mũi tên "⇒". Thêm dòng ứng dụng: "chỉ mục mặc định của hệ CSDL; truy vấn khoảng El Said tới Kim (s01-10)".
- **s02-02:** thêm câu ý tưởng cho QUÉT ("một lần định vị, đọc liền") và trường hợp trung bình (khóa chính: khoảng b_r/2 khối).
- **s02-12:** đặt một hàng nhỏ trước hàng TÌM-LÁ: "Adams: [Adams, Brandt, Califieri, Crick] → [Adams, Brandt] | [Califieri, Crick], chép Califieri". Hàng này giải thích vì sao cha đã có 4 con.

---

## Ưu tiên sửa

1. **Trang Cải tiến** (đệm ba mức, ĐỌC-NÚT, 8,2 ms, 1,7 MB). **lec12-s02-16:** lý do n = 20.
2. **lec12-s02-04:** cùng mô hình chi phí với các trang sau (cộng khối bản ghi hoặc chuyển sang `takes`); nói rõ chỉ mục tĩnh nhanh nhưng hỏng khi chèn.
3. **lec12-s02-14:** hình "thẻ thừa đi lên" và 2h_i + 1; chuyển bất biến TÌM về đây, thêm tính đúng TÌM-KHOẢNG.
4. **lec12-s02-15:** bước lấy log và phản ví dụ n = 3 có hệ quả.
5. **lec12-s02-17:** định nghĩa b, thuộc tính không phân cụm, câu m ≥ 7, hình chuỗi lá.
6. **lec12-s02-07:** hình nút. **lec12-s02-13:** mã mẫu và điểm dễ sai.
7. **lec12-s02-09:** bất biến hiện dần. Các câu chuyển ý ở s02-03, s02-06.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |
