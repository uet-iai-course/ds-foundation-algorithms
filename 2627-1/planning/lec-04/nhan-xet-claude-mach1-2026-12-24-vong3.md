# Nhận xét của Claude CLI (thay Codex): mạch 1 "PageRank theo chủ đề, liên kết rác và HITS", Bài 04 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d2561ad`; 12 trang (lec04-s01-01, lec04-s01-02, lec04-s01-03, lec04-s01-04, lec04-s01-05, lec04-s01-06, lec04-s01-07, lec04-s01-08, lec04-s01-09, lec04-s01-10, lec04-s01-11, lec04-s01-12).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "PageRank theo chủ đề, liên kết rác và HITS" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/1

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec04-s01-01, lec04-s01-02, lec04-s01-03, lec04-s01-04, lec04-s01-05, lec04-s01-06, lec04-s01-07, lec04-s01-08, lec04-s01-09, lec04-s01-10, lec04-s01-11, lec04-s01-12), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec04-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
Đã đọc xong 12 trang, `mach.md`, nhận xét lần trước và các mạch khác. Dưới đây là báo cáo.

---

# Nhận xét bản sửa mạch 1 «PageRank theo chủ đề, liên kết rác và HITS» (lec04-s01-01 … lec04-s01-12)

## Kể lại như sinh viên

*Chỉ dựa vào ảnh và chữ trên trang, cộng với những gì Bài 03 đã dạy.*

### 1. Ý đồ của phần này

Bài 03 cho mỗi trang một điểm PageRank. Công thức có ba phần, và phần thứ ba («dịch chuyển đều») được tô cam, ghi «sẽ đổi» (lec04-s01-02). Phần này hỏi: ngoài một điểm chung đó, liên kết còn cho những điểm xếp hạng nào (lec04-s01-05). Có ba bài toán:
- đưa các trang thuộc một chủ đề lên trước;
- không để một cụm trang tự dựng thổi điểm;
- cho mỗi trang hai điểm, trung tâm và uy tín.

Mỗi bài toán có một ví dụ, rồi đến bảng ứng dụng (lec04-s01-12). Bản đồ ở lec04-s01-04 cho biết hai bài đầu giải bằng «đổi nơi dịch chuyển», bài thứ ba bằng «tách hai vai trò».

- Bài 1 và bài 2 cần giải vì sao thì kể lại được:
  - lec04-s01-06 nay ghi rõ «Mỗi người một S: 10⁹ véc-tơ, không lưu nổi»;
  - lec04-s01-09 cho thấy Y gấp 3 lần A chỉ nhờ một bình luận.
- Bài 3 cần giải vì sao, tức một điểm PageRank hỏng ở đâu: **không rút ra được từ trang chiếu (lec04-s01-10, lec04-s01-11)**.

### 2. Các phương pháp xuất hiện

**PageRank theo chủ đề (lec04-s01-05 ô 1, lec04-s01-07)**
- *Ý tưởng:* khi nhảy, người lướt chỉ nhảy về các trang của S.
- *Từng bước:* người lướt vẫn đi theo liên kết như cũ. Phần «nhảy 1−β» không chia cho cả bốn trang nữa mà chỉ cho B, D, mỗi trang +1/10. A, C chỉ còn nhận điểm qua liên kết.
- *Vì sao giải được:* B, D là trang về xe (nay có câu này trên trang, kèm nhãn «tập S»). B, D lên 0,281, vượt C (0,181). A vẫn 0,257 vì «B trỏ tới A». Kể lại được.
- *Khác PageRank chung:* chỉ đổi số hạng (3). Muốn thấy trước đây mỗi trang nhận +1/20, sinh viên phải tự tính (1−β)/n = 1/20 từ lec04-s01-02. Không có hình nào đặt 1/20 cạnh 1/10.
- *Vì sao C tụt:* phải tự suy (C mất phần nhảy, chỉ còn nhận từ A và D). Trang không ghi.

**Ghép véc-tơ:** chỉ có tên (lec04-s01-03, lec04-s01-04). Với mạch 1 như vậy là đủ.

**Cụm thao túng (lec04-s01-08, lec04-s01-09).** Đây là hiện tượng, chưa phải thuật toán.
- *Ý tưởng:* kẻ gian dựng trang đích Y và các trang hỗ trợ P. Họ cần một bình luận trên trang «tác động được» để điểm chảy vào, rồi điểm đi vòng Y → P → Y.
- *Từng bước:* C gửi ½ điểm qua bình luận. P₁, P₂ trả «toàn bộ» điểm về Y. Cụm hứng thêm 3/35 điểm dịch chuyển. Kể lại được.
- *Chỗ chưa kể được:* P nhận bao nhiêu từ Y. Cạnh Y→P không có nhãn ½, nên 31/203 **không rút ra được từ trang chiếu (lec04-s01-09)**.

**TrustRank và khối lượng rác**
- Chỉ có tên, cộng đầu vào «tập nhỏ T trang tốt đã kiểm» (lec04-s01-08). Có thể đoán «nhảy về T» nhờ viền đôi và mũi tên «dùng lại» trên bản đồ (lec04-s01-04).
- «Thứ tự rà soát» là rà soát gì, theo điểm nào: **không rút ra được từ trang chiếu (lec04-s01-08)**.
- «Điểm cụm không nâng được» đọc thành «điểm của cụm thì không nâng được», sai nghĩa. Ý đúng là «điểm *mà* cụm không nâng được».

**HITS (lec04-s01-10, lec04-s01-11)**
- *Ý tưởng:* trung tâm tốt trỏ tới uy tín tốt, và ngược lại. Kể lại được.
- *Từng bước (vòng 1):* đặt mọi điểm trung tâm bằng 1. Uy tín của một trang bằng tổng điểm trung tâm của các trang trỏ vào nó. Trung tâm của một trang bằng tổng uy tín của các trang nó trỏ tới. Kể lại được.
- Các chỗ **không rút ra được từ trang chiếu (lec04-s01-11)**:
  - đầu ra cuối cùng là gì, lặp bao lâu, số lớn dần thì xử lý ra sao;
  - nhãn «2» trên ba cạnh ra của A nghĩa là gì. Ô trung tâm cạnh A vẫn ghi 1, trong khi bảng ghi 6.
- *Vì sao hai điểm tốt hơn một điểm:* **không rút ra được từ trang chiếu (lec04-s01-10, lec04-s01-11)**.
- *Khác PageRank:* HITS cộng nguyên điểm, không chia cho bậc ra, không nhảy. Không có câu nào trên trang nói điều này.
- *Nối với hình danh mục ở lec04-s01-10:* A ứng với danh mục, B, C, D ứng với học phần. Không có trên trang.

### 3. Các công thức chính

- **F(r)ᵢ (lec04-s01-02).** Kể lại được đủ ba phần:
  - (1): mỗi trang trỏ tới i chia đều phần β điểm của mình cho dⱼ cạnh ra;
  - (2): điểm bị kẹt ở nút cụt, nhân β, chia đều cho n trang;
  - (3): phần nhảy 1−β chia đều cho n trang, và đây là phần sẽ đổi.
- **10⁹·8n = 8·10¹⁸ byte (lec04-s01-06).** Mỗi người một véc-tơ dài n = 10⁹, mỗi véc-tơ 8 GB, nhân 10⁹ người, ra «không lưu nổi». Kể lại được. «8 byte mỗi số» phải tự suy, nhưng chỗ này nhẹ.
- **+1/10 (lec04-s01-07):** bằng (1−β)/|S| = 1/5 · 1/2. Kể lại được nếu nhớ β = 4/5.
- **r\*_Y (lec04-s01-09).** Kể lại được đủ:
  - 4/5 là β;
  - ½ r\*_C ứng với nhãn ½ trên cạnh bình luận;
  - r\*_P₁ + r\*_P₂ ứng với hai nhãn «toàn bộ»;
  - 1/5 · 1/7 ứng với mũi tên chấm vào Y.

  Số 31/203 đọc được trên hình nhưng không biết từ đâu ra (xem ý 2).
- **Quy tắc trong bảng lec04-s01-11:** kể lại được.

**Tóm lại:**
- ý 1 thiếu «vì sao cần hai điểm»;
- ý 2 thiếu đầu ra của HITS, «thứ tự rà soát», và nguồn của 31/203;
- ý 3 gần đủ.

So với lần trước, đã đóng được hai chỗ hổng: kết luận ở lec04-s01-06 và câu «B, D là trang về xe» ở lec04-s01-07.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất lần trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Ưu tiên 1: đổi bảng vòng 1 thành ví dụ đầu ra (PageRank so với h\*, a\*) | lec04-s01-11 | **Chưa** | Lần thứ hai chưa làm. Đây vẫn là chỗ hổng lớn nhất. Bên dưới có thêm một phương án rẻ hơn. |
| Câu nêu chỗ hỏng của một điểm; «tính khi hỏi»; chú thích A ≈ danh mục | lec04-s01-10 | Chưa | Trang giữ nguyên. |
| Ba chuỗi xử lý; sửa dòng Google; câu hỏi cuối mạch | lec04-s01-12 | Chưa | Bảng giữ nguyên. Dòng Google vẫn là gắn nhãn ugc, không phải TrustRank. |
| Kết luận «không lưu sẵn được» | lec04-s01-06 | **Đã làm** | Tốt, gọn: «Mỗi người một S: 10⁹ véc-tơ, không lưu nổi». |
| Hình «jaguar»; đầu vào ghi đủ «đồ thị + S» | lec04-s01-06 | Chưa | Đây vẫn là trang bài toán duy nhất không có hình. |
| «B, D là trang về xe (tập S)» | lec04-s01-07 | **Đã làm** | Tốt. Có cả câu và nhãn «tập S» trên hai đỉnh, nên «jaguar» nối được với ví dụ. |
| Tô đậm B→A, D→C; hiện dần ba lượt | lec04-s01-07 | Chưa | Vẫn là nhãn lẻ «B trỏ tới A». Trang không có lượt bấm nào. |
| Câu vấn đề trước đầu vào; «điểm *mà* cụm không nâng được»; «danh sách để rà soát» | lec04-s01-08 | Chưa | Giữ nguyên. |
| Giữ bố cục A, B, C, D; gộp bảy nhãn 1/35; nhãn ½ trên Y→P; tô màu ngoặc; kiểm lộ đáp án; thu gọn chiều cao | lec04-s01-09 | Chưa | Giữ nguyên. Tiêu đề vẫn chạm mũi tên điều hướng phía trên. |
| Ô 2 vẽ P₁, P₂; ô 3 dùng đồ thị năm trang | lec04-s01-05 | Chưa | Giữ nguyên. |
| Ghi chú «+1/20 mỗi trang»; «đổi thành gì» dưới số hạng (3) | lec04-s01-02 | Chưa | Giữ nguyên. |
| Ngoặc cho nhãn «đổi nơi dịch chuyển» | lec04-s01-04 | Chưa | Lỗi nhỏ, giữ nguyên. |
| Ô A ghi 6; khóa đọc nhãn 2; bỏ vòng vàng đôi | lec04-s01-11 | Chưa | Giữ nguyên. |

**Nhận định chung:** vòng này chỉ sửa hai câu chữ, ở lec04-s01-06 và lec04-s01-07. Cả hai sửa đúng chỗ và đóng được hai mục «không rút ra được». Nhưng ba ưu tiên đầu, tức lec04-s01-10/11 và lec04-s01-12, vẫn chưa động tới. Vì vậy điểm hầu như không đổi.

---

## Kiểm trình tự (NT-DSFA-14)

Ở mạch 1, trình tự chỉ gồm *bài toán → ví dụ → ứng dụng* cho ba bài toán. Ý tưởng, mã giả, đánh giá và các bước sau nằm ở mạch 2–6. «Ứng dụng nêu một lần cho mỗi bài toán» được giữ đúng. Các chỗ lệch:

| Trang | Chỗ lệch | Đề xuất |
|---|---|---|
| lec04-s01-06 | Phép nhân chi phí là động cơ của cải tiến (mạch 3), và lặp lại ở lec04-s03-01. Trên trang bài toán, nó chiếm nửa trang. | Rút thành một dòng ràng buộc có kết luận. Nhường chỗ cho hình «jaguar». |
| lec04-s01-08 | Bài toán mở đầu bằng đầu vào của lời giải (T) trước khi nêu mối đe dọa. Đầu vào thiếu đồ thị. | Dòng đầu nêu vấn đề, sau đó mới đến đầu vào (đồ thị + T) và đầu ra. |
| lec04-s01-11 | «Ví dụ của bài toán» lại là chạy tay thuật toán, đứng trước ý tưởng (lec04-s06-01/02) và mã giả (lec04-s06-04). Nó trùng với lec04-s06-05 và không cho thấy đầu ra của bài toán. | Ví dụ phải cho thấy *đầu ra*, tức hai điểm khác một điểm (xem góp ý lec04-s01-11). |
| lec04-s01-12 | Ứng dụng gom ở cuối. Với ba bài toán trong một mạch, chấp nhận được. Lệch thật nằm ở nội dung: trang không nêu vai trò của thuật toán trong hệ thống, và dòng Google không phải TrustRank. | Ba chuỗi xử lý. |
| Cuối mạch | Không có câu hỏi hay bài tập cuối mạch. | Đặt một câu hỏi lên lec04-s01-12, không thêm trang. |

---

## Góp ý từng trang (những gì còn cần sửa)

**lec04-s01-11, ưu tiên 1.** Tác giả hai lần giữ bảng vòng 1, nên mình nêu hai phương án.

- *Phương án A (rẻ, giữ bảng):* thêm hai hàng vào bảng, hiện dần sau ⟨bấm 3⟩.
  - ⟨bấm 4⟩ hàng «lặp, chia cho số lớn nhất (mạch 6)»:
    - h\* = 1; 0,36; 0; 0,72; 0;
    - a\* = 0,21; 1; 1; 0,79; 0.
  - ⟨bấm 5⟩ hàng «PageRank chung (β = 4/5)»: 0,159; 0,201; 0,201; 0,201; 0,239. Số chính xác là A = 75/473, B = C = D = 95/473, E = 113/473 (mình đã giải lại hệ).
  - Chú thích hiện cùng ⟨bấm 5⟩: «Một điểm: E (trang cụt, chỉ C trỏ) đứng đầu, danh mục A đứng cuối. Hai điểm: A trung tâm nhất, B, C uy tín nhất.»

  Chỉ một câu này đã trả lời «vì sao cần hai điểm» và «đầu ra là gì».
- *Phương án B:* thay hẳn bảng bằng ba nhóm cột (PageRank, h\*, a\*), như đề xuất lần trước. Bảng vòng 1 để lại cho lec04-s06-05.
- Với cả hai phương án:
  - Ô trung tâm cạnh A ghi «1 → 6», hoặc chỉ hiện ô cuối của mỗi lượt. Hiện tại bảng ghi 6 mà hình ghi 1.
  - Thêm khóa đọc cho nhãn «2» trên cạnh, ví dụ «A: 2 + 2 + 2 = 6».
  - Bỏ vòng vàng đôi quanh B, C, D (trùng ký hiệu S, T), thay bằng tô nền.
  - Ghi «(chưa chuẩn hóa)» cạnh hàng 6, 3, 1, 4, 0 để khớp lec04-s06-01.

**lec04-s01-10.**
- Thêm dưới «Đầu ra»: «Một điểm PageRank lẫn "dẫn đường tốt" với "nội dung tốt": danh mục ít được trỏ nên điểm thấp dù dẫn đúng chỗ.»
- Dưới hình: «ví dụ sau: A ≈ danh mục; B, C, D ≈ học phần».
- Nửa trái còn trống, đủ chỗ cho hai dòng này.

**lec04-s01-12.** Thay bảng bằng ba chuỗi ngang *đầu vào → bước thuật toán → đầu ra dùng làm gì*:
1. **Pixie:** ghim của truy vấn (= S) → bước ngẫu nhiên «quay về ghim gốc» (= số hạng (3) đổi về S) → ghim điểm cao thành gợi ý.
2. **Google:** liên kết trong bình luận gắn nhãn ugc → cạnh đó không truyền điểm (cắt cạnh C→Y của lec04-s01-09). Ghi rõ: «cắt cạnh, chưa phải TrustRank».
3. **Twitter WTF:** vòng tin cậy (PageRank nhảy về chính người dùng, bài toán 1) → đồ thị hai phía, vòng tin cậy là trung tâm, người được theo dõi là uy tín (bài toán 3) → uy tín cao thành gợi ý theo dõi.

Câu hỏi cuối mạch, đặt ngay trên trang:
- Hỏi: «Ở lec04-s01-09, nếu C→Y mang nhãn ugc, Y còn đứng trên A không?»
- Đáp: **còn**, Y = 13/63 ≈ 0,206, A = 9/49 ≈ 0,184. Cụm vẫn hứng điểm dịch chuyển và giữ nó qua vòng Y→P→Y.
- Kết luận: cắt cạnh chưa đủ, phải đổi nơi dịch chuyển. Câu này nối thẳng sang lec04-s04-03.

**lec04-s01-06.**
- Nửa phải thêm hình: ô truy vấn «jaguar» nối tới năm trang ứng viên, ba trang xe (viền đôi, nhãn S) và hai trang động vật. Bên cạnh là hai cột thứ hạng: «PageRank chung», với một trang động vật đứng đầu, và «theo chủ đề xe», với ba trang xe đứng đầu.
- Rút phép nhân còn một dòng: «mỗi người một S → 10⁹ véc-tơ × 8 GB = 8·10¹⁸ byte: không lưu nổi».
- Đầu vào ghi «đồ thị liên kết + tập S».
- *Điểm mới:* câu đầu nói S theo truy vấn («jaguar về xe»), câu cuối lại nói S theo người («mỗi người một S»). Nên ghi «mỗi người (mỗi truy vấn) một S» để sinh viên không thấy hai câu lệch nhau.

**lec04-s01-07.**
- *Điểm mới:* dưới nhóm cột «PageRank chung», thêm nhãn nhỏ «nhảy đều: mỗi trang +1/20». Đối diện là «+1/10» ở đồ thị. Sinh viên thấy ngay phần nhảy dồn từ bốn trang về hai trang. Như vậy không cần sửa lec04-s01-02.
- Dưới cột C thay «ngoài S» bằng «ngoài S: mất phần nhảy». Tô đậm cạnh B→A thay cho nhãn lẻ «B trỏ tới A».
- Hiện dần: ⟨bấm 1⟩ cột chung, ⟨bấm 2⟩ mũi tên nhảy về S, ⟨bấm 3⟩ cột theo chủ đề.

**lec04-s01-09.**
- Thêm nhãn ½ trên Y→P₁, Y→P₂, cùng kiểu với ½ trên C→Y. Khi đó 31/203 = 4/5 · ½ · 9/29 + 1/35 kể lại được.
- Gộp bảy nhãn «1/35» thành một khóa đọc «mũi tên chấm: (1−β)/n = 1/35 mỗi trang». Chỉ giữ mũi tên vào Y và nhãn «cụm hứng 3/35».
- Đặt lại vùng «không tác động» theo bố cục A, B, C, D của lec04-s01-07, để sinh viên nhận ra đây là «đồ thị bốn trang + một bình luận».
- Thu chiều cao hình để tiêu đề không chạm mũi tên điều hướng.
- Kiểm việc lộ đáp án: hình có bốn lớp, chữ chỉ có hai lượt bấm. Cần bảo đảm các ô 0,310 / 0,153 / 0,103 ẩn trước ⟨bấm 1⟩. Ảnh trạng thái cuối không cho kiểm điều này.

**lec04-s01-08.**
- Dòng đầu: «Một bình luận và vài trang tự dựng đủ đẩy trang đích lên đầu PageRank.»
- Đầu vào: «đồ thị + tập nhỏ T trang đã kiểm».
- Đầu ra: «điểm *mà* cụm không nâng được; danh sách trang nghi để người kiểm rà soát».
- *Điểm mới:* vùng «không tác động» chỉ vẽ ba vòng đôi, ghi «T: đã kiểm tốt» và «phần lớn Web». Sinh viên dễ hiểu là cả phần lớn Web nằm trong T. Nên vẽ năm, sáu vòng đơn và chỉ hai vòng đôi, để thấy T là tập *nhỏ*.
- Đồng bộ ký hiệu: trang này dùng y, p viết thường; lec04-s01-09 dùng Y, P₁.

**lec04-s01-05.** Ô 2 vẽ P₁, P₂. Ô 3 dùng đồ thị năm trang (C→E, E viền nét đứt), để khớp lec04-s01-09 và lec04-s01-11.

**lec04-s01-04.** Thêm ngoặc dưới cột 1 và cột 2 cho nhãn «đổi nơi dịch chuyển».

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng đang đúng bằng trần: 12 + 11 + 9 + 12 + 8 + 12 + 8 = 72 trang. Mọi đề xuất trên đều sửa trong trang, không thêm trang nào:
- hai hàng HITS thêm vào bảng có sẵn ở lec04-s01-11;
- câu hỏi cuối mạch đặt trên lec04-s01-12;
- hình «jaguar» thay chỗ phép nhân ở lec04-s01-06.

## Thứ tự ưu tiên sửa

1. **lec04-s01-11 và lec04-s01-10.** Cho thấy đầu ra hai điểm so với một điểm. Phương án A chỉ cần thêm hai hàng và một câu.
2. **lec04-s01-12.** Nêu vai trò thuật toán trong hệ thống, sửa dòng Google, thêm câu hỏi ugc cuối mạch.
3. **lec04-s01-09.** Thêm nhãn ½ trên Y→P, gộp các nhãn 1/35, kiểm việc lộ đáp án.
4. **lec04-s01-08.** Thêm câu vấn đề, sửa «điểm *mà*», cho thấy T nhỏ.
5. **lec04-s01-07 và lec04-s01-06.** Thêm nhãn +1/20, hình «jaguar».
6. Sửa nhỏ ở lec04-s01-05 và lec04-s01-04.

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 8,0 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 7,5 |
