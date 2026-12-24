# Nhận xét của Claude CLI (thay Codex): mạch 4 "Nhân ma trận–véc-tơ theo hàng", Bài 02 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `378d244`; 8 trang (lec02-s04-00, lec02-s04-01, lec02-s04-02, lec02-s04-03, lec02-s04-04, lec02-s04-05, lec02-s04-06, lec02-s04-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-23-vong2.md`.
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

Lần này bản dựng đã có thay đổi thật. Lần trước tôi không thấy đề xuất nào được thực hiện. Lần này tôi thấy **1 đề xuất làm đủ, 5 đề xuất làm một phần, 10 đề xuất chưa làm**. Các sửa đổi đáng giá nhất:

- **lec02-s04-02:** hình ghi rõ "1·1+1·2 = 3" và "0·3+2·4 = 8" rồi dồn về "khóa 4: 11". Hai số "1, 2" dễ nhầm với v₁, v₂ đã được thay.
- **lec02-s04-06:** đã tính C = I + H = 32 + 8 = 40. Có thêm nhãn "như không Combine" và dòng bộ nhớ "8N byte, N = 10¹²: 8 TB".
- **lec02-s04-03:** chú thích dòng 2 cho biết khi nào có hàng vắng ("hàng toàn 0, lưu thưa: không cặp"). Dòng "Lưu ý" bỏ cụm "một đoạn v" khó hiểu.
- **lec02-s04-04:** có lý do cho H: "16 → 8, mỗi khối cắt 2 hàng".

Ba lỗ hổng lớn vẫn còn:
1. Bước **Cài đặt** vẫn thiếu.
2. Thanh I ở **lec02-s04-06** vẫn gạch cả 16 số của bản sao v, nhưng nhãn ghi "8 số không dùng".
3. Phần đánh giá chưa có **thời gian theo pha và trường hợp trung bình**.

---

## Kể lại như sinh viên

*(Tôi đóng vai sinh viên đã học mạch 1–3 và chỉ đọc 8 trang này.)*

### 1. Ý đồ của phần này

- **Vấn đề:** ta cần tính y = Av khi các bản ghi (i, j, a_ij) nằm rải trên nhiều máy. Mỗi y_i là một tổng có số hạng ở nhiều máy, giống c(w) của đếm từ. Khác biệt là mỗi số hạng còn cần v_j, một dữ liệu nằm ngoài các bản ghi.
- **Cách giải và trình tự:**
  1. Chọn khóa sao cho mọi số hạng của y_i về cùng một reducer.
  2. Viết mã giả, chạy tay trên ma trận 4×4.
  3. Chứng minh đúng bằng bất biến.
  4. Tính lượng đọc I, lượng gửi H và chi phí C.
- **Điểm dừng:** dòng cuối lec02-s04-06 cho thấy mỗi tác vụ phải giữ cả v, tức 8 TB khi N = 10¹². Tôi *đoán* đây là lý do sang mạch 5. Nhưng trang không nói 8 TB vượt bộ nhớ một máy (bộ nhớ một máy chỉ xuất hiện ở lec02-s05-01). Trang cũng không nói "giả thiết v vừa bộ nhớ" sụp đổ. → **Câu nối sang cải tiến: không rút ra được từ trang chiếu (lec02-s04-06), chỉ đoán được.**

### 2. Các phương pháp

**(a) Khóa cột (bị loại, lec02-s04-02)**
- Ý tưởng: gom các tích theo cột j.
- Cách làm: bốn tích của cột 4 (4, 0, 4, 8) về một hộp, cộng được 16.
- Vì sao sai: 16 lấy số hạng của bốn hàng khác nhau, nên "khác y₄".
- Chỗ vướng nhỏ: cột nét đứt ghi a_i4 = 1, 0, 1, 2, còn bên phải ghi 4, 0, 4, 8. Trang không ghi "×v₄", tôi phải tự nhân.

**(b) Khóa (i, j) (bị loại, lec02-s04-02)**
- Mỗi ô là một khóa, nên mỗi reducer nhận đúng một tích. Chữ trên trang chỉ ghi "không cộng gì".
- Hệ quả "không reducer nào có đủ y₄" tôi phải tự suy ra. Hình không vẽ trường hợp này. Kể lại được, nhưng chưa trực quan.

**(c) Khóa hàng: NHÂN-MA-TRẬN-VÉC-TƠ, MAP-TÍCH, REDUCE-CỘNG (lec02-s04-02 → lec02-s04-04)**
- Ý tưởng: mỗi tích a_ij·v_j mang khóa là hàng i, nên mọi số hạng của y_i về cùng một reducer.
- Các bước:
  1. Ở lần gọi đầu, mỗi tác vụ Map đọc cả v vào bộ nhớ (m tác vụ, m bản sao).
  2. Với mỗi bản ghi, tác vụ nhân phần tử với v_j rồi phát cặp (hàng, tích).
  3. Combine cộng các tích cùng hàng trong tác vụ. Ví dụ: A21 gửi (4, 3), A22 gửi (4, 8).
  4. Hệ thống gom theo hàng: L₄ = [3, 8].
  5. Reduce cộng: y₄ = 11.
  6. Chương trình chính tạo véc-tơ toàn 0 rồi ghi tổng của từng hàng vào. Hàng toàn 0 thì ma trận lưu thưa không có bản ghi, nên không có cặp, và y_i giữ giá trị 0.
- Vì sao đúng: mỗi bản ghi góp vào đúng một y_i, và mọi số hạng của y_i cùng mang khóa i.
- Khác đếm từ ở hai chỗ: giá trị gửi đi là tích chứ không phải số 1, và mỗi tác vụ phải giữ một bản sao v.

**Những chỗ tôi không kể lại được:**
- **Vì sao nhân ở Map** chứ không gửi (i, a_ij) cho reducer tự nhân: **không rút ra được từ trang chiếu (lec02-s04-02).** Trang chỉ nêu sự việc: "Map nhân; Combine, Reduce chỉ cộng". Trang không nêu lý do: tích là số cộng được, nên Combine dùng được.
- **Hàng 4 về tác vụ Reduce nào:** **không rút ra được từ trang chiếu (lec02-s04-04).** Trang không ghi r và h. Chỗ này nhẹ.
- **"8 số không dùng" là 8 số nào:** **không rút ra được từ trang chiếu (lec02-s04-06).**
  - Cả đoạn bản sao v (16 số) bị gạch, trong khi nhãn ghi 8.
  - Con số 8 chỉ đúng cho trường hợp "ví dụ". Thanh I lại nằm trên cả ba lưới với chú thích "cùng I = 32".
  - Tôi tự tính được rằng tốt nhất thừa 0 số, xấu nhất thừa 12 số. Trang không ghi điều này.
- **Cái gì sinh ra ba trường hợp:** kể được một phần từ màu của ba lưới (phần theo hàng, theo khối, theo cột). Phần **vì sao** đầu vào bị chia như thế thì **không rút ra được từ trang chiếu (lec02-s04-06)**: CHIA-ĐẦU-VÀO cắt đoạn liền nhau, nên thứ tự bản ghi trong X quyết định hình dạng phần.
- **Thời gian theo pha, tải của reducer, lệch tải, trường hợp trung bình:** **không rút ra được từ trang chiếu (lec02-s04-06).** Trang chỉ ghi "n phép nhân". Mạch 2 đã dạy T_P (lec02-s02-09) và lệch tải (lec02-s02-10).

### 3. Các công thức chính

- **y_i = Σ_j a_ij v_j (lec02-s04-01)**
  - y_i là thành phần thứ i của kết quả. Mỗi số hạng là phần tử ở hàng i, cột j nhân với v_j.
  - Tổng chạy theo j, hàng i đứng yên, nên hàng là khóa. Kể được.
  - Chữ i đổi vai giữa hai cột của bảng. Bên c(w), i là chỉ số được cộng. Bên y_i, i là khóa. Trang không đánh dấu sự đổi vai này.
- **Dòng "số hạng cần: d_i | a_ij, v_j" (lec02-s04-01):** đoán được rằng ở đây số hạng cần thêm v_j. Trang không nói v_j nằm ngoài X, nên hệ quả "Map phải đọc v" chỉ hiện ở tiêu đề trang sau.
- **I = n + mN (lec02-s04-06)**
  - (1) n bản ghi đọc vào.
  - (2) m tác vụ, mỗi tác vụ đọc trọn v gồm N số.
  - Ví dụ: m = 4 cho 16 + 16 = 32.
  - **Kể được đầy đủ:** I đi tiếp vào C = I + H = 32 + 8 = 40, khớp với C ở lec02-s01-07.
- **H có Combine, "cộng số hàng mỗi phần chạm tới" (lec02-s04-06)**
  - Ba trường hợp: 4·1 = 4, 4·2 = 8, 4·4 = 16. Trường hợp xấu nhất bằng n, "như không Combine". Kể được.
  - Đây chính là chặn dưới Σ|K(Z_p)| ở lec02-s03-05, nhưng trang không nói ra.
- **Bộ nhớ 8N byte (lec02-s04-06):** mỗi số 8 byte, N = 10¹² cho 8 TB. Kể được phép tính. Ý nghĩa ("không vừa một máy") thì không có trên trang.
- **Chuỗi y₄: 1 + 2 + 0 + 8 → 3 + 8 → 11 (lec02-s04-05):** kể được. Đây là chỗ ví dụ nối với bất biến tốt nhất.
- **I = n + mN₂ (lec02-s04-07):** kể được: v dài N₂.

---

## Đối chiếu với nhận xét trước

| Đề xuất lần trước | Trang | Hiện trạng | Đánh giá |
|---|---|---|---|
| Đồng bộ hình: thêm "→ 3", "→ 8", thay "1, 2" | lec02-s04-02 | **Đã làm** | Tốt. "1·1+1·2 = 3" và "0·3+2·4 = 8" đặt đúng dưới hai nửa của hàng 4, mũi tên về "khóa 4: 11". |
| Sửa ranh giới khối hàng 4 | lec02-s04-02 | Chưa làm | Nhãn A21, A22 vẫn nằm ở hàng 3, khung đậm của hàng 4 trông như một dải riêng ngoài khối. |
| Vẽ minh họa khóa (i, j) | lec02-s04-02 | Chưa làm | — |
| Dòng lý do nhân ở Map | lec02-s04-02 | Chưa làm | Mới có câu nêu sự việc, chưa có lý do. |
| Lượt bấm cho hình (cột ✗, (i, j) ✗, hàng ✓) | lec02-s04-02 | Chưa làm | Hình hiện một lần. |
| Tô màu vai trò chỉ số, đổi "số hạng cần" | lec02-s04-01 | Chưa làm | — |
| Ghi Combine tường minh, thống nhất với lec02-s05-02 | lec02-s04-03 | Chưa làm | Hai trang liền nhau vẫn dùng hai cách ghi. |
| Đầu vào nêu m, r, h | lec02-s04-03 | Chưa làm | — |
| Viết lại và chuyển dòng "Lưu ý" | lec02-s04-03 | **Một phần** | Nội dung mới rõ hơn ("tra cột j của bản ghi"), nhưng vẫn nằm trên trang mã giả. |
| Cho dòng 2 (hàng vắng) một tình huống | lec02-s04-03 | **Một phần** | Chú thích "hàng toàn 0, lưu thưa: không cặp" giải thích được khi nào có hàng vắng. Vẫn chưa có ví dụ số. |
| Combine lượt bấm riêng; ma trận sáng theo lượt | lec02-s04-04 | Chưa làm | Map và Combine vẫn cùng lượt; ma trận tĩnh. |
| Ghi r, h; lý do "16 → 8" | lec02-s04-04 | **Một phần** | Có "mỗi khối cắt 2 hàng". Chưa có r, h. |
| Trang hoặc dải Cài đặt | mới | Chưa làm | — |
| Dẫn chiếu trong cột "Lý do" | lec02-s04-05 | Chưa làm | — |
| Sửa thanh I và chương "Chi phí" | lec02-s04-06 | **Một phần** | Đã thêm C = 40, "như không Combine", 8 TB. Chưa sửa "8 số không dùng" (chỉ thêm nhãn "nửa là bản sao v"). Chưa có nguồn gốc ba trường hợp, thời gian, trung bình, câu nối tường minh. |
| Mã bài tập 02.2, trường hợp số có hàng vắng | lec02-s04-07 | Chưa làm | Xem ghi chú về lượt bấm ở dưới. |

Ghi chú về lượt bấm ở lec02-s04-07: tôi rút lại đề xuất cho lời giải hiện theo lượt bấm. Các trang bài tập cuối mạch khác (lec02-s02-11, lec02-s05-04, lec02-s06-06, lec02-s07-10) đều hiện lời giải cùng lúc, nên giữ như hiện tại là nhất quán với cả bài.

---

## Kiểm trình tự trình bày (NT-DSFA-14)

Mạch 4 là thuật toán chính, nên phải đi đủ vòng.

| Bước chuẩn | Trang | Hiện trạng | Lệch? |
|---|---|---|---|
| Bài toán | lec02-s04-01 (gốc ở lec02-s01-09) | y_i đặt song song c(w) | Không |
| Ví dụ | lec02-s04-02 | Ma trận 4×4, v = (1, 2, 3, 4) dùng lại từ mạch 1 | Không |
| Ứng dụng | lec02-s01-11 | Không nhắc lại, đúng quy tắc | Không |
| Tính chất của bài toán | lec02-s04-01 | "Mỗi bản ghi góp vào đúng một y_i" | Lệch nhẹ: không rút ra hệ quả (H ≤ n, Combine gộp được trong một phần) |
| Ý tưởng | lec02-s04-02 | Khóa hàng; Map đọc cả v | Lệch nhẹ: thiếu lý do nhân ở Map |
| Mã giả: hàm con có tên, gọi lại | lec02-s04-03 | Gọi lại CÔNG-VIỆC-MAPREDUCE, REDUCE-CỘNG; MAP-TÍCH mới | Lệch nhẹ: Combine chỉ có trong chú thích; MAP-TÍCH giữ trạng thái theo tác vụ, ngoài mô hình MAP(κ, x) |
| Chạy tay ngay sau mã giả, hiện dần | lec02-s04-04 | Đúng chỗ, 6 lượt bấm | Lệch nhẹ: Map và Combine cùng lượt; ma trận tĩnh; không dẫn chiếu dòng mã giả |
| Hình hiện dần | lec02-s04-02, lec02-s04-06 | Hai hình nhiều thành phần hiện một lần | **Lệch** |
| Cài đặt | — | Chỉ có dòng "Lưu ý" trên trang mã giả | **Thiếu bước** |
| Đánh giá: bất biến và cách giữ | lec02-s04-05 | Bảng Bước / Lý do, chuỗi y₄ | Không |
| Đánh giá: thời gian, bộ nhớ | lec02-s04-06 | Bộ nhớ 8N byte (mới); "n phép nhân" | **Lệch:** không có T_P theo pha, tải reducer, lệch tải |
| Đánh giá: tốt nhất, xấu nhất, trung bình | lec02-s04-06 | Tốt nhất và xấu nhất của H | **Lệch:** không có trường hợp trung bình; không nói điều gì sinh ra từng trường hợp |
| Cải tiến | mạch 5 | Đi vòng rút gọn đúng | Lệch nhẹ: dòng 8 TB gợi ý nhưng chưa nối tường minh |
| Bài tập cuối mạch | lec02-s04-07 | Có | Lệch nhẹ: thiếu mã 02.2; bài quá gần hiển nhiên |

---

## Vấn đề còn lại và đề xuất theo trang

### lec02-s04-01: Bảng so sánh
- Tô màu theo vai trò chỉ số:
  - Màu cam cho "khóa": ô w và ô "?".
  - Màu xanh cho "chỉ số được cộng": i bên trái, j bên phải.

  Sinh viên thấy ô "?" cùng màu với w, còn j cùng màu với i, sẽ tự suy ra rằng khóa là chỉ số *không* bị cộng, tức là hàng.
- Đổi dòng cuối thành "số hạng lấy từ: một bản ghi d_i | bản ghi a_ij **và v_j (ngoài X)**". Dòng này dẫn thẳng sang tiêu đề lec02-s04-02.

### lec02-s04-02: Lời giải và ý tưởng
- **Hình:**
  - Kéo nhãn A21, A22 xuống giữa hàng 3–4. Thay khung đậm của hàng 4 bằng nền vàng nằm *trong* hai khối.
  - Bên phải cột nét đứt, ghi "1·4, 0·4, 1·4, 2·4" thay cho "4, 0, 4, 8", hoặc thêm nhãn "× v₄".
  - Thêm một nhánh thứ ba cho khóa (i, j): bốn hộp nhỏ "(4,1): 1 · (4,2): 2 · (4,3): 0 · (4,4): 8", nhãn "4 reducer, không ai đủ y₄ ✗".
- **Lượt bấm:** (1) khóa cột → 16 ✗; (2) khóa (i, j) ✗; (3) khóa hàng → 3 + 8 = 11 ✓.
- **Thêm lý do nhân ở Map**, thay câu "Map nhân…": "Nhân ở Map: gửi một số cộng được, nên Combine gộp 1·1 + 1·2 thành 3 trước khi gửi."

### lec02-s04-03: Mã giả
- Ghi Combine tường minh, cùng cách ghi với lec02-s05-02. Ví dụ, dòng 1 viết "CÔNG-VIỆC-MAPREDUCE(…) với CHẠY-MAP-CÓ-COMBINE(·, MAP-TÍCH, REDUCE-CỘNG)". Nếu giữ cách ghi trong chú thích thì lec02-s05-02 phải ghi rằng nó chỉ viết ra dòng 1 này.
- Đầu vào thêm "m, r, h như CÔNG-VIỆC-MAPREDUCE; N = độ dài v".
- Dòng "Lưu ý" chuyển sang dải Cài đặt (xem Ngân sách trang).

### lec02-s04-04: Chạy tay
- **Lượt bấm:**
  - Lượt 1–4 chỉ hiện hai cột Map. Ở lượt k, khối A_k của ma trận bên phải sáng lên.
  - Lượt 5 hiện cột "Sau Combine", nhãn "COMBINE = REDUCE-CỘNG". Như vậy H: 16 → 8 hiện đúng lúc nó xảy ra.
- Tô vàng hàng 4 của ma trận bên phải, cùng màu với hai ô đã viền trong bảng.
- Ghi "m = 4, r = 2, h(i) = i mod 2: Reduce 0 nhận L₂, L₄". Một dòng, không cần hình.

### lec02-s04-05: Tính đúng
- Thêm dẫn chiếu vào cột "Lý do":
  - Map: "mỗi bản ghi ở đúng một phần (CHIA-ĐẦU-VÀO)".
  - Combine: "lec02-s03-04".
  - Reduce: "Bổ đề, thứ tự tùy ý".

### lec02-s04-06: Chi phí (ưu tiên cao nhất)
- **Sửa thanh I:**
  - Đoạn bản sao v (16 số) chia đôi: 8 ô tô đặc nhãn "dùng", 8 ô gạch chéo nhãn "không dùng (ví dụ: mỗi khối đọc 4, dùng 2)".
  - Dưới ba lưới thêm dòng "v không dùng: 0 · 8 · 12".

  Sinh viên khi đó thấy chia theo hàng tốt *cả* về H *lẫn* về v thừa, và vấn đề còn lại chỉ là bộ nhớ. Đây đúng là lối sang mạch 5.
- **Nguồn gốc ba trường hợp:** "CHIA-ĐẦU-VÀO cắt đoạn liền nhau: X sắp theo hàng → tốt nhất; theo cột → xấu nhất".
- **Trường hợp trung bình:** "X xếp ngẫu nhiên, N lớn: hai bản ghi cùng hàng hiếm khi chung một phần, nên H ≈ n, Combine gần như vô ích".
- **Thời gian** (mô hình lec02-s02-09):
  - Map: n/m = 4 phép nhân và 2 phép cộng mỗi tác vụ.
  - Reduce: mỗi khóa 1 phép cộng.
  - Lệch tải: có Combine thì reducer hàng i nhận không quá m giá trị dù hàng rất dày; không Combine thì nhận cả hàng.
- **Câu nối:** sửa dòng bộ nhớ, hiện đang xuống dòng lỗi ở ": 8 TB", thành "Bộ nhớ mỗi tác vụ: 8N byte; N = 10¹² → 8 TB > 64 GB một máy: giả thiết hỏng → mạch 5 cắt v".
- **Lượt bấm:** (1) thanh I và công thức I, C; (2) ba lưới và H; (3) thời gian, bộ nhớ và câu nối.
- Nếu thiếu chỗ: rút "(1) bản ghi · (2) bản sao v" vào ngoặc dưới công thức. Bỏ nhãn "nửa là bản sao v" vì thừa khi thanh đã chia đôi.

### lec02-s04-07: Bài tập
- Tiêu đề ghi "Bài tập 02.2", theo lec02-s08-06 và giống lec02-s06-06, lec02-s07-10.
- Thêm một trường hợp số có cả ma trận chữ nhật lẫn hàng vắng:
  - A = [[1, 2], [0, 0], [3, 0]], lưu thưa nên n = 3; v = (1, 2); m = 2.
  - Y chỉ có khóa 1 và 3. Dòng 2 tạo 3 số 0, và y = (5, 0, 3).
  - I = 3 + 2·2 = 7.

  Trường hợp này cho dòng 2 của mã giả một tình huống thật. Trang còn trống hơn nửa nên đủ chỗ.

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng vẫn có 11 + 12 + 10 + **8** + 5 + 7 + 11 + 8 = **72 trang**, đúng trần.

- **Phương án A, không thêm trang (khuyến nghị):**
  - Đổi tiêu đề lec02-s04-05 thành "Cài đặt và tính đúng".
  - Đặt dải ba dòng ở đầu trang, trước bất biến:
    1. Nạp v một lần mỗi tác vụ (bộ đệm phân tán Hadoop, biến broadcast Spark): nguồn của mN.
    2. Giữ v dạng bảng j ↦ v_j: chuyển từ lec02-s04-03.
    3. Lưu thưa: n là số phần tử khác 0, hàng toàn 0 không sinh cặp.
  - Trang hiện còn trống dưới chuỗi y₄, đủ chỗ.
  - Bỏ dòng "Lưu ý" ở lec02-s04-03.
- **Phương án B, trang Cài đặt riêng:** thêm 1 trang sau lec02-s04-04. Đổi lại, **gộp lec02-s04-01 vào lec02-s04-02**: bảng rút còn 4 dòng, câu hỏi ở trên; lượt bấm 1 hiện "Lời giải (B)" và hình. Cách hỏi rồi giải trên cùng một trang theo lượt bấm đã dùng ở lec02-s01-10. Mạch 4 vẫn 8 trang, tổng vẫn 72.

Mọi đề xuất khác (nhãn, màu, lượt bấm, câu nối, trường hợp số) đều nằm trên các trang hiện có.

## Thứ tự ưu tiên

1. **lec02-s04-06:** sửa thanh I (dùng / không dùng: 0 · 8 · 12), nguồn gốc ba trường hợp, trường hợp trung bình, thời gian theo pha, câu nối "8 TB > bộ nhớ → mạch 5".
2. **Dải Cài đặt** (phương án A) và chuyển dòng "Lưu ý".
3. **lec02-s04-02:** dòng lý do nhân ở Map; nhánh khóa (i, j); lượt bấm; ranh giới khối của hàng 4.
4. **lec02-s04-04:** cho Combine một lượt bấm riêng; ma trận sáng theo khối; ghi r, h.
5. **lec02-s04-07:** ghi mã 02.2, thêm trường hợp số có hàng vắng. **lec02-s04-03:** ghi Combine thống nhất với lec02-s05-02.
6. **lec02-s04-01:** tô màu vai trò chỉ số. **lec02-s04-05:** dẫn chiếu trong cột Lý do.

---

## Chấm điểm

- Ý đồ và Hiểu trực quan tăng nhẹ nhờ hình lec02-s04-02 và dòng bộ nhớ, nhưng vẫn dưới 9. Mục Kể lại còn ba chỗ "không rút ra được": vì sao nhân ở Map, "8 số không dùng", thời gian / trường hợp trung bình. Câu nối sang mạch 5 chỉ đoán được.
- Liên kết ví dụ–toán tăng vì I đã đi vào C = 40. Vẫn dưới 9 vì ý 3 chưa đủ: thanh I mâu thuẫn với nhãn, và vai trò của i chưa được đánh dấu.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,0 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,0 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 7,5 |
