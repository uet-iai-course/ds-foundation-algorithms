# Nhận xét của Claude CLI (thay Codex): mạch 4 "Nhân ma trận–véc-tơ theo hàng", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d163b2b` cộng thay đổi chưa commit; 8 trang (lec02-s04-00, lec02-s04-01, lec02-s04-02, lec02-s04-03, lec02-s04-04, lec02-s04-05, lec02-s04-06, lec02-s04-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Nhân ma trận–véc-tơ theo hàng" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/4

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Nhận xét bản sau chỉnh sửa: Mạch 4 "Nhân ma trận–véc-tơ theo hàng" (lec02-s04-00 … lec02-s04-07)

## Kết luận trước

**Tôi không thấy đề xuất nào của lần trước được thực hiện trên 8 trang hiện tại.** Tôi đã so từng trang với `nhan-xet-truoc.md`. Cả 8 ảnh và `mach.md` đều khớp với bản đã nhận xét: cùng chữ, cùng mã giả, cùng hình, cùng lượt bấm. Ví dụ, dòng "Lưu ý" vẫn ở lec02-s04-03. Hình lec02-s04-02 vẫn thiếu hai số gộp 3 và 8. Thanh I ở lec02-s04-06 vẫn gạch cả đoạn bản sao v nhưng ghi "8 số không dùng". lec02-s04-07 vẫn hiện lời giải cùng lúc với câu hỏi.

Có hai khả năng: thay đổi chưa vào bản dựng dùng để chụp ảnh, hoặc phần sửa mới nằm ở mạch khác. Mạch 5 hiện đã có hình "đọc thừa" (lec02-s05-01) và bảng so sánh ba cách chia (lec02-s05-04). Hai trang này gánh một phần việc lần trước giao cho lec02-s04-06; tôi tính đến điều đó ở dưới. Nên kiểm lại bản dựng trước khi sửa tiếp.

---

## Kể lại như sinh viên

*(Tôi đóng vai sinh viên đã học mạch 1–3 và chỉ đọc 8 trang này.)*

### 1. Ý đồ của phần này

Ta cần tính y = Av khi các bản ghi (i, j, a_ij) của A nằm rải trên nhiều máy. Bản ghi của một hàng có thể nằm ở nhiều máy, giống các lần gặp một từ nằm ở nhiều văn bản. Mỗi y_i là một tổng, nên phải chọn khóa sao cho mọi số hạng của y_i về cùng một reducer (lec02-s04-00, lec02-s04-01).

Phần này đi theo thứ tự:
1. Đặt y_i cạnh c(w) của đếm từ.
2. Loại khóa cột và khóa (i, j), chọn khóa hàng.
3. Mã giả.
4. Chạy tay trên ma trận 4×4.
5. Chứng minh đúng bằng bất biến.
6. Tính lượng đọc I và số cặp gửi H.
7. Bài tập ma trận chữ nhật.

Lý do lớn (A vượt bộ nhớ, PageRank) tôi nhớ từ lec02-s01-11. Mạch này không nhắc lại, như vậy là hợp quy tắc "ứng dụng nêu một lần".

### 2. Các phương pháp

**(a) Khóa cột (bị loại ở lec02-s04-02)**
- Ý tưởng: gom các tích theo cột.
- Cách làm: bốn tích của cột 4 là 4, 0, 4, 8 về một chỗ, cộng được 16.
- Vì sao hỏng: 16 lấy số hạng của bốn hàng khác nhau, nên không phải y_4.

**(b) Khóa (i, j) (bị loại ở lec02-s04-02)**
- Mỗi ô là một khóa, nên mỗi reducer chỉ nhận một tích và "không cộng gì".
- Hình không vẽ trường hợp này, nhưng chữ đủ để hiểu.

**(c) Khóa hàng: NHÂN-MA-TRẬN-VÉC-TƠ, MAP-TÍCH, REDUCE-CỘNG (lec02-s04-02 → lec02-s04-04)**
- Ý tưởng: mỗi tích a_ij·v_j mang khóa là hàng i, nên mọi số hạng của y_i về cùng một reducer.
- Các bước:
  1. Ở lần gọi đầu, mỗi tác vụ Map đọc cả v vào bộ nhớ.
  2. Với mỗi bản ghi, tác vụ nhân phần tử với thành phần tương ứng của v, rồi phát cặp (hàng, tích).
  3. Combine cộng các tích cùng hàng trong tác vụ. Ví dụ, tác vụ A21 gửi (4, 3).
  4. Hệ thống gom theo hàng. Hàng 4 nhận [3, 8].
  5. Reduce cộng: 11.
  6. Chương trình chính tạo véc-tơ toàn 0, rồi ghi tổng của mỗi hàng vào đúng chỗ.
- Vì sao giải được: mỗi bản ghi góp vào đúng một y_i, và mọi số hạng của y_i cùng mang khóa i.
- Khác đếm từ ở hai chỗ: số hạng cần thêm v_j, là dữ liệu nằm ngoài X, nên mỗi tác vụ giữ một bản sao v; giá trị gửi đi là tích, không phải số 1.

**Những chỗ tôi không kể lại được:**
- **Vì sao nhân ở Map** (không để reducer nhận (j, a_ij) rồi tự đọc v): không rút ra được từ trang chiếu (lec02-s04-02).
- **Câu "bảng một đoạn v vẫn dùng được":** không rút ra được từ trang chiếu (lec02-s04-03). Ở mạch này chưa có "một đoạn v" nào.
- **Khi nào có "hàng vắng":** không rút ra được từ trang chiếu (lec02-s04-03, lec02-s04-04, lec02-s04-05). Ví dụ lưu cả số 0, ghi "không hàng nào vắng", nên dòng 2 của mã giả không có tình huống minh họa.
- **Hai số "1, 2" dưới hàng 4 ở lec02-s04-02 là gì:** không rút ra được từ trang chiếu. Chúng trùng với v_1 = 1, v_2 = 2 ở đầu cột. Tôi phải nhìn sang lec02-s04-04 mới biết đó là hai tích 1·1 và 1·2.
- **Combine nằm ở đâu trong lời gọi:** đoán được nhờ cách ghi ở lec02-s03-08, nhưng mã giả chỉ ghi trong chú thích (lec02-s04-03).
- **Hàng 4 rơi vào tác vụ Reduce nào:** không rút ra được từ trang chiếu (lec02-s04-04). Trang không ghi r và h, trong khi lec02-s02-05 và lec02-s03-03 đều ghi.
- **Cái gì quyết định trường hợp tốt nhất, ví dụ, xấu nhất:** không rút ra được từ trang chiếu (lec02-s04-06). Trang không nói bản ghi được sắp theo hàng hay theo cột.
- **"8 số không dùng" là 8 số nào:** không rút ra được từ trang chiếu (lec02-s04-06). Cả đoạn bản sao v (16 số) bị gạch, nhưng nhãn ghi 8.
- **Thời gian theo pha, tải của reducer, lệch tải khi một hàng rất dày:** không rút ra được từ trang chiếu (lec02-s04-06 chỉ ghi "n phép nhân"). Mạch 2 đã dạy T_P và lệch tải.
- **Giả thiết "v vừa bộ nhớ" có đứng được khi N ≈ 10¹² không, và sau đây học gì:** không rút ra được từ trang chiếu (lec02-s04-03, lec02-s04-06, lec02-s04-07). Không có câu nối sang mạch 5.

### 3. Các công thức chính

- **y_i = Σ_j a_ij·v_j (lec02-s04-01)**
  - y_i là thành phần thứ i của kết quả.
  - Mỗi số hạng là phần tử hàng i, cột j nhân với thành phần thứ j của v.
  - Tổng chạy theo cột, hàng đứng yên, nên hàng là khóa.
  - Kể được. Riêng chữ i đổi vai giữa hai cột của bảng: ở c(w), i là chỉ số được cộng; ở y_i, i là khóa. Trang không đánh dấu sự đổi vai này.
- **Dòng "số hạng cần: d_i | a_ij, v_j" (lec02-s04-01)**
  - Tôi đoán được: số hạng của đếm từ cần một bản ghi, còn ở đây cần thêm v_j.
  - Hệ quả "mỗi tác vụ Map phải có v" chỉ hiện ở tiêu đề trang sau.
- **I = n + mN (lec02-s04-06)**
  - (1) n là số bản ghi đọc vào.
  - (2) mN: m tác vụ, mỗi tác vụ đọc trọn v gồm N số.
  - Với m = 4: 16 + 16 = 32.
  - Kể được I đo gì. Không rút ra được từ trang chiếu I dùng vào đâu: trang không tính C = I + H như mạch 1 và mạch 2 đã làm.
- **H có Combine: "cộng số hàng mỗi phần chạm tới" (lec02-s04-06)**
  - Tốt nhất: 4 × 1 = 4. Ví dụ: 4 × 2 = 8. Xấu nhất: 4 × 4 = 16.
  - Kể được từ hình. Phải tự nối với chặn dưới và chặn trên của lec02-s03-05.
- **Chuỗi y_4: 1 + 2 + 0 + 8 → 3 + 8 → 11 (lec02-s04-05):** kể được. Đây là chỗ ví dụ nối với bất biến tốt nhất của mạch.
- **I = n + mN₂ (lec02-s04-07):** kể được: v dài N₂.

---

## Đối chiếu với nhận xét trước

| Đề xuất lần trước | Trang | Hiện trạng |
|---|---|---|
| Tô màu theo vai trò chỉ số; đổi "số hạng cần" thành "số hạng lấy từ", tô đậm v_j | lec02-s04-01 | Chưa làm |
| Vẽ lại ranh giới khối của hàng 4 (nhãn A21, A22 vẫn nằm ở hàng 3, hàng 4 là một khung riêng) | lec02-s04-02 | Chưa làm |
| Đồng bộ hình với mô tả (thêm "→ 3", "→ 8") | lec02-s04-02 | Chưa làm. `mach.md` vẫn mô tả 3 và 8, ảnh vẫn không có |
| Vẽ minh họa khóa (i, j) | lec02-s04-02 | Chưa làm |
| Thêm dòng lý do nhân ở Map | lec02-s04-02 | Chưa làm |
| Ghi Combine tường minh trong lời gọi | lec02-s04-03 | Chưa làm (xem ghi chú ở phần đề xuất) |
| Ghi rõ "bước khởi tạo của tác vụ" cho MAP-TÍCH | lec02-s04-03 | Chưa làm |
| Chuyển dòng "Lưu ý" sang trang Cài đặt | lec02-s04-03 | Chưa làm |
| Làm khối của ma trận sáng theo lượt bấm, vẽ bản sao v | lec02-s04-04 | Chưa làm (ma trận không có lượt bấm) |
| Cho cột "Sau Combine" một lượt bấm riêng | lec02-s04-04 | Chưa làm (cùng lượt với Map) |
| Dẫn chiếu dòng mã giả; ghi r, h; ghi lý do của "16 → 8" | lec02-s04-04 | Chưa làm |
| Thêm trang "Cài đặt: điểm cần lưu ý", gộp lec02-s04-01 với lec02-s04-02 | mới | Chưa làm |
| Dẫn chiếu CHIA-ĐẦU-VÀO và Bổ đề trong cột "Lý do" | lec02-s04-05 | Chưa làm |
| Sửa "8 số không dùng"; nêu nguồn gốc ba trường hợp; thêm C, thời gian, trường hợp trung bình, câu nối sang mạch 5 | lec02-s04-06 | Chưa làm |
| Cho lời giải hiện theo lượt bấm, ghi mã 02.2, thêm trường hợp số | lec02-s04-07 | Chưa làm |

Tỷ lệ thực hiện là 0/15. Phần chấm điểm vì thế giữ gần như cũ.

---

## Kiểm trình tự trình bày (NT-DSFA-14)

Mạch 4 là thuật toán chính, nên phải đi đủ vòng.

| Bước chuẩn | Trang | Hiện trạng | Lệch? |
|---|---|---|---|
| Bài toán | lec02-s04-01 (gốc ở lec02-s01-09) | y_i đặt song song c(w); đầu vào và đầu ra chính thức ở lec02-s04-03 | Không |
| Ví dụ | lec02-s04-02 | Dùng lại ma trận 4×4 và v = (1, 2, 3, 4) | Không |
| Ứng dụng | lec02-s01-11 | Không nhắc lại, đúng quy tắc | Không |
| Tính chất của bài toán | lec02-s04-01 | "Mỗi bản ghi góp vào đúng một y_i" | Lệch nhẹ: không rút hệ quả (Combine dùng được, H ≤ n, khác nhân hai ma trận ở lec02-s01-10) |
| Ý tưởng | lec02-s04-02 | Khóa hàng; Map đọc cả v | Lệch nhẹ: thiếu lý do nhân ở Map |
| Mã giả: hàm con có tên, gọi lại | lec02-s04-03 | Gọi lại CÔNG-VIỆC-MAPREDUCE, REDUCE-CỘNG; MAP-TÍCH mới | Lệch nhẹ: Combine chỉ có trong chú thích; MAP-TÍCH có trạng thái theo tác vụ, ngoài mô hình MAP(κ, x) |
| Chạy tay ngay sau mã giả, hiện dần | lec02-s04-04 | Đúng chỗ; 6 lượt bấm | Lệch nhẹ: Map và Combine cùng lượt; ma trận tĩnh; không dẫn chiếu dòng mã giả |
| Hình hiện dần | lec02-s04-02, lec02-s04-06 | Hai hình hiện một lần | Lệch: hai hình nhiều thành phần mà không có lượt bấm |
| Cài đặt | — | Chỉ một dòng "Lưu ý" nằm trên trang mã giả | **Thiếu bước** |
| Đánh giá: bất biến | lec02-s04-05 | Bảng Bước / Lý do, chuỗi y_4 | Không |
| Đánh giá: thời gian, bộ nhớ | lec02-s04-06 | "Bộ nhớ N mỗi tác vụ; n phép nhân" | **Lệch:** không có T_P theo pha, tải Reduce, lệch tải |
| Đánh giá: tốt nhất, xấu nhất, trung bình | lec02-s04-06 | Tốt nhất và xấu nhất của H | **Lệch:** không có trường hợp trung bình; không nói điều gì sinh ra từng trường hợp |
| Cải tiến | mạch 5 | Mạch 5 đi vòng rút gọn đúng (lec02-s05-01 → lec02-s05-04) | Lệch nhẹ: mạch 4 không có câu nối |
| Bài tập cuối mạch | lec02-s04-07 | Có | Lệch nhẹ: lời giải không theo lượt bấm, không có mã bài tập |

---

## Vấn đề còn lại và đề xuất theo trang

Phần lớn là đề xuất lần trước, nhắc lại ngắn gọn. Các điểm đánh dấu **(mới)** là quan sát thêm lần này.

### lec02-s04-01: Bảng so sánh c(w) và y_i
- Tô màu theo vai trò:
  - Màu cam cho "chỉ số của đầu ra = khóa": w ở cột trái, ô "?" ở cột phải.
  - Màu xanh cho "chỉ số được cộng": i ở cột trái, j ở cột phải.

  Khi sinh viên thấy chữ i màu xanh bên trái và ô "?" màu cam bên phải, họ tự đoán được đáp án (B).
- Đổi dòng cuối thành "số hạng lấy từ: một bản ghi d_i | bản ghi a_ij **và v_j (ngoài X)**". Dòng này dẫn thẳng tới tiêu đề lec02-s04-02.

### lec02-s04-02: Lời giải và ý tưởng
- **Hình:**
  - Kéo nhãn A21, A22 vào giữa khối hàng 3–4, cho khung đậm của hàng 4 nằm trong khối. Thay khung đậm bằng nền vàng cho hàng 4.
  - **(mới)** Dưới hàng 4, ghi "1·1, 1·2 → 3" và "0·3, 2·4 → 8" thay cho "1, 2" và "0, 8". Hiện tại "1, 2" trùng với v_1, v_2 ngay trên đầu cột, sinh viên dễ đọc nhầm. Hộp đích ghi "khóa 4: [3, 8] → 11". Cách ghi này cũng khớp với mô tả trong `mach.md`.
  - Thêm bốn hộp nhỏ "(4,1): 1, (4,2): 2, (4,3): 0, (4,4): 8", nhãn "4 reducer, không ai đủ y_4 ✗".
- **Lượt bấm:** (1) khóa cột → 16 ✗; (2) khóa (i, j) ✗; (3) khóa hàng → 11 ✓.
- **Thêm một dòng chữ:** "Nhân ở Map: giá trị gửi đi là một số cộng được, nên Combine (mạch 3) dùng được; gửi (j, a_ij) thì reducer phải đọc v và không gộp trước được."

### lec02-s04-03: Mã giả
- **Combine:** cách ghi trong chú thích giống lec02-s03-08, nên không sai so với mạch 3. Nhưng lec02-s05-02 gọi tường minh CHẠY-MAP-CÓ-COMBINE(…, MAP-TÍCH, REDUCE-CỘNG), nên hai trang liền nhau dùng hai cách ghi. Chọn một trong hai:
  - Ghi tường minh ở đây (khuyến nghị), hoặc
  - Thêm ở lec02-s05-02 một dòng "như dòng 1 của NHÂN-MA-TRẬN-VÉC-TƠ, viết ra".
- **MAP-TÍCH dòng 1–2:** thêm chú thích "bước khởi tạo của tác vụ, chạy một lần trước mọi bản ghi".
- **(mới)** Đầu vào không nêu m, r, h. N trong ℝᴺ ngầm lấy từ v. Thêm "m, r, h như CÔNG-VIỆC-MAPREDUCE; N = độ dài v".
- **Dòng "Lưu ý":** chuyển sang phần Cài đặt (xem dưới) và viết lại thành "…: ở mạch 5 mỗi tác vụ chỉ giữ một đoạn v, mã không đổi."

### lec02-s04-04: Chạy tay
- **Lượt bấm:**
  - Ở lượt bấm k, khối A_k của ma trận bên phải sáng lên.
  - Tách cột "Sau Combine" thành lượt bấm riêng, nhãn "COMBINE = REDUCE-CỘNG". Như vậy có 4 lượt Map, 1 lượt Combine, rồi đến L và y.
- **Ghi tham số:** "m = 4, r = 2, h(i) = i mod 2". Tác vụ Reduce 0 nhận L_2, L_4; tác vụ Reduce 1 nhận L_1, L_3.
- **Lý do của H:** đổi thành "H: 16 → 8 = 4 tác vụ × 2 hàng". Thêm "C = I + H = 32 + 8 = 40" để nối với lec02-s04-06.

### Phần Cài đặt (hiện thiếu)
Ba điểm, không có mã:
1. Nạp v một lần cho mỗi tác vụ (bộ đệm phân tán của Hadoop, biến broadcast của Spark). Đây là nguồn của phần mN trong I.
2. Giữ v dạng bảng j ↦ v_j (dòng "Lưu ý" chuyển sang đây).
3. Ma trận thưa không lưu số 0, nên n là số phần tử khác 0. Hàng toàn 0 không sinh cặp nào, và dòng 2 đặt y_i = 0.

Có thể thêm điểm 4: cộng số thực dấu phẩy động theo thứ tự khác nhau có thể lệch ở vài chữ số cuối, vì Bổ đề ở lec02-s02-01 chỉ đúng tuyệt đối với số thực chính xác.

Chỗ đặt: xem mục Ngân sách trang.

### lec02-s04-05: Tính đúng
- Thêm dẫn chiếu vào cột "Lý do":
  - Map: "mỗi bản ghi ở đúng một phần (CHIA-ĐẦU-VÀO)".
  - Combine: "lec02-s03-04".
  - Reduce: "Bổ đề, thứ tự tùy ý".
- Dòng "điền hàng vắng" cần một ví dụ cụ thể. Ví dụ hiện có không có hàng vắng; xem bài tập ở lec02-s04-07.

### lec02-s04-06: Chi phí
- **"8 số không dùng":**
  - Chỉ gạch nửa sau của đoạn bản sao v. Nửa đầu tô đặc, nhãn "dùng".
  - Ghi "(chia khối: mỗi tác vụ đọc 4, dùng 2)".
  - Dưới ba lưới thêm dòng "v dùng / đọc: 16/16 · 8/16 · 4/16".

  Lưu ý **(mới)**: lec02-s05-01 đã vẽ đúng hình "A11 đọc v3, v4 thừa". Vì vậy ở đây chỉ cần một dòng nhãn đúng, đừng vẽ lại.
- **Nguồn gốc ba trường hợp:** thêm một dòng "X sắp theo hàng → tốt nhất; theo cột → xấu nhất".
- **Trường hợp trung bình:** "bản ghi xếp ngẫu nhiên, N lớn: hiếm khi hai bản ghi cùng hàng chung một phần, nên H ≈ n, Combine gần như vô ích".
- **Thời gian** (dùng mô hình T_P của lec02-s02-09):
  - Pha Map: n/m phép nhân mỗi tác vụ. Ví dụ: 4 phép nhân, 2 phép cộng của Combine.
  - Pha Reduce: hàng i nhận số giá trị bằng số phần chạm tới hàng i. Ví dụ: 1 phép cộng.
  - Một hàng rất dày gây lệch tải, như lec02-s02-10.
- **Không Combine:** "H = n = 16", và C cho ba trường hợp: 36 / 40 / 48.
- **Câu nối cuối trang:** "Giả thiết v vừa bộ nhớ: N ≈ 10¹² thì v cần 8 TB → mạch 5". Câu này khớp lec02-s05-00, và mạch 4 có lối ra sang phần cải tiến.
- **Lượt bấm:** (1) thanh I; (2) ba lưới và H; (3) dòng thời gian và câu nối.

### lec02-s04-07: Bài tập
- Lời giải hiện ở lượt bấm 1. Ghi mã bài tập: "Bài tập 02.2", theo lec02-s08-06.
- **(mới)** Thêm một trường hợp số có cả ma trận chữ nhật lẫn hàng vắng: A = [[1, 2], [0, 0], [3, 0]], lưu thưa nên n = 3, v = (1, 2), m = 2.
  - Y chỉ có khóa 1 và 3.
  - Dòng 2 tạo 3 số 0, và y = (5, 0, 3).
  - I = 3 + 2·2 = 7.

  Trường hợp này cho dòng 2 của mã giả một tình huống thật mà không tốn trang.

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng (mạch 1–8) có 11 + 12 + 10 + **8** + 5 + 7 + 11 + 8 = **72 trang**, đúng bằng trần. Có hai phương án:

- **Phương án A, không thêm trang (khuyến nghị, vì dễ làm nhất):**
  - Đổi tiêu đề lec02-s04-05 thành "Cài đặt và tính đúng".
  - Đặt ba điểm cài đặt thành dải ba dòng ở đầu trang, trước bất biến, để giữ thứ tự cài đặt → đánh giá. Trang hiện còn trống nhiều ở dưới chuỗi y_4.
  - Bỏ dòng "Lưu ý" ở lec02-s04-03.
- **Phương án B, trang Cài đặt riêng:**
  - Thêm 1 trang sau lec02-s04-04.
  - Gộp lec02-s04-01 và lec02-s04-02: bảng rút còn 4 dòng; ở lượt bấm 1, bảng mờ đi và hình lời giải hiện chồng lên.
  - Mạch 4 vẫn 8 trang, tổng vẫn 72.

Mọi đề xuất khác (nhãn, màu, lượt bấm, câu nối, trường hợp số) đều nằm trên các trang hiện có.

## Thứ tự ưu tiên

1. **Kiểm lại bản dựng.** Nếu đã sửa mà ảnh chưa cập nhật thì chụp lại trước khi nhận xét tiếp.
2. **lec02-s04-06:** nhãn "8 số không dùng", nguồn gốc ba trường hợp, trường hợp trung bình, thời gian theo pha, câu nối sang mạch 5.
3. **lec02-s04-02:** ghi "1·1, 1·2 → 3" thay "1, 2"; sửa ranh giới khối của hàng 4; thêm dòng lý do nhân ở Map.
4. **Phần Cài đặt** (phương án A); thêm trường hợp số có hàng vắng ở lec02-s04-07.
5. **lec02-s04-04:** cho Combine một lượt bấm riêng, ghi r và h, làm ma trận sáng theo lượt bấm.
6. **lec02-s04-03:** ghi Combine thống nhất với lec02-s05-02. **lec02-s04-01:** tô màu vai trò chỉ số.

---

## Chấm điểm

Nội dung không đổi so với lần trước, nên điểm giữ nguyên. Ý đồ và Hiểu trực quan dưới 9 vì mục Kể lại còn nhiều chỗ "không rút ra được từ trang chiếu". Liên kết ví dụ–toán dưới 9 vì ý 3 chưa đủ: I chưa được dùng tiếp vào C.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 7,5 |
