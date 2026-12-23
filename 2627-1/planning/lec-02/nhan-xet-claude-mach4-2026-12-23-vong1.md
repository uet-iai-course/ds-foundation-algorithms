# Nhận xét của Claude CLI (thay Codex): mạch 4 "Nhân ma trận–véc-tơ theo hàng", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d3e7583` cộng thay đổi chưa commit; 8 trang (lec02-s04-00, lec02-s04-01, lec02-s04-02, lec02-s04-03, lec02-s04-04, lec02-s04-05, lec02-s04-06, lec02-s04-07).
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Nhân ma trận–véc-tơ theo hàng" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/4

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 8 trang của phần này, đúng thứ tự trình chiếu (lec02-s04-00, lec02-s04-01, lec02-s04-02, lec02-s04-03, lec02-s04-04, lec02-s04-05, lec02-s04-06, lec02-s04-07), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s04-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý: Mạch 4 — Nhân ma trận–véc-tơ theo hàng (lec02-s04-00 … lec02-s04-07)

## Kể lại như sinh viên

*(Đóng vai sinh viên đã học mạch 1–3, chỉ đọc 8 trang của mạch này.)*

### 1. Ý đồ của phần này

Ta cần tính y = Av khi các bản ghi (i, j, a_ij) của A nằm rải trên nhiều máy. Bản ghi của cùng một hàng có thể nằm ở nhiều máy, giống các lần gặp một từ nằm ở nhiều văn bản. Mỗi y_i là một tổng, nên phải chọn khóa để mọi số hạng của y_i về cùng một reducer (lec02-s04-00, lec02-s04-01). Phần này đi theo thứ tự: so y_i với số đếm c(w) của đếm từ → chọn khóa hàng thay cho khóa cột hay khóa (i, j) → mã giả → chạy tay trên ma trận 4×4 → chứng minh đúng bằng bất biến → tính lượng đọc I và lượng gửi H → bài tập ma trận chữ nhật.

Vì sao phải làm thế này thì trang chỉ nói "bản ghi rải ở nhiều máy". Lý do lớn hơn (A vượt bộ nhớ, PageRank) tôi nhớ từ lec02-s01-11, mạch này không nhắc lại. Theo quy tắc ứng dụng chỉ nêu một lần nên việc không nhắc lại là chấp nhận được.

### 2. Các phương pháp xuất hiện

**(a) Khóa cột (bị loại, lec02-s04-02)**
- Ý tưởng: gom các tích theo cột j.
- Cách làm: mọi tích a_ij·v_j của cột 4 về một chỗ và cộng lại, được 4 + 0 + 4 + 8 = 16.
- Vì sao hỏng: 16 lấy số hạng của bốn hàng khác nhau, nên không phải y_4 hay bất kỳ y_i nào.

**(b) Khóa (i, j) (bị loại, lec02-s04-02)**
- Ý tưởng: mỗi ô một khóa.
- Vì sao hỏng: mỗi reducer chỉ nhận một tích, "không cộng gì", nên không ra tổng của hàng.
- Hình không vẽ trường hợp này, nhưng chữ trên trang đủ để tôi hiểu.

**(c) Khóa hàng, tức NHÂN-MA-TRẬN-VÉC-TƠ cùng MAP-TÍCH và REDUCE-CỘNG (lec02-s04-02 → lec02-s04-04)**
- Ý tưởng: mỗi tích a_ij·v_j mang khóa i, nên mọi số hạng của y_i về cùng một reducer để cộng.
- Các bước:
  1. Mỗi tác vụ Map, ở lần gọi đầu, đọc cả véc-tơ v vào bộ nhớ.
  2. Với mỗi bản ghi (i, j, a_ij), tác vụ nhân a_ij với v_j và phát cặp (hàng i, tích).
  3. Combine trong tác vụ cộng các tích cùng hàng. Ví dụ: tác vụ A21 gửi (4, 3) thay cho hai cặp 1 và 2.
  4. Hệ thống gửi các cặp theo khóa hàng. Hàng 4 nhận danh sách [3, 8].
  5. Reduce cộng danh sách: 3 + 8 = 11.
  6. Chương trình chính tạo véc-tơ toàn số 0, rồi ghi tổng của mỗi hàng vào đúng vị trí. Hàng không có bản ghi nào giữ giá trị 0.
- Vì sao giải được: mỗi bản ghi góp vào đúng một y_i (lec02-s04-01), và mọi số hạng của y_i mang cùng khóa i. Vì vậy chúng gặp nhau ở một reducer, cộng theo thứ tự nào cũng được.
- Khác đếm từ ở chỗ:
  - Số hạng cần thêm v_j, là dữ liệu nằm ngoài X, nên mỗi tác vụ Map phải giữ một bản sao v. Lượng đọc vì thế có thêm phần mN.
  - Giá trị gửi đi là tích chứ không phải số 1.

**Những chỗ tôi không kể lại được:**
- **Vì sao phép nhân đặt ở Map, không để reducer nhận (j, a_ij) rồi tự đọc v:** không rút ra được từ trang chiếu (lec02-s04-02). Trang chỉ nói "phần nào cũng có thể chứa mọi cột: Map đọc cả v", mà không nói vì sao phải nhân trước khi gửi.
- **Câu "giữ v dạng bảng j ↦ v_j, nên bảng một đoạn v vẫn dùng được":** không rút ra được từ trang chiếu (lec02-s04-03). Ở đây chưa có chỗ nào chỉ dùng "một đoạn v", nên tôi không hiểu câu này để làm gì.
- **Khi nào xảy ra "hàng vắng":** không rút ra được từ trang chiếu (lec02-s04-03, lec02-s04-04). Ví dụ lưu cả các số 0 thành bản ghi (16 bản ghi) và trang ghi "không hàng nào vắng", nên dòng 2 của mã giả không bao giờ được dùng.
- **Combine nằm ở đâu trong lời gọi:** mã giả gọi CÔNG-VIỆC-MAPREDUCE (bản không Combine của mạch 2). Combine chỉ xuất hiện trong chú thích, trong khi ví dụ chạy có Combine (lec02-s04-03). Tôi đoán được, nhưng trang không cho thấy.
- **Điều gì quyết định trường hợp tốt nhất, ví dụ hay xấu nhất:** không rút ra được từ trang chiếu (lec02-s04-06). Hình cho ba cách chia (theo hàng, theo khối, theo cột) nhưng không nói cách chia đến từ đâu, chẳng hạn bản ghi của X sắp theo hàng hay theo cột.
- **"8 số không dùng" là 8 số nào:** lec02-s04-06 gạch chéo toàn bộ đoạn "bản sao v" (16 số) nhưng nhãn ghi 8. Tôi phải tự suy ra rằng ở cách chia khối, mỗi tác vụ đọc 4 số của v nhưng chỉ dùng 2.
- **Thời gian chạy theo pha (mô hình T_P của mạch 2), tải của reducer, lệch tải khi một hàng rất dày:** không rút ra được từ trang chiếu (lec02-s04-06 chỉ ghi "n phép nhân").
- **Giả thiết "v vừa bộ nhớ" có đứng được với bài toán thật không:** không rút ra được từ trang chiếu. Không trang nào đặt giả thiết này cạnh con số N ≈ 10¹² và cũng không trỏ sang mạch 5.

### 3. Các công thức chính

- **y_i = Σ_j a_ij·v_j (lec02-s04-01):**
  - y_i là thành phần thứ i của kết quả.
  - Mỗi số hạng là phần tử của A ở hàng i, cột j, nhân với thành phần thứ j của v.
  - Tổng chạy qua mọi cột j, còn chỉ số hàng i đứng yên. Vì vậy i chính là khóa.
  - Tôi kể được ý này. Tuy vậy bảng dễ gây nhầm: ở cột c(w), chữ i là chỉ số được cộng dồn; ở cột y_i, chữ i lại là khóa. Cùng một chữ mà vai trò đổi ngược.
- **Dòng "số hạng cần: d_i | a_ij, v_j" (lec02-s04-01):** tôi chỉ đoán được ý là số hạng của đếm từ chỉ cần một bản ghi, còn số hạng ở đây cần thêm v_j. Trang không nói ra hệ quả của điều đó.
- **I = n + mN (lec02-s04-06):**
  - n là số bản ghi đọc vào; mỗi bản ghi đọc một lần.
  - mN là phần mỗi tác vụ Map đọc trọn v gồm N số; m tác vụ cho m bản sao.
  - Với m = 4: 16 + 16 = 32, một nửa là bản sao v.
  - Tôi kể được I đo gì. Nhưng không rút ra được từ trang chiếu I dùng để làm gì tiếp: trang không tính chi phí C = I + H của mạch 1 và cũng không so I với H.
- **H khi có Combine, "cộng số hàng mỗi phần chạm tới" (lec02-s04-06):**
  - Mỗi phần gửi một cặp cho mỗi hàng nó có bản ghi.
  - Cách chia theo hàng cho 4 phần × 1 hàng = 4; theo khối cho 4 × 2 = 8; theo cột cho 4 × 4 = 16.
  - Tôi kể được từ hình. Trang không ghi H = n khi không có Combine; chỉ có nhãn "như không Combine" và "16 → 8" ở lec02-s04-04.
- **Chuỗi y_4: 1 + 2 + 0 + 8 → (Combine) 3 + 8 → (Reduce) 11 (lec02-s04-05):** kể được. Đây là chỗ nối ví dụ với bất biến tốt nhất của mạch.
- **I = n + mN₂ (lec02-s04-07):** kể được: v giờ dài N₂, nên mỗi bản sao có N₂ số.

---

## Kiểm tra trình tự trình bày (NT-DSFA-14)

| Bước chuẩn | Trang | Hiện trạng | Lệch? |
|---|---|---|---|
| Bài toán | lec02-s04-01 | Nhắc lại y_i như một tổng theo khóa, đặt song song với c(w); đầu vào và đầu ra chính thức nằm ở lec02-s04-03 | Không (đã nêu ở lec02-s01-09) |
| Ví dụ | lec02-s04-02 | Dùng lại ma trận 4×4 và v = (1, 2, 3, 4) của lec02-s01-09 | Không |
| Ứng dụng | — | Không nhắc lại, đúng quy tắc "một lần ở mạch 1" | Không. Nhưng xem mục 9 bên dưới: thiếu liên hệ giữa giả thiết và con số thật |
| Tính chất của bài toán | lec02-s04-01 | "Mỗi bản ghi góp vào đúng một y_i" | Lệch nhẹ: nêu ra mà không rút hệ quả (Combine dùng được; H ≤ n; khác nhân hai ma trận, nơi mỗi phần tử góp vào N ô) |
| Ý tưởng | lec02-s04-02 | Khóa hàng; Map đọc cả v | Lệch nhẹ: thiếu lý do nhân ở Map |
| Mã giả đủ bước, hàm con có tên, gọi lại | lec02-s04-03 | NHÂN-MA-TRẬN-VÉC-TƠ, MAP-TÍCH; gọi lại CÔNG-VIỆC-MAPREDUCE, REDUCE-CỘNG | **Lệch:** Combine chỉ có trong chú thích, không có trong lời gọi; mạch 5 thì gọi tường minh CHẠY-MAP-CÓ-COMBINE |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | lec02-s04-04 | Đúng vị trí; 6 lượt bấm theo từng khối | Lệch nhẹ: ma trận bên phải không sáng theo lượt bấm; không dẫn chiếu dòng mã giả; kết quả Map và Combine hiện cùng một lượt |
| Cài đặt (điểm cần lưu ý) | — | Chỉ có một dòng "Lưu ý" ở lec02-s04-03, và dòng đó nói trước chuyện của mạch 5 | **Thiếu bước** |
| Đánh giá: bất biến và cách giữ | lec02-s04-05 | Có bảng Bước / Lý do và chuỗi y_4 | Không |
| Đánh giá: thời gian, bộ nhớ | lec02-s04-06 | Chỉ "n phép nhân" và "bộ nhớ N mỗi tác vụ" | **Lệch:** không có thời gian theo pha, không có bộ nhớ và tải của Reduce, không có lệch tải |
| Đánh giá: tốt nhất, xấu nhất, trung bình | lec02-s04-06 | Có tốt nhất và xấu nhất của H theo cách chia | **Lệch:** không có trường hợp trung bình; không nói yếu tố nào quyết định trường hợp |
| Cải tiến | — | Không có, và không có câu nối sang mạch 5 | **Lệch:** mạch kết thúc mà không nêu vấn đề còn lại (v vượt bộ nhớ, đọc thừa v) |
| Bài tập cuối mạch | lec02-s04-07 | Có | Lệch nhẹ: lời giải hiện cùng lúc với câu hỏi; không có mã bài tập (s08-06 ghi mục 4 có 02.2 trên lớp) |

---

## Vấn đề và đề xuất theo trang

### lec02-s04-01 — Bảng so sánh c(w) và y_i
- **Vấn đề:** chữ i đổi vai giữa hai cột. Ở đếm từ, i là chỉ số được cộng; ở nhân ma trận, i là khóa. Dòng "số hạng cần" quá ngắn để sinh viên hiểu đây là khác biệt cốt lõi.
- **Đề xuất:**
  - Tô màu theo vai trò. Màu cam cho "chỉ số của đầu ra = khóa": w ở cột trái, i ở cột phải. Màu xanh cho "chỉ số được cộng": i ở cột trái, j ở cột phải.
  - Đổi tên dòng "số hạng cần" thành "số hạng lấy từ", với hai ô "một bản ghi d_i" và "bản ghi a_ij **và** v_j (ngoài X)". Tô đậm v_j vì nó dẫn thẳng tới tiêu đề của lec02-s04-02.

### lec02-s04-02 — Lời giải và ý tưởng
- **Vấn đề 1:** nhãn A21 và A22 nằm ở hàng 3. Hàng 4 có viền đậm riêng, nhìn như vùng thứ năm nằm ngoài khối. Sinh viên có thể hiểu A21 chỉ gồm hàng 3.
- **Vấn đề 2:** mô tả hình trong `mach.md` ghi "1, 2 gộp thành 3; 0, 8 gộp thành 8". Ảnh không có hai số 3 và 8; mũi tên đi thẳng từ "1, 2" và "0, 8" tới "khóa 4: 11". Ảnh và mô tả lệch nhau.
- **Vấn đề 3:** trang không có lý do để nhân ở Map. Đây là khoảng trống lớn nhất trong phần ý tưởng.
- **Đề xuất hình (thay hình hiện tại):**
  - Lưới 4×4, đường chia khối rõ ràng: A21 và A22 bao trọn hàng 3–4. Nhãn khối nhỏ ở góc, kèm "tác vụ 3", "tác vụ 4" để nhắc rằng hai khối ở hai máy (như lec02-s01-09).
  - Hàng 4 tô nền vàng thay cho viền đậm.
  - Dưới A21 ghi "1·1 = 1, 1·2 = 2 → 3"; dưới A22 ghi "0·3 = 0, 2·4 = 8 → 8". Hai mũi tên đi vào hộp "khóa 4: [3, 8] → 11".
  - Cột 4 giữ nét đứt, đi vào hộp "khóa cột 4: 16 ✗".
  - Thêm một ô nhỏ cho khóa (i, j): bốn hộp rời "(4,1): 1", "(4,2): 2", "(4,3): 0", "(4,4): 8", nhãn "4 reducer, không ai có đủ y_4 ✗".
- **Thêm một dòng chữ:** "Nhân ở Map: giá trị gửi đi là một số cộng được, nên Combine dùng được. Nếu gửi (j, a_ij), reducer phải đọc v và không gộp trước được."

### lec02-s04-03 — Mã giả
- **Vấn đề 1:** ví dụ chạy với Combine, nhưng lời gọi dòng 1 không có Combine.
- **Đề xuất 1:** sửa dòng 1 cho tường minh, ví dụ "CÔNG-VIỆC-MAPREDUCE với CHẠY-MAP-CÓ-COMBINE(X_p, MAP-TÍCH, REDUCE-CỘNG) thay CHẠY-MAP". Cách này nhất quán với lec02-s05-02.
- **Vấn đề 2:** MAP-TÍCH dùng trạng thái theo tác vụ ("lần gọi đầu trong tác vụ"), vượt ra ngoài mô hình MAP(κ, x) của lec02-s02-03.
- **Đề xuất 2:** thêm chú thích "bước khởi tạo của tác vụ, chạy một lần trước mọi bản ghi".
- **Vấn đề 3:** dòng "Lưu ý" nói chuyện của mạch 5.
- **Đề xuất 3:** bỏ dòng này khỏi đây và chuyển sang trang Cài đặt mới (xem bên dưới), viết lại thành: "Dùng bảng j ↦ v_j: khi chỉ giữ một đoạn v, như ở mạch 5, mã không đổi."

### lec02-s04-04 — Chạy tay
- **Điểm tốt:** số liệu đúng. Tôi đã kiểm lại: (1,5), (2,2); (1,4), (2,6); (3,2), (4,3); (3,7), (4,8); y = (9, 8, 9, 11). Hàng 4 được bám theo xuyên suốt: ô viền trong bảng, rồi L_4, rồi y_4.
- **Đề xuất:**
  - Ở lượt bấm k, khối A_k trong ma trận bên phải sáng lên. Bên cạnh khối hiện một thanh nhỏ "bản sao v: 1 2 3 4"; các số v_j thật sự được dùng tô đậm, các số còn lại tô nhạt. Như vậy chữ "đọc cả v" thành hình, và hình này chuẩn bị cho chỗ đọc thừa ở lec02-s04-06.
  - Tách cột "Sau Combine" sang một lượt bấm riêng, gắn nhãn "COMBINE = REDUCE-CỘNG" để Map và Combine là hai bước khác nhau.
  - Gắn nhãn dòng mã giả cho từng khối: "MAP-TÍCH dòng 1–3", "NHÂN-MA-TRẬN-VÉC-TƠ dòng 1", "dòng 2–4".
  - Ghi r và h. Ví dụ r = 2, h(i) = i mod 2: tác vụ Reduce 0 nhận L_2, L_4; tác vụ 1 nhận L_1, L_3. Các ví dụ ở mạch 2 và 3 đều nêu r.
  - Bổ sung lý do cho "H: 16 → 8": "4 tác vụ × 2 hàng mỗi tác vụ".

### Trang mới — Cài đặt nhân theo hàng: điểm cần lưu ý (đặt sau lec02-s04-04)
Mỗi điểm một dòng, không có mã:
1. Nạp v một lần cho mỗi tác vụ ở bước khởi tạo, không nạp lại cho từng bản ghi. Mỗi tác vụ đọc một bản sao, nên I có thêm phần mN. (Trong hệ thống thật: bộ đệm phân tán của Hadoop, biến broadcast của Spark.)
2. Giữ v dạng bảng j ↦ v_j (dòng "Lưu ý" chuyển sang đây).
3. Ma trận thưa không lưu số 0, nên n là số phần tử khác 0. Một hàng toàn 0 không sinh ra cặp nào, và dòng 2 cho y_i = 0. Ví dụ ngay: nếu không lưu các số 0 của hàng 2 thì hàng 2 vẫn còn bản ghi; muốn thấy "hàng vắng" cần một hàng toàn 0. Dòng này cho dòng 2 của mã giả một tình huống cụ thể.
4. Số thực dấu phẩy động: Combine và Reduce đổi thứ tự cộng, nên kết quả có thể lệch ở vài chữ số cuối giữa các lần chạy. Bổ đề ở lec02-s02-01 chỉ đúng tuyệt đối với số thực chính xác.

### lec02-s04-05 — Tính đúng
- **Điểm tốt:** bất biến rõ, cách giữ ghi theo từng bước, chuỗi y_4 cụ thể.
- **Đề xuất nhỏ:** cột "Lý do" của dòng Map dẫn chiếu "CHIA-ĐẦU-VÀO: mỗi bản ghi đúng một phần" (lec02-s02-03); dòng Reduce dẫn chiếu "Bổ đề: thứ tự tùy ý". Sinh viên sẽ thấy rõ dùng lại kết quả nào.

### lec02-s04-06 — Chi phí
- **Vấn đề:**
  - Thanh I gạch chéo cả đoạn 16 số nhưng nhãn ghi 8.
  - Trang không nói ba trường hợp đến từ đâu.
  - Thiếu C, thiếu thời gian, thiếu trường hợp trung bình.
  - Thiếu câu nối sang mạch 5.
- **Đề xuất hình:**
  - Dưới mỗi lưới thêm dòng "v dùng / v đọc": tốt nhất 16/16, ví dụ 8/16, xấu nhất 4/16.
  - Thanh I tô hai màu trong đoạn bản sao v: 8 số "dùng" tô đặc, 8 số "không dùng" gạch chéo, nhãn "(chia khối)".
  - Kết luận rút ra được: I bằng nhau ở cả ba cách chia, nhưng phần đọc thừa thì khác.
- **Đề xuất chữ:**
  - "X sắp theo hàng → tốt nhất; sắp theo cột → xấu nhất."
  - "Không Combine: H = n = 16."
  - "C = I + H: 36 / 40 / 48."
  - Trường hợp trung bình: "bản ghi xếp ngẫu nhiên, N rất lớn: mỗi phần gần như không có hai bản ghi cùng hàng, nên H ≈ n và Combine gần như vô ích."
  - Thời gian: "Map: n/m phép nhân mỗi tác vụ; reducer hàng i nhận số phần chạm hàng i giá trị; hàng rất dày gây lệch tải (lec02-s02-10)."
- **Câu nối, một dòng cuối trang:** "Giả thiết v vừa bộ nhớ: N ≈ 10¹² thì v cần 8 TB, giả thiết không đứng được → mạch 5." Câu này lấy lại con số PageRank ở lec02-s01-11 mà không nêu lại ứng dụng.

### lec02-s04-07 — Bài tập
- **Đề xuất:**
  - Cho lời giải hiện ở lượt bấm 1.
  - Ghi mã bài tập (theo lec02-s08-06, mục 4 là 02.2 trên lớp).
  - Thêm một trường hợp số để sinh viên tự kiểm: A cỡ 3×2, v = (1, 2). Lúc đó dòng 2 tạo 3 số 0, mỗi tác vụ đọc 2 số của v, và với n = 6, m = 2 thì I = 6 + 2·2 = 10.

---

## Ngân sách trang (NT-DSFA-16)

Đếm trong `cac-mach-khac.md` và mạch này, phần giảng (mạch 1–8) có 11 + 12 + 10 + **8** + 5 + 7 + 11 + 8 = **72 trang**, đúng bằng trần. Vì vậy mọi trang thêm phải đổi lấy một trang gộp:

- **Thêm 1 trang:** "Cài đặt: điểm cần lưu ý", đặt sau lec02-s04-04.
- **Gộp 1 trang:** lec02-s04-01 và lec02-s04-02 thành một trang. Bảng so sánh rút còn 4 dòng (tổng, số hạng, khóa, số hạng lấy từ) và câu hỏi. Ở lượt bấm 1, bảng mờ đi và hình lời giải hiện ra đúng chỗ đó (xếp chồng), kèm lời giải (B) và dòng "nhân ở Map". Sinh viên vẫn có lúc đoán trước khi thấy đáp án.
- **Kết quả:** mạch 4 vẫn 8 trang, tổng vẫn 72.
- **Phương án không thêm trang:** đưa điểm 1, 3, 4 của trang Cài đặt thành dải ba dòng ở phần trống cuối lec02-s04-05, đổi tiêu đề trang thành "Cài đặt và tính đúng". Phương án này kém hơn về trình tự.

Mọi đề xuất còn lại (màu, lượt bấm, nhãn, câu nối) đều nằm trên các trang hiện có.

## Thứ tự ưu tiên sửa
1. lec02-s04-06: làm rõ "8 số không dùng", nêu nguồn gốc của tốt nhất và xấu nhất, thêm C, thời gian, trường hợp trung bình, và câu nối sang mạch 5.
2. lec02-s04-02: lý do nhân ở Map; sửa ranh giới khối của hàng 4; đồng bộ hình với mô tả (3 và 8).
3. lec02-s04-03: ghi Combine tường minh trong lời gọi; chuyển dòng "Lưu ý" ra khỏi trang.
4. Trang Cài đặt mới, kèm việc gộp lec02-s04-01 và lec02-s04-02.
5. lec02-s04-04: làm ma trận sáng theo lượt bấm, vẽ bản sao v, dẫn chiếu dòng mã giả.
6. lec02-s04-01: tô màu vai trò chỉ số. lec02-s04-07: cho lời giải hiện theo lượt bấm.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 7,5 |
