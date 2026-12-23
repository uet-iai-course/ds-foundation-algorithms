# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Ghép các véc-tơ chủ đề tính trước", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `8954d7a` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach3-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Ghép các véc-tơ chủ đề tính trước", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Rà soát storyboard mạch 3 (vòng 2): "Ghép các véc-tơ chủ đề tính trước", Bài 04

Phạm vi: chín trang, từ `lec04-s03-00` đến `lec04-s03-08`. Tôi đối chiếu với `nhan-xet-truoc.md` (vòng 1), `storyboard-chung.md` (quy ước đếm, bảng mạch) và `ghi-chu.md` §3. Tôi đã tính lại mọi số trên mặt trang và đều khớp ghi chú: $3/10$, $13/60$, $4/15$, các hạng, phép kiểm $F_v$, $2{,}06\cdot10^{13}$, $1{,}3\cdot10^{12}$, $31\,000$ và tỷ số $6\cdot10^7$.

---

## Kể lại như sinh viên

*Tôi đóng vai sinh viên. Phần này chỉ dựa vào mục "Mặt trang" và hình dự kiến.*

### 1. Ý đồ của phần này

"Mạch trước tính được PageRank theo chủ đề cho một phân phối $v$. Hình ba phương án cho em thấy cả hai cách làm thẳng đều không dùng được: lưu cho từng người thì tốn $8\cdot10^{18}$ byte, còn tính khi người dùng hỏi thì mất $1{,}3\cdot10^{12}$ phép toán. Cách thứ ba là tính trước 16 véc-tơ, mỗi chủ đề một véc-tơ, tổng cộng $1{,}28\cdot10^{11}$ byte. Khi có truy vấn, chỉ cần cộng các véc-tơ đó theo trọng số. Mạch đi theo thứ tự: chứng minh phép cộng ấy đúng, chỉ ra một trường hợp nó sai (bù nút cụt theo $v$), viết thuật toán hai pha, chạy tay, tính chi phí, làm bài tập."

Phần ý đồ kể lại được gần đủ. Còn ba chỗ hở:

- **`s03-01`: $w$ lấy từ đâu.** Không rút ra được từ trang chiếu. Trang ghi "truy vấn chỉ mang $k$ trọng số", nhưng không trang nào nói trọng số do đâu mà có (thực đơn chọn chủ đề, các trang người dùng vừa xem, sở thích đã khai).
- **`s03-01` sang `s03-02`: vì sao cần mệnh đề.** Không rút ra được từ trang chiếu. Không trang nào đặt câu hỏi "tổng có trọng số có còn là PageRank theo chủ đề không". Mệnh đề vẫn hiện ra mà không có câu hỏi dẫn tới nó. Vòng 1 đã nêu chỗ này, bản sửa chưa xử lý.
- **`s03-01`: chữ $k$ và số 16.** Dòng chữ nói $k$, hình vẽ 16 thanh. Em đoán được $k=16$, nhưng trang không ghi.

### 2. Các phương pháp xuất hiện

**(a) Hai cách làm thẳng: lưu từng người và tính khi hỏi (`s03-01`).**
- Ý tưởng: hoặc lưu sẵn một véc-tơ cho mỗi người, hoặc chạy lại thuật toán của mạch 2 mỗi lần có truy vấn.
- Vì sao bị loại: cách đầu quá nhiều byte, cách sau quá nhiều phép toán. Hai nhãn trên hình đủ để em kể lại. **Đã sửa so với vòng 1.**

**(b) Ghép các véc-tơ chủ đề: pha tính trước và TRẢ-LỜI-TRUY-VẤN (`s03-02`, `s03-05`, `s03-06`).**
- Ý tưởng trong một câu: mỗi chủ đề tính trước một véc-tơ; khi có truy vấn, cộng các véc-tơ theo trọng số của truy vấn.
- Từng bước:
  1. Pha tính trước chạy một lần: với mỗi chủ đề, chạy PageRank theo chủ đề với cùng $\beta$ rồi cất vào kho $R$.
  2. Khi có truy vấn, với mỗi trang ứng viên (trang chứa từ của truy vấn), lấy điểm của trang trong từng véc-tơ, nhân với trọng số rồi cộng lại.
  3. Xếp các trang ứng viên theo tổng, từ cao xuống thấp.
- Vì sao giải được vấn đề: theo mệnh đề, tổng có trọng số đúng bằng PageRank khi dịch chuyển theo phân phối trộn. Lý do là áp $F_v$ lên tổng thì được lại chính tổng, mà $F_v$ chỉ có một điểm cố định. Hình ảnh đi kèm: các nhóm người lướt đi theo cùng liên kết, chỉ khác nơi nhảy về.
  - Không rút ra được từ trang chiếu (`s03-02`): bước đầu của chuỗi dùng $F_v(r)=\beta\bar Mr+(1-\beta)v$, nhưng trang không nhắc lại dạng này. Trang cũng không đánh dấu chỗ nào là "$\bar M$ chung". Thế nhưng việc của sinh viên là chỉ ra chỗ đó, và `s03-04` lại gọi đúng tên "bước «$\bar M$ chung»".
  - Không rút ra được từ trang chiếu (`s03-02`): dòng Trực quan không nói nhóm $q$ chiếm tỷ lệ $w_q$, cũng không nói gộp các nhóm lại thì được điểm của phân phối trộn. Hình ảnh "nhóm người lướt" vì thế chưa nối với công thức.
  - Không rút ra được từ trang chiếu (`s03-02`, `s03-05`): $v_q$, hay `v[q]`, là phân phối đều trên tập chủ đề $S_q$.
- Khác mạch 2 ở đâu: mạch 2 lặp trên cả đồ thị cho mỗi $v$. Ở đây phép lặp chạy $k$ lần từ trước, còn mỗi truy vấn chỉ nhân và cộng trên $c$ trang ứng viên, không phụ thuộc $n$ (`s03-07`). **Đã sửa so với vòng 1.**
- Chạy tay (`s03-06`): em làm lại được bảng ghép và thứ hạng. Câu "A không đứng đầu ở chủ đề nào, nhưng đứng đầu khi trộn" dễ nhớ.
  - Không rút ra được từ trang chiếu (`s03-06`): vì sao dòng kiểm có dạng $\tfrac12\cdot\tfrac{13}{60}+\tfrac4{15}$. Hệ số này đến từ chỗ A nhận một nửa điểm của B và toàn bộ điểm của C, và $v_{\mathrm A}=0$. Trang không có hình đồ thị cũng không có nhãn nào nói điều đó.
  - Không rút ra được từ trang chiếu (`s03-06`): $v=(0,\tfrac14,\tfrac12,\tfrac14)$ từ đâu ra, tức $\tfrac12v_{S_1}+\tfrac12v_{S_2}$.

**(c) Biến thể "bù nút cụt theo $v$" (`s03-03`, `s03-04`).**
- Ý tưởng: điểm của nút cụt được chia theo $v$ thay cho chia đều.
- Làm gì: em đọc được bảng. Với cách chia đều, trung bình bằng tính trực tiếp. Với cách theo $v$, trung bình là $3/10$, còn tính trực tiếp thì chưa biết. Em đoán được đáp án vì ô $\{\mathrm C\}$ bằng 0, tức mọi điểm kẹt ở C.
- Không rút ra được từ trang chiếu (`s03-03`): C là nút cụt. Trang chỉ ghi "bỏ cạnh C → A". Em phải tự nhớ rằng đó là liên kết ra duy nhất của C.
- Không rút ra được từ trang chiếu (`s03-03`): vì sao có người dùng cách bù này. Lý do thực tế (thư viện đặt mặc định như vậy) chỉ có ở ghi chú diễn giả.
- Không rút ra được từ trang chiếu (`s03-04`): giá trị đúng của ô "?". Trang chỉ ghi "Lời giải: (b)", còn $18/47\approx0{,}383>3/10$ không lên trang. Ô dấu hỏi không bao giờ được điền trên mặt trang.
- Không rút ra được từ trang chiếu (`s03-04`): số hạng dịch chuyển $(1-\beta)v$ cũng phụ thuộc $v$ mà không phá phép ghép, vậy vì sao phần bù theo $v$ lại phá. Câu hỏi này vòng 1 đã nêu và vẫn chưa có lời đáp. Câu "trộn thì nửa sang A" cho thấy hiện tượng, nhưng chưa nói ra cơ chế.
- Không rút ra được từ trang chiếu (`s03-03` và `s03-04`): `s03-03` gọi hai cách bù là "chia đều" và "theo $v$", còn kết luận ở `s03-04` lại ghi "bù theo $u$". Em phải tự hiểu "theo $u$" chính là "chia đều".

### 3. Các công thức chính

| Công thức (trang) | Em kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| Tỷ số $8\cdot10^{18}/1{,}28\cdot10^{11}$ (hình `s03-01`) | Hai nhãn byte trên hình; em tự chia được | — |
| $r^*_{\sum w_qv_q}=\sum w_q r^*_{v_q}$ (`s03-02`) | (1) PageRank khi dịch chuyển theo phân phối trộn; (2) véc-tơ của chủ đề $q$; $w_q$ không âm, tổng bằng 1 | $v_q$ là phân phối đều trên $S_q$ |
| Chuỗi $F_v(\sum w_qr^*_{v_q})=\dots$ (`s03-02`) | Áp $F_v$ lên tổng thì được lại tổng; điểm cố định chỉ có một | Dạng $F_v(r)=\beta\bar Mr+(1-\beta)v$; chỗ dùng "$\bar M$ chung" |
| Dòng thế số $\tfrac12\cdot\tfrac{12}{35}+\tfrac12\cdot\tfrac9{35}$ (`s03-02`) | Các underbrace $S_1$, $S_2$ cho biết số lấy từ véc-tơ nào. **Đã sửa** | — |
| Bảng hai quy tắc bù (`s03-03`) | Mỗi ô là điểm của A theo từng chủ đề, trung bình, tính trực tiếp | Giá trị của "?" (không có ở `s03-04`) |
| $g_i=w_1R[1][i]+\dots+w_kR[k][i]$ (`s03-05`) | Đủ | — |
| Kiểm $\tfrac45(\tfrac12\cdot\tfrac{13}{60}+\tfrac4{15})$ (`s03-06`) | Kết quả bằng $g_{\mathrm A}$ | Hệ số $\tfrac12$ và $1$ là gì; $v_{\mathrm A}=0$; $v$ được ghép thế nào |
| $kK(5n+\ell)$ và $K(5n+\ell)$ (`s03-07`) | Hàng "tính lại" cho thấy tính trước bằng $k$ lần tính lại | $5n+\ell$ là chi phí một vòng của mạch 2. Trang không nhắc, em phải tự nhớ |
| $8kn$ (`s03-07`) | $k$ véc-tơ, mỗi véc-tơ $n$ số 8 byte | — |
| $c(2k-1)$ (`s03-07`) | $c$ trang, mỗi trang $2k-1$ phép toán | Vì sao là $2k-1$ ($k$ phép nhân, $k-1$ phép cộng). Đáp số $31\,000$ in sẵn, nên việc "tính" của sinh viên không còn sản phẩm |
| $O(c\log c)$ (`s03-07`) | Sắp xếp $c$ số | Ô "Web" để "—", và không ghi đây là trường hợp xấu nhất |

**Tóm lại:** so với vòng 1, sinh viên đã kể được *vì sao cần* (đủ hai giới hạn) và *vì sao đúng* (đã có chuỗi chứng minh). Còn hở ba chỗ:
- tên "$\bar M$ chung" chưa được đánh dấu ở `s03-02`, nên `s03-04` tham chiếu vào một bước mà sinh viên không tìm thấy;
- cơ chế phân biệt phần dịch chuyển với phần bù theo $v$ chưa có (`s03-04`);
- ô "?" không bao giờ được điền trên mặt trang, cả ở `s03-04` lẫn ở hình ba phương án (`s03-07`).

---

## Đối chiếu với nhận xét vòng 1

| Trang | Đề xuất vòng 1 | Trạng thái | Đánh giá |
|---|---|---|---|
| `s03-00` | "tính sẵn" thành "tính trước" | Đã làm | Tốt |
| `s03-01` | Đủ hai giới hạn (byte và phép toán) | Đã làm | Tốt. Hình ba cột đặt $1{,}3\cdot10^{12}$ ngay cạnh $8\cdot10^{18}$, rõ hơn hai dòng chữ |
| `s03-01` | Việc của sinh viên: ước tỷ số | Đã làm | Tốt. Đáp số không in sẵn trên trang |
| `s03-01` | $w$ lấy từ đâu | Chưa làm | Vẫn hở (xem đề xuất P5) |
| `s03-01`, `s03-02` | Câu hỏi "tổng có phải PageRank theo chủ đề?" | Chưa làm | Mệnh đề vẫn hiện ra mà không có câu hỏi dẫn tới |
| `s03-02` | Chuỗi chứng minh bằng công thức hiển thị | Đã làm | Tốt, nhưng thiếu dòng nhắc $F_v(r)=\beta\bar Mr+(1-\beta)v$ và thiếu underbrace "chung" dưới $\beta\bar M$. Đây là thứ `s03-04` cần |
| `s03-02` | Câu về tính duy nhất | Làm một phần | Câu "Vế phải là điểm cố định duy nhất" gộp hai ý "là một điểm cố định" và "duy nhất nên bằng vế trái". Đọc được, nhưng lỏng |
| `s03-02` | Trực quan bằng nhóm người lướt | Làm một phần | Còn thiếu "nhóm $q$ chiếm tỷ lệ $w_q$" và "gộp lại được phân phối trộn" |
| `s03-02` | Underbrace nguồn, bỏ "$=r^*_{v,\mathrm A}$", nhãn (1) | Đã làm | Tốt |
| `s03-02` | Định nghĩa $v_q$ | Chưa làm | Vẫn hở |
| `s03-03` | Bảng đối chứng hai quy tắc; tên $\{\mathrm A\}$, $\{\mathrm C\}$ | Đã làm | Tốt nhất mạch. Hàng "chia đều" biến ô "?" thành một câu hỏi thật. Ba phương án là một bổ sung tốt |
| `s03-03` | Lý do thực tế (thư viện) | Chưa làm (để ở ghi chú diễn giả) | Sinh viên không biết vì sao cách bù này đáng xét |
| `s03-03` | Hình đồ thị C cụt | Không làm, có nêu lý do mật độ | Chấp nhận được, nhưng phải thay bằng chữ "C thành nút cụt". Hiện chưa có |
| `s03-04` | Lời giải có giá trị $18/47$ | Không làm (để ở ghi chú diễn giả) | Ô "?" không được điền trên mặt trang. Nên đưa lại, dùng công thức hiển thị nên không tốn số đếm |
| `s03-04` | Nói ra cơ chế, nối về bước "$\bar M$ chung" | Làm một phần | Có hiện tượng ("nửa sang A") và có tên bước, nhưng bước đó không được đánh dấu ở `s03-02` |
| `s03-05` | Pha tính trước nằm trong `<pre>` | Đã làm (vòng không tên, theo T4) | Đạt yêu cầu "gọi lại" PAGERANK-THEO-CHỦ-ĐỀ |
| `s03-05` | Định nghĩa trang ứng viên; hình hai pha | Đã làm | Tốt. Nhãn phụ "chứa từ truy vấn" không tốn số đếm |
| `s03-05` | Đổi ký hiệu $C$ | Giữ $C$ (T6, tác giả quyết) | Không bàn lại. `s03-06` đã né được bằng câu "mọi trang là ứng viên" |
| `s03-06` | Hạng trong ngoặc, phép tính trong ô $g$, câu về A, phép kiểm $F_v$ | Đã làm | Tốt. Phép kiểm còn thiếu nhãn cho hệ số |
| `s03-07` | Bỏ dòng "Mô hình", thêm cột Web và hàng tính lại, "không phụ thuộc $n$", giới hạn | Đã làm | Tốt |
| `s03-07` | Ghi "$k$ nhân, $k-1$ cộng" | Chưa làm | Vẫn hở |
| `s03-07` | Hoàn vốn, mức tăng tốc | Để ở ghi chú diễn giả | Chấp nhận được nếu việc của sinh viên là tự tính tỷ số (xem P8) |
| `s03-08` | Ghi kết quả Bài tập 04.1 trên mặt trang | Đã làm | Tốt |

Tóm lại, khoảng hai phần ba đề xuất đã được làm. Những phần đã làm đều làm tốt: hình ba phương án, bảng đối chứng, chuỗi chứng minh, bảng chạy tay. Phần còn thiếu dồn vào một mắt xích: `s03-02` đến `s03-04`, tức vì sao bù theo $v$ làm hỏng bước nào.

---

## Đối chiếu trình tự NT-DSFA-14 (vòng rút gọn của cải tiến)

| Bước | Trang | Đánh giá |
|---|---|---|
| Giới hạn của thuật toán chính | `s03-01` | **Đúng.** Có đủ hai giới hạn trên hình |
| Bài toán của cải tiến (đầu vào, đầu ra) | `s03-05` | **Lệch nhẹ.** Bài toán chỉ được phát biểu ở trang thứ năm. Với vòng rút gọn thì chấp nhận được, vì bài toán vẫn là bài của mạch 2 cộng thêm ràng buộc thời gian, và hình `s03-01` đã nêu ràng buộc ấy |
| Ý tưởng | `s03-01` | Đúng. Tiêu đề dạng câu |
| Tính chất, có chứng minh | `s03-02` đến `s03-04` | **Lệch thứ tự so với vòng đầy đủ** (tính chất đứng sau ý tưởng). Với cải tiến thì hợp lý, vì tính chất là lý do ý tưởng đúng. Điều kiện là `s03-01` phải để lại câu hỏi mà `s03-02` trả lời; hiện chưa có (P1). Chứng minh có, nhưng thiếu đánh dấu bước mà phản ví dụ phá (P2) |
| Mã giả, hàm con có tên, gọi lại | `s03-05` | Đúng. TRẢ-LỜI-TRUY-VẤN có tên; vòng tính trước gọi lại PAGERANK-THEO-CHỦ-ĐỀ |
| Chạy tay ngay sau mã giả, hiện dần | `s03-06` | Đúng vị trí, số liệu hiện theo hàng. Không có hình hiện dần; với một bảng ghép thì chấp nhận được |
| Cài đặt | — | Vòng rút gọn được miễn. Lưu ý về cách bù nút cụt mặc định của thư viện là lưu ý cài đặt ảnh hưởng tới tính đúng, nhưng chỉ nằm ở ghi chú diễn giả (P4) |
| Đánh giá: thời gian, bộ nhớ, các trường hợp | `s03-07` | **Thiếu một ý:** không phân biệt trường hợp. *Ghép* luôn đúng $c(2k-1)$ trong mọi trường hợp; *xếp hạng* $O(c\log c)$ là trường hợp xấu nhất. Bất biến không áp dụng cho phép ghép không lặp, nên không bắt buộc |
| Bài tập cuối mạch | `s03-08` | Đúng |
| Ứng dụng chỉ nêu ở mạch 1 | — | Đúng: mạch không nhắc lại ứng dụng |

---

## Góp ý theo trang (theo thứ tự ưu tiên)

### P1. `lec04-s03-02`: đặt câu hỏi qua tiêu đề, không tốn số đếm
- Đổi tiêu đề thành câu trả lời cho câu hỏi còn treo từ `s03-01`: **"Ghép theo trọng số cho đúng PageRank của phân phối trộn"** (13 âm tiết). Tiêu đề không tính vào số đếm.
- "Tuyến tính theo $v$" chuyển thành tên của tính chất ở ghi chú diễn giả.

### P2. `lec04-s03-02`: đánh dấu bước "$\bar M$ chung" và thay dòng Trực quan bằng hình
- Thêm dòng hiển thị nhắc lại, đặt trước chuỗi (không đếm):
  $$F_v(r)=\underbrace{\beta\bar M r}_{\text{chung mọi chủ đề}}+\underbrace{(1-\beta)v}_{\text{tách theo }w}$$
  Nhờ đó, bước đầu của chuỗi có căn cứ. Việc của sinh viên ("chỉ chỗ dùng $\bar M$ chung") và câu "Bước «$\bar M$ chung» hỏng" ở `s03-04` cũng có chỗ để chỉ vào. Cần kiểm NT31: nhãn này thuộc dòng nhắc lại, không thuộc công thức trung tâm.
- Câu "Vế phải là điểm cố định duy nhất của $F_v$:" sửa thành "Vế phải là một điểm cố định của $F_v$; điểm cố định là duy nhất:". Số đếm tăng khoảng 3.
- Thay dòng "**Trực quan.** …" (khoảng 14 đơn vị) bằng hình H1 bên dưới. NT31 cho phép một biểu diễn trực quan thay cho dòng Trực quan. Số đếm ước $39-14+3\approx28$, dưới trần 30 khi có hình; cần đo lại.
- Thêm $v_q$ vào nhãn (2) bằng `.formula-legend`: "(2) véc-tơ chủ đề $q$, $v_q$ đều trên $S_q$". Thêm khoảng 2 đơn vị. Nếu vượt trần, đặt "$v_q$ đều trên $S_q$" thành nhãn trên hình H1.

### P3. `lec04-s03-04`: điền ô "?" và nói ra cơ chế
Đề xuất mặt trang (ước khoảng 38–40, cần đo):
- "**Lời giải:** (b)", kèm công thức hiển thị (không đếm): $$\tfrac{18}{47}\approx0{,}383\;>\;\tfrac3{10}$$
- "Theo $\{\mathrm C\}$, điểm kẹt ở C; khi trộn, người kẹt ở C nhảy theo $v$ trộn, nửa sang A."
- "Dịch chuyển chia sẵn theo $w$; phần nút cụt tùy nơi kẹt, nên bước «$\bar M$ chung» hỏng."
- "**Kết luận:** cùng $\beta$, bù nút cụt chia đều."

Câu thứ ba trả lời câu hỏi "vì sao $(1-\beta)v$ không phá mà phần bù theo $v$ thì phá". Mỗi nhóm luôn gửi đúng phần $w_q$ của mình vào bước dịch chuyển. Ngược lại, phần gửi đi từ nút cụt phụ thuộc vào việc nhóm đang kẹt bao nhiêu, tức phụ thuộc $r$. Câu này dùng lại hình ảnh nhóm người lướt của H1.

Kết luận dùng chữ "chia đều", khớp với hàng "chia đều" của bảng `s03-03`. "Theo $u$" chuyển xuống ghi chú diễn giả.

### P4. `lec04-s03-03`: nói rõ C cụt và lý do xét cách bù này
- Sửa dòng dữ kiện thành "Đồ thị bốn trang, bỏ cạnh C → A, nên **C cụt**; $\beta=\tfrac12$; trộn đều hai chủ đề." Thêm 2 đơn vị, lên khoảng 40; cần đo. Nếu vượt, bỏ "Điểm của A:" và đưa chữ ấy vào tiêu đề cột đầu của bảng: "Bù nút cụt (điểm của A)".
- Đưa lý do thực tế vào `s03-04` hay vào ghi chú diễn giả. Nếu còn chỗ, thêm một dòng không nêu tên thư viện, không nêu tên tham số: "Có thư viện đồ thị mặc định bù theo $v$." (khoảng 9 đơn vị). Dòng này nằm ở `s03-04` chỉ khi P3 còn dưới trần, nếu không thì giữ ở ghi chú diễn giả.

### P5. `lec04-s03-01` và `lec04-s03-05`: dùng nhãn hình để lấp chỗ hở (không tốn số đếm)
- Hình `ba-phuong-an-slide.svg`, cột thứ ba: nhãn "k = 16 chủ đề" trên chồng thanh; hộp "trọng số w" thêm nhãn phụ "từ trang vừa xem". Mỗi nhãn ≤ 5 âm tiết.
- Hình `hai-pha-slide.svg`:
  - hộp trái thêm nhãn "bù đều" cạnh "cùng β", để hình mang đủ hai điều kiện của kết luận ở `s03-04`;
  - nhãn "đều trên S_q" ở mũi tên `v[q]`;
  - hộp "trọng số w" thêm nhãn phụ "từ trang vừa xem".
- `s03-05`: sửa "**Đầu vào:**" thành "**Đầu vào (mỗi truy vấn):** $R[1..k]$ tính trước, …". Hiện $R$ vừa là đầu vào vừa được tính trong cột trái, sinh viên dễ nhầm. Thêm khoảng 3 đơn vị, lên khoảng 23/30.

### P6. `lec04-s03-06`: gắn nhãn hệ số của phép kiểm (không tốn số đếm)
Viết lại dòng kiểm bằng công thức hiển thị:
$$v=\tfrac12v_{S_1}+\tfrac12v_{S_2}=(0,\tfrac14,\tfrac12,\tfrac14),\qquad \tfrac45\Big(\underbrace{\tfrac12\cdot\tfrac{13}{60}}_{\text{từ B}}+\underbrace{\tfrac4{15}}_{\text{từ C}}\Big)+\underbrace{0}_{v_{\mathrm A}}=\tfrac3{10}$$
Phần chữ ngoài công thức rút còn "**Kiểm:** $g$ thỏa $r=F_v(r)$ ở hàng A." Số đếm giảm khoảng 2.

### P7. `lec04-s03-07`: điền ô "?" trên mặt trang và ghi các trường hợp
- Đổi tên hàng "tính lại" thành **"tính khi hỏi"**, trùng nhãn cột giữa của hình ba phương án, để sinh viên thấy hai trang nói về cùng một phương án.
- Thêm dòng "Ô «?» của cột «chủ đề rồi ghép»: $31\,000$ phép toán." (khoảng 10 đơn vị). Có thể thay bằng hình ba phương án thu nhỏ, có lớp điền "3·10⁴" thay "?". Khi có hình, trần là 30, mà số đếm hiện đã 29, nên chỉ dùng hình nếu đo được ≤ 30.
- Ô *xếp hạng*: "$O(c\log c)$ xấu nhất"; ô Web "$\approx10^4$". Ô *ghép*: ghi thêm trong công thức hiển thị tham số (không đếm): $c(2k-1)=\underbrace{ck}_{\text{nhân}}+\underbrace{c(k-1)}_{\text{cộng}}$.
- Số đếm ước $29+2+10\approx41$. Cần rút 1–2 đơn vị: "bộ nhớ (byte)" rút thành "bộ nhớ" vì $8kn$ đã có đơn vị trong cột Web; "Chỉ ghép phân phối trộn từ $k$ chủ đề" rút thành "Chỉ ghép trộn của $k$ chủ đề". Cần đo lại.

### P8. `lec04-s03-07`: đổi việc của sinh viên
Đáp số $31\,000$ đã in trong bảng, nên việc "tính $c(2k-1)$" không có sản phẩm. Đổi thành: "ước tỷ số tính khi hỏi chia ghép ($\approx4\cdot10^7$) và số truy vấn để hoàn vốn pha tính trước ($k=16$)". Cả hai số đều không có trên trang.

### P9. `lec04-s03-08`
Ghi "$r^*_{\{\mathrm C\}}$ ($=R[1]$ của ví dụ)" để sinh viên nhận ra véc-tơ quen thuộc. Trang chỉ đề có trần 60, hiện 22, còn dư chỗ.

---

## Hình đề xuất

**H1. `nhom-nguoi-luot-slide.svg` (`s03-02`, mới; thay dòng Trực quan).**
- **Đồ thị:** đồ thị bốn trang ở giữa, các cạnh vẽ nét xám thường, nhãn chung "chung liên kết".
- **Hai nhóm người lướt:** nhóm 1 là chấm đặc, nhãn "nhóm C · ½"; nhóm 2 là chấm rỗng, nhãn "nhóm B, D · ½". Chấm của hai nhóm rải trên cùng các cạnh.
- **Mũi tên dịch chuyển:** nét liền từ khung "nhóm C" về C; nét đứt từ khung "nhóm B, D" về B và D. Không dùng màu để phân biệt; nét liền và nét đứt đủ phân biệt.
- **Thanh điểm của A (bên phải):** hai đoạn chồng nhau, "½ · 12/35" (đặc) và "½ · 9/35" (rỗng), tổng nhãn "3/10".
- **Câu khẳng định của hình:** các nhóm đi chung liên kết, chỉ khác nơi nhảy về; gộp các nhóm thì được điểm của phân phối trộn.
- Mọi nhãn ≤ 5 âm tiết. Hình nối thẳng dòng thế số với công thức trung tâm, và cho P3 ở `s03-04` một hình ảnh để dùng lại ("người kẹt ở C nhảy theo $v$ trộn").

**H2. Lớp "?" được điền của `ba-phuong-an-slide.svg` (`s03-07`, tùy chọn).** Dùng lại hình cũ, thay "? phép toán" bằng "3·10⁴ phép toán" viền đậm. Chỉ dùng khi số đếm của `s03-07` đo được ≤ 30; nếu không, dùng dòng chữ ở P7.

**Sửa nhãn trên hai hình đã có:** xem P5. Gồm "k = 16 chủ đề", "từ trang vừa xem", "bù đều", "đều trên S_q".

---

## Ngân sách trang

Không đề xuất thêm hay bỏ trang. Mạch giữ 9 trang; phần giảng giữ 71/72. Các phần bổ sung được bù như sau:
- nhãn "$\bar M$ chung", giá trị $18/47$, hệ số của phép kiểm và tách $2k-1$ đều nằm trong công thức hiển thị, không đếm;
- $w$, $k=16$, $v_q$ và "bù đều" nằm trên nhãn hình ≤ 5 âm tiết, không đếm;
- `s03-02` đổi dòng Trực quan lấy hình H1;
- `s03-07` rút chữ trong ô bảng.

Mọi số đếm nêu ở trên là ước tính, cần đo lại bằng bộ mô phỏng `deck_lint.py`. `s03-03`, `s03-04` và `s03-07` sát trần nhất.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
