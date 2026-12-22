# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `b114f16` cộng thay đổi chưa commit; 14 trang (lec13-s07-00, lec13-s07-01, lec13-s07-02, lec13-s07-03, lec13-s07-04, lec13-s07-05, lec13-s07-06, lec13-s07-07, lec13-s07-08, lec13-s07-09, lec13-s07-10, lec13-s07-11, lec13-s07-12, lec13-s07-13).
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 6,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/7

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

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
# Báo cáo góp ý: Mạch 7 “Bài tập trên lớp” (lec13-s07-00 … lec13-s07-13)

Tôi đã đọc 14 ảnh theo thứ tự, đối chiếu công thức trong `mach.md` và tra những gì sinh viên đã học trong `cac-mach-khac.md`. Tôi tính lại mọi con số trên trang (53 010 s; 6 510 s; 500,04 và 506,04 s; 201 800 và 201 500; 14 500 và 10 054; 7 012; 47 300, 8 300, 6 800; bảng M = 3…8; hàng M = 30). Tất cả đều đúng. Vấn đề của mạch không nằm ở số liệu. Nó nằm ở chỗ trang không nói vì sao có các công thức, và ở cách sắp xếp và trình bày.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Phần này đem các công thức chi phí đã học (sắp xếp–trộn, lô b_b, kết nối theo khối, kết nối trộn, kết nối băm) áp vào số liệu lớn. Mục đích là trả lời câu hỏi: chọn tham số hay thuật toán chỉ bằng cách đếm số lần truyền thì có đúng không, hay phải tính thời gian, vì tỉ lệ t_S/t_T của thiết bị quyết định kết quả. Mạch đi qua các bước sau:
- sắp 40 GB trên đĩa từ: b_b = 1 so với b_b = 100, lô lớn nhanh gấp 8 lần;
- cùng phép sắp đó trên flash: kết quả đảo, b_b = 1 nhanh hơn;
- ba chiến lược kết nối r₁ ⋈ r₂ theo M;
- so theo số lần truyền: băm thắng khi M ≤ 201;
- so theo thời gian: theo khối luôn thắng;
- kiểm tra ở M = 30 và rút kết luận về đĩa từ và flash.

**Giới hạn:** ý đồ trên chỉ ghép lại được khi đọc **trang cuối** (s07-13). Trang mở đầu s07-00 chỉ có ba cụm từ khóa (“định vị đắt · định vị rẻ · lần truyền hay thời gian”). Câu hỏi trung tâm “đếm số lần truyền có chọn đúng không?” **không rút ra được từ trang chiếu lec13-s07-00** khi sinh viên mới bắt đầu. Ở lec13-s07-06 cũng không có câu nào cho biết vì sao bài 13.9 nối tiếp bài 13.7–13.8.

### 2. Từng phương pháp

**(A) Sắp xếp–trộn, b_b = 1, đĩa từ (s07-02)**
- *Ý tưởng:* bộ nhớ 10⁴ khối đủ để trộn cả 1 000 đoạn cùng lúc, nên chỉ cần tạo đoạn rồi trộn một lượt.
- *Các bước:* đọc liền 10⁴ khối, sắp trong bộ nhớ rồi ghi ra thành một đoạn, lặp lại 1 000 lần. Mỗi lần đọc hay ghi cả đoạn chỉ tốn một lần định vị. Sau đó mở cả 1 000 đoạn, mỗi đoạn giữ một khối trong bộ nhớ, lấy dần bản ghi nhỏ nhất. Khối của đoạn nào hết thì phải nhảy tới đoạn đó đọc khối kế, nên mỗi khối tốn một lần định vị.
- *Vì sao giải được:* K = 9 999 ≥ 1 000 đoạn.
- *Điểm rút ra:* định vị chiếm 94 % thời gian.
- **Không rút ra được từ trang chiếu (s07-02):**
  - vì sao lượt cuối tốn đúng b_r lần định vị: trang chỉ có nhãn “(2) lượt cuối”, sinh viên phải nhớ lại mạch 2;
  - 50 010 000 ms chính là S·t_S với t_S = 5 ms: t_S không có trong bảng, chỉ có t_T.

**(B) Sắp xếp–trộn với lô b_b = 100 (s07-03)**
- *Ý tưởng:* mỗi lần định vị đọc cả lô 100 khối, đổi lại số đường trộn giảm còn 99.
- *Các bước:* tạo đoạn giống như (A). Vì 99 < 1 000 nên cần lượt trộn trung gian: 1 000 đoạn gộp thành khoảng 11 đoạn, rồi đến lượt cuối. Mỗi lượt chỉ định vị 10⁵ lần thay vì 10⁷.
- *Vì sao nhanh hơn:* thêm một lượt làm tăng 2·10⁷ lần truyền, nhưng định vị giảm mạnh. Hình hai thanh cho thấy thanh định vị co lại.
- *Khác (A):* đổi “số đường trộn” lấy “số lần định vị”.
- **Không rút ra được từ trang chiếu (s07-03):**
  - các con số của sự đánh đổi (+2 000 s truyền, −48 500 s định vị). Trang flash s07-05 có nhãn kiểu này, trang đĩa từ thì không;
  - lượt trung gian biến 1 000 đoạn thành bao nhiêu đoạn: không có sơ đồ lượt.

**(C) Cùng phép sắp trên flash (s07-05)**
- *Ý tưởng:* trên flash, định vị chỉ đắt gấp đôi truyền, nên thêm một lượt để tiết kiệm định vị không còn có lợi.
- *Các bước:* giữ nguyên số lần truyền và định vị của (A), (B), chỉ thay t_T = 0,01 ms và t_S = 0,02 ms.
- *Kết quả:* lượt thêm tốn +200 s truyền, chỉ bớt được 194 s định vị, nên b_b = 1 nhanh hơn 6 s.
- *Khác (B):* cùng thuật toán, cùng số đếm, chỉ đổi tỉ lệ t_S/t_T (2 so với 50) mà kết luận đảo.
- Kể lại được đầy đủ từ trang này.

**(D) Kết nối theo khối (s07-07)**
- *Ý tưởng:* nạp M − 2 khối của quan hệ ngoài làm một nhóm, mỗi nhóm quét quan hệ trong đúng một lần.
- *Các bước:* chia quan hệ ngoài thành ℓ nhóm. Với mỗi nhóm: định vị một lần để nạp nhóm, định vị một lần để về đầu quan hệ trong, rồi đọc trọn quan hệ trong.
- *Ví dụ M = 8:* r₂ làm ngoài ít lần truyền hơn. Hình cho thấy nhóm cuối của r₁ chỉ có 2 khối nhưng vẫn phải quét trọn r₂, tức là phải quét r₂ thêm một lần.
- **Không rút ra được từ trang chiếu (s07-07):**
  - câu trả lời tổng quát “r₁ hay r₂ ngoài *theo M*”, dù đề bài s07-06 hỏi theo M. Trang chỉ xét M = 8; đến s07-13 sinh viên mới thấy ở M = 30 thì r₁ thắng;
  - quan hệ với “Hệ quả” ở mạch 4 (quan hệ ít khối hơn làm ngoài khi M − 2 chia hết b_r). M = 8 minh họa đúng điều kiện này bị vi phạm, nhưng trang không nói ra.

**(E) Kết nối trộn khi chưa sắp (s07-08)**
- *Ý tưởng:* sắp ngoài r₁ và r₂ theo C, ghi ra, rồi đi một lượt song song trên hai quan hệ đã sắp.
- *Các bước:* sắp r₁ bằng công thức mạch 2 (không tính lần ghi cuối), ghi r₁ đã sắp, làm tương tự với r₂, rồi trộn hai quan hệ, mỗi khối đọc một lần.
- *Khác (D):* không quét lại quan hệ trong nhiều lần, nhưng phải trả chi phí sắp.
- **Không rút ra được từ trang chiếu (s07-08):**
  - vì sao phải thêm dòng “ghi r₁ đã sắp”: công thức sắp đã bỏ lần ghi cuối, nay phải ghi lại vì bước trộn cần đọc;
  - vì sao bước trộn tốn 2 300 lần định vị: b_b = 1, đọc xen kẽ hai quan hệ;
  - **ô “Tổng” cột định vị để trống**, nên không kiểm được con số 10 054.

**(F) Kết nối băm, r₁ dựng (s07-09)**
- *Ý tưởng:* băm cả hai quan hệ bằng cùng một hàm thành n_h cặp phân hoạch; mỗi phân hoạch của r₁ phải vừa bộ nhớ để dựng bảng băm.
- *Các bước:* phân hoạch r₁ rồi r₂. Mỗi phân hoạch cần n_h khối ra cộng 1 khối vào; hình M = 28 / M = 29 cho thấy rõ “thiếu 2” và “vừa”. Sau đó với mỗi i: dựng bảng băm từ phân hoạch thứ i của r₁, dò bằng phân hoạch thứ i của r₂.
- *Khi M ≤ 28:* phải phân hoạch đệ quy.
- **Không rút ra được từ trang chiếu (s07-09):**
  - vì sao n_h = ⌈800/M⌉ (mỗi phân hoạch r₁ tối đa M khối);
  - vì sao “không đệ quy *khi và chỉ khi* M ≥ 29”: trang chỉ thử M = 28 và 29, không nói vế trái đơn điệu theo M;
  - **phân hoạch đệ quy là gì, vì sao q = ⌈log_{M−1}(800/M)⌉ và vì sao chi phí là 4 600q + 2 300.** Mạch 5 chỉ nêu tên “đệ quy” trong một hàng bảng (s05-14), chưa từng cho ý tưởng hay công thức.

**(G) So sánh theo số lần truyền (s07-11)**
- *Ý tưởng:* chia M thành ba miền; trên mỗi miền so chặn dưới của bên này với chặn trên của bên kia.
- *Các bước:* với M ≤ 28, ℓ₁ ≥ 31 nên theo khối tốn ≥ 47 300, còn băm ≤ 43 700. Với 29 ≤ M ≤ 201, ℓ₁ ≥ 5 nên theo khối ≥ 8 300, còn băm ≤ 7 012. Với M ≥ 202, ℓ₁ ≤ 4 nên theo khối ≤ 6 800, còn băm ≥ 6 900. Trục số minh họa tốt.
- **Không rút ra được từ trang chiếu (s07-11):** ô “6 900–7 012” vừa đóng vai chặn dưới (miền M ≥ 202) vừa đóng vai chặn trên (miền 29–201). Trang không nói 6 900 là chặn dưới vì mỗi khối ít nhất bị đọc, ghi, đọc lại.

**(H) So sánh theo thời gian (s07-12)**
- *Ý tưởng:* quy số đếm ra mili giây; theo khối thắng ở mọi M.
- **Không rút ra được từ trang chiếu (s07-12):**
  - *lý do* theo khối luôn thắng: băm với b_b = 1 có ít nhất 4 600 lần định vị, tức ≥ 18 400 ms, trong khi theo khối chỉ có 2ℓ₁ lần định vị;
  - thời gian của băm trên miền 9 ≤ M ≤ 28: bảng dừng ở M = 8;
  - 19 090 ms là chặn dưới, nhưng trang viết dấu “=”.

**(I) Kiểm tra M = 30 và kết luận (s07-13)**
- Bảng tổng hợp bốn cách và kết luận: theo số lần truyền thứ tự là băm < trộn < theo khối; theo thời gian thì gần như đảo ngược.
- **Không rút ra được từ trang chiếu (s07-13):** vế “flash (t_S = 2t_T): gần đúng”. Trang không có con số flash nào cho bài kết nối.

### 3. Các công thức chính

| Công thức (trang) | Từng thành phần đo gì, làm gì | Rút ra được từ trang? |
|---|---|---|
| b_r = 4·10¹⁰/(4·10³), M = 4·10⁷/(4·10³), D = ⌈b_r/M⌉, t_T = 4·10³/(4·10⁷) s (s07-02) | đổi GB, MB, MB/s ra số khối, số đoạn và thời gian truyền một khối | Có |
| p = 1 (K = 9 999 ≥ D) (s07-02) | số đường K đủ để trộn mọi đoạn nên chỉ cần một lượt | Có, nếu nhớ K = M − 1 |
| b = 2b_r + b_r (s07-02) | tạo đoạn đọc và ghi mỗi khối; lượt cuối chỉ đọc | Có, nhờ nhãn (1) và (2) |
| S = 2D + b_r (s07-02) | tạo đoạn: mỗi đoạn một lần định vị khi đọc, một khi ghi; lượt cuối: mỗi khối một lần | Chỉ phần nhãn. Lý do “mỗi khối một lần” không rút ra được (s07-02) |
| T = 3·10⁶ + 50 010 000 ms (s07-02) | thời gian = truyền·t_T + định vị·t_S | **Không rút ra được (s07-02)**: T chưa định nghĩa, t_S = 5 ms bị ẩn |
| K = ⌊10⁴/100⌋ − 1; p = 2 vì 99 < 1 000 ≤ 9 801 (s07-03) | lô 100 khối làm số đường còn 99; 99² = 9 801 đoạn đủ cho 2 lượt | Có, nhưng ý “9 801 = 99²” không được ghi ra |
| b = b_r(2p+1), S = 2D + ⌈b_r/b_b⌉(2p−1) (s07-03) | mỗi lượt đọc và ghi mọi khối; mỗi lượt trộn định vị một lần cho mỗi lô | Phải nhớ mạch 2–3; không ghi giải thích (s07-03) |
| t_S/t_T = 2 so với 50 (s07-05) | định vị đắt gấp bao nhiêu lần truyền; quyết định có đáng thêm lượt không | Có |
| ℓ = ⌈800/(M−2)⌉; 1 500ℓ₁ + 800; 2ℓ₁ (s07-07) | số nhóm; mỗi nhóm quét trọn r₂ cộng một lần đọc r₁; mỗi nhóm hai lần định vị | Có (800, 1 500 khối lấy từ hình) |
| p₁ = ⌈log_{M−1}(800/M)⌉ (s07-08) | số lượt trộn khi sắp r₁ | Có, theo mạch 6 |
| 1 600p₁ + 3 000p₂ + 6 900 (s07-08) | tổng truyền: sắp, ghi lại, trộn | Truyền có; **tổng định vị thiếu** (s07-08) |
| n_h = ⌈800/M⌉; n_h + 1 ≤ M (s07-09) | số phân hoạch để mỗi phân hoạch r₁ vừa M khối; n_h khối ra cộng 1 khối vào phải vừa bộ nhớ | Vế thứ hai có (nhờ hình); **vế n_h không** (s07-09) |
| ≤ 6 900 + 4⌈800/M⌉; ≤ 4 600 + 4⌈800/M⌉ (s07-09) | ba lượt qua 2 300 khối; mỗi phân hoạch có thể thêm khối lẻ | Có, nếu nhớ s05-13 |
| q = ⌈log_{M−1}(800/M)⌉; 4 600q + 2 300 (s07-09) | số lượt phân hoạch; mỗi lượt đọc và ghi cả hai quan hệ, cộng lượt dựng và dò | **Không rút ra được (s07-09)** |
| 158ℓ₁ + 80 ms; 19 090 ms (s07-12) | quy truyền và định vị ra ms | Có. Ý nghĩa “19 090 là chặn dưới” thì **không** (s07-12) |

---

## Đối chiếu với trình tự NT-DSFA-14

Mạch này là mạch bài tập, không đưa thuật toán mới. Vì vậy tôi áp trình tự ở mức từng bài: đề → ví dụ hay dự đoán → vai trò thực tế → nhắc tính chất và mô hình → ý tưởng lời giải → các bước hiện dần → đánh giá → cải tiến → bài tập. Các chỗ lệch:

1. **Không có lượt bấm nào trong cả mạch.** `mach.md` không có ⟨bấm k⟩. Các trang lời giải (s07-02, s07-03, s07-05, s07-07, s07-08, s07-09, s07-11, s07-12, s07-13) hiện toàn bộ bảng, công thức, hình và kết luận cùng lúc. Sinh viên không có lúc nào để tự tính trước khi thấy đáp số, trái quy tắc “số liệu và hình hiện dần”.
2. **Không có ứng dụng thực tế, tức vai trò trong hệ thống thật** (s07-00 đến s07-13). Mạch 1 có bảng PostgreSQL/MySQL, nhưng ở đây không liên hệ lại. Hai liên hệ tự nhiên:
   - bài 40 GB tương ứng với ORDER BY vượt `work_mem` trong PostgreSQL;
   - kết luận s07-13 về tỉ lệ t_S/t_T chính là lý do bộ tối ưu PostgreSQL có tham số `random_page_cost` (mặc định 4, thường hạ gần 1,1 cho SSD) so với `seq_page_cost` = 1.
3. **Không nhắc mô hình hay tính chất trước khi dùng.**
   - s07-02 và s07-03 dùng ngay K, p, công thức S của mạch 2–3;
   - s07-08 dùng công thức sắp kèm “ghi lại” mà không nói lý do;
   - s07-09 dùng công thức đệ quy chưa từng được dạy.
4. **Phân hoạch đệ quy, một thuật toán phụ, không đi “vòng rút gọn”** (ý tưởng, mã giả, độ phức tạp). Công thức q và 4 600q + 2 300 xuất hiện thẳng ở s07-09. Đây là chỗ lệch nặng nhất.
5. **Không có ý tưởng lời giải bằng lời.** Chẳng hạn “đếm theo pha: tạo đoạn → các lượt → lượt cuối” (s07-02) hay “so chặn dưới của bên này với chặn trên của bên kia trên từng miền M” (s07-11).
6. **Không có câu hỏi dự đoán.** Các mạch 2–5 đều có (“1, 2 hay 3?”, s02-05; “giảm gần nửa, không đổi hay tăng?”, s03-03). Mạch này đúng ra có hai câu dự đoán đắt giá nhất: “trên flash, b_b = 100 còn nhanh hơn không?” (s07-04) và “theo thời gian, băm có còn thắng không?” (s07-10).
7. **Đi từ tổng quát xuống cụ thể ở bài 13.9.** Công thức theo M ở s07-07 đến s07-12 đi trước, con số cụ thể M = 30 nằm ở cuối (s07-13). Mỗi câu lại dùng một M khác nhau: (a) M = 8, (b) M = 30, (c) M = 28 và 29. Sinh viên không theo dõi được một ví dụ xuyên suốt.
8. **Đánh giá thiếu chặt.**
   - s07-08 thiếu tổng định vị;
   - s07-11 dùng “6 900–7 012” với hai vai trò mà không nói;
   - s07-12 viết “= 19 090” cho một chặn dưới và bỏ trống miền 9 ≤ M ≤ 28;
   - s07-13 khẳng định về flash mà không có số.
9. **Không có cải tiến.** Ví dụ:
   - chọn b_b tối ưu cho từng thiết bị;
   - đưa thẳng lượt trộn cuối của phép sắp vào kết nối trộn, bỏ bước ghi rồi đọc lại;
   - so với kết quả mạch 5 về băm có b_b > 1.
10. **Không có bài tập hay câu hỏi khép mạch.** s07-13 kết thúc bằng kết luận, không có câu tự kiểm tra hay mở rộng.

---

## Vấn đề và đề xuất theo trang

### lec13-s07-00
- **Vấn đề:** ba cụm từ khóa chưa thành câu hỏi.
- **Đề xuất:** thêm một câu hỏi trung tâm: “Đếm số lần truyền có đủ để chọn b_b và chọn thuật toán kết nối không? Câu trả lời phụ thuộc thiết bị.” Kèm một dải nhỏ hai thanh: đĩa từ t_S/t_T = 50, flash t_S/t_T = 2.

### lec13-s07-01
- Thêm một khung “Nhắc lại mô hình”: T = b·t_T + S·t_S, K = ⌊M/b_b⌋ − 1, p = ⌈log_K D⌉, cùng hai công thức b và S. Ghi nguồn s02-10 và s03-02.
- Thêm câu dự đoán: “b_b = 100 nhanh hơn, chậm hơn, hay gần như bằng b_b = 1?”

### lec13-s07-02
- Thêm hàng t_S = 5 ms vào bảng. Viết T đầy đủ: T = 3·10⁷·0,1 + 10 002 000·5 ms.
- **Hiện dần 5 lượt:** (1) đổi đơn vị; (2) D, K, p; (3) b; (4) S; (5) T và tỉ lệ 94 %.
- **Hình đề xuất, sơ đồ lượt:** bên trái một dải “r: 10⁷ khối”; mũi tên “tạo đoạn” dẫn tới 1 000 ô “đoạn 10⁴ khối” với nhãn “2D = 2 000 lần định vị”; mũi tên “lượt cuối, trộn 1 000 đường” dẫn tới “ra” với nhãn “b_r = 10⁷ lần định vị, mỗi khối một lần”.

### lec13-s07-03
- Thêm sơ đồ lượt song song với s07-02: 1 000 đoạn → “lượt 1, trộn 99 đường” → 11 đoạn → “lượt cuối” → ra. Nhãn định vị mỗi lượt: “10⁵ lô”.
- Thêm vào hình hai thanh hai nhãn giống s07-05: “+2 000 s” (phần gạch chéo, truyền của lượt thêm) và “−48 500 s” (khung đứt, phần định vị bớt được). Hai trang khi đó song song hoàn toàn, sinh viên thấy ngay vì sao kết quả đảo.

### lec13-s07-04 và lec13-s07-05
- s07-04: thêm câu dự đoán trước lời giải.
- s07-05 đã tốt. Hiện dần theo thứ tự: t_T, t_S → hàng b_b = 1 → hàng b_b = 100 → hình → kết luận.
- **Cải tiến đề xuất (trang mới sau s07-05): chọn b_b tối ưu.** Áp quy tắc ở s06-04(c), “với mỗi p, lấy b_b lớn nhất”:
  - flash: b_b = 9 vẫn cho K = 1 110 ≥ 1 000, nên p = 1; S ≈ 1 113 112, thời gian ≈ 300 + 22,3 = **322 s** (so với 500 s);
  - đĩa từ: b_b = 303 cho K = 32, 32² ≥ 1 000, nên p = 2; S ≈ 101 012, thời gian ≈ 5 000 + 505 = **5 505 s** (so với 6 510 s).
  - **Hình:** hai đường thời gian theo b_b (trục log), một cho đĩa từ, một cho flash, đánh dấu cực tiểu tại 303 và 9.

### lec13-s07-06
- Thêm cột “Khối” vào bảng (800; 1 500), vì cả mạch dùng hai số này.
- Chọn M = 30 làm **ví dụ chạy xuyên suốt** và báo trước ngay tại đây.
- Thêm câu dự đoán “cách nào ít lần truyền nhất? nhanh nhất?”.

### lec13-s07-07
- Thêm hàng tính ở M = 30 (ℓ₁ = 29 → 44 300; ℓ₂ = 54 → 44 700) bên cạnh M = 8.
- Thêm câu trả lời tổng quát. Hai số hạng chính bằng nhau (800·1 500/(M−2)), nên r₁ ngoài thắng 700 lần truyền, trừ khi phép làm tròn ⌈800/(M−2)⌉ làm r₁ mất thêm một lần quét r₂ (1 500 khối).
- Nối lại với “Hệ quả” của s04-10: ở M = 8, M − 2 = 6 không chia hết 800, nên hệ quả không áp dụng. Hình hiện có (nhóm cuối 2 khối) minh họa đúng ý này.

### lec13-s07-08
- **Bổ sung ô Tổng định vị:** 2⌈800/M⌉ + 2⌈1 500/M⌉ + 1 600p₁ + 3 000p₂ + 2 300.
- Thêm chú thích: “công thức sắp bỏ lần ghi cuối; ở đây phải ghi vì bước trộn đọc lại”.
- **Hình đề xuất, sơ đồ ống dẫn:** hai nhánh song song “r₁ 800 → sắp (p₁ lượt) → r₁ đã sắp” và “r₂ 1 500 → sắp (p₂ lượt) → r₂ đã sắp” cùng đổ vào “trộn 2 300”. Trên mỗi mũi tên ghi số truyền và định vị ở M = 30.
- Cải tiến có thể nêu: nếu đủ bộ nhớ, đưa thẳng lượt cuối của hai phép sắp vào bước trộn, bớt 2·2 300 lần truyền.

### lec13-s07-09
- **Cần một trang trước trang này, hoặc lượt bấm đầu của nó: “Phân hoạch đệ quy, vòng rút gọn”.**
  - *Ý tưởng:* mỗi lượt chia mỗi phần thành M − 1 phần nhỏ, cho tới khi phần r₁ vừa M khối.
  - *Mã giả ngắn:* PHÂN-HOẠCH-ĐỆ-QUY(x, M): nếu b_x ≤ M thì trả x; ngược lại phân hoạch x thành M − 1 phần rồi gọi lại trên từng phần.
  - *Chi phí:* mỗi lượt đọc và ghi 2 300 khối, cộng một lượt dựng và dò.
- **Hình đề xuất, cây phân hoạch ở M = 28:** gốc “r₁ 800 khối”; tầng 1 có 27 nút “≈ 29,6 khối > 28”, tô đỏ; tầng 2 mỗi nút tách tiếp, nhãn “vừa”. Bên cạnh ghi q = 2. So với M = 29: tầng 1 có 28 nút “≈ 27,6 ≤ 29”, q = 1.
- Thêm một câu: “n_h = ⌈800/M⌉ vì mỗi phân hoạch r₁ tối đa M khối; vế ⌈800/M⌉ + 1 giảm theo M nên từ 29 trở lên đều vừa”.
- Ghi chú rằng công thức q ở hàng dưới cũng cho q = 1 khi M ≥ 29, tức hai hàng thống nhất.

### lec13-s07-10
- Thêm câu dự đoán: “băm ít lần truyền hơn khi M ≤ 201; theo thời gian thì sao?”

### lec13-s07-11
- Tách ô “6 900–7 012” thành hai chặn có tên: “≥ 6 900 (mỗi khối đọc, ghi, đọc lại)” và “≤ 7 012 (M = 29)”.
- **Hình đề xuất:** đồ thị số lần truyền theo M (trục log cả hai chiều), ba đường: theo khối r₁ ngoài, trộn, băm. Vạch đứng tại 29 và 202. Đường theo khối cắt đường băm tại 202.

### lec13-s07-12
- Sửa “= 19 090” thành “≥ 19 090 ms”.
- Thêm hàng “9 ≤ M ≤ 28: q ≥ 1 ⇒ băm ≥ 19 090 ms; theo khối ≤ 18 250 ms”.
- Thêm câu lý do: “băm với b_b = 1 có ít nhất 4 600 lần định vị = 18 400 ms, còn theo khối chỉ có 2ℓ₁ lần định vị”.
- **Hình đề xuất:** cùng trục M như s07-11 nhưng trục tung là ms; đường theo khối nằm dưới đường băm ở mọi M, không có điểm cắt. Đặt cạnh hình s07-11 để thấy “đếm truyền thì cắt, đếm thời gian thì không”.

### lec13-s07-13
- Hiện dần từng hàng.
- **Hình đề xuất:** bốn thanh chồng (định vị và truyền) cho (a) r₁, (a) r₂, (b), (c) ở M = 30, cùng phong cách s07-03. Bên cạnh là bốn thanh “chỉ số lần truyền”. Thứ tự hai cột gần như đảo nhau.
- **Thêm cột flash** để chứng minh vế “gần đúng”. Lấy t_T = 0,01 ms, t_S = 0,02 ms như bài 13.8:

  | Cách (M = 30) | Flash (ms) |
  |---|---|
  | (a) r₁ ngoài | ≈ 444,2 |
  | (a) r₂ ngoài | ≈ 449,2 |
  | (b) trộn | ≈ 346,1 |
  | (c) băm | ≤ 164,2 |

  Thứ tự trùng với thứ tự theo số lần truyền.
- Nêu rõ t_S/t_T = 40 (bài 13.9) và 50 (bài 13.7) để giải thích cách viết “≥ 40”.
- Thêm một câu hỏi khép mạch, ví dụ: “Với flash, M = 30, nên chọn thuật toán nào? Với đĩa từ, M = 400?”

---

## Đề xuất sắp lại mạch

1. s07-00: câu hỏi trung tâm.
2. Bài 13.7: đề kèm nhắc mô hình và dự đoán → lời giải b_b = 1 (hiện dần, sơ đồ lượt) → lời giải b_b = 100 (sơ đồ lượt, nhãn +/−).
3. Bài 13.8: dự đoán → lời giải → cải tiến chọn b_b tối ưu cho từng thiết bị.
4. Bài 13.9: đề kèm số khối và “M = 30 xuyên suốt” →
   - (a) có M = 30 và M = 8 cùng quy tắc chung;
   - (b) có tổng định vị và sơ đồ ống dẫn;
   - vòng rút gọn phân hoạch đệ quy, rồi (c);
   - bảng M = 30 (chuyển s07-13 lên đây);
   - (d1) với đồ thị số lần truyền;
   - (d2) với đồ thị thời gian và lý do.
5. Kết luận kèm cột flash, liên hệ `random_page_cost` của PostgreSQL, và câu hỏi khép mạch.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7 |
