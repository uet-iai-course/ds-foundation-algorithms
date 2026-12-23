# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Ghép các véc-tơ chủ đề tính trước", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `8bf00e8` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,0; Trực quan hóa 5,5; Liên kết ví dụ–toán 6,0; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Ghép các véc-tơ chủ đề tính trước", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Phần chung của storyboard (câu hỏi trung tâm, bảng mạch, danh sách trang) ở `storyboard-chung.md`. Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Rà soát storyboard mạch 3 — "Ghép các véc-tơ chủ đề tính trước" (Bài 04)

Phạm vi: chín trang `lec04-s03-00` đến `lec04-s03-08`. Tôi đối chiếu với `storyboard-chung.md` (bảng mạch, quy ước đếm) và `ghi-chu.md` §3.

---

## Kể lại như sinh viên

*Tôi đóng vai sinh viên. Phần này chỉ dựa vào mục "Mặt trang" và hình dự kiến.*

### 1. Ý đồ của phần này

"Mạch trước dạy em tính PageRank theo chủ đề cho một phân phối dịch chuyển $v$. Ở mạch này, lưu sẵn mỗi người dùng một véc-tơ thì tốn $8\cdot10^{18}$ byte. Vì vậy người ta tính trước 16 véc-tơ, mỗi chủ đề một véc-tơ, tổng cộng $1{,}28\cdot10^{11}$ byte. Khi có truy vấn, chỉ cần cộng các véc-tơ đó theo trọng số rồi xếp hạng. Mạch đi theo thứ tự: ý tưởng, một mệnh đề nói phép cộng ấy đúng, một phản ví dụ khi đổi cách bù nút cụt, thuật toán, ví dụ chạy tay, chi phí, bài tập."

Những chỗ không rút ra được từ trang chiếu:

- **`s03-01`, vì sao phải tính trước.** Trang chỉ nêu lý do bộ nhớ. Em không hiểu sao không chạy luôn thuật toán của mạch 2 mỗi khi có truy vấn. Con số $1{,}3\cdot10^{12}$ phép toán mỗi truy vấn chỉ có trong bảng mạch, không có trên mặt trang. Như vậy giới hạn của thuật toán chính, tức là điểm xuất phát của một cải tiến, vắng mặt.
- **`s03-01` và `s03-05`, trọng số là của ai.** `s03-01` nói "người dùng chỉ giữ trọng số". `s03-05` lại gọi $w$ là trọng số của truy vấn. Trang không cho biết $w$ lấy từ đâu.
- **`s03-01` sang `s03-02`, vì sao cần mệnh đề.** Không trang nào đặt câu hỏi "tổng có trọng số có còn là PageRank theo chủ đề của một phân phối nào không". Mệnh đề hiện ra như một kết quả lạc chỗ.
- **Bài toán của mạch.** Đầu vào $R[1..k]$, $w$, $C$ và đầu ra "$C$ theo $g$ giảm dần" chỉ xuất hiện ở `s03-05`, trang thứ năm.

### 2. Các phương pháp xuất hiện

**(a) Phương án gốc: lưu mỗi người dùng một véc-tơ (hình `s03-01`).**
- Ý tưởng: mỗi người dùng một véc-tơ điểm lưu sẵn.
- Vì sao bị loại: $8\cdot10^{18}$ byte.
- Phương án "tính khi người dùng đang chờ" (thuật toán của mạch 2) **không rút ra được từ trang chiếu** (`s03-01`).

**(b) TRẢ-LỜI-TRUY-VẤN, kèm pha tính trước (`s03-05`).**
- Ý tưởng trong một câu: điểm của truy vấn là trung bình có trọng số của các véc-tơ chủ đề tính sẵn.
- Từng bước:
  1. Từ trước, với mỗi chủ đề, chạy PageRank theo chủ đề một lần và cất kết quả. Mọi chủ đề dùng cùng $\beta$.
  2. Khi có truy vấn, với mỗi trang ứng viên, lấy điểm của trang ấy trong từng véc-tơ chủ đề, nhân với trọng số của chủ đề, cộng lại.
  3. Sắp các trang ứng viên theo tổng giảm dần.
- Vì sao giải được vấn đề: theo `s03-02`, tổng có trọng số bằng đúng PageRank theo chủ đề của phân phối trộn. Em kể lại được kết luận này nhưng **không kể được vì sao nó đúng** (`s03-02`, xem ý 3).
- Khác mạch 2 ở đâu: mạch 2 lặp nhiều vòng trên cả đồ thị cho mỗi $v$. Ở đây phép lặp chạy $k$ lần từ trước, còn truy vấn chỉ nhân và cộng trên các trang ứng viên.
  - **Không rút ra được:** trang ứng viên là trang nào, vì sao chỉ cần $c$ trang chứ không phải cả $n$ trang (`s03-05`).
  - **Không rút ra được:** truy vấn nhanh hơn mạch 2 bao nhiêu lần. `s03-07` không đặt $31\,000$ cạnh $1{,}3\cdot10^{12}$, và không nói chi phí truy vấn không phụ thuộc $n$.

**(c) Biến thể "bù nút cụt theo $v$" (`s03-03`, `s03-04`).**
- Ý tưởng: điểm của nút cụt được chia theo $v$ thay cho chia đều.
- **Không rút ra được** (`s03-03`):
  - "Biến thể C cụt" là đồ thị nào: không có hình, không nói bỏ liên kết nào.
  - $v_{\mathrm A}$, $v_{\mathrm C}$ là gì. Chỉ số ở đây lại là tên trang, trong khi ở `s03-02` chỉ số $q$ là số thứ tự chủ đề.
  - Vì sao có người chọn cách bù này.
  - Em không tự tính được $18/47$, nên chỉ đoán bừa có hay không.
- **Không rút ra được** (`s03-04`): vì sao "phần bù $\beta\delta(r)v$ phụ thuộc cả $r$ lẫn $v$" lại phá mệnh đề, trong khi số hạng $(1-\beta)v$ cũng phụ thuộc $v$ mà không phá. Trang không nối kết luận này với dòng "Trực quan" của `s03-02`.

### 3. Các công thức chính

| Công thức (trang) | Em kể lại được | Không rút ra được |
|---|---|---|
| $16\cdot8n$ (`s03-01`) | 16 chủ đề, mỗi véc-tơ $n$ số 8 byte | Lời giải đã in sẵn trên trang, nên việc "tính" của sinh viên không có sản phẩm |
| $r^*_{\sum_qw_qv_q}=\sum_qw_q\,r^*_{v_q}$ (`s03-02`) | Vế phải là trung bình có trọng số của các véc-tơ tính trước | Nhãn (1) "điểm theo chủ đề của truy vấn" không nói đây là PageRank khi **dịch chuyển theo phân phối trộn**. $w_q$ không có nhãn. $v_q$ (phân phối đều trên tập chủ đề $S_q$) không được nhắc |
| "Trực quan: $\bar M$ chung, $(1-\beta)v$ tuyến tính theo $v$" (`s03-02`) | Có hai thành phần, một không đổi theo chủ đề, một tỷ lệ theo $v$ | Trang không nhắc $F_v(r)=\beta\bar Mr+(1-\beta)v$, và không có chuỗi lập luận "áp $F_v$ lên tổng thì giữ nguyên, mà điểm cố định duy nhất". Em không biến hai ý này thành lý do |
| $\tfrac12\cdot\tfrac{12}{35}+\tfrac12\cdot\tfrac9{35}=\tfrac3{10}=r^*_{v,\mathrm A}$ (`s03-02`) | Phép tính số học | $12/35$ và $9/35$ từ đâu ra: đây là dữ liệu của ví dụ ở `s03-06`, tức tham chiếu tới trang sau. Vế "$=r^*_{v,\mathrm A}$" chỉ được khẳng định, không kiểm |
| $\beta\delta(r)\,v$ (`s03-04`) | Phần bù nhân với $v$ | $\delta(r)$ không được nhắc lại. Không thấy chỗ nào trong lập luận bị hỏng |
| $g_i=\sum_q w_q R[q][i]$ (`s03-05`, `s03-06`) | Đủ: nhân rồi cộng theo hàng | — |
| $kK(5n+\ell)$, $8kn$ (`s03-07`) | $k$ chủ đề nhân $K$ vòng, $k$ véc-tơ $8n$ byte | "Mô hình: như Thuật toán 04.4" chỉ dẫn số hiệu. Em phải tự nhớ $5n+\ell$ là chi phí một vòng của mạch 2 |
| $c(2k-1)$, $O(c\log c)$ (`s03-07`) | $c$ trang, sắp xếp $c$ số | Vì sao là $2k-1$ ($k$ phép nhân, $k-1$ phép cộng): trang không ghi |

**Tóm lại:** sinh viên kể được thuật toán *làm gì*. Sinh viên chưa kể được ba điều: *vì sao cần* (thiếu giới hạn thời gian), *vì sao đúng* (thiếu chứng minh hay hình ảnh), *vì sao phản ví dụ hỏng* (thiếu đồ thị và thiếu cơ chế). Đây là những chỗ cần sửa trước tiên.

---

## Đối chiếu trình tự NT-DSFA-14 (vòng rút gọn của cải tiến)

| Bước | Trang hiện tại | Đánh giá |
|---|---|---|
| Giới hạn của thuật toán chính | `s03-01` | **Lệch.** Mặt trang nêu giới hạn bộ nhớ của cách làm thô ở mạch 1 ($8\cdot10^{18}$), không nêu giới hạn của PAGERANK-THEO-CHỦ-ĐỀ ($1{,}3\cdot10^{12}$ phép toán mỗi truy vấn). Bảng mạch và dòng liên kết 2 → 3 đều ghi giới hạn này, nhưng nó không lên trang |
| Bài toán, ví dụ | không có trang riêng | **Lệch.** Đầu vào/đầu ra của bài toán ghép và dữ kiện của Ví dụ 04.7 chỉ xuất hiện ở `s03-05` và `s03-06`, nhưng số của ví dụ đã được dùng ở `s03-02`. Ghi chú §3 mở đầu bằng cả bài toán lẫn dữ kiện ($S_1=\{\mathrm C\}$, $S_2=\{\mathrm B,\mathrm D\}$, $w=(\tfrac12,\tfrac12)$) |
| Ý tưởng | `s03-01` | Có. Ý tưởng đứng trước tính chất. Với cải tiến thì chấp nhận được, nhưng `s03-01` phải kết bằng câu hỏi mà `s03-02` trả lời |
| Tính chất, có chứng minh | `s03-02`, `s03-03`, `s03-04` | **Lệch.** Mệnh đề 04.8 có chứng minh ba bước trong ghi chú (điểm cố định, $\bar M$ chung, duy nhất), nhưng trên trang không có. Phản ví dụ lại cần đúng chứng minh này để chỉ ra bước nào hỏng |
| Mã giả: hàm con có tên, được gọi lại | `s03-05` | **Lệch nhẹ.** Pha tính trước là một dòng chữ ngoài `<pre>`, không phải thủ tục có tên. Cấu trúc hai pha, vốn là ý chính của cải tiến, không nhìn thấy được trong listing |
| Chạy tay ngay sau mã giả, có fragment | `s03-06` | Đúng vị trí. Hai thiếu sót: chỉ hàng A có dòng tính, và không có bước kiểm $g$ bằng $F_v$ để khép vòng với Mệnh đề |
| Cài đặt | — | Vòng rút gọn được miễn. Tuy vậy có một lưu ý ảnh hưởng tới tính đúng: NetworkX mặc định chia điểm nút cụt theo `personalization` (Nhận xét 04.11). Đây chính là tình huống phản ví dụ gặp ngoài đời |
| Đánh giá: thời gian, bộ nhớ, các trường hợp | `s03-07` | **Thiếu bốn ý:** (i) kết luận "không phụ thuộc $n$" (Mệnh đề 04.10(b)); (ii) so sánh với mạch 2 (hoàn vốn, mức tăng tốc); (iii) bộ nhớ của một truy vấn và các trường hợp (*ghép* luôn đúng $c(2k-1)$; *xếp hạng* $O(c\log c)$ là trường hợp xấu nhất); (iv) giới hạn: chỉ trả lời được các phân phối có dạng $\sum_qw_qv_q$ (đoạn cuối §3.2) |
| Bài tập cuối mạch | `s03-08` | Có. Đề dựa vào kết quả Bài tập 04.1, mà kết quả đó chỉ nằm ở ghi chú diễn giả của `s02-11` |
| Ứng dụng chỉ nêu ở mạch 1 | — | Đúng: mạch không nhắc lại ứng dụng. Nếu nhắc NetworkX như một lưu ý cài đặt (đề xuất ở dưới) thì không tính là nêu lại ứng dụng. Câu chữ cần nói về chỗ dễ sai, không nói "NetworkX dùng PageRank cá nhân hóa" |

---

## Góp ý theo trang

### `lec04-s03-00`
- Câu dẫn dùng "véc-tơ **tính sẵn**", còn tiêu đề và cả mạch dùng "**tính trước**". Chính storyboard đã bỏ hình `tien-tinh-va-truy-van.svg` vì lệch thuật ngữ. Sửa thành "…của các véc-tơ tính trước".

### `lec04-s03-01`: đặt đủ hai giới hạn và câu hỏi của mạch
- Viết lại mặt trang:
  - "Tính lại cho mỗi truy vấn: $1{,}3\cdot10^{12}$ phép toán trong khi người dùng chờ."
  - "Mỗi chủ đề một véc-tơ tính trước; mỗi truy vấn chỉ mang $k$ trọng số $w$, lấy từ sở thích hay các trang người dùng vừa xem."
- Đưa hai con số bộ nhớ vào nhãn hình (xem hình H1) để giữ số đếm, ước khoảng 30, cần đo lại.
- Câu hỏi "tổng có trọng số có phải PageRank theo chủ đề không?" đặt ở dòng đầu của `s03-02` (xem dưới).
- Việc của sinh viên: đổi thành "ước tỷ số $8\cdot10^{18}/1{,}28\cdot10^{11}\approx6\cdot10^{7}$". Như vậy sản phẩm không có sẵn trên trang.

### `lec04-s03-02`: thêm lý do đúng, không thêm số đếm
Theo quy ước, công thức hiển thị không được đếm. Có thể tận dụng điều này:

- **Thêm dòng hiển thị là chuỗi chứng minh**, có underbrace:
  $$F_v\Big(\sum_qw_qr^*_{v_q}\Big)=\sum_qw_q\big(\underbrace{\beta\bar M}_{\text{chung mọi chủ đề}}r^*_{v_q}+(1-\beta)v_q\big)=\sum_qw_q\,r^*_{v_q}$$
  Đặt trước nó dòng nhắc $F_v(r)=\beta\bar Mr+(1-\beta)v$, và sau nó một câu: "điểm cố định của $F_v$ là duy nhất, nên hai vế bằng nhau". Nếu gắn nhãn "Ý tưởng chứng minh:" thì trần là 50.
- **Viết lại dòng "Trực quan."** theo hình ảnh người lướt web: "Chia người lướt thành nhóm theo chủ đề, nhóm $q$ chiếm tỷ lệ $w_q$. Mọi nhóm đi theo cùng liên kết, chỉ khác chỗ nhảy về. Gộp các nhóm lại được đúng điểm của phân phối trộn." Hình ảnh này dùng lại được ở `s03-04` để giải thích vì sao bù theo $v$ hỏng.
- **Sửa tham chiếu tới trang sau** trong dòng thế số. Ghi nguồn bằng underbrace trong công thức hiển thị (không đếm):
  $$\tfrac12\cdot\underbrace{\tfrac{12}{35}}_{S_1=\{\mathrm C\}}+\tfrac12\cdot\underbrace{\tfrac9{35}}_{S_2=\{\mathrm B,\mathrm D\}\text{ (mạch 2)}}=\tfrac3{10}$$
  Bỏ vế "$=r^*_{v,\mathrm A}$". Phép kiểm trực tiếp chuyển về `s03-06`.
- Sửa nhãn (1) thành "PageRank khi dịch chuyển theo phân phối trộn".
- Thêm "$v_q$: dịch chuyển đều về $S_q$" vào dòng Mệnh đề.

### `lec04-s03-03`: phản ví dụ phải tính lại được và có lý do tồn tại
- **Mở bằng lý do thực tế** (lưu ý cài đặt, không phải ứng dụng): "Có thư viện, như NetworkX, mặc định chia điểm nút cụt theo $v$ thay cho chia đều." Nếu số đếm không cho phép thì chuyển câu này sang Kết luận của `s03-04`.
- **Thay hai dòng chữ bằng bảng đối chứng hai quy tắc.** Số trong ô bảng không đếm.

  | Bù nút cụt | A, chủ đề {A} | A, chủ đề {C} | Trung bình | Tính trực tiếp |
  |---|---|---|---|---|
  | chia đều | 5/9 | 1/9 | 1/3 | 1/3 |
  | theo $v$ | 3/5 | 0 | 3/10 | **?** |

  Hàng "chia đều" lấy từ Ví dụ 04.6 của ghi chú. Nó cho sinh viên thấy trường hợp ghép đúng ngay trên cùng đồ thị, nên ô "?" thành một câu hỏi thật.
- Gọi tên chủ đề {A}, {C} thay cho $v_{\mathrm A}$, $v_{\mathrm C}$, để tránh trùng với chỉ số $q$.
- Thêm hình H2 (đồ thị biến thể C cụt). Với hình thì trần còn 30, ước khoảng 30, cần đo. Nếu vượt, bỏ hình và giữ câu "đồ thị bốn trang bỏ liên kết C → A".

### `lec04-s03-04`: nói ra cơ chế, nối với bước hỏng
- Lời giải: "không; tính trực tiếp cho A $18/47\approx0{,}383>3/10$."
- Thay "phụ thuộc cả $r$ lẫn $v$" bằng **Diễn giải:** "Theo chủ đề {C}, mọi điểm dồn về C và kẹt ở C. Khi trộn, phần bù đưa nửa số điểm kẹt ấy sang A, nên A được hơn trung bình."
- Thêm một nửa câu nối về `s03-02`: "ma trận đi bộ đổi theo $v$, nên bước '$\bar M$ chung' hỏng."
- Kết luận giữ nguyên hai điều kiện.
- Số đếm ước khoảng 38–40.

### `lec04-s03-05`: hiện cấu trúc hai pha
- Đưa pha tính trước vào `<pre>` thành thủ tục có tên (không đếm):
  ```
  TÍNH-TRƯỚC(G, β, v₁..vₖ, τ, K)
    với q = 1..k: R[q] ← PAGERANK-THEO-CHỦ-ĐỀ(G, β, v_q, τ, K)
    trả R
  ```
  Ghi chú hiện chỉ để pha này ở mục "Giả thiết" của Thuật toán 04.9. Nên sửa ghi chú cho khớp (P1).
- Định nghĩa trang ứng viên ngay trên trang: "(trang chứa từ của truy vấn)".
- **Xung đột ký hiệu.** Tập ứng viên $C$ trùng tên trang C. Câu "$C$ gồm cả bốn trang" ở `s03-06` rất khó đọc. Đề nghị đổi thành $\mathcal C$ trên deck và trong ghi chú.
- Khi dòng chữ pha tính trước rời khỏi mặt trang, số đếm còn khoảng 15. Khi đó đủ chỗ cho hình H3 (hai pha).

### `lec04-s03-06`: mỗi hàng tự giải thích, kết luận đáng nhớ
- Dòng dữ kiện: thêm "$R[2]$ là kết quả của mạch 2", để sinh viên nhận ra $9/35$ và $59/210$.
- Bảng: thêm hạng trong ngoặc ở mỗi cột, và đặt phép tính ngay trong ô $g$. Bỏ dòng hiển thị riêng của hàng A.

  | Trang | $R[1]$ (hạng) | $R[2]$ (hạng) | $g$ (hạng) |
  |---|---|---|---|
  | A | 12/35 (2) | 9/35 (2) | ½·12/35 + ½·9/35 = 3/10 (1) |
  | B = D | 16/105 (3) | 59/210 (1) | ½·16/105 + ½·59/210 = 13/60 (3) |
  | C | 37/105 (1) | 19/105 (3) | ½·37/105 + ½·19/105 = 4/15 (2) |

- Fragment *xếp hạng*: viết "A không đứng đầu ở chủ đề nào, nhưng đứng đầu khi trộn", thay cho câu "khác thứ tự của cả…". Đây là điều sinh viên nhớ được.
- Thêm phép kiểm khép vòng với Mệnh đề: "hàng A của $F_v$ với $v=(0,\tfrac14,\tfrac12,\tfrac14)$: $\tfrac45(\tfrac12\cdot\tfrac{13}{60}+\tfrac4{15})=\tfrac3{10}$."
- Chuyển $c(2k-1)=12$ sang `s03-07` để bù số đếm.

### `lec04-s03-07`: đặt chi phí cạnh mạch 2
- Bỏ dòng "Mô hình: như Thuật toán 04.4". Thay bằng tiêu đề cột "Phép toán (mỗi vòng $5n+\ell$ như mạch 2)".
- Bảng thêm cột "Web": tính trước $2{,}06\cdot10^{13}$ phép toán và $1{,}28\cdot10^{11}$ byte; *ghép* $31\,000$; mạch 2 $1{,}3\cdot10^{12}$ mỗi truy vấn. Số trong ô không đếm, nên dòng số liệu bằng chữ hiện có bỏ được.
- Ghi chú $c(2k-1)$: "$k$ nhân, $k-1$ cộng".
- Ba dòng mới:
  - "Cả hai pha truy vấn không phụ thuộc $n$."
  - "Tính trước bằng 16 lần chạy mạch 2: hoàn vốn sau 16 truy vấn, sau đó mỗi truy vấn nhanh hơn khoảng $4\cdot10^{7}$ lần."
  - "**Giới hạn:** chỉ trả lời được các phân phối trộn từ $k$ chủ đề."
- Nếu dùng lại hình H1, thêm chấm "ghép: $3\cdot10^4$" vào hình.

### `lec04-s03-08`
- Ghi sẵn kết quả của Bài tập 04.1 trên mặt trang: "tập {A}: $(\tfrac37,\tfrac4{21},\tfrac4{21},\tfrac4{21})$". Trang còn dư chỗ (36/60). Nếu không, sinh viên chưa làm 04.1 sẽ không bắt đầu được.

---

## Hình đề xuất

- **H1. `luu-vector-theo-chu-de-slide.svg`** (`s03-01`, dùng lại ở `s03-07`), vẽ lại từ hình đang dùng. Ba cột phương án:
  - "lưu từng người": chồng thanh véc-tơ, nhãn "$8\cdot10^{18}$ byte";
  - "tính khi hỏi": một thanh có đồng hồ, nhãn "$1{,}3\cdot10^{12}$ phép toán";
  - "chủ đề, ghép": 16 thanh cộng hộp $w$, nhãn "$1{,}28\cdot10^{11}$ byte" và "? phép toán". Ô "?" được điền "$3\cdot10^4$" ở `s03-07`.

  Tô cột thứ ba, không chỉ bằng màu. Mọi nhãn ≤ 5 âm tiết. Câu khẳng định của hình: chỉ phương án ghép vừa nhỏ về bộ nhớ vừa nhanh khi truy vấn.
- **H2. `bien-the-c-cut-slide.svg`** (`s03-03`), mới. Đồ thị bốn trang. Cạnh C → A vẽ nét đứt mờ, nhãn "đã bỏ". C viền nét đứt, nhãn "nút cụt". Không ghi điểm, để không lộ lời giải.
- **H3. `tinh-truoc-va-truy-van-slide.svg`** (`s03-05`), vẽ lại hình của ghi chú với thuật ngữ "Tính trước". Hộp trái "Tính trước (một lần)": đồ thị, $k$ lần PageRank theo chủ đề, kho $R[1..k]$. Hộp phải "Mỗi truy vấn": $w$ và tập ứng viên, rồi *ghép*, rồi *xếp hạng*. Nhãn bước in nghiêng trùng tên trong listing.

---

## Ngân sách trang

Không đề xuất thêm trang. Mạch giữ 9 trang, phần giảng của deck giữ 71/72.

Mọi phần bổ sung được bù như sau:
- chứng minh và thế số dùng công thức hiển thị, không đếm;
- số liệu chuyển vào ô bảng hay nhãn hình;
- dòng pha tính trước chuyển vào `<pre>`;
- bỏ dòng "Mô hình" ở `s03-07` và dòng hiển thị riêng của hàng A ở `s03-06`.

Các số đếm nêu ở trên là ước tính; cần đo lại bằng `deck_lint.py` sau khi dựng.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 5,5 |
| Liên kết ví dụ–toán | 6 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 7,5 |
