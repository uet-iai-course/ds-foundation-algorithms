# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `683b6b9` cộng thay đổi chưa commit; 14 trang (lec13-s07-00, lec13-s07-01, lec13-s07-02, lec13-s07-03, lec13-s07-04, lec13-s07-05, lec13-s07-06, lec13-s07-07, lec13-s07-08, lec13-s07-09, lec13-s07-10, lec13-s07-11, lec13-s07-12, lec13-s07-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Tôi đã đọc 14 ảnh theo thứ tự, đối chiếu công thức với `mach.md`, kiểm những gì sinh viên đã học qua `cac-mach-khac.md`, và so với `nhan-xet-truoc.md`. Tôi tính lại mọi con số trên trang và tất cả đều đúng:

- 53 010 s, 6 510 s, −48 500 s, +2 000 s;
- 500,04 s, 506,04 s, −194 s, +200 s;
- 201 800 và 201 500;
- 14 500 lần truyền và 10 054 lần định vị (từ ô Tổng vừa thêm);
- 47 300, 43 700, 8 300, 7 012, 6 800, 6 900;
- bảng M = 3…8, mốc 18 250 ms, hàng M = 30.

Bản sửa đã làm tốt các chỗ thiếu số liệu và các chỗ viết sai chặn. Bốn chỗ nặng nhất vẫn còn nguyên:

1. trang mở đầu chưa đặt câu hỏi trung tâm;
2. phân hoạch đệ quy chưa đi vòng rút gọn;
3. câu (a) chưa trả lời "theo M";
4. khẳng định "flash: gần đúng" chưa có số.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Phần này đem các công thức chi phí đã học (sắp xếp–trộn, lô b_b, kết nối theo khối, trộn, băm) áp vào số liệu cỡ thật. Mục đích là cho thấy: chọn tham số hay thuật toán chỉ bằng cách đếm số lần truyền có thể chọn sai, vì tỉ lệ t_S/t_T của thiết bị quyết định kết quả. Mạch đi theo thứ tự: sắp 40 GB trên đĩa từ (lô 100 nhanh gấp 8,1 lần) → cùng phép sắp trên flash (kết quả đảo) → ba cách kết nối r₁ ⋈ r₂ theo M → so theo số lần truyền (băm thắng khi M ≤ 201) → so theo thời gian (theo khối luôn thắng) → bảng kiểm tra M = 30.

**Giới hạn:** dòng mới ở s07-00 ("đĩa từ: định vị đắt · flash: định vị rẻ · lần truyền hay thời gian") gợi được chủ đề, nhưng vẫn chỉ là các cụm từ khóa. Câu hỏi "đếm lần truyền có đủ để chọn không?" chỉ thành câu ở kết luận s07-13. Sinh viên mới bắt đầu **không rút ra được từ trang chiếu lec13-s07-00** rằng hai bài sắp xếp là để chuẩn bị cho kết luận về kết nối.

### 2. Từng phương pháp

**(A) Sắp xếp–trộn, b_b = 1, đĩa từ (s07-02)**
- *Ý tưởng:* bộ nhớ chứa 10⁴ khối, nên tạo 1 000 đoạn rồi trộn cả 1 000 đoạn trong một lượt.
- *Các bước:*
  - đổi đơn vị ra số khối và thời gian một khối;
  - tạo đoạn: đọc liền 10⁴ khối, sắp, ghi ra, mỗi đoạn hai lần định vị;
  - lượt cuối: giữ một khối cho mỗi đoạn và lấy dần bản ghi nhỏ nhất; khối của đoạn nào hết thì nhảy tới đoạn đó đọc khối kế, nên mỗi khối một lần định vị;
  - cuối cùng nhân số lần truyền với 0,1 (màu cam, khớp hàng t_T) và số lần định vị với 5 (màu lam, khớp hàng t_S).
- *Vì sao giải được:* K = 9 999 ≥ 1 000 đoạn.
- *Kết quả:* định vị chiếm 94 %.
- Kể lại được gần đủ. Riêng lý do "lượt cuối tốn mỗi khối một lần định vị" thì trang chỉ có nhãn "(2) lượt cuối"; phải nhớ s02-10.

**(B) Lô b_b = 100 (s07-03)**
- *Ý tưởng:* mỗi lần định vị đọc cả lô 100 khối; đổi lại số đường trộn chỉ còn 99, nên phải thêm một lượt.
- *Sự đánh đổi:* hình hai thanh cho thấy lượt thêm tốn +2 000 s truyền nhưng bớt được 48 500 s định vị, nên nhanh gấp 8,1 lần.
- *Khác (A):* đổi số đường trộn lấy số lần định vị.
- **Không rút ra được từ trang chiếu (s07-03):**
  - vì sao 9 801 là ngưỡng của p = 2 (chính là 99²);
  - lượt trung gian biến 1 000 đoạn thành bao nhiêu đoạn (11);
  - mỗi thừa số trong S = 2D + ⌈b_r/b_b⌉(2p−1) đếm gì. s07-02 có ngoặc chú (1), (2) cho từng thừa số, s07-03 thì không.

**(C) Cùng phép sắp trên flash (s07-05)**
- *Ý tưởng:* định vị chỉ đắt gấp đôi truyền, nên thêm một lượt để bớt định vị không còn lợi.
- *Kết quả:* giữ nguyên số đếm, chỉ đổi t_T, t_S. Lượt thêm tốn +200 s và chỉ bớt 194 s, nên b_b = 1 nhanh hơn 6 s.
- Kể lại được đầy đủ.
- Chỗ dễ đọc nhầm: trên thanh b_b = 100, nhãn "truyền 300 s" chỉ phần bằng với thanh b_b = 1, trong khi tổng truyền là 500 s. Thanh đĩa từ ở s07-03 lại ghi tổng ("truyền 5 000 s"), nên hai hình không cùng quy ước.

**(D) Kết nối theo khối (s07-07)**
- *Ý tưởng:* nạp M − 2 khối của quan hệ ngoài làm một nhóm; mỗi nhóm quét quan hệ trong đúng một lần.
- *Ví dụ M = 8:* nhóm 6 khối. r₁ có 134 nhóm, nhóm cuối chỉ 2 khối (khung phóng to) mà vẫn quét trọn r₂. r₂ có 250 nhóm đều đủ. Vì vậy r₂ làm ngoài ít lần truyền hơn.
- **Không rút ra được từ trang chiếu (s07-07):**
  - câu trả lời "r₁ hay r₂ ngoài *theo M*" mà đề s07-06 hỏi. Trang chỉ xét M = 8; tới s07-13 sinh viên mới thấy ở M = 30 thì r₁ thắng;
  - cột Định vị (2ℓ₁ = 268 so với 2ℓ₂ = 500) không được dùng. Theo thời gian, ở M = 8 r₁ ngoài lại nhanh hơn (21 252 so với 22 150 ms). Đây đúng là bài học của cả mạch nhưng trang bỏ qua;
  - số 800 và 1 500 khối không có phép tính trên trang (20 000/25 và 45 000/30).

**(E) Kết nối trộn, chưa sắp (s07-08)**
- *Ý tưởng:* sắp ngoài r₁ và r₂ theo C, ghi ra, rồi đi một lượt song song trên hai quan hệ đã sắp.
- *Khác (D):* không quét lại quan hệ trong, nhưng phải trả chi phí sắp.
- Ô Tổng định vị nay đã có, nên kiểm lại được 10 054.
- **Không rút ra được từ trang chiếu (s07-08):**
  - vì sao có dòng "ghi r₁ đã sắp": công thức sắp bỏ lần ghi cuối, ở đây phải ghi vì bước trộn đọc lại;
  - vì sao bước trộn tốn 2 300 lần định vị: b_b = 1, đọc xen kẽ hai quan hệ.

**(F) Kết nối băm, r₁ dựng (s07-09)**
- *Ý tưởng:* chia hai quan hệ bằng cùng hàm băm. Mỗi phân hoạch của r₁ phải vừa bộ nhớ, và mỗi phân hoạch cần một khối ra cộng một khối vào.
- *Hình:* M = 28 thì 29 + 1 khối, thiếu 2; M = 29 thì vừa.
- **Không rút ra được từ trang chiếu (s07-09):**
  - vì sao n_h = ⌈800/M⌉ (phải nhớ s05-13);
  - vì sao "khi và chỉ khi" (vế ⌈800/M⌉ + 1 giảm theo M);
  - **phân hoạch đệ quy làm gì, vì sao q = ⌈log_{M−1}(800/M)⌉, vì sao chi phí là 4 600q + 2 300.** Mạch 5 chỉ có một dòng ý tưởng (s05-14), chưa từng có mã giả hay chi phí.

**(G) So theo số lần truyền (s07-11)**
- *Ý tưởng:* chia M thành ba miền; trên mỗi miền so chặn dưới của một bên với chặn trên của bên kia.
- Ô "6 900–7 012" cũ nay đã tách thành "≤ 7 012" (miền giữa) và "≥ 6 900" (miền cuối). Lý do của 6 900 lấy được từ dòng "6 900 = 3·2 300" ở s07-09 cùng s05-13.
- Chỗ còn hở: "≤ 43 700" lấy từ hàng 4 600q + 2 300. Hàng này bỏ số hạng khối lẻ, trong khi hàng M ≥ 29 thì có. Gọi nó là chặn trên là chưa chặt.

**(H) So theo thời gian (s07-12)**
- *Ý tưởng:* băm với b_b = 1 có ít nhất 4 600 lần định vị, tức ≥ 19 090 ms ở mọi M. Theo khối từ M ≥ 9 chỉ còn ≤ 18 250 ms; với M ≤ 8 thì bảng so từng giá trị.
- Kể lại được. Lý do không viết thành lời nhưng đọc được từ thừa số "4·4 600".

**(I) Kiểm tra M = 30 (s07-13)**
- Theo số lần truyền: băm < trộn < theo khối. Theo thời gian trên đĩa từ: theo khối < băm < trộn.
- **Không rút ra được từ trang chiếu (s07-13):** vế "flash (t_S = 2t_T): gần đúng", vì không có con số flash nào cho bài kết nối.

### 3. Các công thức chính

| Công thức (trang) | Từng thành phần đo gì, làm gì | Rút ra từ trang? |
|---|---|---|
| b_r, M, D, t_T, t_S (s07-02) | đổi GB, MB, MB/s ra số khối, số đoạn, ms mỗi khối; t_S do đề cho | Có (hàng t_S mới thêm) |
| b = 2b_r + b_r; S = 2D + b_r (s07-02) | (1) tạo đoạn: đọc và ghi; mỗi đoạn hai lần định vị · (2) lượt cuối chỉ đọc; mỗi khối một lần định vị | Có nhãn; lý do "mỗi khối một lần" phải nhớ s02-10 |
| T = 3·10⁷·0,1 + 10 002 000·5 (s07-02) | truyền × t_T (cam) + định vị × t_S (lam) | **Có**, màu nối với bảng (mới) |
| K = ⌊10⁴/100⌋ − 1; p = 2 vì 99 < 1 000 ≤ 9 801 (s07-03) | số đường khi nạp theo lô; hai lượt đủ cho 99² đoạn | Một phần: "9 801 = 99²" **không rút ra được** (s07-03) |
| b = b_r(2p+1); S = 2D + ⌈b_r/b_b⌉(2p−1) (s07-03) | mỗi lượt đọc và ghi mọi khối; mỗi lô một lần định vị, 2p − 1 lần đi qua dữ liệu | **Không rút ra được** từ s07-03; phải nhớ s02-10, s03-02 |
| t_S/t_T = 2 so với 50 (s07-05) | định vị đắt gấp bao nhiêu lần truyền, quyết định có đáng thêm lượt không | Có |
| ℓ = ⌈800/(M−2)⌉; 1 500ℓ₁ + 800; 2ℓ₁ (s07-07) | số nhóm; mỗi nhóm quét trọn r₂, cộng một lần đọc r₁; mỗi nhóm hai lần định vị | Có; nguồn của 800 và 1 500 thì không |
| p₁, p₂; bảng 5 phần (s07-08) | số lượt sắp; sắp, ghi lại, trộn | Có (Tổng định vị mới thêm); lý do "ghi lại" thì **không** |
| n_h = ⌈800/M⌉; n_h + 1 ≤ M (s07-09) | số phân hoạch để mỗi phần của r₁ ≤ M; khối ra cộng khối vào vừa bộ nhớ | Vế sau có (nhờ hình); vế n_h phải nhớ s05-13 |
| q = ⌈log_{M−1}(800/M)⌉; 4 600q + 2 300; 4 600q (s07-09) | số tầng chia; mỗi tầng đọc và ghi 2 300 khối; tầng cuối dựng và dò | **Không rút ra được** (s07-09) |
| 158ℓ₁ + 80; ≥ 19 090 ms (s07-12) | thời gian theo khối; mức sàn của băm | Có |

---

## Các đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất lần trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Thêm hàng t_S, viết T đầy đủ | s07-02 | **Đã làm, tốt** | Tốt hơn đề xuất: màu cam/lam nối t_T, t_S trong bảng với hệ số trong T |
| Nhãn +2 000 s / −48 500 s | s07-03 | **Đã làm, tốt** | Hai hình đĩa từ (s07-03) và flash (s07-05) nay đọc song song; thêm "chênh 6 s" ở s07-05 |
| Ô Tổng định vị | s07-08 | **Đã làm, tốt** | Kiểm được 10 054 |
| Tách ô 6 900–7 012 | s07-11 | Đã làm một phần | Tách đúng; chưa ghi lý do của hai chặn |
| "= 19 090" thành "≥"; miền 9–28; lý do | s07-12 | Đã làm phần lớn | "≥" đặt đầu vế; miền M ≥ 9 gộp vào kết luận "≤ 18 250 ms", gọn và đủ chặt |
| Câu hỏi trung tâm | s07-00 | Một phần | Thêm nhãn thiết bị; vẫn chưa thành câu hỏi |
| Nhắc mô hình, câu dự đoán | s07-01, s07-04, s07-06, s07-10 | Chưa làm | |
| Sơ đồ lượt | s07-02, s07-03 | Chưa làm | |
| Cột Khối; M = 30 xuyên suốt | s07-06, s07-07 | Chưa làm | |
| Câu trả lời (a) theo M; nối với Hệ quả s04-10 | s07-07 | Chưa làm | |
| Chú thích "ghi lại" | s07-08 | Chưa làm | |
| **Vòng rút gọn phân hoạch đệ quy** | s07-09 | **Chưa làm** | Vẫn là chỗ lệch nặng nhất |
| Cột flash, câu khép mạch | s07-13 | Chưa làm | "gần đúng" vẫn không có số |
| Hiện dần (s07-02, s07-05, s07-13) | — | Rút lại | Quy tắc mới: không `fragment` ngoài ví dụ chạy tay ngay sau listing; mạch này không có listing, nên không có lượt bấm là **đúng** |
| Liên hệ PostgreSQL `random_page_cost` | — | Rút lại | NT-DSFA-15: ứng dụng chỉ nêu ở mạch 1 (s01-11) |
| Trang mới "chọn b_b tối ưu" | — | Rút lại | Trần 72 trang; nếu muốn giữ ý này thì chỉ thêm một dòng câu hỏi ở s07-05 |

---

## Đối chiếu trình tự NT-DSFA-14 / NT-DSFA-15

Mạch 7 chính là khâu "bài tập" của cả bài, nên tôi áp trình tự ở mức từng bài tập (đề → ví dụ → tính chất và mô hình → ý tưởng → các bước → đánh giá), cộng quy tắc vòng rút gọn cho thuật toán phụ.

1. **Thuật toán phụ chưa đi vòng rút gọn (s07-09).** Phân hoạch đệ quy cung cấp công thức cho cả câu (d) qua hàng 4 600q + 2 300, nhưng thiếu cả ba phần: ý tưởng, mã giả có tên hàm và lời gọi lại, độ phức tạp. Đây là chỗ lệch nặng nhất.
2. **Dùng mô hình mà không nhắc lại tính chất.**
   - s07-02 và s07-03 dùng K, p, b, S của s02-10 và s03-02;
   - s07-08 dùng "bỏ lần ghi cuối" của s06-01;
   - s07-09 dùng n_h ≥ ⌈b_s/M⌉ của s05-13.
   Không trang nào ghi nguồn.
3. **Ví dụ đi sau tổng quát ở bài 13.9.** Công thức theo M đi trước (s07-07 … s07-12), ví dụ M = 30 nằm cuối (s07-13). Mỗi câu lại dùng một M khác nhau: (a) M = 8, (b) M = 30, (c) M = 28/29.
4. **Đánh giá chưa chặt ở ba chỗ:**
   - "khi và chỉ khi M ≥ 29" thiếu lập luận đơn điệu (s07-09);
   - "≤ 43 700" là chặn trên nhưng bỏ khối lẻ (s07-09, s07-11);
   - "flash: gần đúng" không có số (s07-13).
5. **Cải tiến:** không có. Với mạch bài tập thì không bắt buộc. Nếu thêm thì chỉ một dòng ở s07-08: "trộn thẳng lượt cuối của hai phép sắp vào kết nối, bớt 4 600 lần truyền".
6. **Ứng dụng và lượt bấm:** tuân thủ NT-DSFA-15. Không có ứng dụng (đã có ở s01-11), không có `fragment`.

---

## Vấn đề và đề xuất theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1: phân hoạch đệ quy, vòng rút gọn (trang mới, không vượt trần)
- **Gộp:** đưa đề câu (d) của s07-10 (trang gần trống) thành gạch đầu dòng thứ tư trên s07-06. Câu cần thêm: "(d) so (a) r₁ ngoài với (c): theo số lần truyền, mọi M; theo thời gian, t_S = 4 ms, t_T = 0,1 ms". s07-06 còn đủ chỗ.
- **Trang được giải phóng** đặt ngay trước s07-09, tựa đề "Phân hoạch đệ quy: khi n_h + 1 > M":
  - *Ý tưởng:* mỗi tầng chia mỗi phần thành M − 1 phần (1 khối vào, M − 1 khối ra), lặp tới khi phần của r₁ ≤ M khối.
  - *Mã giả:*
    ```
    PHÂN-HOẠCH-ĐỆ-QUY(x, y, M, j)   ▷ x: phần của r₁, y: phần tương ứng của r₂
      nếu b_x ≤ M: W ← DỰNG(x); DÒ(y, W); trả
      x₁..x_{M−1} ← PHÂN-HOẠCH(x) theo h_j
      y₁..y_{M−1} ← PHÂN-HOẠCH(y) theo h_j
      với i ← 1..M−1: PHÂN-HOẠCH-ĐỆ-QUY(xᵢ, yᵢ, M, j+1)
    ```
    Thêm một dòng cài đặt: mỗi tầng một hàm băm khác (h_j), giống ý "hàm băm khác" ở s05-14.
  - *Độ phức tạp:* mỗi tầng đọc và ghi 2 300 khối, b_b = 1, nên 4 600 lần truyền và 4 600 lần định vị. Mỗi tầng chia kích thước cho M − 1 tới khi ≤ M, nên q = ⌈log_{M−1}(800/M)⌉. Tầng cuối dựng và dò thêm 2 300 lần truyền. Ghi rõ "bỏ khối lẻ".
  - *Hình:* dải kích thước phần, cùng phong cách dải "÷2" ở s02-03.
    - M = 28: 800 →(÷27)→ 29,6 (ô đỏ, > 28) →(÷27)→ 1,1 (vừa), nhãn q = 2.
    - M = 29: 800 →(÷28)→ 28,6 (vừa), nhãn q = 1.
    - Hai dải cùng tỉ lệ đặt chồng nhau.

### Ưu tiên 2: câu hỏi trung tâm và mô hình
- **lec13-s07-00:** đổi dòng từ khóa thành câu hỏi, giữ nhãn thiết bị: "Đếm số lần truyền có đủ để chọn b_b và chọn cách kết nối không? Đĩa từ: định vị đắt · flash: định vị rẻ."
- **lec13-s07-01:** thêm một dòng "Nhắc lại (s02-10, s03-02): T = b·t_T + S·t_S; K = ⌊M/b_b⌋ − 1; b = b_r(2p+1); S = 2⌈b_r/M⌉ + ⌈b_r/b_b⌉(2p−1)". Thêm câu dự đoán "b_b = 100 nhanh hơn hay chậm hơn b_b = 1?". Trang còn chỗ.
- **lec13-s07-04:** thêm câu dự đoán "Trên flash, b_b = 100 còn thắng không?".

### Ưu tiên 3: bài 13.7 trên đĩa từ
- **lec13-s07-03:**
  - đặt ngoặc chú dưới S giống s07-02: "2D = 2 000: tạo đoạn", "⌈b_r/b_b⌉ = 10⁵ lô mỗi lượt", "(2p − 1) = 3: lượt 1 đọc và ghi, lượt cuối chỉ đọc";
  - viết "9 801 = 99²";
  - thêm một dải lượt mảnh giữa công thức và hình (thu thấp hình thanh): "1 000 đoạn →(trộn 99 đường)→ 11 đoạn →(lượt cuối)→ ra".
- **lec13-s07-05:** đổi nhãn thanh b_b = 100 thành "truyền 500 s" và giữ ngoặc "+200 s", để cùng quy ước với s07-03.

### Ưu tiên 4: bài 13.9
- **lec13-s07-06:** thêm cột "Khối" (800 = 20 000/25; 1 500 = 45 000/30). Ghi "M = 30 dùng xuyên suốt".
- **lec13-s07-07:**
  - Thêm một dòng M = 30: ℓ₁ = 29 cho 44 300 lần truyền; ℓ₂ = 54 cho 44 700, nên r₁ ít hơn.
  - Thêm câu trả lời theo M: phần chính 1,2·10⁶/(M − 2) như nhau, nên r₁ ngoài lợi 700 lần truyền. Phép làm tròn của r₁ có thể xóa phần lợi này: M = 8 (nhóm lẻ 2 khối vẫn quét trọn r₂), hay M ≥ 752 (hai bên cùng ℓ = 2, r₂ ngoài 3 100 so với 3 800).
  - Thêm một dòng thời gian ở M = 8: r₁ 21 252 ms, r₂ 22 150 ms. Đếm truyền chọn r₂, tính thời gian chọn r₁. Đây là bài học của mạch xuất hiện ngay trong một câu.
  - Gắn nhãn vào khung phóng to: "nhóm 2 khối vẫn quét trọn r₂: +1 500".
- **lec13-s07-08:** thêm chú thích một dòng: "sắp bỏ lần ghi cuối (s06-01), nên ghi r₁, r₂ đã sắp để trộn đọc lại; trộn đọc xen kẽ, mỗi khối một lần định vị".
- **lec13-s07-09:**
  - "n_h = ⌈800/M⌉: mỗi phân hoạch r₁ ≤ M khối (s05-13)";
  - "⌈800/M⌉ + 1 giảm khi M tăng, nên từ 29 trở lên đều vừa";
  - thêm dòng M = 30: n_h = 27, ≤ 7 008 lần truyền.
- **lec13-s07-11:**
  - ghi lý do trong ngoặc: "≥ 6 900 (mỗi khối đọc, ghi, đọc lại)", "≤ 7 012 (M = 29: 6 900 + 4·28)";
  - chú "bỏ khối lẻ" ở ô 43 700, hoặc chỉ so tại đầu miền M = 28: theo khối 47 300 so với băm khoảng 11 500 (q = 2).
- **lec13-s07-12:** có thể thay bảng bằng hình thay vì thêm trang.
  - Trục M = 3…12 (trục tung log, ms). Đường theo khối 158ℓ₁ + 80 đi xuống. Bậc thang băm theo q. Vạch ngang "sàn băm 19 090 ms".
  - Ghi số ms tại từng điểm M = 3…8, và mốc 18 250 tại M = 9.
  - Sinh viên thấy ngay đường theo khối luôn nằm dưới, không cắt.
- **lec13-s07-13:**
  - Thêm cột "flash (ms)" với t_T = 0,01, t_S = 0,02: (a) r₁ ≈ 444,2; (a) r₂ ≈ 449,2; (b) ≈ 346,1; (c) ≤ 164,2. Thứ tự trùng với thứ tự số lần truyền, đó là bằng chứng cho vế "gần đúng".
  - **Hình đề xuất (đồ thị dốc):** ba cột xếp hạng "số lần truyền · flash · đĩa từ", bốn đường cho (a) r₁, (a) r₂, (b), (c). Các đường đi thẳng giữa cột 1 và cột 2, rồi bắt chéo giữa cột 2 và cột 3. Một hình tóm cả mạch.
  - Thêm câu khép mạch: "Đĩa từ, M = 400: chọn cách nào? Flash, M = 30?".

---

## Ngân sách trang

| Thay đổi | Số trang |
|---|---|
| Gộp đề câu (d) của s07-10 vào s07-06 | −1 |
| Trang mới "Phân hoạch đệ quy" trước s07-09 | +1 |
| Mọi đề xuất khác (dòng nhắc, dự đoán, chú thích, cột flash, hình thay bảng ở s07-12) | 0, làm trong trang hiện có |
| **Tổng** | **0: mạch giữ 14 trang, bài giữ đúng 72 trang** |

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7 |
