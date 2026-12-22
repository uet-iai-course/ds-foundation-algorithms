# Nhận xét của Claude CLI (thay Codex): mạch 2 "Tìm bản ghi theo khóa trên đĩa và B+-Tree", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `b114f16` cộng thay đổi chưa commit; 19 trang (lec12-s02-00, lec12-s02-01, lec12-s02-02, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07, lec12-s02-08, lec12-s02-09, lec12-s02-10, lec12-s02-11, lec12-s02-12, lec12-s02-13, lec12-s02-14, lec12-s02-15, lec12-s02-16, lec12-s02-17, lec12-s02-18).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-gd3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

*Tôi chỉ dựa vào ảnh và chữ trên 19 trang, cộng với những gì mạch 1 đã dạy: t_S = 4 ms, t_T = 0,1 ms, b_r, bảng `takes` 400 khối, ví dụ tìm 76766, mục tiêu 10 ms = 1 000/100 và khái niệm bộ đệm ở lec12-s01-04b.*

### 1. Ý đồ của phần này

Bảng `takes` gồm 400 khối nằm trên đĩa. Ta cần tìm bản ghi theo một khóa hoặc một khoảng khóa, trong khi bảng vẫn nhận thêm bản ghi. Tìm nhị phân tốn 36,9 ms, còn mục tiêu là khoảng 10 ms mỗi truy vấn. Trang lec12-s02-00 không nhắc vì sao là 10 ms; tôi phải nhớ lại từ mạch 1.

Mạch đi qua bốn tính chất: đọc rời đắt; tệp xếp theo khóa thì tìm nhị phân được; một khối chứa 100 mục nên làm được chỉ mục nhiều mức; chèn làm tệp lệch thứ tự và sinh khối tràn. Bốn tính chất ghép lại thành B+-Tree. Sau đó mạch trình bày tìm điểm, tìm khoảng, chèn có tách nút, rồi chứng minh tính đúng, cận chiều cao và tính chi phí.

**Chỗ không rút ra được:** cuối mạch, mục tiêu 10 ms đã đạt hay chưa. Bảng ở lec12-s02-16 ghi "đệm ba mức trên: 8,2 ms < 10 (mục tiêu)", nhưng dòng Kết luận ngay dưới lại ghi "chưa đạt 10 ms". Vì vậy lời hứa ở lec12-s02-00 **không rút ra được từ trang chiếu (lec12-s02-16)**.

### 2. Các phương pháp

**QUÉT (lec12-s02-02)**
- *Ý tưởng:* trang không có câu ý tưởng riêng. Tôi tự suy ra: định vị một lần rồi đọc liền mọi khối.
- *Từng bước:* định vị tới khối 1. Đọc lần lượt từng khối và xuất các bản ghi thỏa điều kiện. Nếu đang tìm theo khóa chính thì dừng ngay khi thấy bản ghi.
- *Vì sao giải được:* chỉ tốn một lần định vị, mà tính chất 1 cho biết định vị là phần đắt.
- *Khác cách khác:* đây là mốc so sánh (44 ms, trường hợp xấu nhất).

**TÌM-NHỊ-PHÂN-KHỐI (lec12-s02-02, lec12-s02-03)**
- *Ý tưởng:* "Một lần so loại cả một phía."
- *Từng bước:* giữ một đoạn khối [lo, hi]. Mỗi vòng định vị và đọc khối giữa, lấy khóa nhỏ nhất và lớn nhất của khối. Nếu v nằm giữa hai khóa đó thì tìm trong khối và kết thúc. Nếu v nhỏ hơn thì kéo hi xuống, ngược lại đẩy lo lên.
- *Ví dụ 76766:* kể lại được từ hình. Vòng 1 đọc khối 2, vòng 2 đọc khối 3, vòng 3 thấy 76766 ở khối 4. Bất biến "khối chứa v thuộc [lo, hi]" hiện ngay trên ví dụ.
- *Vì sao giải được:* số khối phải đọc giảm từ 400 xuống 9.
- *Khác QUÉT:* đọc ít khối hơn nhưng mỗi khối tốn một lần định vị. Với 4 khối thì thua quét, với 400 khối thì thắng (36,9 < 44).
- *Còn thiếu:* trang không nói 36,9 ms vẫn còn xa 10 ms. Câu nối sang tính chất 3 ("muốn ít vòng hơn thì mỗi lần đọc phải loại nhiều hơn một nửa") **không rút ra được từ trang chiếu (lec12-s02-03)**.

**Chỉ mục thưa và chỉ mục nhiều mức (lec12-s02-04)**
- *Ý tưởng:* làm chỉ mục cho chỉ mục. Mỗi khối chỉ mục chứa 100 mục, nên mỗi lần đọc chọn một trong 100 nhánh.
- *Từng bước:* trong khối chỉ mục, chọn mục có khóa lớn nhất ≤ v rồi đi theo con trỏ xuống mức dưới. Hình bên phải minh họa: tìm 58583 thì mục (45565, 3) dẫn tới khối 3.
- *Vì sao giải được:* tệp 10⁶ bản ghi chỉ cần 3 lần đọc (12,3 ms), so với 14 lần đọc khi tìm nhị phân.
- *Khác tìm nhị phân:* phân nhánh 100 thay cho 2.
- *Không rút ra được từ trang chiếu (lec12-s02-04):*
  - vì sao mức đáy là chỉ mục **dày** còn hai mức trên là thưa;
  - vì sao đổi sang tệp 10⁶ bản ghi thay vì dùng `takes`;
  - công thức có "10 000" xuất hiện **trước** câu "Một triệu bản ghi". Lúc đọc tới đó tôi tưởng là 10 000 bản ghi của `takes`, và không hiểu vì sao trước đó 9 lần đọc mà giờ thành 14.

**Khối tràn (lec12-s02-05)**
- Đây là hiện tượng, không phải thuật toán. Chèn 32222 thì khối 2 đã đầy, bản ghi bị đưa xuống khối tràn ở cuối tệp. TÌM-NHỊ-PHÂN-KHỐI ở khối 2 báo "không có", phải đi theo con trỏ, tốn thêm 4,1 ms. Chèn nhiều thì phải sắp lại tệp.
- Kể lại được hoàn toàn.

**B+-Tree: TÌM-LÁ, CHỌN-CON, TÌM (lec12-s02-06 … lec12-s02-09)**
- *Ý tưởng:* mỗi nút là một khối và có tới n con. Lá chứa mọi khóa và nối với nhau theo thứ tự. Nút đầy thì tách đôi. Nút trong hoạt động như chỉ mục thưa.
- *Huy hiệu ①–④* ở lec12-s02-06 cho tôi nối từng quyết định thiết kế với từng tính chất.
- *Từng bước:* từ gốc, ở mỗi nút trong chọn con ứng với khoảng chứa v (sau khóa lớn nhất ≤ v), đọc con đó và ghi nó vào "đường". Tới lá thì tìm khóa bằng v và trả con trỏ bản ghi.
- *Ví dụ Katz:* kể được theo các bước 1–3 trên hình.
- *Vì sao giải được:* mỗi mức chỉ đọc một nút và cây thấp, nên ít lần định vị.
- *Khác chỉ mục nhiều mức:* có tách nút nên không cần khối tràn; lá nối nhau.
- *Chưa rõ:* h_i chỉ được hiểu qua nhãn "h_i = 3 · 3 nút" cạnh ngoặc, trang không có câu định nghĩa.

**TÌM-KHOẢNG (lec12-s02-08, lec12-s02-09)**
- *Ý tưởng:* xuống lá chứa lb, rồi đi ngang dọc chuỗi lá.
- *Từng bước:* quét các khóa của lá theo thứ tự tăng, xuất khóa nào ≥ lb, dừng khi gặp khóa > ub. Hết lá thì sang lá kế.
- *Ví dụ [El Said, Kim]:* kể được theo các bước a–d.
- *Khác TÌM:* không quay lại gốc cho mỗi khóa.

**CHÈN, CHÈN-VÀO-CHA, TÁCH-LÁ, TÁCH-NÚT-TRONG, TẠO-GỐC-MỚI (lec12-s02-10 … lec12-s02-12)**
- *Ý tưởng:* đặt khóa vào lá. Nút nào thừa một mục thì tách đôi và đưa một khóa lên cha, lặp lại dọc đường đi lên.
- *Từng bước:*
  - Tìm lá như khi tìm kiếm và nhớ đường đi. Đặt v vào lá theo thứ tự. Lá còn đủ chỗ thì ghi rồi dừng.
  - Nếu lá thừa: lá cũ giữ ⌈n/2⌉ khóa đầu, lá mới nhận phần còn lại và được nối ngay sau lá cũ. Khóa đầu của lá mới được **chép** lên cha, nên lá vẫn giữ mọi khóa.
  - Nếu cha thừa con trỏ: cha giữ t = ⌈(n+1)/2⌉ con trỏ đầu, khóa K_t **chuyển** lên và rời khỏi nút.
  - Nếu nút vừa tách là gốc: tạo gốc mới có 2 con.
- *Ví dụ Lamport:* kể lại được từng hàng; đáp án là Gold.
- *Vì sao giải được:* không cần khối tràn, mọi nút vẫn đầy từ nửa trở lên.
- *Vì sao lá cùng mức:* giờ ghép được hai mảnh, "④ cao lên ở gốc" (lec12-s02-06) và "TẠO-GỐC-MỚI: cùng mức" (lec12-s02-14). Tuy nhiên không trang nào nói thẳng câu này.
- *Không rút ra được từ trang chiếu:*
  - cây đầy đủ sau khi chèn Lamport: lá Gold, Katz giờ nằm dưới nút nào (lec12-s02-12);
  - bước Adams chỉ có nhãn "Adams: tách lá", không được chạy tay (lec12-s02-12).

**Đệm ba mức trên (lec12-s02-16)**
- *Ý tưởng tôi đoán được:* giữ các nút trong trong bộ nhớ, mỗi truy vấn chỉ còn đọc lá và bản ghi.
- **Không rút ra được từ trang chiếu (lec12-s02-16):** bộ đệm lớn bao nhiêu để nói "421 vừa bộ đệm"; TÌM-LÁ phải sửa thế nào; và vì sao kết luận lại nói "chưa đạt".

### 3. Các công thức chính

| Trang | Công thức | Kể lại bằng lời | Thiếu |
|---|---|---|---|
| s02-01 | 400·0,1 + 1·4 = 44; 400·0,1 + 400·4 = 1 640; t_S + t_T = 41 t_T = 4,1 | Truyền 400 khối mất 40 ms, cộng 1 hay 400 lần định vị 4 ms. Màu số khớp màu thanh trên hình. Một lần đọc rời bằng 41 lần truyền. | Đủ. |
| s02-02 | t_S + b_r t_T (xấu nhất) | Một lần định vị cộng truyền mọi khối. | Đủ. |
| s02-03 | (⌊log₂ b_r⌋+1)(t_S+t_T) | (1) số vòng chia đôi; (2) giá một lần đọc rời. Với 4 khối ra 12,3 > 4,4 (so với quét), với 400 khối ra 36,9 < 44. | Đủ (4,4 lấy từ lec12-s01-08). |
| s02-04 | (⌊log₂ 10 000⌋+1)·4,1 = 57,4 > 12,3; ⌈log₁₀₀ 10⁶⌉ = 3 | Tìm nhị phân trên 10 000 khối chỉ mục dày cần 14 lần đọc; chỉ mục 3 mức cần 3 lần đọc. | 10 000 ở đâu ra chỉ hiểu được khi đọc hình (sau công thức). Vì sao tìm nhị phân trên chỉ mục dày chứ không trên tệp: **không rút ra được (lec12-s02-04)**. |
| s02-07 | ⌈(n−1)/2⌉…n−1 khóa; ⌈n/2⌉…n con | Cột "n = 4, cây" kiểm số khóa và số con trên cây thật: 3, 2, 3, 2, 2 ✓. | Đủ. |
| s02-09 | 4·4,1 = 16,4; m = 4 | 3 nút cộng 1 khối bản ghi; 4 tên khớp. | Đủ. |
| s02-12 | t = ⌈5/2⌉ = 3; ghi 5 nút ≤ 7 | Nút tạm có 5 con, giữ 3 con. Ghi 5 nút, không vượt 7. | 5 = 2 lá + 2 nút trong + 1 gốc và 7 = 2h_i + 1 phải tự đếm, trang không tách ra. |
| s02-14 | ⌈n/2⌉, ⌊n/2⌋; ⌈(n+1)/2⌉, ⌊(n+1)/2⌋; 2h_i+1 | Số khóa (số con) của hai nửa sau khi tách. | Vì sao hai nửa đều đạt độ đầy tối thiểu (so với ⌈(n−1)/2⌉, ⌈n/2⌉) và vì sao là 2h_i + 1: **không rút ra được (lec12-s02-14)**. |
| s02-15 | N ≥ 2·⌈n/2⌉^{h_i−2}·⌈(n−1)/2⌉ > ⌈n/2⌉^{h_i−1} | (1) gốc ít nhất 2 con; (2) mỗi mức nút trong nhân ít nhất ⌈n/2⌉; (3) mỗi lá ít nhất ⌈(n−1)/2⌉ khóa. Hình cây tối thiểu 4 → 8 → 16 khóa, nhãn "(2) = 1", khớp công thức. Dấu ">" có dòng "n ≥ 4: 2⌈(n−1)/2⌉ > ⌈n/2⌉". | Bước "⇒ h_i ≤ ⌈log N⌉" (lấy log, làm tròn) **không rút ra được (lec12-s02-15)**. Các nút tô nhạt trên hình không có chú thích. |
| s02-16 | (h_i+1)(t_S+t_T); 2(t_S+t_T); 1+n+n² | Đọc mỗi mức một nút cộng một khối bản ghi. Đệm thì chỉ còn đọc lá và bản ghi. Ba mức trên có 1 + n + n² nút. | Vì sao n = 20 khi lec12-s02-06 ghi "thực tế n ≈ 100", và "vừa bộ đệm" so với dung lượng nào: **không rút ra được (lec12-s02-16)**. |
| s02-17 | h_i + ⌊m/⌈(n−1)/2⌉⌋ + 1; t_S + b t_T; m(t_S+t_T); (4+m)·4,1 ≤ 44 | (1) đi từ gốc tới lá; (2) các lá giữa; (3) lá cuối. Ví dụ ra 3_a + 1_c + 1_d = 5 ≤ 6, nối đẹp với nhãn a, c, d của lec12-s02-09. | Số hạng (2) cần tự suy ra "mỗi lá giữa có ít nhất ⌈(n−1)/2⌉ khóa khớp". Dòng `takes` dùng giá **không phân cụm** m(t_S+t_T), trong khi `takes` xếp theo khóa chính (lec12-s01-04b), nên tìm khoảng trên khóa nào? Số 44 là giá quét, trang không nói. **Không rút ra được (lec12-s02-17).** |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất trước | Trang | Hiện trạng | Đánh giá |
|---|---|---|---|
| Nhãn chữ thay số (1), (2) trên thanh thời gian | s02-01 | Đã ghi "định vị", "truyền" thẳng trên thanh; màu số trong công thức khớp màu thanh. | **Tốt.** |
| Ghi "xấu nhất" cho QUÉT | s02-02 | Đã thêm "(xấu nhất)". | Tốt. Còn thiếu dòng ý tưởng QUÉT và trường hợp trung bình b_r/2. |
| Câu chuyển ý sang tính chất 3 | s02-03 | Chưa làm. | Chưa. |
| Thêm ⌈log₁₀₀ 10⁶⌉ = 3 | s02-04 | Đã có, đặt giữa trang. | Tốt. |
| Dùng dữ liệu `takes`, giải thích mức đáy dày, đảo thứ tự hình | s02-04 | Chưa làm. Công thức 57,4 ms lại đứng trước ngữ cảnh 10⁶, nên dễ nhầm với n_r = 10 000. | **Chưa, và thứ tự mới gây nhầm.** |
| Nối "khóa lớn nhất ≤ v" với CHỌN-CON | s02-08 | Đã thêm dòng đầu "Nút trong như chỉ mục thưa: chọn con sau khóa lớn nhất ≤ v". | Tốt. Chỉ nối một chiều, từ B+-Tree nhìn về. |
| Định lượng khối tràn | s02-05 | Có "+4,1 ms". | Một phần: chưa có giá sắp lại tệp. |
| Sửa nhãn đè h_i | s02-06 | Đã tách "h_i = 3" và "3 nút". | Tốt. Vẫn chưa có câu định nghĩa h_i. |
| Huy hiệu ①–④ gắn hình với danh sách | s02-06 | Đã đặt ① ở ngoặc 3 nút, ② ở lá nối, ③ ở n = 4, ④ ở "đầy từ nửa" và "cao lên ở gốc". | **Tốt, đúng tinh thần.** |
| Câu "cây chỉ cao lên ở gốc ⇒ lá cùng mức" | s02-06 | Có "④ cao lên ở gốc" nhưng thiếu vế "⇒ mọi lá cùng mức". | Một phần. |
| Dòng ứng dụng trong hệ CSDL | s02-06 | Chưa làm. | Chưa. |
| Sơ đồ nút; định nghĩa bậc n; K₀ = −∞, K_p = +∞ | s02-07 | Chưa làm. Trang vẫn chỉ có chữ, nửa trên bỏ trống; K₀, K_p chỉ nằm trong chú thích mã giả ở s02-08. | Chưa. |
| Chú giải kiểu nét | s02-09 | Đã có "— Katz / --- khoảng". | Tốt. |
| Đưa bất biến TÌM về ví dụ | s02-09, s02-16 | Khung "nếu có, Katz ở đây" là mầm bất biến, nhưng dòng "Bất biến" vẫn ở trang chi phí s02-16. | Một phần. |
| Hai hình nhỏ chép lên / chuyển lên | s02-10, s02-11 | Thay bằng hai câu chữ ở s02-11. Hai trang vẫn chỉ có mã. | Một phần. Câu chữ rõ, nhưng thiếu hình. |
| Cây cuối đầy đủ, dòng đếm, chạy tay bước Adams | s02-12 | Có "ghi 5 nút ≤ 7" và gốc Gold \| Mozart cùng 3 nút trong. Không vẽ lá, không tách 5 = 2 + 2 + 1, Adams vẫn chỉ là nhãn. | Một phần. |
| Bổ sung cài đặt | s02-13 | Vẫn 5 dòng, không có mã mẫu, không nói khóa trùng, chỉ số 0/1, vì sao không lưu cha. | Chưa. |
| Lập luận chèn cho n tổng quát, hình "thẻ thừa đi lên", giải thích 2h_i+1 | s02-14 | Cột "Chia" đã viết cho n tổng quát. Đã thêm "Bất biến: chỉ nút đang xét thừa một mục" (tốt). Cột "Giữ" vẫn chỉ ghi "độ đầy", không có bất đẳng thức, không có hình. "Kết luận" vẫn đứng trước lập luận. | Một phần. |
| Bước lấy log; vì sao cần n ≥ 4 | s02-15 | Có dòng "n ≥ 4: 2⌈(n−1)/2⌉ > ⌈n/2⌉". Chưa có bước lấy log, chưa có phản ví dụ n = 3. | Một phần. |
| Giải thích n = 20; bộ nhớ; chi phí chèn | s02-16 | Chỉ thêm chữ "(giả định)". | Gần như chưa. |
| Sửa vênh (4 + m); định nghĩa b; hình chuỗi lá; câu "m ≥ 7: quét rẻ hơn" | s02-17 | Thêm ngoặc h_i dưới số 4 và nhãn rời "takes: khớp trong một lá". Không nói chỉ mục không phân cụm, không nói 44 là giá quét, không có hình. | Một phần: hết mâu thuẫn số học nhưng giả thiết vẫn mập mờ. |
| Trang "Cải tiến" (đệm ba mức ⇒ 8,2 ms) | sau s02-17 | Chưa có. | **Chưa. Đây là ưu tiên 1 của lần trước.** |
| Thước tiến độ, nhắc bài toán ở trang mở | s02-00 | Chưa làm. | Chưa. |

**Tóm lại:** đa số sửa đổi là chữ và nhãn ngắn, phần nhiều làm tốt (s02-01, s02-06, s02-09). Các đề xuất về cấu trúc hầu như chưa làm: trang cải tiến, hình ở s02-07, s02-10/11, s02-14, s02-17, phần cài đặt, việc chuyển bất biến TÌM.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Vị trí | Lệch |
|---|---|---|
| Bài toán | lec12-s01-06 (mạch 1); s02-00 chỉ có phụ đề | **Lệch nhẹ:** không nhắc đầu vào, đầu ra và ba yêu cầu (điểm, khoảng, chèn), không nhắc nguồn gốc 10 ms. |
| Ví dụ | lec12-s01-07/08; dùng lại ở s02-03 | Ổn. |
| Ứng dụng thực tế | lec12-s01-10 | **Lệch:** mạch 2 không có câu nào về vai trò của B+-Tree trong hệ thật; "thực tế n ≈ 100" (s02-06) chỉ là con số. |
| Tính chất | s02-01 … s02-05 | Đúng chỗ. Có hai chỗ lệch: (a) s02-04 đặt công thức so sánh trước ngữ cảnh; (b) chỉ mục nhiều mức là cấu trúc phụ nhưng chưa đi vòng rút gọn (không mã giả, chỉ nối ngược từ s02-08). |
| Ý tưởng | s02-06 | Tốt hơn hẳn nhờ huy hiệu. Thiếu câu "lá cùng mức". |
| Định nghĩa | s02-07 | Vị trí hợp lý, nhưng chỉ có chữ. |
| Mã giả + ví dụ ngay sau, hiện dần | TÌM: s02-08 → s02-09 (8 lượt); CHÈN: s02-10, s02-11 → s02-12 (7 lượt) | **Đúng trình tự**: hàm con có tên, CHÈN-VÀO-CHA gọi lại chính nó. Hở: bước Adams không chạy tay, không có cây cuối. |
| Cài đặt | s02-13 | Đúng chỗ nhưng mỏng: không có mã, không nêu điểm dễ sai. |
| Đánh giá | s02-14 tính đúng chèn; s02-15 chiều cao; s02-16, s02-17 chi phí | **Lệch:** (a) bất biến TÌM nằm ở trang chi phí; tính đúng TÌM-KHOẢNG không có; (b) lập luận độ đầy và 2h_i+1 chưa có; (c) thiếu bộ nhớ (số nút, ≥ 50 % đầy); (d) chi phí chèn không tính ra ms; truy vấn khoảng chỉ có "đọc tối đa", không có trường hợp tốt nhất hay trung bình. |
| Cải tiến | — | **Thiếu hẳn.** Đệm ba mức chỉ là một dòng bảng, kết luận s02-16 lại phủ nhận nó. |
| Bài tập cuối mạch | s02-18 | Đúng: bài 12.2 nối với TÁCH-LÁ. |
| Thuật toán phụ, vòng rút gọn | QUÉT, TÌM-NHỊ-PHÂN-KHỐI: đủ ý tưởng, mã giả, độ phức tạp (QUÉT thiếu câu ý tưởng). Chỉ mục nhiều mức: thiếu mã giả. | Lệch nhẹ. |

---

## Góp ý theo trang (những gì còn cần sửa)

### lec12-s02-00
- Thêm một dòng: "takes 400 khối, 100 truy vấn/giây ⇒ ≤ 10 ms mỗi truy vấn; cần: một khóa, một khoảng, vẫn nhanh khi chèn."
- Đặt hình thu nhỏ bốn làn thời gian của lec12-s01-04b ở góc trang, khoanh làn "tìm nhị phân 36,9" và làn "?" cho B+-Tree. Sinh viên sẽ biết mạch này phải lấp ô "?".

### lec12-s02-03
- Thêm câu chuyển ý cuối trang: "36,9 ms > 10 ms: mỗi lần đọc chỉ loại một nửa. Muốn ít lần đọc hơn, mỗi lần đọc phải loại nhiều hơn → tính chất 3."

### lec12-s02-04 (ưu tiên cao)
- **Chuyển sang dữ liệu `takes`**, khớp ngay với 12,3 ms đang có trên hình:
  - `takes` xếp theo khóa, nên chỉ mục thưa có 400 mục (mỗi khối dữ liệu một mục);
  - 100 mục mỗi khối ⇒ 4 khối chỉ mục, cộng 1 khối gốc;
  - tra cứu: gốc → khối chỉ mục → khối dữ liệu = 3 lần đọc = 12,3 ms, so với 9 lần đọc (36,9 ms) của tìm nhị phân.
- **Hình đề xuất:** bên trái là cây 3 tầng: 1 khối gốc (4 mục) → 4 khối chỉ mục (100 mục mỗi khối) → 400 khối dữ liệu; đường tra 76766 viền đậm qua đúng một khối mỗi tầng; nhãn "3 lần đọc, 12,3 ms". Bên phải giữ hình chỉ mục thưa 4 mục của bảng giảng viên (tìm 58583) làm phép toán cơ bản; nên đặt hình này **trước**.
- Nếu vẫn giữ ví dụ 10⁶ bản ghi, phải đặt câu "Một triệu bản ghi…" **trước** công thức 57,4 ms, và ghi lý do mức đáy dày: "tệp không xếp theo khóa này ⇒ mỗi bản ghi cần một mục".

### lec12-s02-06
- Thêm định nghĩa ngắn "h_i: số nút trên đường gốc → lá".
- Nối nhãn ④ thành "cao lên ở gốc ⇒ mọi lá luôn cùng mức".
- Thêm dòng ứng dụng: "chỉ mục mặc định của hệ CSDL; truy vấn khoảng El Said tới Kim (lec12-s01-10)".

### lec12-s02-07
- Nửa trên trang đang trống. **Hình đề xuất:** giải phẫu hai loại nút.
  - Nút trong: `P₁ | K₁ | P₂ | K₂ | P₃`, dưới mỗi P_j ghi khoảng [K_{j−1}, K_j), hai đầu ghi K₀ = −∞, K_p = +∞.
  - Nút lá: `K₁ → bản ghi | K₂ → bản ghi | K₃ → bản ghi | → lá kế`.
  - Ghi chú "bậc n = số con trỏ tối đa trong một nút trong".
- Đặt cạnh đó hình thu nhỏ cây n = 4 của s02-06, ghi số khóa từng lá (3, 2, 3, 2, 2) để khớp với cột cuối của bảng.

### lec12-s02-09
- Biến khung "nếu có, Katz ở đây" thành **bất biến hiện dần**, mỗi lượt bấm một khung đứt thu nhỏ: cả cây → cây con trái → lá Gold, Katz, Kim. Kèm dòng "Bất biến: nếu v có thì v nằm dưới C". Chuyển dòng bất biến ở s02-16 về đây.

### lec12-s02-10, lec12-s02-11
- Thêm hai hình nhỏ dùng đúng số liệu Lamport:
  - **chép lên:** lá tạm [Gold, Katz, Kim, Lamport] (viền đứt, "4 > 3") → [Gold, Katz] | [Kim, Lamport]; mũi tên "Kim ↑", Kim vẫn tô ở lá;
  - **chuyển lên:** nút tạm [Califieri | Einstein | Gold | Kim] với P₁…P₅; vạch cắt sau P₃; Gold khoanh, mũi tên lên, ô Gold trong nút để trống.
- Nhận xét này giống lần trước, nhưng hai câu chữ vừa thêm cho thấy ý đã rõ; chỉ còn thiếu hình.

### lec12-s02-12
- Thêm hàng hiện đầu tiên: "chèn Adams: [Adams, Brandt, Califieri, Crick] → [Adams, Brandt] | [Califieri, Crick], chép Califieri".
- Lượt bấm cuối vẽ **cây đầy đủ**:
  - gốc Gold | Mozart;
  - Califieri | Einstein với 3 lá; Kim với 2 lá [Gold, Katz], [Kim, Lamport]; Srinivasan với 2 lá.
  - Đánh số ①–⑤ trên 5 nút được ghi, và tách dòng đếm: "2 lá + 2 nút trong + 1 gốc = 5 ≤ 2h_i + 1 = 7 (khi gốc cũng tách: +2)".

### lec12-s02-13
- Bổ sung các dòng:
  - nút tạm n khóa / n + 1 con trỏ chỉ tồn tại trong bộ nhớ;
  - khóa trùng: ghép định danh bản ghi vào khóa;
  - vì sao trả "đường" thay cho lưu con trỏ cha: tách nút làm đổi cha của nhiều nút con, lưu con trỏ cha thì phải ghi lại các nút con đó;
  - cập nhật con trỏ lá kế khi tách;
  - chỉ số từ 1 trong mã giả, từ 0 trong Python.
- Kèm 6–8 dòng mã `tach_la` làm mẫu.

### lec12-s02-14 (ưu tiên cao)
- Đổi "Kết luận" thành "Định lý", đặt sau bảng.
- Cột "Giữ" ghi bất đẳng thức thay cho chữ "độ đầy":
  - TÁCH-LÁ: ⌊n/2⌋ ≥ ⌈(n−1)/2⌉;
  - TÁCH-NÚT-TRONG: ⌊(n+1)/2⌋ ≥ ⌈n/2⌉;
  - kèm số n = 4: 2 ≥ 2 và 2 ≥ 2.
- **Hình đề xuất, "thẻ thừa đi lên":** đường gốc → lá vẽ dọc, h_i = 3.
  - Ở lá, thẻ "4 khóa > 3" tách thành 2 | 2, ghi "ghi 2 nút".
  - Thẻ chuyển lên mức trên: "5 con > 4" tách thành 3 | 2, ghi "ghi 2 nút".
  - Ở gốc: "gốc tách ⇒ gốc mới +1 nút; mọi lá cùng xuống 1 mức".
  - Tổng bên phải: 2 + 2 + 2 + 1 = 7 = 2h_i + 1.
  - Hình này giải thích cùng lúc bất biến "chỉ nút đang xét thừa một mục", độ đầy, 2h_i + 1 và tính chất "cùng mức".
- Thêm một dòng tính đúng cho TÌM và TÌM-KHOẢNG: "lá nối theo khóa ⇒ đi ngang không bỏ sót".

### lec12-s02-15
- Thêm bước lấy log: "⌈n/2⌉^{h_i−1} < N ⇒ h_i − 1 < log_{⌈n/2⌉} N ⇒ h_i ≤ ⌈log_{⌈n/2⌉} N⌉".
- Thêm phản ví dụ "n = 3: 2·1 = 2, không lớn hơn ⌈3/2⌉ = 2", để thấy vì sao định lý cần n ≥ 4 trong khi định nghĩa chỉ cần n ≥ 3.
- Chú thích các nút tô nhạt trên hình, ví dụ "nhánh nhân ⌈n/2⌉ mỗi mức", hoặc bỏ tô.

### lec12-s02-16 (ưu tiên cao)
- **Sửa Kết luận cho khớp bảng:** "đệm rỗng: 5 khối, 20,5 ms, chưa đạt; đệm ba mức trên: 2 khối, 8,2 ms, đạt mục tiêu; muốn 1 khối thì cần băm (mạch 3)".
- Giải thích n = 20 bằng số liệu, ví dụ: "khóa chính `takes` ghép 5 thuộc tính, mục ≈ 200 byte; khối 4 096 byte ⇒ ≈ 20 mục" (khối 4 096 byte đã dùng ở mạch 5).
- Nêu dung lượng: 421 khối × 4 KB ≈ 1,7 MB, nên mới nói được "vừa bộ đệm".
- Thêm hai dòng đánh giá:
  - **bộ nhớ:** số lá ≤ N/⌈(n−1)/2⌉, mọi nút đầy ≥ 50 %;
  - **chèn:** đọc h_i nút, ghi 1 tới 2h_i + 1 nút. Tốt nhất 1 ghi; xấu nhất tách tới gốc.

### lec12-s02-17
- Viết rõ dòng `takes`: "chỉ mục **không phân cụm** (ví dụ trên grade), m bản ghi khớp nằm trong một lá: (4 + m)·4,1 ≤ 44 ms (giá quét) ⟺ m ≤ 6; m ≥ 7 thì quét rẻ hơn".
- Định nghĩa b ngay trên trang: "b: số khối chứa bản ghi khớp".
- **Hình đề xuất:** chuỗi lá; lá đầu gắn (1) cùng đường từ gốc; các lá giữa tô đậm gắn (2), ghi "≥ ⌈(n−1)/2⌉ khóa khớp mỗi lá"; lá cuối gắn (3). Phía dưới vẽ hai trường hợp:
  - phân cụm: 1 mũi tên tới một dải khối liền;
  - không phân cụm: m mũi tên tới các khối rời.
  - Có thể lấy luôn đồ thị (4 + m)·4,1 so với đường 44 ms của lec12-s06-01 đặt vào góc.

### Trang mới "Cải tiến: giữ các mức trên trong bộ đệm" (giữa s02-17 và s02-18)
Đi vòng rút gọn:
- **Ý tưởng:** nút trong ít, chỉ 421 khối, và được đọc ở mọi truy vấn ⇒ giữ chúng trong bộ nhớ.
- **Mã giả:** `ĐỌC-NÚT(C)`: nếu C trong bộ đệm thì lấy ra, 0 ms; ngược lại đọc đĩa, và giữ lại nếu C là nút trong. TÌM-LÁ gọi ĐỌC-NÚT thay cho "đọc C".
- **Chi phí:** 2(t_S + t_T) = 8,2 ms < 10. Bộ nhớ ≈ 1,7 MB. Đặt bên cạnh thước 4 làn của lec12-s01-04b với làn cuối viền đậm, để khép lời hứa của s02-00.
- Có thể thêm một dòng gợi ý nạp hàng loạt (bulk loading), nối sang bài 12.2.

---

## Ưu tiên sửa

1. **lec12-s02-16:** sửa Kết luận mâu thuẫn với bảng, và thêm trang **Cải tiến** (đệm ba mức → 8,2 ms) để khép mục tiêu của mạch.
2. **lec12-s02-14:** bất đẳng thức độ đầy và hình "thẻ thừa đi lên" (giải thích 2h_i+1 và "cùng mức").
3. **lec12-s02-04:** chuyển sang `takes` hoặc đặt ngữ cảnh 10⁶ trước công thức; giải thích mức đáy dày.
4. **lec12-s02-17:** ghi rõ giả thiết không phân cụm và "44 = quét"; định nghĩa b; thêm hình chuỗi lá.
5. **lec12-s02-12:** vẽ cây cuối đầy đủ, tách 5 = 2 + 2 + 1, chạy tay bước Adams.
6. **lec12-s02-07, s02-10, s02-11:** thêm hình nút và hình chép lên / chuyển lên. **lec12-s02-13:** mã mẫu.
7. **lec12-s02-15:** bước lấy log; **lec12-s02-09:** bất biến hiện dần.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
