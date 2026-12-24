# Nhận xét của Claude CLI (thay Codex): mạch 6 "Nhân hai ma trận theo ô", Bài 02 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `378d244`; 7 trang (lec02-s06-00, lec02-s06-01, lec02-s06-02, lec02-s06-03, lec02-s06-04, lec02-s06-05, lec02-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Nhân hai ma trận theo ô" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/6

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 7 trang của phần này, đúng thứ tự trình chiếu (lec02-s06-00, lec02-s06-01, lec02-s06-02, lec02-s06-03, lec02-s06-04, lec02-s06-05, lec02-s06-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa lần 3: mạch 6 "Nhân hai ma trận theo ô" (lec02-s06-00 … lec02-s06-06)

## 0. Tóm tắt

Lần trước, mặt trang chưa đổi so với bản gốc. Lần này đã có sửa thật, tập trung ở ba trang:

- **lec02-s06-01:** khối 5 phương trình lặp lại lec02-s01-10 đã được thay bằng hình vẽ phẳng: B ở trên, A bên trái, lưới AB đủ cả 4 ô.
- **lec02-s06-04:** đã có bảng bất biến `Bước | Giữ nhờ | ô (1,1)` và dòng "không lệch tải".
- **lec02-s06-05 và lec02-s06-06:** bỏ ký hiệu 𝓘, sửa định nghĩa q thành "tối đa", viết lại dòng "Trực quan", đánh số Bài tập 02.4.

Các lỗ hổng chính vẫn còn:

- Trang chiếu chưa nói vì sao Map không tự nhân được như ở mạch 4.
- Tên thuật toán vẫn không thống nhất. Trang lec02-s06-06 có cả hai tên trên cùng một trang.
- Phần cài đặt vẫn thiếu.
- Bộ (A,1,1) vẫn không phân biệt được j với giá trị.
- Bài tập vẫn quá dễ và lời giải hiện ngay.

Có một chỗ **lùi**: dòng đánh giá thời gian cũ ("N³ phép nhân trên N² reducer; tốt nhất bằng xấu nhất") bị xóa mà không có gì thay. Mạch 6 hiện không còn phần đánh giá thời gian nào.

---

## 1. Đối chiếu từng đề xuất của lần trước

| # | Đề xuất lần trước | Trang | Trạng thái | Bằng chứng trên bản hiện tại |
|---|---|---|---|---|
| 1 | Nêu nguyên nhân: B không vừa bộ nhớ nên Map không tự nhân | s06-00/01 | **Chưa** | Câu dẫn cũ đã thành tiêu đề s06-01 ("Mỗi phần tử góp vào N ô của tích"). Không chỗ nào nói B không vừa bộ nhớ. Câu "Map không nhân được: a_ij, b_jk ở hai bản ghi" vẫn nằm ở s06-02, sau mã giả |
| 2 | Thống nhất tên NHÂN-THEO-Ô | s06-02, 04, 06 | **Chưa, nặng hơn** | s06-02, s06-04 vẫn ghi "bằng một công việc". s06-06 có tiêu đề "…của nhân bằng một công việc" mà câu hỏi lại ghi "nhân theo ô", ngay trên cùng một trang |
| 3 | Thay ví dụ lặp bằng trang tính chất + ý tưởng, hình vẽ phẳng, câu hỏi chọn khóa | s06-01 | **Phần lớn** | Đã làm: hình vẽ phẳng, đủ (AB)₂₂, bỏ 5 phương trình, "Khóa là ô (i,k)" đứng trước mã giả. Còn thiếu: hình không hiện dần; 2 và 7 cùng một màu; mỗi phần tử chỉ có một mũi tên; chưa có chỉ số hàng/cột; chưa có câu hỏi chọn khóa; chưa có chứng minh "cần và chỉ cần"; cả chữ thập hàng 1 – cột 1 chưa được tô |
| 4a | X ghi dạng cặp; Map nhận N | s06-02 | **Chưa** | Đầu vào vẫn là "bản ghi của A, B". MAP-NHÂN-BẢN vẫn dùng N như biến toàn cục |
| 4b | Giả thiết "A, B đặc" hoặc bước điền ô vắng | s06-02 | **Một phần** | Đầu ra đã thành "N² cặp ((i,k),(AB)_ik)", khớp với REDUCE. Chú thích "thưa" đã bỏ. Nhưng chữ "đặc" chỉ xuất hiện ở s06-04, không thành giả thiết ở s06-02. Chú thích "chỉ các j có cả a′[j], b′[j]" vẫn gợi tới ma trận thưa |
| 4c | Đưa "a_ij, b_jk chỉ gặp ở Reduce" lên trước mã giả | s06-02 → s06-01 | **Một phần** | Hình s06-01 đã có nhãn "gặp ở ô (1,1)". Lý do bằng chữ vẫn nằm sau mã giả |
| 5a | Chuyển câu hỏi "Map phát mấy cặp?" lên đầu trang chạy tay | s06-03 | **Chưa** | Câu hỏi vẫn ở s06-01, lời giải ở s06-03, cách nhau một trang mã giả |
| 5b | Ghi rõ j trong bộ giá trị | s06-03 | **Chưa** | Vẫn là (A,1,1), (A,2,2), (B,2,7) |
| 5c | Lớp Map dùng bố cục vẽ phẳng; nhãn "thứ tự đến tùy ý" | s06-03 | **Chưa** | A, B vẫn xếp chồng ở góc trái, chưa có nhãn |
| 5d | Dòng bấm 5 gắn tên q, ρ, H | s06-03 | **Phần lớn** | Có q, ρ, đúng màu. Thiếu H = 8·2 = 16. Hai ký hiệu dùng **trước** khi được định nghĩa (s06-05) |
| 6 | Khối Cài đặt (Map cần N, vì sao không Combine, bộ nhớ Map, bảng j ↦ giá trị) | s06-04 | **Chưa** | Không có |
| 7a | Bảng bất biến | s06-04 | **Đã làm, khá tốt** | Bảng 3 dòng, cột "ô (1,1)" đi theo ví dụ. Chưa trỏ về dòng mã giả, chưa nêu Bổ đề lec02-s02-01 ở bước Reduce |
| 7b | Thời gian theo pha; lý do tốt nhất = xấu nhất = trung bình | s06-04 | **Chưa, lùi** | Dòng thời gian cũ bị xóa. Chỉ còn "N³ phép nhân" ở dòng Trực quan của s06-05 |
| 7c | Định nghĩa 𝓘; sửa q; cái giá ở cấp 1000; viết đủ phép tính "Trực quan" | s06-05 | **Một phần** | Đã làm: bỏ 𝓘, cột "I: bản ghi"; q "tối đa"; Trực quan đổi thành "N³ phép nhân, mỗi phép hai giá trị gửi riêng". Chưa làm: cấp 1000 vẫn chỉ là con số, không thấy cái giá (byte, bộ nhớ, so với q) |
| 8 | Bài tập 02.4: có số bài, lời giải sau một lần bấm, bài phải nghĩ | s06-06 | **Một phần** | Đã có số 02.4. Lời giải vẫn hiện ngay. Bài vẫn chỉ cộng 8 + 16, hai số đã có ở s06-05 |
| — | Chỉ số dưới Unicode trong khung mã | s06-02 | **Đã làm** | Đã thành a_ij, b_jk, đọc rõ |
| — | "Không lệch tải" | s06-04 | **Đã làm** | "Ma trận đặc: mọi khóa nhận 2N giá trị, không lệch tải." |

**Tỷ lệ:** đã làm đủ 4 mục, làm một phần 7 mục, chưa làm 7 mục, lùi 1 mục (thời gian).

---

## 2. Kể lại như sinh viên (chỉ từ mặt trang)

### 2.1 Ý đồ của phần này

Bài toán 3 ở mạch 1 là nhân hai ma trận. Ô (i,k) của tích là tổng các tích a_ij·b_jk, nên mỗi phần tử của A góp vào N ô trên hàng của nó, và mỗi phần tử của B góp vào N ô trên cột của nó (hình s06-01: số 2 ở hai ô hàng 1, số 7 ở hai ô cột 1). Phần này lấy mỗi ô làm một khóa và để Map chép mỗi phần tử tới N ô. Sau đó phần này chạy tay ví dụ 2×2 ra AB = [19 22; 43 50], chứng minh đúng bằng một bảng bất biến, rồi đo chi phí: mỗi phần tử gửi N bản, H = 2N³, gấp N lần lượng đọc I = 2N².

- **Không rút ra được từ trang chiếu (lec02-s06-01, lec02-s06-02):** vì sao không làm như mạch 4, tức là để Map giữ B trong bộ nhớ rồi tự nhân. Câu "Map không nhân được: a_ij, b_jk ở hai bản ghi" (s06-02) không thuyết phục được sinh viên. Ở mạch 4, a_ij và v_j cũng nằm ở hai nơi, vậy mà Map vẫn nhân được nhờ đọc v vào bộ nhớ. Lý do thật ("A, B vượt bộ nhớ") chỉ có ở bảng lec02-s01-11.
- **Không rút ra được từ trang chiếu (lec02-s06-05, lec02-s06-06):** đo q, ρ để làm gì, và "H gấp N lần I" tệ đến mức nào. Ở cấp 1000, 2·10⁹ cặp là bao nhiêu byte? q = 2000 dùng bao nhiêu phần bộ nhớ một máy? Mạch dừng ở con số, không nêu đại lượng nào có thể đánh đổi để mở đường sang mạch 7.

### 2.2 Thuật toán: nhân theo ô (trên trang gọi là "nhân bằng một công việc")

- **Ý tưởng trong một câu:** mỗi ô (i,k) của tích là một khóa; Map chép mỗi phần tử tới mọi ô cần nó, để reducer của ô có đủ hàng i của A và cột k của B rồi tính tích vô hướng.
- **Kể bằng lời từng bước:**
  1. Map đọc một phần tử của A ở hàng i, cột j, rồi chép nó ra N bản, gửi tới mọi ô của hàng i. Mỗi bản ghi kèm nhãn "A" và chỉ số j.
  2. Map đọc một phần tử của B ở hàng j, cột k, rồi chép nó ra N bản, gửi tới mọi ô của cột k, kèm nhãn "B" và j.
  3. Hệ thống gom theo ô. Mỗi ô nhận 2N giá trị, đến lộn xộn.
  4. Reducer dùng nhãn để xếp giá trị vào hai dãy a′, b′ theo j, nhân từng cặp cùng j rồi cộng lại (hình s06-03: 5 + 14 = 19).
- **Vì sao giải được:** ô (i,k) cần đúng hàng i và cột k. Map gửi mỗi phần tử tới đúng các ô ấy, và h gom mỗi ô về một reducer (bảng s06-04).
- **Khác nhân theo hàng (mạch 4):**
  - Map không nhân, chỉ chép.
  - Mỗi bản ghi phát N cặp thay vì 1.
  - Khóa là một cặp chỉ số.
  - Không có Combine.
- **Không rút ra được từ trang chiếu:**
  - (lec02-s06-02) Vì sao "không Combine". Trang chỉ ghi "không Combine", không nêu lý do. Theo lec02-s03-04, Combine cần Reduce có dạng φ(⊕L); trang không chỉ ra REDUCE-TÍCH-VÔ-HƯỚNG không có dạng ấy.
  - (lec02-s06-03) Trong bộ (A,1,1), (A,2,2) ở reducer (1,1), đâu là j, đâu là giá trị. Vì a₁₁ = 1, a₁₂ = 2 nên j trùng giá trị. Ở lớp Map, bản ghi (A,1,2,2) cũng trùng như vậy.
  - (lec02-s06-04, lec02-s06-05) Thuật toán chạy mất bao lâu, song song lợi được gì, vì sao tốt nhất bằng xấu nhất. Phần này không còn trên trang.

### 2.3 Các công thức chính

| Công thức | Kể bằng lời | Trạng thái |
|---|---|---|
| (AB)_ik = Σ_j a_ij b_jk; (AB)₁₁ = 1·5 + 2·7 = 19 (s06-01) | Ô (i,k) cộng N tích, mỗi tích lấy phần tử thứ j của hàng i của A nhân phần tử thứ j của cột k của B. Hai số đóng khung khớp với hai ô tô xám trên hình | Kể lại được |
| "q: mỗi ô nhận 2N = 4; ρ: mỗi phần tử tới N = 2 ô" (s06-03, bấm 5) | Đếm trên hình: mỗi reducer có 4 thẻ, mỗi phần tử ở 2 reducer | Kể lại được, nhưng chữ q, ρ lúc này chưa có tên. Đến s06-05 mới được định nghĩa |
| Bất biến L_(i,k) gồm đúng hàng i, cột k (s06-04) | Map gửi a_ij tới các ô hàng i, b_jk tới các ô cột k; h là hàm nên mọi bản của một ô về một chỗ; Reduce ghép theo j | Kể lại được. Chữ "đúng" (không thừa phần tử nào) chưa có lý do; chữ "hàng ô i" khó đọc |
| q, ρ, H = ρ·I (s06-05) | q: số giá trị nhiều nhất một reducer nhận; ρ: số cặp mỗi bản ghi phát; H: cặp qua mạng = bản sao mỗi bản ghi × số bản ghi | Kể lại được |
| Dòng cấp 1000: H = 2·10⁹ (s06-05) | — | **Không rút ra được từ trang chiếu (lec02-s06-05):** con số này lớn tới mức nào so với lượng đọc vào và bộ nhớ máy |
| "N³ phép nhân, mỗi phép hai giá trị gửi riêng" (s06-05) | N³ phép nhân × 2 thừa số = 2N³ = H, tức mỗi giá trị gửi đi chỉ dùng cho một phép nhân | Kể lại được nếu tự nhân. Chữ "dùng cho 1 phép nhân" (chính là u = 1 ở lec02-s07-09) chưa có trên trang |
| C = I + H = 2N² + 2N³ (s06-06) | Đọc 2N² số, gửi 2N³ cặp | Kể lại được |

**Kết quả:** ý 2 (cơ chế) làm được, và tốt hơn hẳn lần trước nhờ hình s06-01. Ý 1 vẫn thiếu hai chữ "vì sao". Ý 3 gần đủ, chỉ còn trống ở nghĩa của con số cấp 1000. Thời gian không còn công thức nào để kể.

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 6 là thuật toán chính đầu tiên của bài toán 3, nên phải đi đủ vòng.

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán | lec02-s01-10; đầu vào/đầu ra ở s06-02 | Đạt |
| Ví dụ | s06-01 (cùng A, B với mạch 1) | Đạt; nay là hình, không còn lặp phương trình |
| Ứng dụng | lec02-s01-11 (MLlib) | Đạt, một lần ở mạch 1 |
| Tính chất (có chứng minh) | Tiêu đề s06-01 "Mỗi phần tử góp vào N ô" | **Thiếu chứng minh tổng quát**, chỉ có ví dụ hai phần tử. Thiếu tính chất "ô (i,k) cần **và chỉ cần** hàng i, cột k". Thiếu tính chất "B không vừa bộ nhớ, nên thừa số chỉ gặp ở Reduce" |
| Ý tưởng | s06-01 "Khóa là ô (i,k)" | Đã đứng trước mã giả (tiến bộ). **Lệch:** lý do của ý tưởng ("Map không nhân được") vẫn ở s06-02, sau mã giả. Không so với các khóa khác như lec02-s04-01 đã làm |
| Mã giả | s06-02 | Có hàm con có tên, có gọi lại CÔNG-VIỆC-MAPREDUCE. Còn lệch: tên hàm khác tên mạch; N không truyền vào Map; giả thiết "đặc" không ghi |
| Chạy tay ngay sau mã giả | s06-03, 4 lớp, ghi dòng mã giả | Đạt về vị trí và cách hiện dần. **Lệch:** câu hỏi của ví dụ lại nằm ở s06-01, trước mã giả |
| Cài đặt | Hai dòng "Lưu ý" ở s06-02 | **Lệch:** đặt trước ví dụ; thiếu Map cần N, lý do không Combine, bộ nhớ Map |
| Đánh giá: bất biến | s06-04 | Đạt (bảng mới). Chưa nêu Bổ đề lec02-s02-01 ở bước Reduce |
| Đánh giá: thời gian | — | **Thiếu hoàn toàn** (lùi so với bản trước) |
| Đánh giá: bộ nhớ | s06-05 (q = 2N) | Có bộ nhớ reducer. Thiếu bộ nhớ Map (O(1), đối lập với 8N byte ở lec02-s04-06) |
| Đánh giá: tốt nhất / xấu nhất / trung bình | s06-04 "Ma trận đặc… không lệch tải" | Chỉ ngầm hiểu, chưa phát biểu |
| Cải tiến | Mạch 7 | Hợp lệ. Mạch 6 vẫn không kết bằng mâu thuẫn "q dùng rất ít bộ nhớ mà H khổng lồ"; câu nối chỉ có ở lec02-s07-01 |
| Bài tập cuối mạch | s06-06 | Đúng vị trí, có số. Lời giải hiện ngay; bài chỉ cộng hai số có sẵn. Theo lec02-s08-06, đây là bài trên lớp duy nhất của mục 6 |

**Lệch khác:**
- **Ba tên cho một thuật toán.** "Nhân theo ô" (tiêu đề mạch, câu hỏi s06-06, lec02-s08-02), "nhân bằng một công việc" (s06-02, 04, 06) và "một công việc" theo nghĩa cả họ thuật toán (lec02-s07-04, s07-09). Ở mạch 7 sinh viên sẽ đọc "cận dưới cho một công việc" mà không biết đó là thuật toán mạch 6 hay cả họ.
- **Ký hiệu dùng trước định nghĩa.** q, ρ xuất hiện ở s06-03 nhưng đến s06-05 mới được định nghĩa.

---

## 4. Vấn đề theo trang

- **lec02-s06-00:** chỉ có từ khóa, đúng kiểu chung của bộ trang. Không có vấn đề riêng.
- **lec02-s06-01** (tiến bộ lớn nhất):
  - Hình tĩnh, không hiện dần, nên cả ba ý (2 đi theo hàng, 7 đi theo cột, gặp ở (1,1)) hiện cùng lúc.
  - Ô 2 và ô 7 cùng một màu xám lam; khung quanh 2 và 7 trong công thức cũng cùng kiểu. Sinh viên không thấy ngay "thẻ 2 = A, đi ngang; thẻ 7 = B, đi dọc".
  - Mỗi phần tử chỉ có một mũi tên tới (1,1). Việc 2 cũng tới (1,2) chỉ thể hiện bằng một chữ số nhỏ ở góc ô.
  - Ô (1,1) chỉ có thẻ 2 và 7, chưa thấy nó nhận cả 1 và 5. Câu "gom hàng i của A, cột k của B" chưa được vẽ.
  - Nhãn "bản ghi A", "bản ghi B" dễ hiểu thành "một bản ghi tên A". Chưa có chỉ số hàng/cột 1–2.
  - Câu hỏi "cấp 2: Map phát mấy cặp?" hỏi về Map trước khi Map được định nghĩa; trên trang này cũng chưa ghi N = 2.
- **lec02-s06-02:**
  - Tên hàm và tiêu đề vẫn là "một công việc".
  - Chưa có giả thiết "đặc".
  - Map dùng N mà không nhận N.
  - "Không Combine" không có lý do.
  - Dòng "Map không nhân được" nằm sai chỗ và chưa nêu lý do thật.
  - *Nên giữ:* dòng "Lưu ý: giá trị mang tên ma trận và j"; đầu ra "N² cặp" đã khớp với REDUCE.
- **lec02-s06-03:**
  - Thẻ (A,1,1), (A,2,2), (B,2,7) không phân biệt được j với giá trị.
  - Thứ tự xáo có chủ ý nhưng không có nhãn.
  - Dòng bấm 5 dùng q, ρ chưa có tên và thiếu H.
  - Hai dòng cuối sát chân trang.
  - *Nên giữ:* bảng a′/b′/tích trong từng reducer, ô tổng đóng khung, ngoặc "= AB", nhãn "REDUCE dòng 1–3".
- **lec02-s06-04:**
  - Bảng tốt nhưng một phần ba trang dưới còn trống, và không có phần cài đặt.
  - "Giữ nhờ" ở dòng Map chỉ nêu Map gửi tới đâu, chưa nói vì sao không thừa.
  - Dòng Reduce không trỏ về Bổ đề lec02-s02-01.
- **lec02-s06-05:**
  - Dòng cấp 1000 chưa cho thấy cái giá thật.
  - Thiếu thời gian và bộ nhớ Map.
  - Thiếu câu nối sang mạch 7.
  - Một phần ba trang dưới còn trống.
- **lec02-s06-06:**
  - Hai tên thuật toán trên cùng một trang.
  - Lời giải hiện ngay.
  - Bài chỉ cộng 8 + 16 và I + H đã có sẵn.
  - Hơn nửa trang trống.

---

## 5. Lượng trang

Mạch 1–8 có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72 trang, đúng trần NT-DSFA-16**. Mọi đề xuất dưới đây **giữ nguyên 7 trang**: chỉ thay nội dung, hoặc dùng phần trang còn trống ở s06-04, s06-05, s06-06.

| Trang | Hiện tại | Đề xuất |
|---|---|---|
| s06-00 | Tiêu đề | Giữ |
| s06-01 | Tính chất + ý tưởng, hình tĩnh | Hình hiện dần, hai màu, thêm lý do "B không vừa bộ nhớ", đổi câu hỏi thành chọn khóa |
| s06-02 | Mã giả | Đổi tên, thêm giả thiết, thay dòng "Map không nhân được" bằng lý do không Combine |
| s06-03 | Chạy tay | Nhận câu hỏi "Map phát mấy cặp?"; sửa thẻ; gọi tên q, ρ, H |
| s06-04 | Tính đúng | **Cài đặt và tính đúng**: 3 dòng cài đặt ở phần trên, giữ bảng |
| s06-05 | Chi phí | **Đánh giá: thời gian, bộ nhớ, truyền thông**: thêm thời gian, cái giá ở cấp 1000, câu nối mạch 7 (dùng phần trống) |
| s06-06 | Bài tập cộng hai số | Bài tập 02.4 có câu (b), lời giải sau một lần bấm |

---

## 6. Đề xuất (ưu tiên theo mức giúp sinh viên tự kể lại được)

### P1. lec02-s06-01: cho hình hiện dần và đặt lý do vào hình

Giữ bố cục vẽ phẳng hiện tại. Thêm chỉ số 1–2 cạnh A và trên B. Đổi nhãn "bản ghi A/B" thành "A" và "B".

- **Nền:** lưới AB để trống, mỗi ô ghi nhỏ "reducer (i,k)".
- **Bấm 1:** ô 2 của A tô **cam**, kèm hai mũi tên ngang màu cam tới (1,1) và (1,2), nhãn "hàng 1: N = 2 ô". Số 2 đóng khung trong công thức cũng tô cam.
- **Bấm 2:** ô 7 của B tô **lam**, kèm hai mũi tên dọc màu lam tới (1,1) và (2,1), nhãn "cột 1: N = 2 ô". Số 7 trong công thức tô lam.
- **Bấm 3:** tô nhạt hàng 1 của A và cột 1 của B thành hình chữ thập. Ô (1,1) hiện bốn thẻ 1, 2 (cam) và 5, 7 (lam), rồi "= 19". Nhãn: "đủ hàng 1, cột 1: 2N = 4 giá trị". Ba ô còn lại hiện 22, 43, 50.
- **Dòng chữ dưới hình** (thay chỗ dòng "Map không nhân được" ở s06-02):
  > "Theo hàng (mạch 4), Map giữ cả v nên tự nhân được. Ở đây B có N² số, không vừa bộ nhớ một tác vụ Map: 2 và 7 ở hai bản ghi, chỉ gặp nhau ở reducer (1,1)."
- **Câu hỏi** (thay câu "Map phát mấy cặp?", theo mẫu lec02-s04-01):
  > "Khóa nào để một reducer tính trọn (AB)₁₁? (A) j (B) (i,k) (C) (i,j)"
- **Bấm 4, lời giải:**
  > "(B). Khóa j: mỗi reducer có tích của một j, còn phải cộng qua j bằng công việc thứ hai (mạch 7). Khóa (i,j): không ghép được gì."

Cách này cũng dựng sẵn lời giải "khóa j" cho lec02-s07-05.

### P2. lec02-s06-02: sửa nhỏ mã giả

- **Đổi tên** thành NHÂN-THEO-Ô; tiêu đề s06-02, s06-04, s06-06 đổi theo. Cụm "một công việc" để dành cho cả họ thuật toán ở mạch 7.
- **Đầu vào:** "X: cặp (khóa, (A, i, j, a_ij)) hoặc (khóa, (B, j, k, b_jk)); **Giả thiết: A, B đặc, 2N² bản ghi.**"
- **MAP-NHÂN-BẢN:** thêm chú thích "▷ N lấy từ tham số của công việc".
- **Thay dòng "Map không nhân được"** (đã chuyển sang P1) bằng:
  > "Không Combine: ở một tác vụ, hai giá trị cùng khóa (i,k) là hai thừa số chưa ghép cặp; REDUCE không có dạng φ(⊕L) (lec02-s03-04)."

### P3. lec02-s06-03: làm hình đọc được ngay

- **Câu hỏi:** thay dòng "N = 2, bốn reducer." bằng "N = 2, bốn reducer. **Câu hỏi:** Map phát mấy cặp? (A) 8 (B) 16 (C) 4". Đây là mẫu của lec02-s02-05 và lec02-s05-03. Lời giải giữ ở bấm 1.
- **Thẻ:** viết (A, j=1, 1), (B, j=2, 7). Hoặc ghi j bằng số nhỏ màu xám trước dấu phẩy. Thẻ A viền cam, thẻ B viền lam, cùng màu với s06-01. Ở lớp Map, bản ghi (A,1,2,2) cũng viết thành (A, i=1, j=2, 2).
- **Lớp Map:** dùng lại bố cục vẽ phẳng của s06-01, tức là chính hình ấy mở rộng ra đủ 8 phần tử.
- **Lớp nhóm:** thêm nhãn nhỏ "thứ tự đến tùy ý (Lưu ý, s06-02)".
- **Dòng bấm 5** đổi thành:
  > "q (kích thước reducer): mỗi ô nhận 2N = 4 giá trị · ρ (tỷ lệ nhân bản): mỗi phần tử tới N = 2 ô · H = 8·2 = 16 cặp."

  Như vậy hai ký hiệu có tên ngay từ lần đầu xuất hiện.

### P4. lec02-s06-04: "Cài đặt và tính đúng"

**Phần trên, ba dòng cài đặt, không có mã:**
1. Map cần N; bộ nhớ Map O(1), khác 8N byte mỗi tác vụ ở lec02-s04-06.
2. Reducer giữ a′, b′ dạng bảng j ↦ giá trị (như j ↦ v_j ở lec02-s04-03); nhận đủ 2N giá trị rồi mới nhân.
3. Gắn nhãn A/B và j vào giá trị, vì L đến không theo thứ tự. Dòng này chuyển từ "Lưu ý" ở s06-02, để s06-02 chỉ còn mã giả.

**Bảng bất biến:** giữ bảng hiện có, sửa nhẹ:
- Dòng Map: "Giữ nhờ" ghi "dòng 2, 4: a_ij tới mọi ô (i,·), b_jk tới mọi ô (·,k), mỗi ô một lần; không tới ô khác".
- Dòng Reduce: thêm "Bổ đề lec02-s02-01: cộng theo mọi thứ tự".

### P5. lec02-s06-05: thời gian, bộ nhớ, và cái giá ở cấp 1000

Dùng một phần ba trang đang trống.

- **Thời gian**, theo mô hình lec02-s02-09, mỗi phép tính một τ:
  > "Mỗi reducer N phép nhân, N − 1 phép cộng; r = N²: pha Reduce (2N − 1)τ. Tổng N³ nhân như một máy. Ma trận đặc: số phép tính chỉ phụ thuộc N, nên tốt nhất = xấu nhất = trung bình."
- **Cái giá ở cấp 1000**, một dòng hoặc một hình hai thanh nhỏ:
  > "Đọc 2·10⁶ số ≈ 16 MB; gửi 2·10⁹ cặp ≥ 16 GB. Reducer chỉ dùng q = 2000 số ≈ 16 KB trong 64 GB bộ nhớ (lec02-s05-01)."

  Nếu vẽ hình, thanh thứ hai phải ghi "không theo tỷ lệ".
- **Trực quan**, viết đủ:
  > "H = 2N³ = N³ phép nhân × 2 thừa số: mỗi giá trị gửi đi chỉ dùng cho 1 phép nhân."
- **Câu kết nối sang mạch 7:**
  > "q rất nhỏ, ρ = N rất lớn: cho reducer nhận nhiều hơn thì có gửi ít hơn không? (mạch 7)"

Với câu này, lec02-s07-01 ("cho phép q = 2·10⁴") và u = 1 ở lec02-s07-09 đọc ra ngay.

### P6. lec02-s06-06: Bài tập 02.4 phải nghĩ

- **Tiêu đề:** "Bài tập 02.4: chi phí truyền thông của nhân theo ô".
- **(a)** Giữ câu hiện tại: tính C theo N.
- **(b)** Thêm câu mới, cùng dạng với lec02-s04-07:
  > "A cỡ N₁×N₂, B cỡ N₂×N₃. Bản ghi của A và của B có cùng ρ không? Tính q, I, H, C."
- **Lời giải sau một lần bấm:**
  - (a) C = 2N² + 2N³; ở cấp 2 là 8 + 16 = 24.
  - (b) Bản ghi A tới N₃ ô, bản ghi B tới N₁ ô; q = 2N₂; I = N₁N₂ + N₂N₃; H = 2N₁N₂N₃; C = I + H. Kiểm lại: N₁ = N₂ = N₃ = N cho lại (a).
  - Nhận xét: ρ trung bình = H/I, nên H = ρ·I vẫn đúng khi hai ma trận có ρ khác nhau.

Câu (b) buộc sinh viên dùng lại định nghĩa ρ, q cho một tình huống mới, và lấp nửa trang đang trống.

---

## 7. Chấm điểm

- **Tăng điểm:** hình s06-01 và bảng bất biến s06-04 giúp kể lại cơ chế thuật toán dễ hơn hẳn.
- **"Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa thể ≥ 9:** mặt trang chưa cho kể lại vì sao Map không tự nhân được, cũng chưa cho kể vì sao phải đo q, ρ.
- **"Liên kết ví dụ–toán" chưa thể ≥ 9:** ý 3 còn trống ở nghĩa của dòng cấp 1000, và không còn công thức thời gian nào.
- **"Cân bằng trực giác–chứng minh" giữ nguyên:** có thêm bảng bất biến nhưng mất phần thời gian.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8,0 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 7,0 |
| Từ lý thuyết đến thuật toán | 7,5 |
