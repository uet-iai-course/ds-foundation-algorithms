# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Nhân hai ma trận bằng một công việc", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `8bf00e8` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 6,5; Trực quan hóa 6,0; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Nhân hai ma trận bằng một công việc", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc storyboard mạch 6, phần chung và các mục §1.4, §6 của ghi chú. Báo cáo ở dưới.

# Rà soát storyboard mạch 6 — Nhân hai ma trận bằng một công việc

## 1. Kể lại như sinh viên

*Chỉ dựa vào mục "Mặt trang" và hình dự kiến của `s06-00` … `s06-06`.*

### 1.1 Ý đồ của phần này

Phần này tính tích hai ma trận vuông $A$, $B$ khi các phần tử nằm rải trên nhiều máy, chỉ bằng một công việc MapReduce. Điểm mới là mỗi phần tử của $A$ hay $B$ góp vào $N$ ô của tích (`s06-01`), nên Map phải gửi đi nhiều bản sao. Phần này đi từ tính chất đó, sang chọn khóa là ô, rồi tới mã giả và chạy tay trên hai ma trận $2\times2$. Sau đó là tính đúng, chi phí đo bằng $q$ và $\rho$, và cuối cùng là bài tập tính $C$.

Những chỗ tôi không tự kể được:
- **Vì sao cách cũ không dùng được.** Mặt trang không nói mạch 4–5 phát một cặp cho mỗi bản ghi, và không nói vì sao ở đây Map không nhân ngay được như $a_{ij}v_j$. Lead của `s06-00` chỉ là mục tiêu ("viết được… và đo nó bằng hai đại lượng"), không nêu vấn đề. *Không rút ra được từ trang chiếu* (`s06-00`, `s06-01`).
- **Công thức $(AB)_{ik}=\sum_ja_{ij}b_{jk}$ không có mặt trong mạch 6.** Câu "$a_{ij}$ vào hàng $i$" làm tôi phân vân: hàng $i$ của $A$ hay của $AB$? *Không rút ra được từ trang chiếu* (`s06-01`).
- **Vì sao phải đo bằng $q$ và $\rho$.** `s06-02` định nghĩa hai đại lượng nhưng không nói $q$ nhỏ thì được lợi gì (bộ nhớ một máy, nhiều reducer song song), cũng không nói $\rho$ lớn thì hại gì. *Không rút ra được từ trang chiếu* (`s06-02`).

### 1.2 Thuật toán NHÂN-MA-TRẬN-MỘT-CÔNG-VIỆC

- **Ý tưởng trong một câu.** Mỗi ô $(i,k)$ của tích là một khóa. Mỗi phần tử được gửi tới mọi ô cần nó, nên reducer của ô $(i,k)$ có đủ hàng $i$ của $A$ và cột $k$ của $B$ để tự cộng các tích.
- **Kể bằng lời từng bước** (`s06-03`, `s06-04`):
  1. Map đọc một bản ghi. Nếu là phần tử của $A$ ở hàng $i$, nó gửi một bản sao tới mỗi ô của hàng $i$ trong tích. Nếu là phần tử của $B$ ở cột $k$, nó gửi một bản sao tới mỗi ô của cột $k$. Mỗi bản sao ghi kèm tên ma trận và chỉ số giữa $j$.
  2. Hệ thống gom các bản sao theo ô.
  3. Reducer của một ô xếp các số của $A$ theo $j$, xếp các số của $B$ theo $j$, nhân từng cặp cùng $j$ rồi cộng lại.
  4. Trên ví dụ $2\times2$: 8 bản ghi, mỗi bản ghi 2 bản sao, tổng 16 cặp; bốn reducer cho 19, 22, 43, 50.
- **Vì sao nó giải được vấn đề.** `s06-05` nói danh sách của ô $(i,k)$ có đủ hàng $i$ và cột $k$, và chỉ số $j$ ghép đúng cặp, nên tổng đúng bằng ô của tích. Tôi kể lại được kết luận này. Có hai ý tôi không kể được:
  - vì sao danh sách *không thiếu* phần tử nào;
  - vì sao thứ tự trong danh sách không quan trọng.

  *Không rút ra được từ trang chiếu* (`s06-05`).
- **Vì sao giá trị phải mang $j$.** `s06-01` chỉ nói "giá trị mang $j$". Trong cả mạch, không trang nào nói danh sách đến reducer theo thứ tự bất kỳ. Ở bảng `s06-04`, các cặp lại xếp sẵn theo $j$. *Không rút ra được từ trang chiếu* (`s06-01`, `s06-04`).
- **Khác phương pháp trước (nhân theo hàng) ở đâu.** Mặt trang chỉ có một dòng số "Nhân theo hàng, $4\times4$: $\rho=1$, $q=4$" (`s06-02`). Tôi không tự kể được ba khác biệt về cơ chế:
  - khóa là hàng hay là ô;
  - phép nhân làm ở Map hay ở Reduce;
  - một cặp hay $N$ cặp cho mỗi bản ghi.

  *Không rút ra được từ trang chiếu* (`s06-02`, `s06-03`).
- **Vì sao không Combine.** Theo `s06-03`, "giá trị ở tác vụ Map chưa nhân được với nhau". Tôi hiểu đại ý nhưng không thấy nối với định nghĩa Combine (cộng các giá trị cùng khóa).

### 1.3 Các công thức chính

| Công thức (trang) | Kể bằng lời | Kể được không? |
|---|---|---|
| $(AB)_{ik}=\sum_ja_{ij}b_{jk}$ | Ô $(i,k)$ là tổng các tích của hàng $i$ với cột $k$ | **Không có trong mạch 6**. *Không rút ra được từ trang chiếu* (`s06-01`) |
| $\lvert L_\kappa\rvert\le q$ (`s06-02`) | $q$ là trần số giá trị một khóa nhận | Được về nghĩa. **Không** biết $q$ nhỏ thì lợi gì. $L_\kappa$ có từ mạch 2 và không được nhắc lại (`s06-02`) |
| $\rho=\lvert Z\rvert/\lvert\mathcal I\rvert$ (`s06-02`) | $\rho$ là số cặp Map phát trên mỗi bản ghi đầu vào | **Một phần**. $\mathcal I$ chưa được định nghĩa trên mặt trang nào. $Z$ có từ mạch 2 và không được nhắc lại. Ở nhân theo hàng, $\lvert\mathcal I\rvert=16$ còn $I=32$, nên tôi dễ lẫn $\lvert\mathcal I\rvert$ với $I$. *Không rút ra được từ trang chiếu* (`s06-02`) |
| $H=\rho\lvert\mathcal I\rvert$ (không Combine) (`s06-02`) | Cặp gửi tới Reduce = số bản sao mỗi bản ghi × số bản ghi | Được về đại ý. **Không** biết vì sao phải có điều kiện "không Combine". Không có dòng thay số |
| $\rho=N$, $q=2N$, $H=2N^3$, $I=2N^2$ (`s06-05`) | $N$ bản sao mỗi phần tử; mỗi ô nhận $N$ số của hàng và $N$ số của cột; $2N^2$ bản ghi × $N$ bản sao; đọc $2N^2$ bản ghi | Được, ghép từ `s06-01` và dòng "Tính đúng". $I$ và $H$ không được nhắc nghĩa (lần nhắc gần nhất là `s04-06`) |
| $\rho q=2N^2$, "q tăng thì $\rho$ giảm" (`s06-05`) | — | **Không**. $2N^2$ là gì? Thuật toán này có $q$ cố định, vậy làm sao "$q$ tăng"? *Không rút ra được từ trang chiếu* (`s06-05`) |
| $C=I+H=2N^2+2N^3$ (`s06-06`) | Bản ghi đọc ở Map cộng cặp gửi tới Reduce | Được |

### 1.4 Tóm tắt các chỗ cần sửa trước hết

| Trang | Chỗ thiếu |
|---|---|
| `s06-00` | lead không nêu vấn đề (một cặp mỗi bản ghi không đủ) |
| `s06-01` | thiếu công thức của ô; "hàng $i$" mơ hồ; không có hình cho tính chất trung tâm; "mang $j$" không có lý do |
| `s06-02` | $\mathcal I$ chưa định nghĩa, $Z$ và $L_\kappa$ không được nhắc; không nói vì sao cần $q$, $\rho$; không có cơ chế khác biệt với nhân theo hàng |
| `s06-03` | dòng "Lưu ý:" thiếu điểm "bản ghi mang tên ma trận" mà đầu mục mạch đã hứa |
| `s06-04` | không có $A$, $B$ trên mặt trang; không có cặp Map cụ thể; cặp $(1,1),(2,2)$ trông như tọa độ ô; danh sách xếp sẵn theo $j$ |
| `s06-05` | không nói vì sao danh sách "không thiếu" và vì sao thứ tự không quan trọng; $\rho q=2N^2$ không có nghĩa |

## 2. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Hiện trạng | Lệch |
|---|---|---|---|
| 1–3 Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-09`, `s01-10`, `s01-11`) | Đúng quy định: ứng dụng nêu một lần ở mạch 1, mạch 6 không lặp lại | **Lệch nhẹ:** mạch 6 không nhắc lại bài toán. Ghi chú §6 mở bằng "$(AB)_{11}=1\cdot5+2\cdot7$ cần hàng 1 và cột 1", còn storyboard bỏ câu này, trong khi khoảng cách tới `s01-10` là hơn 40 trang |
| 4 Tính chất (kèm chứng minh) | `s06-01` | Phát biểu "góp vào $N$ ô" | **Lệch:** thiếu chứng minh một dòng ($a_{ij}$ là thừa số của số hạng $a_{ij}b_{jk}$ trong $(AB)_{ik}$ với mọi $k$). Không có công thức thì không chứng minh được |
| 5 Ý tưởng | `s06-01` (chung trang với bước 4) | "Khóa là ô, giá trị mang $j$" | Chung trang là được phép. Ý "mang $j$" thiếu lý do |
| — | `s06-02` (ghi là "bước 5, thước đo của các cải tiến") | Định nghĩa $q$, $\rho$, $H=\rho\lvert\mathcal I\rvert$ | **Lệch:** đây là công cụ của bước 8 (đánh giá) và của mạch 7 (cải tiến), nhưng lại chen giữa ý tưởng và mã giả, làm đứt mạch "ý tưởng → mã giả → chạy tay". Hình minh họa ý tưởng cũng nằm ở trang này chứ không ở trang ý tưởng |
| 6 Mã giả | `s06-03` | Đủ ba thủ tục, gọi lại CÔNG-VIỆC-MAPREDUCE | Đạt. Nhỏ: chưa có chú thích `▷` mang nhãn bước (*chạy Map*, *chạy Reduce*) như các listing khác. Dòng "▷ tổng trên các $j$ có cả…" nói về ma trận thưa nhưng mặt trang không hề nhắc tới ma trận thưa |
| Chạy tay ngay sau mã giả, hiện dần | `s06-04` | Đúng vị trí, 5 fragment | **Lệch một phần:** quy tắc yêu cầu "số liệu **và hình** hiện dần", còn trang này chỉ có bảng. Không có bước *chạy Map* cụ thể (chỉ có con số 16). *Phân phối và nhóm* gộp với *chạy Reduce* trong cùng một hàng |
| 7 Cài đặt | dòng "Lưu ý:" `s06-03` | Một điểm (không Combine) | **Lệch:** đầu mục mạch hứa hai điểm ("không Combine, bản ghi mang tên ma trận") nhưng mặt trang chỉ có một. Ghi chú còn một điểm nữa: ô không nhận giá trị nào thì điền 0 (ma trận thưa) |
| 8 Đánh giá | `s06-05` | Tính đúng một dòng; $\rho$, $q$, $H$, $I$; bảng $N=2$, $N=1000$ | **Lệch:** (a) không có bất biến phát biểu rõ và cách giữ nó (Map gửi tới *mọi* $k$ / *mọi* $i$, nên danh sách đủ và không thừa); (b) thiếu thời gian tính: $N^2$ reducer, $N^3$ phép nhân (Thuật toán 02.34, Mệnh đề 02.36); (c) thiếu tốt nhất / xấu nhất / trung bình (ma trận đặc: mọi đầu vào cùng số đếm; ma trận thưa: các số là cận trên, ghi chú §1.4) |
| 9 Cải tiến | mạch 7 | Đúng: hai cải tiến đi vòng rút gọn ở mạch 7 | Dòng "$q$ tăng thì $\rho$ giảm" ở `s06-05` báo trước mạch 7 nhưng không có cơ chế (một reducer tính nhiều ô) |
| 10 Bài tập cuối mạch | `s06-06` | Bài tập 02.4 có lời giải | Đúng vị trí. Bài quá mỏng vì `s06-05` đã ghi sẵn $I$ và $H$ |

## 3. Góp ý theo trang

### `lec02-s06-00`
- **Vấn đề.** Lead là mục tiêu, không phải vấn đề. Giới hạn kế thừa 5 → 6 (theo bảng liên kết NT13 của phần chung) không có trên mặt trang nào.
- **Đề xuất lead** (khoảng 22 âm tiết): "Nhân theo hàng gửi mỗi bản ghi một lần; trong tích hai ma trận, mỗi phần tử phải tới $N$ ô."

### `lec02-s06-01` — tính chất và ý tưởng
- **Vấn đề.**
  - Tính chất trung tâm của mạch chỉ có chữ, không có hình.
  - Không có công thức của ô.
  - "hàng $i$" mơ hồ.
  - "mang $j$" không có lý do.
- **Đề xuất.**
  - **Dời hình `nhan-ban-slide.svg` từ `s06-02` sang đây.** Trang thành trang có hình, trần 30.
  - **Mặt trang** (ước ≈ 30):
    - "**Nhắc lại:**" kèm công thức hiển thị $(AB)_{ik}=\sum_ja_{ij}b_{jk}$, ví dụ $(AB)_{11}=1\cdot5+2\cdot7$. Công thức hiển thị không tính vào số đếm.
    - "$a_{ij}$ có mặt ở $N$ ô của hàng $i$ của $AB$; $b_{jk}$ ở $N$ ô của cột $k$."
    - "Khóa là ô $(i,k)$."
    - Giữ nguyên hộp câu hỏi.
  - Chuyển "giá trị mang $j$" sang `s06-03` và `s06-04`. Lý do của nó thấy rõ nhất khi danh sách đến không theo thứ tự.
- **Hình sửa lại** (vẽ lại cùng tệp):
  - Ba lưới $2\times2$ xếp ngang: $A=[1\ 2;\ 3\ 4]$, $B=[5\ 6;\ 7\ 8]$, và lưới $AB$ có bốn ô trống ghi nhãn $(1,1)$, $(1,2)$, $(2,1)$, $(2,2)$.
  - $a_{12}=2$ viền đậm, hai mũi tên tới $(1,1)$ và $(1,2)$, nhãn "2 bản sao".
  - $b_{21}=7$ viền đậm, hai mũi tên tới $(1,1)$ và $(2,1)$.
  - Ô $(1,1)$ tô nền nhạt, bên trong ghi "$1\cdot5+2\cdot7$", nhãn "ô (1,1)".
  - Khẳng định dưới hình: "Mỗi phần tử: $N=2$ bản sao; ô (1,1) gặp hàng 1 và cột 1."

### `lec02-s06-02` — dời xuống thành trang chi phí (sau trang tính đúng)
- **Vấn đề.**
  - Trang chen giữa ý tưởng và mã giả (bước 8 đứng ở chỗ của bước 5).
  - $\mathcal I$ chưa được định nghĩa; $Z$ và $L_\kappa$ không được nhắc.
  - Không nói vì sao cần đo $q$, $\rho$.
  - Hình (cho thấy $\rho=N$) và dòng chữ ("nhân theo hàng: $\rho=1$") nói về hai thuật toán khác nhau.
- **Đề xuất.** Đặt trang ngay sau `s06-05` và đặt tên "Chi phí: tỷ lệ nhân bản và kích thước reducer". Đây là trang chữ, trần 40, ước ≈ 38.
  - "**Định nghĩa.** Tỷ lệ nhân bản $\tC\rho$: số cặp Map phát chia cho số bản ghi đầu vào $\lvert\mathcal I\rvert$. Kích thước reducer $\tD q$: độ dài lớn nhất của một danh sách $L_\kappa$."
  - Công thức có nhãn: $\tB H=\underbrace{\tC\rho}_{\text{(1)}}\,\underbrace{\lvert\mathcal I\rvert}_{\text{(2)}}$, với (1) "bản sao mỗi bản ghi" và (2) "số bản ghi". Kèm $\tC\rho=N$, $\tD q=2N$, $\tB H=2N^3$, $\tA I=2N^2$.
  - Dòng nhắc nghĩa: "$\tA I$: bản ghi đọc ở Map; $\tB H$: cặp gửi tới Reduce (không Combine)".
  - **Bảng** với cột $\tC\rho$, $\tD q$, $\tB H$, $\tA I$:
    - "ví dụ $2\times2$": 2 (= 16/8), 4, 16, 8, tức là đọc thẳng từ `s06-04`;
    - "$N=1000$": 1000, 2000, $2\cdot10^9$, $2\cdot10^6$;
    - "nhân theo hàng $4\times4$": $\rho=1$, $q=4$, hai cột còn lại để "—". Như vậy không phải giải thích vì sao $\lvert\mathcal I\rvert=16$ khác $I=32$.
  - "**Trực quan.** $q=2N$ vừa bộ nhớ một máy, nhưng $H$ gấp $N$ lần $I$."
  - Bỏ "$\rho q=2N^2$" khỏi mạch 6, hoặc nếu giữ thì viết "$\rho q=2N^2$, bằng số phần tử của $A$ và $B$". Ý "$q$ tăng thì $\rho$ giảm" để cho `s07-01` và `s07-03`, nơi có cơ chế (một reducer tính nhiều ô).

### `lec02-s06-03` — listing
- **Vấn đề.** "Lưu ý:" thiếu điểm cài đặt thứ hai. Không có nhãn bước. Dòng chú thích về $j$ thiếu nói tới ma trận thưa, mà sinh viên chưa nghe ở mạch này.
- **Đề xuất.**
  - Thêm chú thích `▷ chạy Map: N bản sao` sau dòng 2 và dòng 4 của MAP-NHÂN-BẢN, và `▷ chạy Reduce` ở đầu REDUCE-TÍCH-VÔ-HƯỚNG.
  - Sửa chú thích dòng 3 thành "▷ ma trận thưa: chỉ các $j$ có cả hai".
  - Viết lại dòng lưu ý (ước ≈ 36 cho cả trang): "**Lưu ý:** giá trị mang tên ma trận và $j$ vì $L$ đến không theo thứ tự; không Combine: ở tác vụ Map, $a_{ij}$ chưa gặp $b_{jk}$." Vế "chưa gặp" chỉ ra luôn chỗ khác với nhân theo hàng: ở đó Map giữ $v$ nên nhân được ngay.

### `lec02-s06-04` — chạy tay ▶
- **Vấn đề.**
  - Không có $A$, $B$ trên mặt trang.
  - Fragment 1 chỉ có con số 16, không có cặp nào cụ thể.
  - Cột "Từ $A$; từ $B$" ghi $(1,1),(2,2)$, trông như tọa độ ô. Thật ra đó là $(j,a_{1j})$.
  - Danh sách xếp sẵn theo $j$, nên không thấy vai trò của $j$.
  - Quy tắc yêu cầu hình hiện dần, nhưng trang chỉ có bảng.
- **Đề xuất.** Thay bảng bằng hình "bốn reducer xếp như $AB$". Hình này cần thêm một tệp vào kế hoạch hình (15 hình mới), không thêm trang. Trang có hình, trần 30, ước ≈ 28.
  - **Sẵn:**
    - "**Ví dụ.**" kèm $A=\begin{bmatrix}1&2\\3&4\end{bmatrix}$, $B=\begin{bmatrix}5&6\\7&8\end{bmatrix}$ hiển thị, "8 bản ghi";
    - bốn hộp rỗng xếp $2\times2$, nhãn $(1,1)$ … $(2,2)$.
  - **F1, *chạy Map*:**
    - "$(\mathrm A,1,2,2)$ phát $((1,1),(\mathrm A,2,2))$, $((1,2),(\mathrm A,2,2))$";
    - "mỗi bản ghi 2 cặp: 16 cặp. **Lời giải:** (B)."
  - **F2, *phân phối và nhóm*:**
    - bốn hộp hiện danh sách theo thứ tự đến, cố ý xáo trộn, ví dụ hộp $(1,1)$: $(\mathrm B,2,7)$, $(\mathrm A,1,1)$, $(\mathrm B,1,5)$, $(\mathrm A,2,2)$;
    - viền đậm hộp $(1,1)$, nhãn "4 giá trị".
  - **F3, *chạy Reduce* ở $(1,1)$:**
    - dưới hộp: "$a'=(1,2)$, $b'=(5,7)$", rồi $1\cdot5+2\cdot7=19$;
    - nhãn "ghép theo $j$".
  - **F4, ba hộp còn lại:** 22, 43, 50. Khi hiện hết, bốn hộp đọc đúng là ma trận $AB$.
  - **F5:** "Kiểm tra lại: mỗi ô nhận $4=2N$ giá trị; mỗi phần tử ở $2=N$ ô." Dòng này là cầu nối tới $q$ và $\rho$ ở trang chi phí.
  - **Phương án dự phòng** nếu không thêm hình: giữ bảng nhưng tách hai cột "Từ $A$ ($a_{i1}, a_{i2}$)" và "Từ $B$ ($b_{1k}, b_{2k}$)", ghi số trần (1, 2; 5, 7), và thêm một hàng *phân phối và nhóm* cho ô $(1,1)$ với thứ tự xáo trộn.

### `lec02-s06-05` — tính đúng (đổi tiêu đề thành "Tính đúng: nhân bằng một công việc", trần 50)
- **Vấn đề.** Thiếu bất biến và cách giữ, thiếu thời gian tính, thiếu các trường hợp.
- **Đề xuất** (ước ≈ 46). Công thức và bảng chi phí chuyển xuống trang chi phí ở trên.
  - "**Tính đúng.** $a_{ij}$ tới mọi ô của hàng $i$, $b_{jk}$ tới mọi ô của cột $k$, nên $L_{(i,k)}$ gồm đúng hàng $i$ của $A$ và cột $k$ của $B$, không thừa, không thiếu. Reduce ghép theo $j$, thứ tự nào cũng được, và phát $(AB)_{ik}$."
  - "Thời gian: $N^2$ reducer, mỗi reducer $N$ phép nhân, tổng $N^3$. Ma trận đặc: mọi đầu vào cùng số đếm. Ma trận thưa: các số đếm là cận trên."

### `lec02-s06-06` — bài tập 02.4
- **Vấn đề.** Đáp án chỉ là phép cộng hai số đã có trên trang chi phí.
- **Đề xuất.** Giữ đề của ghi chú, nhưng đặt lời giải hai bước: đếm trên ví dụ trước rồi mới tổng quát. "**Lời giải:** ví dụ $2\times2$: đọc 8 bản ghi, gửi 16 cặp, $C=24$; tổng quát $C=\tA I+\tB H=2N^2+2N^3$, phần lớn là $H$; đầu ra không tính."

## 4. Sắp xếp lại, giữ nguyên 7 trang (không đổi trần 72)

| Thứ tự mới | Trang | Bước NT-DSFA-14 | Thay đổi |
|---|---|---|---|
| 1 | `s06-00` | tiêu đề | lead nêu vấn đề |
| 2 | `s06-01` | 4 + 5 | thêm công thức nhắc lại và hình `nhan-ban-slide.svg` (dời từ `s06-02`) |
| 3 | `s06-03` → `s06-02` | 6 + 7 | listing; "Lưu ý:" đủ hai điểm |
| 4 | `s06-04` → `s06-03` | chạy tay | thêm $A$, $B$; hình bốn reducer; danh sách xáo trộn |
| 5 | `s06-05` → `s06-04` | 8 (tính đúng, thời gian, trường hợp) | trần 50 |
| 6 | `s06-02` → `s06-05` | 8 (chi phí, $\rho$, $q$) | dời xuống, thành trang chữ đọc số từ ví dụ |
| 7 | `s06-06` | 10 | lời giải đi từ ví dụ ra tổng quát |

Không thêm, không bớt trang nào; mạch 6 vẫn 7 trang và phần giảng vẫn 72 trang. Có thêm một hình (bốn reducer cho trang chạy tay); hình `nhan-ban-slide.svg` chỉ dời trang. Cần cập nhật theo:
- phần chung mục 0.9: câu hỏi mạch 6 vẫn trả lời ở fragment 1 của trang chạy tay;
- bảng thuật ngữ: $\rho$, $q$ xuất hiện lần đầu ở trang chi phí mới;
- mục 4.2: thêm nhãn và dòng thay số cho $H=\rho\lvert\mathcal I\rvert$;
- liên kết 6 → 7: số $2\cdot10^9$ nay nằm ở trang chi phí mới.

## 5. Chấm điểm

Mục Kể lại như sinh viên còn nhiều chỗ "không rút ra được": vì sao cần vấn đề, vì sao mang $j$, khác nhân theo hàng ở đâu, $\mathcal I$, $\rho q$. Vì vậy hai tiêu chí đầu và tiêu chí liên kết ví dụ–toán đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 6 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7 |
