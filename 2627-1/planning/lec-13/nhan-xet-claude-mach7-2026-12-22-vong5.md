# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `911985b`; 14 trang (lec13-s07-00, lec13-s07-01, lec13-s07-02, lec13-s07-03, lec13-s07-04, lec13-s07-05, lec13-s07-06, lec13-s07-07, lec13-s07-08, lec13-s07-09, lec13-s07-10, lec13-s07-11, lec13-s07-12, lec13-s07-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-22-vong4.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Tôi đã đọc lần lượt 14 ảnh, dùng `mach.md` để đọc chính xác công thức, và dùng `cac-mach-khac.md` để biết sinh viên đã học những gì. Tôi tính lại mọi con số trên trang và tất cả đều đúng:
- **Bài 13.7 (đĩa từ):** 53 010 s, 94 %, 6 510 s, 8,1 lần.
- **Bài 13.8 (flash):** 500,04 s, 506,04 s, 1,2 %.
- **Câu (a):** 201 800 và 201 500. **Câu (b):** 14 500 lần truyền và 10 054 lần định vị.
- **Bảng ở s07-11:** 47 300, 43 700, 8 300, 7 012, 6 800, 6 900.
- **Bảng M = 3…8 ở s07-12:** mọi dòng khớp công thức 158ℓ₁ + 80 cho theo khối và 18 860q + 230 cho băm. Hai mốc 18 250 ms và 19 090 ms cũng đúng.
- **Bốn dòng M = 30 ở s07-13** đều đúng.

**So với bản trước, chỉ một trang thay đổi: lec13-s07-07.** Trang này bỏ câu "phần làm tròn quyết định" và thay bằng hai dòng: dòng xấp xỉ "1 500ℓ₁ + 800 ≈ 800ℓ₂ + 1 500 ≈ 1 200 000/(M − 2)" và dòng "Hệ quả 13.23: r₁ ngoài không tốn hơn khi M − 2 chia hết 800". Mười ba trang còn lại giống bản trước. Vì vậy năm chỗ nặng mà nhận xét trước nêu vẫn còn nguyên, trong đó trang phân hoạch đệ quy đã qua bốn vòng mà chưa sửa.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Phần này đem các công thức chi phí đã học áp vào số liệu cỡ thật. Bài đầu sắp một quan hệ 40 GB, làm trên đĩa từ rồi làm lại trên flash. Bài sau so ba cách kết nối r₁ ⋈ r₂ theo M, so lần lượt theo số lần truyền và theo thời gian. Mạch đi qua các kết quả sau:
- trên đĩa từ, lô 100 nhanh gấp 8,1 lần lô 1;
- trên flash, kết quả đảo lại, lô 1 nhanh hơn;
- theo số lần truyền, băm ít hơn khi M ≤ 201;
- theo thời gian, theo khối nhanh hơn ở mọi M;
- dòng cuối của s07-13 chốt lại: "trên đĩa từ, đếm lần truyền chọn sai".

Từ dòng từ khóa "lần truyền hay thời gian" ở s07-00, tôi **đoán được** câu hỏi trung tâm. Nhưng trang không viết nó thành câu hỏi. Các điều sau **không rút ra được từ trang chiếu lec13-s07-00**:
- vì sao bài sắp xếp đi trước bài kết nối, và hai bài nối với nhau thế nào;
- vì sao phải so trên cả flash. Lời hứa "flash: định vị rẻ" chỉ được trả lời cho bài sắp, còn bài kết nối thì không (lec13-s07-13).

### 2. Từng phương pháp

**(A) Sắp xếp–trộn, b_b = 1, đĩa từ (lec13-s07-02).**
- *Ý tưởng:* bộ nhớ chứa 10⁴ khối, đủ trộn 1 000 đoạn trong một lượt.
- *Các bước:*
  - đổi 40 GB và 40 MB ra số khối, đổi tốc độ ra thời gian truyền một khối;
  - tạo đoạn: đọc, sắp, ghi; mỗi đoạn hai lần định vị;
  - lượt cuối chỉ đọc; vì đọc xen kẽ giữa các đoạn nên mỗi khối một lần định vị;
  - nhân số lần truyền với 0,1 (màu cam), số lần định vị với 5 (màu lam).
- *Vì sao giải được:* K = 9 999 ≥ 1 000 đoạn, nên p = 1.
- *Kết quả:* định vị chiếm 94 % thời gian.
- Kể lại được. Riêng ý "lượt cuối mỗi khối một lần định vị" thì tôi phải nhớ từ s02-10.

**(B) Lô b_b = 100 (lec13-s07-03).**
- *Ý tưởng:* mỗi lần định vị đọc cả 100 khối. Đổi lại chỉ còn 99 đường trộn, nên phải thêm một lượt.
- *Hình:* bớt 48 500 s định vị, thêm 2 000 s truyền.
- *Khác (A):* đổi số đường trộn lấy ít lần định vị hơn.
- **Không rút ra được từ trang chiếu lec13-s07-03:**
  - vì sao mỗi lô bị định vị 2p − 1 = 3 lần. Nhãn "mỗi lô: 2p − 1 lần" chép lại s03-03 mà không giải thích "lượt 1 đọc và ghi, lượt cuối chỉ đọc";
  - lượt giữa biến 1 000 đoạn thành bao nhiêu đoạn (11).
- Trang không có dòng ý tưởng nói "đây là cải tiến của (A)".

**(C) Flash (lec13-s07-05).**
- *Ý tưởng:* định vị chỉ đắt gấp đôi truyền. Thêm một lượt để bớt định vị không còn lợi: +200 s, chỉ bớt được −194 s.
- Kể lại được. Nhưng **không rút ra được từ trang chiếu lec13-s07-05** vì sao tỉ số 2 vừa đủ để lô thua: trang không nêu mốc hòa vốn.

**(D) Kết nối theo khối, r₁ hay r₂ ngoài (lec13-s07-07).**
- *Ý tưởng:* nạp M − 2 khối của quan hệ ngoài thành một nhóm; mỗi nhóm quét trọn quan hệ trong một lần.
- *Ví dụ M = 8:* r₁ có 134 nhóm, nhóm cuối chỉ 2 khối mà vẫn quét trọn r₂. Kết quả r₂ ngoài ít hơn 300 lần truyền.
- *Mới:* hai cách có phần chính bằng nhau, 1 200 000/(M − 2). Khi M − 2 chia hết 800 thì r₁ ngoài không tốn hơn.
- **Không rút ra được từ trang chiếu lec13-s07-07:**
  - "Hệ quả 13.23" ở đâu. Trang s04-10 chỉ ghi "Hệ quả." mà không có số;
  - "không tốn hơn" là về truyền, định vị hay cả hai;
  - điều kiện chia hết là "khi và chỉ khi" hay chỉ là "nếu". Ở M = 30, M − 2 = 28 không chia hết 800 mà r₁ vẫn ít truyền hơn (s07-13). Trang không nói M = 8 rơi ngoài hệ quả;
  - vì sao s07-10 chọn "r₁ ngoài" khi s07-07 vừa kết luận r₂ ít hơn. Cột định vị (268 so với 500) có trong bảng nhưng không được dùng.

**(E) Kết nối trộn, chưa sắp (lec13-s07-08).**
- *Ý tưởng:* sắp ngoài hai quan hệ theo C, ghi ra đĩa, rồi đi song song một lượt.
- *Khác (D):* không quét lại quan hệ trong, nhưng phải trả chi phí sắp.
- Kể lại được nhờ câu "Sắp bỏ lần ghi cuối; trộn đọc lại r₁, r₂ đã ghi".

**(F) Kết nối băm, r₁ dựng (lec13-s07-09).**
- *Ý tưởng:* mỗi phân hoạch của r₁ phải vừa bộ nhớ, và cần thêm một khối vào. Hình 28/29 ô cho thấy M = 28 thiếu 2 ô.
- **Không rút ra được từ trang chiếu lec13-s07-09:**
  - phân hoạch đệ quy làm gì, gọi lại ra sao;
  - vì sao q = ⌈log_{M−1}(800/M)⌉;
  - vì sao chi phí là 4 600q + 2 300 và 4 600q;
  - vì sao hàng M ≥ 29 có số hạng 4⌈800/M⌉ còn hàng M ≤ 28 thì không;
  - hai hàng thực ra là một công thức (q = 1 ⇔ M ≥ 29).
- Mạch 5 chỉ cho một dòng định nghĩa phân hoạch đệ quy và một ví dụ số (s05-14).

**(G) So theo số lần truyền (lec13-s07-11).**
- *Ý tưởng:* chia M thành ba miền; trên mỗi miền so chặn dưới của bên này với chặn trên của bên kia.
- Kể lại được. Riêng 43 700 tính với M = 3, q = 9, bỏ khối lẻ: phải tự suy.

**(H) So theo thời gian (lec13-s07-12).**
- *Ý tưởng:* băm có ít nhất 4 600 lần định vị, nên tốn ≥ 19 090 ms ở mọi M. Theo khối, từ M ≥ 9 chỉ còn ≤ 18 250 ms. Với M ≤ 8 thì so từng dòng.
- Kể lại được. Công thức của cột "Băm (ms)" không có trên trang, phải tự dựng lại.

**(I) Kiểm tra M = 30 (lec13-s07-13).**
- Theo số lần truyền: băm ít nhất, rồi trộn, rồi theo khối. Theo thời gian: theo khối nhanh nhất.
- **Không rút ra được từ trang chiếu lec13-s07-13:**
  - câu "Trên đĩa từ, đếm lần truyền chọn sai" đúng ở miền M nào. Ghép s07-11 với s07-12 thì đúng với mọi M ≤ 201 và sai với M ≥ 202, nhưng không trang nào nói ra;
  - trên flash thì bài kết nối ra sao.

### 3. Các công thức chính

| Công thức (trang) | Mỗi thành phần đo gì, làm gì | Rút ra từ trang? |
|---|---|---|
| b_r, M, D, t_T, t_S (s07-02) | đổi đơn vị ra số khối, số đoạn, ms cho mỗi khối | Có |
| b = 2b_r + b_r; S = 2D + b_r (s07-02) | (1) tạo đoạn: đọc và ghi, mỗi đoạn 2 lần định vị · (2) lượt cuối: mỗi khối 1 lần định vị | Có, nhờ nhớ s02-10 |
| T = b·0,1 + S·5 (s07-02) | lần truyền × t_T + lần định vị × t_S | Có |
| K = ⌊10⁴/100⌋ − 1; p = 2 vì 1 000 ≤ 99² (s07-03) | số đường khi nạp theo lô; hai lượt đủ cho 99² đoạn | Có |
| S = 2D + ⌈b_r/b_b⌉(2p − 1) (s07-03) | 10⁵ lô, mỗi lô bị định vị 2p − 1 lần | Một phần: vì sao 2p − 1 **không rút ra được (lec13-s07-03)** |
| t_S/t_T = 2 so với 50 (s07-05) | định vị đắt gấp bao nhiêu lần truyền | Có, nhưng thiếu mốc hòa vốn để biết 2 là "nhỏ" |
| ℓ = ⌈b/(M − 2)⌉; 1 500ℓ₁ + 800; 2ℓ₁ (s07-07) | số nhóm; mỗi nhóm quét trọn r₂, cộng một lần đọc r₁; mỗi nhóm 2 lần định vị | Có |
| ≈ 1 200 000/(M − 2) (s07-07) | phần chính bằng nhau, nên chênh lệch nằm ở phần làm tròn | Có |
| Hệ quả 13.23 (s07-07) | điều kiện đủ để r₁ ngoài không thua | Một phần: số hiệu, đại lượng so sánh và chiều của điều kiện **không rút ra được (lec13-s07-07)** |
| p₁, p₂; bảng 5 phần (s07-08) | số lượt sắp; sắp, ghi lại, trộn | Có |
| n_h = ⌈800/M⌉; n_h + 1 ≤ M (s07-09) | số phân hoạch; n_h khối ra cộng 1 khối vào phải vừa bộ nhớ | Có nhờ hình. Vì sao n_h = ⌈800/M⌉ phải nhớ s05-13 |
| q; 4 600q + 2 300; 4 600q (s07-09) | số tầng chia; mỗi tầng đọc và ghi 2 300 khối; tầng cuối dựng và dò | **Không rút ra được (lec13-s07-09)** |
| 158ℓ₁ + 80; ≥ 19 090 (s07-12) | thời gian theo khối; mức sàn của băm | Có |
| Băm (ms) theo q (s07-12) | 0,1(4 600q + 2 300) + 4·4 600q | **Không có trên trang (lec13-s07-12)** |
| T_h ≥ 19 090 > 4 662 (s07-13) | sàn của băm so với theo khối | Có, nhưng lặp lại s07-12 |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất lần trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Ưu tiên 1: quy tắc Δb/ΔS < t_S/t_T, cột flash, thước tỉ lệ, câu kết luận có phạm vi; bỏ dòng T_h | s07-13 | **Chưa làm** | Dòng T_h vẫn lặp lại s07-12. Lời hứa "flash" của s07-00 chưa được trả lời cho 13.9 |
| Ưu tiên 2: câu (a) trả lời theo M, giải mâu thuẫn r₁/r₂ | s07-07 | **Làm một phần** | Xem phân tích ngay dưới bảng |
| Ưu tiên 3: phân hoạch đệ quy đi vòng rút gọn; gộp s07-10 vào s07-06 | s07-09, s07-10 | **Chưa làm** (vòng thứ tư) | Vẫn là chỗ lệch trình tự nặng nhất |
| Ưu tiên 4: câu hỏi trung tâm, dòng nhắc mô hình, câu dự đoán, dòng "Trực quan." | s07-00, 01, 04, các trang lời giải | **Chưa làm** | Đều là sửa chữ, không tốn trang |
| Ưu tiên 5: s07-03 (nhãn 3 lần, màu T, dải lượt, thứ tự nhãn) | s07-03 | **Chưa làm** | Nhãn trong hình vẫn ghi "truyền 5 000 s" trước "định vị 1 510 s", ngược thứ tự trên thanh |
| Ưu tiên 5: ví dụ xuyên suốt M = 30 | s07-06 | **Chưa làm** | |
| Ưu tiên 5: viết thành lời hai dòng ký hiệu, nhắc n_h, tô ô vào khác màu | s07-09 | **Chưa làm** | |
| Ưu tiên 5: ghi "M = 3, q = 9, bỏ khối lẻ", nhãn "băm đệ quy" và "băm một lượt" trên trục | s07-11 | **Chưa làm** | |

**Phân tích phần đã làm ở lec13-s07-07.**

*Điểm tốt:*
- Dòng "≈ 1 200 000/(M − 2)" cho thấy ngay vì sao hai cách gần bằng nhau. Tốt hơn câu "phần làm tròn quyết định" ở bản trước.
- Dẫn về hệ quả đã chứng minh ở s04-10 là đúng hướng: dùng một tính chất có chứng minh để trả lời bài tập, thay vì kết luận theo con số.

*Còn thiếu:*
1. **Số hiệu "13.23" không có trên mặt trang s04-10**, nơi chỉ ghi "Hệ quả.". Sinh viên không tra lại được. Nên ghi "Hệ quả (s04-10, chọn quan hệ ngoài)".
2. **Đây chỉ là điều kiện đủ**, nhưng câu "r₁ ngoài không tốn hơn khi…" dễ bị đọc thành "khi và chỉ khi". Trang không nối hệ quả với hai ví dụ:
   - M = 8: 6 không chia hết 800, nên hệ quả không áp dụng, và quả thật r₂ ít hơn;
   - M = 30: 28 không chia hết 800, vậy mà r₁ vẫn ít hơn (s07-13).
3. **Không nói "không tốn hơn" về đại lượng nào.** Ở s04-10, hệ quả đúng cho cả truyền lẫn định vị.
4. **Vẫn chưa giải thích vì sao (d) chọn r₁ ngoài.** Ở M = 8, r₁ ngoài tốn 268 lần định vị, r₂ ngoài tốn 500. Trên đĩa từ, r₁ chạy 21 252 ms, r₂ chạy 22 150 ms. Hai con số này không có trên trang nào.
5. **Bố cục:** dòng hệ quả nằm sát chân trang. Trang có tới bảy khối nội dung, khá chật.

---

## Đối chiếu trình tự NT-DSFA-14 / NT-DSFA-15

Mạch 7 là khâu "bài tập cuối" của cả bài. Với mỗi bài tập, tôi áp trình tự rút gọn: đề → tính chất và mô hình dùng → ý tưởng → các bước (ví dụ chạy) → đánh giá. Thêm vào đó là quy tắc vòng rút gọn cho thuật toán phụ. Các chỗ lệch:

1. **Bước "bài toán" của cả mạch thiếu câu hỏi trung tâm (lec13-s07-00).** Trang chỉ có dòng từ khóa. Câu hỏi chỉ thành câu ở dòng cuối của s07-13.
2. **Thiếu bước "tính chất, mô hình" trước lời giải.**
   - s07-02 và s07-03 dùng K, p, b, S của s02-10 và s03-03 mà không nhắc.
   - s07-09 dùng n_h ≥ ⌈b_s/M⌉ của s05-13 mà không nhắc.
   - s07-07 dẫn hệ quả nhưng ghi số hiệu không tra được.
3. **Thiếu bước "ý tưởng".** Không trang lời giải nào có dòng "Trực quan.", trong khi các mạch trước đều có (s02-10, s04-08, s05-13).
   - s07-03 thực chất là bước *cải tiến* của s07-02 (dùng lô để bớt định vị), nhưng không có dòng "lặp lại từ ý tưởng".
4. **Thuật toán phụ chưa đi vòng rút gọn (lec13-s07-09).** Phân hoạch đệ quy cho hàng 4 600q + 2 300; hàng này dùng thẳng ở s07-11 và s07-12. Cả ba thành phần đều thiếu: ý tưởng, mã giả có tên hàm và lời gọi lại, độ phức tạp.
5. **Ví dụ đổi liên tục trong bài 13.9.** Câu (a) dùng M = 8, câu (b) dùng M = 30, câu (c) dùng M = 28/29 và M = 10. Đến s07-13, ví dụ chung M = 30 mới xuất hiện, và kết luận "r₂ ít hơn" ở (a) bị đảo ngầm.
6. **Đánh giá chưa chặt ở bốn chỗ:**
   - câu (a) mới có điều kiện đủ, chưa trả lời theo M (s07-07);
   - hàng M ≥ 29 tính khối lẻ, hàng M ≤ 28 bỏ khối lẻ, mà trang không ghi (s07-09, s07-11);
   - kết luận ở s07-05 thiếu mốc hòa vốn;
   - câu kết ở s07-13 không nói phạm vi M.
7. **Đề tách trang không đều.** Đề 13.7 và 13.8 gói đủ câu hỏi con trên một trang. Riêng câu (d) của 13.9 tách ra s07-10, một trang gần trống, trong khi bài đang đúng trần 72 trang.
8. **Những điểm đúng quy định:**
   - không nhắc lại ứng dụng (đã có ở s01-11);
   - không có `fragment`, vì mạch không có listing;
   - không có bước cải tiến riêng, chấp nhận được với mạch bài tập.

---

## Vấn đề và đề xuất theo trang (theo thứ tự ưu tiên)

> Mỗi vòng, tác giả chỉ sửa một hai chỗ. Nếu vòng này chỉ làm được ba việc, nên làm **ưu tiên 1, 2, 3**: mỗi việc làm cho một mục "không rút ra được" ở trên kể lại được.

### Ưu tiên 1: phân hoạch đệ quy đi vòng rút gọn (thay lec13-s07-10, không vượt trần)

- **Gộp đề:** đưa đề câu (d) lên lec13-s07-06 thành gạch đầu dòng thứ tư. Trang này còn khoảng 150 px trống. Câu đề xuất: "(d) so (a) r₁ ngoài với (c): theo số lần truyền, M = 3…799; theo thời gian, t_S = 4 ms, t_T = 0,1 ms".
- **Trang được giải phóng** đặt ngay sau lec13-s07-09, tựa đề "Khi M ≤ 28: phân hoạch đệ quy".
  - *Ý tưởng (một dòng):* "Phân hoạch của r₁ còn lớn hơn M thì chia tiếp bằng hàm băm mới, mỗi tầng chia thành M − 1 phần, tới khi vừa M khối."
  - *Mã giả,* dùng lại tên hàm của s05-11:
    ```
    KẾT-NỐI-BĂM-ĐỆ-QUY(r, s, j)          ▷ s dựng; tầng j dùng hàm băm h_j
      nếu b_s ≤ M: W ← DỰNG(s); DÒ(r, W); trả
      s₁..s_{M−1} ← PHÂN-HOẠCH(s; h_j)
      r₁..r_{M−1} ← PHÂN-HOẠCH(r; h_j)
      với i ← 1..M−1: KẾT-NỐI-BĂM-ĐỆ-QUY(rᵢ, sᵢ, j+1)   ▷ gọi lại
    ```
  - *Ví dụ chạy ngay dưới mã giả,* dùng lại M = 10 đang có ở s07-09: "800 →(÷9)→ 88,9 > 10 →(÷9)→ 9,9 ≤ 10: q = 2 tầng". Không cần `fragment`, vì đây là một dòng tĩnh.
  - *Độ phức tạp, viết bằng lời:*
    - mỗi tầng đọc và ghi cả 2 300 khối: 4 600 lần truyền và 4 600 lần định vị;
    - sau q tầng mỗi phần còn 800/(M − 1)^q khối; cần ≤ M, nên q = ⌈log_{M−1}(800/M)⌉;
    - tầng cuối dựng và dò thêm 2 300 lần truyền;
    - tóm lại mỗi khối được đọc, ghi q lần rồi đọc lại một lần;
    - mô hình như s05-14: bỏ khối lẻ, bỏ định vị của lượt dựng và dò.
  - *Nối với bảng ở s07-09:* "q = 1 ⇔ M(M − 1) ≥ 800 ⇔ M ≥ 29; khi đó 4 600·1 + 2 300 = 6 900, đúng hàng trên trừ 4n_h khối lẻ."
  - *Hình:* hai dải "cỡ phần của r₁", cùng tỉ lệ, chồng nhau.
    - M = 28: 800 →(÷27)→ 29,6 (ô đỏ, lớn hơn 28) →(÷27)→ 1,1 (vừa). Nhãn "q = 2: 11 500 lần truyền".
    - M = 29: 800 →(÷28)→ 28,6 (vừa). Nhãn "q = 1: ≤ 7 012".
    - Chú thích: "thiếu 1 khối bộ nhớ: thêm một tầng, +4 600 lần truyền".
  - Chuyển dòng q và ví dụ M = 10 từ s07-09 sang trang này. Chỗ trống ở s07-09 dùng cho ưu tiên 4.

### Ưu tiên 2: khép mạch bằng một quy tắc hòa vốn (lec13-s07-05 và lec13-s07-13)

Mạch có ba phép so cùng một dạng: phương án B tốn thêm Δb lần truyền nhưng bớt ΔS lần định vị. Từ T = b·t_T + S·t_S suy ra ngay: **B nhanh hơn khi và chỉ khi Δb/ΔS < t_S/t_T.** Đây là "tính chất có chứng minh một dòng" mà mạch đang thiếu.

| Phép so (phương án ít định vị) | Δb | ΔS | Δb/ΔS | Đĩa từ (40–50) | Flash (2) |
|---|---|---|---|---|---|
| M = 8: r₁ ngoài so với r₂ ngoài | 300 | 232 | 1,29 | r₁ thắng | r₁ thắng |
| 13.7: b_b = 100 so với b_b = 1 | 2·10⁷ | 9,7·10⁶ | 2,06 | lô 100 thắng | b_b = 1 thắng sát nút |
| M = 30: theo khối so với băm | 37 292 | 4 650 | 8,02 | theo khối thắng | băm thắng |

- **lec13-s07-05:** thay dòng "Lời giải" bằng: "Lô 100 thêm Δb = 2·10⁷ lần truyền, bớt ΔS = 9,7·10⁶ lần định vị: Δb/ΔS ≈ 2,06. Lô thắng khi Δb/ΔS < t_S/t_T: đĩa từ 50, thắng 8,1 lần; flash 2, thua 1,2 %." Quy tắc xuất hiện ngay lần đầu cần đến.
- **lec13-s07-13:**
  - bỏ dòng "T_h ≥ 19 090 > 4 662" và nhãn T_h, vì chúng lặp lại s07-12;
  - đổi đầu cột "ms" thành "đĩa từ (ms)";
  - thêm cột "flash (ms)": (a) r₁ 444,16 · (a) r₂ 449,16 · (b) 346,08 · (c) ≤ 164,24.
- **Hình "thước tỉ lệ"** đặt vào chỗ dòng T_h:
  - trục ngang log từ 1 tới 100, nhãn "Δb/ΔS: số lần truyền phải trả thêm cho mỗi lần định vị bớt được";
  - hai vạch đứng có nhãn "flash: t_S/t_T = 2" và "đĩa từ: 40–50", tô nhạt dải 40–50;
  - ba chấm có nhãn: "M = 8: r₁ ngoài" ở 1,29; "13.7: lô 100" ở 2,06; "M = 30: theo khối" ở 8,02;
  - chú thích: "chấm nằm trái vạch của thiết bị: phương án ít định vị thắng trên thiết bị đó".

  Nhìn hình, sinh viên thấy ngay ba điều. Chấm 13.7 nằm sát vạch flash, nên chỉ chênh 1,2 %. Chấm M = 30 nằm giữa hai vạch, nên đổi thiết bị là đổi phương án thắng. Chấm M = 8 nằm trái cả hai vạch, nên r₁ thắng trên mọi thiết bị.
- **Câu kết có phạm vi:** "Đĩa từ: đếm lần truyền chọn băm khi M ≤ 201, nhưng theo khối nhanh hơn ở mọi M, nên đếm lần truyền chọn sai trên cả miền 3…201. Flash: ở M = 30 băm nhanh nhất, nên đếm lần truyền chọn đúng."

### Ưu tiên 3: hoàn tất câu (a) theo M (lec13-s07-07)

- **Sửa dòng hệ quả:** "Hệ quả (s04-10): M − 2 chia hết 800 thì r₁ ngoài không tốn hơn, cả truyền lẫn định vị. M = 8: 6 không chia hết 800, hệ quả không áp dụng."
- **Thêm một câu cho trường hợp còn lại:** "Không chia hết: nhóm cuối của r₁ trống phần e₁ mà vẫn quét trọn r₂. r₂ ngoài chỉ ít truyền hơn khi nhóm cuối của r₁ trống quá khoảng một nửa (e₁ > 7/15)."
  - M = 8 trống 4/6, nên r₂ ít hơn 300 lần truyền;
  - M = 30 trống 3/7, nên r₁ ít hơn 400 lần truyền, khớp với s07-13.
  - Kiểm chứng: chênh lệch số lần truyền giữa r₁ ngoài và r₂ ngoài bằng 1 500e₁ − 800e₂ − 700, với e₁, e₂ là phần trống của nhóm cuối.
- **Nhãn khung phóng to:** "4 khối trống × quét r₂ (1 500): ≈ 1 000 lần truyền thừa". Như vậy hình và con số +300 = 1 000 − 700 nối thẳng vào nhau.
- **Giải thích lựa chọn ở (d):** thay dòng "Lời giải" bằng hai cột M = 8 trong bảng:
  - r₁: 201 800 lần truyền, 268 lần định vị, 21 252 ms;
  - r₂: 201 500 lần truyền, 500 lần định vị, 22 150 ms;
  - câu chốt: "r₁ thua 300 lần truyền nhưng bớt 232 lần định vị (Δb/ΔS = 1,29 < 40), nên nhanh hơn; vì vậy (d) dùng r₁ ngoài."

  Thông điệp của cả mạch nhờ đó xuất hiện ngay từ câu (a). Để lấy chỗ, rút dòng b₁, b₂ lên thành một dòng nhỏ dưới tựa đề.

### Ưu tiên 4: câu hỏi trung tâm, mô hình, ý tưởng (chỉ sửa chữ, không tốn trang)

- **lec13-s07-00:** thay dòng từ khóa bằng câu hỏi: "Chọn b_b, chọn cách kết nối: đếm số lần truyền có đủ không? Đĩa từ: định vị đắt gấp 40–50 lần truyền · flash: chỉ gấp 2."
- **lec13-s07-01** (trang còn gần nửa trống):
  - dòng nhắc: "Nhắc lại (s02-10, s03-03): T = b·t_T + S·t_S; K = ⌊M/b_b⌋ − 1; p = ⌈log_K D⌉; b = b_r(2p + 1); S = 2D + ⌈b_r/b_b⌉(2p − 1)";
  - câu dự đoán: "b_b = 100 tốn nhiều lần truyền hơn; có chậm hơn không?"
- **lec13-s07-04:** thêm câu dự đoán "Trên flash, b_b = 100 còn thắng không?"
- **Dòng "Trực quan." trên các trang lời giải:**
  - s07-03: "Lô 100: mỗi lần định vị đọc 100 khối, nhưng chỉ còn 99 đường, nên thêm một lượt";
  - s07-08: "Sắp hai quan hệ, ghi lại, rồi trộn một lượt";
  - s07-09: "Mỗi phân hoạch của r₁ phải vừa M khối, cộng một khối vào".
- **lec13-s07-06:** thêm "Ví dụ xuyên suốt: M = 30 (đối chiếu ở trang cuối)".

### Ưu tiên 5: chỉnh từng trang lời giải

- **lec13-s07-03:**
  - nhãn (2): "10⁵ lô × 3 lần: lượt 1 đọc và ghi, lượt cuối đọc";
  - tô màu T như ở s07-02: 5·10⁷·**0,1** (cam) + 302 000·**5** (lam);
  - thêm dải lượt mảnh phía trên hình thanh: "1 000 đoạn →(99 đường)→ 11 đoạn →(lượt cuối)→ ra";
  - trong hình, đặt nhãn "định vị 1 510 s" trước "truyền 5 000 s", đúng thứ tự trên thanh.
- **lec13-s07-09:**
  - viết hai dòng ký hiệu thành lời: "⌈800/M⌉ + 1 giảm khi M tăng: từ 29 trở lên đều vừa, từ 28 trở xuống đều thiếu";
  - thêm "n_h = ⌈800/M⌉: mỗi phân hoạch của r₁ ≤ M khối (s05-13)";
  - trong hàng M = 28, tô ô "vào" khác màu ô "ra".
- **lec13-s07-11:**
  - ghi "≤ 43 700 (M = 3, q = 9, bỏ khối lẻ)";
  - trên trục, đặt nhãn hai đoạn đầu là "băm đệ quy" và "băm một lượt".
  - Không bắt buộc: thay trục bằng đồ thị hai đường số lần truyền theo M (trục tung log). Đường băm có bậc nhảy 11 500 → 7 012 tại 28/29; hai đường cắt nhau tại 202.
- **lec13-s07-12:**
  - đầu cột ghi "Băm (ms) = 18 860q + 230";
  - dòng kết ghi "M ≥ 9: ℓ₁ ≤ 115, ≤ 18 250 ms".

---

## Ngân sách trang

| Thay đổi | Số trang |
|---|---|
| Gộp đề câu (d) của lec13-s07-10 vào lec13-s07-06, bỏ s07-10 | −1 |
| Trang mới "Khi M ≤ 28: phân hoạch đệ quy" sau lec13-s07-09 | +1 |
| Quy tắc hòa vốn ở s07-05; cột flash và thước tỉ lệ ở s07-13 (lấy chỗ dòng T_h); cột M = 8 ở s07-07; dòng nhắc, câu dự đoán, dòng "Trực quan.", các nhãn | 0, làm trong trang hiện có |
| **Tổng** | **0: mạch giữ 14 trang, bài giữ đúng 72 trang** |

---

## Chấm điểm

Lý do không tăng điểm cho hai tiêu chí đầu: mục Kể lại như sinh viên còn nhiều chỗ "không rút ra được", gồm s07-00, s07-03, s07-07, s07-09 và s07-13. Vì vậy hai tiêu chí "Ý đồ" và "Hiểu trực quan" chưa thể từ 9 trở lên. Liên kết ví dụ–toán cũng chưa thể từ 9 trở lên, vì ý 3 vẫn hổng ở s07-03 và s07-09. Bản này chỉ nhích ở tiêu chí "Từ lý thuyết đến thuật toán", nhờ dẫn hệ quả đã chứng minh vào câu (a).

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
