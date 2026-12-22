# Nhận xét của Claude CLI (thay Codex): mạch 2 "Tìm bản ghi theo khóa trên đĩa và B+-Tree", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9` cộng thay đổi chưa commit; 20 trang (lec12-s02-00, lec12-s02-01, lec12-s02-02, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07, lec12-s02-08, lec12-s02-09, lec12-s02-10, lec12-s02-11, lec12-s02-12, lec12-s02-13, lec12-s02-14, lec12-s02-15, lec12-s02-16, lec12-s02-17, lec12-s02-17b, lec12-s02-18).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-gd3-2026-12-22-vong4.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Ảnh đính kèm là 20 trang của phần này, đúng thứ tự trình chiếu (lec12-s02-00, lec12-s02-01, lec12-s02-02, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07, lec12-s02-08, lec12-s02-09, lec12-s02-10, lec12-s02-11, lec12-s02-12, lec12-s02-13, lec12-s02-14, lec12-s02-15, lec12-s02-16, lec12-s02-17, lec12-s02-17b, lec12-s02-18), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s02-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sau chỉnh sửa: Mạch 2 "Tìm bản ghi theo khóa trên đĩa và B+-Tree" (lec12-s02-00 … lec12-s02-18, 20 trang)

## Tóm tắt

Vòng này sửa được nhiều hơn hẳn vòng trước, và đã lấp chỗ hổng lớn nhất:

- **Trang mới lec12-s02-17b "Cải tiến: giữ nút trong trong bộ đệm".** Trang có câu ý tưởng, mã giả ĐỌC-NÚT, câu "TÌM-LÁ gọi ĐỌC-NÚT thay cho đọc C", hai làn thời gian 20,5 / 8,2 ms với vạch 10 ms, và kết luận "2 khối thay 5, dưới 10 ms". Điều s02-00 hứa nay đã được giữ ngay trong mạch.
- **lec12-s02-16:** số "421: vừa bộ đệm" (sai, vì lớn hơn cả bảng) đã đổi thành "≤ 1 + 10 + 100 = 111 nút trong". Dòng khối đọc đã tách "có v: h_i + 1; không có: h_i". Kết luận nay nói thẳng "đệm rỗng … trên mục tiêu 10 ms".
- **lec12-s02-15:** đã thêm bước lấy log "⇒ h_i − 1 < log N ⇒ h_i ≤ ⌈log N⌉".
- **lec12-s02-14:** bất biến của TÌM đã chuyển về đây. TÁCH-NÚT-TRONG có số kiểm "n = 4: ⌊5/2⌋ = 2 ≥ 2". Có câu lý do một dòng "mỗi mức tách 2, gốc mới 1".

Còn lại ba lỗ:

1. Lý do chọn n = 20 và cách ra hai số 10, 100 trong "1 + 10 + 100". Cả trang cải tiến dựa vào hai điều này.
2. Trang chi phí khoảng (s02-17) chưa đổi gì.
3. Trang cài đặt (s02-13) và trang định nghĩa (s02-07) vẫn chỉ có chữ.

---

## Kể lại như sinh viên

*Tôi chỉ đọc ảnh và chữ trên 20 trang. Từ mạch 1, tôi đã biết:*
- *t_S = 4 ms, t_T = 0,1 ms;*
- *`takes` có 10 000 bản ghi, 400 khối, xếp theo khóa chính;*
- *mục tiêu 10 ms mỗi truy vấn;*
- *ví dụ 76766 và bốn làn 44 / 36,9 / 20,5 / 8,2 ms (lec12-s01-04b);*
- *bộ đệm giữ khối vừa đọc.*

### 1. Ý đồ của phần này

Bảng `takes` nằm trên đĩa và vẫn nhận thêm bản ghi. Ta cần tìm theo một khóa hoặc một khoảng khóa trong 10 ms. Tìm nhị phân mất 36,9 ms vì mỗi bước là một lần đọc rời 4,1 ms.

Phần này rút ra bốn tính chất: định vị đắt; tệp xếp theo khóa; một khối chứa nhiều mục; chèn làm lệch thứ tự. Bốn tính chất ghép thành B+-Tree, rồi lần lượt đến tìm điểm, tìm khoảng, chèn có tách nút, tính đúng, cận chiều cao và chi phí. Mạch khép lại ở lec12-s02-17b: giữ nút trong trong bộ đệm thì còn 2 lần đọc, 8,2 ms, dưới 10 ms.

Tôi kể lại được trọn hướng đi. Vòng trước, chỗ "8,2 ms từ đâu ra" còn bị đứt; nay đã liền.

### 2. Các phương pháp

**QUÉT (lec12-s02-02)**
- *Ý tưởng:* trang không có câu ý tưởng riêng cho QUÉT. Câu "Một lần so loại cả một phía" thuộc về tìm nhị phân. Tôi tự suy ra: định vị một lần, rồi đọc liền mọi khối.
- *Từng bước:* định vị tới khối 1; đọc lần lượt từng khối, xuất bản ghi thỏa; tìm theo khóa chính thì dừng khi đã thấy.
- *Vì sao giải được:* chỉ một lần định vị (tính chất 1, lec12-s02-01).
- *Vai trò:* mốc 44 ms (xấu nhất). Trường hợp trung bình không có trên trang.

**TÌM-NHỊ-PHÂN-KHỐI (lec12-s02-02, lec12-s02-03)**
- *Ý tưởng:* đọc khối giữa, so v với khoảng [Kmin, Kmax] của khối đó, bỏ nửa không chứa v.
- *Từng bước:* giữ đoạn khối [lo, hi]. Mỗi vòng định vị và đọc khối giữa. v nằm trong khoảng của khối thì tìm trong khối rồi xong. v nhỏ hơn Kmin thì kéo hi xuống, ngược lại đẩy lo lên.
- *Ví dụ 76766:* ba ngoặc co dần và ba vòng ①②③ giúp tôi kể lại trọn. Bất biến "nếu v có, khối chứa v thuộc [lo, hi]" hiện ở lượt bấm 4.
- *Khác QUÉT:* đọc ít khối hơn, nhưng khối nào cũng tốn một lần định vị. Với 4 khối thì thua (12,3 > 4,4); với 400 khối thì thắng (36,9 < 44).
- *Chỗ hẫng:* trang không nói 36,9 ms vẫn trên 10 ms. Lý do sang tính chất 3, tôi chỉ đoán được qua tiêu đề lec12-s02-04.

**Chỉ mục thưa, chỉ mục nhiều mức (lec12-s02-04)**
- *Ý tưởng:* mỗi lần đọc một khối chỉ mục, ta chọn một trong 100 nhánh thay vì một trong 2.
- *Từng bước:* trong khối chỉ mục, lấy mục có khóa lớn nhất ≤ v, rồi đi xuống khối nó trỏ tới. Ví dụ: tìm 58583 thì đi theo mục (45565, 3) tới khối 3.
- *Vì sao giải được:* 3 lần đọc (12,3 ms) thay cho 14 lần (57,4 ms).
- **Không rút ra được từ trang chiếu (lec12-s02-04):**
  - vì sao mức đáy là chỉ mục **dày**, trong khi ví dụ bên phải là chỉ mục thưa;
  - vì sao đổi sang tệp 10⁶ bản ghi thay cho `takes`;
  - cho `takes` thì chỉ mục này tốn bao nhiêu.

**Khối tràn (lec12-s02-05)**
- Chèn 32222 vào khối 2 đã đầy nên bản ghi sang khối tràn ở cuối tệp. Tìm nhị phân báo "không có" ở khối 2, phải theo con trỏ, mất thêm 4,1 ms. Kể lại được trọn.
- **Không rút ra được từ trang chiếu (lec12-s02-05):** "sắp lại" tệp tốn bao nhiêu, để sau này so với tách nút.

**B+-Tree: TÌM-LÁ, CHỌN-CON, TÌM (lec12-s02-06 … lec12-s02-09)**
- *Ý tưởng:* mỗi nút là một khối, có tới n con. Nút trong hoạt động như chỉ mục thưa. Lá giữ mọi khóa và nối với nhau. Nút đầy thì tách đôi. Bốn huy hiệu ①–④ nối từng quyết định với từng tính chất.
- *Từng bước:* từ gốc, ở mỗi nút trong chọn con có khoảng [K_{j−1}, K_j) chứa v, đọc con đó, ghi nó vào "đường". Tới lá thì tìm khóa bằng v và trả con trỏ bản ghi.
- *Ví dụ Katz:* < Mozart, rồi ≥ Gold, rồi trả P₂; 4 lần đọc, 16,4 ms.
- *Khác chỉ mục nhiều mức:* có tách nút nên không cần khối tràn; lá nối nhau nên tìm khoảng được.
- *Mờ:* "bậc n" chỉ hiểu ngầm qua cột "tới n con" (lec12-s02-07).

**TÌM-KHOẢNG (lec12-s02-08, lec12-s02-09)**
- *Ý tưởng:* đi xuống lá chứa lb, rồi đi ngang dọc chuỗi lá.
- *Từng bước:* quét khóa của lá theo thứ tự tăng, xuất khóa ≥ lb, dừng ở khóa đầu tiên > ub; hết lá thì sang lá kế.
- *Ví dụ [El Said, Kim]:* kể được theo a–d (Einstein bị gạch, Mozart bị gạch rồi dừng).
- *Khác TÌM:* chỉ đi từ gốc xuống một lần.

**CHÈN, CHÈN-VÀO-CHA, TÁCH-LÁ, TÁCH-NÚT-TRONG, TẠO-GỐC-MỚI (lec12-s02-10 … lec12-s02-12)**
- *Ý tưởng:* đặt khóa vào lá. Nút nào thừa một mục thì tách đôi và đưa một khóa lên cha, lặp lại dọc đường đi lên.
- *Từng bước:*
  - tìm lá và nhớ đường đi;
  - đặt v vào lá; lá còn chỗ thì ghi rồi dừng;
  - lá thừa thì giữ ⌈n/2⌉ khóa đầu, khóa đầu của lá mới được **chép** lên cha;
  - cha thừa con trỏ thì tách tại K_t, K_t **chuyển** lên và rời nút;
  - nút vừa tách là gốc thì tạo gốc mới.
- *Hình hai sơ đồ (lec12-s02-11):* thấy ngay khác biệt giữa chép và chuyển.
- *Ví dụ Lamport:* kể được từng hàng; đáp án Gold; ghi 5 nút = 2 + 2 + 1.
- *Chỗ hẫng (lec12-s02-12):* số 7 trong "ghi 5 nút ≤ 7" chưa giải thích được lúc đọc tới trang này. Phải sang lec12-s02-14 mới gặp 2h_i + 1. Cây "sau Adams" có sẵn, không được chạy tay.

**Đệm nút trong: ĐỌC-NÚT (lec12-s02-17b, mới)**
- *Ý tưởng:* nút trong ít và vừa bộ đệm, nên chỉ còn phải đọc lá và khối bản ghi.
- *Từng bước:* muốn đọc nút C: C đã ở bộ đệm thì trả ngay; chưa có thì đọc từ đĩa, và nếu C là nút trong thì giữ lại. TÌM-LÁ gọi ĐỌC-NÚT thay cho lệnh đọc.
- *Vì sao giải được:* hai làn cùng tỉ lệ cho thấy 5 ô (20,5 ms) còn 2 ô (8,2 ms), nằm trái vạch 10 ms.
- *Khác bản trước:* thuật toán không đổi; chỉ đổi chỗ lấy nút.
- **Không rút ra được từ trang chiếu (lec12-s02-17b, lec12-s02-16):**
  - vì sao n = 20 ("giả định"), trong khi lec12-s02-06 ghi "thực tế n ≈ 100";
  - **10 và 100 trong "1 + 10 + 100" ở đâu ra.** Với n = 20, tôi nhân số con tối đa thì được 1 + 20 + 400;
  - bộ đệm lớn bao nhiêu, và vì sao chỉ giữ nút trong mà không giữ lá hay cả bảng;
  - truy vấn đầu tiên (đệm còn rỗng) tốn bao nhiêu;
  - khi CHÈN tách một nút trong thì bản trong bộ đệm được xử lý thế nào.

### 3. Các công thức chính

| Trang | Công thức | Kể lại bằng lời | Thiếu |
|---|---|---|---|
| s02-01 | 400·0,1 + 1·4 = 44; 400·0,1 + 400·4 = 1 640 ≈ 37·44; t_S + t_T = 41 t_T = 4,1 | Truyền 400 khối mất 40 ms, cộng 1 hoặc 400 lần định vị 4 ms; đọc rời đắt gấp khoảng 37 lần. Màu số khớp màu thanh. | Đủ. |
| s02-02 | t_S + b_r t_T | Một lần định vị cộng truyền mọi khối; xấu nhất 44 ms. | Thiếu trung bình. |
| s02-03 | (⌊log₂ b_r⌋ + 1)(t_S + t_T) | (1) số vòng chia đôi × (2) giá một lần đọc rời. 12,3 > 4,4 và 36,9 < 44 cho thấy điểm hòa vốn. | Số 4,4 phải tự nhớ là giá quét 4 khối (s01-08). |
| s02-04 | ⌈log₁₀₀ 10⁶⌉ = 3; 14·4,1 = 57,4 > 12,3 | Mỗi mức chia 100 nhánh. Tìm nhị phân trên 10 000 khối chỉ mục dày cần 14 lần đọc. | Lý do mức đáy dày; số liệu cho `takes`: **không rút ra được (lec12-s02-04)**. |
| s02-07 | ⌈(n−1)/2⌉…n−1 khóa; ⌈n/2⌉…n con | Nút khác gốc đầy ít nhất một nửa. Cột "n = 4" kiểm trên cây thật. | Đủ. |
| s02-09 | 4·4,1 = 16,4; m = 4 | 3 nút cộng 1 khối bản ghi. | Đủ. |
| s02-12 | t = ⌈5/2⌉ = 3; 5 = 2 + 2 + 1 ≤ 7 | Nút tạm 5 con giữ 3 con; ghi 2 lá, 2 nút trong, 1 gốc. | Số 7 chỉ hiểu được sau s02-14. |
| s02-14 | ⌊n/2⌋ ≥ ⌈(n−1)/2⌉; ⌊(n+1)/2⌋ ≥ ⌈n/2⌉; ghi 1 tới 2h_i + 1 | Nửa nhỏ hơn sau khi tách vẫn đạt độ đầy tối thiểu; mỗi mức tách ghi 2 nút, gốc mới ghi 1. | Đủ ở mức một dòng; chưa có hình. |
| s02-15 | N ≥ 2·⌈n/2⌉^{h_i−2}·⌈(n−1)/2⌉ > ⌈n/2⌉^{h_i−1} ⇒ … | (1) gốc ít nhất 2 con; (2) mỗi mức nút trong nhân ít nhất ⌈n/2⌉; (3) mỗi lá ít nhất ⌈(n−1)/2⌉ khóa. Hình 4 → 8 → 16 khóa khớp từng thừa số. Bước lấy log nay đã có. | Dòng "n = 3: 2·1 = ⌈3/2⌉ ⇒ n ≥ 4" chỉ cho biết bất đẳng thức chặt hỏng. Không thấy định lý **sai** với n = 3. |
| s02-16 | (h_i+1)(t_S+t_T); ≤ 1 + 10 + 100 | Mỗi mức đọc một nút, cộng một khối bản ghi. | n = 20 và hai số 10, 100: **không rút ra được (lec12-s02-16)**. |
| s02-17 | h_i + ⌊m/⌈(n−1)/2⌉⌋ + 1; t_S + b t_T; m(t_S+t_T); (4 + m)·4,1 ≤ 44 ⟺ m ≤ 6 | (1) gốc tới lá; (2) lá giữa; (3) lá cuối. Ví dụ 3 + 1 + 1 = 5 ≤ 6 khớp nhãn a, c, d. | b là gì; "không phân cụm, một lá" nghĩa là gì; chỉ mục trên thuộc tính nào: **không rút ra được (lec12-s02-17)**. |
| s02-17b | 2 khối thay 5 (8,2 so với 20,5 ms) | Đệm 3 mức trên thì chỉ đọc lá và bản ghi. | Không có công thức tổng quát 2(t_S + t_T), không có bộ nhớ, không có truy vấn đầu tiên. |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất trước | Trang | Hiện trạng | Đánh giá |
|---|---|---|---|
| Trang Cải tiến, đi vòng rút gọn (ưu tiên 1) | s02-17b | Có ý tưởng, ĐỌC-NÚT, câu "TÌM-LÁ gọi ĐỌC-NÚT", hình 5 ô và hai làn, kết luận. | **Tốt.** Còn thiếu: vì sao chỉ giữ nút trong; công thức chi phí tổng quát; truy vấn đầu tiên; ảnh hưởng tới CHÈN và TÌM-KHOẢNG; hiện dần. |
| Sửa số 421 | s02-16 | Thành "≤ 1 + 10 + 100", "≤ 111". | **Đúng số, thiếu cách tính.** Sinh viên sẽ nhân n = 20 thành 1 + 20 + 400. |
| Lý do n = 20 | s02-16 | Vẫn "(giả định)". | **Chưa.** Vẫn mâu thuẫn với "thực tế n ≈ 100" ở s02-06. |
| Khối đọc khi khóa vắng | s02-16 | "có v: h_i + 1; không có: h_i". | **Tốt.** |
| Chuyển bất biến TÌM về trang tính đúng | s02-14 | Có. | **Tốt.** Vẫn chưa có tính đúng của TÌM-KHOẢNG. |
| Số kiểm cho TÁCH-NÚT-TRONG | s02-14 | "n = 4: ⌊5/2⌋ = 2 ≥ 2". | **Tốt.** |
| Lập luận 2h_i + 1, hình "thẻ thừa đi lên" | s02-14, s02-12 | Có câu "mỗi mức tách 2, gốc mới 1"; không có hình; s02-12 vẫn ghi "≤ 7" trơn. | **Một phần.** |
| Bước lấy log; phản ví dụ n = 3; hiện dần | s02-15 | Có bước log; dòng n = 3 không đổi; không hiện dần. | **Một phần**, phần chính đã xong. |
| Mô hình chi phí chung, lý do mức đáy dày | s02-04 | Không đổi. | **Chưa.** |
| Định nghĩa b, câu không phân cụm, "m ≥ 7 thì quét", hình chuỗi lá | s02-17 | Không đổi. | **Chưa.** |
| Hình giải phẫu nút | s02-07 | Nửa trên trang vẫn trống. | **Chưa.** |
| Mã mẫu và điểm dễ sai | s02-13 | Vẫn 5 dòng. | **Chưa.** |
| Bất biến TÌM hiện dần trên hình | s02-09 | Không đổi. | Chưa. |
| Câu chuyển ý, dòng ứng dụng, ý tưởng QUÉT, hàng Adams, giá sắp lại tệp, "lá thừa (n khóa)" | s02-03, s02-06, s02-02, s02-12, s02-05, s02-10 | Không đổi. | Chưa. |
| Chi phí chèn ra ms; bộ nhớ | s02-14/16 | Không có. | Chưa. |

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Vị trí | Lệch |
|---|---|---|
| Bài toán | s01-06; s02-00 nhắc 36,9 ms → 10 ms | Nhẹ: s02-00 không nêu ba yêu cầu (điểm, khoảng, chèn). Tiêu đề phụ có thể nói luôn "dưới 10 ms khi giữ nút trong trong bộ đệm" cho khớp với trang khép mạch s02-17b. |
| Ví dụ | s01-07/08, dùng lại ở s02-03 | Ổn. |
| Ứng dụng thực tế | chỉ có ở s01-10 | **Lệch:** mạch 2 không có câu nào về vai trò của B+-Tree trong hệ CSDL thật (chỉ mục mặc định, khóa chính, truy vấn ORDER BY hay BETWEEN). |
| Tính chất | s02-01 … s02-05 | Đúng chỗ. Lệch nhỏ: s02-04 đổi sang tệp 10⁶ bản ghi mà không nối lại `takes`; s02-03 thiếu câu chuyển sang tính chất 3. |
| Thuật toán phụ, vòng rút gọn | QUÉT, TÌM-NHỊ-PHÂN-KHỐI (s02-02/03); chỉ mục nhiều mức (s02-04) | QUÉT thiếu câu ý tưởng và trường hợp trung bình. Chỉ mục nhiều mức không có mã giả (CHỌN-CON ở s02-08 bao hàm nó, nhưng đến muộn). |
| Ý tưởng | s02-06 | Tốt. |
| Định nghĩa | s02-07 | Đúng chỗ, chỉ có chữ. |
| Mã giả và ví dụ ngay sau, hiện dần | TÌM s02-08 → s02-09; CHÈN s02-10/11 → s02-12 | **Đúng.** Hàm con có tên; CHÈN-VÀO-CHA gọi lại chính nó. |
| Cài đặt | s02-13 | Đúng chỗ nhưng mỏng: không có mã, không nêu điểm dễ sai. Mạch 3 (s03-08) và mạch 4 (s04-04) đều có mã. |
| Đánh giá | s02-14 … s02-17 | **Lệch:** (a) không có tính đúng TÌM-KHOẢNG; (b) chèn không có số lần đọc và không ra ms; (c) không có bộ nhớ (số nút, độ đầy ≥ 50 %); (d) không có trường hợp trung bình cho chèn (tách hiếm); (e) s02-17 thiếu định nghĩa b. |
| Cải tiến | s02-17b | **Đã có, đúng chỗ** (sau đánh giá, trước bài tập). Đi vòng rút gọn còn thiếu "độ phức tạp" dạng công thức (2(t_S + t_T), bộ nhớ, lần đầu). |
| Hiện dần theo lượt bấm | s02-03, s02-09, s02-12 | Lệch: s02-04, s02-15, s02-17, s02-17b hiện cùng lúc. s02-15 và s02-17b rất hợp để hiện từng phần. |
| Bài tập cuối mạch | s02-18 | Đúng: 12.2 nối với TÁCH-LÁ và độ đầy ở s02-14. |

---

## Góp ý theo trang

### 1. lec12-s02-16 và lec12-s02-17b: cho sinh viên tự tính ra 111 và tự hiểu vì sao giữ nút trong (ưu tiên cao nhất)

Trang cải tiến đứng trên hai con số mà mặt trang không suy ra được.

- **Lý do n = 20** (thay "(giả định)"): "khóa của `takes` ghép (ID, course_id, sec_id, semester, year), mỗi mục kèm con trỏ khá dài ⇒ khoảng 20 mục mỗi khối. Khóa ngắn như ID thì n ≈ 100 (s02-06)". Thêm một dòng đối chiếu: "n ≈ 100 ⇒ ⌈log₅₀ 10 000⌉ = 3 mức, 16,4 ms". Như vậy sinh viên thấy n quyết định số mức.
- **Cách ra 1 + 10 + 100.** Đếm từ dưới lên, dùng độ đầy tối thiểu ở s02-07:
  - mỗi lá ≥ ⌈19/2⌉ = 10 khóa ⇒ ≤ 1 000 lá;
  - mỗi nút trong ≥ ⌈20/2⌉ = 10 con ⇒ mức 3 ≤ 100, mức 2 ≤ 10, cộng gốc 1.

  Thêm dòng "nhân số con tối đa (1 + 20 + 400) là sai chiều: số nút bị chặn bởi số lá, không bởi n".
- **Hình đề xuất (s02-16 hoặc s02-17b):** một "kim tự tháp" bốn tầng nằm ngang, ghi số nút: gốc 1 · mức 2 ≤ 10 · mức 3 ≤ 100 · lá ≤ 1 000, dưới cùng là "tệp 400 khối". Giữa các tầng ghi "÷ 10 (≥ ⌈n/2⌉ con)". Ba tầng trên nằm trong khung tím nét đứt "bộ đệm ≤ 111 khối", cùng màu với khung ở s02-17b. Bên phải mỗi tầng ghi tỉ lệ truy vấn đi qua một nút: gốc 100 %, mỗi nút mức 2 khoảng 10 %, mỗi nút mức 3 khoảng 1 %, mỗi lá khoảng 0,1 %. Hình này trả lời câu "sao không giữ lá hay cả bảng": mỗi khối nút trong được dùng lại nhiều hơn mỗi lá hàng trăm lần. Ghi thêm giả thiết "bộ đệm dùng chung cho nhiều bảng và chỉ mục".
- **Bổ sung cho s02-17b (vòng rút gọn đủ ba phần):**
  - công thức: "có đệm: 2(t_S + t_T) = 8,2 ms, không phụ thuộc h_i; khóa vắng: 1 lần đọc";
  - truy vấn đầu tiên: "lần đầu 5 khối, đệm ấm dần; từ đó 2 khối";
  - bộ nhớ: "≤ 111 khối";
  - với CHÈN: "tách nút trong thì sửa bản trong bộ đệm và ghi xuống đĩa";
  - với TÌM-KHOẢNG không phân cụm: "(1 + m)·4,1 ≤ 44 ⟺ m ≤ 9 (so với m ≤ 6 khi đệm rỗng, s02-17)".
- **Hiện dần ở s02-17b:**
  1. mã ĐỌC-NÚT;
  2. hàng 5 ô;
  3. làn đệm rỗng;
  4. làn đệm 3 mức cùng vạch 10 ms và kết luận.

### 2. lec12-s02-04: nối với `takes` và thống nhất mô hình chi phí

- Thêm lý do mức đáy dày: "tệp không xếp theo khóa này ⇒ mỗi bản ghi cần một mục". Nếu muốn giữ chỉ mục thưa thì bỏ mức dày đi.
- Đổi nhãn "12,3 ms, chưa kể khối dữ liệu" thành "3 mức + 1 khối dữ liệu = 4 lần đọc = 16,4 ms", cho cùng cách đếm với s02-09 và s02-16.
- Thêm một dòng cho `takes`: "400 khối, chỉ mục thưa 400 mục = 4 khối + 1 gốc ⇒ 2 mức + 1 khối dữ liệu = 12,3 ms, nhưng hỏng khi chèn (s02-05)". Ở s02-16, nhắc lại: "B+-Tree trả thêm lần đọc để chèn tại chỗ, rồi lấy lại bằng bộ đệm (s02-17b)". Như thế sinh viên hết thắc mắc "B+-Tree chậm hơn chỉ mục tĩnh?".

### 3. lec12-s02-17: chi phí truy vấn khoảng (chưa đổi từ vòng trước)

- Định nghĩa ngay trên trang: "b: số khối liền nhau chứa m bản ghi khớp".
- Thay nhãn rời "không phân cụm, một lá" bằng câu đầy đủ: "Không phân cụm (ví dụ chỉ mục trên grade, s06-01): m bản ghi nằm rải rác, mỗi bản ghi một lần đọc rời; giả sử m con trỏ nằm trong một lá ⇒ h_i = 4 nút + m khối. m ≥ 7 thì quét rẻ hơn". Câu "m ≥ 7" chính là thứ s06-01 và s06-02 dùng lại.
- **Hình chuỗi lá, hiện dần:**
  1. đường từ gốc tới lá đầu, gắn (1);
  2. hai lá giữa tô đậm, gắn (2), ghi "mỗi lá ≥ ⌈(n−1)/2⌉ khóa khớp";
  3. lá cuối gắn (3);
  4. bên dưới, hai cách lấy bản ghi: phân cụm thì một mũi tên tới dải b khối liền (một ô định vị xanh, b lát cam); không phân cụm thì m mũi tên tới m khối rời (m ô 4,1 ms).

### 4. lec12-s02-14 và lec12-s02-12: hoàn tất phần đánh giá chèn

- **s02-12:** đổi "ghi 5 nút ≤ 7" thành "ghi 5 nút ≤ 2·3 + 1 = 7 (khi cả gốc cũng tách)". Thêm một hàng nhỏ ở đầu cột phải: "Adams: [Adams, Brandt, Califieri, Crick] → [Adams, Brandt] | [Califieri, Crick], chép Califieri". Như vậy cây xuất phát cũng được chạy tay.
- **s02-14, hình "thẻ thừa đi lên":** một cột dọc ba mức (h_i = 3). Mỗi mức có thẻ "+1 mục" đi lên:
  - lá "4 > 3" tách 2 | 2, ghi 2;
  - nút trong "5 > 4" tách 3 | 2, ghi 2;
  - gốc tách, ghi 2, gốc mới ghi 1;
  - tổng 7 = 2h_i + 1.

  Đặt cạnh trường hợp Lamport, dừng ở gốc: 2 + 2 + 1 = 5.
- **Thêm tính đúng TÌM-KHOẢNG:** "lá nối theo khóa và mọi khóa nằm ở lá ⇒ đi ngang từ lá của lb không bỏ sót khóa nào trong [lb, ub]; dừng ở khóa đầu > ub vì lá tăng dần".
- **Chi phí chèn ra ms** (`takes`, h_i = 4):
  - đọc 4 nút, ghi 1 tới 9 nút: tốt nhất (4 + 1)·4,1 = 20,5 ms; xấu nhất (4 + 9)·4,1 = 53,3 ms;
  - có đệm: tốt nhất 1 đọc lá + 1 ghi = 8,2 ms;
  - trung bình: "sau một lần tách, mỗi nửa còn khoảng n/2 chỗ trống ⇒ phần lớn lần chèn không tách, chỉ ghi 1 nút";
  - so với "sắp lại tệp ≈ đọc và ghi 400 khối ≈ 88 ms" (thêm vào kết luận s02-05).
- **Bộ nhớ:** "mỗi nút khác gốc đầy ≥ 50 % ⇒ ≤ 1 000 lá cho 10 000 khóa, tức không quá gấp đôi số khối tối thiểu".

### 5. lec12-s02-15: phản ví dụ n = 3 và hiện dần

- Viết dòng n = 3 thành phản ví dụ có kết luận: "n = 3: gốc 2 con, mỗi lá 1 khóa ⇒ N = 2, h_i = 2 > ⌈log₂ 2⌉ = 1: định lý sai, nên cần n ≥ 4". Thêm "h_i = 1 (gốc là lá): hiển nhiên".
- Hiện dần:
  1. cây 4 khóa;
  2. cây 8 khóa;
  3. cây 16 khóa;
  4. thừa số (1), (2), (3) lần lượt sáng lên trên cây h_i = 4;
  5. bất đẳng thức chặt;
  6. bước log;
  7. số kiểm cho `takes`.

### 6. lec12-s02-07 và lec12-s02-13

- **s02-07:** dùng nửa trên đang trống để vẽ hình giải phẫu hai loại nút, n = 4:
  - nút trong `P₁ | K₁ | P₂ | K₂ | P₃ | K₃ | P₄`, dưới mỗi P_j ghi khoảng [K_{j−1}, K_j), hai đầu ghi K₀ = −∞, K_p = +∞;
  - lá `K₁→bản ghi | K₂→bản ghi | K₃→bản ghi | P_n→lá kế`;
  - chú thích "bậc n = số con trỏ tối đa của một nút". Mạch 7 (s07-01) đã dùng đúng câu này, nên đưa nó về đây.
- **s02-13:** thêm 8–10 dòng mã `tach_la` (hoặc `chen_vao_cha`) theo khuôn s03-08 và s04-04. Thêm cột "dễ sai":
  - nút tạm có n khóa hoặc n + 1 con trỏ, chỉ tồn tại trong bộ nhớ;
  - quên cập nhật con trỏ lá kế khi tách;
  - chỉ số trong mã giả tính từ 1, trong Python tính từ 0;
  - khóa trùng thì ghép định danh bản ghi vào khóa;
  - có đệm (s02-17b) thì sửa nút trong ở cả bộ đệm lẫn đĩa.

### 7. Sửa nhẹ

- **lec12-s02-03:** thêm câu chuyển ý sau công thức: "36,9 > 10 ms: mỗi lần đọc mới loại một nửa; muốn ít lần đọc hơn, mỗi lần đọc phải loại nhiều hơn → tính chất 3". Ghi "4,4 (quét 4 khối)".
- **lec12-s02-02:** thêm câu ý tưởng cho QUÉT ("một lần định vị, đọc liền") và trường hợp trung bình khi tìm theo khóa chính (khoảng b_r/2 khối).
- **lec12-s02-06:** thêm dòng ứng dụng: "chỉ mục mặc định của hệ CSDL, phục vụ cả truy vấn điểm và khoảng (El Said tới Kim, s01-10)". Giải thích luôn hai số n: "n = 4 để vẽ; thực tế n ≈ 100".
- **lec12-s02-09:** biến khung "nếu có, Katz ở đây" thành bất biến hiện dần. Khung nét đứt thu nhỏ qua ba lượt bấm: cả cây → cây con trái → lá Gold, Katz, Kim, khớp với dòng bất biến ở s02-14.
- **lec12-s02-10:** đổi "lá đầy thì tách đôi" thành "lá thừa (n khóa) thì tách đôi" cho khớp với "chỉ nút đang xét thừa một mục" ở s02-14.
- **lec12-s02-00:** đổi tiêu đề phụ thành "… B+-Tree ghép bốn tính chất; giữ nút trong trong bộ đệm thì còn 8,2 ms" để mở và khép mạch cùng một con số.

---

## Ưu tiên sửa

1. Lý do n = 20 và cách đếm 1 + 10 + 100 (lec12-s02-16); bổ sung công thức, lần đầu và CHÈN cho trang cải tiến (lec12-s02-17b).
2. lec12-s02-17: định nghĩa b, câu không phân cụm kèm "m ≥ 7 thì quét", hình chuỗi lá.
3. Nối lec12-s02-04 với `takes`, cùng mô hình chi phí.
4. Chi phí chèn ra ms, trường hợp trung bình, bộ nhớ, tính đúng TÌM-KHOẢNG (lec12-s02-14); "≤ 2·3 + 1" và hàng Adams (lec12-s02-12).
5. Phản ví dụ n = 3 và hiện dần (lec12-s02-15).
6. Hình nút (lec12-s02-07), mã mẫu và điểm dễ sai (lec12-s02-13).
7. Các sửa nhẹ ở mục 7, nhất là dòng ứng dụng (lec12-s02-06) và câu chuyển ý (lec12-s02-03).

## Chấm điểm

Mục Kể lại như sinh viên vẫn còn chỗ "không rút ra được từ trang chiếu": lec12-s02-04, lec12-s02-16, lec12-s02-17, lec12-s02-17b. Vì vậy ba tiêu chí có điều kiện chưa lên tới 9, dù mạch đã khép kín.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9,0 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
