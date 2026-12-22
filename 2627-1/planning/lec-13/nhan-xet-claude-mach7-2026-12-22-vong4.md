# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `7f41a9d` cộng thay đổi chưa commit; 14 trang (lec13-s07-00, lec13-s07-01, lec13-s07-02, lec13-s07-03, lec13-s07-04, lec13-s07-05, lec13-s07-06, lec13-s07-07, lec13-s07-08, lec13-s07-09, lec13-s07-10, lec13-s07-11, lec13-s07-12, lec13-s07-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-22-vong3.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/7

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Phần giảng đang đúng trần 72 trang (NT-DSFA-15): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Cải tiến và thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1. Không `fragment` ngoài ví dụ chạy tay ngay sau listing.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec13-s07-00, lec13-s07-01, lec13-s07-02, lec13-s07-03, lec13-s07-04, lec13-s07-05, lec13-s07-06, lec13-s07-07, lec13-s07-08, lec13-s07-09, lec13-s07-10, lec13-s07-11, lec13-s07-12, lec13-s07-13), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét mạch 7 "Bài tập trên lớp" (lec13-s07-00 … lec13-s07-13), bản sau chỉnh sửa

Tôi đã đọc 14 ảnh theo thứ tự, đối chiếu công thức với `mach.md`, dùng `cac-mach-khac.md` để biết sinh viên đã học gì, và tính lại mọi số trên trang. Tất cả đều đúng:
- **Bài 13.7 (đĩa từ):** 53 010 s; 94 %; 6 510 s; 8,1 lần; −48 500 s; +2 000 s.
- **Bài 13.8 (flash):** 500,04 s; 506,04 s; 1,2 %; −194 s; +200 s; chênh 6 s.
- **Bài 13.9, câu (a) và (b):** 201 800 và 201 500; 14 500 lần truyền, 10 054 lần định vị.
- **Bài 13.9, câu (c) và (d):** 47 300 · 43 700 · 8 300 · 7 012 · 6 800 · 6 900; bảng M = 3…8; mốc 18 250 ms và 19 090 ms; bốn dòng M = 30.

**Bản này sửa đúng sáu chỗ nhỏ:**
1. Bỏ câu sai "đúng trên flash" ở s07-13.
2. Ngoặc (2) ở s07-03 nay bao cả ⌈b_r/b_b⌉(2p − 1).
3. s07-07 có dòng b₁ = 20 000/25 = 800, b₂ = 45 000/30 = 1 500.
4. s07-08 có câu "Sắp bỏ lần ghi cuối; trộn đọc lại r₁, r₂ đã ghi".
5. s07-09 có cả hai chiều của "khi và chỉ khi" (M ≤ 28 và M ≥ 29), cộng dòng 6 900 = 3·2 300.
6. s07-11 ghi "(6 900 + 4·28)".

**Năm chỗ nặng vẫn còn:**
1. Trang mở đầu chưa đặt câu hỏi trung tâm (s07-00).
2. Phân hoạch đệ quy chưa đi vòng rút gọn (s07-09).
3. Câu (a) chưa trả lời "theo M" (s07-07).
4. Mạch đã hứa so đĩa từ với flash, nhưng bài kết nối không có số flash nào và không có quy tắc chung (s07-13).
5. Trang s07-10 gần trống trong khi bài đang đúng trần 72 trang.

**Một chỗ mới thấy:** s07-07 kết luận "r₂ ngoài ít hơn" ở M = 8. Ba trang sau, s07-10 lại chọn "r₁ ngoài" mà không nói vì sao. Đến s07-13 thì r₁ lại ít truyền hơn (44 300 so với 44 700). Sinh viên thấy hai kết quả ngược nhau mà không có lời giải thích.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Phần này đem công thức chi phí đã học (sắp xếp–trộn, lô b_b, kết nối theo khối, trộn, băm) áp vào số liệu cỡ thật. Đầu tiên là sắp 40 GB trên đĩa từ rồi trên flash, sau đó so ba cách kết nối r₁ ⋈ r₂ theo M. Điều rút ra: đếm số lần truyền có thể chọn sai, vì định vị trên đĩa từ đắt gấp 40–50 lần truyền, còn trên flash chỉ gấp 2. Mạch đi như sau:
- lô 100 nhanh gấp 8,1 lần trên đĩa từ;
- trên flash kết quả đảo;
- ba cách kết nối;
- so theo số lần truyền: băm thắng khi M ≤ 201;
- so theo thời gian: theo khối thắng;
- kiểm tra M = 30.

Sinh viên **đoán được** câu hỏi của mạch từ dòng từ khóa "lần truyền hay thời gian" ở s07-00, nhưng **không đọc được** nó thành câu. Câu hỏi chỉ thành câu ở dòng cuối của s07-13. Vì sao hai bài sắp xếp đi trước bài kết nối, và chúng nối với nhau thế nào, thì **không rút ra được từ trang chiếu lec13-s07-00**.

### 2. Từng phương pháp

**(A) Sắp xếp–trộn, b_b = 1, đĩa từ (lec13-s07-02).**
- *Ý tưởng:* bộ nhớ chứa 10⁴ khối, nên tạo 1 000 đoạn rồi trộn hết trong một lượt.
- *Các bước:*
  - đổi GB, MB ra số khối, đổi tốc độ ra thời gian mỗi khối;
  - tạo đoạn: đọc, sắp, ghi; mỗi đoạn hai lần định vị;
  - lượt cuối chỉ đọc; các đoạn đọc xen kẽ, nên mỗi khối một lần định vị;
  - nhân số lần truyền với 0,1 (màu cam), số lần định vị với 5 (màu lam).
- *Vì sao giải được:* K = 9 999 ≥ 1 000 đoạn.
- *Kết quả:* định vị chiếm 94 %.
- Kể lại được. Riêng ý "lượt cuối mỗi khối một lần định vị" phải nhớ từ s02-10.

**(B) Lô b_b = 100 (lec13-s07-03).**
- *Ý tưởng:* mỗi lần định vị đọc cả lô 100 khối. Đổi lại chỉ còn 99 đường trộn, nên phải thêm một lượt.
- *Hình:* bớt 48 500 s định vị, thêm 2 000 s truyền.
- *Khác (A):* đổi số đường trộn lấy số lần định vị.
- **Không rút ra được từ trang chiếu lec13-s07-03:**
  - vì sao mỗi lô bị định vị 2p − 1 = 3 lần: lượt 1 đọc và ghi, lượt cuối chỉ đọc. Nhãn "mỗi lô: 2p − 1 lần" chép lại s03-03 mà không giải thích;
  - lượt giữa biến 1 000 đoạn thành bao nhiêu đoạn (11).

**(C) Flash (lec13-s07-05).**
- *Ý tưởng:* định vị chỉ đắt gấp đôi truyền, nên thêm một lượt để bớt định vị không còn lợi: +200 s so với −194 s.
- Kể lại được đầy đủ.

**(D) Kết nối theo khối (lec13-s07-07).**
- *Ý tưởng:* nạp M − 2 khối của quan hệ ngoài làm một nhóm; mỗi nhóm quét quan hệ trong một lần.
- *Ví dụ M = 8:* r₁ có 134 nhóm, nhóm cuối chỉ 2 khối mà vẫn quét trọn r₂, nên r₂ ngoài ít truyền hơn 300.
- Nguồn của 800 và 1 500 nay đã có trên trang.
- **Không rút ra được từ trang chiếu lec13-s07-07:**
  - câu trả lời "theo M". Câu "phần làm tròn quyết định" nói *cái gì* quyết định, chưa nói *theo chiều nào*;
  - cột Định vị (268 so với 500) có mà không dùng. Vì vậy sinh viên không hiểu vì sao s07-10 lại chọn "r₁ ngoài".

**(E) Kết nối trộn, chưa sắp (lec13-s07-08).**
- *Ý tưởng:* sắp ngoài hai quan hệ theo C, ghi ra đĩa, rồi đi song song một lượt.
- *Khác (D):* không quét lại quan hệ trong, nhưng trả chi phí sắp.
- Dòng "ghi rᵢ đã sắp" nay hiểu được nhờ câu chú thích mới.
- Vì sao bước trộn tốn 2 300 lần định vị thì phải nhớ s05-09. Chấp nhận được.

**(F) Kết nối băm, r₁ dựng (lec13-s07-09).**
- *Ý tưởng:* mỗi phân hoạch của r₁ phải vừa bộ nhớ, và cần thêm một khối vào. Hình 28/29 ô cho thấy rõ chỗ "thiếu 2".
- Hai chiều "M ≤ 28 đều thiếu", "M ≥ 29 đều vừa" nay đọc được, nhưng viết bằng ký hiệu.
- **Không rút ra được từ trang chiếu lec13-s07-09:**
  - phân hoạch đệ quy làm gì;
  - vì sao q = ⌈log_{M−1}(800/M)⌉;
  - vì sao chi phí là 4 600q + 2 300;
  - hai hàng của bảng thực ra là một công thức (q = 1 ⇔ M ≥ 29).

  Mạch 5 chỉ có một dòng định nghĩa và một ví dụ số (s05-14).

**(G) So theo số lần truyền (lec13-s07-11).**
- *Ý tưởng:* chia M thành ba miền; trên mỗi miền so chặn dưới của bên này với chặn trên của bên kia.
- Kể lại được.

**(H) So theo thời gian (lec13-s07-12).**
- *Ý tưởng:* băm có ít nhất 4 600 lần định vị, nên tốn ≥ 19 090 ms ở mọi M. Theo khối, từ M ≥ 9 chỉ còn ≤ 18 250 ms. Với M ≤ 8 thì so từng dòng.
- Kể lại được.

**(I) Kiểm tra M = 30 (lec13-s07-13).**
- Theo số lần truyền: băm < trộn < theo khối. Theo thời gian trên đĩa từ: theo khối < băm < trộn.
- **Không rút ra được từ trang chiếu lec13-s07-13:**
  - câu "Trên đĩa từ, đếm lần truyền chọn sai" chỉ đúng ở M = 30, hay luôn đúng? Thực ra ở M ≥ 202 đếm lần truyền chọn đúng;
  - trên flash thì bài kết nối ra sao: lời hứa "flash: định vị rẻ" ở s07-00 không được trả lời cho 13.9;
  - cột "ms" dùng t_S, t_T nào (phải nhớ s07-10).

### 3. Các công thức chính

| Công thức (trang) | Mỗi thành phần đo gì, làm gì | Rút ra từ trang? |
|---|---|---|
| b_r, M, D, t_T, t_S (s07-02) | đổi đơn vị ra số khối, số đoạn, ms mỗi khối | Có |
| b = 2b_r + b_r; S = 2D + b_r (s07-02) | (1) tạo đoạn: đọc, ghi; mỗi đoạn 2 lần định vị · (2) lượt cuối: mỗi khối 1 lần định vị | Có; "mỗi khối một lần" nhờ nhớ s02-10 |
| T = b·0,1 + S·5 (s07-02) | lần truyền × t_T (cam) + lần định vị × t_S (lam) | Có |
| K = ⌊10⁴/100⌋ − 1; p = 2 vì 1 000 ≤ 99² (s07-03) | số đường khi nạp theo lô; hai lượt đủ cho 99² đoạn | Có |
| S = 2D + ⌈b_r/b_b⌉(2p − 1) (s07-03) | 10⁵ lô, mỗi lô bị định vị 2p − 1 lần | Một phần: vì sao 2p − 1 **không rút ra được (lec13-s07-03)** |
| t_S/t_T = 2 so với 50 (s07-05) | định vị đắt gấp bao nhiêu lần truyền | Có |
| ℓ = ⌈b/(M − 2)⌉; 1 500ℓ₁ + 800; 2ℓ₁ (s07-07) | số nhóm; mỗi nhóm quét trọn r₂, cộng một lần đọc r₁; mỗi nhóm 2 lần định vị | Có |
| "≈ 1 200 000/(M − 2), phần làm tròn quyết định" (s07-07) | phần chính chung của hai cách | Có, nhưng **không dẫn tới câu trả lời (lec13-s07-07)** |
| bảng 5 phần, p₁, p₂ (s07-08) | sắp, ghi lại, trộn | Có (mới) |
| n_h = ⌈800/M⌉; n_h + 1 ≤ M (s07-09) | số phân hoạch để mỗi phần r₁ ≤ M khối; thêm một khối vào | Có nhờ hình; n_h phải nhớ s05-13 |
| q; 4 600q + 2 300; 4 600q (s07-09) | số tầng chia; mỗi tầng đọc và ghi 2 300 khối; tầng cuối dựng và dò | **Không rút ra được (lec13-s07-09)** |
| 158ℓ₁ + 80; ≥ 19 090 (s07-12) | thời gian theo khối; mức sàn của băm | Có |
| T_h ≥ 19 090 > 4 662 (s07-13) | sàn của băm so với theo khối | Có (lặp lại s07-12) |

---

## Các đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất lần trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Sửa "đúng trên flash" | s07-13 | **Đã làm** | Bỏ được câu sai, nhưng không thay bằng số flash hay quy tắc chung |
| Cột flash, quy tắc Δb < (t_S/t_T)·ΔS, hình hòa vốn | s07-13 | Chưa làm | Mạch vẫn chưa khép lời hứa "flash" ở s07-00 |
| Đầu cột "ms (t_S = 4, t_T = 0,1)" | s07-13 | Chưa làm | Dòng T_h cho biết gián tiếp |
| Vòng rút gọn phân hoạch đệ quy | s07-09 | **Chưa làm** | Vẫn là chỗ lệch trình tự nặng nhất; đã ba vòng chưa sửa |
| Gộp s07-10 vào s07-06 | s07-10 | Chưa làm | Trang vẫn gần trống |
| Câu hỏi trung tâm | s07-00 | Chưa làm | |
| Nhắc mô hình, câu dự đoán | s07-01, s07-04 | Chưa làm | |
| Ngoặc (2) bao cả (2p − 1) | s07-03 | **Đã làm** | Nhãn chưa nói "3 lần = lượt 1 đọc và ghi + lượt cuối đọc" |
| Màu cho T, dải lượt "1 000 → 11 → ra" | s07-03 | Chưa làm | |
| Nguồn 800, 1 500 | s07-06/07 | **Đã làm** (đặt ở s07-07) | Tốt |
| Ví dụ chung M = 30 từ đầu | s07-06 | Chưa làm | |
| Câu trả lời (a) theo M; dòng thời gian M = 8 | s07-07 | Chưa làm | Nay thành mâu thuẫn r₁/r₂ (xem ưu tiên 2) |
| Chú thích "ghi lại" | s07-08 | **Đã làm, tốt** | |
| Hai chiều của "khi và chỉ khi" | s07-09 | **Đã làm** | Còn viết bằng ký hiệu; chưa nhắc n_h (s05-13) |
| "6 900 + 4·28" | s07-11 | **Đã làm** | "43 700: bỏ khối lẻ" chưa ghi |
| Hình hai đường thay trục chia miền | s07-11 | Chưa làm | Không bắt buộc |

---

## Đối chiếu trình tự NT-DSFA-14 / NT-DSFA-15

Mạch 7 là khâu "bài tập cuối" của cả bài. Với mỗi bài tập, tôi áp trình tự rút gọn: đề → tính chất và mô hình dùng → ý tưởng → các bước → đánh giá. Thêm vào đó là quy tắc vòng rút gọn cho thuật toán phụ.

1. **Thuật toán phụ chưa đi vòng rút gọn (lec13-s07-09).** Phân hoạch đệ quy cho hàng 4 600q + 2 300, rồi hàng này dùng thẳng ở s07-11 và s07-12. Cả ba phần đều thiếu: ý tưởng, mã giả có tên hàm và lời gọi lại, độ phức tạp.
2. **Thiếu bước "tính chất, mô hình" trước lời giải.** Các trang dùng công thức của bài trước mà không nhắc:
   - s07-01 → s07-02, s07-03: K, p, b, S của s02-10 và s03-03;
   - s07-09: n_h ≥ ⌈b_s/M⌉ của s05-13.

   Riêng s07-08 nay đã nhắc "bỏ lần ghi cuối".
3. **Thiếu bước "ý tưởng".** Mỗi trang lời giải đi thẳng vào công thức. Các mạch khác của bài đều có dòng "Trực quan." (s02-10, s04-08, s05-13), còn mạch 7 không có dòng nào.
4. **Ví dụ đổi liên tục trong bài 13.9.** Câu (a) dùng M = 8, (b) dùng M = 30, (c) dùng M = 28/29 và M = 10. Ví dụ chung M = 30 chỉ hiện ở cuối (s07-13). Vì đổi M, kết luận "r₂ ít hơn" ở (a) bị đảo ngầm ở s07-13.
5. **Đánh giá chưa chặt ở ba chỗ:**
   - (a) chưa trả lời "theo M" (s07-07);
   - hàng M ≥ 29 tính khối lẻ, hàng M ≤ 28 bỏ khối lẻ mà không ghi (s07-09, s07-11);
   - phạm vi của câu "trên đĩa từ, đếm lần truyền chọn sai" không rõ (s07-13).
6. **Đề tách trang không đều.** Đề 13.7 và 13.8 gom đủ câu hỏi con trên một trang, riêng câu (d) của 13.9 tách ra s07-10. Trang này gần trống trong khi bài đang đúng trần.
7. **Cải tiến:** không có, chấp nhận được với mạch bài tập.
8. **Ứng dụng:** đúng NT-DSFA-15, không nhắc lại (đã có ở s01-11).
9. **Lượt bấm:** không có `fragment`, đúng, vì mạch không có listing.

---

## Vấn đề và đề xuất theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1: khép mạch bằng một quy tắc và cột flash (lec13-s07-13)

Mạch có ba phép so cùng một dạng: phương án B tốn thêm Δb lần truyền nhưng bớt ΔS lần định vị. B nhanh hơn khi và chỉ khi **Δb/ΔS < t_S/t_T**. Tôi đã tính lại ba phép so:

| Phép so (phương án ít định vị) | Δb | ΔS | Δb/ΔS | Đĩa từ (40–50) | Flash (2) |
|---|---|---|---|---|---|
| M = 8: r₁ ngoài so với r₂ ngoài | 300 | 232 | 1,29 | r₁ thắng | r₁ thắng |
| 13.7: b_b = 100 so với b_b = 1 | 2·10⁷ | 9,7·10⁶ | 2,06 | lô 100 thắng | b_b = 1 thắng (sát nút: chênh 6 s) |
| M = 30: theo khối so với băm | 37 292 | 4 650 | 8,02 | theo khối thắng | băm thắng |

**Đề xuất cho s07-13:**
- **Bỏ dòng T_h ≥ 19 090 > 4 662.** Nó lặp lại s07-12, bỏ đi để lấy chỗ.
- **Thêm cột "flash (ms)":** (a) r₁ 444,16; (a) r₂ 449,16; (b) 346,08; (c) ≤ 164,24. Đổi đầu cột "ms" thành "đĩa từ (ms)".
- **Hình mới thay chỗ dòng T_h:** một "thước tỉ lệ".
  - Trục ngang log từ 1 tới 100, nhãn "Δb/ΔS: số lần truyền phải trả thêm cho mỗi lần định vị bớt được".
  - Hai vạch đứng có nhãn: "flash: t_S/t_T = 2" và "đĩa từ: 40–50", tô dải 40–50.
  - Ba chấm có nhãn: "M = 8: r₁ ngoài" ở 1,29; "13.7: lô 100" ở 2,06; "M = 30: theo khối" ở 8,02.
  - Chú thích: "chấm nằm trái vạch của thiết bị: phương án ít định vị thắng trên thiết bị đó".

  Nhìn hình, sinh viên thấy ngay mấy điều: chấm 13.7 nằm sát vạch flash, nên chỉ chênh 1,2 %. Chấm M = 30 nằm giữa hai vạch, nên đổi thiết bị là đổi người thắng. Chấm M = 8 nằm trái cả hai vạch, nên đếm lần truyền sai trên cả flash.
- **Câu kết luận:** "Đếm lần truyền chọn đúng khi Δb/ΔS > t_S/t_T. Ở M = 30, trên flash đếm lần truyền chọn đúng (băm), trên đĩa từ chọn sai (theo khối nhanh nhất)."

### Ưu tiên 2: câu (a) trả lời theo M và giải mâu thuẫn r₁/r₂ (lec13-s07-07)

- **Thay dòng "Số hạng chính đều gần … phần làm tròn quyết định" bằng một tính chất có chứng minh ngắn.** Gọi e₁ = ℓ₁ − 800/(M − 2) và e₂ = ℓ₂ − 1 500/(M − 2) là phần trống của nhóm cuối, cùng nằm trong khoảng 0 ≤ e < 1. Khi đó:

  > (1 500ℓ₁ + 800) − (800ℓ₂ + 1 500) = 1 500e₁ − 800e₂ − 700.

  Không làm tròn thì r₁ ngoài ít hơn 700 lần truyền. r₂ chỉ ít hơn khi nhóm cuối của r₁ trống nhiều.
  - Ở M = 8: e₁ = 4/6, e₂ = 0, ra +300, nên r₂ ít truyền hơn.
  - Ở M = 30: e₁ = e₂ = 3/7, ra −400, nên r₁ ít truyền hơn (khớp 44 300 so với 44 700 ở s07-13).
- **Nhãn khung phóng to:** "nhóm cuối trống 4/6: quét r₂ thừa ≈ 1 000 lần truyền". Hình nhóm cuối 2 khối nay chính là e₁, nên hình và công thức nối thẳng vào nhau.
- **Thêm một dòng thời gian M = 8 trên đĩa từ:** "r₁: 21 252 ms, r₂: 22 150 ms. r₁ thua 300 lần truyền nhưng bớt 232 lần định vị, nên nhanh hơn; vì vậy (d) chọn r₁ ngoài."

  Dòng này đặt ngay ở câu (a) lần đầu tiên thông điệp của mạch xuất hiện trong bài kết nối, và giải thích lựa chọn ở s07-10.

### Ưu tiên 3: phân hoạch đệ quy đi vòng rút gọn (trang mới, không vượt trần)

- **Gộp:** chuyển đề câu (d) từ lec13-s07-10 thành gạch đầu dòng thứ tư trên lec13-s07-06 (trang còn khoảng một phần ba trống). Đề 13.9 khi đó đủ trên một trang như 13.7 và 13.8. Bỏ s07-10.
- **Trang được giải phóng** đặt ngay sau lec13-s07-09, tựa đề "Khi M ≤ 28: phân hoạch đệ quy".
  - *Ý tưởng (một dòng):* mỗi tầng chia mỗi phần thành M − 1 phần (1 khối vào, M − 1 khối ra) bằng một hàm băm mới, tới khi phần của r₁ vừa M khối.
  - *Mã giả:* dùng lại tên hàm của s05-11.
    ```
    KẾT-NỐI-BĂM-ĐỆ-QUY(r, s, j)        ▷ s dựng; tầng j dùng h_j
      nếu b_s ≤ M: W ← DỰNG(s); DÒ(r, W); trả
      s₁..s_{M−1} ← PHÂN-HOẠCH(s; h_j)
      r₁..r_{M−1} ← PHÂN-HOẠCH(r; h_j)
      với i ← 1..M−1: KẾT-NỐI-BĂM-ĐỆ-QUY(rᵢ, sᵢ, j+1)   ▷ gọi lại
    ```
  - *Độ phức tạp:*
    - mỗi tầng đọc và ghi 2 300 khối, tức 4 600 lần truyền và 4 600 lần định vị;
    - sau q tầng, mỗi phần còn 800/(M − 1)^q khối; cần ≤ M, nên q = ⌈log_{M−1}(800/M)⌉;
    - tầng cuối dựng và dò thêm 2 300 lần truyền;
    - mô hình như s05-14: bỏ khối lẻ, bỏ định vị của lượt dựng–dò.
  - *Nối với bảng s07-09:* "q = 1 ⇔ M(M − 1) ≥ 800 ⇔ M ≥ 29. Hàng trên của bảng là q = 1 cộng 4n_h khối lẻ." Hai hàng thành một công thức.
  - *Hình:* hai dải "kích thước phần của r₁", cùng tỉ lệ, đặt chồng nhau.
    - M = 28: 800 →(÷27)→ 29,6 (ô đỏ, lớn hơn 28) →(÷27)→ 1,1 (vừa); nhãn "q = 2: 11 500 lần truyền".
    - M = 29: 800 →(÷28)→ 28,6 (vừa); nhãn "q = 1: ≤ 7 012".
    - Chú thích: "thiếu 1 khối bộ nhớ: thêm một tầng, +4 600 lần truyền".
  - Chuyển dòng q và ví dụ M = 10 từ s07-09 sang trang này.

### Ưu tiên 4: câu hỏi trung tâm, mô hình, ý tưởng

- **lec13-s07-00:** thay dòng từ khóa bằng câu hỏi: "Chọn b_b, chọn cách kết nối: đếm số lần truyền có đủ không? Đĩa từ: định vị đắt gấp 40–50 lần truyền · flash: chỉ gấp 2."
- **lec13-s07-01:** trang còn gần nửa chỗ trống.
  - Thêm dòng nhắc: "Nhắc lại (s02-10, s03-03): T = b·t_T + S·t_S; K = ⌊M/b_b⌋ − 1; p = ⌈log_K D⌉; b = b_r(2p + 1); S = 2D + ⌈b_r/b_b⌉(2p − 1)."
  - Thêm câu dự đoán (chữ tĩnh, không `fragment`): "b_b = 100 tốn nhiều lần truyền hơn; có chậm hơn không?"
- **lec13-s07-04:** thêm câu "Trên flash, b_b = 100 còn thắng không?"
- **Thêm một dòng "Trực quan." trên mỗi trang lời giải**, theo phong cách các mạch trước:
  - s07-03: "Lô 100: mỗi lần định vị đọc 100 khối, nhưng chỉ còn 99 đường: thêm một lượt";
  - s07-08: "Sắp hai quan hệ, ghi lại, rồi trộn một lượt".

### Ưu tiên 5: các trang lời giải

- **lec13-s07-03:**
  - đổi nhãn (2) thành "10⁵ lô × 3 lần: lượt 1 đọc và ghi, lượt cuối đọc";
  - tô màu T như s07-02: "5·10⁷·0,1 + 302 000·5";
  - thêm một dải lượt mảnh phía trên hình thanh: "1 000 đoạn →(99 đường)→ 11 đoạn →(lượt cuối)→ ra";
  - trong hình, đặt nhãn "định vị 1 510 s" trước "truyền 5 000 s", đúng thứ tự trên thanh.
- **lec13-s07-06:** sau khi gộp (d), thêm dòng "Ví dụ xuyên suốt: M = 30 (đối chiếu ở trang cuối)".
- **lec13-s07-09:**
  - viết hai dòng ký hiệu thành lời: "⌈800/M⌉ + 1 giảm khi M tăng: từ 29 trở lên đều vừa, từ 28 trở xuống đều thiếu";
  - thêm "n_h = ⌈800/M⌉: mỗi phân hoạch r₁ ≤ M khối (s05-13)";
  - trong hình hàng M = 28, tô ô "vào" khác màu ô "ra" (trắng, như hàng M = 29), để thấy ô vào nằm ngoài khung.
- **lec13-s07-11:**
  - ghi "≤ 43 700 (M = 3, q = 9, bỏ khối lẻ)";
  - trên trục, đặt nhãn hai đoạn đầu là "băm đệ quy" và "băm một lượt", để nối với trang phân hoạch đệ quy.
  - Không bắt buộc: thay trục bằng đồ thị hai đường số lần truyền theo M (trục tung log). Đường theo khối giảm dần; đường băm có bậc nhảy 11 500 → 7 012 tại 28/29; hai đường cắt nhau tại 202.
- **lec13-s07-12:** đạt. Không bắt buộc: vẽ thêm vạch ngang "sàn băm 19 090 ms" trên một đồ thị nhỏ theo khối 158ℓ₁ + 80, với M = 3…12.

---

## Ngân sách trang

| Thay đổi | Số trang |
|---|---|
| Gộp đề câu (d) của lec13-s07-10 vào lec13-s07-06, bỏ s07-10 | −1 |
| Trang mới "Khi M ≤ 28: phân hoạch đệ quy" sau lec13-s07-09 | +1 |
| Thước tỉ lệ và cột flash ở s07-13 (lấy chỗ của dòng T_h), tính chất e₁, e₂ ở s07-07, dòng nhắc, câu dự đoán, dòng "Trực quan.", các chú thích | 0, làm trong trang hiện có |
| **Tổng** | **0: mạch giữ 14 trang, bài giữ đúng 72 trang** |

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |
