# Nhận xét của Claude CLI (thay Codex): mạch 1 "PageRank theo chủ đề, liên kết rác và HITS", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d3e7583` cộng thay đổi chưa commit; 12 trang (lec04-s01-01, lec04-s01-02, lec04-s01-03, lec04-s01-04, lec04-s01-05, lec04-s01-06, lec04-s01-07, lec04-s01-08, lec04-s01-09, lec04-s01-10, lec04-s01-11, lec04-s01-12).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "PageRank theo chủ đề, liên kết rác và HITS" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/1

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
Mình đã đọc xong 12 trang và tệp các mạch khác, giờ viết báo cáo.

# Báo cáo góp ý mạch 1: «PageRank theo chủ đề, liên kết rác và HITS» (lec04-s01-01 … lec04-s01-12)

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên mặt trang, cùng những gì Bài 03 đã dạy.)*

### 1. Ý đồ của phần này

Ở Bài 03, mỗi trang có một điểm PageRank chung. Người lướt đi theo liên kết, và khi «dịch chuyển» thì nhảy đều tới mọi trang (lec04-s01-02). Phần này hỏi: từ cùng các liên kết đó, ta còn rút ra được những điểm xếp hạng nào khác (lec04-s01-05)? Có ba bài toán:
- điểm theo sở thích: tìm «jaguar» thì muốn trang về xe đứng trước (lec04-s01-06, -07);
- điểm không bị cụm rác thổi lên: chỉ một bình luận cùng hai trang tự dựng đã đưa Y lên đầu (lec04-s01-08, -09);
- hai điểm cho mỗi trang, một cho vai «danh mục», một cho vai «được trỏ tới» (lec04-s01-10, -11).

Phần này đi từ công thức PageRank, qua ba bài toán (mỗi bài một ví dụ số), tới bảng ứng dụng. Hướng giải là «đổi nơi dịch chuyển hoặc tách hai vai trò» (lec04-s01-01, -04).

Chỗ hổng: **vì sao một điểm PageRank lại không đủ cho bài toán hai vai trò** thì không rút ra được từ trang chiếu (lec04-s01-10). Trang chỉ ghi «PageRank gộp hai vai trò», không có ví dụ nào cho thấy gộp thì hỏng ở đâu.

### 2. Các phương pháp xuất hiện

| Phương pháp | Ý tưởng một câu | Từng bước, bằng lời | Vì sao giải được | Khác phương pháp trước |
|---|---|---|---|---|
| PageRank chung (nhắc lại, lec04-s01-02) | Điểm của trang gồm phần chảy theo liên kết và phần nhảy đều. | Thuộc Bài 03, trang này không nhắc lại. | — | — |
| PageRank theo chủ đề (lec04-s01-07) | Người lướt khi nhảy thì chỉ nhảy về các trang trong S. | **Không rút ra được từ trang chiếu (lec04-s01-07).** Hình chỉ có đồ thị và hai nhóm cột, không có mũi tên dịch chuyển. Các số 0,257 / 0,281 / 0,181 hiện ra mà không có cách tính. | B, D nhận phần nhảy nên vượt C. A ở ngoài S vẫn cao vì «B trỏ tới A». Ý này rút ra được, nhưng chỉ nhờ một nhãn nhỏ. | Chỉ đổi nơi nhảy. Ý này chỉ ghép được từ lec04-s01-01 và nhãn «đổi nơi dịch chuyển» ở lec04-s01-04, không nằm trên lec04-s01-07. |
| Ghép véc-tơ | Chỉ có tên (lec04-s01-03, -04). | Không có trên trang, và với mạch 1 thì như vậy là đúng vai. | Con số 8·10¹⁸ byte (lec04-s01-06) gợi ý vì sao cần ghép, nhưng **kết luận «không lưu nổi, nên cần cách khác» không có trên trang (lec04-s01-06)**. | — |
| PageRank trên cụm thao túng (lec04-s01-09) | Đây là hiện tượng, chưa phải phương pháp: điểm đi vòng Y → P → Y. | Y nhận nửa điểm của C và toàn bộ điểm của P₁, P₂. P₁, P₂ lại nhận điểm từ Y. | **Vì sao vòng này nhân điểm lên (mỗi vòng giữ lại bao nhiêu) thì không rút ra được từ trang chiếu (lec04-s01-09).** Trang chỉ có nhãn «điểm quay về Y». | — |
| TrustRank | Chỉ có tên và đầu vào «tập T trang tốt đã kiểm» (lec04-s01-08). | Không có trên trang. Chỉ đoán được «dịch chuyển về T» nhờ mũi tên «dùng lại» ở lec04-s01-04. | Trang khẳng định «điểm cụm không nâng được», nhưng **vì sao thì không rút ra được từ trang chiếu (lec04-s01-08)**. | — |
| Khối lượng rác | Chỉ có tên (lec04-s01-03, -04). | — | — | — |
| HITS (lec04-s01-10, -11) | Mỗi trang có hai điểm: uy tín là tổng điểm trung tâm của các trang trỏ vào nó; trung tâm là tổng điểm uy tín của các trang nó trỏ tới. | Rút ra được từ bảng lec04-s01-11: đặt mọi điểm trung tâm bằng 1, làm lượt uy tín, rồi lượt trung tâm. | A trỏ tới nhiều trang uy tín nên A trung tâm nhất. **Vì sao phải lặp nhiều vòng, số tăng mãi thì xử lý ra sao, khi nào dừng: không rút ra được từ trang chiếu (lec04-s01-11).** | Không chia cho bậc ra, không có bước nhảy, dùng hai véc-tơ. **Không rút ra được từ trang chiếu (lec04-s01-10, -11)**, vì không có câu hay hình nào so sánh với PageRank. Nhãn «uy tín nhất» chỉ đặt ở D trong khi B, C, D đang bằng nhau (cùng 2), nên dễ hiểu sai. |

### 3. Các công thức chính

- **r\* = F(r\*)** (lec04-s01-02): véc-tơ điểm không đổi sau một bước lướt. Ý này rút ra được.
- **F(r) = βM̄r + (1−β)u** (lec04-s01-02): β = 4/5 phần điểm đi theo liên kết (1), 1/5 nhảy đều (2). Tuy vậy:
  - **M̄ là gì** (chia theo d_j? có bù nút cụt không?) và **u là gì** (1/n cho mỗi trang?) thì không rút ra được từ trang chiếu (lec04-s01-02). Trang cũng không định nghĩa n.
  - d_j và δ(r) được liệt kê ở dòng «Ký hiệu» nhưng không xuất hiện trong công thức, nên sinh viên không biết chúng nằm ở đâu.
- **10⁹ · 8n = 8·10¹⁸ byte** (lec04-s01-06): số người × số trang × 8 byte cho mỗi số; ngoặc «8 GB» là một véc-tơ. «8 byte mỗi số» phải tự suy ra. Còn **«mỗi người có S riêng nên cần véc-tơ riêng» và «vì vậy không lưu sẵn được» thì không rút ra được từ trang chiếu (lec04-s01-06)**.
- **r\*_Y = 4/5·(½ r\*_C + r\*_P₁ + r\*_P₂) + 1/5·1/7** (lec04-s01-09): 4/5 là β. ½ r\*_C là nửa điểm C gửi qua bình luận; vì sao là ½ thì phải tự đếm hai cạnh ra của C trên hình. r\*_P₁ + r\*_P₂ là toàn bộ điểm P gửi về. 1/35 là phần nhảy đều. Thay 19/203 và 31/203 đọc trên hình sẽ ra 9/29 ≈ 0,310, khớp với ô số của Y. Phần này rút ra được. **Vì sao r\*_P lớn (31/203) thì không rút ra được từ trang chiếu (lec04-s01-09)**: không có chỗ nào nói P nhận lại nửa điểm của Y.
- **Các quy tắc trong bảng lec04-s01-11** («cộng trung tâm trỏ vào», «cộng uy tín trang mình trỏ»): rút ra được.

**Cần sửa trước hết:**
- cơ chế nhảy về S (lec04-s01-07);
- vì sao một điểm không đủ (lec04-s01-10);
- M̄, u, n (lec04-s01-02);
- kết luận của phép tính bộ nhớ (lec04-s01-06);
- cơ chế điểm quay vòng (lec04-s01-09);
- nhãn «uy tín nhất» (lec04-s01-11).

---

## Kiểm trình tự (NT-DSFA-14)

Mạch 1 chỉ phụ trách *bài toán → ví dụ → ứng dụng* cho cả ba bài toán; tính chất, ý tưởng, mã giả… thuộc các mạch 2–6. Các chỗ lệch:

| Trang | Chỗ lệch | Đề xuất |
|---|---|---|
| lec04-s01-06 | Phép tính chi phí 8·10¹⁸ byte (tính chất / động cơ cho cải tiến ghép véc-tơ) đứng trước ví dụ. Con số này cũng lặp nguyên ở lec04-s03-01. | Giữ một dòng nêu ràng buộc kèm kết luận: «S khác nhau theo người → không lưu sẵn được». Phép nhân đầy đủ để cho lec04-s03-01. Chỗ trống dành cho hình bài toán (xem góp ý lec04-s01-06). |
| lec04-s01-08 | Bài toán được phát biểu bằng đầu vào của lời giải (tập T) trước khi ví dụ lec04-s01-09 cho thấy vấn đề. Sinh viên gặp «T» mà chưa biết vì sao cần T. | Dòng đầu nêu vấn đề: «Một liên kết rác và một cụm tự dựng đẩy PageRank trang đích lên đầu.» Sau đó mới đến Đầu vào / Đầu ra. |
| lec04-s01-10 | «Mỗi vòng duyệt liên kết hai lần» là chi phí của thuật toán (thuộc phần đánh giá) nhưng nằm trên trang bài toán. Nội dung này đã có ở lec04-s06-10. | Bỏ dòng này, thay bằng định nghĩa vòng tròn của bài toán (xem góp ý lec04-s01-10). |
| lec04-s01-11 | Ví dụ của *bài toán* lại là *chạy tay thuật toán* (lượt uy tín, lượt trung tâm), tức đi trước ý tưởng và mã giả (lec04-s06-04). Nó trùng với vòng 1 ở lec04-s06-05. | Đổi thành ví dụ về *đầu ra mong muốn* và sự thất bại của một điểm (xem góp ý lec04-s01-11). Bảng vòng 1 chỉ còn ở lec04-s06-05; câu «Lặp như vòng 1» ở lec04-s06-01 cần sửa theo. |
| lec04-s01-12 | Ứng dụng được gom cuối mạch, cách bài toán thứ nhất sáu trang. Đây là lệch nhẹ: mỗi bài toán vẫn chỉ nêu một lần, đúng quy tắc. Lệch thật nằm ở nội dung: trang **không nêu vai trò của thuật toán trong hệ thống** (đầu vào gì, đầu ra dùng làm gì). Dòng Google mô tả nhãn liên kết, không phải TrustRank, nên sinh viên dễ tưởng Google dùng TrustRank. | Giữ một trang gom, nhưng làm lại thành ba chuỗi xử lý nhỏ (xem góp ý lec04-s01-12). |
| cuối mạch | Không có câu hỏi hay bài tập cuối mạch. | Thêm một câu hỏi kiểm tra ngay trên lec04-s01-12, không thêm trang (xem góp ý lec04-s01-12). |
| lec04-s01-05 | Không lệch trình tự, nhưng lặp hàng «bài toán» của bản đồ lec04-s01-04 và chỉ có chữ. | Biến trang thành hình mở đầu (xem góp ý lec04-s01-05). |

---

## Góp ý từng trang

**lec04-s01-02 — Tiên quyết.** Đây là chỗ nên «cài» ý chính của cả bài.
- Viết F theo dạng ba số hạng như lec04-s02-01, để d_j và δ(r) có chỗ đứng: «βΣ r_j/d_j (theo liên kết) + βδ(r)/n (bù nút cụt) + (1−β)/n (dịch chuyển đều)». Ghi rõ n là số trang.
- Thêm một hình nhỏ: đồ thị bốn trang A, B, C, D của Bài 03, có ô «nhảy 1−β» với bốn mũi tên chấm, mỗi mũi tên ghi 1/20, tới cả bốn trang.
- ⟨bấm 1⟩: khung cam quanh số hạng dịch chuyển, chú thích «Bài 04 chỉ đổi chỗ này: về S (chủ đề), về T (rác); HITS bỏ hẳn và tách r thành h, a». Như vậy lời tựa ở lec04-s01-01 có chỗ bám trên công thức.

**lec04-s01-04 — Bản đồ.** Bản đồ tốt. Nhãn «đổi nơi dịch chuyển» đang nằm giữa cột 1 và cột 2 nên không rõ áp cho cột nào. Nên dùng một ngoặc phủ cả hai mũi tên của cột 1 và cột 2.

**lec04-s01-05 — Vấn đề trung tâm.** Giữ câu hỏi, thay ba dòng chữ bằng ba ô hình cùng đồ thị bốn trang:
1. mũi tên nhảy chỉ tới B, D (viền đôi), nhãn «sở thích»;
2. gắn cụm Y, P₁, P₂ qua C, nhãn «cụm thổi điểm»;
3. mỗi đỉnh có hai ô nhỏ h | a, nhãn «hai vai trò».

Mỗi ô là xem trước của ví dụ tương ứng, nên sinh viên nhận ra đồ thị khi gặp lại.

**lec04-s01-06 — Bài toán theo chủ đề.** Trang chưa có hình. Đề xuất hình:
- Ô truy vấn «jaguar» nối tới năm trang ứng viên: ba trang xe (viền đôi, nhãn S) và hai trang động vật.
- Hai danh sách xếp hạng cạnh nhau: «PageRank chung» (một trang động vật đứng đầu) và «theo chủ đề xe» (ba trang xe đứng đầu).
- Dưới cùng một dòng: «mỗi người một S → mỗi người một véc-tơ 8 GB → 10⁹ người: 8·10¹⁸ byte, không lưu nổi (giải ở mạch 3)».

**lec04-s01-07 — Ví dụ B, D.**
- Thêm câu «giả sử B, D là trang về xe» để nối với jaguar.
- Thêm lên đồ thị ô «nhảy 1−β» với hai mũi tên chấm tới B, D, mỗi mũi tên ghi 1/10 (khớp lec04-s02-03), tương phản với bốn mũi tên ở lec04-s01-02.
- Thứ tự bấm:
  - ⟨bấm 1⟩ cột PageRank chung;
  - ⟨bấm 2⟩ mũi tên nhảy về S;
  - ⟨bấm 3⟩ cột theo chủ đề, kèm mũi tên chênh lệch A −0,064, B, D +0,055, C −0,045.
- Đổi nhãn «B trỏ tới A» thành chú thích chung «trang ngoài S vẫn có điểm nhờ S trỏ tới: B→A, D→C», và tô đậm hai cạnh đó trên đồ thị.

**lec04-s01-08 — Bài toán liên kết rác.**
- Đổi thứ tự chữ như ở bảng trình tự.
- Sửa câu «điểm cụm không nâng được» thành «điểm mà cụm không nâng được».
- Thêm khóa đọc «viền đôi = trang đã kiểm». Viền đôi trùng ký hiệu tập S ở lec04-s01-07, nên đây là gợi ý ngầm cho mũi tên «dùng lại».

**lec04-s01-09 — Một bình luận trên C.** Đây là trang mạnh nhất của mạch, nhưng có hai vấn đề:
- *Lộ đáp án.* Ảnh trạng thái cuối có ô số và thanh dài 0,310 cạnh Y, nằm cạnh câu hỏi. Trong `mach.md`, hình có bốn lớp mà chữ chỉ có hai lượt bấm, nên cần kiểm lại xem các ô số có hiện ngay từ đầu không. Đề xuất:
  - ⟨bấm 0⟩ chỉ đồ thị và câu hỏi;
  - ⟨bấm 1⟩ hiện các ô số và lời giải bổ sung: «Y ≈ 3× A; P₁, P₂ (0,153) cũng vượt mọi trang tốt; ba trang của cụm giữ 125/203 ≈ 0,62 tổng điểm»;
  - ⟨bấm 2⟩ hiện phương trình hàng Y.
- *Rối hình.* Có bảy nhãn «1/35» trên bảy mũi tên chấm. Nên thay bằng một khóa đọc «mỗi mũi tên chấm: (1−β)/n = 1/35».
  - Giữ bố cục A, B, C, D như lec04-s01-07 (hiện đang đảo vị trí), và ghi «cùng đồ thị bốn trang, thêm một bình luận C→Y: A từ 0,321 xuống 0,103». Đây là tương phản đắt nhất của bài.
  - Tô cùng màu cho mỗi ngoặc của phương trình và cạnh tương ứng trên hình: ½ r\*_C với cạnh C→Y, ghi chú «C có hai cạnh ra: A, Y»; r\*_P₁ + r\*_P₂ với hai cạnh P→Y; 1/35 với mũi tên chấm vào Y.
  - Thêm nhãn «P nhận ½ điểm Y rồi trả lại toàn bộ» để sinh viên tự kể được vì sao điểm quay vòng.

**lec04-s01-10 — Hai vai trò.**
- Bỏ dòng chi phí.
- Thêm định nghĩa vòng tròn: «Trung tâm tốt: trỏ tới nhiều uy tín tốt. Uy tín tốt: được nhiều trung tâm tốt trỏ tới.»
- Ghi rõ «đầu vào theo truy vấn → tính khi hỏi, khác PageRank tính một lần cho cả Web».

**lec04-s01-11 — Ví dụ năm trang.**
- Ghi rõ «đồ thị bốn trang, đổi C→A thành C→E (E không liên kết ra)» và «A đóng vai danh mục; B, C, D đóng vai học phần».
- Đổi nội dung thành ví dụ *đầu ra*, gồm ba nhóm cột cho năm trang:
  - PageRank chung, β = 4/5, nút cụt chia đều. Mình đã giải hệ phương trình: A = 75/473 ≈ 0,159; B = C = D = 95/473 ≈ 0,201; E = 113/473 ≈ 0,239.
  - h\* = (1; 0,358; 0; 0,717; 0) và a\* = (0,209; 1; 1; 0,791; 0), lấy từ lec04-s06-02.
- Chú thích: «Một điểm xếp E (trang cụt) cao nhất và A thấp nhất. Hai điểm cho thấy A trung tâm nhất, B, C uy tín nhất, E bằng 0 ở cả hai.» Đây chính là câu trả lời còn thiếu cho «vì sao một điểm không đủ».
- Sửa nhãn «uy tín nhất» đang chỉ D: sau vòng 1 thì B, C, D bằng nhau, còn ở giới hạn là B, C.
- Không dùng vòng vàng đôi cho «uy tín cao», vì viền đôi đã mang nghĩa «tập S/T» ở lec04-s01-07 và lec04-s01-08.
- Bảng vòng 1 chuyển hẳn sang lec04-s06-05.

**lec04-s01-12 — Ứng dụng.** Thay bảng ba cột bằng ba chuỗi xử lý ngang. Mỗi chuỗi gồm đầu vào → bước thuật toán → đầu ra dùng làm gì:
1. **Pixie:** ảnh người dùng vừa lưu (= S) → người lướt trên đồ thị ảnh–bảng, «quay về ảnh gốc» (= dịch chuyển về S) → ảnh điểm cao thành ứng viên gợi ý.
2. **Google:** liên kết trong bình luận gắn nhãn «người dùng đăng» → không truyền điểm qua cạnh đó (cắt đúng cạnh C→Y của lec04-s01-09). Ghi chú: «biện pháp cho cùng bài toán; Google không công bố dùng TrustRank».
3. **Twitter WTF:** người dùng → vòng tin cậy, tính bằng PageRank dịch chuyển về chính người đó → đồ thị hai phía trung tâm/uy tín (biến thể HITS) → uy tín cao thành tài khoản gợi ý. Chuỗi này nối được bài toán 1 với bài toán 3.

Cuối trang thêm câu hỏi kiểm tra: «Hệ thống nào cần hai điểm cho mỗi nút? Chữ "quay về" trong Pixie ứng với số hạng nào của F?»

---

## Ngân sách trang (NT-DSFA-16)

- Mình đếm phần giảng (mạch 1–7) được 12 + 11 + 9 + 12 + 8 + 12 + 7 = **71 trang**. Mình giả định mạch 8 «Bài tập trên lớp» không tính vào trần.
- Mọi đề xuất trên đều sửa trong trang, **không thêm trang nào**.
- Nếu cần thêm chỗ, có thể gộp lec04-s01-05 vào bản đồ lec04-s01-04, vì ba ô bài toán đã có trên bản đồ. Khi đó lec04-s07-03 vẫn giữ vai «khép vòng» cho câu hỏi trung tâm.

## Thứ tự ưu tiên sửa

1. lec04-s01-11 và lec04-s01-10: cho thấy vì sao một điểm không đủ, và sửa nhãn «uy tín nhất».
2. lec04-s01-07 và lec04-s01-02: vẽ cơ chế nhảy về S, đánh dấu số hạng (2) là «chỗ sẽ đổi».
3. lec04-s01-09: không lộ đáp án, nối màu giữa phương trình và hình, thêm tương phản 0,321 → 0,103.
4. lec04-s01-12: nêu vai trò của thuật toán trong từng hệ thống; dòng Google không được ngầm hiểu là TrustRank.
5. lec04-s01-06 và lec04-s01-08: thêm hình bài toán, đặt vấn đề trước đầu vào.

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,0 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 7,0 |
