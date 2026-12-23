# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Chia khối và gộp theo hàng khối", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `8954d7a` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach5-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét storyboard mạch 5 "Chia khối và gộp theo hàng khối", Bài 03 (vòng 3)

Báo cáo viết tắt mã trang `lec03-s05-xx` thành `s05-xx`. Tôi đã đọc `storyboard-mach.md`, `nhan-xet-truoc.md`, `storyboard-chung.md` và §4.4–§5.2 của `ghi-chu.md`.

**Tóm tắt.** Phần lớn đề xuất của vòng trước đã được làm, và làm tốt:
- `s05-01` đã có nhãn "A: 1/8 + 1/4", có $r=1/4$ và có phần so dải dọc với khối.
- `s05-02` gọi hàm con có đủ đối số.
- `s05-03` có lưới hiện dần.
- `s05-04` có hộp Reduce và dòng "$k\cdot n$".
- `s05-08` ghi giá trị trong ngăn $r$, so tác vụ nặng nhất của hai cách, cho tác vụ 2 hiện ở fragment riêng.
- `s05-09` đã sửa thời gian Map và có cách giữ bất biến.
- `s05-10` đã chuyển vị bảng, bỏ thanh "không Combine", và Kết luận mở bằng cách chia.

Còn năm chỗ cần sửa trước hết:
1. **`s05-05`: phép chọn $k$ vẫn không kiểm được.** Trang thiếu $B_{\text{buf}}=10^8$ và bước $k\ge4{,}1$. Ký hiệu $R$ chưa được định nghĩa bằng chữ. Tiêu đề cột "$k=5$" dùng $k=5$ trước hàng "chọn $k$".
2. **`s05-03`: nhãn phương án (A), (B), (C) trùng tên trang A, B, C.** "Lời giải: (C)" đọc như "trang C". Thêm nữa, lớp 1 của hình đã hiện bậc 3 của A, tức lộ đáp án ngay lượt bấm đầu.
3. **`s05-00`: câu hỏi của mạch vẫn chưa được đặt thành câu hỏi**, và lead vẫn nói luôn đáp án.
4. **Tốt nhất và xấu nhất chưa có trên mặt trang nào** (NT-DSFA-14 bước 8). Đó là khi nào $q=n$, khi nào $q=kn$, và khoảng của tác vụ nặng nhất.
5. **`s05-10`: Kết luận chưa nói vì sao chọn hàng khối thay cho $k^2$ khối.** Cả hai cách đều vừa bộ nhớ; chỗ khác là $H$ nhỏ hơn $k$ lần.

---

## A. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" và hình dự kiến của `s05-00` … `s05-11`.)*

### 1. Ý đồ của phần này

Ở mạch trước, một tác vụ cần mười sáu tỷ byte, trong khi máy, theo giả sử, chỉ có bốn tỷ. Vì vậy phải chia trang thành đoạn để mỗi tác vụ chỉ giữ một phần (`s05-00`). Phần này đi qua hai cách:
- cắt ma trận theo cả nguồn lẫn đích thành $k^2$ khối, để bộ nhớ mỗi tác vụ chia cho $k$ (`s05-01` … `s05-05`);
- giao cả một hàng khối cho một tác vụ, để mỗi trang chỉ gửi một cặp tới Reduce (`s05-06` … `s05-09`).

Cuối cùng ba cách được đặt cạnh nhau, và cách hàng khối với $k=5$ được chọn cho một tỷ trang (`s05-10`).

Chỗ chưa trọn:
- **Mười sáu tỷ gồm những gì:** rút ra được, nhưng muộn. Sinh viên phải chờ tới chú giải "(1) $r_b$ và tổng" của $B_{\text{task}}=16n/k+B_{\text{buf}}$ ở `s05-05` rồi tự thay $k=1$. Ở `s05-00` con số này đứng trơ.
- **Câu hỏi "chia việc thế nào để mỗi tác vụ chỉ giữ một phần?"** không trang nào viết ra. Vì vậy sinh viên không nhận ra `s05-10` là trang trả lời.

### 2. Các thuật toán

**(a) Một vòng theo khối, $k^2$ khối (`s05-01` … `s05-05`)**

- **Ý tưởng trong một câu:** chia trang thành $k$ đoạn. Mỗi khối gồm các cạnh từ một đoạn nguồn tới một đoạn đích và là một tác vụ. Tác vụ đó chỉ cần điểm của đoạn nguồn và tổng của đoạn đích.
- **Các bước, kể bằng lời:**
  1. Tính tổng điểm của các nút cụt và phần chung.
  2. Mỗi khối $(a,b)$ là một tác vụ Map, nhận khối và đoạn điểm $r_b$.
  3. Khối nằm trên đường chéo phát thêm một cặp "0" cho mỗi trang của đoạn.
  4. Với mỗi nguồn trong khối, tác vụ chia điểm của nó cho bậc ra *trên toàn đồ thị*, rồi gửi phần đó tới từng đích của nó trong khối.
  5. Combine cộng các phần cùng đích.
  6. Reduce của mỗi trang cộng các phần, nhân với $\beta$ rồi cộng phần chung.

  Trên bốn trang, $k=2$:
  - lập bốn khối với bảy bản ghi (`s05-03`);
  - mỗi khối gửi hai cặp;
  - B nhận $\tfrac1{12}$ và $\tfrac18$, ra $\tfrac{13}{60}$;
  - tổng cộng 8 cặp, tức $k\cdot n$: mỗi trang $k$ phần (`s05-04`).
- **Vì sao giải được vấn đề:** hình `s05-01` cho thấy dải dọc phải giữ tổng của cả bốn trang, còn khối $M_{21}$ chỉ giữ tổng của C, D. Câu "bộ nhớ chia $k$" và công thức $16n/k$ (`s05-05`) khép lại lập luận. Kể lại được.
- **Khác cách trước ở đâu:**
  - có $k^2$ tác vụ;
  - cặp khởi tạo chỉ phát ở khối chéo;
  - đích giới hạn trong $V_a$;
  - mỗi $r_b$ bị đọc $k$ lần.
- **Chỗ chưa kể lại được:**
  - **Vì sao $k=5$ và $3{,}3\cdot10^9$:** không rút ra được từ trang chiếu (`s05-05`). Trang có $B_{\max}$ nhưng thiếu $B_{\text{buf}}=10^8$ và bước $k\ge4{,}1$.
  - **Vì sao "chỉ khối chéo" bảo đảm *đúng một* cặp khởi tạo mỗi trang:** rút ra được một phần (`s05-02`, `s05-05`). Định nghĩa ở `s05-01` không nói các đoạn *rời nhau*, nên sinh viên không có căn cứ cho "mỗi trang thuộc đúng một khối chéo" và "mỗi cạnh một khối".

**(b) Một vòng theo hàng khối (`s05-06` … `s05-09`)**

- **Ý tưởng trong một câu:** giao cả hàng khối $a$ cho một tác vụ. Tác vụ giữ các tổng của đoạn đích suốt thời gian chạy, đọc lần lượt từng đoạn điểm cùng khối tương ứng, cộng dồn tại chỗ rồi tự hoàn tất.
- **Các bước, kể bằng lời:**
  1. Tính tổng nút cụt và phần chung.
  2. Mỗi hàng khối có một tác vụ; các tổng bắt đầu bằng 0.
  3. Tác vụ đọc $r_1$ cùng khối đầu và cộng phần điểm vào tổng. Sau đó $r_2$ thay chỗ $r_1$, cứ thế tới hết hàng.
  4. Tác vụ phát "$\beta\cdot$tổng $+$ phần chung" cho mỗi trang của đoạn.
  5. Reduce chỉ ghép các cặp.

  Trên bốn trang, $z_{\mathrm A}$ đi từ $\tfrac18$ lên $\tfrac38$ và $z_{\mathrm B}$ từ $\tfrac1{12}$ lên $\tfrac5{24}$. Tác vụ 1 phát $\tfrac7{20}$ và $\tfrac{13}{60}$; tác vụ 2 phát hai lần $\tfrac{13}{60}$. Tổng cộng 4 cặp, $H$ giảm từ 96 xuống 48 byte. Tác vụ nặng nhất có 4 cạnh, so với 3 của cách khối (`s05-08`).
- **Vì sao giải được vấn đề:** các khối cùng hàng có chung đoạn đích, nên cộng xong được ngay trong tác vụ. Bộ nhớ vẫn $16n/k$ vì mỗi lúc chỉ giữ một $r_b$ (hình `s05-06`). Kể lại được.
- **Khác cách (a) ở đâu:**
  - $k$ tác vụ thay cho $k^2$;
  - Combine thành thừa;
  - bước hoàn tất chuyển vào Map;
  - Reduce chỉ ghép;
  - tác vụ nặng hơn, nên ít song song hơn (`s05-08`, `s05-09`, `s05-10`).

  Kể lại được.
- **Bất biến:** sau khi đọc $r_1,\ldots,r_b$, tổng đã gồm phần từ mọi nguồn trong các đoạn đầu; đọc $M_{ab}$ thêm đúng phần từ đoạn $b$, mỗi cạnh một lần. Kể lại được. Chỉ còn thiếu bước khởi đầu ($b=0$: tổng bằng 0), và sinh viên tự ghép được với dòng 4 của listing.

**(c) MapReduce có Combine của mạch 4** (chỉ có trong bảng `s05-10`): mỗi tác vụ cần $16n$, nên không vừa với một tỷ trang. Kể lại được.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $z_a=\sum_bM_{ab}r_b$ (`s05-01`) | Hàng là đích, cột là nguồn. Tổng của A bằng phần từ B ($\tfrac12\cdot\tfrac14=\tfrac18$) cộng phần từ C ($1\cdot\tfrac14=\tfrac14$). Hai số hạng lấy từ hai khối của hàng 1. | Kể lại được. Nhãn chưa ghi số hạng nào thuộc khối nào ($M_{11}$, $M_{12}$); sinh viên phải tự nhận ra B ∈ $V_1$, C ∈ $V_2$. |
| $r_j/d_j$, $d_j$ toàn cục (`s05-02`, `s05-03`) | Nguồn chia điểm theo bậc trên cả đồ thị; nếu ghi bậc trong khối thì A gửi B gấp ba. | Kể lại được. |
| $\beta z_i+c$ (`s05-02`, `s05-04`) | Thay số: $\tfrac45\cdot\tfrac5{24}+\tfrac1{20}=\tfrac{13}{60}$. | Kể lại được. $\delta=0$ không có trên trang, nên bước *tổng nút cụt* không hiện trong chạy tay. |
| $B_{\text{task}}=16n/k+B_{\text{buf}}$ (`s05-05`) | (1) đoạn điểm và các tổng, (2) đệm. | Kể lại được về cấu trúc. Hệ số 16 bằng $2\times8$ byte: rút ra được một phần, nhờ mạch 4. |
| $S_{\text{blocks}}=8R+4m$ (`s05-05`) | Dung lượng biểu diễn khối; 88 trên bốn trang. | **$R$ là gì: không rút ra được từ trang chiếu (`s05-05`).** Trang chỉ có "$R\le\min(kn,m)$". Cũng không ai nối $R=7$ với bảy bản ghi đếm ở `s05-03`. |
| $I=S_{\text{blocks}}+8kn$ (`s05-05`) | Đọc mọi khối một lần, cộng mỗi đoạn điểm bị đọc $k$ lần (dòng "Trực quan."). | Kể lại được. |
| $H=12q$, $n\le q\le\min(kn,n+m)$ (`s05-05`) | Mỗi cặp 12 byte; bốn trang $q=8=kn$, tức chạm cận trên. | **Khi nào $q=n$ (tốt nhất): không rút ra được từ trang chiếu (`s05-05`, `s05-04`).** |
| $16n/k+B_{\text{buf}}\le B_{\max}$ (`s05-05`) | Chọn $k$ để tác vụ vừa máy. | **$B_{\text{buf}}=10^8$, $k\ge4{,}1$ và $3{,}3\cdot10^9$: không rút ra được từ trang chiếu (`s05-05`).** |
| Bất biến, $z_i=(M_0r)_i$ khi $b=k$ (`s05-09`) | Như mục 2(b). | Kể lại được. |
| $H=12n$; $3n+m$ (`s05-09`) | Mỗi trang một cặp; số phép toán mỗi vòng. | Cách đếm $3n+m$ từ listing: rút ra được một phần (`s05-09`). |
| Bảng `s05-10` | Đặt ba cách cạnh nhau trên số tác vụ, bộ nhớ, $I$, $H$, phép toán, tác vụ nặng nhất, bốn trang, một tỷ trang. | Kể lại được. Lý do chọn hàng khối chỉ đọc ra từ hàng $H$, không có trong Kết luận. |

**Kết luận phần kể lại.** Cả hai thuật toán kể lại được trọn về ý tưởng, các bước và cách chạy trên bốn trang. Các chỗ hỏng nay gom về một trang, `s05-05` ($R$, $B_{\text{buf}}$, $k$, khi nào $q=n$). Ngoài ra còn câu hỏi của mạch ở `s05-00` và chữ "rời nhau" ở `s05-01`.

---

## B. Đề xuất lần trước: đã thực hiện đến đâu

| Đề xuất (nhận xét trước) | Trạng thái | Đánh giá |
|---|---|---|
| `s05-00`: lead thành câu hỏi của mạch, bỏ đáp án | **Không làm** | Lead vẫn khẳng định và vẫn nói "chia trang thành đoạn". |
| `s05-10`: Kết luận mở bằng cụm trả lời | Đã làm | Tốt. Nhưng vì câu hỏi chưa được đặt ra nên câu trả lời chưa có đối ứng. |
| `s05-01`: nhãn "A: 1/8 + 1/4", đường dẫn tới hai ô, "r = 1/4 mỗi trang" | Đã làm | Tốt. Dòng thay số của $z_a$ nay nằm ngay trên hình. |
| `s05-01`: dải dọc tô nhạt so với khối $M_{21}$ | Đã làm | Tốt về ý. Nhưng hình nay mang hai nhãn gần trùng cho $M_{21}$ ("đọc r₁, tổng C, D" và "khối: tổng C, D") và tổng cộng chín nhãn, quá tải (xem D). |
| `s05-02`: $L$ ở Đầu vào; lời gọi MAP-KHỐI đủ đối số; "▷ hoàn tất" | Đã làm | Tốt. |
| `s05-02`: bỏ dòng "▷ phát cặp" đứng riêng | **Không làm** | Vẫn lơ lửng, không rõ áp cho dòng nào. |
| `s05-02`: việc của sinh viên "đúng một cặp khởi tạo" | Đã làm | Tốt. |
| `s05-03`: lời giải nói bằng lời, số xuống ghi chú diễn giả | Đã làm | Tốt. "A gửi B gấp ba" tự kiểm được ngay tại trang. |
| `s05-03`: lưới thu nhỏ hiện dần, bỏ cột Cạnh | Đã làm, vượt đề xuất | Bộ `lap-khoi-run` thay bảng hẳn (NT30). Lỗi mới: lớp 1 lộ đáp án; nhãn phương án trùng tên trang. |
| `s05-04`: hộp Reduce từ lớp 0, nhãn lớp 5, dòng $k\cdot n$ | Đã làm | Tốt. Giới hạn mở cải tiến 2 nay có chữ: "mỗi trang $k$ phần". |
| `s05-05`: $B_{\max}$, $B_{\text{buf}}$, $k\ge4{,}1$ vào ô bảng | **Làm một nửa** | Có $B_{\max}$, thiếu $B_{\text{buf}}$ và $k\ge4{,}1$. |
| `s05-05`: $R\le\min(kn,m)$; "$q=8=kn$"; câu tính đúng nối MapReduce | Đã làm | Tốt. Nhưng chữ "$R$: số bản ghi" đã đề xuất không lên mặt trang, nên $R$ vẫn chưa định nghĩa. |
| `s05-05`: đổi tiêu đề nếu `deck_lint.py` cho phép | Giữ, có lý do (C2, #69) | Chấp nhận. |
| `s05-06`: nhãn "A: 2 phần" / "A: 1 phần" | Làm tương đương | Hai mũi tên so với một mũi tên. Đủ dùng. |
| `s05-07`: ghi ngoại lệ không tách MAP-HÀNG-KHỐI; "▷ gộp" ở dòng 7 | Đã làm | Tốt. |
| `s05-08`: giá trị trong ngăn $r$; "4 cạnh, khối 3"; tác vụ 2 ở fragment riêng | Đã làm | Tốt. |
| `s05-09`: sửa hàng thời gian Map; cách giữ bất biến | Đã làm | Tốt. Đây là lỗi nặng nhất của vòng trước, nay đã hết. |
| `s05-09`: nối $3n+m$ với các dòng listing | **Không làm** | Có cách làm không tốn số đếm (xem D). |
| `s05-10`: bỏ thanh không Combine, gạch chéo, chuyển vị, thêm ba hàng | Đã làm | Tốt. Riêng hàng "phép toán" ghi $O(n+m)$ cho cả ba cách, nên không phân biệt được gì. |
| `s05-10`: một tỷ trang cùng một tiêu chí | Làm phần lớn | Ô MapReduce ghi "không vừa bộ nhớ", trùng nhãn hình (NT30). |
| `s05-11`: gợi ý dạng câu hỏi | **Không làm** | Gợi ý vẫn nói thẳng "C không có bản ghi trong khối nào". |

---

## C. Kiểm trình tự trình bày (NT-DSFA-14)

Mạch 5 là hai cải tiến, nên quy tắc chỉ đòi vòng rút gọn. Storyboard đi quá mức đó (thêm chạy tay, tính đúng) và đã ghi là ngoại lệ có chủ ý. Không có trang ứng dụng, đúng quy tắc "ứng dụng một lần ở mạch 1".

| Bước | Cải tiến 1 ($k^2$ khối) | Cải tiến 2 (hàng khối) | Chỗ lệch |
|---|---|---|---|
| Giới hạn mở cải tiến | lead `s05-00` | `s05-04` ("mỗi trang $k$ phần"), hình trái `s05-06` | Đạt. `s05-05` chen giữa giới hạn và ý tưởng mới; chấp nhận được vì ô $H$ ở `s05-05` nhắc lại $kn$. |
| Ý tưởng | `s05-01` | `s05-06` | Đạt. `s05-01` thiếu "rời nhau" trong định nghĩa, trong khi tính đúng (`s05-05`) dựa vào nó. |
| Mã giả đủ bước, hàm con có tên, gọi lại | `s05-02` | `s05-07` | Đạt. Không tách hàm con ở `s05-07` là ngoại lệ đã ghi. Còn sót "▷ phát cặp" đứng riêng ở `s05-02`. |
| Chạy tay ngay sau mã giả, số và hình hiện dần | `s05-03`, `s05-04` | `s05-08` | Đạt. `s05-03` lộ đáp án ở lượt bấm 1. `s05-04` không cho thấy bước *tổng nút cụt* ($\delta=0$). |
| Cài đặt | — | — | Đúng quy tắc: cải tiến không có trang cài đặt. |
| Đánh giá: tính đúng, bất biến và cách giữ | `s05-05` | `s05-09` | Đạt. Cải tiến 1 không có vòng lặp nên không cần bất biến; lập luận "mỗi cạnh một khối" thay thế được. Bất biến ở `s05-09` thiếu bước khởi đầu (nit). |
| Đánh giá: thời gian, bộ nhớ | `s05-05`, hàng ở `s05-10` | `s05-09` | Đạt. Thời gian Map của cải tiến 1 chỉ có ở `s05-08` và `s05-10`, chấp nhận được. |
| Đánh giá: tốt nhất, xấu nhất, trung bình | chỉ ẩn trong cận của $q$ | không có | **Lệch, còn từ vòng trước.** Không trang nào nói khi nào $H=12n$, khi nào $H=12kn$, hay khoảng của tác vụ nặng nhất. Trường hợp trung bình không được nhắc. |
| Cải tiến tiếp, lặp lại từ ý tưởng | `s05-05` sang `s05-06` | | Đạt. |
| So sánh và trả lời câu hỏi của mạch | `s05-10` | | Đạt về vị trí. **Lệch về dẫn dắt:** câu hỏi chưa được đặt ra (`s05-00`). Kết luận không nêu lý do chọn hàng khối thay cho $k^2$ khối. |
| Bài tập cuối mạch | `s05-11` | | Đạt. Gợi ý lộ lời giải. |

**Lệch về hình thức storyboard.** Các trang mạch 5 không có trường "Ghi chú diễn giả (tóm tắt, nguồn)" mà §6 của `storyboard-chung.md` yêu cầu. Trong khi đó nhiều quyết định đẩy nội dung xuống ghi chú diễn giả:
- `s05-03` (#65): con số $\tfrac7{20}$;
- `s05-05`: hệ số 8 và 4 của $S_{\text{blocks}}$;
- `s05-10`: nguồn gốc của chênh lệch $I$ giữa 152 và 112.

Không có trường đó thì không kiểm được các nội dung này đã có chỗ hay chưa. Ngoài ra số đếm `s05-02` ghi 22/40 ở trang nhưng 21/40 ở bảng listing §4 của phần chung.

---

## D. Góp ý theo trang (xếp theo mức ưu tiên trong từng trang)

### `s05-00` (ưu tiên 1)
- Đổi lead thành câu hỏi của mạch: "Một tác vụ cần mười sáu tỷ byte, giả sử máy có bốn tỷ: chia việc thế nào để mỗi tác vụ giữ một phần?" Câu này dài 24 âm tiết, ngắn hơn câu hiện tại (25), vẫn giữ "giả sử" (VP18) và khớp đúng câu hỏi ghi ở bảng mạch. `s05-10` đã trả lời bằng "chia theo hàng khối", nên hai đầu mạch khớp nhau mà không thêm dòng nào.

### `s05-01`
- **Định nghĩa:** "Đoạn $V_1,\ldots,V_k$ rời nhau, chia $V$". Thêm 2 từ, bù bằng cách bỏ "các" trong "các cạnh từ $V_b$…" (số đếm khoảng 30/30). "Mỗi cạnh một khối" và "cặp khởi tạo đúng một lần" ở `s05-05` dựa vào chữ này.
- **Bớt nhãn trùng và cho thấy "bộ nhớ chia $k$" bằng số.** Hiện $M_{21}$ có hai nhãn nói cùng một ý. Gộp thành một cặp nhãn đặt song song, mỗi nhãn ≤ 5 âm tiết:
  - dải dọc tô nhạt: "dải dọc: giữ 4 tổng";
  - khối $M_{21}$ viền đậm: "khối: giữ 2 tổng".

  Sinh viên đếm được ngay: cả hai đọc $r_1$ (2 số), nhưng khối chỉ giữ một nửa số tổng. Như vậy hình trả lời luôn "mười sáu tỷ gồm gì" (điểm và tổng) mà không thêm chữ trên mặt trang.
- Gắn hai thẻ nhỏ "từ M₁₁", "từ M₁₂" dưới hai số hạng của nhãn "A: 1/8 + 1/4". Khi đó nhãn này chính là $z_1=M_{11}r_1+M_{12}r_2$ thu về hàng A, và công thức $z_a$ đọc thẳng được từ hình.

### `s05-02`
- Chuyển "▷ phát cặp" lên dòng tiêu đề thủ tục: `MAP-KHỐI(a, b, M_ab, r_b)  ▷ phát cặp` (khoảng 35 ký tự). Cả thủ tục là bước *phát cặp*, nên không còn dòng chú thích mồ côi.

### `s05-03` (ưu tiên 2)
- **Đổi nhãn phương án.** Câu hỏi viết "…bản ghi A ghi bậc nào: 1, 2 hay 3?"; lời giải viết "**Lời giải:** 3, bậc toàn đồ thị; ghi 1: A gửi B gấp ba." Nhãn (A), (B), (C) đặt cạnh trang A, B, C gây đọc nhầm; cách viết mới còn bớt khoảng 2 từ.
- **Giữ đáp án tới fragment 5.** Ở lớp 1–4, ô bậc của mọi bản ghi để trống, viền đậm: "(A, □, [B])". Lớp 5, hiện cùng lời giải, phủ số bậc vào mọi ô trống: 3, 2, 1, 2, 3, 2, 2. Fragment vẫn chỉ thêm. Hiện nay lớp 1 hiện $M_{11}$ với "(A,3,[B])" trước khi sinh viên kịp chọn.
- Sửa "Việc của sinh viên": "trước khi bảng hiện" thành "trước lượt bấm đầu", vì trang không còn bảng.

### `s05-04`
- Dòng dữ kiện: "$r=u$, $\delta=0$, $\beta=\tfrac45$, $c=\tfrac1{20}$". Thêm 1, để bước *tổng nút cụt* của listing có mặt trong chạy tay.
- **Đưa tốt nhất/xấu nhất của $H$ vào chỗ có ví dụ.** Dòng cuối đổi thành "8 cặp $=k\cdot n$, nhiều nhất; ít nhất $n$ khi mọi cạnh trong khối chéo." Ý "mỗi trang 2 thẻ" đã nằm ở nhãn lớp 5 của hình. Số đếm từ 18 lên khoảng 24, dưới trần 30.
- Nit (NT30): bảng "Gửi sau Combine" và thẻ cặp trên hình mang cùng các số. Nên giữ một nơi: bảng làm vết chạy theo hàng, còn thẻ trên hình chỉ ghi đích và dấu "+" mà không ghi lại giá trị, hoặc ngược lại.

### `s05-05` (ưu tiên 1)
- **Hàng "chọn $k$" lên đầu bảng.** Đổi tiêu đề cột thành "tỷ trang, $m=10^{10}$". Ô một tỷ trang ghi toàn KaTeX: "$B_{\max}=4\cdot10^9$, $k\ge4{,}1$: $k=5$, $B_{\text{task}}=3{,}3\cdot10^9$". Ô bảng chỉ tính từ có chữ, nên không tốn số đếm. Như vậy $k=5$ được suy ra trước khi các hàng sau dùng nó.
- **$B_{\text{buf}}$ vào chú giải:** "(1) $r_b$ và tổng · (2) đệm $10^8$". Thêm 1.
- **Định nghĩa $R$:** ô công thức "$8R+4m$, $R$: số bản ghi, $\le\min(kn,m)$". Thêm 3. Cột bốn trang có thể ghi "88 ($R=7$)" để nối với bảy bản ghi đếm ở `s05-03`.
- Bù số đếm: rút câu tính đúng thành "…cặp khởi tạo ở khối chéo: mỗi khóa nhận cặp như MapReduce." Bớt khoảng 5, tổng khoảng 49/50.
- **Đổi "Việc của sinh viên".** "Tính $I$ (152)" hiện đã có đáp án trong bảng. Thay bằng "tính $B_{\text{task}}$, phần véc-tơ của $I$, cận $H$ với $k=10$" (câu tự kiểm tra 2 của ghi chú). Đáp số: $1{,}6\cdot10^9$, $8\cdot10^{10}$, $1{,}2\cdot10^{11}$.

### `s05-06`
- Nit: hai mũi tên bên trái gắn thẻ "từ M₁₁", "từ M₁₂"; mũi tên bên phải gắn "đã cộng". Sinh viên thấy hai phần ở bên trái chính là hai số hạng của "A: 1/8 + 1/4" ở `s05-01`.

### `s05-07`
- Không cần sửa.

### `s05-08`
- Nit: dòng cuối nói rõ số cạnh là thời gian: "tác vụ chạy lâu nhất: 4 cạnh (khối: 3)". Số từ gần như cũ. Hiện ý "số cạnh đo thời gian Map" phải đợi tới `s05-09` mới được nói.

### `s05-09`
- **Nối $3n+m$ với listing mà không tốn số đếm.** Ô phép toán viết bằng KaTeX: $\underbrace{n}_{1}+\underbrace{n}_{4}+\underbrace{m}_{7}+\underbrace{n}_{8}$, chỉ số dưới là số dòng của listing `s05-07`.
- Nit: bước khởi đầu của bất biến ($b=0$: $z_i=0$) để ở ghi chú diễn giả, vì trang đang 50/50.

### `s05-10` (ưu tiên 2)
- **Kết luận nêu cả cái được lẫn cái giá:** "**Kết luận:** chia theo hàng khối, $k=5$: mỗi tác vụ $3{,}3\cdot10^9$ byte, $\tD H$ giảm $k$ lần; đổi lại ít song song hơn." Thêm khoảng 5.
- **Bù số đếm:** ô MapReduce của hàng một tỷ trang thay "không vừa bộ nhớ" (đã là nhãn hình, NT30) bằng KaTeX "$16n>B_{\max}$". Bớt 4 và rõ tiêu chí hơn.
- **Tốt nhất/xấu nhất của tác vụ nặng nhất:** đổi nhãn hàng thành "cạnh của tác vụ nặng nhất"; các ô ghi KaTeX $[m/P_{\text{Map}},\,m]$, $[m/k^2,\,m]$, $[m/k,\,m]$. Cận trái là trường hợp tải chia đều, cận phải là khi một tác vụ gánh mọi cạnh. Hàng $\tD H$ đã có dạng khoảng $12n\le H\le12kn$. Ghi chú diễn giả thêm một câu: trường hợp trung bình phụ thuộc cấu trúc đồ thị và cách chia đoạn. Số đếm khoảng 59/60.
- Có thể bỏ hàng "phép toán", vì ba ô như nhau. Nếu giữ để đủ mục "thời gian", ghi $3n+m$ ở cột hàng khối như vòng trước đề xuất.

### `s05-11`
- Gợi ý đổi thành câu hỏi (lần hai): "**Gợi ý:** C có đích nào không? Bậc trong bản ghi lấy trên đồ thị nào?"

### Toàn mạch
- Thêm trường "Ghi chú diễn giả" cho từng trang, ít nhất ở `s05-03`, `s05-05`, `s05-10`, để kiểm được các nội dung đã đẩy khỏi mặt trang.

---

## E. Ngân sách trang (NT-DSFA-16)

Không đề xuất thêm hay bỏ trang. Phần giảng giữ 71/72. Mọi đề xuất là nhãn hình, ô KaTeX trong bảng hoặc thay chữ có bù. Các trang sẽ chạm trần sau khi sửa:
- `s05-01` khoảng 30/30;
- `s05-05` khoảng 49/50;
- `s05-10` khoảng 59/60.

Người viết deck đo lại bằng `deck_lint.py`.

---

## F. Kiểm số liệu

Khớp ghi chú:
- số cạnh mỗi khối 2, 2, 3, 1;
- bảy bản ghi và bậc ghi trong bản ghi;
- bốn hàng cặp sau Combine ở `s05-04`;
- $\tfrac5{24}\to\tfrac{13}{60}$, $\tfrac38\to\tfrac7{20}$;
- 8 cặp $=kn$;
- $S_{\text{blocks}}=88$, $I=152$, $H=96$;
- $k\ge1{,}6\cdot10^{10}/3{,}9\cdot10^9\approx4{,}10$, nên $k=5$ và $B_{\text{task}}=3{,}3\cdot10^9$;
- $S_{\text{blocks}}\le8\cdot10^{10}$, $I\le1{,}2\cdot10^{11}$, $H\le6\cdot10^{10}$;
- tác vụ 2 của hàng khối phát $(\mathrm C,\tfrac{13}{60})$, $(\mathrm D,\tfrac{13}{60})$;
- $H=48$; mỗi hàng khối có 4 cạnh, khối nặng nhất có 3;
- 112, 96 cho MapReduce trên bốn trang;
- $1{,}32\cdot10^{11}$, $1{,}2\cdot10^{10}$.

Không còn số sai. Hai chỗ lệch hình thức:
1. số đếm `s05-02` ghi 22/40 ở trang, 21/40 ở bảng listing của phần chung;
2. tiêu đề cột "$k=5$" ở `s05-05` dùng $k=5$ trước hàng suy ra nó.

---

## G. Chấm điểm

- **Ý đồ của mạch (8,5):** vấn đề có số. Hình `s05-01` nay cho thấy vì sao chia hai chiều, và Kết luận mở bằng cách chia. Nhưng câu hỏi của mạch vẫn không được đặt ra, và "mười sáu tỷ gồm gì" chỉ rút ra được muộn ở `s05-05`. Chưa đạt điều kiện ≥ 9.
- **Hiểu trực quan thuật toán (8,5):** các bước của cả hai thuật toán kể lại được trọn nhờ bốn bộ hình hiện dần. Còn hai chỗ "không rút ra được": phép chọn $k$ ở `s05-05`, và chữ "rời nhau" mà lập luận "đúng một cặp khởi tạo" cần. Thêm nữa, câu hỏi ở `s05-03` lộ đáp án và có nhãn phương án gây nhầm.
- **Mạch dẫn dắt (8,5):** chuỗi giới hạn, cải tiến, giới hạn ("$k$ phần"), cải tiến, so sánh đã liền. Còn thiếu câu hỏi mở mạch, và Kết luận chưa nêu cái được của hàng khối so với $k^2$ khối.
- **Trực quan hóa (8,5):** ba trang chạy tay đều có hình hiện dần; `s05-01` có lưới số, dải dọc, đường dẫn. Hình `s05-01` quá tải với nhãn trùng; `s05-03` lộ đáp án ở lớp 1; `s05-04` trùng số giữa bảng và hình.
- **Liên kết ví dụ–toán (8,5):** $z_a$, $q=kn$ và hàng bốn trang ở `s05-10` đã nối công thức với ví dụ. Ý 3 chưa làm đủ: $R$, $B_{\text{buf}}$, $k\ge4{,}1$, khi nào $q=n$.
- **Cân bằng trực giác–chứng minh (8,5):** tính đúng của cả hai cách gọn và đúng; bất biến đã có cách giữ. Thiếu tốt nhất, xấu nhất, trung bình, và thiếu "rời nhau" làm tiền đề.
- **Từ lý thuyết đến thuật toán (9,0):** Đ 03.25 dẫn thẳng tới hai listing đủ bước, có lời gọi đủ đối số, có nhãn bước, có viền chỗ khác. Ngoại lệ hàm con đã ghi. Chỉ còn sót dòng "▷ phát cặp" đứng riêng.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 9,0 |
