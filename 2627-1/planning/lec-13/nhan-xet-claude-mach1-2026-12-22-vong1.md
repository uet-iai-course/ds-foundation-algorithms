# Nhận xét của Claude CLI (thay Codex): mạch 1 "Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `b114f16` cộng thay đổi chưa commit; 11 trang (lec13-s01-01, lec13-s01-02, lec13-s01-03, lec13-s01-04, lec13-s01-05, lec13-s01-06, lec13-s01-07, lec13-s01-08, lec13-s01-09, lec13-s01-10, lec13-s01-11).
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 6,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 6,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/1

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec13-s01-01, lec13-s01-02, lec13-s01-03, lec13-s01-04, lec13-s01-05, lec13-s01-06, lec13-s01-07, lec13-s01-08, lec13-s01-09, lec13-s01-10, lec13-s01-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý: Mạch 1, "Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối" (Bài 13)

---

## Kể lại như sinh viên

*Tôi đóng vai sinh viên lần đầu học phần này và chỉ đọc chữ và hình trên 11 trang chiếu.*

### 1. Ý đồ của phần này

Hai bảng sinh viên (100 khối) và đăng ký học (400 khối) lớn hơn nhiều so với bộ nhớ chỉ có 3 (hay 25) khối. Đề bài muốn biết sắp xếp một bảng, hoặc ghép hai bảng theo ID, tốn bao nhiêu lần đọc ghi đĩa. Thời gian đo bằng số lần truyền khối nhân 0,1 ms cộng số lần định vị nhân 4 ms. Mạch này đi từ phát biểu hai bài toán (sắp xếp ngoài, kết nối) đến hai cách làm ngây thơ: sắp qua chỉ mục B+-Tree tốn 41 000 ms, và vòng lặp lồng tốn 141 640 đến 220 410 ms. Cả hai được so với một lần quét bảng chỉ tốn 44 ms, rồi mạch kết bằng bảng ứng dụng trong PostgreSQL và MySQL. Thông điệp: phải đọc các khối liền nhau, và đọc ít lần.

Tôi phải tự suy ra hai điều. Thứ nhất, con số 44 ms là mốc mà các thuật toán sau phải tiến gần tới; trang không nói điều này (lec13-s01-08). Thứ hai, câu hỏi "bộ nhớ 3 hay 25 khối" ở lec13-s01-05 nói đến 25 khối, nhưng con số này không xuất hiện ở trang nào khác trong mạch. Lý do cần sắp xếp và kết nối (ORDER BY, câu truy vấn có ghép bảng) chỉ có ở trang cuối, lec13-s01-11.

### 2. Các phương pháp xuất hiện

**(a) Sắp bảng đăng ký học bằng cách đi theo chỉ mục B+-Tree (lec13-s01-07, lec13-s01-08)**
- *Ý tưởng:* lá của B+-Tree đã xếp theo ID, nên đi lá từ trái sang phải rồi lấy từng bản ghi là ra thứ tự đã sắp.
- *Các bước:* các lá nằm sẵn trong bộ đệm. Với mỗi mã ID theo thứ tự lá, ta đi theo con trỏ tới khối chứa bản ghi, định vị tới khối đó rồi đọc khối lên.
- *Vì sao giải được bài toán:* kết quả có thứ tự nhờ thứ tự của lá.
- *Vì sao đắt:* trang ghi đáp số là 10 000 lần định vị và nói "khối liền nhau chung một lần định vị". Câu này chỉ giải thích dòng "quét" (400 khối, 1 lần định vị). Nó không giải thích vì sao đọc qua chỉ mục lại là 10 000 lần chứ không phải 400. Hình chỉ vẽ 8 mã trỏ tới 8 khối khác nhau. Không có chỗ nào cho thấy mỗi khối chứa 25 bản ghi rải rác theo ID, rằng cùng một khối bị ghé lại nhiều lần, hay rằng bộ nhớ 3 khối đã đẩy khối cũ ra trước khi nó được ghé lại. → **Lý do mỗi bản ghi tốn riêng một lần định vị và một lần truyền: không rút ra được từ trang chiếu (lec13-s01-07, lec13-s01-08).**
- *Khác cách trước:* đây là cách đầu tiên trong mạch. Trang so nó với "quét, chưa sắp", nhưng quét không cho ra kết quả đã sắp. Vì sao phép so này có ý nghĩa thì **không rút ra được từ trang chiếu (lec13-s01-08)**.

**(b) Sắp xếp ngoài bộ nhớ (lec13-s01-06)**
- Mạch này chỉ phát biểu bài toán: đầu vào, đầu ra, và một hình với mũi tên "sắp theo A" nối từ đầu vào đến đầu ra. Đây là phần giới thiệu nên chấp nhận được, vì thuật toán được dạy ở mạch 2.
- Khóa sắp "A" là gì thì không rõ. Đầu ra có thứ tự a14, a19, …, d7, d21, d31, nghĩa là sắp theo cả chữ lẫn số. Trong khi đó ở lec13-s01-09, A chỉ là chữ cái. → **Khóa A của 12 bản ghi: không rút ra được từ trang chiếu (lec13-s01-06).**
- Cụm "ra: chuyển thẳng" có nghĩa gì (đưa thẳng cho phép toán kế tiếp, không ghi xuống đĩa): **không rút ra được từ trang chiếu (lec13-s01-06).**

**(c) Kết nối vòng lặp lồng (lec13-s01-10)**
- *Ý tưởng (lấy từ tiêu đề):* với mỗi bản ghi của r, quét toàn bộ s.
- *Các bước:* đọc một khối của r vào bộ nhớ. Với từng bản ghi trong khối đó, định vị về khối đầu của s rồi đọc s từng khối. So bản ghi đang giữ với từng bản ghi của s, cặp nào thỏa θ thì ghép lại và đưa vào khối ra. Xong một khối r thì định vị về r để đọc khối kế tiếp.
- *Vì sao giải được bài toán:* mọi cặp đều được xét, nên đúng với mọi điều kiện θ.
- *Khác cách (a):* đây là bài toán khác (ghép chứ không sắp). Cách này đọc s liền mạch, mỗi lần quét chỉ tốn một lần định vị, nhưng phải quét s n_r lần.
- Dòng "s vừa bộ nhớ: 500, 2" mâu thuẫn với giả thiết M = 3 ghi ngay trên trang. Cách làm khi s vừa bộ nhớ (đọc s một lần, giữ trong bộ nhớ) và vì sao kết quả là 500 lần truyền, 2 lần định vị: **không rút ra được từ trang chiếu (lec13-s01-10).**
- Vì sao để đăng ký học (bảng lớn hơn) làm quan hệ ngoài lại rẻ hơn: trang không nhận xét. Tôi phải tự so 10 000·100 với 5 000·400.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| b·t_T + S·t_S (lec13-s01-02, lec13-s01-08) | Số khối truyền nhân thời gian truyền một khối (0,1 ms), cộng số lần định vị nhân thời gian định vị một lần (4 ms), ra tổng thời gian I/O. Màu cam là truyền, màu xanh là định vị, khớp với bảng và thanh ở lec13-s01-08. | Trang không nêu tỉ lệ then chốt "một lần định vị bằng 40 lần truyền". |
| b_r = ⌈n_r / f_r⌉ (lec13-s01-02) | Số khối bằng số bản ghi chia số bản ghi mỗi khối, làm tròn lên. | **f_r là gì: không rút ra được từ trang chiếu (lec13-s01-02).** Chỉ đoán được nhờ cột "Mỗi khối" ở lec13-s01-05 (5 000/50 = 100). |
| 10 000 lần, 41 000 ms (lec13-s01-08) | Đọc qua chỉ mục: mỗi bản ghi tốn một lần truyền và một lần định vị, tức 1 000 + 40 000 ms. | Không có công thức tổng quát n_r(t_T + t_S) và không có lý do (xem 2a). "932 lần" là 41 000/44, nhưng không ghi rõ là "chậm gấp". |
| r ⋈_θ s = mọi t_r·t_s thỏa θ (lec13-s01-09) | Lấy mọi cặp bản ghi, giữ cặp thỏa điều kiện và ghép chúng thành một bản ghi. | **θ là gì (điều kiện trả đúng/sai trên một cặp) và phép "·" (nối hai bản ghi) có nghĩa gì: không rút ra được từ trang chiếu.** Phải suy ngược từ hình (a, 3, A). Hình cũng không ghi tên cột r(A, B), s(A, C). |
| Số lần truyền n_r·b_s + b_r, số lần định vị n_r + b_r (lec13-s01-10) | (1) mỗi bản ghi ngoài quét trọn b_s khối của s; (2) đọc r một lần; (3) mỗi lần quét s tốn một lần định vị; (4) mỗi khối r tốn một lần định vị để quay về r. | Trong mã giả không có dòng nào "đọc khối" hay "định vị", nên không chỉ được (1) đến (4) ứng với dòng nào. Trang không nói phần ghi kết quả có được tính hay không. |

**Tóm lại:** đọc chỉ từ mặt trang, sinh viên kể lại được ý đồ chung và thuật toán vòng lặp lồng. Sinh viên không kể được lý do cốt lõi của ví dụ chỉ mục (vì sao 10 000 lần), không hiểu ý nghĩa của mốc 44 ms, và không đọc được θ, phép "·", f_r. Đó là những chỗ cần sửa trước tiên.

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 1 là phần mở đầu. Thuật toán chính (sắp xếp–trộn, kết nối theo khối, băm) nằm ở mạch 2–5. Vì vậy mạch này cần làm đủ phần "bài toán → ví dụ → ứng dụng thực tế" cho hai bài toán. Hai thuật toán mốc (đọc qua chỉ mục, vòng lặp lồng) là thuật toán phụ, chỉ cần đi vòng rút gọn: ý tưởng, mã giả, độ phức tạp.

| Trang | Vai trò hiện tại | Đúng vị trí? |
|---|---|---|
| s01–s04 | Bìa, tiên quyết, mục tiêu, nội dung | ✓ |
| s05 | Vấn đề trung tâm | ✓ |
| s06 | Bài toán sắp xếp ngoài | ✓ |
| s07–s08 | Ví dụ (câu hỏi, lời giải) | ✓ đúng thứ tự, nhưng thiếu lý do |
| s09 | Bài toán kết nối và ví dụ nhỏ | ✓ |
| s10 | Thuật toán phụ: vòng lặp lồng | lệch (xem dưới) |
| s11 | Ứng dụng thực tế | **lệch: đặt sau thuật toán, ở cuối mạch** |
| — | Bài tập cuối mạch | **thiếu** |

Các chỗ lệch:

1. **Ứng dụng đặt sai chỗ (lec13-s01-11).** Ứng dụng của sắp xếp ngoài phải đứng ngay sau ví dụ s07–s08. Ứng dụng của kết nối phải đứng sau s09. Hiện cả hai bị dồn về sau thuật toán vòng lặp lồng. Bảng ứng dụng còn nhắc đến "băm" và "kết nối bằng" trong khi hai khái niệm này chưa được dạy.
2. **Thuật toán phụ "sắp qua chỉ mục" (lec13-s01-07, lec13-s01-08) chỉ có số liệu.** Không có câu ý tưởng, không có mã giả (dù chỉ 3 dòng), không có công thức chi phí tổng quát n_r(t_T + t_S).
3. **Vòng lặp lồng (lec13-s01-10) chưa đủ vòng rút gọn:**
   - Mã giả không có hàm con được đặt tên và không có lệnh I/O tường minh (đọc khối, định vị, ghi khối ra khi đầy). Vì vậy không nối được với các thành phần (1)–(4) của công thức.
   - Bảng chi phí không phân biệt trường hợp tốt nhất và xấu nhất. Dòng "s vừa bộ nhớ" thực chất là trường hợp tốt nhất nhưng lại nằm dưới giả thiết M = 3.
   - Trang không có ví dụ chạy tay. Vòng rút gọn không bắt buộc phần này, nhưng mạch 4 (lec13-s04-05) chạy tay kết nối theo khối trên đúng cặp dữ liệu nhỏ ở s09, nên thiếu điểm so sánh với vòng lặp lồng.
4. **Không có phần hiện dần theo lượt bấm.** Trong `mach.md` của mạch này không có ⟨bấm k⟩ nào. Bảng và thanh ở s08, bảng ở s10, hình ở s06 đều hiện cùng một lúc.
5. **Không có bài tập cuối mạch.** Trong khi đó lec13-s06-06 xếp Bài tập 13.1 vào mục "Vòng lặp lồng", tức đúng nội dung của mạch này.
6. **Tính chất "khối liền: một lần định vị" (lec13-s01-06)** là giả thiết mô hình, được nêu mà không có hình đĩa hay lý giải. Phần giải thích trực quan ở s08 chỉ áp dụng cho dòng quét.
7. **Số liệu "25 khối" (lec13-s01-05)** được nêu ở vấn đề trung tâm nhưng không được dùng hay hứa hẹn ở trang nào sau đó trong mạch.

---

## Góp ý theo từng trang

### lec13-s01-02: Tiên quyết và quy ước
- **Vấn đề:** f_r chưa được định nghĩa. Đơn vị của M (khối) chưa nêu. Tỉ lệ t_S / t_T = 40, con số chi phối mọi so sánh về sau và được nhắc lại ở lec13-s07-13, không được làm nổi bật. Chưa có quy ước "không tính lần ghi kết quả cuối".
- **Đề xuất:**
  - Thêm dòng "f_r: số bản ghi mỗi khối; M: số khối bộ nhớ".
  - Thêm một hình nhỏ: một cái đĩa với đầu đọc, mũi tên "định vị 4 ms" (di chuyển đầu đọc) và một dải khối liền với nhãn "truyền 0,1 ms/khối".
  - Thêm chú thích nổi: **1 lần định vị = 40 lần truyền**.
  - Thêm quy ước: "không tính ghi kết quả".

### lec13-s01-05: Vấn đề trung tâm
- **Vấn đề:** câu "Câu hỏi: bộ nhớ 3 hay 25 khối." đọc như một câu hỏi lựa chọn, trong khi thực ra nó là điều kiện. Chữ "hay" trong "sắp một bảng hay ghép hai bảng" cũng gây hiểu lầm tương tự. Không có hình nào cho thấy bộ nhớ nhỏ đến mức nào so với bảng. Trang không nêu tên cột ID.
- **Đề xuất:**
  - Tách thành hai câu hỏi: "(a) Sắp đăng ký học theo ID; (b) Ghép sinh viên với đăng ký học theo ID. Bộ nhớ M = 3 hoặc M = 25 khối: mỗi việc tốn bao nhiêu lần truyền, bao nhiêu lần định vị, bao nhiêu ms?"
  - Ghi tên cột "Mỗi khối (f_r)" và "Khối (b_r)".
  - **Hình đề xuất:** ba thanh ngang vẽ cùng tỉ lệ: đăng ký học 400 ô, sinh viên 100 ô, bộ nhớ 3 ô (thêm một vạch đứt ở 25 ô), nhãn "bộ nhớ = 0,75% bảng đăng ký học".
  - Thêm một dòng hứa hẹn: "Mạch này: cách ngây thơ; mạch 2–5: cách tốt, với M = 3 và M = 25".

### lec13-s01-06: Bài toán sắp xếp ngoài
- **Vấn đề:** khóa A không rõ (xem mục 2b). Mũi tên "sắp theo A" che mất chỗ khó của bài toán. "ra: chuyển thẳng" chưa được giải nghĩa.
- **Đề xuất:**
  - Ghi "khóa: (chữ cái, số), so chữ trước rồi đến số". Cách này khớp với lec13-s03-06.
  - Hiện dần theo bốn lượt bấm:
    1. 12 ô đĩa, bộ đếm "quét một lượt: 12 truyền · 1 định vị".
    2. Khung bộ nhớ 3 ô đặt quanh g24, a19, d31, nhãn "chỉ thấy 3 trong 12".
    3. Một dấu "?" lớn trên mũi tên, kèm câu hỏi "a14 nằm cuối đĩa, làm sao biết nó phải đứng đầu khi chỉ thấy 3 ô?"
    4. Dải đầu ra, kèm nhãn "chuyển thẳng = đưa cho phép toán kế tiếp, không ghi đĩa".
  - Thêm dòng: "Ví dụ này sẽ được chạy tay ở mạch 2 và 3", để sinh viên biết cần nhớ dữ liệu này.

### lec13-s01-07: Ví dụ sắp qua chỉ mục, câu hỏi
- **Vấn đề:** hình làm sinh viên dễ trả lời "400". Mỗi mã trỏ tới một khối riêng, nên không thấy khối nào bị đọc lại. Trang cũng không nhắc rằng bộ nhớ chỉ có 3 khối.
- **Đề xuất hình (hiện dần theo lượt bấm):**
  - Giữ cây và dải 400 khối. Thêm bên phải một hộp "bộ nhớ: 3 khối".
  - Lượt 1–3: ID 1, 2, 3 lần lượt nạp ba khối khác nhau. Bộ đếm định vị tăng lên 1, 2, 3.
  - Lượt 4: ID 4 nạp một khối mới, khối của ID 1 bị đẩy ra (vẽ gạch xám).
  - Lượt 5: thêm một mã ở lá xa hơn, chẳng hạn ID 37, trỏ về **đúng khối của ID 1**. Khối đó phải đọc lại, nhãn "đọc lại".
  - Chú thích cuối: "mỗi khối chứa 25 bản ghi rải rác theo ID → bị ghé khoảng 25 lần ở 25 thời điểm khác nhau".
- Câu hỏi giữ ba lựa chọn 4 / 400 / 10 000, nhưng hỏi thêm: "vì sao không phải 400?"

### lec13-s01-08: Ví dụ sắp qua chỉ mục, lời giải
- **Vấn đề:** lời giải chỉ có con số. Dòng "Trực quan" giải thích dòng quét chứ không giải thích dòng chỉ mục. Phép so với "quét, chưa sắp" chưa nói lên ý gì. "932 lần" chưa rõ nghĩa. Bảng và thanh hiện cùng một lúc.
- **Đề xuất:**
  - Lời giải: "10 000 lần: bản ghi kế tiếp theo ID gần như luôn nằm ở khối khác, và khối cũ đã bị đẩy khỏi bộ nhớ 3 khối, nên **mỗi bản ghi tốn 1 lần định vị và 1 lần truyền**: n_r(t_S + t_T) = 10 000 · 4,1 = 41 000 ms."
  - Đổi tên dòng thứ hai thành "**mốc dưới**: đọc mỗi khối một lần, liền nhau (chưa sắp)", kèm câu "mọi cách sắp đều phải đọc ít nhất chừng này. Mục tiêu: chỉ vài lần mốc này", nối lại với khẩu hiệu ở lec13-s01-01.
  - Đổi "932 lần" thành "chậm gấp 932 lần".
  - Hiện dần theo bốn lượt: (1) công thức tô màu, (2) dòng chỉ mục cùng thanh dài, (3) dòng quét cùng vạch 44 ms, (4) nhãn tỉ lệ và câu "mục tiêu".
  - Có thể thêm một thanh mờ "mạch 2, M = 25: 1 848 ms" (số liệu từ lec13-s02-11) để gợi trước.
- *Lỗi dàn trang:* tiêu đề bị mũi tên điều hướng đè lên ở chữ "CHỈ", và nhãn trục 20 000 trùng với mũi tên dưới.

### lec13-s01-09: Bài toán kết nối
- **Vấn đề:** chưa định nghĩa θ và phép "·". Trên hình chỉ có nhãn "r", "s", không ghi tên cột. Chưa nối với bài toán thật (sinh viên ⋈ đăng ký học). `mach.md` có ghi "xét 35 cặp" nhưng ảnh không có chi tiết này.
- **Đề xuất:**
  - Thêm định nghĩa: "θ: điều kiện trên một cặp (t_r, t_s), trả đúng/sai. t_r·t_s: nối hai bản ghi thành một".
  - Thêm một ví dụ hình nhỏ: (a, 3) · (a, A) → (a, 3, A).
  - Ghi nhãn cột "r(A, B)", "s(A, C)".
  - Thêm nhãn "7 × 5 = 35 cặp phải xét, 5 cặp khớp".
  - Thêm một dòng nối: "bài toán thật: sinh viên ⋈_{ID} đăng ký học: 5 000 × 10 000 = 5·10⁷ cặp, ra 10 000 bản ghi".
  - Thêm câu: "cặp dữ liệu nhỏ này sẽ được dùng lại ở mạch 4–5".

### lec13-s01-10: Vòng lặp lồng
- **Vấn đề:** mã giả không có I/O tường minh. Không có chạy tay. Dòng "s vừa bộ nhớ" mâu thuẫn với giả thiết M = 3. Không có nhận xét về việc chọn quan hệ ngoài. Bảng bị ngắt dòng làm số đọc sai: "2 000 / 100" trông như hai số riêng, tương tự "1 000 / 400" và "Định / vị".
- **Đề xuất mã giả** (tô màu dòng theo các thành phần (1)–(4)):
  ```
  VÒNG-LẶP-LỒNG(r, s, θ)
    với mỗi khối B của r:
      B ← ĐỌC-KHỐI(r)              ▷ (4) định vị về r, (2) truyền
      với mỗi tᵣ ∈ B:
        ĐỊNH-VỊ(s, khối 1)          ▷ (3)
        với mỗi khối C của s:
          C ← ĐỌC-KHỐI(s)           ▷ (1)
          với mỗi tₛ ∈ C:
            nếu θ(tᵣ, tₛ): XUẤT(tᵣ·tₛ)   ▷ khối ra đầy: chuyển đi
  ```
- **Ví dụ chạy tay ngay sau mã giả**, hiện dần, dùng dữ liệu nhỏ ở s09 với mỗi khối 2 bản ghi, giống lec13-s04-05:
  - r có 7 bản ghi trong 4 khối, s có 5 bản ghi trong 3 khối.
  - Mỗi lượt bấm là một bản ghi t_r. Mũi tên quét qua C₁, C₂, C₃ và cặp khớp sáng lên.
  - Bộ đếm "truyền · định vị" tăng theo các mốc: sau a3 là 4 · 2, sau b1 là 7 · 3, và cứ thế.
  - Tổng cuối: **7·3 + 4 = 25 lần truyền, 7 + 4 = 11 lần định vị**.
  - Ghi chú: ở mạch 4, kết nối theo khối trên cùng dữ liệu chỉ tốn 10 và 4.
- **Bảng chi phí:**
  - Chia hai phần: "xấu nhất (M = 3)" gồm hai dòng sinh viên ngoài và đăng ký học ngoài; "tốt nhất (s vừa bộ nhớ: đọc s một lần, giữ lại)" gồm dòng b_r + b_s = 500 truyền, 2 định vị.
  - Đổi thêm sang đơn vị dễ hình dung: 220 s ≈ 3,7 phút.
  - Cho số không ngắt dòng.
- **Thêm câu hỏi bấm:** "Vì sao để đăng ký học (bảng lớn hơn) làm ngoài lại rẻ hơn?" Lời giải: thành phần chính là n_r·b_s, và 10 000·100 < 5 000·400. Ghi chú thêm rằng ở mạch 4 kết luận sẽ đảo ngược (lec13-s04-10), nên đây là một chỗ so sánh đáng nhấn.
- **Hình đề xuất:** một biểu đồ thanh cùng thang với s08, gồm ba thanh 220 410, 141 640 và 58 ms, để thấy kết nối còn đắt hơn sắp xếp qua chỉ mục.

### lec13-s01-11: Ứng dụng
- **Vấn đề:** trang đặt ở cuối mạch. Cụm "kết nối bằng" đọc thành "kết nối bằng [cách gì]". Nội dung mỏng: không có con số, không thấy thuật toán xuất hiện ở đâu trong hệ thống thật.
- **Đề xuất:** tách thành hai trang.
  - **Ứng dụng sắp ngoài** (đặt sau s08): ORDER BY, GROUP BY, DISTINCT, dựng chỉ mục B+-Tree (CREATE INDEX) và kết nối trộn đều cần sắp. Trong PostgreSQL, khi dữ liệu vượt `work_mem` (mặc định 4 MB), `EXPLAIN ANALYZE` in ra dòng "Sort Method: external merge Disk: …kB". Nên đưa ảnh dòng này lên trang.
  - **Ứng dụng kết nối** (đặt sau s09): mọi câu truy vấn có nhiều bảng đều cần kết nối. MySQL dùng kết nối theo khối (`join_buffer_size`) cho đến 8.0.18, khi kết nối băm được thêm cho các phép **so bằng** (equi-join). Bộ tối ưu truy vấn ước lượng b·t_T + S·t_S cho từng cách rồi chọn cách rẻ nhất, tức chính công thức ở lec13-s01-02.
- Giữ câu kết luận "đọc khối liền nhau, ít lần" ở trang tổng kết của mạch.

### Thêm trang cuối mạch: Bài tập
- Đưa Bài tập 13.1 (đã xếp vào mục "Vòng lặp lồng" ở lec13-s06-06) về đây.
- Hoặc thêm câu tự kiểm tra: "M = 3, bảng sinh viên làm ngoài: nếu mỗi khối s chỉ chứa 10 bản ghi thì chi phí đổi thế nào?"

---

## Trình tự đề xuất cho mạch 1

1. s01–s04, giữ nguyên. Bổ sung cho s02: định nghĩa f_r và M, tỉ lệ 1 định vị = 40 truyền, quy ước không tính ghi kết quả.
2. s05, vấn đề trung tâm: tách hai câu hỏi, thêm hình bộ nhớ so với bảng vẽ cùng tỉ lệ.
3. s06, bài toán sắp ngoài: nêu rõ khóa, hiện dần.
4. s07–s08, ví dụ qua chỉ mục: hình có khối bị đọc lại, thêm công thức n_r(t_S + t_T), nêu mốc 44 ms là mục tiêu.
5. **Ứng dụng sắp ngoài.**
6. s09, bài toán kết nối: định nghĩa θ và "·", ghi tên cột, nêu 35 cặp, nối với sinh viên ⋈ đăng ký học.
7. **Ứng dụng kết nối.**
8. s10, vòng lặp lồng: ý tưởng, mã giả có I/O, chạy tay ra 25 truyền và 11 định vị, chi phí tốt nhất/xấu nhất, câu hỏi chọn quan hệ ngoài.
9. **Bài tập cuối mạch.**

## Thứ tự ưu tiên sửa
1. Nêu lý do "10 000 lần" và đổi hình ở lec13-s01-07 để thấy khối bị đọc lại.
2. Nói rõ vai trò mốc của 44 ms (lec13-s01-08).
3. Định nghĩa θ, phép "·", f_r và khóa A (lec13-s01-02, lec13-s01-06, lec13-s01-09).
4. Đưa I/O vào mã giả và thêm chạy tay cho vòng lặp lồng; sửa dòng "s vừa bộ nhớ" và lỗi ngắt số (lec13-s01-10).
5. Chuyển và tách trang ứng dụng; thêm bài tập cuối mạch.
6. Thêm hiện dần theo lượt bấm ở s06, s08, s10.

---

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 6 |
