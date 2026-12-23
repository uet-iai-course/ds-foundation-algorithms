# Nhận xét của Claude CLI (thay Codex): mạch 4 "Phát hiện liên kết rác: TrustRank", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d3e7583` cộng thay đổi chưa commit; 12 trang (lec04-s04-00, lec04-s04-01, lec04-s04-02, lec04-s04-03, lec04-s04-04, lec04-s04-05, lec04-s04-06, lec04-s04-07, lec04-s04-08, lec04-s04-09, lec04-s04-10, lec04-s04-11).
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Phát hiện liên kết rác: TrustRank" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/4

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec04-s04-00, lec04-s04-01, lec04-s04-02, lec04-s04-03, lec04-s04-04, lec04-s04-05, lec04-s04-06, lec04-s04-07, lec04-s04-08, lec04-s04-09, lec04-s04-10, lec04-s04-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec04-s04-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
## Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 1, chỉ một bình luận trên trang C cộng với hai trang hỗ trợ đã đẩy Y lên đầu PageRank (0,310, gấp 3 lần A). Phần này tìm hiểu vì sao cụm nâng được Y: một phần điểm từ ngoài bị khuếch đại qua vòng lặp, phần lớn còn lại đến từ dịch chuyển. Từ đó, phần này dựng một loại điểm mà cụm không tự nâng được: chỉ dịch chuyển về các trang đã có người kiểm (TrustRank). Mạch đi từ phân tích cụm (lec04-s04-01, -02), qua tính chất "trang không tới được thì có điểm 0" (-03), tới định nghĩa, mã giả, chạy tay, chi phí (-04 → -08). Cuối mạch là kết quả: Y rơi từ 0,310 xuống 0,146, nhưng một ngưỡng TrustRank đủ bắt Y cũng bắt nhầm A và C (-09, -10). Chỗ hạn chế này mở đường cho mạch 5.

### 2. Các phương pháp và thuật toán

**Phân tích cụm dạng đơn giản (lec04-s04-01, -02)**
- *Ý tưởng:* viết phương trình điểm cho trang đích và trang hỗ trợ rồi giải ra y, để xem điểm của Y đến từ đâu.
- *Kể bằng lời:* Y nhận ba dòng điểm: điểm từ các trang ngoài trỏ vào, điểm do các trang hỗ trợ trả về, và phần dịch chuyển đều. Mỗi trang hỗ trợ nhận một phần điểm của Y cộng phần dịch chuyển của riêng nó, rồi trả hết về Y. Điểm đi một vòng Y → P → Y thì còn lại β² = 0,64. Cộng dồn các vòng, điểm từ ngoài được nhân 25/9. Phần dịch chuyển rơi vào các trang hỗ trợ tăng theo m, nên càng tạo nhiều trang hỗ trợ thì Y càng cao.
- *Vì sao giải được vấn đề:* nó chỉ ra mục tiêu cần nhắm. Hai phần ba điểm của Y (0,206 trên 0,310) đến từ dịch chuyển, nên phải cắt được dịch chuyển vào cụm.
- **Không rút ra được từ trang chiếu:**
  - (lec04-s04-02) Số x = 38/1015 lấy từ đâu. Phép tính (4/5 · 1/2 · r*_C, với r*_C = 19/203) chỉ xuất hiện ở lec04-s04-09, tức là bảy trang sau.
  - (lec04-s04-02) Bước rút gọn từ (x + βmb + b)/(1−β²) về dạng ba số hạng. Sinh viên phải tự thấy b/(1−β) = 1/n thì mới ra β/(1+β)·m/n.
  - (lec04-s04-01) Bước thế p vào: βm·p = β²y + βmb không được viết ra.

**Tính chất "không tới được thì có điểm 0" (lec04-s04-03)**
- *Ý tưởng:* điểm chỉ sống ở những nơi người lướt tới được từ chỗ mình dịch chuyển về.
- *Kể bằng lời:* nếu người lướt chỉ nhảy về B, D thì người đó chỉ đi lang thang trong vùng tới được từ B, D. Vùng này không có lối ra và không có nút cụt, nên tổng điểm 1 nằm trọn trong vùng. Mọi trang ngoài vùng có điểm 0.
- **Không rút ra được từ trang chiếu (lec04-s04-03):**
  - Lập luận vì sao vùng "giữ trọn tổng 1". Trang chỉ có một câu "Vùng không có lối ra và nhận mọi dịch chuyển", không có phép cân bằng khối lượng.
  - Hình trộn hai kịch bản. Mũi tên dịch chuyển chỉ vào B, D, nhưng thẻ trên Y lại ghi "dịch chuyển đều: 0,206". Sinh viên dễ hiểu nhầm rằng trong kịch bản này Y vẫn có 0,206.

**TrustRank (lec04-s04-04 → -06)**
- *Ý tưởng:* TrustRank là PageRank theo chủ đề với tập chủ đề là T, các trang tốt đã được người kiểm.
- *Kể bằng lời:*
  1. Lập phân phối dịch chuyển: mỗi trang trong T được 1/|T|, các trang khác được 0.
  2. Bắt đầu với điểm bằng chính phân phối đó.
  3. Mỗi vòng, mỗi trang chia β phần điểm của mình đều cho các trang nó trỏ tới. Điểm ở nút cụt chia đều cho mọi trang. Riêng các trang trong T được cộng thêm phần dịch chuyển (ở ví dụ là 1/10 mỗi trang).
  4. Đo tổng thay đổi và dừng khi nhỏ hơn τ.
  5. Trên hình chạy tay, "tin cậy" lan thêm một liên kết mỗi vòng: vòng 1 tới A, C; vòng 2 tới Y; vòng 3 tới P₁, P₂.
- *Vì sao giải được vấn đề:* các trang của cụm không nhận dịch chuyển nên mất số hạng (2) và (3). Thêm trang hỗ trợ không còn tác dụng; Y chỉ còn nhận điểm qua cửa C → Y.
- *Khác phương pháp trước:* so với PageRank, nơi dịch chuyển không còn là mọi trang. So với PageRank theo chủ đề, thuật toán giống hệt và được gọi lại nguyên hàm; chỉ khác ở mục đích (chống thao túng) và ở chỗ tập được chọn bằng kiểm tay.
- **Không rút ra được từ trang chiếu:**
  - (lec04-s04-08) "Hạt giống (seed set)" xuất hiện lần đầu, không nói đó chính là T. Cũng không có trang nào cho biết T được chọn thế nào.
  - (lec04-s04-07) Con số "Y vẫn được 0,120" không kiểm được. Trang cũng không nói rằng bỏ C → A là để biến C thành nút cụt.

**Đánh dấu theo ngưỡng (lec04-s04-10)**
- *Ý tưởng:* trang nào có TrustRank dưới ngưỡng thì bị nghi.
- *Kể bằng lời:* xếp các trang lên một trục điểm, kẻ một vạch ngưỡng, các trang bên trái vạch bị đánh dấu.
- **Không rút ra được từ trang chiếu (lec04-s04-10, lec04-s04-05):**
  - Ngưỡng 0,16 lấy từ đâu.
  - Bước đánh dấu thuộc thuật toán nào: mã giả ở lec04-s04-05 chỉ trả ρ. Đầu ra "thứ tự rà soát" mà lec04-s01-08 hứa không có bước nào làm ra.

### 3. Các công thức chính

- **x = Σ_{j∈J} β r*_j / d_j** (lec04-s04-01): mỗi trang ngoài j trỏ vào Y gửi cho Y β phần điểm của nó, chia đều theo số liên kết ra. Cộng trên mọi trang như vậy thì được tổng điểm từ ngoài vào Y.
- **p = βy/m + b**: mỗi trang hỗ trợ nhận một phần m của β·y cộng phần dịch chuyển b. **y = x + βmp + b**: Y nhận điểm từ ngoài, cộng β phần điểm của cả m trang hỗ trợ, cộng b. Cả hai rút ra được nhờ nhãn trên cạnh của hình.
- **y = (x + βmb + b)/(1−β²)**: cứ mỗi vòng Y → P → Y lại giữ β² điểm của chính Y, nên chuyển vế thì mẫu số là 1 − β².
- **Dạng ba số hạng** (lec04-s04-02):
  - (1) x/(1−β²) là điểm từ ngoài nhân hệ số khuếch đại 25/9, bằng tổng x + β²x + β⁴x + … (thanh gạch chéo chia khúc 0,037, 0,024, …).
  - (2) là dịch chuyển rơi vào các trang hỗ trợ rồi chảy về Y, tăng theo m/n.
  - (3) là dịch chuyển rơi thẳng vào Y.
  - Số liệu: 0,104 + 0,127 + 0,079 = 0,310. Đọc được từ thanh, trừ gốc của 38/1015 (đã nêu ở trên).
- **ρ = r*_{v_T}, (v_T)_i = 1/|T| hoặc 0** (lec04-s04-04): TrustRank là điểm cố định khi người lướt chỉ nhảy về T. Mỗi trang tin cậy nhận phần nhảy như nhau.
- **n + K(5n+ℓ); 16n byte** (lec04-s04-08): n phép toán để lập v_T, cộng K vòng của PageRank theo chủ đề. Rút ra được nhờ mạch 2.
- **y_ρ = x_ρ/(1−β²)** (lec04-s04-09): gạch bỏ (2) và (3) vì Y và P_k không nhận dịch chuyển; còn lại điểm từ ngoài nhân 25/9.
  - x_ρ = 0,052 lớn hơn x = 0,037: rút ra được.
  - **Không rút ra được từ trang chiếu (lec04-s04-09):** ký hiệu b_Y, b_{P_k} chưa định nghĩa (trước đó b là một số chung). Trang cũng không nói vì sao x_ρ > x lại đáng chú ý: TrustRank làm cửa C → Y chuyển *nhiều hơn*, không chặn liên kết rác.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán, ví dụ | lec04-s01-08, -09 (mạch 1); lec04-s04-00 chỉ nhắc một câu | Đạt. Nhưng đầu ra "thứ tự rà soát" bị bỏ rơi trong mạch |
| Ứng dụng | lec04-s01-12 (một lần, ở mạch 1) | Đạt quy tắc, không lặp lại |
| Tính chất (có chứng minh) | -01, -02 (giải đủ); -03 (chứng minh một câu) | Thiếu chứng minh ở -03 |
| Ý tưởng | -04 (viết thành "Định nghĩa"; ý tưởng chỉ nằm trong hình: "mất (2), (3)") | Lệch nhẹ: không có câu ý tưởng bằng chữ |
| Mã giả | -05: gọi lại PAGERANK-THEO-CHỦ-ĐỀ | Lệch: bước lập v_T không có tên hàm; thiếu kiểm T ≠ ∅ (dù -07 nhắc); thiếu bước đánh dấu hoặc xếp thứ tự rà soát |
| Chạy tay ngay sau, hiện dần | -06, sáu lượt bấm | Đạt |
| Cài đặt | -07 | Mỏng (2 ý); ý nút cụt thực chất là phản ví dụ của điều kiện ở -03; không có ý chọn T |
| Đánh giá | -08 | Lệch: bất biến chỉ có trong ngoặc, thiếu "cách giữ" (khởi tạo, duy trì, kết thúc); thiếu trường hợp trung bình ("ví dụ 74" không phải trung bình) |
| Đánh giá chất lượng đầu ra | -09, -10 | Lệch vị trí và tên: mệnh đề bảo đảm (thêm m không tăng y_ρ) đứng *sau* trang "Đánh giá" nên trông như một mục mới; nên gắn nhãn là phần của đánh giá |
| Cải tiến | mạch 5 (Khối lượng rác); -10 làm cầu nối | Đạt (ngoài phạm vi chấm) |
| Bài tập cuối mạch | -11 | Đạt về vị trí; mặt trang trơ, không hình |

---

## Vấn đề và đề xuất theo trang (ưu tiên giảm dần)

**1. lec04-s04-03: thêm chứng minh một dòng, tách hai kịch bản**
- Thêm dưới mệnh đề, đúng một dòng: "Gọi R là tổng điểm của vùng. Không lối ra, không nút cụt nên R giữ β·R; vùng nhận cả phần dịch chuyển (1−β). Vậy R = βR + (1−β), suy ra R = 1; ngoài vùng còn 1 − R = 0."
- Đổi thẻ trên Y thành hai dòng:
  - "Dịch chuyển đều (PageRank): Y vẫn 0,206 dù bỏ cạnh."
  - "Dịch chuyển về B, D: Y = 0."
- Như vậy sinh viên thấy rõ đây là lý do phải đổi nơi dịch chuyển.

**2. lec04-s04-05: mã giả đủ bước, đủ tên hàm**
- Tách bước lập phân phối thành hàm có tên, LẬP-PHÂN-PHỐI-TIN-CẬY(T, n), có dòng "nếu T = ∅: báo lỗi" (đồng bộ với lec04-s04-07).
- Thêm một hàm phụ ngắn ĐÁNH-DẤU(ρ, θ): trả các trang có ρ_i < θ, xếp ρ tăng dần. Đây chính là "thứ tự rà soát" mà lec04-s01-08 hứa. Lec04-s04-10 khi đó trở thành ví dụ chạy hàm này với θ = 0,16.
- Không cần thêm trang: mã giả hiện chỉ có 6 dòng.

**3. lec04-s04-02: nối số và hiện dần**
- Dưới khúc "x: 0,037" thêm chú thích nhỏ: "= 4/5 · 1/2 · r*_C, r*_C = 19/203 (mạch 1)".
- Thêm một dòng nhỏ cạnh (2), (3): "b/(1−β) = 1/n nên βmb/(1−β²) = β/(1+β) · m/n".
- Cho thanh hiện dần theo bốn lượt bấm:
  - bấm 1: đoạn (1) với các khúc và cung "giữ β²";
  - bấm 2: đoạn (2), nhãn "tăng theo m";
  - bấm 3: đoạn (3) và ngoặc "dịch chuyển: 0,206";
  - bấm 4: thanh A 0,103.

**4. lec04-s04-01: viết bước thế**
- Giữa hai khối công thức thêm một dòng tô màu: "βm · p = βm(βy/m + b) = β²y + βmb". Màu xanh lá cho m, cam cho b, như hiện có.
- Chính dòng này giải thích nhãn "giữ β² = 0,64" trên hình.

**5. lec04-s04-07: cài đặt có hình, có số kiểm được**
- Ý nút cụt: thêm hình nhỏ đồ thị bảy trang, bỏ C → Y và C → A, C viền nét đứt (cụt). Từ C có bảy mũi tên chấm rải "β·ρ_C/7" vào mọi trang, kể cả Y, P₁, P₂.
- Thêm công thức theo khung của lec04-s04-01 (thay b bằng βρ_C/7, x = 0): "Y = (52/63)·ρ_C ≈ 0,120". Sinh viên tự kiểm được và thấy rõ đây là chỗ hỏng của điều kiện "không nút cụt" ở -03.
- Thêm một câu về lựa chọn thiết kế: "Bù theo v_T thì Y = 0, nhưng phải sửa hàm PageRank theo chủ đề; bài giảng giữ chia đều để gọi lại nguyên hàm."
- Thêm ý thứ ba, **chọn T**: lấy các trang PageRank cao rồi kiểm tay, hoặc lấy các miền do tổ chức kiểm soát. (Không nhắc lại ý "trang có bình luận không vào T", vì lec04-s05-06 đã nói.)

**6. lec04-s04-08: đánh giá đủ ba mặt**
- Bất biến viết thành ba vế:
  - khởi tạo: ρ⁰ = v_T là phân phối;
  - duy trì: F_{v_T} giữ phân phối (lec04-s02-02);
  - kết thúc: Δ ≤ τ cho sai số ≤ 4τ.
- Hàng "Số vòng" ghi đủ tốt nhất / thường gặp / xấu nhất. Giải thích vì sao ví dụ cần 74 vòng, gần mức xấu nhất 86, trong khi đồ thị bốn trang chỉ cần 21: cụm Y ↔ P là chu trình hai bước, nên dao động trong cụm chỉ tắt theo β mỗi vòng. (Đây là nhận xét đề xuất; tác giả nên tự kiểm trước khi đưa lên trang.)
- Đổi hàng "Người kiểm: xem hết hạt giống" thành "Người kiểm: |T| trang (tập T, seed set); không phụ thuộc m". Đây là điểm mạnh cốt lõi so với lec04-s01-08 ("người kiểm xem ít trang; cụm lớn tùy ý"), hiện đang bị chôn.

**7. lec04-s04-09: định nghĩa ký hiệu, chỉ ra hệ quả**
- Đặt lại tiêu đề "Đánh giá: TrustRank của trang đích" để khớp bước đánh giá.
- Thêm "x_ρ: như x, thay r* bằng ρ" và "b_Y = b_{P_k} = 0 vì (v_T) bằng 0 trên cụm".
- Cạnh dòng "x < x_ρ" thêm nhãn: "TrustRank không chặn cửa C → Y, chỉ chặn phần cụm tự tạo". Điều này giải thích sẵn vì sao Y (0,146) vẫn ngang A ở trang sau.

**8. lec04-s04-10: ngưỡng có nguồn gốc**
- Thay "ngưỡng 0,16" bằng "mọi ngưỡng > 0,146 (bắt được Y) đều > 0,145 (A)", hoặc ghi rõ 0,16 chỉ là một giá trị minh họa.
- Ở lời giải (b), thêm "D → Y phá giả thiết cách ly gần đúng". Câu này nối lại với giả thiết ở lec04-s04-04.

**9. lec04-s04-06: một ô tính mẫu**
- Thêm chú thích cho một ô: "Y ở vòng 2 = 4/5 · 1/2 · C¹ = 4/5 · 1/2 · 1/5 = 2/25", như mạch 2 đã làm với z_A.
- Đổi "một liên kết mỗi vòng" thành "tin cậy đi xa thêm một liên kết mỗi vòng: A, C → Y → P".
- Tùy chọn: ghi "C = B − 1/10 ở mọi vòng (C nhận đúng như B, trừ phần dịch chuyển)". Đây là một nhận xét giúp kiểm bảng.

**10. lec04-s04-04: câu ý tưởng bằng chữ**
- Thêm một dòng "Ý tưởng: chỉ nhảy về T, nên cụm mất (2), (3); theo lec04-s04-03, nếu bỏ C → Y thì cụm về 0."

**11. lec04-s04-11: bài tập có hình**
- Thêm hình thu nhỏ đồ thị bốn trang, B viền đôi, v_T = (0, 1, 0, 0).
- Thêm gợi ý kiểm: tổng bằng 1, so với S = {B, D} ở lec04-s02-01.
- Nói rõ kết quả sẽ dùng lại ở Bài tập 04.4 (lec04-s05-07).

---

## Ngân sách trang (NT-DSFA-16)

- Đếm theo `cac-mach-khac.md`, phần giảng (mạch 1–7) có 12 + 11 + 9 + 12 + 8 + 12 + 7 = **71 trang**; tôi không tính mạch 8 vì đó là bài tập trên lớp. Như vậy chỉ còn dư 1 trang.
- Mọi đề xuất trên đều **sửa trong trang, không thêm trang**: mạch 4 giữ 12 trang, net 0.
- Nếu tác giả muốn có riêng một trang "chọn T", nên lấy chỗ bằng cách **gộp lec04-s04-09 và lec04-s04-10** thành một trang: câu hỏi hiện trước, lời giải và trục số hiện ở lượt bấm sau, giống cách lec04-s05-04 đang làm.
- Lưu ý ngoài phạm vi chấm: trục ngưỡng ở lec04-s04-10 gần trùng câu mở đầu của lec04-s05-01 và trục trên của lec04-s05-05. Tác giả nên kiểm chỗ trùng này khi cân đối ngân sách.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
