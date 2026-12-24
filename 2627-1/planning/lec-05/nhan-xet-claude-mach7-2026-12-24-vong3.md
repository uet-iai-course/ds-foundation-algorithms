# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 05 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html` tại `d2561ad`; 13 trang (lec05-s07-00, lec05-s07-01, lec05-s07-02, lec05-s07-03, lec05-s07-04, lec05-s07-05, lec05-s07-06, lec05-s07-07, lec05-s07-08, lec05-s07-09, lec05-s07-10, lec05-s07-11, lec05-s07-12).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html#/7

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 13 trang của phần này, đúng thứ tự trình chiếu (lec05-s07-00, lec05-s07-01, lec05-s07-02, lec05-s07-03, lec05-s07-04, lec05-s07-05, lec05-s07-06, lec05-s07-07, lec05-s07-08, lec05-s07-09, lec05-s07-10, lec05-s07-11, lec05-s07-12), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec05-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa lần này của mạch 7 "Bài tập trên lớp" (Bài 05)

Tôi đã đọc lần lượt 13 ảnh trong `trang/`, cùng `mach.md`, `cac-mach-khac.md` và `nhan-xet-truoc.md`, rồi tính lại mọi số trên trang. Các số đều đúng:
- s07-02: Jaccard của ba cặp là 1/3, 2/5, 1/6, với x, y lần lượt là (2,4), (2,3), (1,5).
- s07-04: bảng 120 hoán vị cho số lần trùng 0, 30, 80, 0, 40, 24.
- s07-06: giá trị của ba hàm mod 6 ở sáu hàng, và chữ ký cuối (5,2,0), (1,2,1), (1,2,4), (1,2,0).
- s07-07: mũi tên của f₁, f₂, f₃ đúng.
- s07-08: bảng ŝ − SIM đúng.
- s07-11: chữ ký trên khối P₁ và P₂ đúng; kết quả Reduce (1,0), (3,2), (0,0), (1,0) khớp vết quét hàng ở s05-05.
- Các số 14, 18 và cận 16 đều đúng.

Lần này không thấy lỗi số mới nào.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Bốn bài luyện lại bài toán 2: ước lượng Jaccard bằng chữ ký ngắn.
- Bài 1 tính Jaccard bằng cách đếm hàng X và hàng Y.
- Bài 2 đếm đủ 120 hoán vị để thấy tỷ lệ trùng bằng đúng Jaccard.
- Bài 3 cho thấy hàm băm hàng không song ánh làm ước lượng bị đẩy lên.
- Bài 4 chia việc tính chữ ký cho nhiều máy bằng MapReduce, vì trên kho cần tới 1,3·10¹³ phép so nếu chỉ dùng một máy.

Phần này đi từ định nghĩa Jaccard, qua định lý MinHash và thuật toán quét hàng, tới bản phân tán.

Những chỗ không rút ra được:
- Trang bìa chỉ có bốn cụm từ. Mỗi bài luyện mục tiêu nào và nhắc lại trang nào: **không rút ra được từ trang chiếu** (lec05-s07-00). Tôi phải tự ghép ý từ các dòng "Nhắc lại".
- Dòng "Kho: tới 1,3·10¹³ phép so một máy" cho biết vì sao cần phân tán. Nhưng câu 3 lại đếm *số cặp Map phát*, không đếm phép so. Hai ý này cùng là "giảm chi phí" nhưng đo hai đại lượng khác nhau: thời gian mỗi máy và lượng dữ liệu truyền qua mạng. Mối nối giữa chúng **không rút ra được từ trang chiếu** (lec05-s07-09, lec05-s07-12).

### 2. Từng phương pháp

**a) Jaccard theo loại hàng (lec05-s07-01, s07-02)**
- *Ý tưởng:* bỏ các hàng không thuộc tập nào. Trong các hàng còn lại, tỷ lệ hàng thuộc cả hai tập chính là Jaccard.
- *Các bước:* đặt hai cột cạnh nhau, gắn nhãn X (cả hai), Y (đúng một), Z (bỏ qua). Đếm x và y, rồi chia x cho x + y.
- *Vì sao đúng:* x là cỡ của giao, x + y là cỡ của hợp.
- *Chỗ vướng:* hình ma trận chỉ gắn nhãn X/Y/Z cho cặp S_A, S_C. Với S_A, S_B và S_B, S_C, tôi phải tự gắn lại nhãn trong đầu rồi đối chiếu với cột x, y của bảng.

**b) Đếm hoán vị (lec05-s07-03, s07-04)**
- *Ý tưởng:* hai MinHash trùng nhau đúng khi phần tử đứng đầu hợp thuộc giao.
- *Các bước:* lấy hợp của hai tập. Mỗi phần tử của hợp đứng đầu trong 120/|hợp| hoán vị. Cộng số hoán vị mà phần tử đứng đầu thuộc giao. Phần tử ngoài hợp (c) không ảnh hưởng.
- *Vì sao các phần tử đứng đầu như nhau:* mũi tên "đổi chỗ a, d" cùng chữ "(song ánh)" cho tôi tự diễn giải: đổi a với d biến mỗi hoán vị có a đứng đầu thành đúng một hoán vị có d đứng đầu. Kể được, nhưng phải tự suy.

**c) TÍNH-CHỮ-KÝ với ba hàm mod 6 (lec05-s07-05, s07-06)**
- *Ý tưởng:* băm mỗi hàng một lần. Ở mỗi cột có ô 1 tại hàng đó, giữ giá trị nhỏ hơn.
- *Các bước:* khởi tạo mọi ô bằng ∞. Đọc hàng r, tính v gồm ba giá trị f₁, f₂, f₃. Với mỗi cột trong K(r), CẬP-NHẬT-HÀNG giữ từng tọa độ nhỏ hơn. Hết hàng thì trả chữ ký.
- *Điểm mới:* ô đã so mà giữ nguyên nay được gạch chân, ví dụ S₄ ở hàng 4 và S₁ ở hàng 5. Tôi phân biệt được "không xét" (không có dấu) với "đã so, giữ nguyên".
- *Chỗ vướng:* trang không có chú giải cho khung, chữ đậm và gạch chân. Ở s05-05 có dòng "Khung: so và đổi; gạch dưới: so, giữ". Ở đây quy ước đã khác: khung bao cả ô, còn chữ đậm đánh dấu tọa độ đổi. Ý nghĩa của khung + đậm + gạch chân **không rút ra trọn vẹn từ trang chiếu** (lec05-s07-06).

**d) Kiểm tra song ánh (lec05-s07-07)**
- *Ý tưởng:* (αr + β) mod 6 là song ánh khi gcd(α, 6) = 1. Nếu gcd lớn hơn 1 thì nhiều hàng chung một giá trị.
- *Các bước:* nối mỗi hàng với giá trị của nó.
  - f₁ có gcd = 2: hai hàng một giá trị, ba giá trị.
  - f₂ có gcd = 3: ba hàng một giá trị, hai giá trị. S₁ và S₃ rời nhau mà cùng nhận 2.
  - f₃ có gcd = 1: song ánh, và hàng 2 là hàng đầu của S₁.
- *Điểm mới:* nhãn nay đúng ("ba hàng một giá trị" ở f₂). Tôi tự rút được quy luật "gcd hàng chung một giá trị".
- *Chỗ vướng:*
  - Hoán vị mà f₃ "đọc ra" không được viết ra. Tôi phải lần ngược các mũi tên chéo nhau mới được hàng 2, 1, 0, 5, 4, 3.
  - S₁ và S₃ trùng ở ô 2 qua hàng nào thì phải tự dò (hàng 2 của S₁, hàng 4 của S₃).

**e) ƯỚC-LƯỢNG-JACCARD và độ lệch (lec05-s07-08)**
- *Các bước:* với mỗi cặp, đếm số tọa độ bằng nhau (ô bằng nhau được đóng khung), chia cho 3, rồi trừ SIM.
- *Vì sao f₂ và f₁ hay trùng:* hai dòng cuối giải thích được. f₂ cho 2 ở mọi hàng chẵn, và tập nào cũng có hàng chẵn. f₁ cho 1 ở hàng 0 và hàng 3.
- *Chỗ vướng:*
  - Dòng về f₂ không nói vì sao "có giá trị 2" lại kéo theo "min bằng 2". Lý do là f₂ chỉ nhận hai giá trị 2 và 5; tôi phải lấy điều này từ hình ở s07-07.
  - "Mọi cặp ŝ > SIM" là lệch hệ thống, do hàm không song ánh, hay chỉ do n = 3 quá nhỏ? Và hàm không song ánh có thể làm ước lượng *giảm* không? **Không rút ra được từ trang chiếu** (lec05-s07-08).

**f) MAP / REDUCE / GHÉP-SIG (lec05-s07-09 … s07-12)**
- *Ý tưởng:* mỗi Map chạy TÍNH-CHỮ-KÝ trên khối hàng của mình và phát các min cục bộ theo khóa (i, c). Reduce lấy min của các min. GHÉP-SIG điền vào ma trận; cột rỗng giữ +∞.
- *Vì sao đúng:* các khối phủ mọi hàng, nên min trên cả cột bằng min của các min trên từng khối.
- *Khác cách trước:* chạy song song trên các khối. Mỗi cặp (khối, cột có ô 1) phát n cặp, thay vì mỗi ô 1 phát n cặp.
- *Điểm mới ở s07-11:* lưới có nhãn f₁, f₂. Mỗi hàng ghi cả số lẫn chữ (0 a, 1 b…). Nhãn "S₃, S₄: từ hai hàng" giúp thấy hai tọa độ của một ô có thể đến từ hai hàng khác nhau.
- *Không rút ra được từ trang chiếu:*
  - Thiết kế đối chứng "phát mỗi ô 1" trông ra sao: khóa, giá trị, bao nhiêu mũi tên. Nó chỉ được nhắc bằng chữ (lec05-s07-09, s07-11).
  - Các cặp cùng khóa được gom thành danh sách V thế nào. Hình đi thẳng từ hai lưới Map sang lưới kết quả min, không thấy V nào (lec05-s07-11).
  - Ai chạy GHÉP-SIG (lec05-s07-10).
  - MapReduce không có trong mạch 1–6, cũng không có ở trang Tiên quyết s01-02, nhưng s07-09 ghi "Nhắc lại".

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Đủ từ trang? |
|---|---|---|
| SIM = x/(x+y) (s07-01, s07-02) | x đếm hàng thuộc cả hai tập, y đếm hàng thuộc đúng một tập. Tỷ số là phần giao trong hợp. | Đủ. |
| 120/\|S∪T\| (s07-04) | Số hoán vị trong đó một phần tử cho trước đứng đầu hợp. Phép đổi chỗ chia đều 120 hoán vị cho các phần tử của hợp. | Gần đủ. Lý do phải tự diễn giải từ mũi tên. |
| Trùng/120 = SIM (s07-04) | Tỷ lệ hoán vị cho trùng bằng Jaccard. | Đủ về nghĩa. "Định lý 05.16" không tra được trên trang nào. |
| (αr+β) mod 6 và gcd (s07-05, s07-07) | α là bước nhảy, β là độ dịch. Mỗi giá trị nhận gcd hàng. gcd > 1 thì tập rời nhau vẫn có thể cùng min. | Đủ (nhãn đã sửa). "Mệnh đề 05.27" không tra được. |
| ŝ = số trùng/3; ŝ − SIM (s07-08) | Tỷ lệ hàm cho hai ô bằng nhau, trừ Jaccard thật. | Nghĩa thì đủ. Nguồn và chiều của độ lệch: không rút ra được (s07-08). |
| min_j SIG_j(i,c) =⁽³⁾ min_{r∈S_c} f_i(r) = SIG(i,c) (s07-12) | (1) là min do Map j tính trên phần cột c nằm trong khối j. (2) là min trên cả cột. (3): các khối phủ mọi hàng. | Gần đủ. Hai bước phải tự thêm: "min trên hợp = min của các min" và "khối không phát (∞) không đổi min". Không tra được "Hệ quả 05.25". |
| n·min(qC, L) (s07-12) | n cặp cho mỗi (khối, cột có ô 1). Có tối đa qC cặp (khối, cột). L là số ô 1. | Một nửa. Vì sao ≤ L, và lợi bao nhiêu trên kho thật: không rút ra được (s07-12). Ví dụ 14 so với 18 làm lợi ích trông nhỏ. |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| # | Đề xuất (nhận xét trước) | Trạng thái | Đánh giá |
|---|---|---|---|
| 1 | MapReduce: đổi "Nhắc lại", hình thiết kế thô ở s07-09, tách hai lợi ích ở dòng "Kho", ba ý cho câu 3 ở s07-12 | **Chưa làm** | s07-09 và s07-12 giữ nguyên chữ. Nửa dưới s07-09 vẫn trống. |
| 2 | s07-11: lưới "V → min", nhãn f₁/f₂, ghi số cạnh chữ, nhãn "từ hai hàng" cho S₄ | **Một phần, tốt ở phần đã làm** | Đã thêm nhãn f₁, f₂ cho cả ba lưới, "0 a, 1 b…" và "S₃, S₄: từ hai hàng". **Chưa có bước gom V**, nên bước Reduce vẫn chỉ hiện kết quả. |
| 3 | s07-07: sửa nhãn f₂, hiện dần, viết hoán vị, ghi hàng gây trùng, "f của MinHash" | **Một phần** | Đã sửa lỗi nhãn ("ba hàng một giá trị") và dòng "giá trị nhỏ nhất là f của MinHash". Đây là hai sửa quan trọng nhất. Chưa hiện dần, chưa viết π, chưa ghi "S₁ qua hàng 2, S₃ qua hàng 4". |
| 4 | s07-08: dòng "chỉ f₃", kết luận lệch hệ thống, tô cột, hiện dần | **Chưa làm** | Trang giữ nguyên. Có "mọi cặp ŝ > SIM" nhưng không nói vì sao, cũng không nói loại lệch. |
| 5 | s07-06: gạch chân ô "so, giữ"; câu hỏi dự đoán | **Một phần, tốt** | Gạch chân đúng từng tọa độ, kể cả ô giữ nguyên hoàn toàn (S₄ hàng 4, S₁ hàng 5). Chưa có câu hỏi dự đoán. **Thiếu dòng chú giải** khung/đậm/gạch chân. |
| 6 | s07-02 ba lượt bấm theo cặp; s07-04 bảng hiện dần và chú thích mũi tên | **Chưa làm** | Cả hai trang vẫn tĩnh. |
| 7 | s07-00 bảng "Bài – luyện gì – nhắc trang"; đặt mạch 7 trước s06-07/08 | **Chưa làm** | |
| 8 | Hình thức: dấu "." rơi dòng (s07-01), ", S₄" ở đầu dòng (s07-03), số hiệu 05.16/05.27/05.25 | **Chưa làm** | Cả ba còn nguyên. |

**Tóm lại:** vòng này sửa đúng **lỗi sai** (nhãn f₂) và các **nhãn nhỏ** (s07-06, s07-07, s07-11). Các sửa này làm tốt. Những đề xuất cần **vẽ thêm hình hoặc thêm lượt bấm** (thiết kế thô, bước gom V, kết luận độ lệch, hiện dần ở s07-02, s07-04, s07-07, s07-08) và **bảng ý đồ** ở s07-00 vẫn chưa làm. Đó cũng là những chỗ mục Kể lại còn ghi "không rút ra được".

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 7 là mạch bài tập. MAP/REDUCE là thuật toán phụ nên đi vòng rút gọn: ý tưởng → mã giả → (chạy tay ngay sau) → độ phức tạp.

| Bước | Hiện trạng | Lệch? |
|---|---|---|
| Vị trí mạch | Mạch 7 đứng sau Tổng kết, Bài tập về nhà (s06-07, đã ghi "05.7 (trên lớp)") và Tài liệu tham khảo (s06-08). Bài giảng "đóng" rồi lại mở. | **Lệch, chưa sửa.** |
| Ứng dụng chỉ nêu ở mạch 1 | Mạch 7 không nhắc lại ứng dụng. | Đúng. |
| Bài toán MAP/REDUCE (s07-09) | Có đề và dòng động cơ. Mô hình MapReduce bị gọi là "Nhắc lại" dù không có trong mạch 1–6 hay ở s01-02. | **Lệch nhẹ.** |
| Ý tưởng | Chỉ một dòng đầu s07-10, không có hình, không có thiết kế đối chứng để thấy "gộp min trong khối" tiết kiệm gì. | **Thiếu.** |
| Mã giả: hàm con có tên, có gọi lại (s07-10) | MAP gọi TÍNH-CHỮ-KÝ; có REDUCE và GHÉP-SIG, có định nghĩa V. | Đúng. |
| Chạy tay ngay sau mã giả, hiện dần (s07-11) | Đúng vị trí, có bốn lớp hiện dần. Thiếu lớp gom theo khóa (cặp phát → V). | **Thiếu một bước.** |
| Tính đúng (s07-12) | Có, nhãn (1)–(3) rõ. Thiếu bước "min của các min" và trường hợp khối không phát. | Gần đủ. |
| Độ phức tạp | Chỉ đếm cặp Map phát. Thiếu: mỗi Map khởi tạo và duyệt bảng n×C (tổng nqC); bộ nhớ nC mỗi Map; mỗi Map so khoảng nL/q; việc của Reduce bằng số cặp; trường hợp tốt nhất và xấu nhất. | **Thiếu.** |
| Hiện dần ở các lời giải khác | s07-06 và s07-11 có lượt bấm. s07-02, s07-04, s07-07, s07-08, s07-12 tĩnh. Riêng s07-07 thực chất là chạy tay phép kiểm tra song ánh. | **Lệch** ở s07-07; nên thêm ở s07-02, s07-04, s07-08. |
| Tính chất có chứng minh | Bài 05.14 kết luận "ŝ > SIM" mà không nêu tính chất "f không đơn ánh chỉ thêm trùng". Tính chất này chứng minh được trong một dòng. | **Thiếu** (xem đề xuất 3). |

---

## Vấn đề còn lại và đề xuất (ưu tiên giảm dần)

### 1. MapReduce chưa có ý tưởng trực quan, thiết kế đối chứng và lợi ích thật (lec05-s07-09, s07-11, s07-12). Không thêm trang.

**s07-09:**
- Đổi "Nhắc lại:" thành "Mô hình MapReduce:". Nếu MapReduce đã dạy ở bài trước, ghi thêm vào trang Tiên quyết s01-02.
- Nửa dưới trang đang trống. Vẽ hình **"thiết kế thô"** làm mốc cho câu 3; hình này không lộ lời giải câu 1:
  - khối P₂ (hàng c, d, e) với 6 ô 1;
  - mỗi ô 1 bắn 2 mũi tên nhỏ ((i, c), f_i(r)), tổng 12 mũi tên vào một hộp "Reduce";
  - chú thích: "thô: mỗi ô 1 phát n cặp; bốn tập: nL = 2·9 = 18 cặp".
- Tách dòng "Kho" thành hai ý:
  - "1 máy: nL ≈ 1,3·10¹³ phép so ≈ 3,6 giờ (1 ns/phép); q = 100 máy: mỗi máy ≈ 2 phút";
  - "câu 3 đo số cặp truyền qua mạng".

**s07-11:** thêm một lớp **ý tưởng** trước các lưới Map, hiện ở lượt bấm đầu.
- Trong hộp Map P₂, hiện 12 mũi tên thô, rồi gộp lại thành lưới 2×4 phát 8 cặp.
- Nhãn: "gộp min trong khối: 12 → 8 cặp, cùng kết quả vì min của các min là min".

Như vậy ý tưởng đứng ngay trước mã giả về mặt nội dung, mà không cần thêm trang.

**s07-12, câu 3:** thêm ba ý.
- Lý do của hai cận: "≤ qC: q khối × C cột; ≤ L: mỗi (khối, cột) có phát chứa ít nhất một ô 1 riêng".
- Hai thanh ngang cùng thang log: thô nL ≈ 1,3·10¹³ cặp; gộp n·qC = 256·100·10⁶ ≈ 2,6·10¹⁰ cặp, **ít hơn khoảng 500 lần**. Chú thích: "ví dụ bốn tập chỉ 14 so với 18 vì mỗi khối có rất ít ô 1".
- Một dòng chi phí: "mỗi Map: bộ nhớ nC, khởi tạo nC, so ≈ nL/q; Reduce: đúng số cặp nhận; tốt nhất n·C′ cặp (mỗi cột nằm gọn trong một khối, C′ là số cột không rỗng); xấu nhất n·min(qC, L)".

### 2. Chạy tay MapReduce thiếu bước gom theo khóa (lec05-s07-11)

Trong hộp Reduce, thêm một lượt bấm **trước** lượt "lấy min". Mỗi ô ghi danh sách V rồi mũi tên tới min:

| | S₁ | S₂ | S₃ | S₄ |
|---|---|---|---|---|
| f₁ | {1, 4} → 1 | {3} → 3 | {2, 0} → 0 | {1, 3} → 1 |
| f₂ | {1, 0} → 0 | {2} → 2 | {4, 0} → 0 | {1, 0} → 0 |

Số phần tử trong các V cộng lại là 14, khớp dòng cuối trang. Ô S₂ chỉ có một giá trị: đó là chỗ "không phát" của P₁. Thêm "(s05-05)" sau "khớp quét hàng" để sinh viên biết đối chiếu với vết nào.

### 3. Bài ước lượng chưa có kết luận và tính chất (lec05-s07-08)

- Thêm một **tính chất có chứng minh một dòng**:
  - "Nếu hai cột có chung hàng đạt min thì hai giá trị bằng nhau, với mọi f. f không đơn ánh còn thêm trường hợp hai hàng khác nhau cùng giá trị. Vậy f không đơn ánh chỉ **thêm** trùng, không bớt."
  - Từ đó kết luận: "ŝ − SIM dương ở cả sáu cặp là lệch hệ thống; tăng n bằng các hàm cùng kiểu không sửa được".
- Thêm dòng đối chứng "chỉ f₃ (song ánh, n = 1)":
  - ŝ = 1 ở S₁,S₄ (SIM 1/4), nằm trên SIM;
  - ŝ = 0 ở S₂,S₄ và S₃,S₄ (SIM 1/4), nằm dưới SIM;
  - ŝ = 0 ở ba cặp rời nhau, bằng SIM.

  Lệch cả hai chiều: đó là dao động do n nhỏ, khác hẳn kiểu lệch của f₁, f₂.
- Sửa dòng về f₂: "f₂ chỉ nhận 2 và 5; 2 ở mọi hàng chẵn, bốn tập đều có hàng chẵn: min luôn là 2".
- Tô cam cột ŝ − SIM. Cho các hàng bảng hiện dần, và dòng kết luận hiện ở lượt cuối.

### 4. Vết TÍNH-CHỮ-KÝ thiếu chú giải (lec05-s07-06)

- Thêm dòng chú giải dưới bảng: "Khung: ô có tọa độ đổi; **đậm**: tọa độ đổi; gạch dưới: tọa độ đã so, giữ nguyên; không dấu: cột không thuộc K(r)". Quy ước này khác s05-05 (khung từng tọa độ), nên càng cần ghi.
- Câu hỏi dự đoán, hiện trước lượt bấm 5: "Hàng 4, v = (3,2,4), K = {3,4}: ô nào đổi, tọa độ nào?" Đáp án hiện ở lượt 5: S₃ đổi hai tọa độ; S₄ đã so cả ba mà giữ nguyên.

### 5. Hình song ánh vẫn tĩnh, chưa nối với hoán vị (lec05-s07-07)

- Cho f₁, f₂, f₃ hiện qua ba lượt bấm. Mỗi lượt kèm nhãn gcd và "gcd hàng một giá trị".
- Dưới ô 2 của f₂ ghi "S₁ qua hàng 2, S₃ qua hàng 4".
- Cạnh "đọc ra hoán vị", viết luôn hoán vị: "π = (hàng 2, 1, 0, 5, 4, 3)". Viết thêm ngay dưới: "MinHash của S₁ = {2, 5} là hàng 2, đúng ô 0". Như vậy nhãn "S₁: hàng 2 đầu" có gốc rõ.

### 6. Ba cặp Jaccard và 120 hoán vị (lec05-s07-02, s07-04)

- **s07-02:** ba lượt bấm. Mỗi lượt đóng khung đậm một cặp cột, đổi cột nhãn X/Y/Z theo cặp đó và làm sáng hàng tương ứng trong bảng.
  - S_A,S_B: X ở 2, 3; Y ở 1, 4, 5, 7; Z ở 6.
  - S_A,S_C: như hình hiện tại.
  - S_B,S_C: X ở 2; Y ở 3, 4, 5, 6, 7; Z ở 1.
- **s07-04:**
  - Các hàng bảng hiện dần.
  - Cạnh mũi tên ghi "đổi chỗ a, d: mỗi hoán vị a-đầu ↔ đúng một hoán vị d-đầu, nên 30 = 30".
  - Đổi "Định lý 05.16" thành "định lý s04-09".

### 7. Ý đồ và vị trí mạch (lec05-s07-00)

- Thay dòng phụ đề bằng bảng nhỏ ba cột "Bài – luyện gì – nhắc trang":
  - 05.7 – ba loại hàng – s04-02;
  - 05.12 – xác suất trùng bằng Jaccard – s04-09;
  - 05.14 – song ánh và độ lệch – s05-08;
  - 05.17 – phân tán TÍNH-CHỮ-KÝ – s05-04, s05-06.
- Đặt mạch 7 trước s06-07 và s06-08 (đồng thời sửa mục lục s01-04), để bài kết thúc bằng Bài tập về nhà và Tài liệu tham khảo. Chỉ đổi chỗ, không thêm trang.

### 8. Hình thức

- s07-01: dấu "." rơi xuống một dòng riêng.
- s07-03: ", S₄" bị ngắt ra đầu dòng.
- s07-05: "f₂(r) =" bị ngắt dòng giữa công thức.
- s07-08: "S₃ =" bị ngắt dòng giữa công thức.
- "Định lý 05.16" (s07-04), "Mệnh đề 05.27" (s07-07), "Hệ quả 05.25" (s07-12) là số hiệu trong ghi chú; sinh viên không tra được từ trang chiếu. Nên ghi kèm mã trang: s04-09, s05-08, s05-06.
- s07-12, sau nhãn (3): thêm "min trên hợp các khối = min của các min; khối không phát (∞) không đổi min".

---

## Ngân sách trang (NT-DSFA-16)

- Mạch 1–6: 11 + 11 + 11 + 14 + 16 + 9 = **72 trang**, đã chạm trần.
- Mạch 7 giữ **13 trang**. Mọi đề xuất trên đều sửa trong các trang hiện có:
  - hình thiết kế thô: phần trống của s07-09;
  - lớp ý tưởng 12 → 8 và lưới V: thêm lượt bấm ở s07-11;
  - thanh so sánh quy mô kho và dòng chi phí: phần trống của s07-12;
  - tính chất và dòng đối chứng f₃: thay hai dòng chữ cuối s07-08;
  - phần còn lại là lượt bấm, nhãn và chú giải.
- Nếu tác giả muốn một trang riêng "Ý tưởng: gộp min trong khối" giữa s07-09 và s07-10, thì gộp s07-01 vào s07-02 để bù: đề bài lên đầu trang, ma trận và bảng hiện dần theo lượt bấm. Tổng số trang không đổi.

---

## Chấm điểm

Lần này đã sửa đúng lỗi nhãn ở s07-07, thêm gạch chân ở s07-06 và nhãn ở s07-11. Các chỗ mục Kể lại ghi "không rút ra được" vẫn còn nguyên: ý đồ ở s07-00, bước gom V ở s07-11, nguồn lệch ở s07-08, lợi ích thật ở s07-09 và s07-12. Vì vậy điểm nhìn chung giữ như lần trước; Trực quan hóa và Liên kết ví dụ–toán nhích 0,5 nhờ hình s07-07 nay không còn sai.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
