# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `6c19c1e`; 14 trang (lec13-s07-00, lec13-s07-01, lec13-s07-02, lec13-s07-03, lec13-s07-04, lec13-s07-05, lec13-s07-06, lec13-s07-07, lec13-s07-08, lec13-s07-09, lec13-s07-10, lec13-s07-11, lec13-s07-12, lec13-s07-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét mạch 7 "Bài tập trên lớp" (lec13-s07-00 … lec13-s07-13), bản sau chỉnh sửa lần hai

Tôi đã đọc 14 ảnh theo thứ tự, đối chiếu công thức với `mach.md`, kiểm những gì sinh viên đã học qua `cac-mach-khac.md`, và tính lại toàn bộ số liệu trên trang. Các số sau đều đúng: 53 010 s, 6 510 s, 8,1 lần, −48 500 s, +2 000 s; 500,04 s, 506,04 s, −194 s, +200 s, chênh 6 s; 201 800 và 201 500; 14 500 lần truyền và 10 054 lần định vị; 47 300, 43 700, 8 300, 7 012, 6 800, 6 900; bảng M = 3…8; mốc 18 250 ms; hàng M = 30.

Kết quả chung:
- **Bản này sửa được một số chỗ nhỏ:**
  - thêm "9 801 = 99²";
  - thêm ngoặc chú (1), (2) ở s07-03;
  - nhãn "truyền 500 s" ở s07-05;
  - "(đọc, ghi, đọc lại)" ở s07-11;
  - thêm dòng lập luận đơn điệu và ví dụ q ở s07-09;
  - kết luận s07-13 nay nối được hai bài 13.7 và 13.9.
- **Năm chỗ nặng nhất của lần trước vẫn còn nguyên:**
  1. trang mở đầu chưa đặt câu hỏi trung tâm;
  2. phân hoạch đệ quy chưa đi vòng rút gọn;
  3. câu (a) chưa trả lời "theo M";
  4. chưa giải thích dòng "ghi rᵢ đã sắp";
  5. kết luận về flash chưa có số.
- **Một lỗi mới:** kết luận s07-13 đổi "gần đúng" thành "**đúng** trên flash". Câu này sai ngay trong bài 13.9: ở M = 8, đếm lần truyền chọn r₂ ngoài, nhưng trên flash r₁ ngoài nhanh hơn (chi tiết ở mục ưu tiên 1).

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Phần này áp các công thức chi phí đã học (sắp xếp–trộn, lô b_b, kết nối theo khối, trộn, băm) vào số liệu cỡ thật. Thông điệp chính: chọn tham số hay chọn thuật toán chỉ bằng cách đếm số lần truyền có thể chọn sai, vì kết quả còn phụ thuộc định vị đắt gấp bao nhiêu lần truyền (t_S/t_T). Mạch đi như sau:
- sắp 40 GB trên đĩa từ: lô 100 nhanh gấp 8,1 lần;
- cùng phép sắp trên flash: kết quả đảo;
- ba cách kết nối r₁ ⋈ r₂;
- so theo số lần truyền: băm thắng khi M ≤ 201;
- so theo thời gian: theo khối luôn thắng;
- bảng kiểm tra M = 30 và kết luận.

**Giới hạn:** ý đồ này chỉ thành câu ở trang cuối (lec13-s07-13). Trang mở đầu (lec13-s07-00) chỉ có ba cụm từ khóa ("đĩa từ: định vị đắt · flash: định vị rẻ · lần truyền hay thời gian"). Khi vào mạch, sinh viên **không rút ra được từ trang chiếu lec13-s07-00** câu hỏi mà cả mạch sẽ trả lời, cũng như vì sao hai bài sắp xếp đi trước bài kết nối.

### 2. Từng phương pháp

**(A) Sắp xếp–trộn, b_b = 1, đĩa từ (lec13-s07-02)**
- *Ý tưởng:* bộ nhớ chứa 10⁴ khối, nên tạo 1 000 đoạn rồi trộn hết trong một lượt.
- *Các bước:*
  - đổi đơn vị ra số khối và thời gian một khối;
  - tạo đoạn: đọc, sắp, ghi, mỗi đoạn hai lần định vị;
  - lượt cuối: mỗi đoạn giữ một khối, khối của đoạn nào hết thì nhảy tới đoạn đó đọc khối kế, nên mỗi khối một lần định vị;
  - nhân số lần truyền với 0,1 (cam) và số lần định vị với 5 (lam).
- *Vì sao giải được:* K = 9 999 ≥ 1 000 đoạn.
- *Kết quả:* định vị chiếm 94 %.
- Kể lại được. Riêng lý do "lượt cuối mỗi khối một lần định vị" phải nhớ từ s02-10.

**(B) Lô b_b = 100 (lec13-s07-03)**
- *Ý tưởng:* mỗi lần định vị đọc cả lô 100 khối. Đổi lại chỉ còn 99 đường trộn, nên phải thêm một lượt.
- *Hình:* lượt thêm tốn +2 000 s truyền nhưng bớt được 48 500 s định vị.
- *Khác (A):* đổi số đường trộn lấy số lần định vị.
- "9 801 = 99²" nay đã đọc được, và (1), (2) đã có nhãn.
- **Không rút ra được từ trang chiếu (lec13-s07-03):**
  - thừa số (2p − 1) đếm gì (lượt trung gian đọc và ghi, lượt cuối chỉ đọc). Ngoặc (2) chỉ bao ⌈b_r/b_b⌉;
  - lượt trung gian biến 1 000 đoạn thành bao nhiêu đoạn (11).

**(C) Cùng phép sắp trên flash (lec13-s07-05)**
- *Ý tưởng:* định vị chỉ đắt gấp đôi truyền, nên thêm lượt để bớt định vị không còn lợi: +200 s so với −194 s.
- Kể lại được đầy đủ. Hai hình s07-03 và s07-05 nay cùng quy ước (nhãn là tổng truyền).

**(D) Kết nối theo khối (lec13-s07-07)**
- *Ý tưởng:* nạp M − 2 khối của quan hệ ngoài làm một nhóm; mỗi nhóm quét quan hệ trong một lần.
- *Ví dụ M = 8:* r₁ có 134 nhóm, nhóm cuối chỉ 2 khối mà vẫn quét trọn r₂, nên r₂ ngoài ít truyền hơn.
- **Không rút ra được từ trang chiếu (lec13-s07-07):**
  - câu trả lời "r₁ hay r₂ ngoài, *theo M*". Dòng mới "phần làm tròn quyết định" nói *cái gì* quyết định nhưng không nói *quyết định theo chiều nào, ở M nào*;
  - cột Định vị (268 so với 500) không được dùng, dù đây chính là bài học của mạch;
  - số 800 và 1 500 khối từ đâu ra (20 000/25 và 45 000/30).

**(E) Kết nối trộn, chưa sắp (lec13-s07-08)**
- *Ý tưởng:* sắp ngoài hai quan hệ theo C, ghi ra, rồi đi song song một lượt.
- *Khác (D):* không quét lại quan hệ trong, nhưng phải trả chi phí sắp.
- **Không rút ra được từ trang chiếu (lec13-s07-08):**
  - vì sao có hai dòng "ghi rᵢ đã sắp": công thức sắp bỏ lần ghi cuối (s06-01), ở đây phải ghi lại để bước trộn đọc;
  - vì sao bước trộn tốn 2 300 lần định vị.

**(F) Kết nối băm, r₁ dựng (lec13-s07-09)**
- *Ý tưởng:* mỗi phân hoạch của r₁ phải vừa bộ nhớ, và mỗi phân hoạch cần một khối ra cộng một khối vào. Hình 28/29 ô cho thấy rất rõ chỗ "thiếu 2".
- Chiều "M > 29 đều vừa" nay đọc được từ dòng "⌈800/M⌉ + 1 ≤ 29 < M", nhưng chiều "M < 28 đều không vừa" thì không có.
- **Không rút ra được từ trang chiếu (lec13-s07-09):**
  - vì sao n_h = ⌈800/M⌉ (phải nhớ s05-13);
  - **phân hoạch đệ quy làm gì, vì sao q = ⌈log_{M−1}(800/M)⌉, vì sao chi phí 4 600q + 2 300.** Mạch 5 chỉ có một dòng định nghĩa và một ví dụ số (s05-14);
  - hai hàng của bảng thực ra cùng một công thức (q = 1 ⇔ M ≥ 29), nhưng trang trình bày như hai chuyện tách rời.

**(G) So theo số lần truyền (lec13-s07-11)**
- *Ý tưởng:* chia M thành ba miền; trên mỗi miền so chặn dưới của một bên với chặn trên của bên kia.
- Kể lại được. Có thể tự tính 7 012 = 6 900 + 4·28 và 43 700 = 4 600·9 + 2 300 từ s07-09.

**(H) So theo thời gian (lec13-s07-12)**
- *Ý tưởng:* băm có ít nhất 4 600 lần định vị, nên ≥ 19 090 ms ở mọi M. Theo khối từ M ≥ 9 chỉ còn ≤ 18 250 ms; M ≤ 8 thì so từng dòng.
- Kể lại được.

**(I) Kiểm tra M = 30 và kết luận (lec13-s07-13)**
- Theo số lần truyền: băm < trộn < theo khối. Theo thời gian trên đĩa từ: theo khối < băm < trộn.
- **Không rút ra được từ trang chiếu (lec13-s07-13):**
  - vế "đúng trên flash" cho bài kết nối: không có số flash nào cho 13.9;
  - cột ms dùng t_S, t_T nào (phải nhớ s07-10).

### 3. Các công thức chính

| Công thức (trang) | Từng thành phần đo gì, làm gì | Rút ra từ trang? |
|---|---|---|
| b_r, M, D, t_T, t_S (s07-02) | đổi GB, MB, MB/s ra số khối, số đoạn, ms mỗi khối | Có |
| b = 2b_r + b_r; S = 2D + b_r (s07-02) | (1) tạo đoạn: đọc và ghi, mỗi đoạn 2 lần định vị · (2) lượt cuối chỉ đọc, mỗi khối 1 lần định vị | Có nhãn; lý do "mỗi khối một lần" phải nhớ s02-10 |
| T = b·0,1 + S·5 (s07-02) | lần truyền × t_T (cam) + lần định vị × t_S (lam) | Có |
| K = ⌊10⁴/100⌋ − 1; p = 2 vì 1 000 ≤ 99² (s07-03) | số đường khi nạp theo lô; hai lượt đủ cho 99² đoạn | **Có** (mới) |
| b = b_r(2p+1); S = 2D + ⌈b_r/b_b⌉(2p−1) (s07-03) | (1), (2) có nhãn; (2p − 1): số lần đi qua dữ liệu có định vị | Một phần: (2p − 1) **không rút ra được** (lec13-s07-03) |
| t_S/t_T = 2 so với 50 (s07-05) | định vị đắt gấp bao nhiêu lần truyền | Có |
| ℓ = ⌈800/(M−2)⌉; 1 500ℓ₁ + 800; 2ℓ₁ (s07-07) | số nhóm; mỗi nhóm quét trọn r₂, cộng đọc r₁ một lần; mỗi nhóm 2 lần định vị | Có; nguồn của 800, 1 500 thì không |
| 1 200 000/(M − 2) (s07-07) | phần chính chung của hai cách | Có, nhưng không dẫn tới kết luận |
| bảng 5 phần (s07-08) | sắp, ghi lại, trộn | Có; lý do "ghi lại" **không** (lec13-s07-08) |
| n_h = ⌈800/M⌉; n_h + 1 ≤ M (s07-09) | số phân hoạch để mỗi phần của r₁ ≤ M; khối ra cộng khối vào | Vế sau có nhờ hình; vế n_h phải nhớ s05-13 |
| q, 4 600q + 2 300, 4 600q (s07-09) | số tầng chia; mỗi tầng đọc và ghi 2 300 khối; tầng cuối dựng và dò | **Không rút ra được** (lec13-s07-09) |
| 158ℓ₁ + 80; ≥ 19 090 (s07-12) | thời gian theo khối; mức sàn của băm | Có |

---

## Các đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất lần trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Ngoặc chú dưới S, "9 801 = 99²" | s07-03 | **Đã làm phần lớn** | 99² rõ; ngoặc (2) chỉ bao ⌈b_r/b_b⌉, chưa giải thích (2p − 1) |
| Dải lượt "1 000 → 11 → ra" | s07-03 | Chưa làm | |
| Nhãn "truyền 500 s" | s07-05 | **Đã làm, tốt** | Hai hình nay cùng quy ước |
| Lý do hai chặn ở s07-11 | s07-11 | **Đã làm phần lớn** | "(đọc, ghi, đọc lại)" tốt; "(M = 29)" thiếu "6 900 + 4·28" |
| Lập luận "khi và chỉ khi" | s07-09 | Một phần | Có chiều M > 29; thiếu chiều M ≤ 28, và câu viết dạng ký hiệu khó đọc |
| Câu trả lời (a) theo M | s07-07 | Một phần | Câu "phần làm tròn quyết định" đúng nhưng chưa trả lời câu hỏi |
| Dòng thời gian ở M = 8 | s07-07 | Chưa làm | Đây là bằng chứng mạnh nhất cho thông điệp của mạch |
| Câu hỏi trung tâm | s07-00 | Chưa làm | Giữ nguyên dòng từ khóa |
| Nhắc mô hình, câu dự đoán | s07-01, s07-04 | Chưa làm | |
| Cột Khối, M = 30 xuyên suốt | s07-06 … s07-09 | Chưa làm | |
| Chú thích "ghi lại" | s07-08 | Chưa làm | |
| **Vòng rút gọn phân hoạch đệ quy** | s07-09 | **Chưa làm** | Vẫn là chỗ lệch trình tự nặng nhất |
| Gộp s07-10 vào s07-06 | s07-10 | Chưa làm | s07-10 vẫn gần trống trong khi bài đúng trần 72 trang |
| Cột flash, câu khép mạch | s07-13 | **Làm ngược chiều** | Không thêm số, lại đổi "gần đúng" thành "đúng"; câu này sai ở M = 8 |
| Hình thay bảng ở s07-12 | s07-12 | Chưa làm | Không bắt buộc |

---

## Đối chiếu trình tự NT-DSFA-14 / NT-DSFA-15

Mạch 7 là khâu "bài tập cuối" của cả bài. Tôi áp trình tự cho từng bài tập: đề → ví dụ → tính chất và mô hình → ý tưởng → các bước → đánh giá. Thêm vào đó là quy tắc vòng rút gọn cho thuật toán phụ.

1. **Thuật toán phụ chưa đi vòng rút gọn (lec13-s07-09).** Phân hoạch đệ quy cho hàng 4 600q + 2 300, rồi hàng này đi thẳng vào s07-11 và s07-12. Cả ba phần của vòng rút gọn đều thiếu: ý tưởng, mã giả có tên hàm và lời gọi lại, độ phức tạp. Đây là chỗ lệch nặng nhất, và đã qua hai vòng mà chưa sửa.
2. **Tính chất và mô hình dùng mà không nhắc:**
   - s07-02, s07-03 dùng K, p, b, S của s02-10 và s03-02;
   - s07-08 dùng "bỏ lần ghi cuối" của s06-01;
   - s07-09 dùng n_h ≥ ⌈b_s/M⌉ của s05-13.
3. **Ví dụ đi sau tổng quát ở bài 13.9.** Mỗi câu dùng một M khác nhau: (a) M = 8, (b) M = 30, (c) M = 28/29 và 10. Ví dụ chung M = 30 chỉ xuất hiện ở cuối (s07-13).
4. **Đánh giá chưa chặt ở ba chỗ:**
   - "khi và chỉ khi M ≥ 29" thiếu chiều ngược lại (s07-09);
   - "≤ 43 700" dùng công thức bỏ khối lẻ, trong khi hàng M ≥ 29 có tính khối lẻ (s07-09, s07-11);
   - "đúng trên flash" sai ở M = 8, và "chọn sai trên đĩa từ" chỉ đúng khi M ≤ 201 (s07-13).
5. **Thiếu "tính chất" rút ra cho cả mạch.** Mạch có ba phép so sánh đều cùng một dạng: một phương án nhiều lần truyền hơn nhưng ít lần định vị hơn. Trang chưa nêu quy tắc chung để biết khi nào đếm lần truyền là đủ (đề xuất ở mục ưu tiên 1).
6. **Cải tiến:** không có. Với mạch bài tập thì không bắt buộc. Nếu thêm thì chỉ một dòng ở s07-08: "trộn thẳng lượt cuối của hai phép sắp vào kết nối, bớt 4 600 lần truyền".
7. **Ứng dụng và lượt bấm:** đúng NT-DSFA-15. Không nêu ứng dụng (đã có ở mạch 1); không có `fragment`, đúng vì mạch không có listing.

---

## Vấn đề và đề xuất theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1: sửa kết luận s07-13 và nêu quy tắc chung

- **Lỗi.** Ở M = 8 trên flash (t_T = 0,01 ms, t_S = 0,02 ms):
  - r₁ ngoài: 201 800·0,01 + 268·0,02 = **2 023,36 ms**;
  - r₂ ngoài: 201 500·0,01 + 500·0,02 = **2 025 ms**.

  Đếm lần truyền chọn r₂, nhưng r₁ nhanh hơn. Vậy "đúng trên flash" là sai. Vế đĩa từ cũng cần giới hạn: ở M ≥ 202, đếm lần truyền chọn theo khối, và theo khối cũng nhanh hơn thật.
- **Sửa lec13-s07-13:**
  - đầu cột ghi "ms (t_S = 4, t_T = 0,1)";
  - thêm cột "flash (ms)": (a) r₁ 444,16; (a) r₂ 449,16; (b) 346,08; (c) ≤ 164,24. Ở M = 30, thứ tự theo thời gian trên flash trùng thứ tự theo số lần truyền;
  - thay kết luận bằng một quy tắc mà cả ba bài đều kiểm được:

    > Phương án B có thêm Δb lần truyền nhưng bớt ΔS lần định vị. B nhanh hơn ⇔ Δb < (t_S/t_T)·ΔS.

    | Phép so | Δb | ΔS | Đĩa từ (×40 hay ×50) | Flash (×2) |
    |---|---|---|---|---|
    | 13.7, b_b = 100 so với b_b = 1 | 2·10⁷ | 9,7·10⁶ | 4,85·10⁸ > Δb: lô 100 thắng | 1,94·10⁷ < Δb: b_b = 1 thắng |
    | M = 8, r₁ ngoài so với r₂ ngoài | 300 | 232 | 9 280 > Δb: r₁ thắng | 464 > Δb: **r₁ thắng** |
    | M = 30, theo khối so với băm | 37 292 | 4 650 | 186 000 > Δb: theo khối thắng | 9 300 < Δb: băm thắng |

  - câu khép mạch: "Đếm lần truyền đủ khi Δb lớn hơn (t_S/t_T)·ΔS. Trên đĩa từ điều này hiếm, trên flash thường đúng, nhưng chênh nhỏ như M = 8 vẫn lật được."
- **Hình đề xuất cho s07-13 (thay bảng chữ dài, hoặc đặt cạnh bảng thu nhỏ):** đồ thị "hòa vốn", hai trục log.
  - Trục hoành: ΔS (lần định vị bớt được). Trục tung: Δb (lần truyền thêm).
  - Hai đường song song: Δb = 2·ΔS (nhãn "flash") và Δb = 40·ΔS (nhãn "đĩa từ").
  - Ba điểm có nhãn: "13.7: lô 100" (9,7·10⁶; 2·10⁷), "M = 8: r₁ ngoài" (232; 300), "M = 30: theo khối" (4 650; 37 292).
  - Chú thích: "dưới đường: phương án ít định vị thắng".
  - Sinh viên thấy ngay: điểm 13.7 và điểm M = 30 nằm giữa hai đường, nên đổi kết quả theo thiết bị; điểm M = 8 nằm dưới cả hai đường.

  Một hình này tóm được cả mạch.

### Ưu tiên 2: phân hoạch đệ quy đi vòng rút gọn (trang mới, không vượt trần)

- **Gộp:** đưa đề câu (d) của lec13-s07-10 thành gạch đầu dòng thứ tư trên lec13-s07-06 (trang còn khoảng một phần ba trống): "(d) so (a) r₁ ngoài với (c): theo số lần truyền, mọi M; theo thời gian, t_S = 4 ms, t_T = 0,1 ms". Bỏ s07-10.
- **Trang được giải phóng** đặt ngay sau lec13-s07-09, tựa đề "Phân hoạch đệ quy: khi M ≤ 28":
  - *Ý tưởng (một dòng):* mỗi tầng chia mỗi phần thành M − 1 phần (1 khối vào, M − 1 khối ra), lặp tới khi phần của r₁ ≤ M khối; mỗi tầng dùng hàm băm khác.
  - *Mã giả:* dùng lại tên hàm của mạch 5.
    ```
    KẾT-NỐI-BĂM-ĐỆ-QUY(r, s, j)        ▷ s: quan hệ dựng, j: tầng
      nếu b_s ≤ M: W ← DỰNG(s); DÒ(r, W); trả
      s₁..s_{M−1} ← PHÂN-HOẠCH(s) theo h_j
      r₁..r_{M−1} ← PHÂN-HOẠCH(r) theo h_j
      với i ← 1..M−1: KẾT-NỐI-BĂM-ĐỆ-QUY(rᵢ, sᵢ, j+1)
    ```
  - *Độ phức tạp:*
    - mỗi tầng đọc và ghi 2 300 khối, nên 4 600 lần truyền và 4 600 lần định vị (b_b = 1);
    - sau q tầng mỗi phần còn 800/(M − 1)^q ≤ M, nên q = ⌈log_{M−1}(800/M)⌉;
    - tầng cuối dựng và dò thêm 2 300 lần truyền;
    - ghi rõ "bỏ khối lẻ".
  - *Nối với s07-09:* "q = 1 ⇔ M(M − 1) ≥ 800 ⇔ M ≥ 29: hàng trên của bảng s07-09 chính là q = 1, cộng 4n_h khối lẻ". Câu này giải luôn chiều "chỉ khi" còn thiếu.
  - *Hình:* hai dải kích thước phần, cùng tỉ lệ, đặt chồng nhau.
    - M = 28: 800 →(÷27)→ 29,6 (ô đỏ, > 28) →(÷27)→ 1,1 (vừa); nhãn q = 2, 11 500 lần truyền.
    - M = 29: 800 →(÷28)→ 28,6 (vừa); nhãn q = 1, ≤ 7 012.
    - Chú thích: "hụt 1 khối bộ nhớ: thêm một tầng, +4 600 lần truyền".

### Ưu tiên 3: câu hỏi trung tâm và mô hình

- **lec13-s07-00:** thay dòng từ khóa bằng câu hỏi, vẫn giữ nhãn thiết bị: "Chọn b_b, chọn cách kết nối: đếm số lần truyền có đủ không? Đĩa từ: định vị đắt gấp 40–50 lần truyền · flash: gấp 2."
- **lec13-s07-01:** thêm dòng "Nhắc lại (s02-10, s03-02): T = b·t_T + S·t_S; K = ⌊M/b_b⌋ − 1; b = b_r(2p+1); S = 2⌈b_r/M⌉ + ⌈b_r/b_b⌉(2p−1)". Thêm câu dự đoán "b_b = 100 có ít lần truyền hơn không? Có nhanh hơn không?". Trang còn gần nửa chỗ trống.
- **lec13-s07-04:** thêm câu dự đoán "Trên flash, b_b = 100 còn thắng không?".

### Ưu tiên 4: các trang lời giải

- **lec13-s07-03:**
  - kéo ngoặc (2) bao cả (2p − 1), nhãn "10⁵ lô × 3 lần đi qua dữ liệu: lượt 1 đọc và ghi, lượt cuối đọc";
  - viết T với màu như s07-02: "5·10⁷·0,1 + 302 000·5";
  - thêm một dải lượt mảnh trên hình thanh: "1 000 đoạn →(99 đường)→ 11 đoạn →(lượt cuối)→ ra".
- **lec13-s07-06:**
  - thêm cột "Khối": 800 = 20 000/25; 1 500 = 45 000/30;
  - thêm dòng "Ví dụ chung: M = 30".
- **lec13-s07-07:** thay hai dòng cuối bằng câu trả lời có số:
  - "M = 8: r₂ ngoài ít truyền hơn 300 nhưng nhiều định vị hơn 232; trên đĩa từ r₁ nhanh hơn (21 252 so với 22 150 ms).";
  - "Theo M: phần chính như nhau, r₁ ngoài cộng 800 thay vì 1 500 nên thường ít truyền hơn. r₂ ít hơn khi nhóm cuối của r₁ quá lẻ, tức 800/(M − 2) vừa vượt một số nguyên, ví dụ M = 8, 17, 268, và mọi M ≥ 752. M = 30: r₁ 44 300, r₂ 44 700."
  - Gắn nhãn lên khung phóng to: "nhóm 134: 2 khối, vẫn quét trọn r₂: +1 500".
  - Danh sách M nêu trên chỉ là ví dụ tôi đã tính tay. Tác giả nên chạy lại cho mọi M từ 3 tới 799. Nếu có chỗ, đặt một dải nhỏ "dấu của Δ theo M" thay cho dòng chữ.
- **lec13-s07-08:** thêm chú thích một dòng: "sắp bỏ lần ghi cuối (s06-01), nên phải ghi r₁, r₂ đã sắp cho bước trộn đọc lại; trộn đọc xen kẽ hai quan hệ, mỗi khối một lần định vị".
- **lec13-s07-09:**
  - thêm "n_h = ⌈800/M⌉: mỗi phân hoạch của r₁ ≤ M khối (s05-13)";
  - viết dòng ký hiệu thành lời: "⌈800/M⌉ + 1 giảm khi M tăng: từ 29 trở lên đều vừa, từ 28 trở xuống đều thiếu";
  - phần q chuyển sang trang mới ở ưu tiên 2.
- **lec13-s07-11:**
  - ghi "≤ 7 012 (M = 29: 6 900 + 4·28)" và "≤ 43 700 (M = 3, bỏ khối lẻ)";
  - nên thay trục chia miền bằng hình hai đường số lần truyền theo M (trục tung log): theo khối giảm dần; băm có bậc nhảy tại 28/29 (11 500 → 7 012); hai đường cắt nhau tại 202. Sinh viên sẽ thấy cả "vách" của phân hoạch đệ quy lẫn điểm cắt.
- **lec13-s07-12:** không bắt buộc. Có thể thay bảng bằng đồ thị thời gian theo M = 3…12: đường theo khối 158ℓ₁ + 80, bậc thang băm theo q, vạch ngang "sàn băm 19 090 ms", và mốc 18 250 tại M = 9.

---

## Ngân sách trang

| Thay đổi | Số trang |
|---|---|
| Gộp đề câu (d) của lec13-s07-10 vào lec13-s07-06, bỏ s07-10 | −1 |
| Trang mới "Phân hoạch đệ quy: khi M ≤ 28" sau lec13-s07-09 | +1 |
| Mọi đề xuất khác (quy tắc Δb < (t_S/t_T)·ΔS, hình hòa vốn, cột flash, dòng nhắc, câu dự đoán, chú thích, các hình thay bảng hay trục) | 0, làm trong trang hiện có |
| **Tổng** | **0: mạch giữ 14 trang, bài giữ đúng 72 trang** |

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7 |
