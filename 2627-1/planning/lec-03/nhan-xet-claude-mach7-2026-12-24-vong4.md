# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 03 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d2561ad` cộng thay đổi chưa commit; 14 trang (lec03-s07-00, lec03-s07-01, lec03-s07-02, lec03-s07-03, lec03-s07-04, lec03-s07-05, lec03-s07-06, lec03-s07-07, lec03-s07-08, lec03-s07-09, lec03-s07-10, lec03-s07-11, lec03-s07-12, lec03-s07-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-24-vong3.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/7

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec03-s07-00, lec03-s07-01, lec03-s07-02, lec03-s07-03, lec03-s07-04, lec03-s07-05, lec03-s07-06, lec03-s07-07, lec03-s07-08, lec03-s07-09, lec03-s07-10, lec03-s07-11, lec03-s07-12, lec03-s07-13), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec03-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Mạch 7 "Bài tập trên lớp" (bản v4): nhận xét

Tôi đã đọc 14 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`, rồi tính lại mọi số trên trang.

**Tóm tắt.**
- Vòng sửa này làm được nhiều hơn hẳn vòng trước. Khoảng một nửa đề xuất đã được thực hiện, phần lớn làm tốt:
  - lec03-s07-02 ghi bậc ra d cạnh nút và ghi điểm tại đích.
  - lec03-s07-03 có thêm "ƯCLN 1", "hàng c thừa" và nhãn Δ trên biểu đồ.
  - lec03-s07-05 viết rõ cách tính c và bước khử 21·(1) + 6·(2).
  - lec03-s07-07 có thêm đơn vị 1/405, r*, r¹, cách cộng 30+10+40 và 12+8+4, và tỷ lệ 24/80.
  - lec03-s07-11 có vạch chia trục log và câu "đếm bit, Bài tập 03.6 đếm byte".
  - lec03-s07-13 vẽ ô (D, 0), ghi q = 7+1 và gọi tên hàm.
- Mọi số trên trang vẫn đúng.
- Còn ba nhóm việc lớn chưa làm:
  - Các hằng số byte (8, 4, 8R, 8kn) vẫn không được giải thích ở lec03-s07-09, s07-12, s07-13.
  - Năm trang lời giải vẫn hiện hết một lúc: s07-03, s07-05, s07-07, s07-09, s07-11.
  - Không trang nào dẫn lại trang lý thuyết đã chứng minh.
- Có một lỗi mới, sinh ra từ chính chỗ đã sửa. Ở lec03-s07-13, số hạng đầu của q (4; 7; 8) trùng R (4; 7; 8) ở cả ba lưới. Sinh viên gần như chắc sẽ rút ra quy tắc sai "q = R + số ô 0". Xem mục 2h.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Mạch này cho mình tự làm lại các phần chính của bài trên đồ thị nhỏ, theo thứ tự:
1. Chạy phép lặp lũy thừa trên đồ thị (b) ba trang, rồi giải thẳng điểm cố định.
2. Cũng đồ thị đó, thêm dịch chuyển β = 0,8, rồi so sai số thật với hai cận đã học.
3. Chuyển sang chuyện lưu và chuyển dữ liệu: danh sách liên kết ra, ngưỡng để lưu thưa có lợi, số byte khi chia khối.

Mạch đi từ "điểm tính ra bao nhiêu" sang "tốn bao nhiêu byte".

**Không rút ra được từ trang chiếu (lec03-s07-00):**
- Mỗi bài ôn mục nào. Phải tra bảng ở lec03-s06-07 mới biết.
- Vì sao các bài này đứng sau Tổng kết.

### 2. Từng phương pháp

**a) Phép lặp lũy thừa, MỘT-VÒNG (lec03-s07-01, s07-02)**
- *Ý tưởng:* mỗi vòng, mỗi trang chia đều điểm của mình cho các trang nó trỏ tới.
- *Cách làm:*
  - Lúc đầu mỗi trang có 1/3.
  - a có d = 3, vì khuyên cũng là một cạnh ra, nên gửi 1/9 trên mỗi cạnh. b và c có d = 2 nên gửi 1/6.
  - Mỗi trang cộng các phần nhận được, ra r¹ (số trong khung ở mỗi nút). Lặp lại với r¹ để ra r².
  - Sau mỗi vòng đo tổng chênh lệch Δ: 2/9 rồi 5/54. Δ giảm nên đang tiến tới điểm cố định.
- Nhãn d cạnh nút và khung điểm tại đích giúp mình kể lại được đủ cách chạy. Câu "khuyên tính vào bậc ra" vẫn không có chữ trên trang này, nhưng nhãn d = 3 ở a đã nói thay. **Đủ.**

**b) Giải thẳng r = M₀r (lec03-s07-03)**
- *Ý tưởng:* điểm cố định là điểm mà một vòng chia điểm giữ nguyên.
- *Cách làm:* hàng a cho r_b theo r_a; hàng b cho r_c theo r_a; điều kiện tổng bằng 1 cho r_a; hàng c dùng để kiểm.
- *Khác phép lặp:* cho đáp số đúng ngay. Biểu đồ cho thấy sau hai vòng (Δ: 2/9 → 5/54) các cột đã sát đường r*.
- Dòng "liên thông mạnh, không nút cụt, khuyên ở a: ƯCLN 1, hội tụ" khớp với định lý ở lec03-s02-11.
- **Không rút ra được từ trang chiếu (lec03-s07-03):** *vì sao* hàng c thừa. Lý do là mỗi cột của M₀ có tổng 1, nên cộng ba hàng của r = M₀r chỉ cho 1 = 1. Trang chỉ ghi "hàng c thừa".

**c) PageRank β = 0,8, giải điểm cố định (lec03-s07-05)**
- *Ý tưởng:* mỗi trang nhận 4/5 phần đi theo liên kết, cộng phần chung c = (1 − β)/n = 1/15.
- *Cách làm:* viết hàng a và hàng b, thay r_c, nhân 15, được hệ (1), (2); lấy 21·(1) + 6·(2) để khử r_b.
- *Khác bài 03.7:* biểu đồ cột đôi cho thấy cả ba trang bị kéo về phía đường 1/3.
- **Không rút ra được từ trang chiếu (lec03-s07-05):**
  - Vì sao cột b gần như không đổi: 4/13 ≈ 0,308 so với 25/81 ≈ 0,309.
  - Dòng "r* = 0,2u + 0,8M₀r*: trộn với phân phối đều" vẫn dễ đọc thành "0,2u + 0,8·(3/13, 4/13, 6/13)". Cách đọc đó cho r_a ≈ 0,251, sai so với đáp số 0,259. Trang không nói rõ thứ được trộn với u là gì.

**d) MỘT-VÒNG-DỊCH-CHUYỂN (lec03-s07-06)**
- Mình kể lại được đủ:
  - δ = 0 vì không có nút cụt;
  - c = 1/15;
  - z = M₀u;
  - r¹ = (4/5)z + 1/15;
  - đo Δ₀ = 8/45.
- Các phần hiện dần theo lượt bấm.
- Chỗ thiếu: các ô của bảng không gắn với số dòng của mã giả (dòng 1–4 ở lec03-s03-07). Trang không có hình. Mình không thấy r¹ đứng ở đâu so với r*, trong khi câu 3 hỏi đúng điều đó.

**e) Cận co và cận hệ quả (lec03-s07-07)**
- Kể lại được:
  - Đổi mọi số ra đơn vị 1/405.
  - r⁰ cách r* là 30+10+40 = 80; r¹ cách r* là 12+8+4 = 24, nên co thật 24/80 = 0,3.
  - Cận (1) cho 64: mỗi vòng sai số nhân nhiều nhất β.
  - Cận (2) cho 288: chỉ cần Δ₀ đo được, nhưng lỏng.
  - Δ₀ = 8/45 đã được ghi rõ, nên không lẫn với Δ₀ = 2/9 của bài 03.7.
- **Không rút ra được từ trang chiếu (lec03-s07-07):**
  - Vì sao co thật (0,3) nhỏ hơn β = 0,8 nhiều như vậy.
  - u bằng bao nhiêu theo đơn vị 1/405 (135). Mình phải tự đổi mới hiểu được 30+10+40.
  - Đáp số ‖r¹ − r*‖₁ = 24/405 vẫn chỉ có trên cột biểu đồ, không có trong dòng lời giải.
- Một điều hình cho thấy mà trang không nói: cận hệ quả 288 còn lớn hơn cả khoảng cách ban đầu 80.

**f) Danh sách liên kết ra (lec03-s07-08, s07-09)**
- Kể lại được:
  - Mỗi nguồn một dòng, gồm bậc ra và danh sách đích.
  - Khuyên tính vào bậc ra.
  - E bậc 0 vẫn giữ dòng vì cần cho δ.
  - m là tổng cột d_j.
- **Không rút ra được từ trang chiếu (lec03-s07-09):**
  - Hằng số 8 trong 8n² và 4 trong 4(n + m) đo gì. Đó là số thực 8 byte, mã trang và bậc 4 byte (lec03-s04-02).
  - Vì sao không cần lưu mã nguồn.

**g) Ngưỡng lưu ma trận thưa (lec03-s07-10, s07-11)**
- Kể lại được:
  - Cách 1 tốn một bit mỗi ô. Cách 2 tốn hai mã vị trí cho mỗi số 1.
  - Chia hai vế cho n² ra ngưỡng.
  - Lưới bốn trang có ρ = 1/2, vượt ngưỡng 1/4, nên cách 1 rẻ hơn (16 so với 32 bit).
  - Với một tỷ trang, trục log có vạch chia cho thấy cách 1 cần 10¹⁸ bit, cách 2 cần 6·10¹¹ bit.
  - Dòng "đếm bit, 03.6 đếm byte" giải được chỗ vênh với bài trước.
- Chỗ nhỏ: ⌈log₂10⁹⌉ = 30, và ρ = 10⁻⁸ suy từ m = 10¹⁰, đều không ghi. Mình phải tự suy 1/60 = 1/(2·30).

**h) Byte theo số đoạn (lec03-s07-12, s07-13)**
- Kể lại được:
  - R là số viền bo, mỗi viền là một bản ghi (một cột trong một khối): 4, 7, 8.
  - Tăng k thì bộ nhớ chia k và I tăng.
  - H của cách hàng khối giữ 48.
  - Lời giải đã nêu hai hàm MAP-KHỐI và MỘT-VÒNG-THEO-HÀNG-KHỐI.
- **Không rút ra được từ trang chiếu:**
  - (lec03-s07-12) Trong 8R, 8 byte gồm những gì: mã nguồn cộng bậc. Vì sao I cộng thêm 8kn: k² tác vụ, mỗi tác vụ đọc một đoạn r gồm n/k số 8 byte. "So với công thức chi phí": công thức nào, ở trang nào?
  - (lec03-s07-13) **Cách đếm q.** Hình ghi "q = 4", "q = 7 + 1", "q = 8 + 4", và số đầu luôn trùng R. Mình sẽ hiểu là q = R + số ô 0. Thật ra:
    - R đếm theo **cột** trong mỗi khối, tức là theo nguồn.
    - q đếm theo **hàng** trong mỗi khối, tức là theo khóa đích sau khi gộp.
    - Với đồ thị này hai số tình cờ bằng nhau ở cả ba giá trị k.
    - Ví dụ k = 2: số cặp (hàng, khối) có chấm là 2 + 2 + 2 + 1 = 7; số cặp (cột, khối) có chấm cũng là 2 + 2 + 2 + 1 = 7. Hai số 7 đến từ hai phép đếm khác nhau.
  - (lec03-s07-13) Chú thích "ô chéo: cặp (i, 0)", nhưng ô chéo (A, A), (B, B), (C, C) ở k = 2 không có số 0. Lý do là cặp (A, 0) đã gộp với phần B gửi A trong cùng khối M₁₁. Trang không nói, nên mình không hiểu vì sao chỉ (D, D) có số 0.
  - (lec03-s07-13) Vì sao H của k² khối tăng tới 144. Đó chính là 12(n + m), tức MapReduce không Combine (lec03-s04-09). Vì sao S_blocks ở k = 1 bằng 64, lớn hơn S_adj = 48: bản ghi khối ghi thêm mã nguồn.

### 3. Công thức chính, kể bằng lời

| Công thức (trang) | Kể lại | Thiếu gì |
|---|---|---|
| M₀, ô bằng 1/d_j (s07-02) | Cột là nguồn chia điểm, hàng là đích nhận; d ghi cạnh nút. | Đủ. |
| r′ᵢ = Σ r_j/d_j; Δ₀, Δ₁ (s07-02) | Điểm mới là tổng các phần chảy vào; Δ là tổng độ lệch giữa hai vòng. | Đủ. |
| r = M₀r, tổng bằng 1 (s07-03) | Mỗi hàng: điểm bằng phần nhận; tổng 1 chọn ra một nghiệm. | **Không rút ra được** vì sao hàng c thừa. |
| r = βM₀r + c, c = (1−β)/n (s07-05) | 4/5 phần theo liên kết cộng phần chung 1/15. | Đủ. |
| r* = 0,2u + 0,8M₀r* (s07-05) | Trộn với phân phối đều. | Mơ hồ: trộn với cái gì; không giải thích được cột b. |
| c = ((1−β)+βδ)/n; r¹ = (4/5)z + c (s07-06) | Phần nộp quỹ chia đều; δ = 0 vì không có nút cụt. | Đủ; thiếu gắn với số dòng mã giả. |
| β‖r⁰−r*‖₁ và β/(1−β)·Δ₀ (s07-07) | (1) mỗi vòng co β; (2) tổng chuỗi β + β² + …, chỉ cần Δ₀ đo được. | **Không rút ra được** vì sao co thật 0,3 ≪ β. |
| S_dense = 8n², S_adj = 4(n+m) (s07-09) | Số ô nhân byte mỗi ô; số bản ghi cộng số cạnh. | **Không rút ra được** 8 và 4 đo gì. |
| 2m⌈log₂n⌉ < n² ⇔ ρ < 1/(2⌈log₂n⌉) (s07-11) | Hai mã vị trí cho mỗi số 1, so với một bit mỗi ô. | Đủ. |
| 16n/k; I = S_blocks + 8kn; H = 12q; S_blocks = 8R + 4m (s07-12, s07-13) | Thay số được. | **Không rút ra được** 8 byte mỗi bản ghi; vì sao 8kn; cách đếm q. |

Ý 3 làm được khoảng 7/10 dòng. Vì vậy "Liên kết ví dụ–toán" chưa thể lên 9.

---

## Kiểm tra số liệu

Tôi đã tính lại; mọi số đều đúng:
- **03.7:**
  - M₀;
  - r¹ = (5/18, 5/18, 4/9), r² = (25/108, 17/54, 49/108);
  - nhãn trên cạnh vòng 2: 5/54, 5/36, 2/9;
  - Δ₀ = 2/9, Δ₁ = 5/54;
  - r* = (3, 4, 6)/13, và hàng c kiểm đúng.
- **03.9:**
  - 11r_a − 6r_b = 1 và 2r_a + 21r_b = 7, suy ra 243r_a = 63 và r* = (21, 25, 35)/81;
  - r¹ = (13, 13, 19)/45, Δ₀ = 8/45;
  - theo đơn vị 1/405: r* = (105, 125, 175), r¹ = (117, 117, 171), nên các khoảng cách là 80 và 24, hai cận là 64 và 288.
- **03.6:** 200/52 và 72/40.
- **03.8:**
  - lưới 8 ô 1 đúng đồ thị bốn trang;
  - ngưỡng 1/4 và 1/60;
  - 6·10¹¹ bit, vị trí trên trục log đúng.
- **03.12(b):**
  - R = 4/7/8, S_blocks = 64/88/96, I = 96/152/224, bộ nhớ 64/32/16;
  - H = 48/96/144 và 48;
  - q = 4/8/12.

Lỗi trình bày cũ ở lec03-s07-11, dòng "cách 2: 32 bit" chạm chân trang, đã hết.

---

## Các đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|
| s07-02: ghi d cạnh nút; ghi tổng tại đích | **Đã làm, tốt** | Nhãn d và khung điểm làm hình tự kể được. Chưa tô màu cạnh theo nguồn, nhưng bố cục hiện tại đủ rõ. |
| s07-03: ƯCLN = 1 | **Đã làm** | "khuyên ở a: ƯCLN 1" ngắn gọn. Chưa dẫn lec03-s02-11. |
| s07-03: "hàng c thừa"; nhãn Δ trên biểu đồ | **Đã làm, một phần** | Có nhãn "Δ: 2/9 → 5/54" và chữ "hàng c thừa". Thiếu lý do "mỗi cột tổng 1". |
| s07-05: c = (1−β)/n; bước 21·(1) + 6·(2) | **Đã làm, tốt** | Lỗi thứ tự "c dùng trước khi tính" đã hết. |
| s07-05: thay dòng Trực quan bằng dạng khai triển; ghi độ dịch từng cột | **Chưa** | Dòng cũ vẫn mơ hồ. |
| s07-06: hình r¹ so với r* | **Chưa** | |
| s07-07: dòng đơn vị 1/405; "24/80"; ghi Δ₀ = 8/45 | **Đã làm, khá** | r*, r¹ và cách cộng nằm trên hình; "co thật 24/80" nằm trong kết luận. Thiếu u = 135; ‖r¹−r*‖₁ = 24/405 chưa có trong dòng lời giải. |
| s07-07: "β là cận cho mọi đồ thị" (lec03-s03-10); hiện dần | **Chưa** | |
| s07-09: nhãn dòng E | **Đã làm** | Dòng E in đậm, kèm "giữ bản ghi E cho δ". |
| s07-09: nhắc mô hình 8 và 4 byte | **Chưa** | |
| s07-11: vạch trục log; ghi chú bit/byte; bỏ dòng n = 4 | **Đã làm, tốt** | Cả ba đều làm; lỗi chạm chân trang hết. |
| s07-12: gợi ý dạng tổng quát | **Đã làm** | 8kn, min(kn, n+m) đã thay 32k, min(4k, 12). |
| s07-12: gợi ý hiện theo lượt bấm; nghĩa của 8 byte; nói rõ "so với cái gì" | **Chưa** | "So với công thức chi phí" vẫn không chỉ trang nào. |
| s07-13: vẽ (D, 0) ở k = 2; ghi q; gọi tên hàm | **Đã làm** | Nhưng sinh ra bẫy "số đầu của q trùng R" và chú thích "ô chéo" chưa đúng ý (mục 2h). |
| s07-13: tiêu đề cột "H = 12q", "H = 12n"; nối với lec03-s04-09, s05-05 | **Chưa** | |
| s07-00 và tiêu đề bài: ghi "(ôn mục k)"; chuyển mạch 7 lên trước Tổng kết | **Chưa** | |
| Gộp trang để bù | **Chưa** | Mạch vẫn 14 trang. |

---

## Lệch trình tự NT-DSFA-14

Mạch này không có thuật toán mới, nên không phải đi đủ vòng. Những điểm đã đúng quy tắc:
- không lặp lại ứng dụng;
- không có đoạn mã trên trang;
- mỗi bài đi từ đề → lời giải → kết luận;
- lời giải gọi đúng tên hàm: MỘT-VÒNG (s07-02), MỘT-VÒNG-DỊCH-CHUYỂN (s07-06), MAP-KHỐI và MỘT-VÒNG-THEO-HÀNG-KHỐI (s07-13).

Các chỗ còn lệch:

1. **Bài tập không nằm cuối mạch của nó.** Theo bảng ở lec03-s06-07:
   - 03.7 thuộc mục 2;
   - 03.9 thuộc mục 3;
   - 03.6 và 03.8 thuộc mục 4;
   - 03.12(b) thuộc mục 5.

   Các bài này lại dồn vào mạch 7. Giữ mạch riêng là chấp nhận được, vì trần 72 trang. Nhưng khi đó tiêu đề mỗi bài phải ghi "(ôn mục k)", và hiện chưa có.
2. **Mạch 7 đứng sau Tổng kết và Tài liệu tham khảo** (lec03-s01-04). Thứ tự nên là bài tập → Tổng kết.
3. **Ví dụ chạy tay không hiện dần** ở lec03-s07-03, s07-05, s07-07, s07-09, s07-11. Gợi ý ở s07-12 cũng hiện cùng đề.
4. **Không nối lại tính chất đã chứng minh:**
   - s07-03 không dẫn lec03-s02-11.
   - s07-07 không dẫn lec03-s03-10 (định lý co) và lec03-s03-12 (hệ quả).
   - s07-13 không dẫn lec03-s04-09 và lec03-s05-05. Hàng k = 2 (88; 152; 96) trùng hệt bảng ở lec03-s05-05 mà không có câu nào nhắc.
5. **Chạy tay chưa gắn với mã giả** ở lec03-s07-06. Trang nói "theo bốn bước" nhưng không đánh số bước theo dòng 1–4 của MỘT-VÒNG-DỊCH-CHUYỂN.

---

## Đề xuất (theo mã trang, ưu tiên trước)

Mọi đề xuất dưới đây chỉ thêm hoặc thay chữ và hình trên trang có sẵn, **không thêm trang**.

### Ưu tiên 1: lấp các chỗ "không rút ra được"

**lec03-s07-13 (sửa bẫy q và R)**
- Dưới mỗi lưới, viết q theo **khối**, giống lec03-s05-04:
  - k = 1: "q = 4 (mỗi hàng 1 khóa)";
  - k = 2: "q = 2+2+2+2 (M₂₂: C, (D, 0))";
  - k = 4: "q = 8 cạnh + 4 ô 0".
- Bỏ dạng "7 + 1" vì nó trùng R.
- Phân biệt hai phép đếm bằng hình:
  - R giữ viền bo dọc (bản ghi = một cột trong một khối).
  - q thêm một gạch ngang màu khác ở mép phải mỗi khối, ngay hàng có chấm hoặc ô 0 (một khóa gửi đi).
- Ghi chú dưới hình: "R đếm theo cột (nguồn), q đếm theo hàng (khóa đích); ở đồ thị này hai số tình cờ bằng nhau."
- Đổi chú thích "ô chéo: cặp (i, 0)" thành: "ô 0: cặp (i, 0) ở khối chéo không gộp được, vì khối đó không có cạnh tới i."
- Đổi tiêu đề cột thành "H = 12q, k² khối" và "H = 12n, hàng khối".
- Thêm vào kết luận, hiện ở lượt bấm 3:
  - "k = 4: H = 144 = 12(n+m), như không Combine (lec03-s04-09)";
  - "k = 2: như lec03-s05-05";
  - "S_blocks(k=1) = 64 > S_adj = 48: bản ghi khối ghi thêm mã nguồn."

**lec03-s07-12**
- Mở rộng dòng "Nhắc lại" thành: "Nhắc lại: R: số bản ghi khối, mỗi bản ghi 8 byte (mã nguồn, bậc); mỗi đích 4 byte: S_blocks = 8R + 4m; k² tác vụ, mỗi tác vụ đọc n/k số 8 byte: 8kn; q: số khóa phân biệt, cộng qua tác vụ (lec03-s04-09)."
- Cho dòng Gợi ý hiện ở lượt bấm 1.
- Đổi "So với công thức chi phí" thành "So với bảng ở lec03-s05-05 và lec03-s05-10".

**lec03-s07-07**
- Thay dòng mở đầu bằng: "Lời giải: đơn vị 1/405: u = (135, 135, 135); ‖r⁰−r*‖₁ = 80/405, ‖r¹−r*‖₁ = 24/405; hai cận:".
- Sửa kết luận để trả lời câu "vì sao 0,3":
  - "Co thật 24/80 = 0,3: chia điểm trên đồ thị (b) tự co, Δ ở 03.7 giảm ×5/12 ≈ 0,4; nhân thêm β ≈ 0,8·0,4.
  - β là cận cho mọi đồ thị, đồ thị đường co đúng β (lec03-s03-10).
  - Cận hệ quả 288 còn lớn hơn 80: hệ quả dùng để dừng khi Δ_t nhỏ, không cần r* (lec03-s03-12)."
- Hiện dần theo bốn lượt bấm: cột 80 → cận co 64 → cột 24 → cận hệ quả 288.

**lec03-s07-05**
- **Thay** dòng "Trực quan" bằng dạng khai triển. Dạng này nối thẳng với biểu đồ ở s07-03:
  - "Trực quan. r* = 0,2·(r⁰ + 0,8 r¹ + 0,8² r² + …), với r^t của 03.7: PageRank là trung bình các vòng lặp, nặng ở vòng đầu, gần u = 1/3."
  - Câu này giải thích được cột b: r⁰_b = 0,333 cao hơn r*, còn r¹_b = 0,278 thấp hơn. Hai phần bù trừ nhau nên b gần như không đổi.
  - Kiểm với a: 0,2·0,333 + 0,16·0,278 + 0,128·0,231 + 0,512·0,231 ≈ 0,259 = 21/81.
- Ghi độ dịch trên mỗi cặp cột: a +0,028; b +0,001; c −0,030.
- Cho lời giải hiện dần: (1) → (2) → khử → r* và biểu đồ → Trực quan.

**lec03-s07-09**
- Thêm dòng "Nhắc lại (lec03-s04-02): số thực 8 byte; bậc, mã đích 4 byte; mã nguồn theo thứ tự, không lưu; m = tổng cột d_j: 8 và 7."
- Cho hai bảng và dòng S hiện theo ba lượt bấm.

**lec03-s07-03**
- Sửa thành "Hàng c thừa (mỗi cột tổng 1); kiểm: …".
- Thêm "(lec03-s02-11)" sau "hội tụ".
- Lượt bấm: hàng a → hàng b → tổng bằng 1 → kiểm hàng c → biểu đồ.

### Ưu tiên 2: hình cho lec03-s07-06

Bảng hiện trải hết bề ngang trang, mỗi cột thừa khoảng một nửa chỗ trống. Thu bảng còn khoảng 60% bề ngang. Bên phải đặt **ba thước số nằm ngang**, mỗi trang a, b, c một thước, đơn vị 1/405:
- Trên mỗi thước có ba dấu: u = 135 (chấm rỗng), r¹ (chấm đặc), r* (vạch đứng nét đứt).
- Mũi tên đi từ u tới r¹, kèm khoảng cách tới r* trước → sau:
  - a: 30 → 12;
  - b: 10 → 8, nhãn "vượt qua r*", vì 117 < 125 < 135;
  - c: 40 → 4.
- Chú thích dưới hình: "tổng 80 → 24: câu 3".

Hình này làm cầu nối cho câu 3 và cho sinh viên thấy mỗi trang co một tỷ lệ khác nhau.

Cũng trên trang này:
- Gắn số dòng mã giả: "dòng 1: δ", "dòng 3: c" ở dòng công thức; tiêu đề cột "dòng 2: z" và "dòng 4: r¹ = βz + c".
- Dòng "Trực quan" lặp lại lec03-s03-08, có thể bỏ để lấy chỗ cho hình.

### Ưu tiên 3: mạch dẫn dắt

- **lec03-s07-00:** đổi dòng từ khóa thành "Ôn mục 2 → 5: phép lặp (2) · PageRank, cận co (3) · lưu đồ thị: byte, bit (4) · chia khối (5)".
- **Tiêu đề từng bài:** thêm "(ôn mục k)".
- **lec03-s07-11:** thêm "⌈log₂10⁹⌉ = 30; m = 10¹⁰" vào dòng n = 10⁹. Đổi nhãn lưới thành "ρ = 1/2 > ngưỡng 1/4".
- **Vị trí mạch:** chuyển mạch 7 lên trước Tổng kết. Việc này không đổi số trang.

---

## Trần 72 trang (NT-DSFA-16)

- Mạch 1–6 có đúng 72 trang (13 + 13 + 14 + 12 + 12 + 8). Mạch 7 có 14 trang, nằm ngoài phần giảng.
- Mọi đề xuất trên đều sửa trên trang có sẵn, **không thêm trang**.
- Nếu muốn giảm số trang, cách gộp sạch nhất là đưa lec03-s07-08 vào lec03-s07-09:
  - bỏ hình đồ thị (b), vì sinh viên đã thấy ở s07-01, s07-02, s07-04;
  - giữ đồ thị (a) thu nhỏ bên trái;
  - hai bảng hiện theo lượt bấm.
- Không nên gộp s07-10 vào s07-11, vì s07-11 đã kín chỗ.

---

## Chấm điểm

Vòng sửa này cải thiện rõ trực quan hóa (s07-02, s07-03, s07-11, s07-13) và mạch dẫn dắt (tên hàm, Δ₀ rõ ràng). Nhưng mục Kể lại như sinh viên vẫn còn chỗ "không rút ra được" ở s07-00, s07-03, s07-05, s07-07, s07-09, s07-12 và s07-13, kèm bẫy mới về q và R. Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" chưa thể lên 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |
