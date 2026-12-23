# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chia khối và gộp theo hàng khối", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d3e7583` cộng thay đổi chưa commit; 12 trang (lec03-s05-00, lec03-s05-01, lec03-s05-02, lec03-s05-03, lec03-s05-04, lec03-s05-05, lec03-s05-06, lec03-s05-07, lec03-s05-08, lec03-s05-09, lec03-s05-10, lec03-s05-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chia khối và gộp theo hàng khối" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/5

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec03-s05-00, lec03-s05-01, lec03-s05-02, lec03-s05-03, lec03-s05-04, lec03-s05-05, lec03-s05-06, lec03-s05-07, lec03-s05-08, lec03-s05-09, lec03-s05-10, lec03-s05-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec03-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa mạch 5 “Chia khối và gộp theo hàng khối” (lec03-s05-00 → lec03-s05-11)

## Tóm tắt

- **Mức thực hiện.** Lần trước có khoảng 30 đề xuất. Bản này làm trọn 2 đề xuất, làm một phần 2 đề xuất, còn lại giữ nguyên.
  - Đã làm: câu “$L$ còn cần cho $\delta$” ở s05-02 và câu “Hết hàng … Map áp được $\beta z_i+c$” ở s05-07.
  - Hai chỗ sửa trúng hai lỗ hổng mà sinh viên trước đó không tự kể lại được.
  - Ba lỗ hổng ưu tiên khác vẫn còn:
    - $B_{\text{buf}}$ và $8R$ ở s05-05;
    - vì sao gom theo hàng mà không theo cột (s05-06);
    - cái giá “ít tác vụ hơn” (s05-10).
- **Chỗ mới phát hiện ở bản này** (lần trước chưa nêu):
  - chữ ký hàm ở s05-02 và s05-07 không có $L$, dù dòng 1 lại dùng $L$;
  - chữ đậm ở s05-07 thiếu dòng 4–5, mà đây chính là chỗ khác cốt lõi;
  - lượt đọc $L$ để tính $\delta$ tốn $\approx4{,}4\cdot10^{10}$ byte mỗi vòng nhưng không có trong $I$;
  - số “2” cạnh nhãn khối mang hai nghĩa ở s05-01 (số cạnh) và s05-03 (bậc);
  - thanh ở s05-10 vẽ theo thang log nhưng không ghi gốc và vạch.
- **Đính chính nhận xét trước.** Theo `cac-mach-khac.md`, phần giảng có 13 + 13 + 14 + 12 + 12 + 8 = **72 trang, đúng bằng trần**, không phải 71. Bài tập 03.12(b) nằm ở s07-12/13, không ở s06-04. Lần trước cũng đặt trang “Cài đặt” sau trang đánh giá, tức là trái trình tự NT-DSFA-14.

---

## Kể lại như sinh viên

*(Tôi đã học mạch 1–4 và chỉ đọc 12 ảnh trang cùng chữ trên trang.)*

### 1. Ý đồ của phần này

Cuối mạch 4 (s04-10), một tác vụ MapReduce có Combine phải giữ cả véc-tơ điểm $r$ lẫn mảng tổng của mọi trang. Với một tỷ trang, việc này cần 16 tỷ byte, trong khi máy được giả sử chỉ có 4 tỷ (s05-00). Vì thế phải chia cả trang nguồn lẫn trang đích thành $k$ đoạn, để mỗi tác vụ chỉ giữ $1/k$ điểm và $1/k$ tổng (s05-01).

Mạch đi qua hai cách:

- **$k^2$ khối:** vừa bộ nhớ, nhưng mỗi trang có thể nhận tới $k$ cặp ở Reduce.
- **Hàng khối:** mỗi trang chỉ một cặp, $H=12n$; đổi lại chỉ còn $k$ tác vụ (s05-06, s05-10).

→ **Rút ra được** từ s05-00, s05-01, s05-06 và s05-10.

### 2. Các phương pháp

**(a) Một vòng theo $k^2$ khối** (s05-01 → s05-05)

- *Ý tưởng:* cắt ma trận liên kết thành lưới $k\times k$. Tác vụ $(a,b)$ chỉ đọc điểm của đoạn nguồn $V_b$ và chỉ cộng tổng cho đoạn đích $V_a$.
- *Từng bước:*
  1. Các khối được lập một lần từ $L$. Mỗi bản ghi nguồn tách theo đoạn của đích và giữ nguyên bậc toàn đồ thị (s05-02, s05-03).
  2. Mỗi vòng, đọc $L$ để cộng điểm của các nút cụt, rồi tính phần chung $c$.
  3. Chạy $k^2$ tác vụ Map. Mỗi tác vụ gửi “điểm nguồn chia bậc” tới từng đích trong khối của nó. Tác vụ ở khối chéo còn gửi thêm cặp khởi tạo 0 cho mỗi trang trong đoạn.
  4. Combine cộng các cặp cùng khóa trong một tác vụ.
  5. Reduce cộng các cặp của mỗi trang rồi tính “$\beta$ nhân tổng, cộng $c$”.
- *Vì sao giải được:* bộ nhớ của mỗi tác vụ chia $k$. Với $k=5$ còn 3,3 tỷ byte, dưới mức 4 tỷ (s05-05).
- *Khác mạch 4:* chia cả phía đích. Mỗi đoạn điểm bị đọc $k$ lần. Mỗi trang nhận từ 1 tới $k$ cặp (s05-04: “8 cặp $=kn$ … ít nhất $n$”).
- *Chỗ chưa kể lại được:*
  - Vì sao cặp khởi tạo nằm ở khối **chéo**. Tôi chỉ đoán được rằng mỗi hàng có đúng một khối chéo. **Không rút ra được từ trang chiếu (lec03-s05-02, lec03-s05-05).**
  - Thẻ “A +”, “D” viền đứt ở s05-04 nghĩa là gì: tôi phải đối chiếu với bảng bên trái mới đoán ra. **Không rút ra được từ hình (lec03-s05-04).**

**(b) Một vòng theo hàng khối** (s05-06 → s05-09)

- *Ý tưởng:* một tác vụ ôm cả hàng khối $a$. Nó giữ mảng tổng của đoạn $V_a$ suốt lúc chạy và lần lượt thay đoạn điểm $r_1,\dots,r_k$, nên cộng xong tổng ngay tại chỗ.
- *Từng bước:*
  1. Tính $\delta$ và $c$.
  2. Mỗi hàng khối chạy một tác vụ: đặt tổng về 0, rồi lần lượt đọc đoạn điểm thứ 1, 2, …, $k$ (đoạn mới đè đoạn cũ) cùng khối tương ứng, và cộng phần mỗi cạnh mang vào tổng của đích.
  3. Hết hàng, tác vụ tự tính “$\beta$ nhân tổng cộng $c$” và gửi đúng một cặp cho mỗi trang.
  4. Reduce chỉ ghép các cặp lại.
- *Vì sao giải được:* bộ nhớ vẫn $16n/k$, nhưng $H=12n$, nhỏ hơn 5 lần so với cận $6\cdot10^{10}$ của cách khối.
- *Vì sao Map được áp $\beta z+c$, trong khi mạch 4 cấm:* nay **rút ra được** từ câu cuối s05-07 (“Hết hàng, $z_i$ đủ phần từ mọi nguồn”). Tôi vẫn phải tự nối câu này với lời cấm ở s04-07.
- *Khác $k^2$ khối:* chỉ có $k$ tác vụ; không còn cặp khởi tạo hay Combine; phép hoàn tất dời từ Reduce sang Map.
- *Chỗ chưa kể lại được:*
  - Vì sao gom theo **hàng** chứ không theo **cột**. **Không rút ra được từ trang chiếu (lec03-s05-06).**
  - “5 tác vụ thay 25” chậm hơn bao nhiêu. Câu “hàng khối nặng nhất 4 cạnh, khối nặng nhất 3” cũng không nói rõ nó đo thời gian gì. **Không rút ra được từ trang chiếu (lec03-s05-08, lec03-s05-10).**

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Rút ra được? |
|---|---|---|
| $z_a=\sum_b M_{ab}r_b$ (s05-01) | Tổng của đoạn đích $a$ bằng phần đóng góp của từng đoạn nguồn $b$ cộng lại. Hình cho thấy A $=1/8$ (từ M₁₁) $+\,1/4$ (từ M₁₂). | Phần lớn được. Định nghĩa nói $M_{ab}$ là “cạnh”, nhưng công thức lại nhân nó với $r_b$ như một ma trận. $z_a$ không được gọi tên. |
| $B_{\text{task}}=16n/k+B_{\text{buf}}$ (s05-05) | (1) đoạn điểm $8n/k$ cộng đoạn tổng $8n/k$; (2) đệm $10^8$. | Không rõ đệm này dùng vào việc gì. Tổng kết (s06-04) gọi nó là “bộ đệm đọc”, còn trang dạy thì không. Với bốn trang, không có $B_{\max}$ nên không suy ra được $k=2$. **Không rút ra được từ trang chiếu (lec03-s05-05).** |
| $S_{\text{blocks}}=8R+4m$ (s05-05) | $R$ là số bản ghi khối, mỗi cạnh 4 byte. | Vì sao mỗi bản ghi 8 byte, trong khi s04-02 chỉ tính 4. Cận “$\le8\cdot10^{10}$” cần $R\le kn$ mà trang không nêu. Số $R=7$ phải tự đếm ở s05-03. **Không rút ra được từ trang chiếu (lec03-s05-05).** |
| $I=S_{\text{blocks}}+8kn$ (s05-05) | Đọc mọi khối, cộng thêm việc mỗi đoạn điểm bị đọc $k$ lần. | Được, nhờ dòng “Trực quan”. Lượt đọc $L$ để tính $\delta$ không có mặt trong $I$, sinh viên không thấy điều này. |
| $H=12q$, $q\le\min(kn,n+m)$ (s05-05) | Mỗi cặp 12 byte; một trang nhận nhiều nhất $k$ cặp. | Được, nhờ s05-04. Cận dưới $12n$ chỉ xuất hiện ở s05-10. |
| Bất biến hàng khối (s05-09) | Đọc xong $b$ đoạn thì tổng đã chứa đúng phần từ $b$ đoạn đó; đọc thêm một khối thì thêm đúng phần của đoạn mới. | Được. Bước khởi tạo ($b=0$, tổng bằng 0) phải tự suy. |
| $n+n+m+n=3n+m$ (s05-09) | Lần lượt dòng 1, 4, 7, 8 của mã giả. | Tự đọc được. Nhưng s03-07 ghi $4n+m$ cho cùng một vòng, và trang không nói khoản thiếu là phép đo $\Delta$. **Không rút ra được từ trang chiếu (lec03-s05-09).** |
| Thanh $H$ (s05-10) | $1{,}32\cdot10^{11}$; $6\cdot10^{10}$; $1{,}2\cdot10^{10}$. | Chiều dài thanh không tỉ lệ với số: thanh hàng khối trông nhỏ hơn khoảng 10 lần, trong khi thực tế là 5 lần. Thang log không được ghi trên trang. |

**Tóm lại:** tôi kể lại được ý đồ và cách cả hai thuật toán chạy, nhờ dùng chung ví dụ bốn trang với $7/20$ và $13/60$ của mạch 3–4. Các chỗ hụt cần sửa trước:

- $B_{\text{buf}}$, $8R$, $R\le kn$ (s05-05);
- vì sao theo hàng (s05-06);
- giá của ít tác vụ (s05-08, s05-10);
- $3n+m$ so với $4n+m$ (s05-09);
- ký hiệu thẻ ở s05-04.

---

## Đề xuất lần trước đã thực hiện đến đâu

| Đề xuất (trang) | Trạng thái | Đánh giá |
|---|---|---|
| Vì sao còn cần $L$; lập khối khi nào (s05-02) | **Đã làm** | Tốt. Một câu trả lời được cả hai ý (“lập một lần”, “nút cụt không có bản ghi”). Còn sót: chữ ký `MỘT-VÒNG-THEO-KHỐI(khối, r, β)` không có $L$, dù dòng 1 dùng $L$. |
| Nối việc áp $\phi$ trong Map với s04-07 (s05-07) | **Một phần** | Câu “Hết hàng, $z_i$ đủ phần từ mọi nguồn…” đúng ý và đặt đúng chỗ. Còn thiếu vế đối chiếu: “một khối $M_{ab}$ chỉ có phần từ $V_b$, nên cách khối phải chờ Reduce, như Combine ở s04-07”. |
| Hàm con LẬP-KHỐI (s05-02) | **Một phần** | Chỉ có một câu chữ, chưa có hàm con. Vì thế ví dụ lập khối ở s05-03 minh họa một bước không có trong mã giả. |
| Lời giải ghi hậu quả cụ thể (s05-03) | Có trên trang | “ghi 1: A gửi B gấp ba” đúng ý, nhưng nên ghi số: “$1/4$ thay vì $1/12$”. |
| Không lộ ô “3” trước lượt 5 (s05-03) | Không kiểm được | Hình có 6 phần hiện dần. Cần chắc rằng ô bậc của A trong M₁₁ chỉ hiện ở lượt 5. |
| Câu hỏi dẫn (s05-00) | Chưa | — |
| Định nghĩa $M_{ab}$ hai nghĩa; nhãn số cạnh nằm trong ô; đếm byte; hiện dần (s05-01) | Chưa | Nhãn “M₁₁: 2” vẫn nằm trong ô (A,A), dễ đọc thành giá trị của ô. |
| Gộp s05-03 với s05-04; thẻ có giá trị và chú giải “+”, viền đứt | Chưa | — |
| Đổi tiêu đề; giải nghĩa $B_{\text{buf}}$, $8R$, $R=7$; ghi chú $k=2$; cận $H$; hiện dần (s05-05) | Chưa | Chỉ có “(2) đệm $10^8$”, chưa nói đệm gì. |
| Ô đối chứng “cột khối?”; lưới 2×2 nhỏ (s05-06) | Chưa | — |
| Đầu ra; MAP-HÀNG-KHỐI; tên Reduce (s05-07) | Chưa | — |
| Nhãn cạnh; nghĩa “4 cạnh / 3” (s05-08) | Chưa | — |
| Bất biến ba bước; tốt nhất/xấu nhất; $3n+m$ (s05-09) | Chưa | — |
| Trang “Cài đặt” | Chưa | — |
| Hiện dần; tách hàng “một tỷ trang”; thang log; số cho tác vụ nặng nhất; cận dưới $12n$ (s05-10) | Chưa | — |
| Câu (b) chạy hàng khối trên C cụt (s05-11) | Chưa | — |

---

## Kiểm trình tự (NT-DSFA-14)

Mạch 5 là cải tiến của thuật toán mạch 4, vì Bài toán 2 ở s01-12 đòi $B_{\text{task}}\le B_{\max}$. Mạch bắt đầu lại từ ý tưởng là đúng. Bài toán, ví dụ và ứng dụng không lặp lại, cũng đúng quy tắc “ứng dụng nêu một lần ở mạch 1”.

Tổng kết (s06-00, s06-05) chốt rằng hàng khối là thuật toán dùng thật. Vì vậy hàng khối nên đi đủ vòng, còn $k^2$ khối là bước trung gian đi vòng rút gọn.

| Bước | $k^2$ khối | Hàng khối | Chỗ lệch |
|---|---|---|---|
| Tính chất bài toán | — | — | **Lệch:** thiếu cận dưới “mỗi trang ít nhất một cặp, $H\ge12n$”. Có nó thì thấy ngay hàng khối đạt tối ưu. Hiện tính chất này chỉ ngầm có ở s05-10. |
| Ý tưởng | s05-01 | s05-06 | s05-06 thiếu đối chứng “vì sao không theo cột”. |
| Mã giả, hàm con có tên | s05-02 | s05-07 | **Lệch:** không có LẬP-KHỐI; thân Map của hàng khối không có tên; Reduce dòng 9 không có tên; s05-07 thiếu **Đầu ra**; chữ ký hai hàm thiếu $L$; chữ đậm ở s05-07 bỏ sót dòng 4 ($z_i\leftarrow0$ thay cặp khởi tạo) và dòng 5 (vòng $b$ thay $k$ tác vụ riêng). |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s05-03, s05-04 | s05-08 | s05-03 là ví dụ *lập dữ liệu* chen giữa mã giả và trang chạy tay. Với một bước trung gian, hai trang ví dụ là nhiều. Phần hiện dần ở s05-04 và s05-08 thì tốt. |
| Cài đặt | — | — | **Lệch** với thuật toán chốt. Các lưu ý mới của mạch (nút cụt vắng khỏi khối, bậc toàn cục, lưu khối theo hàng, chỉ số trong đoạn, cân tải) chỉ nằm rải rác trong câu hỏi s05-03 và gợi ý s05-11. |
| Đánh giá: bất biến | s05-05, một dòng (đủ cho rút gọn) | s05-09 | Bất biến của hàng khối chưa tách thành khởi tạo, duy trì, kết thúc như s02-08 và s04-08. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | s05-05: có $B$, $I$, $H$; thiếu số phép toán và cận dưới $H$ | s05-09 | **Lệch:** hàng khối chỉ ghi “hàng khối nặng nhất”, không có tốt nhất ($m/k$ cạnh mỗi tác vụ) hay xấu nhất ($m$). $3n+m$ không khớp cách đếm $4n+m$. Tiêu đề s05-05 ghi “Tính đúng”, nhưng phần lớn trang là chi phí. |
| So sánh, cải tiến | s05-10 | | Tốt về nội dung. Hiện cả trang một lần; hàng “một tỷ trang” trộn bộ nhớ với $H$. |
| Bài tập cuối mạch | s05-11 | | Chỉ luyện lập khối, không luyện chạy hàng khối. Phần byte theo $k$ đã có ở s07-12/13 nên không cần thêm. |
| Số liệu, hình hiện dần | | | s05-01, s05-05, s05-06, s05-09, s05-10 không có lượt bấm nào. |

---

## Vấn đề còn lại và đề xuất theo trang

Thứ tự dưới đây theo mức ưu tiên. Mục đánh dấu ★ là chỗ sinh viên không tự kể lại được.

### lec03-s05-05 ★ (giải nghĩa con số)

- **Đổi tiêu đề** thành “Tính đúng và chi phí: một vòng theo khối”.
- **Chú thích (2)** đổi thành “bộ đệm đọc khối, giả sử $10^8$”, đúng chữ ở s06-04. Trang dạy không được giải thích ít hơn trang tổng kết.
- **Hàng $S_{\text{blocks}}$:** thêm dòng nhỏ “8 byte = mã nguồn 4 + bậc 4: khối không giữ thứ tự nguồn như $L$ (s04-02); $R\le\min(kn,m)$; bốn trang $R=2+2+2+1=7$”.
- **Hàng chọn $k$:**
  - cột tỷ trang ghi “$k\ge16n/(B_{\max}-B_{\text{buf}})\approx4{,}1\Rightarrow k=5$”, vì con số 4,1 hiện chỉ có ở s06-01;
  - cột bốn trang ghi “$k=2$: chọn để minh họa”.
- **Hàng $H$:** ghi đủ “$12n\le H\le12kn$” cùng hai trường hợp:
  - tốt nhất: mọi cạnh nằm trong khối chéo;
  - xấu nhất: mỗi trang có liên kết vào từ đủ $k$ đoạn.
- **Hiện dần** bảng theo hàng: $k$ → $S$ → $I$ → $H$.

### lec03-s05-06 ★ (vì sao theo hàng)

- **Thêm ô thứ ba, mờ, có dấu sai: “cột khối = dải dọc”.**
  - Tác vụ cột 1 (M₁₁, M₂₁) giữ cố định $r_1$, nhưng phải cộng tổng cho cả A, B, C, D, tức “giữ 4 tổng”.
  - Đây đúng là dải dọc đã tô ở s05-01 và đã bị loại ở s04-10.
  - Cách đối chứng này rẻ, vì sinh viên đã thấy cả hai hình trước đó.
- **Hiện dần:** (1) $k^2$ khối, 2 cặp tới A; (2) hàng khối, 1 cặp; (3) cột khối, gạch.

### lec03-s05-10 và lec03-s05-08 ★ (giá của ít tác vụ)

- **s05-10, hàng “tác vụ nặng nhất”:** thêm số cho trường hợp cân bằng, một tỷ trang, $k=5$:
  - $k^2$ khối: $m/k^2=4\cdot10^8$ cạnh;
  - hàng khối: $m/k=2\cdot10^9$ cạnh.
- **s05-10, một dòng về cách gỡ:** “muốn 25 tác vụ hàng khối thì chọn $k=25$:
  - bộ nhớ $7{,}4\cdot10^8$;
  - $H$ vẫn $12n$;
  - $I$ tăng thêm $8\cdot20\cdot n=1{,}6\cdot10^{11}$.”

  Câu này cho thấy “ít tác vụ” không phải bản chất của hàng khối. Nó chỉ là một điểm trên đường đổi chác giữa song song và $I$.
- **s05-10, tách hàng “một tỷ trang”** thành hai hàng:
  - “vừa $B_{\max}$?” (không / có / có);
  - “$H$”.
- **s05-10, hình thanh:** ba giá trị chỉ chênh nhau khoảng 11 lần, nên vẽ thang tuyến tính, đơn vị $10^{10}$ byte: 1,2 / 6 / 13,2. Nếu giữ thang log thì phải ghi gốc $10^{10}$ và các vạch. Chú giải gạch chéo đổi thành “$B_{\text{task}}>B_{\max}$”, để không bị hiểu là do $H$.
- **s05-10, hiện dần** theo cột: MapReduce → $k^2$ khối → hàng khối → kết luận.
- **s05-08:** đổi câu cuối thành “tác vụ chậm nhất: hàng khối 4 cạnh (M₁₁ + M₁₂), khối 3 cạnh (M₂₁)”.

### lec03-s05-09 ★ (đếm phép toán, bất biến)

- Hàng “phép toán” thêm: “chưa kể đo $\Delta$ ($n$); cộng vào thành $4n+m$ như s03-07”.
- Bất biến đổi thành bảng ba dòng, như s04-08:
  - khởi tạo: $b=0$, $z_i=0$;
  - duy trì: đọc $M_{ab}$ cộng mỗi cạnh từ $V_b$ đúng một lần;
  - kết thúc: $b=k$, $z_i=(M_0r)_i$, nên được áp $\phi$.
- Hàng “thời gian Map” tách thành hai:
  - tốt nhất: cạnh chia đều, $m/k$;
  - xấu nhất: mọi cạnh đổ vào một đoạn đích, $m$.

### lec03-s05-02 (mã giả)

- **Sửa chữ ký** thành `MỘT-VÒNG-THEO-KHỐI(D, khối, r, β)`.
- **Thêm LẬP-KHỐI** vào ô trống dưới MAP-KHỐI, thay câu chữ ở cuối trang:
  ```
  LẬP-KHỐI(L, V₁..Vₖ)              ▷ một lần
  1 mỗi bản ghi (j, dⱼ, đích) của L, j ∈ V_b:
  2   dⱼ = 0: thêm j vào D
  3   mỗi a có đích ∩ Vₐ ≠ ∅: ghi (j, dⱼ, đích ∩ Vₐ) vào M_ab
  4 trả các M_ab, D
  ```
- **Gọi** `TỔNG-NÚT-CỤT(D, r)` thay vì `(L, r)`. Lý do:
  - giữ $L$ chỉ để tìm nút cụt thì mỗi vòng phải đọc thêm $S_{\text{adj}}\approx4{,}4\cdot10^{10}$ byte, cỡ bằng $S_{\text{blocks}}$, và khoản này không có trong $I$;
  - danh sách $D$ chỉ tốn $4\lvert D\rvert$ byte.
- **Chú thích dòng 1 MAP-KHỐI:** “mỗi hàng đúng một khối chéo, nên mỗi trang đúng một cặp $(i,0)$”.

### lec03-s05-07

- Gộp đầu vào và đầu ra thành “**Đầu vào, đầu ra:** như một vòng theo khối”, vừa đủ chỗ.
- Tách thân Map thành `MAP-HÀNG-KHỐI(a, M_a1..M_ak, r₁..rₖ)`. Dòng 9 đổi thành `Reduce: GHÉP-VÉC-TƠ`.
- Làm đậm dòng 4 và dòng 5.
- Nối dài câu cuối: “…nên Map áp được $\beta z_i+c$; một khối $M_{ab}$ chỉ có phần từ $V_b$, nên cách khối phải chờ Reduce, như Combine ở s04-07.”
- Kiểm vị trí tiêu đề: mũi tên điều hướng đang đè lên chữ “KHỐI”.

### lec03-s05-03 + lec03-s05-04 → một trang chạy tay

Hai trang dùng chung lưới 2×2. Thẻ ở s05-04 chỉ ghi chữ cái, phải đối chiếu với bảng mới hiểu. Đề xuất gộp thành trang “Ví dụ: một vòng theo $k^2$ khối trên bốn trang” với $r=u$, $\beta=4/5$, $c=1/20$.

- **Trái:** lưới 2×2 với các bản ghi khối như s05-03 hiện nay. Ô bậc của A trong M₁₁ ghi “?”.
- **Giữa:** mỗi khối hai thẻ **có giá trị**:

  | Khối | Thẻ 1 | Thẻ 2 |
  |---|---|---|
  | M₁₁ | A $0+1/8$ | B $0+1/12$ |
  | M₁₂ | A $1/4$ | B $1/8$ |
  | M₂₁ | C $1/12$ | D $1/12+1/8$ |
  | M₂₂ | C $0+1/8$ | D $0$, viền đứt |

  Chú giải: “$0+$: đã gộp cặp khởi tạo · viền đứt: chỉ có cặp khởi tạo”.
- **Phải:** bốn hộp Reduce: A $3/8\to7/20$; B, C, D $5/24\to13/60$.
- **Lượt bấm:**
  1. câu hỏi về bậc;
  2. lời giải “3: bậc toàn đồ thị; ghi 1 thì A gửi B $1/4$ thay vì $1/12$”;
  3. đến 6. lần lượt từng khối sáng lên và phát thẻ;
  7. Reduce cùng phép tính của B;
  8. “8 cặp $=kn$, nhiều nhất; ít nhất $n$”.
- **Bỏ** bảng “Gửi sau Combine”, vì giá trị đã nằm trên thẻ.

### Trang mới “Cài đặt: chia khối và hàng khối” (đặt sau s05-08, trước s05-09)

Bảng *Điểm | Lưu ý, kèm số liệu ví dụ*:

1. **Bậc toàn đồ thị.** Ghi bậc 1 thì A gửi B $1/4$ thay vì $1/12$.
2. **Nút cụt không có bản ghi khối; giữ danh sách $D$.** Biến thể C cụt mà thiếu $D$ thì $c=1/20$ thay vì $1/10$ (cùng con số với s04-07).
3. **Lưu $M_{a1},\dots,M_{ak}$ liền nhau.** Tác vụ hàng đọc tuần tự; $r$ ghi thành $k$ tệp đoạn.
4. **Chỉ số trong đoạn.** Mảng $z$ có $n/k$ ô, ô của trang $i$ là $i$ trừ vị trí đầu đoạn.
5. **Cân tải.** Chia đoạn theo số cạnh vào thì thời gian Map đều hơn; đổi lại, $B_{\text{task}}$ của các đoạn không còn bằng nhau.

### lec03-s05-01

- **Đổi định nghĩa** thành: “$M_{ab}$: phần của $M_0$ ở hàng $V_a$, cột $V_b$, lưu bằng các cạnh từ $V_b$ tới $V_a$; $r_b$, $z_a$: đoạn của $r$ và của mảng tổng.”
- **Đưa nhãn số cạnh ra ngoài lưới**, ví dụ “M₁₁ · 2 cạnh” ở góc ngoài. Lý do: ngay trang sau, ô viền “2” lại có nghĩa là *bậc*, nên hai nghĩa dễ lẫn.
- **Chú giải dải dọc** thêm: “= cách của s04-10”.
- **Hiện dần:**
  1. lưới;
  2. dải dọc, “giữ 4 tổng”;
  3. khối M₂₁, “giữ 2 tổng”;
  4. phép cộng $1/8+1/4$ của A.

### lec03-s05-00

Thêm một câu hỏi dẫn: “Chia thế nào để mỗi tác vụ giữ $1/k$ điểm **và** $1/k$ tổng, và trả giá ở đâu: $I$, $H$ hay số tác vụ?” Ba thước đo này sẽ theo sinh viên tới bảng ở s05-10.

### lec03-s05-11

Thêm câu (b): “Chạy tác vụ hàng 1 với $r=u$, $\beta=4/5$; $\delta$ lấy từ đâu?”

Đáp án:

- M₁₂ chỉ còn bản ghi (D, 2, [B]);
- $\delta=1/4$, $c=1/10$;
- $F_{\mathrm A}=\tfrac45\cdot\tfrac18+\tfrac1{10}=\tfrac15$;
- $F_{\mathrm B}=\tfrac45\cdot\tfrac5{24}+\tfrac1{10}=\tfrac4{15}$.

Hai giá trị này khớp hình ở s03-06, nên sinh viên tự kiểm được đáp án. Câu này luyện luôn hai điểm cài đặt: nút cụt và bậc toàn đồ thị.

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng hiện có 13 + 13 + 14 + 12 + 12 + 8 = 72 trang, đúng bằng trần; mạch 7 là bài tập trên lớp nên không tính. Mọi thay đổi vì thế phải hòa vốn:

| Thứ tự mới | Nội dung | Nguồn |
|---|---|---|
| 1 | Tiêu đề, câu hỏi dẫn | s05-00 |
| 2 | Ý tưởng $k^2$ khối | s05-01 |
| 3 | Mã giả $k^2$ khối, thêm LẬP-KHỐI | s05-02 |
| 4 | Chạy tay $k^2$ khối | **gộp s05-03 với s05-04 (−1)** |
| 5 | Tính đúng và chi phí $k^2$ khối | s05-05 |
| 6 | Ý tưởng hàng khối, thêm ô “cột khối” | s05-06 |
| 7 | Mã giả hàng khối | s05-07 |
| 8 | Chạy tay hàng khối | s05-08 |
| 9 | **Cài đặt** | **trang mới (+1)** |
| 10 | Tính đúng và chi phí hàng khối | s05-09 |
| 11 | So sánh ba cách | s05-10 |
| 12 | Bài tập 03.3 (a), (b) | s05-11 |

Mạch giữ 12 trang, toàn bài giữ 72 trang. Mọi đề xuất khác đều là sửa ngay trên trang hiện có.

---

## Chấm điểm

Hai chỗ đã sửa (lý do còn cần $L$, việc áp $\phi$ trong Map) giúp kể lại cách thuật toán chạy trọn hơn. Tuy vậy, ý 2 vẫn hụt ở “vì sao theo hàng” và “giá của ít tác vụ”, còn ý 3 hụt ở $B_{\text{buf}}$, $8R$, $R\le kn$ và $3n+m$. Vì thế ba tiêu chí có điều kiện vẫn dưới 9. Trực quan hóa không đổi: chưa có hình hay lượt bấm mới.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
