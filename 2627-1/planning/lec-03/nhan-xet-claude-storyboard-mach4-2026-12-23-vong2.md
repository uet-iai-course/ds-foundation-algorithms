# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Tính trên đồ thị lớn: một vòng MapReduce", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `48632b9` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach4-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Tính trên đồ thị lớn: một vòng MapReduce", Bài 03: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc xong storyboard mạch 4, nhận xét lần trước, phần chung và §1.2, §4 của ghi chú. Dưới đây là báo cáo.

---

# Nhận xét storyboard mạch 4, Bài 03: "Tính trên đồ thị lớn: một vòng MapReduce" (`s04-00` … `s04-10`), bản sau chỉnh sửa

## 1. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" và các hình `dung-luong-slide.svg`, `y-tuong-mapreduce-slide.svg`, `mapreduce-hai-tac-vu-run-0..3.svg`, `bo-nho-tac-vu-slide.svg`.)*

### 1.1 Ý đồ

Web có một tỷ trang và mười tỷ cạnh, và PageRank cần tới 118 vòng. Phần này cho mỗi vòng chạy bằng một công việc MapReduce trên danh sách liên kết ra thay cho ma trận đặc. Mạch đi theo thứ tự: cách lưu và dung lượng (`s04-01`, `s04-02`), ý tưởng so với Thuật toán 02.27, mã giả, chạy tay hai tác vụ (`s04-03` … `s04-06`), các điểm dễ sai, tính đúng, chi phí. Cuối mạch là giới hạn: khi $16n>B_{\max}$, một tác vụ không giữ nổi $r$ và mảng tổng (`s04-10`).

- **Không rút ra được từ trang chiếu (`s04-00`, `s04-02`): vì sao không chạy trên một máy.** Lead chỉ khẳng định "mỗi vòng chạy bằng một công việc MapReduce". Hình `s04-02` lại ghi "L: đọc dần" và "giữ trong bộ nhớ: r", nên sinh viên dễ kết luận rằng một máy là đủ. Mãi tới `s04-10` mới có $B_{\max}$. Câu hỏi của mạch ("một vòng $F$ chạy bằng một công việc MapReduce thế nào?") vẫn chưa có trên trang nào.

### 1.2 Từng phương pháp, thuật toán

**(a) Danh sách liên kết ra (`s04-01`, `s04-02`)**
- *Ý tưởng:* mỗi nguồn một bản ghi gồm bậc ra và các đích. Mọi ô khác 0 của cột $j$ bằng $1/d_j$, nên không cần lưu giá trị.
- *Làm gì:* liệt kê từng nguồn, ghi bậc ra, ghi các đích. Từ bản ghi của A (bậc 3; đích B, C, D), sinh viên dựng lại được cột A: $\tfrac13$ ở hàng B, C, D và 0 ở hàng A.
- *Vì sao giải được:* dung lượng tăng theo $n+m$ chứ không theo $n^2$. Với một tỷ trang là $4{,}4\cdot10^{10}$ byte so với $8\cdot10^{18}$.
- *Khác ma trận đặc:* chỉ lưu ô khác 0, và giá trị của ô suy ra từ bậc.
- **Không rút ra được (`s04-01`, `s04-07`): nút cụt.** Định nghĩa trên `s04-01` không nói nút cụt có bản ghi $(j,0,[\,])$. Ý này chỉ có ở `s04-07` ("giữ $(j,0,[\,])$; thiếu thì $c=\tfrac1{20}$ thay $\tfrac1{10}$"). Nhưng đồ thị bốn trang không có nút cụt, nên sinh viên không biết số $\tfrac1{10}$ tính trên đồ thị nào.

**(b) MỘT-VÒNG-MAPREDUCE (`s04-03` … `s04-06`)**
- *Ý tưởng:* mỗi bản ghi chia điểm của nguồn cho các đích thành cặp (đích, phần điểm). Reduce cộng các cặp cùng khóa rồi áp $\beta z+c$.
- *Từng bước:*
  1. Một lượt tính tổng nút cụt rồi tính $c$. Trên bốn trang: $\delta=0$, $c=\tfrac1{20}$.
  2. Map đọc bản ghi, phát cặp "0" cho chính nguồn và phát điểm nguồn chia bậc cho mỗi đích. A phát ba cặp $\tfrac1{12}$.
  3. Trong mỗi tác vụ, Combine cộng các cặp cùng khóa: 7 và 5 cặp còn 4 và 4.
  4. Các cặp cùng khóa từ hai tác vụ về một Reduce. A nhận $[\tfrac18,\tfrac14]$.
  5. Reduce cộng được $z=\tfrac38$, rồi tính $\tfrac45\cdot\tfrac38+\tfrac1{20}=\tfrac7{20}$. Tổng bốn trang bằng 1, trùng $r^1$ của mạch 3.
- *Vì sao giải được:* mỗi tác vụ chỉ đọc phần danh sách của mình. Kết quả trùng PageRank một vòng.
- *Khác Thuật toán 02.27:* đọc bản ghi thay cho phần tử; Reduce áp hàm hoàn tất; cặp khởi tạo thay cho bước điền hàng vắng.
- **Không rút ra được (`s04-03`, `s04-04`, `s04-05`): vì sao $\delta$ và $c$ phải tính bằng một lượt riêng trước công việc.** Trang chỉ cho thấy rằng làm như vậy, không cho thấy lý do: Reduce của khóa $i$ không nhìn thấy bản ghi nút cụt của trang khác.
- **Một phần (`s04-03`): vì sao cần cặp khởi tạo.** Cột lý do ghi "nhận phần chung $c$", nhưng không trang nào cho thấy một trang không có liên kết vào: không có cặp nào thì Reduce không được gọi, và trang đó nhận 0. Bốn trang đều có liên kết vào.
- **Không rút ra được (`s04-03`): số $\tfrac38$ trong hình ý tưởng đến từ đâu.** Hình cho A phát ba cặp $\tfrac1{12}$ đi, rồi ô Reduce của A ghi "z = 3/8", nhưng không vẽ các cặp đi vào ô đó ($\tfrac18$ từ B, $\tfrac14$ từ C).
- **Một phần (`s04-04`, `s04-06`): bước gom theo khóa.** Listing không có bước này. Lớp 3 của hình là *gộp* trong từng tác vụ, chưa phải gom về Reduce. Sinh viên chỉ suy ra bước gom từ cột $L_i$ của bảng `s04-06`.

**(c) Combine (`s04-04`, `s04-05`, `s04-07`, `s04-09`)**
- *Ý tưởng:* cộng sớm trong mỗi tác vụ để gửi ít cặp hơn (12 cặp còn 8).
- *Vì sao đúng:* bất biến ở `s04-08`: tổng giá trị của khóa $i$ không đổi.
- *Phản ví dụ:* nếu Combine áp cả $\phi$ thì A nhận $\tfrac25$ thay cho $\tfrac7{20}$.
- *Cái giá:* thêm mảng tổng, bộ nhớ từ $8n$ thành $16n$ (`s04-09`, dòng "Trực quan."). Kể lại được.

**(d) Dải dọc (`s04-10`)**
- Kể lại được ý chính nhờ hình trái: tác vụ 1 chỉ cần $r_{\mathrm A}$, $r_{\mathrm B}$, nhưng mảng tổng có đủ bốn ô.
- **Không rút ra được (`s04-10`):**
  - Tác vụ 1 chính là một "dải dọc" (cột A, B của $M_0$). Hình không ghi điều này.
  - Không có trang nào cho biết điều gì xảy ra khi mảng tổng không vừa bộ nhớ (đọc ghi lặp).
  - Kết luận "cần chia $r$" ngược với dòng Nhắc lại ngay trên nó: dải dọc đã chia $r$ mà vẫn không đủ.

### 1.3 Từng công thức

| Công thức | Kể lại từ mặt trang |
|---|---|
| $S_{\text{dense}}=8n^2$ | $n^2$ ô, mỗi ô 8 byte. Được. |
| $S_{\text{adj}}=4(n+m)$ | (1) mỗi bản ghi một bậc, mã nguồn suy từ thứ tự; (2) mỗi cạnh một mã đích; mỗi số 4 byte. Bốn trang: $4\cdot12=48$. Được (lỗi chú giải cũ đã sửa). |
| $c=((1-\beta)+\beta\delta)/n$ (`s04-04` dòng 2) | **Không rút ra được trên mạch 4:** $(1-\beta)/n$ là phần dịch chuyển, $\beta\delta/n$ là phần bù. Không có nhãn ▷, không có dòng Nhắc lại. |
| $\phi(z)=\beta z+c$ | $z$ là tổng các phần điểm tới, $\beta$ là phần đi theo liên kết. Được. |
| $I=S_{\text{adj}}+8nP_{\text{Map}}$ | Đọc $L$ một lần, mỗi tác vụ đọc cả $r$. Hai tác vụ: $48+64=112$. Được. |
| $H=12(n+m)$ / $12q$, $n\le q\le n+m$ | 12 byte mỗi cặp; $n+m$ suy từ listing (mỗi bản ghi phát $1+d_j$ cặp). Cận của $q$ suy từ hai trường hợp 48 và 144. **Thiếu số 96 của chính lần chạy tay** (hai tác vụ, 8 cặp) trên `s04-09`. 12 byte chưa tách thành khóa 4 cộng giá trị 8. |
| $B_{\text{task}}$: $8n$ / $16n$ | $r$, rồi thêm mảng tổng. Được. |
| "bậc cục bộ cho tổng $\tfrac65$" (`s04-07`) | **Không rút ra được:** không nói cạnh nào bị chia (các cạnh của A nằm ở hai phần, bậc 2 và 1). |

## 2. Đối chiếu với nhận xét trước

| # | Đề xuất trước | Trang | Tình trạng | Đánh giá |
|---|---|---|---|---|
| 1 | Câu hỏi của mạch và số kế thừa ở lead | `s04-00` | **Một phần** | Có số kế thừa (viết bằng chữ, tốt), nhưng vẫn là câu khẳng định. Không có "vì sao một máy không đủ". |
| 2 | Tính chất "ô khác 0 bằng $1/d_j$" | `s04-01` | **Tốt** | Việc "dựng lại cột A" giờ có căn cứ trên trang. |
| 3 | Bỏ câu $10^{-8}$ | `s04-01` | Tốt | |
| 4 | Lý do nút cụt giữ bản ghi | `s04-01` | **Chuyển sang `s04-07`, thiếu kịch bản** | Thiếu chữ "biến thể C cụt", nên số $\tfrac1{10}$ không kiểm được. |
| 5 | Sửa chú giải $S_{\text{adj}}$ | `s04-02` | **Tốt** | Khớp MĐ 03.19, ra đúng 48. |
| 6 | Nhãn "L: đọc dần", "giữ r" | `s04-02` | **Một phần** | Mô tả hình gắn nhãn "giữ trong bộ nhớ: r" lên "thanh $8n$", nhưng danh sách thanh chỉ có hai thanh. Phải thêm thanh "véc-tơ $r$" $8\cdot10^9$. |
| 7 | Tiêu đề dạng câu ý tưởng | `s04-03` | Không làm | Có thể chấp nhận vì tiêu đề hiện tại vẫn là câu. Nhưng cụm "chia tại nguồn, cộng tại đích" không có ở đâu trên mạch 4. |
| 8 | Hình ý tưởng | `s04-03` | **Một phần** | Có bản ghi A phát cặp, cặp khởi tạo viền đứt và chuỗi "3/8 → 7/20". Thiếu ba thẻ đi vào Reduce A ("0", "1/8 từ B", "1/4 từ C"), nên $\tfrac38$ không có nguồn. |
| 9 | Hàng 3 "điền hàng vắng $z_i=0$" | `s04-03` | Tốt | |
| 10 | Hàng "$\delta$ tính trước" (khác biệt thứ ba của ghi chú) | `s04-03` | **Chưa làm** | Đây là nguyên nhân khoảng trống ở mục 1.2(b). |
| 11 | Thủ tục COMBINE-CỘNG có tên | `s04-04` | **Chưa làm** | Mục 0, điểm 4 và bảng mục 4 của phần chung đều liệt kê `combine_cong`, nhưng listing không có thủ tục tương ứng. Lệch NT-DSFA-14 (hàm con có tên). |
| 12 | Câu hỏi chỉ một đáp án | `s04-05` | **Tốt** | Thêm "có Combine". Ba phương án nhiễu có chủ đích. |
| 13 | Fragment *tổng nút cụt* | `s04-05` | Tốt | Dòng 1–2 của listing đã được chạy. Thiếu lý do: "không bản ghi bậc 0". |
| 14 | Nhãn phép chia cho mọi bản ghi, viền khóa A | `s04-05` | **Một phần** | Có viền và nhãn "khóa A". Chỉ có "1/4 ÷ 3" trên A, trong khi $\tfrac14$ của đáp án đến từ C ("÷ 1"). |
| 15 | Giữ hình ở `s04-06`, dòng tổng | `s04-06` | Tốt | Lớp được giữ là *gộp*, nên bước gom khóa vẫn chưa có hình (xem §3). |
| 16 | Dòng nối bất biến | `s04-06` | Bỏ (#54) | Chấp nhận được vì `s04-08` đã có dòng Bất biến. |
| 17 | Mỗi lưu ý một hậu quả có số | `s04-07` | **Một phần** | Các số đúng ($\tfrac25$, $\tfrac65$, $\tfrac1{10}$), nhưng hai số không kèm kịch bản. |
| 18 | "Mỗi vòng một công việc" ở một chỗ | `s04-07`, `s04-10` | Tốt | |
| 19 | Dòng "Bất biến:" | `s04-08` | **Tốt** | Đúng bất biến của chứng minh MĐ 03.23. |
| 20 | Số của khóa A trong bảng ba bước; "$\delta$ đọc mọi bản ghi bậc 0" | `s04-08` | **Chưa làm** | Bước cuối của chứng minh (vì sao $c$ đúng) vắng trên trang. |
| 21 | Tách $H$ theo trường hợp; tốt nhất, xấu nhất; thời gian; nguồn gốc $16n$ | `s04-09` | **Tốt** | Bảng hai cột rõ, có "Trực quan.". |
| 22 | 12 = 4 + 8; trung bình | `s04-09` | Chưa làm | Trường hợp trung bình bị bỏ qua mà không có câu nào nói vì sao. |
| 23 | Hình hai phần, dùng lại số của lần chạy tay | `s04-10` | **Tốt** | Đây là cải thiện lớn nhất của bản này. Thiếu nhãn "dải dọc" và cơ chế đọc ghi lặp. |
| 24 | Trang bài tập cuối mạch | — | **Không làm (#50)** | Vẫn lệch bước 10 (§4). |

## 3. Vấn đề và đề xuất theo trang

Thứ tự ưu tiên: các chỗ "không rút ra được", rồi trình tự, rồi trực quan.

### `s04-00`: lead thành câu hỏi có lý do
Thay lead bằng: "Hai véc-tơ của một tỷ trang đã mười sáu tỷ byte, và cần tới một trăm mười tám vòng: chia một vòng cho nhiều máy thế nào?" (khoảng 28 âm tiết, số viết bằng chữ). Câu này vừa đặt câu hỏi của mạch lên trang, vừa nói vì sao cần cụm máy.

### `s04-02`: thêm thanh thứ ba
Hình `dung-luong-slide.svg` cần ba thanh cùng thang log:
- "ma trận đặc" $8\cdot10^{18}$;
- "danh sách" $4{,}4\cdot10^{10}$, nhãn "L: đọc dần";
- "véc-tơ r" $8\cdot10^9$, nhãn "giữ trong bộ nhớ".

Như vậy nhãn của #51 có chỗ để gắn. Không thêm chữ trên mặt trang.

### `s04-03`: hoàn thiện hình ý tưởng; thêm khác biệt "$\delta$ tính trước"
- **Hình, nửa phải:** ô "Reduce · khóa A" nhận ba thẻ: "0" viền đứt (cặp của chính A), "1/8 từ B", "1/4 từ C". Dưới ô ghi "z = 3/8", rồi mũi tên "×4/5 + 1/20" tới "7/20".
- **Hình, cạnh thẻ (A, 0) viền đứt:** thêm nhãn "luôn tới Reduce" (5 âm tiết).
- **Hình, hai nửa:** đặt nhãn "chia tại nguồn" cho nửa trái và "cộng tại đích" cho nửa phải.
- **Bảng, thêm hàng thứ tư:** "Reduce biết sẵn $c$ | tính $\delta$ trước công việc | Reduce không thấy nút cụt khác".
- **Giữ trần 30:** ô lý do của hàng "Reduce: $\beta z+c$" ("cần $F(r)_i$") xuống ghi chú diễn giả; hình đã cho thấy $\phi$. Người viết deck đo lại.

### `s04-04`: đặt tên Combine, gắn nhãn phần chung
- Cột phải thêm:
  ```
  COMBINE-CỘNG(cặp)
  1 mỗi (i, x): tổng[i] += x  ▷ gộp
  2 phát mọi (i, tổng[i])
  ```
  Cột lên 11 dòng (≤ 14), mỗi dòng ≤ 40 ký tự. Dòng 5 của cột trái đổi thành "Combine: COMBINE-CỘNG".
- Dòng 2 thêm nhãn: `2 c ← ((1 − β) + βδ)/n  ▷ phần chung` (36 ký tự). Nhãn này đã có ở listing `s03-07`, nên sinh viên nối được $c$ với mạch 3.
- Mảng "tổng" lộ ra ngay trong mã giả, nên $16n$ ở `s04-09` có chỗ dựa trực tiếp.
- Chữ trong `<pre>` không tính vào số đếm.

### `s04-05`: nhãn phép chia trên cả ba bản ghi
- **Lớp 2:**
  - ghi "1/4 ÷ 3", "1/4 ÷ 2", "1/4 ÷ 1" cạnh bản ghi A, B, C;
  - cặp khởi tạo viền đứt như ở hình `s04-03`;
  - nhãn "÷ 1" của C là chỗ sinh viên thấy $\tfrac14$ của đáp án đến từ đâu.
- **Lớp 1:** nhãn "không bản ghi bậc 0" (6 âm tiết; rút thành "không nút cụt") cạnh "δ = 0, c = 1/20".
- Mặt trang không đổi (30/30).

### `s04-06`: có hình cho bước gom theo khóa
- Thêm lớp `mapreduce-hai-tac-vu-run-4.svg`, tên lớp "gom theo khóa". Lớp này hiện ở fragment đầu, trước hàng A của bảng:
  - tám thẻ cặp sau gộp ở hai tác vụ;
  - mũi tên từ mỗi thẻ tới bốn ô Reduce A, B, C, D;
  - hai mũi tên vào ô A viền đậm, nhãn "khóa A: 2 cặp".
- Đây là bước mà listing không ghi và chứng minh `s04-08` cần. Lớp chỉ thêm, đúng quy ước fragment. Bộ lớp vẫn tính một hình.

### `s04-07`: nêu kịch bản cho hai hậu quả có số
- Hàng "bậc ra": "toàn đồ thị; cạnh A chia hai phần, bậc cục bộ: tổng $\tfrac65$".
- Hàng "bản ghi nút cụt": "C cụt: thiếu $(\mathrm C,0,[\,])$ thì $c=\tfrac1{20}$ thay $\tfrac1{10}$".
- Đang ở 40/40, nên phải lấy lại chữ:
  - rút hàng 4 thành "một công việc; ghi $r$ cho vòng sau" (−1);
  - bỏ chữ "giữ" (−1);
  - đổi "bậc cục bộ cho" thành "bậc cục bộ:" (−1).
  - Đo lại; nếu vẫn vượt, chuyển "cạnh A chia hai phần" xuống ghi chú diễn giả và giữ chữ "C cụt".
- **Việc của sinh viên:** đổi thành "tính điểm B khi Combine áp $\phi$" (đáp án $\tfrac4{15}$, câu tự kiểm tra 3 của ghi chú). Điểm của A đã in sẵn trên trang nên không còn là việc để làm.

### `s04-08`: đủ các bước của chứng minh
- **Hàng *gộp*:** "tổng không đổi; Reduce nhận mọi giá trị khóa $i$". Ý này thay cho bước gom khóa, dựa trên MĐ 02.13.
- **Hàng *hoàn tất*:** thêm "$\delta$ đọc mọi bản ghi bậc 0".
- **Trần 50 (đang 49):** hàng *phát cặp* rút thành "$0$ và $r_j/d_j$ với $j\to i$" (−2). Đo lại.
- **Việc của sinh viên:** câu "trang nào nhận sai nếu bỏ cặp khởi tạo" trên bốn trang có đáp án "không trang nào", và trùng việc ở `s04-03`. Đổi thành: "kiểm bất biến cho khóa D: $\tfrac1{12}+\tfrac18$ trước gộp, $\tfrac5{24}$ sau gộp, cộng $0$ từ tác vụ 2". Như vậy bất biến có số.

### `s04-09`: đưa số của lần chạy tay vào bảng
- Hàng "bốn trang, $H$", cột Có Combine: "hai tác vụ 96; một tác vụ 48; bốn tác vụ 144" (+1 từ, 59/60). Số 96 nối thẳng với "8 cặp" của `s04-06` và với bảng mạch ("144 → 96").
- Trường hợp trung bình: một câu trong ghi chú diễn giả, "phụ thuộc cách chia $L$; ghi chú không phân tích". Trang không còn chỗ, nhưng phải có câu ghi nhận.
- Nhãn màu $\tD H$ chỉ có một biểu diễn là ô bảng. Hoặc bỏ màu, hoặc coi hình `s04-10` là biểu diễn thứ hai và ghi rõ điều đó trong storyboard (NT32).

### `s04-10`: sửa kết luận, cho thấy đọc ghi lặp, tách $H$ khỏi thang bộ nhớ
- **Kết luận đang lệch logic.** Sửa thành: "**Kết luận:** khi $16n>B_{\max}$, cần chia cả $r$ lẫn các tổng." Bù chữ bằng cách rút dòng đầu thành "Giả sử $B_{\max}=4\cdot10^9$ byte." (vạch $B_{\max}$ trên hình đã có nhãn "giả sử").
- **Hình trái:**
  - nhãn "cột A, B: dải dọc" dưới tác vụ 1;
  - một mũi tên hai chiều giữa mảng tổng và hộp "đĩa", nhãn "đọc ghi lặp".
  - Sinh viên khi đó thấy được cái giá của việc không chia các tổng.
- **Hình phải:** thanh "H không Combine" $1{,}32\cdot10^{11}$ là byte chuyển qua mạng, không phải bộ nhớ. Đặt cạnh vạch $B_{\max}$, nó gợi ý sai rằng $H$ cũng phải vừa bộ nhớ. Tách thanh này ra sau một vạch ngăn, nhãn "qua mạng", hoặc bỏ hẳn (số này đã có ở `h-ba-cach-slide.svg` của mạch 5).

## 4. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đạt? | Chỗ lệch còn lại |
|---|---|---|---|
| 1–3 Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-11`, `s01-12`) | Đạt, ứng dụng nêu một lần | `s04-00` chưa nhắc giới hạn hay đặt câu hỏi. Bảng mạch ghi trang trả lời câu hỏi là `s04-10`, nhưng câu "thế nào" thực ra được trả lời ở `s04-04` … `s04-06`. |
| 4 Tính chất (có chứng minh) | `s04-01`, `s04-02` | Đạt | Tính chất "nút cụt giữ bản ghi" (Đ 03.18, §4.1) rơi xuống bước 7 (`s04-07`). Chấp nhận được nếu có kịch bản C cụt. |
| 5 Ý tưởng | `s04-03` | Gần đạt | Thiếu khác biệt thứ ba "$\delta$ tính trước". Hình chưa đủ đường đi của cặp. |
| 6 Mã giả, hàm con có tên | `s04-04` | **Lệch** | Combine chưa thành thủ tục có tên. Bước gom khóa không có nhãn. |
| 6 Chạy tay ngay sau, hiện dần | `s04-05`, `s04-06` | Đạt | Bước gom khóa chưa có lớp hình riêng. |
| 7 Cài đặt, không mã | `s04-07` | Đạt | Hai hậu quả thiếu kịch bản. |
| 8 Bất biến và cách giữ | `s04-08` | Đạt | Thiếu bước gom khóa và lý do $c$ đúng. |
| 8 Thời gian, bộ nhớ | `s04-09` | Đạt | |
| 8 Tốt nhất, xấu nhất, trung bình | `s04-09` | Gần đạt | Thiếu trung bình, cả một câu ghi nhận cũng không có. |
| 8 Giới hạn | `s04-10` | Gần đạt | Kết luận ngược dòng Nhắc lại. |
| 9 Cải tiến | mạch 5 | Đạt | |
| 10 Bài tập cuối mạch | — | **Lệch** | Mạch 2, 3, 5 có trang bài tập; mạch 4 chỉ dựa vào recitation (#50). |

**Đề xuất cho bước 10, kèm trang gộp (NT-DSFA-16).**
- **Thêm** `s04-11`, chỉ đề: "Bốn tác vụ, mỗi tác vụ một bản ghi: tính $I$, $H$ có Combine; vì sao Combine không gộp được gì?" (đáp án 176 và 144, nối với trường hợp xấu nhất ở `s04-09`; lời giải ở ghi chú diễn giả).
- **Gộp `s04-02` vào `s04-01`:**
  - viết bốn bản ghi thành một công thức hiển thị $(\mathrm A,3,[\mathrm B,\mathrm C,\mathrm D]),\ldots$, không tính số đếm, thay cho bảng 12 từ;
  - thêm $S_{\text{adj}}=4(n+m)$ với chú giải rút gọn "(1) bậc, nguồn theo thứ tự · (2) mã đích" và dòng "Mô hình: mã, bậc 4 byte";
  - bỏ $S_{\text{dense}}$ (đã có ở `s01-12`);
  - chuyển thanh "danh sách $4{,}4\cdot10^{10}$, đọc dần" sang hình phải của `s04-10`, vốn đã cùng thang log;
  - ước khoảng 39/40, trang không hình; người viết deck đo lại.
- **Kết quả:** mạch 4 vẫn 11 trang, phần giảng vẫn 70/72. Số hình mới giảm một (bỏ `dung-luong-slide.svg`).
- **Nếu tác giả giữ ngoại lệ #50:** ghi rõ ở mục 12 rằng đây là lệch bước 10, không phải đạt.

Mọi đề xuất khác ở §3 đều sửa trong trang, không thêm trang.

## 5. Tóm tắt

Bản này đã sửa phần lớn các lỗi nặng của lần trước:
- chú giải $S_{\text{adj}}$;
- câu hỏi hai đáp án;
- thiếu dòng Bất biến;
- $H$ chưa tách trường hợp;
- nguồn gốc $16n$;
- hình `s04-10` dùng lại số của lần chạy tay.

Các chỗ còn lại phần lớn là chi tiết, nhưng chúng chặn việc sinh viên tự kể lại:
- vì sao tính $\delta$ trước (`s04-03`);
- $c$ là gì (`s04-04`);
- $\tfrac38$ đến từ đâu trong hình ý tưởng (`s04-03`);
- bước gom khóa (`s04-06`);
- kịch bản của các số ở `s04-07`;
- kết luận lệch logic ở `s04-10`;
- Combine chưa có tên (`s04-04`);
- thiếu bài tập cuối mạch.

"Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9 vì mục Kể lại còn các chỗ "không rút ra được" ở `s04-00`, `s04-03`, `s04-04`, `s04-07`, `s04-10`. "Liên kết ví dụ–toán" dưới 9 vì ý 3 còn thiếu nghĩa của $c$, số 96 trên `s04-09` và kịch bản cho $\tfrac65$, $\tfrac1{10}$.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8 |
