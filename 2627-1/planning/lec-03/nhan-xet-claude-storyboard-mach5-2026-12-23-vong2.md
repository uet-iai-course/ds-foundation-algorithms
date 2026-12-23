# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Chia khối và gộp theo hàng khối", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `48632b9` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach5-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Chia khối và gộp theo hàng khối", Bài 03: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 5 "Chia khối và gộp theo hàng khối", Bài 03 (bản sau chỉnh sửa)

Trong báo cáo, `s05-xx` là viết tắt của mã trang `lec03-s05-xx`. Tôi đã đọc `storyboard-mach.md`, `nhan-xet-truoc.md`, `storyboard-chung.md` và §4.2–§5.2 của `ghi-chu.md`.

**Tóm tắt.** Bản sửa giải quyết phần lớn các vấn đề của lần nhận xét trước:
- listing `s05-02` đã đủ bước;
- trang chạy tay được tách đôi;
- đã có hai bộ hình chồng lớp;
- các ký hiệu chưa định nghĩa đã được bỏ;
- `s05-09` đã có bất biến;
- `s05-10` đã thống nhất nhãn và có thêm cột.

Còn bốn chỗ cần sửa trước hết:
1. **Thời gian Map:** `s05-09` dùng cụm "khối nặng nhất của hàng", sai so với ghi chú và mâu thuẫn với `s05-08`. Ngoài ra `s05-05` không còn mốc thời gian để so sánh.
2. **Chọn $k$:** $B_{\max}$ và $B_{\text{buf}}$ không có trên mặt trang, nên sinh viên không kiểm được $k=5$ và $3{,}3\cdot10^9$.
3. **Nhãn "z₁: 1/8 + 1/4" ở `s05-01`:** nhãn này thực ra chỉ là $z_{\mathrm A}$. Trang cũng chưa nêu $r=u$.
4. **Câu hỏi của mạch:** chưa trang nào đặt nó thành câu hỏi. Giới hạn mở cải tiến 2 ("mỗi trang nhận $k$ tổng bộ phận") cũng chưa được nói ra bằng chữ.

---

## A. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" và hình dự kiến của `s05-00` … `s05-11`.)*

### 1. Ý đồ của phần này

Ở mạch trước, một tác vụ của vòng MapReduce cần mười sáu tỷ byte. Máy, theo giả sử, chỉ có bốn tỷ, nên phải chia việc sao cho mỗi tác vụ chỉ giữ một phần (`s05-00`). Phần này làm qua hai bước:
- chia trang thành $k$ đoạn và cắt ma trận thành $k^2$ khối, để mỗi tác vụ chỉ giữ một đoạn điểm và một đoạn tổng, nhờ đó bộ nhớ chia cho $k$ (`s05-01` … `s05-05`);
- giao cả một hàng khối cho một tác vụ, để mỗi trang chỉ gửi một cặp tới Reduce (`s05-06` … `s05-09`).

Cuối cùng ba cách được so sánh, và cách hàng khối với $k=5$ được chọn cho một tỷ trang (`s05-10`).

Những chỗ chưa kể trọn:
- **Vì sao một tác vụ cần mười sáu tỷ byte:** con số này gồm $r$ cộng mảng tổng, mỗi thứ tám tỷ byte. Điều đó **không rút ra được từ trang chiếu (`s05-00`)**; câu lead chỉ cho tổng.
- **Vì sao chỉ chia phía nguồn là chưa đủ:** câu "Tác vụ cần điểm nguồn, tổng đích: chia cả hai" ở `s05-01` cho kết luận, chưa cho lý do. Lý do là khi chia theo dải dọc, các tổng vẫn trải trên mọi trang. Ý này chỉ có ở `s04-10`, nên chỉ **rút ra được một phần** từ mạch 5.
- **Câu hỏi của mạch** ("chia việc thế nào để mỗi tác vụ chỉ giữ một phần véc-tơ?") không trang nào viết thành câu hỏi. Lead ở `s05-00` đã nói luôn đáp án ("chia trang thành đoạn"). `s05-10` đã bỏ dòng câu hỏi, nên sinh viên không nhận ra đó là trang trả lời.

### 2. Các thuật toán

**(a) Một vòng theo khối, chia $k^2$ khối (`s05-01` … `s05-05`)**

- **Ý tưởng trong một câu:** cắt ma trận theo cả hàng (đích) lẫn cột (nguồn) thành $k^2$ khối, mỗi khối một tác vụ. Mỗi tác vụ vì thế chỉ cần đoạn điểm của các nguồn và các tổng của các đích trong khối.
- **Các bước, kể bằng lời:**
  1. Tính tổng điểm các nút cụt và phần chung $c$.
  2. Mỗi khối $(a,b)$ là một tác vụ Map, nhận khối đó và đoạn điểm $r_b$.
  3. Nếu khối nằm trên đường chéo, tác vụ phát cặp "0" cho mỗi trang của đoạn.
  4. Với mỗi trang nguồn trong khối, tác vụ chia điểm của nó cho bậc ra trên toàn đồ thị, rồi gửi phần đó tới từng đích trong khối.
  5. Combine cộng các phần cùng đích trong tác vụ.
  6. Reduce của mỗi trang cộng các phần nhận được, nhân với $\beta$ rồi cộng $c$.

  Trên bốn trang, $k=2$, các bước chạy như sau:
  - lập bốn khối với bảy bản ghi (`s05-03`);
  - mỗi khối gửi hai cặp, ví dụ $M_{21}$ gửi D "1/12 + 1/8";
  - B nhận $\tfrac1{12}$ và $\tfrac18$, ra $\tfrac{13}{60}$; tổng cộng 8 cặp tới Reduce (`s05-04`).
- **Vì sao giải được vấn đề:** tác vụ của $M_{ab}$ chỉ giữ $r_b$ và các tổng trên $V_a$, nên bộ nhớ là $16n/k$ cộng đệm (`s05-01`, `s05-05`).
- **Khác cách trước ở đâu:**
  - có $k^2$ tác vụ;
  - bản ghi chỉ chứa các đích trong đoạn hàng, nhưng vẫn ghi bậc toàn đồ thị (học được nhờ câu hỏi ở `s05-03`);
  - cặp khởi tạo chỉ phát ở khối chéo;
  - mỗi $r_b$ bị đọc $k$ lần.
- **Chỗ không kể lại được:**
  - **Vì sao cặp khởi tạo chỉ phát ở khối chéo** (`s05-02`, `s05-05`): rút ra được một phần. Mặt trang không nói mỗi trang cần *ít nhất* một cặp để có mặt ở Reduce, và *chỉ cần* một cặp để không làm tăng $H$.
  - **Lời giải ở `s05-03`, "ghi 1 thì B được $\tfrac7{20}$ thay $\tfrac{13}{60}$":** không rút ra được từ trang chiếu (`s05-03`). Ở trang này chưa có $r$, $\beta$, $c$; các số đó chỉ xuất hiện ở `s05-04`.
  - **Giới hạn còn lại của cách này:** mỗi trang nhận $k$ tổng bộ phận, các tổng này chỉ gặp nhau ở Reduce, và trên bốn trang $H$ vẫn là 96 như mạch 4. Ý này rút ra được một phần: chỉ thấy qua nhãn "8 cặp" ở `s05-04` và hình trái ở `s05-06`. Không chữ nào nói $8=k\cdot n$.
  - **Thời gian Map và số phép toán của cách này:** không rút ra được từ trang chiếu (`s05-05`). Hàng thời gian Map đã bị bỏ, và chưa có hàng phép toán.

**(b) Một vòng theo hàng khối (`s05-06` … `s05-09`)**

- **Ý tưởng trong một câu:** giao cả hàng khối $a$ cho một tác vụ. Tác vụ giữ các tổng $z_a$ suốt thời gian chạy, đọc lần lượt từng đoạn $r_b$ cùng khối $M_{ab}$, cộng dồn tại chỗ rồi tự hoàn tất.
- **Các bước, kể bằng lời:**
  1. Tính tổng nút cụt và phần chung $c$.
  2. Mỗi hàng khối có một tác vụ; các tổng của đoạn đích bắt đầu bằng 0.
  3. Tác vụ đọc $r_1$ cùng $M_{a1}$ và cộng phần điểm vào tổng, rồi đọc $r_2$ (thay chỗ $r_1$) cùng $M_{a2}$, cứ thế tới hết hàng.
  4. Tác vụ phát "$\beta\cdot$tổng $+\,c$" cho mỗi trang của đoạn.
  5. Reduce chỉ ghép các cặp thành véc-tơ mới.

  Trên bốn trang, tác vụ 1 cho $z_{\mathrm A}$ từ $\tfrac18$ lên $\tfrac38$ và $z_{\mathrm B}$ từ $\tfrac1{12}$ lên $\tfrac5{24}$, rồi phát $\tfrac7{20}$ và $\tfrac{13}{60}$. Tác vụ 2 phát hai lần $\tfrac{13}{60}$. Tổng cộng 4 cặp, so với 8 cặp ở cách (a) (`s05-08`).
- **Vì sao giải được vấn đề:** các khối cùng hàng có chung tập đích $V_a$ (định nghĩa ở `s05-06`), nên cộng xong được ngay trong tác vụ, và mỗi trang chỉ có một cặp tới Reduce. Bộ nhớ vẫn là $16n/k$ vì mỗi lúc chỉ giữ một $r_b$ (hình `s05-06`, dòng "Giả thiết" ở `s05-07`). Phần này kể lại được.
- **Khác cách (a) ở đâu:**
  - $k$ tác vụ thay cho $k^2$;
  - Combine thành thừa (dòng 7);
  - bước hoàn tất chuyển vào Map;
  - Reduce chỉ ghép;
  - tác vụ nặng hơn: "4 cạnh (so với 3)".
- **Chỗ không kể lại được:**
  - **Con số "3" ở `s05-08` là gì:** không rút ra được từ trang chiếu (`s05-05`, `s05-08`). Sinh viên chỉ đoán được từ số cạnh 2, 2, 3, 1 trên hình `s05-01`.
  - **Thời gian Map ở `s05-09`:** theo nhãn "khối nặng nhất của hàng", hàng khối 1 có khối nặng nhất 2 cạnh. Con số này mâu thuẫn với "4 cạnh" của `s05-08`; ghi chú dùng *tổng* số cạnh của hàng khối nặng nhất. **Sinh viên sẽ kể sai** chỗ này.
  - **Bất biến được giữ thế nào qua mỗi lần đọc $M_{ab}$:** không rút ra được từ trang chiếu (`s05-09`). Trang chỉ phát biểu bất biến.

**(c) Một vòng MapReduce của mạch 4 (chỉ xuất hiện trong bảng `s05-10`):** mỗi tác vụ giữ cả $r$ lẫn mảng tổng ($16n$), nên với một tỷ trang thì không vừa máy. Phần này kể lại được.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $z_a=\sum_bM_{ab}r_b$ (`s05-01`) | Phần tổng của đoạn đích $a$ là tổng đóng góp của các khối trong hàng $a$; mỗi khối "nhân" với đoạn điểm của cột khối đó. Hàng là đích, cột là nguồn (nhãn hình). | Nhãn "z₁: 1/8 + 1/4" thực ra là $z_{\mathrm A}$; $z_1$ là cặp $(z_{\mathrm A},z_{\mathrm B})$. $r=u$ chưa có trên trang, nên **không rút ra được** vì sao ra $\tfrac18$ và $\tfrac14$ (`s05-01`). `s05-08` mới là dòng thay số đầy đủ, nhãn "sau M₁₁+M₁₂" nối được hai chỗ. |
| $r_j/d_j$ với $d_j$ toàn cục (`s05-02`, `s05-03`) | Mỗi nguồn chia điểm cho bậc ra trên cả đồ thị, kể cả khi trong khối nó có ít đích hơn. | Kể lại được. |
| $\beta z_i+c$, $c=((1-\beta)+\beta\delta)/n$ (`s05-02`, `s05-04`, `s05-07`) | Nhân tổng với $\beta$ rồi cộng phần chung. Dòng thay số: $\tfrac45\cdot\tfrac5{24}+\tfrac1{20}=\tfrac{13}{60}$. | Kể lại được, nhờ kiến thức của mạch 3 và 4. |
| $B_{\text{task}}=16n/k+B_{\text{buf}}$ (`s05-05`) | (1) đoạn $r_b$ và các tổng; (2) bộ đệm đọc khối. | Số 16 là $2\times8$ byte cho $n/k$ số: rút ra được một phần. |
| $S_{\text{blocks}}=8R+4m$ (`s05-05`) | $R$ là số bản ghi khối; đếm ở `s05-03` được 7, nên $8\cdot7+4\cdot8=88$. | Vì sao hệ số là 8 và 4 (mã nguồn với bậc, rồi mỗi đích), và cận "$\le8\cdot10^{10}$" (cần $R\le\min(kn,m)$): **không rút ra được (`s05-05`)**. |
| $I=S_{\text{blocks}}+8kn$ (`s05-05`) | Đọc mọi khối một lần, cộng mỗi đoạn $r_b$ bị $k$ tác vụ đọc (dòng "Trực quan."). | Kể lại được. Xem thêm lưu ý về $I$ ở `s05-10`, mục C. |
| $H=12q$, $n\le q\le\min(kn,n+m)$ (`s05-05`) | Mỗi cặp 12 byte; số cặp ít nhất là một cặp mỗi trang, nhiều nhất là $k$ cặp mỗi trang. | $q$ được kế thừa từ mạch 4 mà không nhắc lại. Khi nào đạt cận dưới, khi nào đạt cận trên: rút ra được một phần. |
| $16n/k+B_{\text{buf}}\le B_{\max}$ (`s05-05`) | Chọn $k$ nhỏ nhất để bộ nhớ tác vụ vừa máy. | $B_{\text{buf}}=10^8$ không có ở trang nào của mạch 5. $B_{\max}$ chỉ có dạng chữ "bốn tỷ" ở `s05-00`. Phép giải $k\ge4{,}1$, nên $k=5$, và con số $3{,}3\cdot10^9$: **không rút ra được (`s05-05`)**. |
| Bất biến (`s05-09`) | Sau khi đọc $r_1,\ldots,r_b$, $z_i$ đã gồm phần điểm từ mọi nguồn trong $V_1\cup\dots\cup V_b$. Hết hàng thì $z_i=(M_0r)_i$. | Cách giữ bất biến khi đọc thêm $M_{ab}$ (khối chứa đúng các cạnh từ $V_b$ tới $V_a$, mỗi cạnh một lần): **không rút ra được (`s05-09`)**. |
| $H=12n$; phép toán $3n+m$ (`s05-09`) | Mỗi trang một cặp 12 byte. $3n+m$ thì có thể đếm từ listing `s05-07`: dòng 1, 4, 8 mỗi dòng $n$, dòng 7 là $m$. | Mặt trang không chỉ cách đếm. Rút ra được một phần. |
| Bảng `s05-10` | Ba cách được đặt cạnh nhau trên số tác vụ, $B_{\text{task}}$, $I$, $H$ và một tỷ trang. | Hình có bốn thanh (thêm "không Combine") trong khi bảng có ba dòng. Xem mục D. |

**Kết luận phần kể lại.** Hai thuật toán kể lại được trọn vẹn về ý tưởng và các bước, nhờ hai bộ hình chồng lớp mới. Các chỗ hỏng tập trung ở phần chi phí: thời gian Map, $B_{\max}$ và $B_{\text{buf}}$, hệ số của $S_{\text{blocks}}$, cách giữ bất biến. Ngoài ra còn câu hỏi của mạch và câu nêu giới hạn mở cải tiến 2.

---

## B. Đề xuất lần trước: đã thực hiện đến đâu

| Đề xuất (nhận xét trước) | Trạng thái | Đánh giá |
|---|---|---|
| `s05-00`: lead thành câu hỏi có số | Làm một nửa | Có số ("mười sáu tỷ", "bốn tỷ"), nhưng vẫn là câu khẳng định và nói luôn đáp án. |
| `s05-01`: hình hai nửa có dải dọc | Không làm, có lý do (đã ở `s04-10`) | Chấp nhận được. Nhưng câu ý tưởng chưa nói hệ quả của dải dọc, nên mạch 5 đứng riêng thì thiếu lý do. Có cách rẻ hơn, xem D. |
| `s05-01`: câu ý tưởng trước định nghĩa; "hàng: đích, cột: nguồn"; lưới có ô số; dòng thay số $z$ | Đã làm | Tốt. Riêng nhãn "z₁: 1/8 + 1/4" sai đối tượng (là $z_{\mathrm A}$) và thiếu $r=u$. |
| `s05-01`: định nghĩa biểu diễn khối | Không làm | Chấp nhận được: dạng bản ghi xuất hiện ở listing `s05-02`, còn "bậc toàn cục" được khám phá qua câu hỏi ở `s05-03`. Như vậy hợp lý về sư phạm. |
| `s05-02`: listing đủ bước, viền ba chỗ khác | Đã làm | Tốt. Còn bốn lỗi nhỏ: $L$ không có trong "Đầu vào"; MAP-KHỐI được gọi không có đối số; thiếu "▷ hoàn tất"; "▷ phát cặp" đứng lơ lửng thành một dòng riêng. |
| Tách `s05-03` thành lập khối và phát cặp có hình chồng lớp | Đã làm (`s05-03`, `s05-04`) | Tốt. "0 + 1/8", "1/12 + 1/8" và cặp khởi tạo viền đứt cho thấy được phép gộp. Hình chưa có các hộp Reduce A–D ngay từ lớp 0 và chưa có điểm mới ở lớp 5. |
| Định nghĩa hoặc bỏ $R$, $q$, $W$, $P$, $w_{\max}$, $c_e$, $m_{ab}$ | Đã làm | Sạch ký hiệu. Nhưng cái giá là thời gian Map của $k^2$ khối biến mất, nên "so với 3" ở `s05-08` mất mốc. Biểu đồ tải đề xuất lần trước cũng bị bỏ. |
| Gộp hai trang đánh giá thành `s05-05`, thêm cột một tỷ trang và hàng "chọn $k$" | Đã làm | Tốt. Còn thiếu dòng "Giả sử $B_{\max}$, $B_{\text{buf}}$", nên phép chọn $k$ không kiểm được. |
| `s05-05`: cột "Mạch 4", hàng "Phép toán", tốt nhất/xấu nhất cho $H$ | Không làm, hoặc chỉ ẩn trong cận của $q$ | Cận $n\le q\le\min(kn,n+m)$ có mặt, nhưng không nói khi nào đạt mỗi cận. Không có số phép toán cho cải tiến 1. |
| `s05-06`: câu lý do; vế bộ nhớ thành nhãn hình | Đã làm | Tốt. Định nghĩa "các khối có đích trong $V_a$" đi ngay trước "cộng xong tại chỗ" nên lý do hiện ra. |
| `s05-07`: viền các dòng khác, "thay $r_{b-1}$" | Đã làm | Tốt. Hàm con có tên (MAP-HÀNG-KHỐI) chưa được tách, và cũng chưa được ghi là ngoại lệ. |
| `s05-08`: bộ lớp có tác vụ 2, nhãn cột nối với $z_a$ | Đã làm | Tốt. Chỉ còn thiếu giá trị trong ngăn $r$ ("r₁: 1/4, 1/4"). |
| `s05-09`: bất biến, phép toán, bỏ dòng một tỷ trang | Đã làm | Bất biến tốt. Thiếu "cách giữ". Hàng thời gian Map **viết sai** (xem D). |
| `s05-10`: thống nhất Combine, cột $I$, cột một tỷ trang | Làm phần lớn | Bảng đã thống nhất "có Combine", nhưng hình lại thêm thanh "không Combine", thành bốn thanh cho "ba cách". Cột "Một tỷ trang" trộn hai tiêu chí: bộ nhớ ở dòng 1, $H$ ở dòng 2–3. |
| `s05-10`: câu hỏi của mạch ở đầu trang | Bị bỏ có chủ ý | Vì vậy câu hỏi của mạch không còn ở trang nào. Nên đặt nó vào lead `s05-00` (xem D). |
| `s05-11`: gợi ý bớt lộ lời giải | Không làm | Gợi ý vẫn nói thẳng "C không có bản ghi trong khối nào". |

---

## C. Kiểm trình tự trình bày (NT-DSFA-14)

Mạch 5 chỉ gồm hai cải tiến, nên quy tắc chỉ đòi vòng rút gọn: ý tưởng, mã giả, độ phức tạp. Storyboard đi quá mức đó (thêm chạy tay, tính đúng) và đã ghi rõ là ngoại lệ có chủ ý. Ứng dụng không xuất hiện, đúng quy tắc "một lần ở mạch 1".

| Bước | Cải tiến 1 ($k^2$ khối) | Cải tiến 2 (hàng khối) | Chỗ lệch |
|---|---|---|---|
| Giới hạn mở cải tiến | lead `s05-00` (kế thừa `s04-10`) | chỉ có trong hình trái ở `s05-06` và nhãn "8 cặp" ở `s05-04` | **Lệch:** giới hạn mở cải tiến 2 ("mỗi trang nhận $k$ tổng bộ phận, chỉ gặp nhau ở Reduce") không được nói bằng chữ ở đâu. Câu cuối của trang đánh giá cũ đã bị bỏ khi gộp. |
| Ý tưởng | `s05-01` | `s05-06` | Đạt. |
| Mã giả đủ bước, hàm con có tên, có lời gọi | `s05-02` | `s05-07` | `s05-02`: MAP-KHỐI được gọi không kèm đối số; $L$ dùng ở dòng 1 nhưng không có trong "Đầu vào" (ghi chú TL 03.26 có $L$); thiếu "▷ hoàn tất". `s05-07`: **thân Map không phải hàm con có tên**, chưa ghi ngoại lệ (mục "Quyết định" chỉ nói về $L$). |
| Chạy tay ngay sau mã giả, số và hình hiện dần | `s05-03` (chỉ bảng), `s05-04` (bảng và hình) | `s05-08` (bảng và hình) | Đạt phần lớn. `s05-03` hiện dần mà không có hình. Chấp nhận được vì đây là bước lập dữ liệu (có phương án nhẹ ở D). |
| Cài đặt | — | — | Đúng quy tắc: cải tiến không có trang cài đặt. |
| Đánh giá: tính đúng, bất biến và cách giữ | `s05-05` (một dòng) | `s05-09` (bất biến) | **Thiếu cách giữ** bất biến ở `s05-09`. Ở `s05-05`, câu tính đúng không quy về kết quả của mạch 4: "mỗi khóa nhận đúng các cặp như mạch 4". |
| Đánh giá: thời gian, bộ nhớ | `s05-05`: bộ nhớ, $I$, $H$ | `s05-09`: $H$, phép toán, thời gian Map | **Lệch:** cải tiến 1 không có số phép toán và không có thời gian Map, nên hai cải tiến không đối xứng và `s05-08` mất mốc so sánh. Hàng thời gian Map ở `s05-09` viết sai. |
| Đánh giá: tốt nhất, xấu nhất, trung bình | chỉ ẩn trong cận của $q$ | không có | **Thiếu.** $H$ của $k^2$ khối: tốt nhất $12n$ khi mỗi đích chỉ nhận cạnh từ một khối của hàng; xấu nhất $12kn$ khi nhận từ đủ $k$ khối. Thời gian Map: tốt nhất khi các khối (hay các hàng) có số cạnh bằng nhau; xấu nhất khi một khối (hay một hàng) gánh gần hết cạnh. Trường hợp trung bình phụ thuộc cấu trúc đồ thị; chỉ cần một câu nói điều này. |
| Cải tiến tiếp, lặp lại từ ý tưởng | `s05-05` → `s05-06` | | Đạt về thứ tự; thiếu câu nối (xem hàng đầu). |
| So sánh, trả lời câu hỏi của mạch | `s05-10` | | Đạt về vị trí. Câu hỏi của mạch chưa được đặt ra ở đâu. |
| Bài tập cuối mạch | `s05-11` | | Đạt. Chỉ có bài cho cải tiến 1; ghi chú cũng chỉ có bài về biểu diễn khối. |

---

## D. Góp ý theo trang (xếp theo mức ưu tiên trong từng trang)

### `s05-00`
- Đổi lead thành câu hỏi của mạch và bỏ phần đáp án: "Một tác vụ cần mười sáu tỷ byte, máy chỉ cấp bốn tỷ: chia việc thế nào để mỗi tác vụ chỉ giữ một phần?" Độ dài gần như cũ.
- Cho `s05-10` mở dòng "Kết luận:" bằng chính cụm trả lời: "Chia theo hàng khối, $k=5$: …". Như vậy câu hỏi và câu trả lời khớp nhau mà không phải thêm dòng câu hỏi vào `s05-10`.

### `s05-01`
- **Sửa nhãn hình.** Thay "z₁: 1/8 + 1/4" bằng "A: 1/8 + 1/4". Kéo hai đường dẫn từ nhãn tới ô $\tfrac12$ (cột B, thuộc $M_{11}$) và ô $1$ (cột C, thuộc $M_{12}$). Thêm nhãn trên đầu cột: "r = 1/4 mỗi trang".
- **Cho thấy lý do chia hai chiều ngay trên lưới, không thêm nửa hình.** Tô nhạt cả cột khối trái ($M_{11}$ và $M_{21}$), nhãn "dải dọc: tổng 4 trang". Giữ $M_{21}$ viền đậm với nhãn "khối: tổng C, D". Sinh viên thấy cùng các cột nguồn A, B: dải dọc cần tổng của bốn trang, còn khối chỉ cần tổng của hai trang. Các nhãn ≤ 5 âm tiết, không tốn số đếm.

### `s05-02`
- "Đầu vào": thêm $L$ (dùng cho tổng nút cụt), như TL 03.26.
- Dòng 4: viết lời gọi đầy đủ `tác vụ (a,b): MAP-KHỐI(a,b,M_ab,r_b)` (khoảng 37 ký tự).
- Dòng 6: `Reduce: REDUCE-HOÀN-TẤT  ▷ hoàn tất` (39 ký tự).
- MAP-KHỐI: bỏ dòng "▷ phát cặp" đứng riêng. Viết gọn dòng 1 thành `1 nếu a=b: phát (i,0), i∈V_a ▷ phát cặp` (khoảng 37 ký tự).
- "Việc của sinh viên": đổi thành "vì sao mỗi trang cần *đúng một* cặp khởi tạo, và khối chéo bảo đảm điều đó thế nào". Phát ở mọi khối của hàng thì kết quả vẫn đúng, chỉ làm $H$ tăng. Câu hỏi hiện tại dễ dẫn tới câu trả lời "để đúng".

### `s05-03`
- Lời giải: thay "ghi 1 thì B được $\tfrac7{20}$ thay $\tfrac{13}{60}$" bằng "ghi 1 thì A gửi B gấp ba phần đúng". Câu này tự kiểm được ngay tại trang. Chuyển $\tfrac7{20}$ và $\tfrac{13}{60}$ sang ghi chú diễn giả của `s05-04`.
- Tùy chọn, ưu tiên thấp: thêm một lưới $2\times2$ thu nhỏ, mỗi fragment tô viền khối đang lập. Làm vậy trang thành trang có hình, trần 30 với số đếm đang 39, nên phải bỏ cột "Cạnh", vì hình đã chỉ ra cạnh. Nếu không đủ chỗ thì giữ nguyên.

### `s05-04`
- **Hình `khoi-bon-trang-run-*`:**
  - lớp 0 vẽ sẵn bốn hộp Reduce "A", "B", "C", "D" ở bên phải, để mỗi thẻ cặp có đích nhìn thấy;
  - lớp 5 ghi trong mỗi hộp "z → điểm mới": A "3/8 → 7/20"; B, C, D "5/24 → 13/60";
  - lớp 5 thêm nhãn "mỗi trang 2 thẻ" cạnh nhãn "8 cặp".

  Chính nhãn này nêu giới hạn mở cải tiến 2.
- Dòng chữ cuối: "… 8 cặp tới Reduce" đổi thành "… 8 cặp $=k\cdot n$: mỗi trang $k$ phần". Số đếm từ 15 lên khoảng 19, dưới trần 30.

### `s05-05`
- **Đưa giả thiết bộ nhớ vào ô bảng** (ô chỉ có số và KaTeX gần như không tính số đếm). Hàng "chọn $k$", cột một tỷ trang ghi: "$B_{\max}=4\cdot10^9$, $B_{\text{buf}}=10^8$: $k\ge4{,}1$, $k=5$, $B_{\text{task}}=3{,}3\cdot10^9$".
- Ô công thức của $S_{\text{blocks}}$: "$8R+4m$, $R\le\min(kn,m)$". Hệ số 8 và 4 để ở ghi chú diễn giả.
- Ô $H$ cột bốn trang: "96 ($q=8=kn$)". Sinh viên thấy cận trên đã đạt.
- Câu tính đúng: thêm vế "…: mỗi khóa nhận các cặp như mạch 4". Thêm 6 từ, từ 45 lên khoảng 51; bù bằng cách rút "R: số bản ghi khối" thành "$R$: số bản ghi" ở ô công thức.
- Nit: tiêu đề "Tính đúng:" che mất phần lớn nội dung của trang (chi phí, chọn $k$). Nếu biểu thức trần 50 của `deck_lint.py` nhận "Tính đúng và chi phí:", nên đổi.

### `s05-06`
- Hình trái thêm nhãn "A: 2 phần" cạnh hai mũi tên; hình phải "A: 1 phần". Như vậy giới hạn và cách sửa nằm cạnh nhau.

### `s05-07`
- Hoặc tách thân Map thành MAP-HÀNG-KHỐI(a, các khối $M_{a\cdot}$, r) và gọi nó ở dòng 3, hoặc ghi rõ ở "Quyết định" và mục 12 rằng không tách là ngoại lệ có chủ ý, theo TL 03.28 và hàm `mot_vong_theo_hang_khoi`. Tách thì phải sửa cả ghi chú và gói mã. Tôi khuyên chọn cách ghi ngoại lệ.
- Chuyển "▷ gộp" từ dòng 5 sang dòng 7, nơi phép cộng thực sự xảy ra.

### `s05-08`
- Ngăn $r$ ghi giá trị: "r₁: 1/4, 1/4", rồi "r₂: 1/4, 1/4".
- Dòng cuối: "hàng nặng nhất 4 cạnh (so với 3)" đổi thành "hàng khối nặng nhất 4 cạnh, khối nặng nhất 3". Thêm khoảng 3 từ, 27 lên 30, chạm trần. Nếu `deck_lint.py` đo vượt, đưa "3" thành nhãn hình cạnh khối $M_{21}$ mờ.
- Tùy chọn: cho tác vụ 2 hiện ở một fragment riêng, sau lời nhắc "tính trước hai cặp của tác vụ 2". Như vậy câu hỏi sau Ví dụ 03.16 thành bài tập cho cải tiến 2 mà không thêm trang.

### `s05-09` (sửa bắt buộc)
- **Hàng "thời gian Map | khối nặng nhất của hàng" sai.** Ghi chú (MĐ 03.29(d)) dùng $\max_a\sum_bm_{ab}$, tức tổng cạnh của hàng khối nặng nhất. Sửa thành "hàng khối nặng nhất (tổng cạnh)". Viết như hiện nay thì sinh viên tính ra 2 cạnh cho hàng 1, mâu thuẫn với "4 cạnh" ở `s05-08`.
- **Thêm cách giữ bất biến**, gộp vào dòng hiện có để không vượt trần: "**Bất biến:** sau khi đọc $r_1,\ldots,r_b$, $z_i$ gồm phần từ nguồn trong $V_1\cup\dots\cup V_b$; đọc $M_{ab}$ thêm đúng phần từ $V_b$, mỗi cạnh một lần." Từ 43 lên khoảng 48, dưới trần 50.
- Ô "phép toán $3n+m$": đặt nhãn nhỏ trong ghi chú diễn giả hoặc trong ô, "dòng 1, 4, 8: $n$; dòng 7: $m$", để nối listing với độ phức tạp.

### `s05-10`
- **Hình `h-ba-cach-slide.svg`:**
  - bỏ thanh "MapReduce, không Combine" để khớp với "ba cách", hoặc thêm dòng đó vào bảng;
  - thanh MapReduce gạch chéo, nhãn "không vừa bộ nhớ": cách này bị loại vì bộ nhớ, trước khi xét $H$.
- **Chuyển vị bảng:** các dòng là đại lượng, các cột là ba cách. Có chỗ thêm ba dòng mà vẫn dưới trần 60 (hiện 31):
  - "Phép toán": $O(n+m)$, $O(n+m)$, $3n+m$. Bù phần độ phức tạp còn thiếu của cải tiến 1.
  - "Tác vụ nặng nhất": "phần $L$ nặng nhất", "khối nặng nhất", "hàng khối nặng nhất". Ý "ít song song hơn" trong Kết luận nhờ đó có căn cứ.
  - "Bốn trang, $I$; $H$": 112; 96 · 152; 96 · 152; 48. Hàng này cho thấy $k^2$ khối chưa giảm $H$, còn hàng khối giảm một nửa, và nối bảng công thức với ví dụ của mạch.
- **Cột hay dòng "Một tỷ trang" ghi cùng một tiêu chí cho cả ba:** "không vừa", "vừa; $H\le6\cdot10^{10}$", "vừa; $H=1{,}2\cdot10^{10}$", kèm số tác vụ 25 và 5.
- **Lưu ý khi giảng về $I$:** trên bốn trang, $P_{\text{Map}}=k=2$, nên phần véc-tơ của $I$ như nhau (64 byte) ở cả ba cách. Mức chênh 152 so với 112 đến từ $S_{\text{blocks}}>S_{\text{adj}}$ (bản ghi khối lặp nguồn), không phải từ "đọc $r_b$ $k$ lần". Ghi chú diễn giả nên nói rõ để sinh viên không gán nhầm nguyên nhân.

### `s05-11`
- Gợi ý đổi thành câu hỏi: "**Gợi ý:** C có đích nào không? Bậc trong bản ghi lấy trên đồ thị nào?"

---

## E. Ngân sách trang (NT-DSFA-16)

Không đề xuất thêm trang nào. Mọi sửa đổi nằm trong 12 trang hiện có. Các hình đề xuất chỉ là nhãn hoặc lớp thêm vào hai bộ `-run-k` và hai hình tĩnh đã có; lưới thu nhỏ ở `s05-03` là tùy chọn. Phần giảng giữ 70/72. Các chỗ chạm trần sau khi sửa:
- `s05-05` khoảng 50/50, nhờ bù bằng ô bảng;
- `s05-08` khoảng 30/30;
- `s05-09` khoảng 48/50.

Người viết deck cần đo lại bằng `deck_lint.py`.

---

## F. Kiểm số liệu

Tôi đã tính lại các số sau và chúng khớp ghi chú:
- số cạnh mỗi khối 2, 2, 3, 1;
- bảy bản ghi;
- các cặp sau Combine ở `s05-04`;
- $\tfrac5{24}\to\tfrac{13}{60}$; $\tfrac7{20}$ khi ghi bậc 1;
- $S_{\text{blocks}}=88$, $I=152$, $H=96$;
- $k=5$, $B_{\text{task}}=3{,}3\cdot10^9$, $S_{\text{blocks}}\le8\cdot10^{10}$, $I\le1{,}2\cdot10^{11}$, $H\le6\cdot10^{10}$;
- ở `s05-08`: $\tfrac38$, $\tfrac5{24}$, $H=48$, 4 cạnh so với 3;
- $3n+m$; $H=1{,}2\cdot10^{10}$; $1{,}32\cdot10^{11}$; $16n=1{,}6\cdot10^{10}$.

Chỗ sai và lệch:
1. "khối nặng nhất của hàng" ở `s05-09` (sai so với MĐ 03.29(d));
2. nhãn "z₁" ở `s05-01` (đúng ra là $z_{\mathrm A}$);
3. hình `s05-10` có bốn thanh trong khi bảng có ba cách.

---

## G. Chấm điểm

- **Ý đồ của mạch (8,0):** vấn đề có số ngay ở điểm vào mạch. Nhưng câu hỏi của mạch không được đặt thành câu hỏi, và lý do chia hai chiều dựa vào `s04-10`.
- **Hiểu trực quan thuật toán (8,5):** các bước của cả hai thuật toán kể lại được nhờ listing đủ bước và hai bộ hình chồng lớp. Phần kể lại chưa trọn ở thời gian Map, nơi `s05-09` dẫn tới kể sai, và ở cách giữ bất biến.
- **Mạch dẫn dắt (8,5):** chuỗi giới hạn → cải tiến → so sánh chặt. Thiếu câu nêu giới hạn mở cải tiến 2.
- **Trực quan hóa (8,0):** ba trong bốn trang chạy tay đã có hình hiện dần, lưới có ô số. Hình `s05-10` lệch với bảng; `s05-04` chưa có hộp Reduce từ đầu và chưa có điểm mới.
- **Liên kết ví dụ–toán (8,0):** $z_a$ đã có dòng thay số (`s05-08`). Ý 3 chưa làm đủ: chưa kiểm được $B_{\max}$, $B_{\text{buf}}$ và hệ số của $S_{\text{blocks}}$; nhãn $z_1$ sai đối tượng; chưa đặt số bốn trang của ba cách cạnh nhau.
- **Cân bằng trực giác–chứng minh (8,0):** đã có bất biến nhưng chưa có cách giữ; chưa có tốt nhất/xấu nhất.
- **Từ lý thuyết đến thuật toán (8,5):** công thức $z_a=\sum_bM_{ab}r_b$ dẫn thẳng tới hai listing, và nhãn "sau M₁₁+M₁₂" đã nối listing với công thức. Còn thiếu hàm con có tên ở `s05-07` và lời gọi có đối số ở `s05-02`.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,0 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 8,5 |
