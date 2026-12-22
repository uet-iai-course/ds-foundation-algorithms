# Nhận xét của Claude CLI (thay Codex): mạch 4 "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9`; 7 trang (lec12-s04-00, lec12-s04-01, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-gd3-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 6,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/4

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 7 trang của phần này, đúng thứ tự trình chiếu (lec12-s04-00, lec12-s04-01, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s04-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
**Báo cáo nhận xét bản chỉnh sửa mạch 4: "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp" (lec12-s04-00 … lec12-s04-06)**

## Kể lại như sinh viên

*Tôi đã học mạch 1–3 (có s01-09: bài toán 2 với Finance và lương 80 000). Tôi chỉ đọc chữ và hình trên 7 trang này.*

### 1. Ý đồ của phần này

Một truy vấn có nhiều điều kiện, ví dụ "khoa Comp. Sci. **và** lương từ 90 000". Mỗi điều kiện có chỉ mục riêng và trả về một tập định danh. Thay vì đọc bản ghi của một điều kiện rồi lọc, ta giao các tập định danh trước, sau đó chỉ đọc khối của phần giao (khối 4 thay vì khối 1, 3, 4). Muốn giao nhanh thì xếp hai danh sách tăng dần rồi trộn bằng hai con trỏ. Mạch đi theo thứ tự: tính chất (s04-01), thuật toán TRỘN (s04-02), chạy tay (s04-03), cài đặt (s04-04), tính đúng và chi phí (s04-05), bài tập (s04-06).

Những chỗ tôi không kể lại được:
- **Đầu vào/Đầu ra của bài toán: không rút ra được từ trang chiếu (lec12-s04-00).** Phụ đề vẫn trộn bài toán với lời giải ("xếp tăng rồi trộn, chỉ đọc khối của phần giao"), nên tôi phải lật lại s01-09.
- **Giao trước có thật sự rẻ hơn lọc sau không, rẻ hơn bao nhiêu: không rút ra được từ trang chiếu (lec12-s04-01, lec12-s04-03, lec12-s04-05).**
  - s04-05 giờ cho tổng của giao trước là 12,3 ms, nhưng không trang nào cho thời gian của lọc sau.
  - Nếu tôi tự tính lọc sau theo cách s01-09 đã dạy ("riêng Finance: 2·4,1 = 8,2 ms", tức chỉ đếm khối bản ghi), tôi được 3·4,1 = **12,3 ms**, đúng bằng con số của giao trước. Tôi sẽ kết luận giao trước không lợi gì.
- **Vì sao trang tính chất có năm dòng và mỗi dòng dẫn tới quyết định gì: không rút ra được từ trang chiếu (lec12-s04-01).**

### 2. Các phương pháp và thuật toán

**(a) Lọc sau** (chỉ có tên, ở s04-01 và s04-03)
- Ý tưởng tôi đoán được: tra chỉ mục Comp. Sci., đọc khối của từng bản ghi tìm được, rồi kiểm lương trong bộ nhớ.
- Các bước và chi phí: **không rút ra được từ trang chiếu (lec12-s04-01, lec12-s04-03).** Tôi chỉ đối chiếu được "lọc sau: khối 1, 3, 4" với nhãn khối dưới 1, 7, 11.

**(b) Giao trước, tức quy trình đầy đủ của bài toán 2**
- Ý tưởng: lấy hai tập định danh, xếp tăng, trộn, rồi đọc khối của phần giao.
- Các bước:
  1. Tra hai chỉ mục, mỗi chỉ mục cho một danh sách.
  2. Danh sách lương [2, 11, 4] được trả theo thứ tự lương, nên xếp lại thành [2, 4, 11] (s04-01).
  3. TRỘN với phép ∩ được {11}.
  4. Đọc khối 4. Mũi tên "11 → khối 4, đọc: khối 4" ở s04-03 là điểm mới, cho tôi thấy rõ bước này.
- Còn thiếu: bước XẾP không nằm trong mã giả nào, và không có hàm nào gọi lần lượt bốn bước trên: **không rút ra được từ trang chiếu (lec12-s04-02).**

**(c) TRỘN(L₁, L₂, ⊙)** (s04-02, s04-03)
- Ý tưởng: hai danh sách đều tăng, nên so hai phần tử đang đứng đầu. Số nhỏ hơn chắc chắn không có ở danh sách kia. Xuất hay không tùy phép toán, rồi tiến con trỏ của số đó.
- Các bước, kể bằng lời:
  1. Đặt một con trỏ ở đầu mỗi danh sách.
  2. Khi cả hai danh sách còn phần tử, so hai số đang trỏ:
     - bằng nhau: số có ở cả hai; giao và hợp xuất, hiệu không xuất; tiến cả hai con trỏ;
     - bên L₁ nhỏ hơn: số chỉ có ở L₁; hợp và hiệu xuất; tiến con trỏ L₁;
     - bên L₂ nhỏ hơn: số chỉ có ở L₂; chỉ hợp xuất; tiến con trỏ L₂.
  3. Khi một danh sách hết: nếu phép toán là hợp hoặc hiệu thì xuất phần còn lại của L₁; nếu là hợp thì xuất phần còn lại của L₂.
- Ở s04-03 tôi theo được cả năm phép so nhờ tam giác i, j, các vòng tròn đánh số và cột "i tiến / j tiến". Giờ tôi biết 5 phép so là trường hợp "nhiều nhất", và hợp cho {1, 2, 4, 7, 11}.
- Vì sao "số nhỏ hơn không có ở danh sách kia": tôi hiểu được nửa lý do (phần còn lại phía trước của danh sách kia toàn số lớn hơn, vì danh sách tăng). Nửa kia, tức các số đã bị vượt qua của danh sách kia đều nhỏ hơn số này: **không rút ra được từ trang chiếu (lec12-s04-02, lec12-s04-05).**
- Khác lọc sau ở chỗ: TRỘN chỉ làm việc trên định danh trong bộ nhớ, chưa đọc bản ghi nào.

**(d) Hàng bit và phủ định** (s04-01)
- Tôi đoán 010000001000 là tập {2, 9} viết thành bit, và "phủ định: mọi định danh còn tồn tại" là lấy tất cả định danh trừ đi tập thỏa điều kiện.
- Hai dòng này dùng vào việc gì trong mạch, và nối với bài 12.16 ra sao: **không rút ra được từ trang chiếu (lec12-s04-01, lec12-s04-06).**

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| [2, 11, 4]: 90 000 < 92 000 < 95 000 → [2, 4, 11] (s04-01) | Chỉ mục lương trả định danh theo thứ tự lương, nên phải xếp lại theo định danh. | Ai có mức lương nào: không có tên người, nên tôi không kiểm được. Bước xếp tốn gì: **không rút ra được (lec12-s04-01).** |
| Bảng ✓ (s04-02) | Mỗi kết quả so (=, <, >) quyết định có xuất cho từng phép toán hay không. | Đủ. |
| 5 = 3 + 3 − 1, nhiều nhất (s04-03) | Năm phép so là số lần so tối đa với hai danh sách dài 3. | Vì sao trừ 1, và khi nào chỉ cần ít phép so: **không rút ra được (lec12-s04-03).** |
| Bất biến "đã xét < min(L₁[i], L₂[j]), xuất đúng"; khởi tạo i = j = 1 (s04-05) | Mọi số nhỏ hơn số bé nhất đang trỏ đã được xét, và đã xuất đúng. | Vì sao bất biến đúng ngay khi i = j = 1, lý do của dòng "nhỏ hơn: không ở bên kia", và bất biến cho kết luận gì khi vòng lặp dừng: **không rút ra được (lec12-s04-05).** |
| min(\|L₁\|, \|L₂\|) tới \|L₁\| + \|L₂\| − 1 (s04-05) | Mỗi lần so tiến ít nhất một con trỏ, nên số lần so không vượt tổng độ dài. | Vì sao trừ 1, vì sao ít nhất là min, mỗi biên xảy ra với dữ liệu nào: **không rút ra được (lec12-s04-05).** |
| 2t_S + (b₁ + b₂)t_T = 8,2 ms; b_k: số khối của L_k (s04-05) | (1) hai lần định vị, (2) truyền b₁ + b₂ khối. | Hình s04-03 ghi "khối 1, 3, 4" ngay dưới L₁, nên tôi dễ hiểu "số khối của L₁" là 3. Vì sao chỉ định vị đúng hai lần cũng không được nói: **không rút ra được (lec12-s04-05).** |
| L₁ ∩ L₂ = {11}: 8,2 + (4 + 0,1) = 12,3 ms (s04-05, **mới**) | Đọc hai danh sách, cộng một lần đọc rời cho khối 4 của phần giao. | Không có con số của lọc sau để so. Theo quy ước s01-09, lọc sau cũng ra 12,3 ms: **không rút ra được kết luận "giao trước lợi hơn" (lec12-s04-05).** |

---

## Đề xuất nào đã thực hiện, thực hiện tốt đến đâu

| Đề xuất trong `nhan-xet-truoc.md` | Trạng thái | Đánh giá |
|---|---|---|
| Ưu tiên 1: chi phí đầy đủ, đặt cạnh lọc sau (s04-05) | **Làm một nửa** | Đã có tổng 12,3 ms, có chi phí đọc khối 4, khớp với mũi tên "đọc: khối 4" ở s04-03. Đây là bước tiến thật. Nhưng còn thiếu 16,4 ms của lọc sau, thiếu điều kiện để giao trước thắng, và không ghi quy ước đọc. Vì vậy câu hỏi quan trọng nhất của mạch vẫn chưa có lời đáp (xem mục cần sửa 1). |
| Ưu tiên 2: định nghĩa b_k rõ (s04-05) | **Làm một phần** | "khối L_k" đã thành "số khối của L_k". Vẫn chưa nói đây là khối chứa *danh sách định danh*, không phải khối bản ghi. Chưa nói "mỗi danh sách nằm liền nên định vị một lần". |
| Ưu tiên 3: lý do "số nhỏ hơn không có ở bên kia", đủ hai phía | **Chưa làm** | s04-02 và s04-05 vẫn giữ nguyên câu cũ. |
| Ưu tiên 4: CHỌN-HỘI gọi các hàm con; LỌC-SAU theo vòng rút gọn (s04-02) | **Chưa làm** | |
| Ưu tiên 5: phát biểu bài toán có Đầu vào/Đầu ra (s04-00) | **Chưa làm** | |
| s04-03: ∪ có nội dung cụ thể | **Làm một phần, tốt** | "∪: {1,2,4,7,11}" đã thay cho "cả ba vùng" khó hiểu. Chưa có dải "chỉ ở L₂". Trong ảnh, nhãn "chỉ ở L₂" chỉ đứng dưới ô 4; ô 2 không có. |
| s04-03: "5 = 3 + 3 − 1" ghi là nhiều nhất | **Đã làm** | Có chữ "nhiều nhất". Chưa nói *vì sao* nhiều nhất, chưa có lượt bấm cho trường hợp ít nhất. |
| s04-03: dòng lọc sau ghi kèm thời gian | **Chưa làm** | Vẫn chỉ "lọc sau: khối 1, 3, 4". |
| s04-06: sửa dấu nháy "Brooklyn" | **Đã làm** | Đạt. |
| s04-06: gợi ý chạy tay; nối phủ định với E ∖ L(φ) | **Chưa làm** | |
| s04-05: khởi tạo nêu lý do, bước kết thúc, lưới đường đi, bộ nhớ, hiện dần | **Chưa làm** | Trang vẫn hiện một lần. Dòng "Trực quan. Mỗi lần so tiến con trỏ." chỉ giải thích được cận trên, không giải thích "−1" hay min. |
| s04-01: cột hệ quả, lập luận "giao ⊆ L₁", tên người | **Chưa làm** | Trang không đổi. |
| s04-04: đoạn mã có lưu ý | **Chưa làm** | Trang không đổi. |
| Trang mới: ví dụ và vai trò; ý tưởng (vạch quét); cải tiến và cầu nối sang mạch 5 | **Chưa làm** | |
| s04-02: chú thích chạm mép khung mã | **Chưa làm** | "▷ chỉ ở L₁" vẫn sát mép phải. |

**Tóm lại:** vòng này sửa đúng chỗ ở s04-03 (∪, "nhiều nhất", mũi tên đọc khối 4) và bổ sung tổng 12,3 ms ở s04-05. Đó là những sửa tốt nhưng còn cục bộ. Mọi thay đổi về cấu trúc (bài toán, ví dụ và vai trò, ý tưởng, hàm chính, thuật toán phụ, cải tiến) vẫn chưa làm. Con số 12,3 ms mới thêm lại tạo ra một bẫy, mô tả ở mục cần sửa 1.

---

## Những chỗ cần sửa trước hết

1. **Đặt hai con số cạnh nhau, cùng một quy ước (s04-05; nhắc lại ở s04-03).**
   - **Bẫy hiện tại:** s01-09 tính chi phí mà *không* đếm việc đọc danh sách ("riêng Finance: 8,2 ms"). s04-05 thì *có* đếm. Sinh viên áp quy ước s01-09 cho lọc sau sẽ được 3·4,1 = 12,3 ms, bằng đúng 12,3 ms của giao trước.
   - **Thêm hai dòng hiện dần, cùng quy ước** "mỗi danh sách một khối liền, mỗi khối bản ghi một lần đọc rời":
     - lọc sau (chỉ mục Comp. Sci.): đọc L₁ là 4,1, cộng ba khối 1, 3, 4 là 3 · 4,1 = 12,3, tổng **16,4 ms**;
     - giao trước: đọc L₁ và L₂ là 8,2, cộng khối 4 là 4,1, tổng **12,3 ms**.
   - **Thêm một dòng chứng minh và điều kiện:**
     - Phần giao nằm trong L₁, nên khối của phần giao là tập con của khối của L₁. Số khối bớt được vì thế không âm.
     - Giao trước trả thêm một lần đọc danh sách (t_S + b₂t_T), đổi lại bớt được các khối ngoài phần giao. Nó thắng khi (số khối bớt được) · (t_S + t_T) > t_S + b₂t_T.
     - Ở ví dụ: 2 · 4,1 = 8,2 > 4,1.
   - **Thêm một dòng ở s01-09 hoặc s04-05:** "s01-09 chưa tính đọc danh sách; từ đây tính đủ".

2. **Định nghĩa b_k và lý do 2t_S (s04-05):** "b_k: số khối chứa *danh sách định danh* L_k, không phải khối bản ghi; mỗi danh sách nằm liền nên chỉ định vị một lần, tổng 2t_S". Thêm "xếp trong bộ nhớ: không đọc khối" để sinh viên biết vì sao XẾP không có mặt trong công thức.

3. **Lý do của "số nhỏ hơn không có ở bên kia", nói đủ hai phía (s04-02 lời dưới mã, hoặc dòng "duy trì" ở s04-05).** Ví dụ với L₁[i] < L₂[j]:
   - L₂[j..] > L₁[i] vì L₂ tăng;
   - L₂[..j−1] < L₁[i] vì theo bất biến, chúng đã bị vượt qua vì nhỏ hơn min.

   Viết kèm số liệu: "bước ①: 1 < 2 < 4 < 11, và chưa có số nào của L₂ bị vượt qua, nên 1 ∉ L₂".

4. **Hàm chính và thuật toán phụ (s04-02).**
   - CHỌN-HỘI(φ₁, φ₂): L₁ ← TRA-CHỈ-MỤC(φ₁); L₂ ← XẾP(TRA-CHỈ-MỤC(φ₂)); R ← TRỘN(L₁, L₂, ∩); trả ĐỌC-KHỐI(R).
   - LỌC-SAU theo vòng rút gọn: tra φ₁, đọc từng khối, kiểm φ₂; chi phí là một danh sách cộng mọi khối của L₁.

5. **Phát biểu bài toán (s04-00):** "Bài toán 2 (s01-09). Đầu vào: các điều kiện nối bằng *và*, mỗi điều kiện một chỉ mục trả tập định danh. Đầu ra: bản ghi thỏa *mọi* điều kiện, đọc ít khối nhất." Lời giải chuyển sang trang ví dụ.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Hiện trạng | Lệch |
|---|---|---|---|
| Bài toán | s04-00 | Không đổi. | **Lệch:** lời giải nằm ngay trong phát biểu; không có Đầu vào/Đầu ra. |
| Ví dụ | s04-01 (dòng đầu bảng) | Hai danh sách số, không có tên người, không có hình. | **Lệch:** không có trang ví dụ trước mã giả. Hình nối định danh với khối chỉ xuất hiện ở s04-03. |
| Ứng dụng thực tế | s04-00 (từ khóa) | "hệ CSDL, máy tìm kiếm". | **Lệch:** không câu nào nói phép trộn đóng vai trò gì, ví dụ "bộ tối ưu chọn giữa lọc sau và giao trước", hay "máy tìm kiếm tính a AND b". |
| Tính chất (có chứng minh) | s04-01 | 5 dòng cụm từ, hiện một lần. | **Lệch:** không có hệ quả, không có lập luận "giao ⊆ L₁". Dòng "định danh liên tiếp" dùng ví dụ Finance trong khi cả trang dùng Comp. Sci. Hai dòng "số giá trị" và "phủ định" thuộc mạch 5 và bài tập nhưng không ghi như vậy. |
| Ý tưởng | s04-02 (phụ đề) | Một câu. | **Lệch:** không có hình ý tưởng; lý do chỉ có một nửa. |
| Mã giả đủ bước, hàm con có tên, gọi lại | s04-02 | TRỘN đầy đủ, có bảng ✓. | **Lệch:** không có hàm chính; XẾP và ĐỌC-KHỐI không nằm trong mã giả nào. |
| Chạy tay ngay sau mã giả, hiện dần | s04-03 | Con trỏ, 5 phép so, câu hỏi, ∪ cụ thể, "nhiều nhất", mũi tên đọc khối 4. | **Đạt.** Còn thiếu dải "chỉ ở L₂" và thời gian của lọc sau. |
| Cài đặt | s04-04 | Bảng từ khóa không đổi. | **Lệch:** không có mã; "DemSoSanh, so ba ngả" và "tron từ 0" không cho biết rủi ro nào. |
| Đánh giá | s04-05 | Bất biến, phép so, chi phí giao trước 12,3 ms. | **Lệch:** thiếu kết thúc, lý do khởi tạo, dữ liệu cho tốt nhất/xấu nhất, trung bình, bộ nhớ, so với lọc sau. Trang không hiện dần. |
| Cải tiến | — | Không có. | **Lệch:** không bàn danh sách lệch kích thước hay nhiều danh sách. Không có câu nối sang s05-00 ("TRỘN tốn tới 10 000 phép so"). |
| Bài tập cuối mạch | s04-06 | Lỗi chữ đã sửa. | Lệch nhẹ: không có gợi ý; phủ định không nối về s04-01. |
| Thuật toán phụ (vòng rút gọn) | — | Lọc sau chỉ có tên. | **Lệch:** thiếu ý tưởng, mã giả và chi phí. |

---

## Góp ý theo trang

### lec12-s04-00
- Dùng phụ đề ở mục cần sửa 5.
- Thêm câu hỏi dẫn: "Comp. Sci. có 3 người, lương ≥ 90 000 có 3 người, chỉ 1 người thỏa cả hai. Đọc bản ghi rồi lọc, hay giao định danh trước?"

### Trang mới sau s04-00: "Ví dụ và vai trò: lọc sau hay giao trước"
- Lưới 12 ô của s01-09 / s05-01, có tên giảng viên, vạch chia khối 1–4.
- Hàng Comp. Sci. tô ô 1 Srinivasan, 7 Katz, 11 Brandt.
- Hàng lương ≥ 90 000 tô ô 2 (90 000), 4 Einstein (95 000), 11 Brandt (92 000), kèm mũi tên "chỉ mục trả 2 → 11 → 4". Ô 11 viền đậm.
- Bên phải là hai thanh thời gian cùng tỉ lệ, đoạn định vị màu lam và đoạn truyền màu cam như s01-08:
  - lọc sau: [L₁][khối 1][khối 3][khối 4], 16,4 ms;
  - giao trước: [L₁][L₂][khối 4], 12,3 ms.
- Dòng vai trò: "bộ tối ưu truy vấn chọn giữa hai cách; máy tìm kiếm dùng đúng TRỘN cho a AND b (mạch 5)".

### lec12-s04-01
- Thêm cột "Hệ quả, dùng ở" và hiện dần từng dòng:
  - xếp → thêm bước XẾP vào CHỌN-HỘI;
  - hội khớp ít → giao trước thắng khi …;
  - định danh liên tiếp → bitmap (mạch 5);
  - số giá trị → bitmap hay danh sách đảo;
  - phủ định → E ∖ L(φ), bài 12.16.
- Đổi ví dụ bit sang Comp. Sci.: {1, 7, 11} là 100000100010 (s05-03 dùng chính hàng này), để cả trang dùng một ví dụ.
- Thêm tên người cạnh từng mức lương.

### Trang mới trước s04-02: "Ý tưởng: vạch quét trên trục định danh"
- Trục 1..12; chấm L₁ vẽ phía trên trục, chấm L₂ phía dưới.
- Vạch đứt đặt tại min của hai số đang trỏ, trượt dần sang phải theo lượt bấm. Bên trái vạch là phần đã xét.
- Khung lập luận ở bước ①: "bên trái vạch không còn chấm L₂ nào chưa xét; bên phải, mọi chấm L₂ ≥ 2 > 1 ⇒ 1 ∉ L₂". Khung này trả lời đúng nửa lý do còn thiếu.

### lec12-s04-02
- Thêm khung CHỌN-HỘI và LỌC-SAU (mục cần sửa 4).
- Thu cỡ chữ mã hoặc nới khung để "▷ chỉ ở L₁" không chạm mép phải.

### lec12-s04-03
1. Thêm dải thứ ba "chỉ ở L₂: 2, 4" dưới dải ∖, và đặt nhãn "chỉ ở L₂" dưới **cả** ô 2 và ô 4. Viết "∪ = ba dải gộp lại: {1, 2, 4, 7, 11}" để chữ ∪ có hình đi kèm.
2. Thay "nhiều nhất" bằng "nhiều nhất: hai danh sách xen kẽ tới phần tử cuối". Thêm một lượt bấm: TRỘN([1, 7, 11], [1, 7, 11], ∩) chỉ cần 3 phép so, đúng bằng min.
3. Dòng "lọc sau: khối 1, 3, 4" ghi kèm "16,4 ms", và dòng "đọc: khối 4" ghi kèm "12,3 ms (s04-05)".

### lec12-s04-04
Dùng đoạn mã Python khoảng 15 dòng, mỗi lưu ý chỉ vào dòng mã tương ứng:
- `i < len(L1)` thay cho `≤` vì chỉ số bắt đầu từ 0;
- mỗi vòng có hai phép so (`==` rồi `<`) nhưng đếm là **một** phép so ba ngả, để khớp với số 5;
- ∖ không đối xứng nên thứ tự đối số quan trọng;
- kiểm đầu vào tăng nghiêm ngặt, nối với bài phần tử trùng ở s04-06.

### lec12-s04-05
Hiện dần theo thứ tự: bất biến → lưới đường đi → chi phí.
- **Khởi tạo:** "i = j = 1: chưa xét số nào, chưa xuất gì, nên bất biến đúng hiển nhiên."
- **Duy trì:** nêu lý do hai phía (mục cần sửa 3).
- **Kết thúc:** "một danh sách hết; theo bất biến, phần còn lại của danh sách kia không có ở bên đã hết, nên xuất theo bảng ✓."
- **Hình lưới đường đi:**
  - Trục ngang là L₁, trục dọc là L₂. Mỗi phép so là một bước: sang phải, lên trên, hoặc chéo khi bằng nhau.
  - Đường của ví dụ: phải, lên, lên, phải, chéo, tổng 5 bước.
  - Đường xấu nhất là bậc thang dài |L₁| + |L₂| − 1. Trừ 1 vì phép so cuối làm một danh sách hết, phần còn lại được xuất mà không cần so.
  - Đường tốt nhất có min bước: toàn chéo.
  - Thay dòng "Trực quan" hiện tại bằng hình này.
- **Chi phí:** ghi rõ b_k và 2t_S (mục cần sửa 2). Thêm dòng lọc sau 16,4 ms cùng điều kiện thắng (mục cần sửa 1).
- **Bộ nhớ:** mỗi danh sách chỉ cần một khối đệm, nên trộn được cả danh sách lớn hơn bộ nhớ. Đây đúng là chủ đề "ngoài bộ nhớ" của bài.

### Trang mới: cải tiến (vòng rút gọn)
- **Danh sách lệch kích thước:** tìm nhị phân từng phần tử của danh sách ngắn trong danh sách dài, tốn khoảng |ngắn| · log |dài|.
- **Nhiều điều kiện:** giao bắt đầu từ danh sách ngắn nhất.
- **Câu chuyển mạch:** "takes: 5 000 + 5 000 định danh, tới 10 000 phép so. Nhanh hơn được không? → mạch 5." Câu này khớp với phụ đề s05-00.

### lec12-s04-06
- Gợi ý cho câu phần tử trùng: "chạy tay; đếm số lần 2 xuất hiện trong kết quả; bất biến ở s04-05 hỏng ở bước nào?"
- Gợi ý cho 12.16: "¬φ = (mọi định danh còn tồn tại) ∖ L(φ), xem s04-01; ¬(A < v) ⇔ A ≥ v, dùng TÌM-KHOẢNG của mạch 2".

---

## Đề xuất thứ tự trang

1. s04-00: bài toán có Đầu vào/Đầu ra và câu hỏi dẫn.
2. **Mới:** ví dụ và vai trò (lưới 12 ô, 16,4 ms so với 12,3 ms).
3. s04-01: tính chất có hệ quả và lập luận "giao ⊆ L₁".
4. **Mới:** ý tưởng (vạch quét).
5. s04-02: TRỘN, cộng CHỌN-HỘI và LỌC-SAU.
6. s04-03: chạy tay, thêm dải "chỉ ở L₂", trường hợp ít nhất, thời gian.
7. s04-04: cài đặt có đoạn mã.
8. s04-05: bất biến đủ khởi tạo, duy trì, kết thúc; lưới đường đi; chi phí hai cách; bộ nhớ.
9. **Mới:** cải tiến và câu chuyển sang mạch 5.
10. s04-06: bài tập có gợi ý.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6,5 |
