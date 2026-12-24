# Nhận xét của Claude CLI (thay Codex): mạch 4 "Nhân ma trận–véc-tơ theo hàng", Bài 02 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d2561ad` cộng thay đổi chưa commit; 8 trang (lec02-s04-00, lec02-s04-01, lec02-s04-02, lec02-s04-03, lec02-s04-04, lec02-s04-05, lec02-s04-06, lec02-s04-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-23-vong3.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

**Từ lần nhận xét trước đến nay, tôi không thấy trang nào thay đổi.** Tôi so 8 ảnh và `mach.md` với những gì `nhan-xet-truoc.md` mô tả, từng chi tiết. Mọi chỗ lần trước ghi "chưa làm" hay "một phần" vẫn y như cũ:

- **lec02-s04-02:** nhãn A₂₁, A₂₂ vẫn ở hàng 3, còn khung đậm của hàng 4 vẫn nằm ngoài khối. Bên phải cột 4 vẫn ghi "4, 0, 4, 8" mà không có "×v₄". Chưa có nhánh khóa (i, j). Chưa có dòng giải thích vì sao nhân ở Map. Hình vẫn hiện một lần.
- **lec02-s04-03:** Combine vẫn chỉ nằm trong chú thích. Đầu vào chưa nêu m, r, h, N. Dòng "Lưu ý" vẫn ở trang mã giả.
- **lec02-s04-04:** cột Map và cột "Sau Combine" vẫn hiện cùng một lượt bấm. Ma trận bên phải vẫn tĩnh. Chưa ghi r, h.
- **lec02-s04-05:** cột "Lý do" chưa có dẫn chiếu.
- **lec02-s04-06:** cả đoạn bản sao v vẫn bị gạch, trong khi nhãn ghi "8 số không dùng". Nhãn thừa "nửa là bản sao v" vẫn còn. Dòng bộ nhớ vẫn xuống dòng lỗi ở ": 8 TB". Vẫn chưa có thời gian, trường hợp trung bình, câu nối sang mạch 5.
- **lec02-s04-07:** chưa có mã "Bài tập 02.2", chưa có trường hợp số.

Như vậy bản này **chưa thực hiện thêm đề xuất nào**. Những gì đã làm tốt từ vòng trước vẫn giữ nguyên:
- Hình lec02-s04-02 có "1·1+1·2 = 3" và "0·3+2·4 = 8".
- Lec02-s04-06 có C = 32 + 8 = 40, nhãn "như không Combine" và dòng "8 TB".
- Lec02-s04-04 có lý do "mỗi khối cắt 2 hàng".

Có thể bản dựng mới chưa được chụp lại. Nếu vậy, cần chụp lại rồi nhận xét lại. Báo cáo dưới đây nhận xét đúng những gì đang có trên ảnh. Ngoài các điểm cũ, tôi thêm bốn điểm mới, đánh dấu **(mới)**:
1. Tỉ lệ "nửa là bản sao v" chỉ đúng tình cờ ở ví dụ.
2. Mã giả không cho thấy MAP-TÍCH lấy v từ đâu.
3. Dòng 2–4 của NHÂN-MA-TRẬN-VÉC-TƠ chạy ở máy nào, và tốn bao nhiêu bộ nhớ.
4. Có thể tính trường hợp trung bình thành một con số cụ thể cho ví dụ.

---

## Kể lại như sinh viên

*(Tôi đóng vai sinh viên đã học mạch 1–3: biết CÔNG-VIỆC-MAPREDUCE, REDUCE-CỘNG, Combine, I, H, C, và đã thấy ví dụ 4×4 với y₄ = 11 ở lec02-s01-09. Tôi chỉ đọc 8 trang này.)*

### 1. Ý đồ của phần này

- **Vấn đề:** ta cần tính y = Av khi các phần tử a_ij nằm rải trên nhiều máy. Mỗi y_i là một tổng có số hạng ở nhiều máy, giống c(w) trong đếm từ. Khác ở chỗ mỗi số hạng còn cần v_j.
- **Phần này đi qua các bước sau:**
  1. Chọn khóa để mọi số hạng của y_i về cùng một chỗ: khóa hàng (lec02-s04-01, lec02-s04-02).
  2. Viết thuật toán (lec02-s04-03).
  3. Chạy tay trên ma trận 4×4 (lec02-s04-04).
  4. Chứng minh đúng bằng bất biến (lec02-s04-05).
  5. Tính lượng đọc, lượng gửi và bộ nhớ (lec02-s04-06).
- **Điểm dừng:** mỗi tác vụ phải giữ cả v, tức 8 TB khi N = 10¹². Tôi đoán đây là lý do sang mạch "Chia dải véc-tơ". Nhưng trang không nói 8 TB là quá lớn so với một máy, cũng không nói giả thiết "v vừa bộ nhớ" (lec02-s04-03) bị phá. → **Câu nối sang cải tiến: không rút ra được từ trang chiếu (lec02-s04-06).**

### 2. Các phương pháp

**(a) Khóa cột (bị loại, lec02-s04-02)**
- Ý tưởng: gom các tích theo cột j.
- Cách làm: bốn phần tử cột 4 (1, 0, 1, 2) cho bốn số 4, 0, 4, 8 về hộp "khóa cột: 16".
- Vì sao sai: 16 cộng số hạng của bốn hàng khác nhau, nên "khác y₄".
- Chỗ vướng: trang không ghi "×v₄". Tôi phải tự nhận ra 4 = 1·4, 8 = 2·4.

**(b) Khóa (i, j) (bị loại, lec02-s04-02)**
- Trang chỉ có một dòng chữ: "không cộng gì".
- Tôi tự suy ra rằng mỗi reducer nhận đúng một tích, nên không reducer nào có đủ y₄. Hình không minh họa trường hợp này.

**(c) Khóa hàng: NHÂN-MA-TRẬN-VÉC-TƠ, MAP-TÍCH, REDUCE-CỘNG (lec02-s04-02 → lec02-s04-04)**
- Ý tưởng: mỗi tích a_ij·v_j mang khóa là hàng i, nên mọi số hạng của y_i về cùng một reducer.
- Các bước:
  1. Ở lần gọi đầu, mỗi tác vụ Map đọc cả v vào bộ nhớ (m tác vụ thì m bản sao).
  2. Với mỗi bản ghi, tác vụ nhân phần tử với v_j rồi phát cặp (hàng, tích).
  3. Combine cộng các tích cùng hàng trong tác vụ. Ví dụ: A₂₁ còn (4, 3), A₂₂ còn (4, 8).
  4. Hệ thống gom theo hàng: L₄ = [3, 8].
  5. Reduce cộng: y₄ = 11.
  6. Chương trình chính tạo véc-tơ toàn 0 rồi ghi tổng của từng hàng vào. Hàng toàn 0 thì lưu thưa không có bản ghi, nên giữ giá trị 0.
- **Vì sao đúng:** mỗi bản ghi góp vào đúng một y_i, và các tích của nó cùng mang khóa i.
- **Khác đếm từ:** giá trị gửi đi là tích, không phải số 1; mỗi tác vụ phải giữ một bản sao v.

**Những chỗ tôi không kể lại được:**
- **Vì sao nhân ở Map** chứ không gửi (i, a_ij) cho reducer tự nhân: **không rút ra được từ trang chiếu (lec02-s04-02).** Trang chỉ nói sự việc: "Map nhân…; Combine, Reduce chỉ cộng tích".
- **Số 3 và số 8 dưới hàng 4 do ai tính:** trên hình không có nhãn "Combine ở tác vụ A₂₁". Tôi chỉ đoán được nhờ dòng chữ bên phải.
- **Vì sao đọc cả v khi khối A₂₁ chỉ dùng v₁, v₂ (mới):**
  - Hình chia ma trận thành khối, mỗi khối chỉ chạm hai cột. Câu "phần nào cũng có thể chứa mọi cột" lại nói ngược với hình.
  - Lý do thật là tác vụ không biết trước phần của mình chứa cột nào. Lý do này **không rút ra được từ trang chiếu (lec02-s04-02).**
- **MAP-TÍCH lấy v ở đâu (mới):**
  - CÔNG-VIỆC-MAPREDUCE (mạch 2) không có tham số v. MAP-TÍCH lại "đọc v vào bộ nhớ" ở "lần gọi đầu trong tác vụ", tức là giữ trạng thái giữa các lần gọi, khác với MAP(κ, x) đã học.
  - **Không rút ra được từ trang chiếu (lec02-s04-03).**
- **Dòng 2–4 chạy ở máy nào, cần bao nhiêu bộ nhớ (mới):** **không rút ra được từ trang chiếu (lec02-s04-03).** y cũng có N số, tức 8 TB khi N = 10¹².
- **Hàng 4 về tác vụ Reduce nào:** trang không ghi r và h (lec02-s04-04). Chỗ này nhẹ.
- **"8 số không dùng" là 8 số nào:** **không rút ra được từ trang chiếu (lec02-s04-06).** Cả 16 ô bản sao v đều bị gạch, và con số 8 chỉ đúng cho trường hợp "ví dụ".
- **Cái gì sinh ra ba trường hợp:** từ màu ba lưới tôi thấy được phần chia theo hàng, theo khối, theo cột. Còn vì sao đầu vào bị chia như vậy (CHIA-ĐẦU-VÀO cắt đoạn liền nhau, nên thứ tự bản ghi trong X quyết định) thì **không rút ra được từ trang chiếu (lec02-s04-06).**
- **Thời gian theo pha, lệch tải, trường hợp trung bình:** **không rút ra được từ trang chiếu (lec02-s04-06).** Trang chỉ ghi "n phép nhân", dù mạch 2 đã dạy T_P (lec02-s02-09) và lệch tải (lec02-s02-10).

### 3. Các công thức chính

- **y_i = Σ_j a_ij v_j (lec02-s04-01)**
  - y_i là thành phần thứ i của kết quả; mỗi số hạng là phần tử (i, j) nhân v_j.
  - Tổng chạy theo j, còn i đứng yên, nên khóa là hàng. Kể được, nhờ dòng "chạy theo" đặt cạnh dòng "khóa".
  - Dòng "số hạng cần: a_ij, v_j" gợi rằng còn cần v_j, nhưng không nói v_j **nằm ngoài X** và **góp vào nhiều y_i**. Mạch 1 đã ghi "v_j: ≤ N" ở lec02-s01-11, nhưng trang này không nhắc lại. Hệ quả "Map phải đọc v" vì thế chỉ hiện ra ở tiêu đề trang sau.
- **I = n + mN (lec02-s04-06)**
  - (1) n bản ghi đọc vào.
  - (2) m tác vụ, mỗi tác vụ đọc trọn v gồm N số.
  - m = 4 cho I = 16 + 16 = 32. Kể được.
  - **Mới:** nhãn "nửa là bản sao v" khiến tôi tưởng bản sao v luôn chiếm một nửa. Thực ra tỉ lệ đó là mN : n = m : (n/N), và chỉ bằng 1 vì ở ví dụ m = n/N = 4. Trang không nói điều này.
- **C = I + H = 32 + 8 = 40 (lec02-s04-06):** khớp với C ở lec02-s01-07. Kể được.
- **"Có Combine, H: cộng số hàng mỗi phần chạm tới" (lec02-s04-06)**
  - Ba trường hợp: 4·1 = 4, 4·2 = 8, 4·4 = 16. Trường hợp xấu nhất "như không Combine". Kể được.
  - Đây chính là chặn dưới Σ|K(Z_p)| ở lec02-s03-05, nhưng trang không nói ra.
- **Bộ nhớ 8N byte (lec02-s04-06):** kể được phép tính 8 · 10¹² = 8 TB. Ý nghĩa "vượt bộ nhớ một máy" thì không có trên trang.
- **Chuỗi y₄: 1 + 2 + 0 + 8 → 3 + 8 → 11 (lec02-s04-05):** kể được. Đây là chỗ ví dụ nối với bất biến rõ nhất.
- **I = n + mN₂ (lec02-s04-07):** kể được, vì v dài N₂.

---

## Đối chiếu với nhận xét trước

| Đề xuất lần trước | Trang | Hiện trạng bản này |
|---|---|---|
| Đồng bộ hình: "→ 3", "→ 8" | lec02-s04-02 | Đã làm từ vòng trước, giữ nguyên. Tốt. |
| Sửa ranh giới khối của hàng 4 | lec02-s04-02 | Chưa làm |
| Vẽ nhánh khóa (i, j) | lec02-s04-02 | Chưa làm |
| Dòng lý do nhân ở Map | lec02-s04-02 | Chưa làm |
| Lượt bấm cho hình (cột ✗, (i, j) ✗, hàng ✓) | lec02-s04-02 | Chưa làm |
| Tô màu vai trò chỉ số, đổi dòng "số hạng cần" | lec02-s04-01 | Chưa làm |
| Ghi Combine tường minh, thống nhất với lec02-s05-02 | lec02-s04-03 | Chưa làm |
| Đầu vào nêu m, r, h | lec02-s04-03 | Chưa làm |
| Chuyển dòng "Lưu ý" | lec02-s04-03 | Một phần (nội dung rõ hơn từ vòng trước), không đổi thêm |
| Tình huống cho dòng 2 (hàng vắng) | lec02-s04-03 | Một phần (có chú thích), không đổi thêm |
| Combine một lượt bấm riêng; ma trận sáng theo khối | lec02-s04-04 | Chưa làm |
| Ghi r, h | lec02-s04-04 | Một phần (có "mỗi khối cắt 2 hàng"), không đổi thêm |
| Trang hoặc dải Cài đặt | — | Chưa làm |
| Dẫn chiếu trong cột "Lý do" | lec02-s04-05 | Chưa làm |
| Thanh I, ba trường hợp, thời gian, trung bình, câu nối | lec02-s04-06 | Một phần (C = 40, 8 TB từ vòng trước); thanh I vẫn sai, chưa có phần còn lại |
| Mã 02.2, trường hợp số có hàng vắng | lec02-s04-07 | Chưa làm |

---

## Kiểm trình tự trình bày (NT-DSFA-14)

Mạch 4 trình bày thuật toán chính, nên phải đi đủ vòng.

| Bước chuẩn | Trang | Hiện trạng | Lệch? |
|---|---|---|---|
| Bài toán | lec02-s04-01 (gốc ở lec02-s01-09) | y_i đặt song song với c(w) | Không |
| Ví dụ | lec02-s04-02 | Ma trận 4×4, v = (1, 2, 3, 4) dùng lại từ mạch 1 | Không |
| Ứng dụng | lec02-s01-11 | Không lặp lại, đúng quy tắc | Không |
| Tính chất của bài toán | lec02-s04-01 | "Mỗi bản ghi góp vào đúng một y_i" | **Lệch nhẹ:** thiếu vế đối xứng "mỗi v_j góp vào nhiều y_i", vốn là lý do phải gửi v đi nhiều chỗ; chưa rút ra hệ quả "H ≤ n" |
| Ý tưởng | lec02-s04-02 | Khóa hàng; Map đọc cả v | **Lệch nhẹ:** thiếu lý do nhân ở Map; câu "phần nào cũng có thể chứa mọi cột" nói ngược với hình khối |
| Mã giả: hàm con có tên, gọi lại | lec02-s04-03 | Gọi lại CÔNG-VIỆC-MAPREDUCE, REDUCE-CỘNG; MAP-TÍCH mới | **Lệch nhẹ:** Combine chỉ có trong chú thích; v là đầu vào ngầm; N không có trong đầu vào |
| Chạy tay ngay sau, hiện dần | lec02-s04-04 | Đúng vị trí, 6 lượt bấm | **Lệch nhẹ:** Map và Combine cùng lượt; bước "đọc v" (MAP-TÍCH dòng 1–2) không xuất hiện; không dẫn chiếu dòng mã giả |
| Hình hiện dần | lec02-s04-02, lec02-s04-06 | Hai hình nhiều thành phần hiện một lần | **Lệch** |
| Cài đặt | — | Chỉ có một dòng "Lưu ý" trên trang mã giả | **Thiếu bước** |
| Đánh giá: bất biến | lec02-s04-05 | Bảng Bước / Lý do, chuỗi y₄ | Lệch nhẹ: dòng "Phân phối: chỉ chuyển chỗ" chưa nói "h là hàm, mọi cặp khóa i về một tác vụ", là điều làm cho "đủ L_i" đúng |
| Đánh giá: thời gian, bộ nhớ | lec02-s04-06 | "n phép nhân"; 8N byte | **Lệch:** chưa có T_P theo pha, lệch tải, bộ nhớ ở máy chạy dòng 2–4 |
| Đánh giá: tốt nhất, xấu nhất, trung bình | lec02-s04-06 | Có tốt nhất và xấu nhất của H | **Lệch:** chưa có trường hợp trung bình; chưa nói cái gì sinh ra từng trường hợp |
| Cải tiến | mạch 5 | Đi vòng rút gọn | Lệch nhẹ: mạch 4 chưa có câu nối tường minh |
| Bài tập cuối mạch | lec02-s04-07 | Có | Lệch nhẹ: thiếu mã 02.2; bài gần như hiển nhiên |

---

## Vấn đề còn lại và đề xuất theo trang

### lec02-s04-01: Bảng so sánh
- **Thêm vế v_j vào câu tính chất (mới):**
  - Viết lại thành: "Mỗi a_ij góp vào đúng một y_i; mỗi v_j góp vào mọi y_i có a_ij ≠ 0."
  - Câu này lặp lại cột cuối của lec02-s01-11 ("a_ij: 1; v_j: ≤ N"). Nó cho sinh viên lý do thật để Map phải có v: v_j cần ở nhiều chỗ, nên không thể "gom" v_j như gom bản ghi.
- **Tô màu theo vai trò chỉ số** (giữ đề xuất cũ):
  - Màu cam cho khóa: ô w và ô "?".
  - Màu xanh cho chỉ số được cộng: i bên trái, j bên phải.
  - Sinh viên thấy "?" cùng màu với w, j cùng màu với i, sẽ tự suy ra khóa là chỉ số không bị cộng, tức là hàng.
- Đổi dòng cuối thành "số hạng lấy từ: bản ghi d_i | bản ghi a_ij **và v_j (ngoài X)**".

### lec02-s04-02: Lời giải và ý tưởng
- **Sửa câu nói ngược với hình (mới).** Thay "phần nào cũng có thể chứa mọi cột" bằng: "Tác vụ không biết trước phần của mình chứa cột nào (CHIA-ĐẦU-VÀO cắt theo vị trí trong X), nên đọc cả v. Ở hình, A₂₁ chỉ dùng v₁, v₂ mà vẫn đọc 4 số."
- **Thêm lý do nhân ở Map:** "Nhân ở Map để gửi đi một số cộng được: Combine gộp 1·1 + 1·2 thành 3 ngay tại tác vụ."
- **Hình:**
  - Dưới "1·1+1·2 = 3" và "0·3+2·4 = 8" ghi nhãn nhỏ "Combine ở A₂₁" và "Combine ở A₂₂".
  - Kéo nhãn A₂₁, A₂₂ xuống giữa hàng 3–4. Thay khung đậm của hàng 4 bằng nền vàng nằm *trong* hai khối.
  - Bên phải cột 4 ghi "1·4, 0·4, 1·4, 2·4", hoặc thêm nhãn "×v₄".
  - Thêm nhánh thứ ba: bốn hộp nhỏ "(4,1): 1 · (4,2): 2 · (4,3): 0 · (4,4): 8", nhãn "4 reducer, không ai đủ y₄ ✗".
- **Lượt bấm:** (1) khóa cột → 16 ✗; (2) khóa (i, j) ✗; (3) khóa hàng → 3 + 8 = 11 ✓.

### lec02-s04-03: Mã giả
- **Đầu vào:** "m, r, h như CÔNG-VIỆC-MAPREDUCE; N = độ dài v; v gửi kèm tới mọi tác vụ Map (không thuộc X)". Như vậy sinh viên biết MAP-TÍCH lấy v từ đâu **(mới)**.
- **Combine:** ghi tường minh, cùng cách ghi với lec02-s05-02 (CHẠY-MAP-CÓ-COMBINE(·, MAP-TÍCH, REDUCE-CỘNG)). Nếu giữ dạng chú thích, thì lec02-s05-02 phải nói rằng nó viết dòng 1 này ra đầy đủ.
- **Chú thích dòng 2 (mới):** thêm "▷ chạy ở máy điều phối". Phần "cần 8N byte" chuyển xuống dải Cài đặt.
- **Dòng "Lưu ý":** chuyển sang dải Cài đặt (xem Ngân sách trang).

### lec02-s04-04: Chạy tay
- **Lượt bấm:**
  - Lượt 1–4 chỉ hiện hai cột Map.
  - Ở lượt k, khối A_k trong ma trận bên phải sáng lên. **(Mới)** Cùng lúc đó, trong dòng v = (1, 2, 3, 4), hai số khối A_k dùng được tô đậm, hai số còn lại tô xám. Ví dụ A₁₁: 1, 2 đậm, 3, 4 xám. Sinh viên thấy tận mắt "đọc 4, dùng 2" ở từng tác vụ. Đó chính là nguồn của "8 số không dùng" ở lec02-s04-06.
  - Lượt 5 hiện cột "Sau Combine", nhãn "COMBINE = REDUCE-CỘNG". Nhờ vậy H: 16 → 8 hiện đúng lúc nó xảy ra.
- Tô vàng hàng 4 của ma trận bên phải, cùng màu với hai ô đã viền trong bảng.
- Một dòng: "m = 4, r = 2, h(i) = i mod 2: tác vụ Reduce 0 nhận L₂, L₄".

### lec02-s04-05: Tính đúng
- **Phân phối:** đổi "chỉ chuyển chỗ" thành "h là hàm: mọi cặp khóa i về một tác vụ, chỉ chuyển chỗ". Như ở lec02-s02-07, chính điều này làm cho "đủ L_i" đúng.
- **Thêm dẫn chiếu:**
  - Map: "mỗi bản ghi ở đúng một phần (CHIA-ĐẦU-VÀO)".
  - Combine: "lec02-s03-04".
  - Reduce: "Bổ đề, thứ tự tùy ý".

### lec02-s04-06: Chi phí (ưu tiên cao nhất)

**1. Sửa thanh I:**
- Đoạn bản sao v (16 ô) chia đôi: 8 ô tô đặc nhãn "dùng", 8 ô gạch chéo nhãn "không dùng (ví dụ)".
- Bỏ nhãn "nửa là bản sao v". Thay bằng **(mới)** "mN : n = m : (n/N); ví dụ 4 : 4". Sinh viên sẽ hiểu rằng với ma trận thưa (ít phần tử mỗi hàng) và nhiều tác vụ, bản sao v lấn át bản ghi. Đây là lý do thứ hai, ngoài bộ nhớ, để sang mạch 5.

**2. Bảng nhỏ dưới ba lưới, thêm một cột trung bình:**

| | tốt nhất | ví dụ | trung bình (X xếp ngẫu nhiên) | xấu nhất |
|---|---|---|---|---|
| H | 4 | 8 | ≈ 11,6 | 16 |
| v không dùng | 0 | 8 | ≈ 4,4 | 12 |

- **Cách tính trung bình (mới), để ghi chú dưới bảng:**
  - Mỗi phần là 4 trong 16 vị trí. Một hàng (4 phần tử) vắng mặt ở phần đó với xác suất C(12,4)/C(16,4) = 495/1820 ≈ 0,27.
  - Vậy mỗi phần chạm trung bình 4·0,73 ≈ 2,9 hàng, và H ≈ 4·2,9 ≈ 11,6.
  - Tính tương tự cho cột: mỗi phần chạm ≈ 2,9 cột, nên bỏ ≈ 1,1 số của v. Bốn phần bỏ ≈ 4,4 số.
- **Câu tổng quát:** "Hàng có d phần tử, d ≪ m: các phần tử gần như rơi vào d phần khác nhau, nên H ≈ n và Combine gần như vô ích."

**3. Nguồn gốc ba trường hợp:** "CHIA-ĐẦU-VÀO cắt đoạn liền nhau: X sắp theo hàng → tốt nhất; sắp theo cột → xấu nhất; xếp ngẫu nhiên → trung bình."

**4. Thời gian** (mô hình lec02-s02-09, mỗi phép cộng τ, giả sử r = 2):
- Một máy: n − N = 12 phép cộng.
- Có Combine: Map 2 phép cộng mỗi tác vụ; Reduce 1 phép cộng mỗi khóa, 2 khóa mỗi tác vụ. Tổng T ≈ 4τ.
- **Lệch tải:** không Combine thì reducer hàng i nhận cả hàng, nên hàng dày làm chậm cả pha (lec02-s02-10). Có Combine thì mỗi hàng nhận không quá m giá trị.

**5. Câu nối:** sửa dòng bộ nhớ (hiện đang xuống dòng lỗi) thành "Bộ nhớ mỗi tác vụ 8N byte; N = 10¹² → 8 TB, vượt xa bộ nhớ một máy: giả thiết 'v vừa bộ nhớ' hỏng → mạch 5 cắt v".

**6. Lượt bấm:** (1) thanh I, công thức I, C; (2) ba lưới, bảng H; (3) thời gian, bộ nhớ, câu nối.

**7. Nếu thiếu chỗ:**
- Rút "(1) bản ghi · (2) bản sao v" vào ngoặc dưới công thức.
- Bỏ dòng "v không dùng" trong bảng, chỉ giữ chú thích "0 · 8 · 12" dưới thanh I.

### lec02-s04-07: Bài tập
- Tiêu đề ghi "Bài tập 02.2", theo lec02-s08-06 và giống lec02-s06-06, lec02-s07-10.
- Thêm một trường hợp số có cả ma trận chữ nhật lẫn hàng vắng:
  - A = [[1, 2], [0, 0], [3, 0]], lưu thưa nên n = 3; v = (1, 2); m = 2.
  - Y chỉ có khóa 1 và 3; dòng 2 tạo 3 số 0; y = (5, 0, 3); I = 3 + 2·2 = 7.
  - Trang còn trống hơn nửa nên đủ chỗ.
  - Trường hợp này cho dòng 2 của mã giả một tình huống thật.
- **(Mới, tùy chọn)** Một câu hỏi phụ: "N₂ ≪ N₁ hay N₁ ≪ N₂ thì giả thiết bộ nhớ dễ thỏa hơn?" (Đáp: N₂ nhỏ, vì Map giữ v ∈ ℝ^{N₂}; y ∈ ℝ^{N₁} chỉ nằm ở máy điều phối.) Bài khi đó luyện được cả chi phí lẫn bộ nhớ, không chỉ đổi tên chiều.

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng có 11 + 12 + 10 + **8** + 5 + 7 + 11 + 8 = **72 trang**, đúng trần. Mạch 9 là bài tập trên lớp nên không tính.

- **Phương án A, không thêm trang (khuyến nghị):**
  - Đổi tiêu đề lec02-s04-05 thành "Cài đặt và tính đúng". Vị trí này nằm ngay sau chạy tay và trước đánh giá, đúng trình tự.
  - Đặt dải bốn dòng trước bất biến:
    1. Gửi v một lần mỗi tác vụ (bộ đệm phân tán Hadoop, biến broadcast Spark). MAP-TÍCH nạp v khi tác vụ khởi động; đây là nguồn của mN.
    2. Giữ v dạng mảng j ↦ v_j (chuyển từ lec02-s04-03).
    3. Lưu thưa: n là số phần tử khác 0, hàng toàn 0 không sinh cặp.
    4. Dòng 2–4 chạy ở máy điều phối, cần 8N byte. Khi N lớn, để Y trên hệ thống tệp phân tán và đọc hàng vắng là 0.
  - Trang còn trống dưới chuỗi y₄, đủ chỗ. Bỏ dòng "Lưu ý" ở lec02-s04-03.
- **Phương án B, tách lec02-s04-06 thành hai trang** (chi phí I/H gồm ba trường hợp và trung bình; thời gian, bộ nhớ, câu nối):
  - Thêm 1 trang. Đổi lại, **gộp lec02-s04-01 vào lec02-s04-02**:
    - Bảng rút còn 4 dòng (tổng, chạy theo, khóa, số hạng lấy từ), đặt trên cùng với câu hỏi.
    - Lượt bấm 1 hiện "Lời giải (B)" và hình.
    - Kiểu hỏi rồi giải trên cùng một trang đã dùng ở lec02-s01-10, lec02-s06-03.
  - Mạch 4 vẫn 8 trang, tổng vẫn 72.
  - Chọn B nếu sau khi áp các đề xuất, lec02-s04-06 quá dày.

Các đề xuất khác (nhãn, màu, lượt bấm, câu nối, trường hợp số) đều nằm trên các trang hiện có.

---

## Thứ tự ưu tiên

1. **lec02-s04-06:**
   - Sửa thanh I (dùng / không dùng; 0 · 8 · 12).
   - Bỏ nhãn "nửa", thay bằng tỉ lệ m : (n/N).
   - Thêm nguồn gốc ba trường hợp, trường hợp trung bình (H ≈ 11,6), thời gian theo pha, câu nối "8 TB > bộ nhớ một máy → mạch 5".
2. **Dải Cài đặt** trên lec02-s04-05 (phương án A), có dòng về máy điều phối.
3. **lec02-s04-02:**
   - Sửa câu "phần nào cũng có thể chứa mọi cột".
   - Thêm lý do nhân ở Map và nhãn Combine dưới 3 và 8.
   - Thêm nhánh khóa (i, j) và lượt bấm.
4. **lec02-s04-04:** tô đậm hoặc xám các số của v theo từng khối; cho Combine một lượt bấm riêng; ghi r, h.
5. **lec02-s04-03:** đầu vào nêu cách nhận v, m, r, h, N; ghi Combine thống nhất với lec02-s05-02.
6. **lec02-s04-07:** ghi mã 02.2, thêm trường hợp số có hàng vắng. **lec02-s04-01:** thêm vế v_j vào câu tính chất, tô màu vai trò chỉ số. **lec02-s04-05:** "h là hàm" và dẫn chiếu.

---

## Chấm điểm

Nội dung không đổi so với lần trước, nên điểm giữ nguyên. Bốn điểm mới đều là chỗ hở đã có từ trước, không phải lỗi mới phát sinh.

- **Ý đồ của mạch** và **Hiểu trực quan thuật toán** vẫn dưới 9. Mục Kể lại còn nhiều chỗ "không rút ra được":
  - Vì sao nhân ở Map; vì sao đọc cả v khi khối chỉ dùng nửa.
  - "8 số không dùng"; nguồn gốc ba trường hợp; thời gian và trung bình.
  - Câu nối sang mạch 5 chỉ đoán được.
- **Liên kết ví dụ–toán** vẫn dưới 9 vì ý 3 chưa trọn: thanh I mâu thuẫn với nhãn, và tỉ lệ "nửa" dễ bị hiểu nhầm là luôn đúng.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,0 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,0 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 7,5 |
