# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Nhân hai ma trận theo ô", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `e399cc5` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach6-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Rà soát storyboard mạch 6, bản sửa vòng 3: Nhân hai ma trận theo ô

Tôi đã đọc `storyboard-mach.md`, `nhan-xet-truoc.md`, `storyboard-chung.md`, cùng §1.4, §4.1 và §6 của `ghi-chu.md`. Mã trang viết gọn: `s06-01` nghĩa là `lec02-s06-01`.

---

## 1. Kể lại như sinh viên

*Chỉ dựa vào mục "Mặt trang" và hình dự kiến của `s06-00` … `s06-06`.*

### 1.1 Ý đồ của phần này

Ở mạch trước, nhân theo hàng gửi mỗi bản ghi đúng một lần. Trong tích hai ma trận thì mỗi phần tử góp vào $N$ ô, nên Map phải gửi nhiều bản sao (`s06-00`, `s06-01`). Mạch này đi theo thứ tự: nhắc công thức của một ô, chọn khóa là ô, viết mã giả, chạy tay trên hai ma trận $2\times2$ ra $AB=\begin{bmatrix}19&22\\43&50\end{bmatrix}$, chứng minh đúng, đo chi phí bằng $\rho$ và $q$, rồi làm bài tập. Bài tập cho thấy $C=2N^2+2N^3$ và phần lớn là $H$.

Những chỗ tôi chưa kể được:
- **Vì sao phải đổi cách làm, không nhân ngay ở Map như mạch 4.** Mặt trang chỉ có câu "$a_{ij}$ chưa gặp $b_{jk}$ ở Map" (`s06-02`). Tôi đoán ra rằng phép nhân dời sang Reduce. Nhưng vì sao không nạp $B$ vào bộ nhớ của Map như đã làm với $v$ thì **không rút ra được từ trang chiếu** (`s06-00`, `s06-01`).
- **$H$ lớn thì xấu ở đâu, $q$ nhỏ thì lợi gì.** **Không rút ra được từ trang chiếu** (`s06-05`). Tôi thấy $q=2000$ ở cấp 1000 nhưng không biết con số này lớn hay nhỏ.

### 1.2 Thuật toán NHÂN-MA-TRẬN-MỘT-CÔNG-VIỆC

- **Ý tưởng trong một câu.** Lấy mỗi ô $(i,k)$ của tích làm khóa, để reducer của ô đó gom đủ hàng $i$ của $A$ và cột $k$ của $B$ rồi tự tính tổng (`s06-01`). **Kể được.** Lần trước chỗ này còn thiếu lý do.
- **Từng bước** (`s06-02`, `s06-03`):
  1. **Chạy Map.** Một phần tử của $A$ ở hàng $i$ được gửi một bản sao tới mỗi ô của hàng $i$. Một phần tử của $B$ ở cột $k$ được gửi tới mỗi ô của cột $k$. Mỗi bản sao ghi kèm tên ma trận và chỉ số $j$. Ví dụ: số 2 ở hàng 1 của $A$ đi tới ô (1,1) và (1,2); số 7 đi tới ô (1,1) và (2,1). Tám bản ghi, mỗi bản ghi 2 cặp, tổng 16 cặp.
  2. **Phân phối và nhóm.** Mỗi ô nhận một danh sách bốn giá trị theo thứ tự lộn xộn, ví dụ ô (1,1) nhận $(\mathrm B,2,7),(\mathrm A,1,1),\dots$
  3. **Chạy Reduce.** Reducer đặt các số của $A$ vào chỗ theo $j$ (được 1, 2), các số của $B$ cũng vậy (được 5, 7), nhân từng cặp cùng $j$ rồi cộng: $19$. Ba ô kia ra 22, 43, 50, và bốn hộp xếp lại đúng thành $AB$.
- **Vì sao đúng** (`s06-04`). Map gửi đủ cả hàng và cả cột, nên danh sách của ô $(i,k)$ có đúng hàng $i$ và cột $k$. Reduce ghép theo $j$, nên thứ tự đến không ảnh hưởng. **Kể được.**
- **Vì sao mang $j$; vì sao không Combine** (`s06-02`). **Kể được.**
- **Khác nhân theo hàng ở đâu.**
  - Số bản gửi: một lần so với $N$ lần. **Kể được** (`s06-00`).
  - Chỗ làm phép nhân (Map hay Reduce) và lý do: chỉ suy ra được một nửa (xem §1.1).

### 1.3 Các công thức chính

| Công thức (trang) | Kể bằng lời | Kể được không? |
|---|---|---|
| $(AB)_{ik}=\sum_ja_{ij}b_{jk}$ cùng ba dòng thay số có khung (`s06-01`) | Ô $(i,k)$ là tổng các tích "phần tử hàng $i$ nhân phần tử cột $k$" cùng $j$. Số 2 có khung nằm ở ô 19 và ô 22; số 7 nằm ở ô 19 và ô 43. Vậy một phần tử có mặt ở hai ô | Được. Có một chỗ phải nhớ lại: trang không cho thấy 2 là $a_{12}$ và 7 là $b_{21}$, vì $A$, $B$ chỉ hiện ở `s01-10` và ở hình `s06-03` (sau trang này) |
| "$a_{ij}$ ở $N$ ô hàng $i$; $b_{jk}$ ở $N$ ô cột $k$" (`s06-01`) | Phần tử của $A$ là thừa số trong mọi ô cùng hàng; phần tử của $B$ là thừa số trong mọi ô cùng cột | Được, nhờ các khung |
| F5: "$4=2N$ giá trị; $2=N$ ô" (`s06-03`) | Mỗi reducer nhận $N$ số của hàng và $N$ số của cột; mỗi phần tử có $N$ bản sao | Được |
| $q$, $\rho$ (`s06-05`) | $q$: số giá trị nhiều nhất một reducer nhận. $\rho$: số cặp Map phát cho mỗi bản ghi | Được về nghĩa. **$q$ nhỏ thì lợi gì: không rút ra được từ trang chiếu** (`s06-05`) |
| $\rho=\lvert Z\rvert/\lvert\mathcal I\rvert$ (`s06-05`) | Số cặp chia số bản ghi | Một phần. **$Z$ không được định nghĩa trên trang; lần cuối nó xuất hiện là listing `s02-03`** (`s06-05`). Đề xuất lần trước là tránh $Z$, nên đây là bước lùi |
| $H=\rho\cdot\lvert\mathcal I\rvert$, "Không Combine" (`s06-05`) | Số bản sao mỗi bản ghi nhân số bản ghi | Một phần. **Không rút ra được: $H$ là lượng gửi qua mạng tới Reduce; $I$ là lượng đọc vào Map** (`s06-05`, lần nhắc gần nhất cách hơn 10 trang) |
| Bảng cấp 2, cấp 1000 (`s06-05`) | Hàng cấp 2 khớp ví dụ: 2, 4, 16, 8 | Được. Ô $H$ cấp 1000 chỉ ghi phép nhân, không ghi kết quả $2\cdot10^9$, trong khi `s07-00` mở bằng "2 tỷ cặp" |
| "Mỗi giá trị gửi đi dùng cho 1 phép nhân" (`s06-05`) | Kiểm được trên lớp 3: bốn giá trị, hai phép nhân | Được về nghĩa. **Câu này nói lên điều gì (lãng phí? tối ưu?) thì không rút ra được từ trang chiếu** (`s06-05`) |
| "$N^3$ phép nhân trên $N^2$ reducer" (`s06-04`) | Mỗi reducer làm $N$ phép nhân | Được |
| $C=I+H=2N^2+2N^3$ (`s06-06`) | Đọc $2N^2$ bản ghi, gửi $2N^3$ cặp; phần lớn là phần gửi | Được |

### 1.4 Các chỗ cần sửa trước hết

| Trang | Chỗ không rút ra được |
|---|---|
| `s06-05` | Vì sao cần $q$ nhỏ (bộ nhớ một máy); $H$, $I$ đo gì; $Z$ chưa định nghĩa; câu Trực quan không nói ra hệ quả |
| `s06-01` / `s06-02` | Vì sao phép nhân phải dời sang Reduce: hai thừa số nằm ở hai bản ghi, và $B$ lớn như $A$ nên không nạp vào Map như $v$ được |
| `s06-01` | Không thấy 2 là $a_{12}$ và 7 là $b_{21}$ (nhỏ) |

So với vòng trước: phần thuật toán đã kể lại được trọn vẹn. Chỗ còn hổng dồn về trang chi phí `s06-05`, cộng thêm một ý so sánh với mạch 4.

---

## 2. Đối chiếu với nhận xét lần trước

| # | Đề xuất lần trước | Trang | Đã làm? | Mức độ |
|---|---|---|---|---|
| 1 | Sửa lead "cả một hàng ô" thành "góp vào $N$ ô" | `s06-00` | Đã làm | Tốt. **Nhưng** liên kết 5 → 6 ở `storyboard-chung.md` §1 vẫn ghi "mỗi phần tử góp vào cả một hàng ô" |
| 2 | `aligned` bốn dòng có `\boxed` | `s06-01` | Đã làm, đúng nguyên văn | Tốt: là chứng minh trực quan của tính chất cho $N=2$ |
| 3 | Dòng khóa có lý do: "gom hàng $i$ của $A$, cột $k$ của $B$" | `s06-01` | Đã làm | Tốt. Đã bù số đếm bằng cách bỏ "Nhắc lại:" và "8 bản ghi" |
| 4 | Chú thích ba bước trong listing | `s06-02` | Đã làm (thêm "không Combine") | Tốt: tên ba bước khớp tên các lớp của hình |
| 5 | `▷ xếp theo j` | `s06-02` | Đã làm | Đạt. Chữ "xếp" dễ hiểu thành "sắp xếp" (xem §4) |
| 6 | "Lưu ý" dùng "vì" | `s06-02` | Đã làm | Tốt |
| 7 | Ghi cụ thể danh sách xáo trộn ở lớp 2 | `s06-03` | Phần lớn | Ô (1,1) đã ghi cụ thể; ba ô kia chỉ ghi "tương tự", người vẽ vẫn có thể xếp sẵn |
| 8 | Nhãn $a'$, $b'$ và số dòng listing ở góc lớp | `s06-03` | Đã làm | Có một lỗi: nhãn «dòng 4 của công việc» trỏ tới listing `s02-03`, không phải listing `s06-02` |
| 9 | Vẽ $A$, $B$ trong SVG, ô 2 và 7 viền đậm, mũi tên tới reducer | `s06-03` | Một phần | $A$, $B$ có trong SVG, nhưng chưa ghi viền đậm ô 2 và ô 7 cho khớp `\boxed` ở `s06-01` |
| 10 | F5 thay số $4=2N$, $2=N$ | `s06-03` | Đã làm | Tốt |
| 11 | Viết lại tính đúng, có kết luận $(AB)_{ik}$, ý tốt nhất / xấu nhất | `s06-04` | Đã làm | Tốt. Ý tốt nhất / xấu nhất chỉ ngầm qua "chỉ phụ thuộc $N$" |
| 12 | `s06-05`: gộp $\lvert\mathcal I\rvert$; tiêu đề cột $I=\lvert\mathcal I\rvert$; ô $H$ ghi phép nhân; "Không Combine" ở dòng chữ | `s06-05` | Đã làm | Có tác dụng phụ: công thức hiển thị đưa $\lvert Z\rvert$ trở lại mà không định nghĩa |
| 13 | Trực quan "$q=2N$ vừa bộ nhớ một máy, nhưng $H$ gấp $N$ lần $I$" | `s06-05` | **Không làm** (dời sang ghi chú diễn giả vì vượt 40) | Thay bằng "mỗi giá trị gửi đi dùng cho 1 phép nhân". Câu này nối tốt sang mạch 7, nhưng hai lỗ hổng lâu nay ($q$ để làm gì; $H$ đo gì) vẫn còn: **ba vòng liên tiếp chưa lên mặt trang** |
| 14 | "Phần lớn là $H$" | `s06-06` | Đã làm | Đạt. Nên có số, xem §4 |

Phần lớn đề xuất đã được làm sát ý. Trang ý tưởng, listing và chạy tay giờ đã ở mức tốt. Đề xuất duy nhất bị bỏ là đề xuất quan trọng nhất của trang chi phí.

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Hiện trạng | Lệch? |
|---|---|---|---|
| 1–3 Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-10`, `s01-11`); nhắc lại bằng số ở `s06-01` | Ứng dụng không lặp lại, đúng quy định | Không |
| 4 Tính chất, có chứng minh | `s06-01` | Công thức tổng quát cùng ba dòng thay số có khung | Đạt cho tính chất "góp vào $N$ ô". **Thiếu tính chất thứ hai**: hai thừa số của mỗi số hạng nằm ở hai bản ghi khác nhau (ghi chú §6.1, câu đầu). Đây chính là lý do không nhân được ở Map và không Combine được |
| 5 Ý tưởng | `s06-01` | Khóa là ô, có lý do | Đạt. Trang không có hình, nhưng `aligned` có khung đóng vai biểu diễn thứ hai |
| 6 Mã giả | `s06-02` | Ba thủ tục có tên, gọi lại CÔNG-VIỆC-MAPREDUCE, chú thích ba bước | Đạt |
| Chạy tay ngay sau mã giả, hiện dần | `s06-03` | Bốn lớp và một dòng đếm | Đạt; còn lỗi nhãn góc lớp 2 |
| 7 Cài đặt | "Lưu ý" ở `s06-02` | Đặt **trước** chạy tay | **Lệch thứ tự**, nhưng đã ghi ngoại lệ ở phần chung, mục 0.7 và mục 11. Nội dung thì nghiêng về thiết kế giá trị hơn là cài đặt. Các điểm cài đặt thật (bản ghi $B$ có chỉ số đầu là $j$, không phải $i$; $a'$, $b'$ là bảng tra theo $j$, không phải danh sách cần sắp; điền 0 cho ô vắng khi ma trận thưa) chưa có trên mặt trang lẫn ghi chú diễn giả |
| 8 Đánh giá | `s06-04`, `s06-05` | Có bất biến và cách giữ, thời gian, $\rho$, $q$, $H$ | **Lệch nhẹ:** (a) bộ nhớ: $q=2N$ có trên trang, nhưng không chỗ nào gọi đó là bộ nhớ một reducer; (b) tốt nhất / xấu nhất / trung bình chỉ ngầm qua "chỉ phụ thuộc $N$" |
| 9 Cải tiến | mạch 7 | Vòng rút gọn | Đạt; cầu nối là `s06-05`, `s06-06` |
| 10 Bài tập cuối mạch | `s06-06` | Bài tập 02.4, lời giải đi từ ví dụ ra tổng quát | Đạt |

Thuật toán chính đi đủ vòng. Mạch 6 không có thuật toán phụ.

---

## 4. Góp ý theo trang

Mọi đề xuất giữ nguyên 7 trang. Phần giảng vẫn 72 trang, không gộp hay bỏ trang nào. Số đếm là ước của tôi theo NT17, cần đo lại bằng `chk-sb-dem.py`.

### `s06-00`
Đạt. Không cần sửa mặt trang. Chỉ cần đồng bộ dòng liên kết 5 → 6 ở phần chung (§5 dưới đây).

### `s06-01`: tính chất và ý tưởng
- **Thêm $A$, $B$ làm dòng đầu của `aligned`**, viền cùng kiểu khung:
  $A=\begin{bmatrix}1&\boxed2\\3&4\end{bmatrix},\ B=\begin{bmatrix}5&6\\\boxed7&8\end{bmatrix}$.
  - `aligned` lên 5 dòng, vẫn trong trần.
  - Công thức hiển thị không tính số đếm.
  - Sinh viên thấy ngay "2 ở hàng 1 của $A$ có mặt ở hai ô của hàng 1; 7 ở cột 1 của $B$ có mặt ở hai ô của cột 1". Đó chính là câu "$a_{ij}$ ở $N$ ô hàng $i$" được vẽ ra.
- Hộp câu hỏi giữ nguyên.

### `s06-02`: listing
- **Thay** "Không Combine: $a_{ij}$ chưa gặp $b_{jk}$ ở Map." **bằng** "Không Combine: $a_{ij}$, $b_{jk}$ ở hai bản ghi, chỉ gặp ở Reduce."
  - Tăng khoảng 2, ước ≈ 40, đúng trần.
  - Câu mới nêu luôn chỗ làm phép nhân, tức là điểm khác mạch 4.
  - Lý do không nạp $B$ vào Map như $v$ ($B$ có $N^2$ số, lớn ngang $A$) đặt ở ghi chú diễn giả.
- Đổi `▷ a', b' xếp theo j` thành `▷ a', b' đánh chỉ số theo j`.
  - Chữ trong `<pre>` không tính.
  - Tránh hiểu nhầm là có bước sắp xếp.
- Ghi chú diễn giả thêm hai điểm cài đặt (bước 7):
  - với bản ghi của $B$, chỉ số đầu là $j$;
  - ma trận thưa thì ô không nhận giá trị nào được điền 0 sau công việc.

### `s06-03`: chạy tay ▶
Đây vẫn là trang tốt nhất của mạch. Còn bốn điểm cần ghi rõ cho người vẽ hình:

1. **Lớp 1.** Trong hai lưới $A$, $B$ ở góc, ô 2 và ô 7 viền đậm, cùng kiểu với khung ở `s06-01`. Hai mũi tên đi từ ô 2 tới hộp (1,1), (1,2); hai mũi tên từ ô 7 tới hộp (1,1), (2,1). Nhãn «16 cặp».
2. **Lớp 2: ghi đủ bốn danh sách xáo trộn**, thay chữ "tương tự":
   - (1,1): $(\mathrm B,2,7),(\mathrm A,1,1),(\mathrm B,1,5),(\mathrm A,2,2)$ (đã có);
   - (1,2): $(\mathrm A,2,2),(\mathrm B,1,6),(\mathrm A,1,1),(\mathrm B,2,8)$;
   - (2,1): $(\mathrm A,1,3),(\mathrm B,2,7),(\mathrm A,2,4),(\mathrm B,1,5)$;
   - (2,2): $(\mathrm B,2,8),(\mathrm A,2,4),(\mathrm B,1,6),(\mathrm A,1,3)$.

   Nhãn góc lớp này đổi từ «dòng 4 của công việc» thành **«phân phối và nhóm»** (4 âm tiết), khớp chú thích ▷ ở dòng 1 của listing `s06-02`. Sinh viên không phải lật lại `s02-03`.
3. **Lớp 3: vẽ phép ghép theo $j$ thành hình.**
   - Dưới hộp (1,1) vẽ hai hàng ô, đầu cột ghi «j = 1», «j = 2».
   - Hàng «$a'$» có ô 1, ô 2; hàng «$b'$» có ô 5, ô 7. Mũi tên mảnh nối từ từng phần tử của danh sách xáo trộn ở lớp 2 vào đúng ô theo $j$.
   - Dưới mỗi cột ghi tích 5 và 14, ngoặc gộp «19».
   - Sinh viên *thấy* $j$ làm việc của địa chỉ, và thấy tích vô hướng là "cột đè cột".
   - Hình này cũng đặt sẵn câu Trực quan của `s06-05`: mỗi giá trị dùng đúng một lần.
4. **Lớp 4.** Ngoặc quanh bốn hộp, nhãn «= AB». Đây là phần kiểm tra lại của Ví dụ 02.14.

Số đếm không đổi (≈ 14), vì mọi thêm bớt đều nằm trong SVG và các nhãn ≤ 5 âm tiết.

### `s06-04`: tính đúng
- Đổi "…, chỉ phụ thuộc $N$." thành "…; tốt nhất bằng xấu nhất."
  - Số từ ngang nhau.
  - Bước 8 có trả lời tường minh cho câu hỏi tốt nhất / xấu nhất.
  - Lý do (số đếm chỉ phụ thuộc $N$) và ý "ma trận thưa: các số là cận trên" để ở ghi chú diễn giả.
- Ghi chú diễn giả nên trỏ lại lớp 2 của `s06-03` như hình minh họa của bất biến.

### `s06-05`: chi phí (ưu tiên cao nhất)
Mục tiêu: lên mặt trang được "$q$ là bộ nhớ" và "$H$ là lượng qua mạng", bỏ $Z$, mà không vượt 40.

- **Công thức hiển thị chỉ giữ $\tB H=\tC\rho\cdot\lvert\mathcal I\rvert$** và bỏ vế $\rho=\lvert Z\rvert/\lvert\mathcal I\rvert$.
  - Định nghĩa bằng lời "cặp mỗi bản ghi" đã đủ.
  - Không đổi số đếm.
  - Xóa ký hiệu chưa định nghĩa.
- **Định nghĩa $q$:** "Kích thước reducer (reducer size) $\tD q$: số giá trị lớn nhất reducer nhận vào bộ nhớ." Tăng khoảng 2.
- **Câu Trực quan:** "Mỗi giá trị **qua mạng** dùng cho 1 phép nhân." Thay "gửi đi" bằng "qua mạng", số đếm như cũ.
  - Câu này nhắc nghĩa $H$ (NT9).
  - Dãy "dùng cho $u$ phép nhân" sang mạch 7 vẫn giữ.
- **Ô $H$ của hàng cấp 1000:** ghi "$1000\cdot2\cdot10^6=2\cdot10^9$" (số trong ô không tính). Như vậy dòng dẫn "2 tỷ cặp" của `s07-00` đọc được ngay từ bảng.
- Tổng ước ≈ 42. Nếu cổng đo vượt 40, bỏ nhãn "Không Combine:" (−2): `s06-02` đã nói "không Combine" hai lần. Điều kiện tổng quát của công thức chuyển vào ghi chú diễn giả.
- Ghi chú diễn giả nói rõ hệ quả của câu Trực quan: $N^3$ phép nhân, mỗi phép cần hai giá trị gửi riêng, nên $H=2N^3$. Mạch 7 tìm cách để mỗi giá trị gửi đi dùng được cho nhiều phép nhân.

### `s06-06`: bài tập 02.4
- Đổi "Phần lớn là $\tB H$." thành "Phần lớn là $\tB H$: gấp $N$ lần $\tA I$."
  - Tăng khoảng 4, ước ≈ 34 trên trần 40.
  - Câu "nhưng $H$ gấp $N$ lần $I$" bị bỏ ở `s06-05` từ vòng trước sẽ lên mặt trang ở đây, đúng chỗ làm cầu sang mạch 7.
- Câu hỏi và lời giải hiện cùng lúc vì trang không có fragment. Ghi chú diễn giả nên dặn dừng chờ sinh viên tính trước khi đọc lời giải.

---

## 5. Đồng bộ phần chung (`storyboard-chung.md`)

| Chỗ | Hiện ghi | Cần sửa thành |
|---|---|---|
| §1, liên kết 5 → 6 | "dòng dẫn `s06-00`: mỗi phần tử góp vào cả một hàng ô" | "… góp vào $N$ ô" (lỗi nội dung đã sửa ở `s06-00` nhưng còn ở đây) |
| §4.1, dòng `s06-02` | 12 / 5 dòng | 13 / 6 dòng |
| §4.2, dòng $H=\rho\lvert\mathcal I\rvert$ | Chú giải "định nghĩa $q$, $\rho$, $\lvert\mathcal I\rvert$"; Trực quan "$H$ gấp $N$ lần $I$" | Chú giải "định nghĩa $q$, $\rho$; cột $I=\lvert\mathcal I\rvert$"; Trực quan "mỗi giá trị qua mạng dùng cho 1 phép nhân" |
| §3, dòng nhắc nghĩa (NT9) | Không có `s06-05` | Thêm "$H$ ở câu Trực quan `s06-05`" |
| §5, `bon-reducer-run` | Chưa có viền ô 2 và ô 7, chưa có bốn danh sách, nhãn góc lớp 2 | Bổ sung theo §4 `s06-03` |

---

## 6. Tóm tắt

**Đã sửa tốt:**
- lead đúng cho cả $a_{ij}$ lẫn $b_{jk}$;
- `aligned` có khung làm chứng minh trực quan của tính chất;
- dòng khóa có lý do;
- listing có ba nhãn bước khớp ba lớp của hình;
- hình chạy tay có danh sách xáo trộn, $a'$, $b'$ và số dòng ở góc;
- F5 có số;
- trang tính đúng đủ bất biến, cách giữ, kết luận;
- bài tập có câu kết.

**Còn phải sửa, theo thứ tự ưu tiên:**
1. `s06-05`: $q$ là bộ nhớ; $H$ là lượng qua mạng; bỏ $Z$; ô $2\cdot10^9$.
2. `s06-02`: hai thừa số ở hai bản ghi, nên chỉ gặp ở Reduce. Đây là điểm khác mạch 4.
3. `s06-03`: viền ô 2 và 7 ở lớp 1, đủ bốn danh sách ở lớp 2, nhãn góc «phân phối và nhóm», lớp 3 vẽ phép ghép theo cột $j$.
4. `s06-06`: "gấp $N$ lần $I$".
5. `s06-01`: thêm dòng $A$, $B$ có khung vào `aligned`.
6. `s06-04`: "tốt nhất bằng xấu nhất"; ghi chú diễn giả có các điểm cài đặt.
7. Đồng bộ phần chung (§5).

**Số trang:** không thêm trang; mạch 6 vẫn 7 trang, phần giảng vẫn 72.

---

## 7. Chấm điểm

Phần thuật toán giờ đã kể lại được trọn chỉ từ mặt trang và hình. Nhưng mục Kể lại vẫn còn ba chỗ "không rút ra được":
- $q$ nhỏ thì lợi gì, $H$ và $I$ đo gì (`s06-05`);
- $Z$ chưa được định nghĩa (`s06-05`);
- vì sao phép nhân phải dời sang Reduce (`s06-01`, `s06-02`).

Theo điều kiện của đề, vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" chưa được từ 9 trở lên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
