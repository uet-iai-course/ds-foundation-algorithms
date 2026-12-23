# Nhận xét của Claude CLI (thay Codex): mạch 1 "PageRank theo chủ đề, liên kết rác và HITS", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `216ee54` cộng thay đổi chưa commit; 12 trang (lec04-s01-01, lec04-s01-02, lec04-s01-03, lec04-s01-04, lec04-s01-05, lec04-s01-06, lec04-s01-07, lec04-s01-08, lec04-s01-09, lec04-s01-10, lec04-s01-11, lec04-s01-12).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét bản sửa mạch 1 «PageRank theo chủ đề, liên kết rác và HITS» (lec04-s01-01 … lec04-s01-12)

## Kể lại như sinh viên

*Phần này chỉ dựa vào ảnh và chữ trên mặt trang, cùng những gì Bài 03 đã dạy.*

### 1. Ý đồ của phần này

- **Từ đâu tới:** Bài 03 cho mỗi trang một điểm PageRank. Công thức có ba phần. Phần thứ ba là dịch chuyển đều, được tô cam và ghi «sẽ đổi» (lec04-s01-02).
- **Vấn đề:** phần này hỏi liên kết còn cho những điểm xếp hạng nào khác (lec04-s01-05). Có ba bài toán, mỗi bài một hình nhỏ trên cùng đồ thị:
  - đưa trang mình quan tâm lên trước, bằng cách nhảy về S;
  - không để cụm trang tự dựng thổi điểm;
  - cho mỗi trang hai điểm: trung tâm và uy tín.
- **Đi tới đâu:** mỗi bài toán có một ví dụ số, rồi đến bảng ứng dụng. Hai bài đầu giải bằng «đổi nơi dịch chuyển», bài thứ ba bằng «tách hai vai trò» (lec04-s01-01, lec04-s01-04).

**Hai chỗ chưa kể lại được:**
- Vì sao cần bài toán thứ ba, tức một điểm PageRank thì hỏng ở đâu: **không rút ra được từ trang chiếu (lec04-s01-10, lec04-s01-11)**.
- Vì sao bài toán thứ nhất không giải được bằng cách lưu sẵn cho mỗi người một véc-tơ: phép tính 8·10¹⁸ byte có trên trang, nhưng kết luận «không lưu nổi» thì **không rút ra được từ trang chiếu (lec04-s01-06)**.

### 2. Các phương pháp xuất hiện

**PageRank theo chủ đề (lec04-s01-05 ô 1, lec04-s01-07)**
- *Ý tưởng:* khi «nhảy», người lướt chỉ nhảy về các trang trong S.
- *Từng bước:* người lướt vẫn đi theo liên kết như cũ. Phần nhảy 1−β không rải cho cả bốn trang nữa mà chia cho B, D, mỗi trang +1/10. A, C chỉ nhận điểm qua liên kết. Kể lại được nhờ ô «nhảy 1−β» và hai mũi tên +1/10.
- *Vì sao giải được:* B, D tăng từ 0,226 lên 0,281, C giảm xuống 0,181. A nằm ngoài S nhưng vẫn được 0,257 nhờ nhãn «B trỏ tới A». Kể lại được.
- *Khác PageRank chung:* chỉ đổi số hạng (3). Kể lại được, nhưng sinh viên phải tự ghép «sẽ đổi» ở lec04-s01-02 với mũi tên ở lec04-s01-07. Không trang nào đặt 1/20 (nhảy đều trên bốn trang) cạnh 1/10 (nhảy về S).
- *Nối với «jaguar»:* B, D có phải «trang về xe» không thì **không rút ra được từ trang chiếu (lec04-s01-07)**.

**Ghép véc-tơ**
- Chỉ có tên (lec04-s01-03, lec04-s01-04). Với mạch 1 như vậy là đúng vai.
- Động cơ thì thiếu kết luận (xem lec04-s01-06 ở trên).

**Cụm thao túng (lec04-s01-08, lec04-s01-09).** Đây là hiện tượng, chưa phải thuật toán.
- *Ý tưởng:* kẻ gian sở hữu Y và các trang P. Họ chỉ cần một bình luận trên trang «tác động được» để mở cửa, rồi điểm đi vòng Y → P → Y.
- *Từng bước:*
  - C gửi nửa điểm qua bình luận (nhãn ½ trên cạnh C→Y);
  - P₁, P₂ trả «toàn bộ» điểm về Y;
  - cả cụm hứng thêm 3/35 điểm dịch chuyển.

  Kể lại được.
- *Vì sao Y cao:* Y có ba nguồn điểm. Kể lại được.
- *Chỗ chưa kể được:* P nhận nửa điểm của Y, nhưng cạnh Y→P không có nhãn ½, nên phải tự đếm cạnh ra (lec04-s01-09).

**TrustRank và Khối lượng rác**
- Chỉ có tên và đầu vào «tập T trang tốt đã kiểm» (lec04-s01-08).
- Đoán được «nhảy về T» nhờ ba dấu hiệu:
  - viền đôi dùng cho S ở lec04-s01-07 và cho T ở lec04-s01-08;
  - mũi tên «dùng lại» trên bản đồ (lec04-s01-04);
  - nhãn «đổi nơi dịch chuyển».
- «Thứ tự rà soát» là rà soát gì, xếp theo điểm nào: **không rút ra được từ trang chiếu (lec04-s01-08)**.

**HITS (lec04-s01-10, lec04-s01-11)**
- *Ý tưởng:* trung tâm tốt trỏ tới uy tín tốt, và ngược lại. Kể lại được.
- *Từng bước:* đặt mọi điểm trung tâm bằng 1. Uy tín của một trang bằng tổng điểm trung tâm của các trang trỏ vào nó. Trung tâm của một trang bằng tổng điểm uy tín của các trang nó trỏ tới. Kể lại được, hình hiện dần theo từng hàng bảng.
- *Vì sao giải được:* sau vòng 1, A có điểm trung tâm 6, còn B, C, D cùng có uy tín 2. Nhưng ba điều sau **không rút ra được từ trang chiếu (lec04-s01-11)**:
  - đây chỉ là vòng 1, vậy đầu ra cuối cùng là gì;
  - phải lặp bao nhiêu vòng;
  - số tăng mãi thì xử lý ra sao.
- *Vì sao một điểm không đủ:* **không rút ra được từ trang chiếu (lec04-s01-10, lec04-s01-11)**.
- *Khác PageRank:* HITS cộng nguyên điểm, không chia cho bậc ra, không có bước nhảy. Không có câu nào so sánh (lec04-s01-11), chỉ sinh viên tinh ý mới tự thấy.
- *Nối với hình lec04-s01-10:* A ứng với «danh mục», B, C, D ứng với «học phần». Không có trên trang (lec04-s01-11).

### 3. Các công thức chính

- **F(r)ᵢ (lec04-s01-02).** Kể lại được đủ cả ba phần:
  - (1): mỗi trang trỏ tới i chia đều điểm của mình cho d_j cạnh ra, chỉ phần β đi theo liên kết;
  - (2): điểm bị kẹt ở nút cụt, nhân β, chia đều cho n trang;
  - (3): phần nhảy 1−β chia đều cho n trang, và đây là phần «sẽ đổi».

  Đổi thành gì thì phải sang lec04-s01-07 mới thấy.
- **10⁹·8n = 8·10¹⁸ byte (lec04-s01-06).**
  - 8 byte cho mỗi số × n = 10⁹ trang, ra 8 GB cho một véc-tơ, nhân với 10⁹ người. Ý «8 byte mỗi số» phải tự suy.
  - Vì sao mỗi người cần một véc-tơ (vì mỗi người một S): **không rút ra được từ trang chiếu (lec04-s01-06)**.
  - Kết luận «không lưu sẵn được»: **không rút ra được từ trang chiếu (lec04-s01-06)**.
- **+1/10 (lec04-s01-07):** bằng (1−β)/|S| = 1/5 · 1/2. Kể lại được nếu nhớ β = 4/5.
- **r\*_Y (lec04-s01-09).** Kể lại được đủ:
  - 4/5 là β;
  - ½ r\*_C ứng với nhãn ½ trên cạnh bình luận;
  - r\*_P₁ + r\*_P₂ ứng với hai nhãn «toàn bộ»;
  - 1/5 · 1/7 ứng với mũi tên chấm vào Y.

  Thay 19/203 và 31/203 đọc trên hình sẽ ra 9/29 ≈ 0,310, khớp với thanh của Y. Riêng 31/203 lấy từ đâu thì sinh viên tự suy được, nhưng trang không ghi.
- **Các quy tắc trong bảng lec04-s01-11:** kể lại được.

**Tóm lại:**
- ý 1 gần đủ, chỉ thiếu «vì sao cần hai điểm»;
- ý 2 thiếu ba chỗ: HITS (lec04-s01-10, lec04-s01-11), động cơ ở lec04-s01-06, và «thứ tự rà soát» ở lec04-s01-08;
- ý 3 gần đủ, chỉ thiếu kết luận ở lec04-s01-06.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất lần trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Viết F thành ba số hạng, định nghĩa n | lec04-s01-02 | **Đã làm** | Tốt. d_j và δ(r) giờ đã có chỗ đứng trong công thức. |
| Đánh dấu số hạng (3) là chỗ sẽ đổi | lec04-s01-02 | **Một phần** | Đã tô cam và ghi «sẽ đổi». Chưa nói đổi thành gì (về S, về T; HITS bỏ hẳn), chưa có hình 4 mũi tên 1/20 để đối chiếu với 1/10. |
| Thêm ngoặc cho nhãn «đổi nơi dịch chuyển» | lec04-s01-04 | Chưa | Lỗi nhỏ: nhãn vẫn nằm lơ lửng giữa cột 1 và cột 2. |
| Ba ô hình, cùng một đồ thị | lec04-s01-05 | **Đã làm** | Tốt, đây là thay đổi đắt nhất của bản sửa. Còn hai lệch: ô 3 dùng đồ thị bốn trang (C→A), trong khi ví dụ lec04-s01-11 dùng năm trang (C→E); ô 2 có một P, ví dụ có P₁, P₂. |
| Hình «jaguar» và kết luận «không lưu nổi» | lec04-s01-06 | Chưa | Trang vẫn chỉ có chữ và phép nhân. |
| Ô «nhảy 1−β» với hai mũi tên +1/10 | lec04-s01-07 | **Đã làm** | Tốt. Có thêm nhãn «ngoài S» dưới A, C. Chưa làm: câu «B, D là trang về xe», tô đậm B→A và D→C, hiện dần theo lượt bấm. |
| Câu vấn đề trước đầu vào; «điểm *mà* cụm không nâng được» | lec04-s01-08 | Chưa | Đã có khóa đọc viền đôi («T: đã kiểm tốt»). |
| Nối phương trình với hình | lec04-s01-09 | **Đã làm phần lớn** | Có nhãn ½, «toàn bộ», 19/203, 31/203, «cụm hứng 3/35», «điểm quay về Y»: phương trình giờ đọc được trên hình. Chưa làm: gộp bảy nhãn 1/35; giữ bố cục A, B, C, D; đối chiếu với trường hợp không có bình luận; tô cùng màu ngoặc và cạnh. Còn phải kiểm có lộ đáp án không. |
| Bỏ dòng chi phí; thêm định nghĩa vòng tròn | lec04-s01-10 | **Đã làm** | Tốt. Chưa có câu «tính khi hỏi, theo truy vấn». |
| Đổi sang ví dụ đầu ra (PageRank so với h\*, a\*) | lec04-s01-11 | **Chưa** | Đây là ưu tiên số 1 lần trước, và là nguồn của chỗ hổng lớn nhất còn lại. |
| Sửa nhãn «uy tín nhất» | lec04-s01-11 | **Đã làm** | Vòng đậm giờ bao cả B, C, D, đúng với vòng 1. |
| Hiện dần theo lượt bấm | lec04-s01-11 | **Đã làm** | Có ⟨bấm 1–3⟩ khớp từng hàng bảng. |
| Không dùng viền đôi cho «uy tín» | lec04-s01-11 | Chưa | Vòng vàng đôi quanh B, C, D trùng ký hiệu S (lec04-s01-07) và T (lec04-s01-08). |
| Ba chuỗi xử lý; ghi chú dòng Google; câu hỏi cuối mạch | lec04-s01-12 | Chưa | Bảng giữ nguyên như bản trước. |

**Nhận định chung:** khoảng một nửa đề xuất đã được làm. Những gì đã làm, tức các hình ở lec04-s01-02, lec04-s01-05, lec04-s01-07, lec04-s01-09, đều làm tốt. Ở lec04-s01-07, sinh viên giờ *thấy* được cơ chế nhảy về S. Ở lec04-s01-09, sinh viên đọc được phương trình trên hình. Phần chưa làm lại rơi đúng vào ưu tiên 1 (vì sao cần hai điểm), ưu tiên 4 (vai trò của thuật toán trong ứng dụng) và ưu tiên 5 (lec04-s01-06, lec04-s01-08).

---

## Kiểm trình tự (NT-DSFA-14)

Ở mạch 1, trình tự chỉ gồm *bài toán → ví dụ → ứng dụng* cho ba bài toán. Các bước còn lại nằm ở mạch 2–6. Quy tắc «ứng dụng nêu một lần cho mỗi bài toán» được giữ đúng. Các chỗ lệch:

| Trang | Chỗ lệch | Đề xuất |
|---|---|---|
| lec04-s01-06 | Phép tính chi phí, vốn là động cơ cho cải tiến ở mạch 3, nằm trên trang bài toán và không có kết luận. Phép nhân lặp nguyên ở lec04-s03-01. | Chỉ giữ một dòng ràng buộc có kết luận. Phép nhân để lại cho lec04-s03-01. |
| lec04-s01-08 | Bài toán được phát biểu bằng đầu vào của lời giải (T) trước khi nêu vấn đề. Đầu vào cũng thiếu đồ thị. | Dòng đầu nêu vấn đề, sau đó mới đến đầu vào (đồ thị + T) và đầu ra. |
| lec04-s01-11 | Ví dụ của bài toán lại là chạy tay thuật toán, đi trước ý tưởng và mã giả (lec04-s06-04). Nội dung trùng lec04-s06-01 và lec04-s06-05. Số liệu chưa chuẩn hóa (6, 3, 1, 4, 0) đặt cạnh số đã chuẩn hóa ở lec04-s06-05 (3, 3/2, 1/2, 2, 0) dễ làm sinh viên tưởng có lỗi. | Đổi thành ví dụ về đầu ra (xem góp ý lec04-s01-11). |
| lec04-s01-12 | Ứng dụng gom ở cuối, không đứng ngay sau từng ví dụ. Đây là lệch nhẹ, chấp nhận được với ba bài toán trong một mạch. Lệch thật nằm ở nội dung: trang không nêu vai trò của thuật toán trong hệ thống. Dòng Google mô tả cách gắn nhãn liên kết, không phải TrustRank. | Làm lại thành ba chuỗi xử lý. |
| Cuối mạch | Không có câu hỏi hay bài tập cuối mạch. | Đặt hai câu hỏi lên lec04-s01-12, không thêm trang. |

---

## Góp ý từng trang (những gì còn cần sửa)

**lec04-s01-02.**
- Thêm ⟨bấm 1⟩: dưới số hạng (3), một dòng nhỏ «bốn trang: mỗi trang +1/20».
- Kèm ghi chú cam «Bài 04: về S (chủ đề), về T (rác): chỉ trang trong tập nhận phần này; HITS bỏ (3), tách r thành h, a».
- Như vậy câu tựa ở lec04-s01-01 có chỗ bám trên công thức, và 1/20 đối chiếu được với 1/10 ở lec04-s01-07.

**lec04-s01-05.**
- Ô 3 nên đổi sang đồ thị năm trang, bỏ C→A, thêm C→E với E viền nét đứt, để khớp lec04-s01-11.
- Ô 2 nên vẽ P₁, P₂ thay cho một P.

**lec04-s01-06.** Đây là trang bài toán duy nhất chưa có hình. Đề xuất hình ở nửa phải:
- Ô truy vấn «jaguar» nối tới năm trang ứng viên: ba trang xe (viền đôi, nhãn S) và hai trang động vật.
- Hai cột xếp hạng đặt cạnh nhau: «PageRank chung», với một trang động vật đứng đầu, và «theo chủ đề xe», với ba trang xe đứng đầu.
- Thay phép nhân bằng một dòng: «mỗi người một S → mỗi người một véc-tơ 8 GB → 10⁹ người: 8·10¹⁸ byte, **không lưu sẵn được** (mạch 2: tính khi hỏi; mạch 3: ghép)».
- Đầu vào ghi đủ: «đồ thị liên kết + tập S».

**lec04-s01-07.**
- Dòng 2 sửa thành «Giả sử B, D là trang về xe (tập S)».
- Tô đậm hai cạnh B→A và D→C, nhãn «S trỏ tới». Sau đó bỏ nhãn lẻ «B trỏ tới A» trên cột A.
- Tùy chọn hiện dần:
  - ⟨bấm 1⟩ cột PageRank chung;
  - ⟨bấm 2⟩ mũi tên nhảy về S;
  - ⟨bấm 3⟩ cột theo chủ đề.

**lec04-s01-08.**
- Dòng đầu: «Một bình luận và vài trang tự dựng đủ đẩy trang đích lên đầu PageRank.»
- Đầu vào: «đồ thị + tập nhỏ T trang đã kiểm».
- Đầu ra: «điểm *mà* cụm không nâng được; danh sách trang nghi để người kiểm rà soát».
- Giữ dòng «Người kiểm xem ít trang; cụm lớn tùy ý» làm ràng buộc.

**lec04-s01-09.**
- *Bố cục:* nên giữ A trên trái, B trên phải, C dưới trái, D dưới phải như lec04-s01-07 và ô 2 của lec04-s01-05, rồi gắn Y vào C. Bố cục hiện tại (B, D bên trái, A ở giữa, C bên phải) làm sinh viên không nhận ra «đồ thị bốn trang thêm một bình luận».
- *Bảy nhãn 1/35:* thay bằng một khóa đọc «mũi tên chấm: (1−β)/n = 1/35 mỗi trang». Chỉ giữ mũi tên chấm vào Y (ứng với số hạng trong phương trình) và nhãn «cụm hứng 3/35».
- *Cạnh Y→P₁, Y→P₂:* ghi ½, cùng kiểu với nhãn ½ trên cạnh C→Y. Khi đó 31/203 = 4/5 · ½ · 9/29 + 1/35 kể lại được.
- *Màu:* tô ngoặc «C→Y» và «P₁,P₂→Y» của phương trình cùng màu nâu với các cạnh tương ứng, ngoặc (1−β)/n cùng kiểu chấm.
- *Lời giải:* thêm một dòng đối chiếu bằng thứ hạng: «bốn trang: A đứng đầu; thêm một bình luận: Y, P₁, P₂ chiếm ba hạng đầu, A xuống thứ tư». Nên so thứ hạng chứ không so 0,321 với 0,103, vì n đổi từ 4 lên 7 tự nó đã làm điểm giảm.
- *Lộ đáp án:* hình có bốn lớp nhưng chữ chỉ có hai lượt bấm. Cần kiểm các ô 0,310 / 0,153 / 19/203 / 31/203 phải ẩn ở ⟨bấm 0⟩. Nếu không, câu hỏi tự lộ đáp án.
- *Trình bày:* tiêu đề đang sát mũi tên điều hướng phía trên, phương trình đè mũi tên phía dưới. Nên thu gọn chiều cao hình.

**lec04-s01-10.**
- Thêm một câu nêu chỗ hỏng: «Một điểm PageRank không tách được "dẫn đường tốt" với "nội dung tốt": danh mục ít được trỏ nên điểm thấp dù dẫn tới đúng học phần.»
- Thêm dòng «Tính khi hỏi, trên các trang của truy vấn».
- Thêm chú thích nhỏ dưới hình: «ví dụ sau: A ≈ danh mục; B, C, D ≈ học phần».

**lec04-s01-11.** Đây là thay đổi quan trọng nhất còn lại: đổi bảng vòng 1 thành ví dụ về *đầu ra*.
- Giữ đồ thị năm trang, ghi «đồ thị bốn trang, đổi C→A thành C→E».
- Ba nhóm cột cho A … E, hiện dần:
  - ⟨bấm 1⟩ PageRank chung (β = 4/5, nút cụt chia đều): A 0,159; B = C = D 0,201; E 0,239. Mình đã giải lại hệ: A = 75/473, B = C = D = 95/473, E = 113/473. Chú thích: «một điểm: trang cụt E đứng đầu, danh mục A đứng cuối».
  - ⟨bấm 2⟩ trung tâm h\* = (1; 0,358; 0; 0,717; 0), lấy từ lec04-s06-02. Chú thích: «A trung tâm nhất».
  - ⟨bấm 3⟩ uy tín a\* = (0,209; 1; 1; 0,791; 0). Chú thích: «B, C uy tín nhất; E được C trỏ, nhưng C không phải trung tâm tốt, nên a_E = 0».
- Một dòng quy tắc bằng lời, đặt trên hình: «uy tín = cộng trung tâm trỏ vào; trung tâm = cộng uy tín trang mình trỏ; lặp tới khi tỷ số ổn định (mạch 6)».
- Bảng vòng 1 để lại cho lec04-s06-05.
- Đánh dấu «cao nhất» bằng cột tô đậm, không dùng vòng vàng đôi.
- Nếu tác giả vẫn giữ bảng vòng 1, cần ba sửa đổi nhỏ:
  - ghi «(chưa chuẩn hóa)» để khớp lec04-s06-01;
  - ô trung tâm cạnh A phải ghi 6, hoặc «1 → 6», chứ không giữ 1;
  - thêm khóa đọc cho ba nhãn 2 trên các cạnh A→B, A→C, A→D, ví dụ «A: 2 + 2 + 2 = 6».

**lec04-s01-12.** Thay bảng ba cột bằng ba chuỗi xử lý ngang. Mỗi chuỗi ghi: đầu vào → bước thuật toán → đầu ra dùng làm gì.
1. **Pixie (Pinterest):** ghim của truy vấn (= S) → bước ngẫu nhiên trên đồ thị ghim–bảng, «quay về ghim gốc» (= số hạng (3) đổi về S) → ghim điểm cao thành gợi ý.
2. **Google:** liên kết trong bình luận gắn nhãn ugc → cạnh đó không truyền điểm (cắt đúng cạnh C→Y của lec04-s01-09). Ghi chú: «cắt cạnh, không phải TrustRank».
3. **Twitter WTF:** vòng tin cậy, tính bằng PageRank dịch chuyển về chính người dùng (bài toán 1) → đồ thị hai phía: vòng tin cậy là trung tâm, người họ theo dõi là uy tín (biến thể HITS, bài toán 3) → uy tín cao thành gợi ý theo dõi.

Câu hỏi cuối mạch, đặt ngay trên trang này:
- «Pixie "quay về ghim gốc" ứng với số hạng nào của F ở lec04-s01-02?» Đáp án: (3).
- «Trên đồ thị lec04-s01-09, Google gắn nhãn ugc cho C→Y nên cạnh này không truyền điểm. Y còn đứng trên A không?» Đáp án:
  - **còn**: Y = 13/63 ≈ 0,206, A = 9/49 ≈ 0,184;
  - lý do: cụm vẫn hứng 3/35 điểm dịch chuyển và giữ lại điểm qua vòng Y→P→Y;
  - kết luận: cắt cạnh chưa đủ, phải đổi nơi dịch chuyển, tức TrustRank.

  Câu này nối thẳng sang lec04-s04-03 (thẻ «dịch chuyển đều: 0,206»).

---

## Ngân sách trang (NT-DSFA-16)

- Đếm lại phần giảng: 12 + 11 + 9 + 12 + 8 + 12 + **8** = **72 trang**. Mạch 7 có tám trang, từ lec04-s07-00 tới lec04-s07-07. Lần trước đếm 7 là sai. Như vậy phần giảng đang **đúng bằng trần** (giả định mạch 8 không tính).
- Mọi đề xuất trên đều sửa trong trang, không thêm trang nào:
  - ví dụ đầu ra HITS thay thế bảng vòng 1 ngay trên lec04-s01-11;
  - câu hỏi cuối mạch đặt trên lec04-s01-12.

## Thứ tự ưu tiên sửa

1. **lec04-s01-11 và lec04-s01-10:** chuyển sang ví dụ đầu ra, cho thấy một điểm xếp E lên đầu và A xuống cuối, còn hai điểm tách được A với B, C. Đây là chỗ hổng duy nhất còn chặn ý 1 và ý 2 của phần kể lại.
2. **lec04-s01-12:** nêu vai trò của thuật toán trong từng hệ thống, sửa dòng Google, thêm câu hỏi ugc cuối mạch.
3. **lec04-s01-06:** thêm kết luận «không lưu sẵn được» và hình «jaguar».
4. **lec04-s01-09:** giữ bố cục đồ thị, gộp các nhãn 1/35, ghi ½ trên cạnh Y→P, kiểm việc lộ đáp án.
5. **lec04-s01-08:** đặt câu vấn đề trước đầu vào.
6. Sửa nhỏ: chú thích cam ở lec04-s01-02, ô 3 ở lec04-s01-05, ngoặc ở lec04-s01-04, câu «B, D là trang về xe» ở lec04-s01-07.

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 8,0 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 7,5 |
