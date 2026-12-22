# Nhận xét của Claude CLI (thay Codex): mạch 2 "Tìm bản ghi theo khóa trên đĩa và B+-Tree", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9` cộng thay đổi chưa commit; 19 trang (lec12-s02-00, lec12-s02-01, lec12-s02-02, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07, lec12-s02-08, lec12-s02-09, lec12-s02-10, lec12-s02-11, lec12-s02-12, lec12-s02-13, lec12-s02-14, lec12-s02-15, lec12-s02-16, lec12-s02-17, lec12-s02-18).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-gd3-2026-12-22-vong3.md`.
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
## Nhận xét bản sau chỉnh sửa: Mạch 2 "Tìm bản ghi theo khóa trên đĩa và B+-Tree" (lec12-s02-00 … lec12-s02-18)

**Tóm tắt:** So với bản được nhận xét lần trước, bản này chỉ đổi hai chỗ nhỏ:
- lec12-s02-04: thêm nhãn "12,3 ms, chưa kể khối dữ liệu";
- lec12-s02-14: thêm số kiểm "n = 4: 2 ≥ 2" cho TÁCH-LÁ.

Mọi đề xuất về cấu trúc của lần trước vẫn chưa làm: trang Cải tiến, lý do chọn n = 20, lập luận cho 2h_i + 1, hình giải phẫu nút, mã cài đặt, bước lấy log trong chứng minh chiều cao. Vì vậy, sinh viên vẫn vấp ở đúng những chỗ cũ. Lần này tôi còn thấy thêm một chỗ mới: con số "421: vừa bộ đệm" lớn hơn cả bảng `takes` (400 khối).

---

## Kể lại như sinh viên

*Tôi chỉ đọc ảnh và chữ trên 19 trang. Từ mạch 1, tôi đã biết:*
- *t_S = 4 ms, t_T = 0,1 ms;*
- *`takes` có 10 000 bản ghi, 400 khối, xếp theo khóa chính;*
- *mục tiêu là 10 ms mỗi truy vấn (100 truy vấn mỗi giây);*
- *ví dụ tìm 76766;*
- *bốn làn thời gian 44 / 36,9 / 20,5 / 8,2 ms ở lec12-s01-04b.*

### 1. Ý đồ của phần này

Bảng `takes` nằm trên đĩa và vẫn nhận thêm bản ghi. Ta cần tìm theo một khóa hoặc một khoảng khóa. Đọc rời một khối tốn 4,1 ms, nên tìm nhị phân vẫn mất 36,9 ms, chưa đạt 10 ms.

Phần này đi qua bốn tính chất:
- đọc rời đắt;
- tệp xếp theo khóa thì tìm nhị phân được;
- một khối chứa nhiều mục, nên làm được chỉ mục nhiều mức;
- chèn làm tệp lệch thứ tự.

Bốn tính chất ghép thành B+-Tree. Sau đó là tìm điểm, tìm khoảng, chèn có tách nút, tính đúng, cận chiều cao và chi phí. Mạch kết thúc ở lec12-s02-16: có đệm thì còn 8,2 ms, dưới 10 ms.

Tôi kể được trọn hướng đi. Còn hai chỗ chưa trôi:
- **Không rút ra được từ trang chiếu (lec12-s02-04, lec12-s02-16):** vì sao chỉ mục 3 mức trên 10⁶ bản ghi chỉ tốn 12,3 ms (cộng khối dữ liệu là 16,4 ms), còn B+-Tree trên `takes`, nhỏ hơn 100 lần, lại tốn 20,5 ms. Vậy B+-Tree tiến hay lùi?
- **Không rút ra được từ trang chiếu (lec12-s02-16):** bước then chốt đưa 20,5 ms xuống 8,2 ms chỉ là một dòng trong bảng. Tôi không biết thuật toán đổi gì, bộ đệm lớn bao nhiêu, và vì sao không giữ luôn cả bảng 400 khối, khi 421 nút trong đã "vừa bộ đệm".

### 2. Các phương pháp

**QUÉT (lec12-s02-02)**
- *Ý tưởng:* trang không có câu ý tưởng riêng. Câu "Một lần so loại cả một phía" là ý tưởng của tìm nhị phân. Tôi tự suy ra: định vị một lần, rồi đọc liền mọi khối.
- *Từng bước:* định vị tới khối 1. Đọc lần lượt từng khối và xuất các bản ghi thỏa điều kiện. Nếu tìm theo khóa chính thì dừng ngay khi thấy bản ghi.
- *Vì sao giải được:* chỉ tốn một lần định vị, mà tính chất 1 (lec12-s02-01) nói định vị là phần đắt.
- *Vai trò:* mốc so sánh, 44 ms.

**TÌM-NHỊ-PHÂN-KHỐI (lec12-s02-02, lec12-s02-03)**
- *Ý tưởng:* đọc khối giữa, so v với khoảng khóa của khối đó, rồi bỏ một nửa đoạn.
- *Từng bước:* giữ đoạn khối [lo, hi]. Mỗi vòng định vị và đọc khối giữa, lấy khóa nhỏ nhất và lớn nhất của khối. Nếu v nằm trong khoảng đó thì tìm trong khối và kết thúc. Nếu v nhỏ hơn khóa nhỏ nhất thì kéo hi xuống, ngược lại đẩy lo lên.
- *Ví dụ 76766:* ba ngoặc [lo, hi] co dần và ba vòng ①②③ cho tôi kể lại trọn.
- *Khác QUÉT:* đọc ít khối hơn, nhưng mỗi khối tốn một lần định vị. Với 4 khối thì thua quét (12,3 > 4,4), với 400 khối thì thắng (36,9 < 44).
- *Còn thiếu:* trang không nói 36,9 ms vẫn trên 10 ms. Lý do chuyển sang tính chất 3 tôi chỉ đoán được qua tiêu đề lec12-s02-04.

**Chỉ mục thưa, chỉ mục nhiều mức (lec12-s02-04)**
- *Ý tưởng:* làm chỉ mục cho chỉ mục. Mỗi lần đọc một khối chỉ mục, ta chọn một trong 100 nhánh, thay vì một trong 2 nhánh như tìm nhị phân.
- *Từng bước:* trong khối chỉ mục, lấy mục có khóa lớn nhất ≤ v rồi đi xuống mức dưới. Hình phải minh họa: tìm 58583 thì mục (45565, 3) dẫn tới khối 3.
- *Vì sao giải được:* 3 lần đọc (12,3 ms) thay cho 14 lần đọc (57,4 ms).
- **Không rút ra được từ trang chiếu (lec12-s02-04):**
  - vì sao mức đáy là chỉ mục **dày**, trong khi hai mức trên và ví dụ bên phải đều là chỉ mục thưa;
  - vì sao chuyển từ `takes` sang một tệp 10⁶ bản ghi khác.

**Khối tràn (lec12-s02-05)**
- Chèn 32222 vào khối 2 đã đầy, nên bản ghi bị đưa xuống khối tràn ở cuối tệp. TÌM-NHỊ-PHÂN-KHỐI ở khối 2 báo "không có", phải đi theo con trỏ, tốn thêm 4,1 ms. Tôi kể lại được trọn.
- **Không rút ra được từ trang chiếu (lec12-s02-05):** "sắp lại" tốn bao nhiêu, để so với cách tách nút của B+-Tree.

**B+-Tree: TÌM-LÁ, CHỌN-CON, TÌM (lec12-s02-06 … lec12-s02-09)**
- *Ý tưởng:* mỗi nút là một khối và có tới n con. Lá giữ mọi khóa và nối với nhau theo thứ tự. Nút đầy thì tách đôi. Nút trong hoạt động như chỉ mục thưa.
- *Huy hiệu ①–④* ở lec12-s02-06 nối từng quyết định thiết kế với từng tính chất.
- *Từng bước:* bắt đầu từ gốc. Ở mỗi nút trong, chọn con ứng với khoảng chứa v, đọc con đó và ghi nó vào "đường". Tới lá thì tìm khóa bằng v và trả con trỏ bản ghi.
- *Ví dụ Katz:* < Mozart, rồi ≥ Gold, rồi trả P₂; tổng 4 lần đọc, 16,4 ms.
- *Khác chỉ mục nhiều mức:* có tách nút nên không cần khối tràn; lá nối với nhau.
- *Mờ (lec12-s02-07):* "bậc n" chỉ được hiểu ngầm qua bảng, tức n là số con tối đa. Nửa trên của trang trống, không có hình một nút.

**TÌM-KHOẢNG (lec12-s02-08, lec12-s02-09)**
- *Ý tưởng:* xuống lá chứa lb, rồi đi ngang dọc chuỗi lá.
- *Từng bước:* quét khóa của lá theo thứ tự tăng, xuất khóa nào ≥ lb, dừng khi gặp khóa > ub. Hết lá thì sang lá kế.
- *Ví dụ [El Said, Kim]:* kể được theo a–d (Einstein gạch, Mozart gạch, dừng).
- *Khác TÌM:* chỉ đi từ gốc xuống một lần, không quay lại gốc cho từng khóa.

**CHÈN, CHÈN-VÀO-CHA, TÁCH-LÁ, TÁCH-NÚT-TRONG, TẠO-GỐC-MỚI (lec12-s02-10 … lec12-s02-12)**
- *Ý tưởng:* đặt khóa vào lá. Nút nào thừa một mục thì tách đôi và đẩy một khóa lên cha, lặp lại dọc đường đi lên.
- *Từng bước:*
  - tìm lá như khi tìm kiếm và nhớ đường đi;
  - đặt v vào lá theo thứ tự; lá còn chỗ thì ghi rồi dừng;
  - lá thừa thì tách: khóa đầu của lá mới được **chép** lên cha và vẫn ở lá;
  - cha thừa con trỏ thì tách tại K_t: K_t **chuyển** lên và rời nút;
  - nút vừa tách là gốc thì tạo gốc mới.
- *Hình hai sơ đồ (lec12-s02-11):* phân biệt chép lên và chuyển lên chỉ bằng một cái nhìn.
- *Ví dụ Lamport:* kể lại được từng hàng; đáp án Gold; ghi 5 nút = 2 + 2 + 1.
- **Không rút ra được từ trang chiếu:**
  - số 7 trong "ghi 5 nút ≤ 7" (lec12-s02-12);
  - vì sao "Ghi 1 tới 2h_i + 1 nút" (lec12-s02-14);
  - cây "sau Adams" có sẵn chứ không được chạy tay (lec12-s02-12).

**Đệm ba mức trên (lec12-s02-16)**
- *Ý tưởng tôi đoán được:* giữ các nút trong trong bộ nhớ, mỗi truy vấn chỉ còn đọc lá và khối bản ghi.
- **Không rút ra được từ trang chiếu (lec12-s02-16):**
  - TÌM-LÁ đổi thế nào;
  - bộ đệm lớn bao nhiêu;
  - vì sao n = 20 ("giả định"), trong khi lec12-s02-06 ghi "thực tế n ≈ 100";
  - 421 nút trong nhiều hơn cả 400 khối của `takes`: đã giữ được 421 khối thì sao không giữ luôn cả bảng?

### 3. Các công thức chính

| Trang | Công thức | Kể lại bằng lời | Thiếu |
|---|---|---|---|
| s02-01 | 400·0,1 + 1·4 = 44; 400·0,1 + 400·4 = 1 640 ≈ 37·44; t_S + t_T = 41 t_T = 4,1 ms | Truyền 400 khối mất 40 ms, cộng 1 hoặc 400 lần định vị 4 ms. Đọc rời đắt gấp 37 lần. Màu của số khớp màu thanh trên hình. | Đủ. |
| s02-02 | t_S + b_r t_T | Một lần định vị cộng truyền mọi khối; xấu nhất 44 ms. | Thiếu trường hợp trung bình (khóa chính: khoảng b_r/2 khối). |
| s02-03 | (⌊log₂ b_r⌋ + 1)(t_S + t_T); 12,3 > 4,4; 36,9 < 44 | (1) số vòng chia đôi; (2) giá một lần đọc rời. | Đủ. Số 4,4 phải tự nhớ là giá quét 4 khối (s01-08). |
| s02-04 | ⌈log₁₀₀ 10⁶⌉ = 3; 14·4,1 = 57,4 > 12,3 | Mỗi mức chia 100 nhánh, 3 mức đủ cho 10⁶. Tìm nhị phân trên 10 000 khối chỉ mục dày cần 14 lần đọc. Nhãn mới "chưa kể khối dữ liệu" cho biết cả hai vế đều chưa cộng khối bản ghi. | Vì sao mức đáy dày; liên hệ với `takes`: **không rút ra được (lec12-s02-04)**. |
| s02-07 | ⌈(n−1)/2⌉…n−1 khóa; ⌈n/2⌉…n con | Mọi nút khác gốc đầy từ nửa. Cột "n = 4, cây" kiểm trên cây thật. | Đủ. |
| s02-09 | 4·4,1 = 16,4; m = 4 | 3 nút cộng 1 khối bản ghi; 4 tên khớp. | Đủ. |
| s02-12 | t = ⌈5/2⌉ = 3; 5 = 2 + 2 + 1 ≤ 7 | Nút tạm 5 con giữ 3 con; ghi 2 lá, 2 nút trong, 1 gốc. | Số 7: **không rút ra được (lec12-s02-12)**. |
| s02-14 | ⌊n/2⌋ ≥ ⌈(n−1)/2⌉ (n = 4: 2 ≥ 2); ⌊(n+1)/2⌋ ≥ ⌈n/2⌉; ghi 1 tới 2h_i + 1 | Nửa nhỏ hơn sau khi tách vẫn đạt độ đầy tối thiểu. | Dòng nút trong chưa có số kiểm. 2h_i + 1: **không rút ra được (lec12-s02-14)**. |
| s02-15 | N ≥ 2·⌈n/2⌉^{h_i−2}·⌈(n−1)/2⌉ > ⌈n/2⌉^{h_i−1} ⇒ h_i ≤ ⌈log N⌉ | (1) gốc ít nhất 2 con; (2) mỗi mức nút trong nhân ít nhất ⌈n/2⌉; (3) mỗi lá ít nhất ⌈(n−1)/2⌉ khóa. Hình 4 → 8 → 16 khóa khớp từng thừa số. | Bước "⇒" (lấy log, làm tròn) và ý nghĩa dòng "n = 3: 2 = ⌈3/2⌉": **không rút ra được (lec12-s02-15)**. |
| s02-16 | (h_i+1)(t_S+t_T); 2(t_S+t_T); 1 + n + n² | Mỗi mức đọc một nút, cộng một khối bản ghi. Có đệm thì chỉ còn đọc lá và bản ghi. | n = 20, dung lượng bộ đệm, 421 > 400: **không rút ra được (lec12-s02-16)**. "Mọi trường hợp" sai khi khóa vắng: khi đó chỉ đọc h_i khối. |
| s02-17 | h_i + ⌊m/⌈(n−1)/2⌉⌋ + 1; t_S + b t_T; m(t_S + t_T); (4 + m)·4,1 ≤ 44 ⟺ m ≤ 6 | (1) gốc tới lá; (2) các lá giữa; (3) lá cuối. Ví dụ ra 3 + 1 + 1 = 5 ≤ 6, khớp nhãn a, c, d ở s02-09. | b là số khối gì; "không phân cụm, một lá" nghĩa là gì; chỉ mục trên thuộc tính nào: **không rút ra được (lec12-s02-17)**. |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất trước | Trang | Hiện trạng | Đánh giá |
|---|---|---|---|
| Trang Cải tiến "đệm ba mức trên", đi vòng rút gọn (ưu tiên 1) | sau s02-17 | Không có. | **Chưa.** |
| Lý do n = 20, dung lượng bộ đệm | s02-16 | Vẫn chỉ có "(giả định)" và "421: vừa bộ đệm". | **Chưa.** |
| s02-04 dùng cùng mô hình chi phí với các trang sau | s02-04 | Thêm nhãn "chưa kể khối dữ liệu". | **Một phần, nhỏ.** Sinh viên biết 12,3 chưa gồm khối dữ liệu, nhưng mâu thuẫn 16,4 ms so với 20,5 ms vẫn còn; chưa có lý do mức đáy dày. |
| Số kiểm n = 4 ở cột "Giữ" | s02-14 | Có "n = 4: 2 ≥ 2" cho TÁCH-LÁ. | **Tốt, nhưng mới một nửa.** TÁCH-NÚT-TRONG chưa có "⌊5/2⌋ = 2 ≥ 2". |
| Hình "thẻ thừa đi lên", lập luận 2h_i + 1 | s02-14, s02-12 | Không đổi. | **Chưa.** Việc này giờ quan trọng hơn, vì s06-03 và s07-02b dùng lại 2h_i + 1 như kết quả đã có. |
| Chuyển bất biến TÌM về trang tính đúng; tính đúng TÌM-KHOẢNG | s02-16 → s02-14 | Không đổi. | Chưa. |
| Bước lấy log; phản ví dụ n = 3 | s02-15 | Không đổi. | Chưa. |
| Định nghĩa b; thuộc tính không phân cụm; "m ≥ 7 thì quét rẻ hơn"; hình chuỗi lá | s02-17 | Không đổi. | Chưa. |
| Hình giải phẫu nút | s02-07 | Nửa trên trang vẫn trống. | Chưa. |
| Điểm dễ sai và mã mẫu | s02-13 | Vẫn 5 dòng. | Chưa. Mạch 3 (s03-08) và mạch 4 (s04-04) đều có mã, riêng mạch 2 không có. |
| Bất biến TÌM hiện dần | s02-09 | Không đổi. | Chưa. |
| Câu chuyển ý; dòng ứng dụng; ý tưởng QUÉT; hàng Adams; giá sắp lại tệp | s02-03, s02-06, s02-02, s02-12, s02-05 | Không đổi. | Chưa. |

**Tóm lại:** vòng này chỉ có hai chỉnh sửa vi mô. Hai lỗ lớn nhất vẫn còn nguyên:
- **cải tiến đệm:** đây là điểm hứa ngay ở s02-00;
- **2h_i + 1:** các mạch 6 và 7 đã dựa vào kết quả này.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Vị trí | Lệch |
|---|---|---|
| Bài toán | s01-06; s02-00 nhắc 36,9 ms → 10 ms | Lệch nhẹ: s02-00 không nhắc ba yêu cầu (điểm, khoảng, chèn). Chấp nhận được. |
| Ví dụ | s01-07/08; dùng lại ở s02-03 | Ổn. |
| Ứng dụng thực tế | chỉ có ở s01-10 | **Lệch:** mạch 2 không có câu nào về vai trò của B+-Tree trong hệ CSDL thật. |
| Tính chất | s02-01 … s02-05 | Đúng chỗ. Lệch: s02-04 đổi sang tệp 10⁶ bản ghi, không nối lại với `takes`. |
| Thuật toán phụ, vòng rút gọn | QUÉT, TÌM-NHỊ-PHÂN-KHỐI (s02-02/03); chỉ mục nhiều mức (s02-04) | QUÉT thiếu câu ý tưởng. Chỉ mục nhiều mức không có mã giả (CHỌN-CON ở s02-08 bao hàm nó nhưng đến muộn). |
| Ý tưởng | s02-06 | Tốt. |
| Định nghĩa | s02-07 | Đúng chỗ, nhưng chỉ có chữ. |
| Mã giả + ví dụ ngay sau, hiện dần | TÌM: s02-08 → s02-09 (8 lớp); CHÈN: s02-10/11 → s02-12 (7 lớp) | **Đúng.** Hàm con có tên, CHÈN-VÀO-CHA gọi lại chính nó. |
| Cài đặt | s02-13 | Đúng chỗ nhưng mỏng: không có mã, không nêu điểm dễ sai. |
| Đánh giá | s02-14 … s02-17 | **Lệch:** (a) bất biến TÌM nằm ở trang chi phí; không có tính đúng TÌM-KHOẢNG. (b) 2h_i + 1 không có lập luận. (c) Không có bộ nhớ (số lá, độ đầy ≥ 50 %). (d) Chèn không có số lần đọc và không ra ms. (e) Không có trường hợp trung bình. Truy vấn điểm ghi "mọi trường hợp" nhưng bỏ sót khóa vắng. |
| Cải tiến | — | **Thiếu hẳn.** Đệm ba mức là kết quả then chốt nhưng chỉ là một dòng trong bảng. |
| Hiện dần theo lượt bấm | s02-03, s02-09, s02-12 | Lệch: s02-04, s02-15, s02-17 hiện cùng lúc. Chứng minh ở s02-15 và công thức ba phần ở s02-17 rất hợp để hiện theo từng thừa số. |
| Bài tập cuối mạch | s02-18 | Đúng: bài 12.2 nối với TÁCH-LÁ. |

---

## Góp ý theo trang

### 1. Trang mới "Cải tiến: giữ nút trong trong bộ đệm" (đặt sau lec12-s02-17), ưu tiên cao nhất

Đây là chỗ khép lời hứa của s02-00, nên cần đi vòng rút gọn:

- **Ý tưởng (một dòng):** "Mọi truy vấn đều đi qua gốc và các nút trong; chúng ít hơn lá nhiều lần ⇒ đọc một lần, giữ trong bộ đệm (s01-04b)."
- **Mã giả:**
  ```
  ĐỌC-NÚT(C)
    nếu C trong bộ đệm: trả C          ▷ 0 ms
    đọc C từ đĩa                         ▷ 4,1 ms
    nếu C là nút trong: giữ C trong bộ đệm
    trả C
  ▷ TÌM-LÁ, TÌM-KHOẢNG: thay "đọc C" bằng ĐỌC-NÚT(C)
  ```
- **Chi phí:**
  - lần đầu 5 khối; từ lần sau 2 khối (lá và bản ghi) = 8,2 ms < 10;
  - bộ nhớ = số nút trong;
  - khi chèn: tách nút trong thì cập nhật cả bản trong bộ đệm.
- **Hình:**
  - trái: một cột 5 ô "gốc · mức 2 · mức 3 · lá · bản ghi"; ba ô trên tô nền, ghi "bộ đệm: 0 ms"; hai ô dưới viền đậm, ghi "đĩa: 4,1 ms";
  - phải: hai làn lấy lại từ s01-04b, 5 × 4,1 và 2 × 4,1, có vạch đứt 10 ms.
- **Sửa số 421:** 1 + n + n² chỉ là cận trên, và nó lớn hơn cả bảng 400 khối. Nên đếm theo độ đầy thật:
  - lá ≥ ⌈10 000/19⌉ = 527 và ≤ 10 000/10 = 1 000;
  - mức 3 ≤ 100 nút, mức 2 ≤ 10 nút, cộng gốc;
  - vậy nút trong ≤ 111, khoảng một phần mười số lá.

  Đồng thời ghi giả thiết "bộ đệm chia cho nhiều bảng và chỉ mục; mỗi chỉ mục chỉ được giữ phần nhỏ, đó là các nút trong". Như vậy câu hỏi "sao không giữ cả bảng?" có câu trả lời ngay trên trang.

### 2. lec12-s02-16 và lec12-s02-04: gỡ mâu thuẫn 16,4 ms và 20,5 ms

- **s02-16:** thay "(giả định)" bằng lý do có số liệu, ví dụ: "khóa `takes` ghép 5 thuộc tính, mỗi mục khoảng 200 byte; khối 4 KB ⇒ n ≈ 20 (n ≈ 100 khi khóa ngắn, s02-06)".
- **s02-16, thêm một dòng so sánh:** "chỉ mục tĩnh thưa trên `takes`: 400 mục ⇒ 2 mức + 1 khối dữ liệu = 12,3 ms, nhanh hơn 20,5 ms, nhưng hỏng khi chèn (s02-05). B+-Tree trả thêm 2 lần đọc để chèn tại chỗ, rồi lấy lại bằng bộ đệm." Dòng này nói rõ cái giá và cái được của B+-Tree.
- **s02-04:**
  - đổi nhãn thành "3 mức + 1 khối dữ liệu = 4 lần đọc = 16,4 ms" cho cùng mô hình với s02-09;
  - thêm lý do mức đáy dày: "tệp không xếp theo khóa này ⇒ mỗi bản ghi cần một mục".

### 3. lec12-s02-14 và lec12-s02-12: lập luận 2h_i + 1

- **Hình "thẻ thừa đi lên":** vẽ đường gốc → lá theo chiều dọc, h_i = 3. Ở mỗi mức có một thẻ "+1 mục" đi lên:
  - lá "4 > 3" tách 2 | 2, ghi 2 nút;
  - nút trong "5 > 4" tách 3 | 2, ghi 2 nút;
  - gốc tách, ghi 2 nút, cộng gốc mới 1 nút;
  - tổng: 2 + 2 + 2 + 1 = 7 = 2h_i + 1.

  Đặt cạnh trường hợp Lamport (gốc không tách): 2 + 2 + 1 = 5.
- **s02-12:** đổi "ghi 5 nút ≤ 7" thành "ghi 5 nút ≤ 2·3 + 1 = 7 (khi cả gốc tách)".
- **Cột "Giữ" ở s02-14:** thêm "n = 4: ⌊5/2⌋ = 2 ≥ 2" cho TÁCH-NÚT-TRONG.
- **Bất biến:** chuyển dòng "Bất biến: v có thì nằm dưới C" từ s02-16 về đây. Thêm tính đúng của TÌM-KHOẢNG: "lá nối theo khóa ⇒ đi ngang không bỏ sót khóa nào trong [lb, ub]".
- **Đánh giá chèn bằng ms:** đọc h_i = 4 nút, ghi 1 tới 9 nút. Tốt nhất (4 + 1)·4,1 = 20,5 ms; xấu nhất (4 + 9)·4,1 = 53,3 ms. Đặt cạnh "sắp lại tệp ≈ đọc + ghi 400 khối ≈ 88 ms" của s02-05.

### 4. lec12-s02-15: chứng minh cận chiều cao

- Thêm bước "⇒": "⌈n/2⌉^{h_i−1} < N ⇒ h_i − 1 < log_{⌈n/2⌉} N ⇒ h_i ≤ ⌈log_{⌈n/2⌉} N⌉ (h_i nguyên)". Ghi thêm "h_i ≥ 2; h_i = 1 hiển nhiên".
- Viết dòng n = 3 thành phản ví dụ có hệ quả: "n = 3: gốc 2 con, mỗi lá 1 khóa, N = 2, h_i = 2 > ⌈log₂ 2⌉ = 1 ⇒ cần n ≥ 4".
- Hiện dần theo lượt bấm: cây 4 khóa → 8 khóa → 16 khóa → thừa số (1) → (2) → (3) → bước log.

### 5. lec12-s02-17: chi phí truy vấn khoảng

- Thay nhãn rời "không phân cụm, một lá" bằng câu đầy đủ: "Không phân cụm (ví dụ chỉ mục trên grade, như s06-01): m bản ghi nằm rải rác, mỗi bản ghi một lần đọc rời; giả sử m con trỏ nằm trong một lá. m ≥ 7 thì quét rẻ hơn." Câu "m ≥ 7" là thứ s06-01 và s06-02 dùng lại.
- Định nghĩa b ngay trên trang: "b: số khối liền nhau chứa m bản ghi khớp".
- **Hình chuỗi lá, hiện dần:**
  - lá đầu gắn (1) cùng đường từ gốc;
  - các lá giữa tô đậm gắn (2), ghi "≥ ⌈(n−1)/2⌉ khóa khớp mỗi lá";
  - lá cuối gắn (3);
  - bên dưới là hai cách lấy bản ghi: phân cụm thì 1 mũi tên tới một dải b khối liền; không phân cụm thì m mũi tên tới m khối rời.

### 6. lec12-s02-07 và lec12-s02-13

- **s02-07:** dùng nửa trên đang trống để vẽ hình giải phẫu nút:
  - nút trong `P₁ | K₁ | P₂ | K₂ | P₃`, dưới mỗi P_j ghi [K_{j−1}, K_j), hai đầu ghi K₀ = −∞ và K_p = +∞;
  - lá `K₁→bản ghi | K₂→bản ghi | K₃→bản ghi | →lá kế`;
  - chú thích "bậc n = số con trỏ tối đa của một nút".
- **s02-13:** thêm 6–8 dòng mã `tach_la` theo đúng khuôn của s03-08 và s04-04. Thêm các điểm dễ sai:
  - nút tạm có n khóa hoặc n + 1 con trỏ, chỉ tồn tại trong bộ nhớ;
  - khóa trùng thì ghép định danh bản ghi vào khóa;
  - cập nhật con trỏ lá kế khi tách;
  - chỉ số trong mã giả tính từ 1, trong Python tính từ 0.

### 7. Sửa nhẹ

- **lec12-s02-09:** biến khung "nếu có, Katz ở đây" thành bất biến hiện dần: khung đứt thu nhỏ qua ba lượt bấm, cả cây → cây con trái → lá Gold, Katz, Kim.
- **lec12-s02-03:** thêm câu chuyển ý: "36,9 > 10 ms: mỗi lần đọc chỉ loại một nửa; muốn ít lần đọc hơn, mỗi lần đọc phải loại nhiều hơn → tính chất 3". Ghi "4,4 (quét)".
- **lec12-s02-06:** thêm dòng ứng dụng: "chỉ mục mặc định của hệ CSDL; truy vấn El Said tới Kim (s01-10)". Nối "④ cao lên ở gốc" với "lá cùng mức" bằng mũi tên "⇒".
- **lec12-s02-02:** thêm câu ý tưởng cho QUÉT ("một lần định vị, đọc liền") và trường hợp trung bình.
- **lec12-s02-10:** đổi "lá đầy thì tách đôi" thành "lá thừa (n khóa) thì tách đôi" cho khớp với s02-14.
- **lec12-s02-12:** thêm một hàng nhỏ "Adams: [Adams, Brandt, Califieri, Crick] → [Adams, Brandt] | [Califieri, Crick], chép Califieri".
- **lec12-s02-16:** đổi "khối đọc, mọi trường hợp: h_i + 1" thành "có v: h_i + 1; không có: h_i".

## Ưu tiên sửa

1. Trang Cải tiến (ĐỌC-NÚT, 8,2 ms, số nút trong thật ≤ 111 thay cho 421) và lý do n = 20 ở lec12-s02-16.
2. Lập luận 2h_i + 1 (lec12-s02-14, lec12-s02-12), vì mạch 6 và mạch 7 dựa vào nó.
3. Gỡ mâu thuẫn 16,4 ms và 20,5 ms (lec12-s02-04, lec12-s02-16).
4. Bước log và phản ví dụ n = 3 (lec12-s02-15).
5. Câu không phân cụm và "m ≥ 7" (lec12-s02-17).
6. Hình nút (lec12-s02-07) và mã mẫu (lec12-s02-13).
7. Các sửa nhẹ ở mục 7.

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 8,0 |
