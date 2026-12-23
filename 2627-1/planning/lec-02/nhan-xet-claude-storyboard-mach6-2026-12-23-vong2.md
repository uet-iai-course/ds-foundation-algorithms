# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Nhân hai ma trận theo ô", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `2d13b51` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach6-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Nhân hai ma trận theo ô", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc xong storyboard mạch 6, nhận xét lần trước, phần chung và các mục §1.4, §6 của ghi chú. Báo cáo ở dưới.

# Rà soát storyboard mạch 6 (bản sửa) — Nhân hai ma trận theo ô

## 1. Kể lại như sinh viên

*Chỉ dựa vào mục "Mặt trang" và hình dự kiến của `s06-00` … `s06-06`.*

### 1.1 Ý đồ của phần này

Ở mạch 4–5, khi nhân ma trận với véc-tơ, mỗi bản ghi chỉ được gửi đi một lần. Tích hai ma trận thì khác: một phần tử góp vào $N$ ô của tích (`s06-00`, `s06-01`), nên Map phải gửi nhiều bản sao. Mạch đi theo thứ tự: nhắc công thức của ô, chọn khóa là ô, viết mã giả, chạy tay trên hai ma trận $2\times2$ ra $AB$. Sau đó là tính đúng, đo chi phí bằng $\rho$ và $q$ (ra $H$ gấp $N$ lần $I$), cuối cùng là bài tập tính $C$.

Những chỗ tôi chưa kể được:
- **Vì sao phải đo bằng $q$.** `s06-05` định nghĩa $q$ nhưng không nói $q$ nhỏ thì được lợi gì. *Không rút ra được từ trang chiếu* (`s06-05`).
- **Lead nói sai một nửa.** Theo lead, mỗi phần tử góp vào "cả một hàng ô". Câu này chỉ đúng với phần tử của $A$; phần tử của $B$ góp vào một cột (`s06-00`).

### 1.2 Thuật toán NHÂN-MA-TRẬN-MỘT-CÔNG-VIỆC

- **Ý tưởng trong một câu.** Lấy mỗi ô $(i,k)$ của tích làm khóa và gửi mỗi phần tử tới mọi ô cần nó. Khi đó reducer của ô $(i,k)$ có đủ hàng $i$ của $A$ và cột $k$ của $B$ để tự tính tổng.
  - Ở `s06-01` tôi chỉ thấy "Khóa là ô $(i,k)$." mà không biết *vì sao* chọn khóa này. Phải đọc tới dòng "Bất biến" ở `s06-04` tôi mới hiểu khóa này gom đủ hàng và cột. *Không rút ra được từ trang ý tưởng* (`s06-01`).
- **Kể bằng lời từng bước** (`s06-02`, `s06-03`):
  1. Map đọc một bản ghi.
     - Nếu là phần tử của $A$ ở hàng $i$, nó gửi một bản sao tới từng ô của hàng $i$.
     - Nếu là phần tử của $B$ ở cột $k$, nó gửi một bản sao tới từng ô của cột $k$.
     - Mỗi bản sao ghi kèm tên ma trận và chỉ số $j$.
     - Ví dụ: phần tử $2$ ở hàng 1 của $A$ đi tới ô (1,1) và (1,2). Tám bản ghi, mỗi bản ghi 2 cặp, tổng 16 cặp.
  2. Hệ thống gom các cặp theo ô. Mỗi ô nhận một danh sách theo thứ tự lộn xộn.
  3. Reducer của một ô xếp các số của $A$ theo $j$, xếp các số của $B$ theo $j$, nhân từng cặp cùng $j$ rồi cộng lại. Ô (1,1) ra $1\cdot5+2\cdot7=19$; ba ô còn lại ra 22, 43, 50. Bốn ô xếp lại đúng thành ma trận $AB$.
- **Vì sao đúng** (`s06-04`). Map gửi đủ cả hàng và cả cột, nên danh sách của ô $(i,k)$ có đúng hàng $i$ và cột $k$. Reduce ghép theo $j$, nên thứ tự đến không ảnh hưởng. Tôi kể lại được. Câu kết luận "vì vậy Reduce phát đúng $(AB)_{ik}$" không có trên mặt trang, nhưng tôi tự suy ra được.
- **Vì sao giá trị mang $j$.** Danh sách đến không theo thứ tự (dòng "Lưu ý" ở `s06-02`, lớp 2 của hình `s06-03`). Kể được.
- **Vì sao không Combine.** Ở tác vụ Map, $a_{ij}$ chưa gặp $b_{jk}$, nên chưa có gì để cộng (`s06-02`). Kể được.
- **Khác nhân theo hàng ở đâu.**
  - Số bản gửi: một lần so với $N$ bản sao. Kể được (`s06-00`).
  - Khóa (hàng hay ô) và chỗ làm phép nhân (ở Map hay ở Reduce): chỉ đoán được từ câu "chưa gặp ở Map". *Không rút ra được đầy đủ từ trang chiếu* (`s06-00`, `s06-02`).

### 1.3 Các công thức chính

| Công thức (trang) | Kể bằng lời | Kể được không? |
|---|---|---|
| $(AB)_{ik}=\sum_ja_{ij}b_{jk}$ (`s06-01`) | Ô $(i,k)$ là tổng các tích của phần tử hàng $i$ với phần tử cột $k$ cùng chỉ số $j$; ví dụ $1\cdot5+2\cdot7$ | Được |
| "$a_{ij}$ có ở $N$ ô hàng $i$" (`s06-01`) | $a_{ij}$ là thừa số của số hạng $a_{ij}b_{jk}$ trong mọi ô cùng hàng $i$ | Kể được nhưng phải tự suy. Trang chỉ cho một ví dụ là ô (1,1); không có ví dụ cho thấy cùng một số xuất hiện ở hai ô |
| $q$, $\rho$ (`s06-05`) | $q$: số giá trị nhiều nhất một reducer nhận. $\rho$: số cặp Map phát cho mỗi bản ghi | Được về nghĩa. **$q$ nhỏ thì lợi gì: không rút ra được từ trang chiếu** (`s06-05`) |
| $H=\rho\cdot\lvert\mathcal I\rvert$ (`s06-05`) | Số bản sao mỗi bản ghi nhân với số bản ghi ra tổng số cặp Map phát | Một phần. **Không rút ra được: $H$ là số cặp gửi tới Reduce, và đẳng thức chỉ đúng khi không có Combine** (`s06-05`) |
| Bảng $\rho, q, H, I$ (`s06-05`) | Dòng cấp 2 khớp ví dụ: 16/8 = 2, mỗi ô nhận 4 giá trị | Được. **Không rút ra được: $I$ là gì; vì sao bảng có cả $\lvert\mathcal I\rvert$ lẫn $I$ khi hai số bằng nhau** (`s06-05`; lần nhắc gần nhất là `s04-06`, cách hơn 10 trang) |
| $\rho=N$, $q=2N$ | Mỗi phần tử ở $N$ ô; mỗi ô nhận $N$ số của hàng và $N$ số của cột | Được, từ fragment 5 `s06-03` và hai dòng bảng |
| "Thời gian: $N^2$ reducer, mỗi reducer $N$ phép nhân" (`s06-04`) | Tổng $N^3$ phép nhân | Được |
| $C=I+H=2N^2+2N^3$ (`s06-06`) | Đọc $2N^2$ bản ghi, gửi $2N^2\cdot N$ cặp | Được (sau khi đã biết $I$, $H$ từ mạch 1) |

### 1.4 Các chỗ cần sửa trước hết

| Trang | Chỗ không rút ra được |
|---|---|
| `s06-01` | Lý do chọn khóa là ô (reducer gom đủ hàng $i$, cột $k$); không có ví dụ cho thấy một phần tử có mặt ở hai ô |
| `s06-05` | $q$ nhỏ thì lợi gì; nghĩa của $I$, $H$; điều kiện không Combine; quan hệ giữa $I$ và $\lvert\mathcal I\rvert$ |
| `s06-00` | "cả một hàng ô" sai với phần tử của $B$ |

So với lần trước, danh sách này ngắn đi nhiều: chỉ còn ba trang, và phần thuật toán (các bước, vai trò của $j$, Combine, tính đúng) đã kể lại được trọn.

---

## 2. Đối chiếu với nhận xét lần trước

| # | Đề xuất lần trước | Trang | Đã làm? | Mức độ |
|---|---|---|---|---|
| 1 | Lead nêu vấn đề, không nêu mục tiêu | `s06-00` | Đã làm | Tốt, nhưng "cả một hàng ô" chỉ đúng cho $A$ (xem §4) |
| 2 | Thêm công thức nhắc lại $(AB)_{ik}$ và $(AB)_{11}$ | `s06-01` | Đã làm | Tốt; nối được với `s01-10` |
| 3 | "hàng $i$" phải rõ là hàng của $AB$ | `s06-01` | Một phần | "$N$ ô hàng $i$" kèm tiêu đề "$N$ ô của tích" đã đủ hiểu |
| 4 | Dời hình nhân bản sang trang ý tưởng | `s06-01` | Không làm, có lý do (vượt trần 30) | Hình bốn reducer ở `s06-03` bù được, nhưng trang ý tưởng vẫn chỉ có chữ. Có cách không tốn số đếm (§4) |
| 5 | "mang $j$" chuyển sang listing, có lý do | `s06-02` | Đã làm | Tốt: "$L$ đến không theo thứ tự" |
| 6 | Dời $q$, $\rho$ xuống sau tính đúng | `s06-05` | Đã làm | Tốt; mạch ý tưởng → mã giả → chạy tay không còn bị chen ngang |
| 7 | Định nghĩa $\lvert\mathcal I\rvert$; tránh $Z$, $L_\kappa$ | `s06-05` | Đã làm | Tốt; định nghĩa bằng lời thay ký hiệu |
| 8 | Nói vì sao cần $q$ nhỏ | `s06-05` | **Chưa làm** | Còn là chỗ "không rút ra được" |
| 9 | Nhắc nghĩa $I$, $H$ (không Combine) | `s06-05` | **Chưa làm** | Lệch NT9 (dùng lại sau hơn năm trang) |
| 10 | Bảng có hàng của ví dụ $2\times2$ | `s06-05` | Đã làm | Tốt; hàng nhân theo hàng dời ra ghi chú diễn giả, chấp nhận được |
| 11 | Bỏ $\rho q=2N^2$ | `s06-05` | Đã làm | Chuyển sang `s07-03`, đúng chỗ |
| 12 | Nhãn bước `▷ chạy Map`, `▷ chạy Reduce` trong listing | `s06-02` | **Chưa làm** | Không nhắc lại lý do; ba fragment của `s06-03` mang tên bước mà listing không có |
| 13 | Chú thích ma trận thưa | `s06-02` | Đã làm | Đạt |
| 14 | "Lưu ý:" đủ hai điểm cài đặt | `s06-02` | Đã làm | Tốt; "chưa gặp ở Map" vừa là lý do vừa là chỗ khác nhân theo hàng |
| 15 | Chạy tay: $A$, $B$ trên trang; hình bốn reducer; cặp Map cụ thể; danh sách xáo trộn; $a'$, $b'$; F5 có số | `s06-03` | Phần lớn | Thiếu nội dung danh sách xáo trộn cụ thể, nhãn $a'$/$b'$, và F5 chưa thay số |
| 16 | Tính đúng: bất biến, cách giữ, thời gian, các trường hợp | `s06-04` | Phần lớn | Có bất biến, cách giữ và thời gian; **thiếu tốt nhất / xấu nhất / trung bình** |
| 17 | Lời giải bài tập đi từ ví dụ ra tổng quát | `s06-06` | Đã làm | Tốt; bài tập không còn hiển nhiên vì `s06-05` không ghi sẵn công thức tổng quát |
| 18 | Cập nhật phần chung (thuật ngữ, liên kết 6 → 7, hình) | chung | Đã làm | Khớp: $\rho$, $q$ ở `s06-05`; liên kết 6 → 7 trỏ `s06-05`; bỏ `nhan-ban` |

Phần lớn đề xuất đã được làm và làm đúng ý, nhất là ba điểm nặng nhất lần trước: thứ tự các trang, trang chạy tay có hình và trang tính đúng có bất biến. Phần còn sót tập trung ở trang chi phí `s06-05`.

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Hiện trạng | Lệch |
|---|---|---|---|
| 1–3 Bài toán, ví dụ, ứng dụng | mạch 1; nhắc lại ở `s06-01` | Ứng dụng không lặp lại, đúng quy định. Bài toán và ví dụ được nhắc bằng công thức hiển thị | Không lệch |
| 4 Tính chất (có chứng minh) | `s06-01` | Phát biểu kèm công thức | **Lệch nhẹ:** phần chứng minh (một phần tử là thừa số trong mọi ô cùng hàng) để sinh viên tự suy; thiếu ví dụ một số xuất hiện ở hai ô. Sửa được bằng công thức hiển thị, không tốn số đếm (§4) |
| 5 Ý tưởng | `s06-01` | "Khóa là ô $(i,k)$." | **Lệch:** thiếu lý do của ý tưởng; trang ý tưởng không có hình hay biểu diễn thứ hai |
| 6 Mã giả | `s06-02` | Ba thủ tục có tên, gọi lại CÔNG-VIỆC-MAPREDUCE | Đạt. Nhỏ: thiếu nhãn bước để nối với các fragment của trang sau |
| Chạy tay ngay sau mã giả, hiện dần | `s06-03` | Hình bốn lớp và một dòng đếm, đúng vị trí | Đạt. Hình chưa ghi số dòng listing ở từng lớp, như `s02-05` đã làm |
| 7 Cài đặt | "Lưu ý:" ở `s06-02` | Hai điểm, không mã | Đạt. Việc điền 0 cho ô vắng (ma trận thưa, ghi chú §1.4) đưa vào ghi chú diễn giả là đủ |
| 8 Đánh giá | `s06-04`, `s06-05` | Có bất biến và cách giữ, thời gian, $\rho$, $q$, $H$ | **Lệch:** (a) không có tốt nhất / xấu nhất / trung bình; (b) bộ nhớ ($q=2N$) chỉ có số, không gọi là bộ nhớ một máy |
| 9 Cải tiến | mạch 7 | Vòng rút gọn ở mạch 7 | Đạt |
| 10 Bài tập cuối mạch | `s06-06` | Bài tập 02.4, lời giải hai bước | Đạt |

Thuật toán chính đi đủ vòng. Không có thuật toán phụ trong mạch 6.

---

## 4. Góp ý theo trang

Mọi đề xuất dưới đây giữ nguyên 7 trang; phần giảng vẫn 72 trang, không cần gộp hay bỏ trang nào. Số đếm là ước của tôi theo quy tắc NT17, cần đo lại bằng cổng `chk-sb-dem.py`.

### `lec02-s06-00`
- **Vấn đề.** "mỗi phần tử góp vào cả một hàng ô" sai với $b_{jk}$, vì phần tử của $B$ góp vào một cột. Sinh viên sẽ đem câu này đối chiếu với `s06-01` và thấy vênh.
- **Đề xuất lead** (khoảng 22 âm tiết): "Nhân theo hàng gửi mỗi bản ghi một lần; trong tích hai ma trận, mỗi phần tử góp vào $N$ ô."

### `lec02-s06-01` — tính chất và ý tưởng
- **Vấn đề.**
  - Có công thức nhưng không có trường hợp nào cho *thấy* một phần tử nằm trong hai ô.
  - "Khóa là ô" không có lý do.
  - Trang ý tưởng không có biểu diễn thứ hai.
- **Đề xuất: không cần hình, không tốn số đếm.** Thay công thức hiển thị một dòng bằng `aligned` bốn dòng (công thức hiển thị không tính vào số đếm):
  $$\begin{aligned}(AB)_{ik}&=\textstyle\sum_ja_{ij}b_{jk}\\(AB)_{11}&=1\cdot5+\boxed{2}\cdot\boxed{7}\\(AB)_{12}&=1\cdot6+\boxed{2}\cdot8\\(AB)_{21}&=3\cdot5+4\cdot\boxed{7}\end{aligned}$$
  - Khung quanh $2=a_{12}$ cho thấy nó có mặt ở hai ô của hàng 1. Khung quanh $7=b_{21}$ cho thấy nó có mặt ở hai ô của cột 1.
  - Dùng `\boxed` chứ không dùng màu, vì màu đã dành cho $I$, $H$, $\rho$, $q$ (NT32).
  - Bốn dòng này là chứng minh trực quan của tính chất (bước 4) cho $N=2$. Chúng cũng nối thẳng với câu hỏi tự kiểm tra về $b_{21}$ ở `s01-10`.
- **Dòng ý tưởng có lý do:** thay "Khóa là ô $(i,k)$." bằng "Khóa là ô $(i,k)$: gom hàng $i$ của $A$, cột $k$ của $B$." (+7 từ). Bù lại:
  - bỏ nhãn "**Nhắc lại:**" (−2), vì bốn dòng `aligned` đã tự nói là công thức cũ;
  - rút "8 bản ghi" khỏi hộp câu hỏi (−3), vì sinh viên đếm được ngay $4+4$;
  - ước tổng ≈ 38, dưới trần 40.

### `lec02-s06-02` — listing
- Thêm dòng chú thích ngay sau dòng 1 của NHÂN-MA-TRẬN-MỘT-CÔNG-VIỆC: `▷ gồm chạy Map, phân phối và nhóm, chạy Reduce`. Cột trái lên 13 dòng, vẫn ≤ 14. Ba nhãn này chính là tên ba fragment ở `s06-03`, và sinh viên không phải nhớ lại `s02-03`, cách khoảng 40 trang.
- Thêm `▷ xếp theo j` sau dòng 2 của REDUCE-TÍCH-VÔ-HƯỚNG (cột phải 6 dòng). Chú thích này nối với nhãn «ghép theo $j$» ở lớp 3 của hình.
- "**Lưu ý:** giá trị mang tên ma trận và $j$: $L$ đến không theo thứ tự." Thay dấu hai chấm thứ hai bằng "vì" để đọc ra quan hệ nhân quả.

### `lec02-s06-03` — chạy tay ▶
- Đây là trang tiến bộ nhất của mạch. Còn bốn chỗ cần ghi rõ cho người vẽ hình:
  - **Lớp 2: ghi cụ thể danh sách xáo trộn** trong storyboard và mục 5 của phần chung. Ví dụ hộp (1,1): $(\mathrm B,2,7)$, $(\mathrm A,1,1)$, $(\mathrm B,1,5)$, $(\mathrm A,2,2)$; ba hộp còn lại mỗi hộp một thứ tự khác. Nếu không ghi, người vẽ dễ xếp sẵn theo $j$ và vai trò của $j$ sẽ biến mất.
  - **Lớp 3:** thêm hai nhãn «$a'$: 1, 2» và «$b'$: 5, 7» dưới hộp (1,1), ứng với dòng 1–2 của REDUCE. Ghi số dòng listing ở góc mỗi lớp («MAP dòng 1–2», «REDUCE dòng 1–3»), như hình `vet-hai-van-ban` của `s02-05`.
  - **Lớp 1:** vẽ $A$, $B$ thành hai lưới nhỏ trong SVG, ô $2$ và ô $7$ viền đậm, mũi tên đi thẳng từ ô đó tới hai hộp reducer. Mũi tên không thể nối từ công thức KaTeX ngoài hình vào SVG. Nếu vẽ $A$, $B$ trong hình thì có thể bỏ công thức hiển thị; số đếm không đổi.
  - **Fragment 5 thay số:** "Mỗi ô nhận $4=2N$ giá trị; mỗi phần tử ở $2=N$ ô." Dòng này là cầu nối trực tiếp tới cột $q$, $\rho$ của bảng `s06-05`.

### `lec02-s06-04` — tính đúng
- Bất biến và cách giữ đã đạt. Còn hai điều:
  - không có câu "nên Reduce phát $(AB)_{ik}$", tức kết luận của Mệnh đề 02.35;
  - không có ý tốt nhất / xấu nhất / trung bình.
- **Đề xuất viết lại** (ước ≈ 50, trần 50):
  - "**Bất biến:** $L_{(i,k)}$ gồm đúng hàng $i$ của $A$, cột $k$ của $B$."
  - "Map giữ bất biến: $a_{ij}$ tới mọi ô hàng $i$, $b_{jk}$ tới mọi ô cột $k$."
  - "Reduce ghép theo $j$ nên ra $(AB)_{ik}$, thứ tự nào cũng được."
  - "Thời gian: $N^3$ phép nhân trên $N^2$ reducer; số đếm chỉ phụ thuộc $N$."
- Câu cuối trả lời bước 8 cho ma trận đặc: không có trường hợp tốt hay xấu, vì mọi đầu vào cấp $N$ có cùng số đếm. Ý "ma trận thưa: các số là cận trên" đưa vào ghi chú diễn giả, vì listing đã có chú thích ma trận thưa.

### `lec02-s06-05` — chi phí
- **Vấn đề.**
  - Không nói $q$ nhỏ thì lợi gì.
  - $I$ không được nhắc nghĩa (NT9).
  - $H=\rho\lvert\mathcal I\rvert$ không nói điều kiện không Combine.
  - Bảng có cả $\lvert\mathcal I\rvert$ lẫn $I$ bằng nhau mà không nói vì sao.
- **Đề xuất** (giữ ≈ 40):
  - Gộp dòng "$\lvert\mathcal I\rvert$: số bản ghi." vào định nghĩa $\rho$: "Tỷ lệ nhân bản (replication rate) $\tC\rho$: số cặp Map phát chia cho số bản ghi $\lvert\mathcal I\rvert$." (tiết kiệm ≈ 2 từ).
  - Đầu cột bảng ghi $\tA I=\lvert\mathcal I\rvert$ (mỗi bản ghi đọc một lần). Ô $H$ ghi $2\cdot8=16$ và $1000\cdot2\cdot10^6$, làm luôn dòng thay số của $H=\rho\lvert\mathcal I\rvert$ (mục 4.2 phần chung). Số trong ô không tính.
  - Dòng trực quan: "**Trực quan.** $\tD q=2N$ vừa bộ nhớ một máy, nhưng $\tB H$ gấp $N$ lần $\tA I$." (+4 từ). Câu này trả lời "vì sao đo $q$", và câu "nhưng" mở thẳng sang mạch 7.
  - Ghi "(không Combine)" sau công thức hiển thị. Đặt trong `\text{}` thì phạm quy tắc "không chữ Việt trong `\text{}`", nên viết ở dòng chữ ngay dưới, khoảng 2 từ.
  - Ghi chú diễn giả: nhắc $I$ là bản ghi đọc vào Map, $H$ là cặp gửi tới Reduce; nói rõ "reducer" là một khóa cùng danh sách của nó, không phải một tác vụ Reduce. Sinh viên dễ lẫn với $r$ tác vụ.

### `lec02-s06-06` — bài tập 02.4
- Đạt. Có thể thêm vào lời giải "phần lớn là $H$" (2–3 từ, trần 40, hiện ≈ 26). Ý này nối với dòng trực quan của `s06-05` và với dòng dẫn "2 tỷ cặp" của `s07-00`.

---

## 5. Tóm tắt

- **Đã sửa tốt:**
  - thứ tự ý tưởng → mã giả → chạy tay → tính đúng → chi phí;
  - công thức nhắc lại;
  - lý do mang $j$ và lý do không Combine;
  - hình bốn reducer xếp như $AB$, có danh sách xáo trộn và lời giải câu hỏi ở fragment 1;
  - trang tính đúng có bất biến và cách giữ;
  - bảng chi phí có hàng ví dụ;
  - bài tập không còn hiển nhiên.
- **Còn phải sửa, theo thứ tự ưu tiên:**
  1. `s06-05`: vì sao cần $q$ nhỏ; nhắc nghĩa $I$, $H$ và điều kiện không Combine.
  2. `s06-01`: lý do chọn khóa là ô; bốn dòng `aligned` có khung để thấy tính chất.
  3. `s06-04`: kết luận $(AB)_{ik}$; ý tốt nhất / xấu nhất / trung bình.
  4. `s06-03`: ghi cụ thể danh sách xáo trộn, $a'$/$b'$, số dòng listing; F5 thay số.
  5. `s06-00`: sửa "cả một hàng ô".
  6. `s06-02`: nhãn bước trong listing.
- **Số trang:** không đề xuất thêm trang; mạch 6 vẫn 7 trang, phần giảng vẫn 72.

## 6. Chấm điểm

Mục Kể lại như sinh viên làm được gần trọn phần thuật toán. Vẫn còn ba chỗ "không rút ra được": lý do của khóa ở `s06-01`, vì sao cần $q$ nhỏ, và nghĩa của $I$, $H$ ở `s06-05`. Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" chưa đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |
