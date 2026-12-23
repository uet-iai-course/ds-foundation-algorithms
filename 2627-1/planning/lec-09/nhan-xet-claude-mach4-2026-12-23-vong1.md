# Nhận xét của Claude CLI (thay Codex): mạch 4 "Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html` tại `a46d209` cộng thay đổi chưa commit; 13 trang (lec09-s04-00, lec09-s04-01, lec09-s04-02, lec09-s04-03, lec09-s04-04, lec09-s04-05, lec09-s04-06, lec09-s04-07, lec09-s04-08, lec09-s04-09, lec09-s04-10, lec09-s04-11, lec09-s04-12).
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html#/4

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 13 trang của phần này, đúng thứ tự trình chiếu (lec09-s04-00, lec09-s04-01, lec09-s04-02, lec09-s04-03, lec09-s04-04, lec09-s04-05, lec09-s04-06, lec09-s04-07, lec09-s04-08, lec09-s04-09, lec09-s04-10, lec09-s04-11, lec09-s04-12), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec09-s04-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý mạch 4: Đếm bit 1 trong cửa sổ trượt bằng thuật toán DGIM (lec09-s04-00 … lec09-s04-12)

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 13 trang, cùng những gì đã học ở các mạch trước.)*

### 1. Ý đồ của phần này

Bài toán: đếm số bit 1 trong k vị trí cuối của một dòng bit, với k ≤ N, mà nhớ ít hơn hẳn N bit. Mạch 1 đã đặt bài toán này ở lec09-s01-11 và s01-12. Phần này mở bằng một chứng minh: thuật toán tất định muốn đếm đúng thì phải nhớ ít nhất N bit (lec09-s04-01). Vì vậy phải chấp nhận đếm gần đúng. DGIM gom các bit 1 vào vài chục "thùng" có cỡ là lũy thừa của 2: thùng gần hiện tại thì nhỏ, thùng xa thì lớn. Thuật toán chỉ đoán sai ở một thùng bị vạch truy vấn cắt ngang, và chứng minh được sai không quá 50%, chắc chắn chứ không theo xác suất. Phần này đi theo thứ tự: cận dưới → ý tưởng thùng → sáu quy tắc → mã giả → hai ví dụ (cập nhật, truy vấn) → cài đặt → tính đúng → chi phí → cận sai số → bài tập.

Chỗ còn thiếu: trang mở đầu (lec09-s04-00) chỉ nói "vài chục thùng". Sinh viên không được nhắc lại con số của bài toán IP ở lec09-s01-05 (10⁹ yêu cầu cuối cần 125 MB). Đến lec09-s04-09 mới có 2 130 bit, nhưng trang này không đặt cạnh 125 MB. Vì thế ý "tiết kiệm bao nhiêu lần" **không rút ra được từ trang chiếu (lec09-s04-00, lec09-s04-09)**. Mạch 6 mới nói điều này.

### 2. Các phương pháp và thuật toán

**(a) Lập luận cận dưới (lec09-s04-01)**
- *Ý tưởng:* nhớ ít bit thì có ít trạng thái, nên hai cửa sổ khác nhau bị nhớ thành cùng một trạng thái và thuật toán không phân biệt được chúng.
- *Từng bước:* có 2ᴺ cửa sổ nhưng chưa tới 2ᴺ trạng thái, nên hai cửa sổ (1001 và 0101) cùng trạng thái σ. Thêm bit 0 vào cả hai. Thuật toán tất định vẫn ở cùng một trạng thái σ′ nên trả cùng một đáp số, trong khi đáp số thật lệch nhau 1. Vậy một trong hai đáp số sai.
- *Vì sao giải được:* chứng minh rằng muốn đếm đúng thì không thể tiết kiệm bộ nhớ.
- *Khác trước:* giống lập luận chuồng bồ câu ở lec09-s02-02.
- **Không rút ra được từ trang chiếu (lec09-s04-01):**
  - Vì sao chọn ν = 3. Hai cửa sổ 1001 và 0101 khác nhau ở *hai* vị trí, ν = 3 và ν = 4. Trang không nói ν là vị trí khác nhau *gần hiện tại nhất*.
  - Tổng quát phải thêm bao nhiêu bit 0 (N − ν).
  - Vì sao sau khi thêm bit 0 thì đáp số lệch *đúng* 1: các bit mới hơn ν giống nhau, còn chỗ khác ở ν = 4 đã rơi khỏi cửa sổ.

**(b) DGIM: cập nhật (lec09-s04-02 tới lec09-s04-05)**
- *Ý tưởng:* thay vì nhớ vị trí từng bit 1, chỉ nhớ các nhóm bit 1. Mỗi nhóm ghi cỡ (số bit 1) và mốc phải (vị trí bit 1 mới nhất). Cỡ gấp đôi dần về quá khứ.
- *Từng bước:* mỗi lần một bit đến:
  1. Tăng đồng hồ lên 1.
  2. Nếu mốc của thùng cũ nhất đã ra khỏi cửa sổ thì bỏ thùng đó.
  3. Nếu bit là 1 thì tạo một thùng cỡ 1 ở vị trí mới.
  4. Nếu cỡ 1 đang có ba thùng thì gộp hai thùng cũ nhất thành một thùng cỡ 2, lấy mốc của thùng mới hơn.
  5. Nếu cỡ 2 lại thành ba thùng thì gộp tiếp, cứ thế lên các cỡ lớn hơn, "như nhớ khi cộng 1 vào số nhị phân".
- *Vì sao gộp hai thùng cũ nhất:* gộp hai thùng mới nhất thì một thùng to đứng gần hơn một thùng nhỏ, phá quy tắc 6 (lec09-s04-05).
- *Khác đếm chính xác:* mất vị trí các bit 1 bên trong mỗi thùng, chỉ còn biết tổng.
- **Không rút ra được từ trang chiếu:**
  - **Vì sao cần sáu quy tắc**, nhất là quy tắc 4 ("1–2 thùng mỗi cỡ"). Tại sao không phải đúng 1 thùng mỗi cỡ như số nhị phân thường? Trang lec09-s04-03 chỉ liệt kê, không nói quy tắc nào dùng ở đâu. Phép so với cộng nhị phân ở lec09-s04-04 chỉ là một câu, không có hình.
  - **Cửa sổ N bằng bao nhiêu trong ví dụ** (lec09-s04-02, lec09-s04-05, lec09-s04-06). Không biết N thì không biết thùng (8, r−22), có 6 bit 1 nằm ngoài khung, có hợp lệ không, và cũng không biết khi nào nó hết hạn.
  - **Cảnh gộp dây chuyền nhiều tầng và cảnh xóa thùng hết hạn chưa từng được chạy tay.** Ví dụ ở lec09-s04-05 chỉ gộp một tầng rồi dừng. Gộp hai tầng chỉ xuất hiện trong lời giải bài tập (lec09-s04-12), mà lời giải lại hiện ngay cùng câu hỏi.

**(c) DGIM: truy vấn (lec09-s04-04, lec09-s04-06)**
- *Ý tưởng:* các thùng nằm trọn trong đoạn hỏi được cộng đủ. Thùng bị vạch k cắt ngang chỉ biết mốc phải, nên đoán nửa cỡ của nó.
- *Từng bước:*
  1. Tìm thùng cũ nhất có mốc nằm trong k vị trí cuối (gọi là thùng biên).
  2. Cộng cỡ mọi thùng mới hơn nó.
  3. Cộng thêm nửa cỡ thùng biên.

  Với k = 10: thùng biên là (4, r−8), tổng các thùng mới hơn T = 4, ước lượng 6, giá trị thật 5.
- *Vì sao giải được:* chỉ thùng biên gây sai, và thùng biên không lớn hơn phần đã cộng đủ (giải thích ở lec09-s04-10 và s04-11).
- Phần này sinh viên kể lại được.

### 3. Các công thức chính

| Công thức | Kể lại bằng lời | Trạng thái |
|---|---|---|
| ŷₖ = T + \|b*\|/2 (lec09-s04-06) | T: tổng số bit 1 của các thùng mới hơn thùng biên, chắc chắn nằm trong đoạn hỏi. \|b*\|/2: thùng biên có từ 1 tới \|b*\| bit 1 trong đoạn, không biết bao nhiêu, nên lấy nửa. | Kể được |
| ½yₖ ≤ ŷₖ ≤ 3/2·yₖ (lec09-s04-10) | Ước lượng không lệch quá nửa giá trị thật về mỗi phía. Riêng trường hợp yₖ = 0 thì trả đúng 0. | Kể được |
| yₖ = T + π, ŷₖ = T + 2^(μ−1) (lec09-s04-11) | Giá trị thật và ước lượng chỉ khác nhau ở phần thùng biên: π là số bit 1 thật của thùng biên trong đoạn hỏi, 2^(μ−1) là phần đoán. Sai số bằng \|2^(μ−1) − π\|. | Kể được |
| T ≥ 2^μ − 1 (lec09-s04-11) | Các thùng mới hơn có đủ mọi cỡ nhỏ hơn thùng biên, nên tổng ít nhất 1 + 2 + … + 2^(μ−1). | **Một phần.** Trang chỉ ghi "quy tắc 4, 6", còn hình ở lec09-s04-10 vẽ các ô thùng mới hơn **không ghi cỡ**. Sinh viên phải tự suy ra "cỡ nhỏ hơn thì nằm phía mới hơn (quy tắc 6), mỗi cỡ có ít nhất một thùng (quy tắc 4)". |
| Bất biến "cỡ dưới 2^χ: 1–2 thùng; cỡ 2^χ: 1–3 thùng" (lec09-s04-08) | χ là cỡ đang xét trong vòng gộp. Các cỡ đã xét xong đều hợp lệ, chỉ cỡ đang xét có thể dư một thùng. | **Một phần.** Không rút ra được *vì sao* khởi tạo đúng: trước khi thêm, cỡ 1 có 1–2 thùng nên sau khi thêm có 1–3. Cũng không rút ra được vì sao các cỡ trên 2^χ không bị ảnh hưởng, vì sao quy tắc 1, 2, 3, 6 được giữ, và bước xóa thùng hết hạn có phá quy tắc nào không. Định lý hứa "giữ sáu quy tắc" nhưng trang chỉ chứng minh quy tắc 4. |
| Số thùng ≤ 2(⌊log₂N⌋+1) (lec09-s04-09) | Mỗi cỡ tối đa 2 thùng, nhân với số cỡ. | **Không rút ra được từ trang chiếu (lec09-s04-09):** vì sao cỡ lớn nhất không vượt quá N, tức vì sao chỉ có ⌊log₂N⌋+1 cỡ. |
| Số bit mỗi thùng ⌈log₂N⌉ + ⌈log₂(⌊log₂N⌋+1)⌉ | Mốc lưu theo modulo N, cỡ chỉ lưu số mũ. | Kể được một phần. Cách so sánh mốc sau khi lấy modulo (lec09-s04-07) **không rút ra được từ trang chiếu**. |
| Khấu hao 1 lượt gộp mỗi bit 1 | Mỗi bit 1 tạo một thùng, mỗi lượt gộp bớt một thùng, nên số lượt gộp không vượt số thùng đã tạo. | Kể được |

---

## Đối chiếu trình tự NT-DSFA-14

| Bước theo quy định | Trang hiện có | Nhận xét / chỗ lệch |
|---|---|---|
| Bài toán → ví dụ → ứng dụng | lec09-s01-11, s01-12, s01-13 (mạch 1) | Đúng quy định, ứng dụng chỉ nêu một lần ở mạch 1. lec09-s04-01 nhắc lại yₖ nhưng không nhắc N, k ≤ N, cũng không nhắc bài toán IP. |
| Tính chất của bài toán, có chứng minh | lec09-s04-01 | Đúng chỗ. Chứng minh còn thiếu bước chọn ν và số bit 0 cần thêm (xem trên). |
| Ý tưởng | lec09-s04-02, s04-03 | Có, nhưng **thiếu câu nói lý do chính**: "chỉ thùng biên gây sai, nên thùng biên phải nhỏ so với phần đã cộng đủ, từ đó cỡ phải gấp đôi dần". Lý do này chỉ lộ ra ở lec09-s04-10/11. Sáu quy tắc chưa gắn với mục đích. |
| Mã giả đầy đủ, hàm con có tên, có lời gọi | lec09-s04-04 | **Lệch:** (1) Không có hàm chính điều phối kiểu `DGIM(x₁, x₂, …; N)` với "khi xᵣ đến … khi được hỏi k …" như FLAJOLET-MARTIN (lec09-s02-05) và COUNT-MIN (lec09-s03-13). Hai hàm CẬP-NHẬT-DGIM và TRUY-VẤN-DGIM đứng rời nhau. (2) Trong TRUY-VẤN-DGIM, "tìm thùng biên" và "cộng thùng" chỉ là chú thích, không phải hàm con có tên. (3) Dòng "Đầu vào: dòng bit, N, k" gộp k là tham số của truy vấn vào đầu vào của dòng. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần theo lượt bấm | lec09-s04-05, s04-06 | Đúng vị trí và có lượt bấm. **Lệch nội dung:** chưa chạy bước XÓA-THÙNG-HẾT-HẠN, và GỘP-DÂY-CHUYỀN chỉ chạy một tầng. Đúng tên gọi "dây chuyền" thì lại không được minh họa. |
| Cài đặt (điểm lưu ý, không có mã) | lec09-s04-07 | Đúng quy định. Ba gạch đầu dòng quá cô đọng (xem đề xuất). |
| Đánh giá: bất biến; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | lec09-s04-08, s04-09, s04-10, s04-11 | Có bất biến, có xấu nhất và khấu hao. **Thiếu:** trường hợp tốt nhất và trung bình không ghi rõ trên lec09-s04-09; lec09-s04-08 chưa chứng minh đủ sáu quy tắc. lec09-s04-10 và s04-11 lặp nhau: cùng hình T, π, 2^(μ−1) xuất hiện hai lần. |
| **Cải tiến (vòng rút gọn)** | **Không có** | **Lệch lớn nhất.** Tài liệu gốc (MMDS, mục 4.6) có cải tiến tự nhiên: cho phép ρ−1 tới ρ thùng mỗi cỡ để giảm sai số. Mạch dừng ở 50% mà không cho thấy có thể đổi bộ nhớ lấy độ chính xác. |
| Bài tập cuối mạch | lec09-s04-12 | Có, nhưng **lời giải hiện cùng lúc với câu hỏi** (trang không có lượt bấm). Nội dung trùng với Bài tập 09.12 ở lec09-s07-12/13 (thêm bit 1, gộp dây chuyền). |

## Trần trang NT-DSFA-16

Phần giảng hiện có 13 + 13 + 18 + 13 + 8 + 7 = **72 trang** (mạch 1 tới mạch 6), tức đã chạm trần. Mọi đề xuất dưới đây giữ mạch 4 ở **13 trang**: gộp lec09-s04-10 và s04-11 thành một trang để có chỗ cho một trang cải tiến. Các thay đổi còn lại đều sửa ngay trên trang cũ.

---

## Vấn đề và đề xuất, theo thứ tự ưu tiên

### Ưu tiên 1: những chỗ sinh viên không tự kể lại được

**1. Thêm lý do và mục đích của từng quy tắc (lec09-s04-02, lec09-s04-03)**
- lec09-s04-02: ghi rõ "cửa sổ N = 25, vị trí r−24 … r". Thêm một câu ý tưởng: "Chỉ thùng bị vạch k cắt gây sai; muốn sai ≤ một nửa đáp số thì thùng ấy không được lớn hơn phần đã cộng đủ, nên thùng gần nhỏ, thùng xa gấp đôi dần." Dưới hình, ghi số thùng mỗi cỡ: cỡ 1 có 2 thùng, cỡ 2 có 1, cỡ 4 có 2, cỡ 8 có 1.
- lec09-s04-03: trang còn trống nửa dưới. Thêm cột **"dùng ở đâu"** vào bảng quy tắc:

  | # | Quy tắc | Dùng ở đâu |
  |---|---|---|
  | 1 | Mốc ở bit 1 | π ≥ 1 |
  | 2 | Mọi bit 1 trong cửa sổ có thùng | T không bỏ sót bit nào |
  | 3 | Các thùng không chồng nhau | Không đếm đôi |
  | 4 | Mỗi cỡ tới cỡ lớn nhất có 1–2 thùng | Ít thùng; T ≥ 2^μ − 1 |
  | 5 | Cỡ là 2^j | Gộp hai thùng cùng cỡ ra đúng cỡ kế tiếp; chỉ có log N cỡ |
  | 6 | Về quá khứ, cỡ không giảm | Cỡ nhỏ nằm phía mới |

  Sửa lời quy tắc 4 thành "mỗi cỡ 1, 2, 4, … tới cỡ lớn nhất có một hoặc hai thùng". Sửa quy tắc 2 thành "mọi bit 1 *trong cửa sổ*".

**2. Viết lại ví dụ cập nhật ở lec09-s04-05: ba bit 1 liên tiếp, có cả xóa hết hạn và gộp ba tầng**

Đổi thứ tự hai trang ví dụ: đặt lec09-s04-06 (truy vấn ở thời điểm r) ngay sau mã giả, rồi mới đến lec09-s04-05 (cập nhật). Lý do: ví dụ truy vấn dùng nguyên trạng thái ở lec09-s04-02, còn ví dụ cập nhật làm trạng thái đổi đi.

Với N = 25, cho bit 1 đến ở r+1, r+2, r+3. Mỗi lượt bấm hiện một bước:

| Bấm | Bước | Các thùng (cũ → mới) |
|---|---|---|
| 1 | r+1: không thùng nào hết hạn; thêm (1, r+1); ba thùng cỡ 1 viền nét đứt | … (2,r−4), (1,r−2), (1,r−1), (1,r+1) |
| 2 | Câu hỏi hiện có: gộp hai thùng cũ nhất → (2, r−1); cỡ 2 có hai thùng, dừng | (8,r−22), (4,r−14), (4,r−8), (2,r−4), (2,r−1), (1,r+1) |
| 3 | r+2: thêm (1, r+2); cỡ 1 có hai thùng, dừng | … (2,r−1), (1,r+1), (1,r+2) |
| 4 | r+3: mốc r−22 ≤ (r+3) − 25 nên **xóa (8, r−22)**; tô đỏ, gạch đi | (4,r−14), (4,r−8), (2,r−4), (2,r−1), (1,r+1), (1,r+2) |
| 5 | Thêm (1, r+3); ba thùng cỡ 1 → (2, r+2) | |
| 6 | Ba thùng cỡ 2 → (4, r−1) | |
| 7 | Ba thùng cỡ 4 → (8, r−8); cỡ 8 chỉ còn một thùng, dừng | **(8,r−8), (4,r−1), (2,r+2), (1,r+3)** |

Kiểm tra: tổng cỡ là 15, đúng bằng số bit 1 thật trong r−21 … r+3 (12 bit cũ cộng 3 bit mới).

Bên phải hình đặt một **bảng nhỏ "số thùng mỗi cỡ"** với bốn cột 1, 2, 4, 8, cập nhật theo từng lượt bấm (ví dụ ở bấm 5: 3, 2, 2, 0, rồi thành 1, 3, 2, 0 …). Bảng này chính là hình cho phép so với "cộng 1 vào số nhị phân" ở lec09-s04-04: mỗi chữ số được là 1 hoặc 2, khi lên 3 thì nhớ sang cỡ kế tiếp. Bảng cũng sẽ dùng lại cho bất biến ở lec09-s04-08.

**3. Hoàn chỉnh chứng minh cận dưới ở lec09-s04-01 (không thêm trang)**
- Thêm chữ lên hình: "ν: vị trí khác nhau **gần hiện tại nhất**; thêm N − ν bit 0 (ở đây 1 bit)".
- Đánh dấu ô khác nhau ở vị trí 4 là "rơi khỏi cửa sổ", và ghi bên cạnh: "các bit mới hơn ν giống nhau, nên y_N lệch đúng 1".
- Ghi đáp số thật dưới hai cửa sổ cuối: 0010 có y₄ = 1, 1010 có y₄ = 2.
- Thêm một dòng "cùng lập luận chuồng bồ câu như lec09-s02-02".

**4. Sửa lec09-s04-08 để chứng minh đủ định lý đã hứa (không thêm trang)**

Dùng lại bảng "số thùng mỗi cỡ" của bước r+3 ở ví dụ cập nhật, với mũi tên χ = 0 → 1 → 2 → 3 chạy theo cột. Thêm ba dòng:
- *Khởi tạo:* trước khi thêm, cỡ 1 có 1–2 thùng; thêm một thùng thì có 1–3.
- *Các cỡ trên 2^χ:* chưa bị đụng tới, nên vẫn 1–2 thùng.
- *Các quy tắc khác:* gộp hai thùng cũ nhất giữ quy tắc 6 (lec09-s04-05); gộp hai thùng 2^χ cho cỡ 2^(χ+1) nên giữ quy tắc 5; xóa hết hạn chỉ bỏ thùng cũ nhất, tức thùng lớn nhất, nên giữ quy tắc 4 và 6.

### Ưu tiên 2: trình tự và trần trang

**5. Gộp lec09-s04-10 và lec09-s04-11 thành một trang "Cận sai số 50%" (giảm 1 trang)**
- Bấm 0: định lý.
- Bấm 1: hình. Ghi cỡ lên các thùng mới hơn: 2^(μ−1), …, 2, 1, mỗi cỡ ít nhất một thùng. Chuyển ngoặc "đoán 2^(μ−1)" lên **cả thùng biên** ("chỉ biết cỡ 2^μ"). Hiện tại ngoặc này nằm dưới phần *ngoài* đoạn hỏi, dễ khiến sinh viên tưởng phần đoán ứng với phần ngoài.
- Bấm 2: yₖ = T + π và ŷₖ = T + 2^(μ−1).
- Bấm 3: chuỗi bất đẳng thức T + π ≥ 2^μ, rồi |ŷₖ − yₖ| ≤ 2^(μ−1) ≤ ½yₖ.
- Bấm 4: hai số liệu cụ thể. Với k = 10 ở thời điểm r: T = 4, π = 1, thừa 1. Với k = 10 ở thời điểm r+3 (lấy từ bài tập mới, xem mục 8): T = 3, π = 3, thiếu 1. Hai số này cho thấy cả hai phía của cận.

**6. Thêm trang cải tiến "Nhiều thùng mỗi cỡ: đổi bộ nhớ lấy độ chính xác" (thêm 1 trang, bù bằng mục 5)**

Đi vòng rút gọn:
- *Ý tưởng:* mỗi cỡ giữ từ ρ−1 tới ρ thùng; riêng cỡ lớn nhất giữ 1 tới ρ. ρ = 2 chính là DGIM gốc.
- *Mã giả:* chỉ sửa GỘP-DÂY-CHUYỀN, điều kiện thành "trong khi có **ρ+1** thùng cỡ 2^χ". Sửa TRUY-VẤN-DGIM: nếu |b*| = 1 thì cộng 1, vì thùng cỡ 1 nằm trọn trong đoạn hỏi.
- *Độ phức tạp:* tối đa ρ(⌊log₂N⌋+1) thùng; gộp khấu hao vẫn ≤ 1 lượt mỗi bit 1; truy vấn O(ρ log N).
- *Sai số:* các thùng mới hơn có ít nhất ρ−1 thùng mỗi cỡ nhỏ hơn thùng biên, nên yₖ ≥ (ρ−1)(2^μ − 1) + 1. Từ đó sai tương đối ≤ 2^(μ−1) / ((ρ−1)(2^μ−1)+1) ≤ 1/ρ. Với ρ = 2 thì cho lại đúng 50%.
- *Số liệu với N = 10⁹, ρ = 4:* 120 thùng, khoảng 120·35 + 30 = 4 230 bit, sai ≤ 25%.
- Có thể thêm một dòng: muốn đếm tổng các số m bit thì dùng m bộ DGIM, mỗi bit một bộ.

**7. Sửa mã giả ở lec09-s04-04 (không thêm trang)**

Bỏ các chú thích trùng tên hàm ("▷ xóa thùng hết hạn", "▷ thêm thùng", "▷ gộp dây chuyền") để có chỗ cho:
- Hàm chính `DGIM(x₁, x₂, …; N)`: "khi xᵣ đến: CẬP-NHẬT-DGIM(xᵣ); khi được hỏi k: trả TRUY-VẤN-DGIM(k)".
- Hai hàm con TÌM-THÙNG-BIÊN(k) và CỘNG-THÙNG(b*).

Đổi dòng đầu vào thành "Đầu vào: dòng bit, N; truy vấn k ≤ N".

**8. Thay bài tập ở lec09-s04-12 và thêm lượt bấm cho lời giải**

Bài tập hiện tại trùng Bài tập 09.12 (lec09-s07-12), và sau mục 2 phần gộp dây chuyền đã có ví dụ riêng. Đề xuất bài mới, nối tiếp trạng thái cuối của ví dụ cập nhật: "N = 25; ở thời điểm r+3, các thùng là (8,r−8), (4,r−1), (2,r+2), (1,r+3). Tính ŷ₁₀ và y₁₀, rồi kiểm cận 50%."

Lời giải, hiện theo lượt bấm:
- Thùng biên là (4, r−1). T = 2 + 1 = 3. ŷ₁₀ = 3 + 2 = 5.
- y₁₀ = 6 (bit 1 ở r−4, r−2, r−1, r+1, r+2, r+3), tức thiếu 1.
- 5 nằm trong khoảng [3; 9].

Bài này luyện cả hết hạn, truy vấn và trường hợp ước lượng thấp hơn giá trị thật. Hiện cả mạch chỉ có ví dụ ước lượng cao hơn.

### Ưu tiên 3: làm rõ cài đặt và chi phí

**9. lec09-s04-07: viết rõ cách làm, kèm một hình nhỏ**
- Mỗi bước chỉ có thể hết hạn một thùng, có mốc đúng bằng r − N. Vì vậy điều kiện hết hạn thành "mốc mod N = r mod N", và mốc chỉ cần ⌈log₂N⌉ bit.
- Vẽ các danh sách theo cỡ (1, 2, 4, 8), mỗi danh sách xếp từ cũ đến mới. Gộp nghĩa là lấy hai phần tử đầu danh sách cỡ 2^χ và nối thùng mới vào cuối danh sách cỡ 2^(χ+1).
- Thêm lưu ý: khi |b*| = 1 thì cộng 1 thay vì ½ (nối sang trang cải tiến ở mục 6).

**10. lec09-s04-09: bổ sung chi phí**
- Thêm dòng giải thích cận số thùng: thùng cũ nhất có cỡ 2^J; các thùng mới hơn nằm trọn trong cửa sổ và có đủ cỡ 1, …, 2^(J−1), nên 2^J − 1 ≤ N − 1. Do đó J ≤ ⌊log₂N⌋.
- Thêm cột "đếm đúng: 10⁹ bit = 125 MB" để nối với vấn đề trung tâm ở lec09-s01-05.
- Ghi rõ ba trường hợp: tốt nhất là bit 0 hoặc bit 1 không gây gộp, O(1); xấu nhất là 30 lượt gộp; trung bình (khấu hao) ≤ 1 lượt gộp mỗi bit 1.

**11. lec09-s04-00:** đổi câu mở thành dạng có số liệu, ví dụ "10⁹ yêu cầu cuối: đếm đúng cần 125 MB, DGIM cần 2 130 bit, sai không quá một nửa, chắc chắn."

**12. Ký hiệu:** mạch dùng nhiều chữ Hy Lạp cho các số mũ và vị trí: j (lec09-s04-03), χ (s04-04, s04-08), μ (s04-10), ν (s04-01), π (s04-10). Nên giữ j cho "cỡ 2^j" nói chung, và khi μ xuất hiện thì nhắc lại "μ: số mũ cỡ của thùng biên" ngay trên hình.

### Tóm tắt thay đổi trang (vẫn 13 trang)

| Hiện tại | Đề xuất |
|---|---|
| s04-00 … s04-04 | Giữ, sửa theo mục 1, 3, 7, 11 |
| s04-05 (cập nhật), s04-06 (truy vấn) | Đổi chỗ: truy vấn trước; trang cập nhật mở rộng thành ba bit, có hết hạn và gộp ba tầng (mục 2) |
| s04-07, s04-08, s04-09 | Giữ, sửa theo mục 9, 4, 10 |
| s04-10 + s04-11 | **Gộp thành 1 trang** (mục 5) |
| — | **Trang mới: cải tiến ρ thùng mỗi cỡ** (mục 6) |
| s04-12 | Thay bài tập, thêm lượt bấm cho lời giải (mục 8) |

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |
