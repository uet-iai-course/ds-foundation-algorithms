# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Xếp hạng theo hai vai trò: HITS", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `1342335` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,0; Trực quan hóa 5,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Xếp hạng theo hai vai trò: HITS", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Đã đọc storyboard mạch 6, phần chung, cùng §1.3 và §6 của ghi chú. Toàn bộ báo cáo ở dưới.

# Rà soát storyboard mạch 6: Xếp hạng theo hai vai trò, HITS (Bài 04)

Mã trang viết gọn: `s06-05` là `lec04-s06-05`.

## 1. Kể lại như sinh viên

*(Sinh viên chỉ đọc mục "Mặt trang" và hình dự kiến của mạch 6.)*

### 1.1 Ý đồ của phần này

"Phần này cho mỗi trang hai điểm, điểm trung tâm và điểm uy tín. Hai điểm được tính bằng hai lượt cộng xen kẽ, sau mỗi lượt chia cho phần tử lớn nhất (`s06-00`). Mạch đi từ ma trận kề, qua định nghĩa cặp $(a,h)$ và so sánh với PageRank, tới thuật toán, chạy tay hai vòng, rồi chứng minh dãy điểm có giới hạn và tính chi phí."

Những chỗ em không kể lại được:

- **Điểm trung tâm và điểm uy tín đo cái gì; vì sao một điểm PageRank không đủ.** Không rút ra được từ trang chiếu (`s06-00`, `s06-01`, `s06-02`). Mạch 6 không nhắc lại trang danh mục hay câu "trang trung tâm trỏ tới trang uy tín tốt". Chỉ có chú thích "(1) cộng $h$ của trang trỏ tới" ở `s06-02` gợi ra quan hệ, và không trang nào nói PageRank gộp hai vai trò làm một.
- **Vì sao phải chuẩn hóa.** Chỉ đoán được một phần (`s06-01`). Dòng "$h_{\mathrm A}$ bằng 6, 29, 139 sau ba vòng" đứng trước khi em biết một "vòng" làm gì. Trang cũng không nói số tăng mãi hay chia đi thì không mất thông tin.

### 1.2 Từng phương pháp

**(a) Lặp hai tổng, không chia (cách làm thô, `s06-01`)**

- *Ý tưởng:* không rút ra được từ trang chiếu (`s06-01`). Trang chỉ có ba con số 6, 29, 139 và không có câu nào nói đó là cách làm nào.
- *Cách chạy:* đến `s06-03`, `s06-04` em mới đoán ra là HITS bỏ bước chia.
- *Vì sao bỏ:* không rút ra được (`s06-01`). Trang không nói "số tăng không giới hạn, còn tỉ số giữa các trang thì giữ nguyên".

**(b) HITS (`s06-03`, `s06-04`)**

- *Ý tưởng trong một câu:* mỗi trang lấy tổng điểm trung tâm của các trang trỏ tới nó làm điểm uy tín, rồi lấy tổng điểm uy tín của các trang nó trỏ tới làm điểm trung tâm; sau mỗi lượt chia cho số lớn nhất.
- *Từng bước:* em kể lại được từ listing. Cho mọi trang điểm trung tâm 1. Mỗi vòng có bốn việc:
  1. lượt uy tín: duyệt từng liên kết, cộng nguyên điểm trung tâm của nguồn vào đích;
  2. chia cho số lớn nhất;
  3. lượt trung tâm: mỗi trang cộng điểm uy tín *vừa tính* của các đích;
  4. chia cho số lớn nhất, rồi đo thay đổi lớn nhất của điểm trung tâm. Nếu thay đổi không quá $\tau$ thì dừng.

  Hình `dong-gop-hits.svg` cho em thấy chiều đi của mỗi lượt.
- *Vì sao giải được bài toán:*
  - Một phần: "hai điểm định nghĩa lẫn nhau, nên tính bằng phép lặp" (`s06-02`).
  - Em không rút ra được vì sao khi lặp xong thì cặp $(a,h)$ thỏa định nghĩa (`s06-02`, `s06-04`).
  - Em không rút ra được vì sao dãy hội tụ. `s06-08` chỉ có công thức $h^t=N((LL^{\mathsf T})^th^0)$. Không câu nào nói "HITS là phép lặp lũy thừa của Bài 03 trên ma trận $LL^{\mathsf T}$", hay $LL^{\mathsf T}$ đếm gì (`s06-08`, `s06-09`).
- *Khác PageRank:* bảng ở `s06-03` cho em ba chỗ: hai véc-tơ thay cho một, chuyển nguyên điểm chứ không chia cho bậc ra, chia cho số lớn nhất. Em không rút ra được hai khác biệt về đánh giá (`s06-09`, `s06-10`):
  - HITS không có cận số vòng như PageRank;
  - giới hạn có thể phụ thuộc điểm khởi tạo.
- *Chạy tay (`s06-05`, `s06-06`):* em đọc được bảng. Nhưng trang không có đồ thị năm trang (`s06-05`, `s06-06`), nên em không biết trang nào trỏ tới trang nào để tự tính hàng "trung tâm" của A hay hàng "uy tín" của B. Đồ thị nằm tận `s01-11`, cách khoảng 55 trang.

**(c) Bốn thủ tục con (`s06-04`)**

Em kể lại được: lượt uy tín đẩy điểm từ nguồn sang đích, lượt trung tâm cộng ngược về nguồn, chuẩn hóa chia cho số lớn nhất, đo thay đổi lấy hiệu lớn nhất.

### 1.3 Từng công thức chính

| Công thức (trang) | Em kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $L_{ij}=1$ khi $i\to j$ (`s06-01`) | hàng $i$ ghi các trang mà $i$ trỏ tới, cột $j$ ghi các trang trỏ tới $j$ | đối chiếu hàng A với đồ thị, vì trang không có hình (`s06-01`) |
| $N(z)=z/\max_iz_i$ (`s06-01`) | chia mọi phần tử cho phần tử lớn nhất | N giữ nguyên tỉ số và thứ tự giữa các trang; vì sao cần N (`s06-01`, `s06-02`). Tính chất $N(cz)=N(z)$ chỉ có ở mục "Việc của sinh viên" của `s06-08`, không có trên mặt trang nào |
| $a=N(L^{\mathsf T}h)$, $h=N(La)$ (`s06-02`) | (1) uy tín của một trang là tổng điểm trung tâm của các trang trỏ tới nó; (2) trung tâm là tổng điểm uy tín của các trang nó trỏ tới | "cặp thỏa" nghĩa là gì. Dòng thế số dùng $a=(1,2,2,2,1)$, có phần tử lớn nhất là 2, nên không thể là đầu ra của $N$. Nó cho $(La)_{\mathrm A}=6$, còn bảng ở `s06-05` lại cho A được 3. Em không biết số nào đúng (`s06-02`) |
| $\Delta=\max_i\lvert h'_i-h_i\rvert$ (`s06-04`) | thay đổi lớn nhất của điểm trung tâm giữa hai vòng; dừng khi không quá $\tau$ | — |
| Bất biến $h^t=N\big((LL^{\mathsf T})^th^0\big)$ (`s06-08`) | sau $t$ vòng, $h$ là $(LL^{\mathsf T})^t\mathbf 1$ đã chia cho số lớn nhất | $LL^{\mathsf T}$ đo gì. Dòng "duy trì" dừng ở $N(LL^{\mathsf T}h^t)$, chưa về tới $(LL^{\mathsf T})^{t+1}h^0$. Vì sao phép chia luôn xác định: Mệnh đề chỉ phát biểu, không có lý do (`s06-08`) |
| Định lý giới hạn: $h^t\to N(\psi_1)$ (`s06-09`) | $h$ tiến tới một véc-tơ cố định; trên đồ thị năm trang là $h^*\approx(1;\,0{,}358;\,0;\,0{,}717;\,0)$ | $\lambda_1=\tfrac{5+\sqrt{21}}2$ lấy từ đâu (trang không có $LL^{\mathsf T}$). Vì sao các thành phần khác tắt dần. Vì sao cần "$\lambda_1$ đơn": dòng trường hợp biên quá gọn, thiếu hai điểm khởi tạo cho hai giới hạn khác nhau. $a^*$ không có trên trang (`s06-09`) |
| $8n+2\ell$; $24n$ byte (`s06-10`) | cộng các dòng của bảng; gấp đôi $4n+\ell$ | $24n$ là ba véc-tơ $h,a,h'$, mỗi phần tử 8 byte. Số vòng cần chạy (`s06-10`) |

**Các chỗ cần sửa trước hết:**

- `s06-00`/`s06-01`: nghĩa của hai vai trò và lý do cần chuẩn hóa;
- `s06-02`: dòng thế số mâu thuẫn với $N$ và với bảng chạy tay;
- `s06-05`/`s06-06`: thiếu đồ thị;
- `s06-08`: chưa nối "HITS = lặp lũy thừa trên $LL^{\mathsf T}$" và $LL^{\mathsf T}$ chưa xuất hiện;
- `s06-09`: thiếu $LL^{\mathsf T}$ và ý tưởng chứng minh;
- `s06-10`: thiếu số vòng.

## 2. Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá | Chỗ lệch |
|---|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-10`, `s01-11`, `s01-12`) | đúng quy định: ứng dụng nêu một lần ở mạch 1; mạch 6 không lặp lại ứng dụng | **Lệch nhẹ:** mạch 6 không nhắc lại bài toán, dù chỉ một dòng. Ví dụ 04.3 ở mạch 1 chỉ để lại một dòng kết quả, nên khi vào mạch 6 sinh viên mất định nghĩa trực giác của hai vai trò |
| Tính chất của bài toán (có chứng minh nếu có) | `s06-01`, `s06-02` | có $L$, $N$, sự tăng 6, 29, 139 và định nghĩa | **Lệch 1:** $N$ được định nghĩa trước khi thấy cần nó; chữ "vòng" dùng trước khi có thuật toán. **Lệch 2:** việc của sinh viên ở `s06-01` ("hai chỗ $L$ khác $M_0$") phải lật sang bảng ở `s06-03`. **Lệch 3:** hai tính chất có chứng minh một dòng trong ghi chú không lên trang: $N(cz)=N(z)$, và "tại giới hạn, $h$ là véc-tơ riêng của $LL^{\mathsf T}$" (§6.4). `s06-08` lại dùng tính chất thứ nhất |
| Ý tưởng | `s06-03` | đúng, có bảng so sánh và hình | — |
| Mã giả, thủ tục con có tên | `s06-04` | đúng: bốn thủ tục con có tên và được gọi lại | — |
| Chạy tay ngay sau mã giả, số và hình hiện dần | `s06-05`, `s06-06` | số hiện dần theo hàng: đúng | **Lệch 4:** không có hình, nên "hình hiện dần" không thực hiện được. **Lệch 5 (nhỏ):** nhãn hàng "*uy tín*", "*trung tâm*", "$a^1$, chia cho 2" không trùng nhãn bước *lượt uy tín*, *lượt trung tâm*, *chuẩn hóa* trong listing và trong quy ước fragment (mục 2 phần chung). Dòng khởi tạo không phải một hàng của bảng |
| Cài đặt, không mã | `s06-07` | đúng | — |
| Đánh giá: bất biến và cách giữ | `s06-08` | có | **Lệch 6:** chuỗi duy trì chưa khép; Mệnh đề không có lý do; bước "kết thúc" không nói bất biến cho ra kết quả gì |
| Đánh giá: thời gian, bộ nhớ | `s06-10` | có | — |
| Đánh giá: tốt nhất, xấu nhất, trung bình | — | **thiếu** | **Lệch 7:** chi phí một vòng như nhau với mọi đầu vào, nhưng số vòng phụ thuộc $\lambda_2/\lambda_1$, và trường hợp xấu là $\lambda_2\approx\lambda_1$ hoặc $\lambda_1=\lambda_2$. Storyboard đẩy "tốc độ quan sát được" sang ghi chú diễn giả, trong khi phần chung (mục 2) ghi rằng ý cần thiết phải nằm trên mặt trang |
| Cải tiến | — | không có | **Lệch 8 (có khai báo, chấp nhận được):** ghi chú không có thuật toán cải tiến. Nên đặt ở `s06-07` một dòng so cách làm thô "nhân sẵn $LL^{\mathsf T}$ rồi lặp" với hai lượt duyệt $\ell$ liên kết. Đó là vòng "cách thô, rồi cải tiến" gần nhất mà ghi chú có (§6.4, đoạn sau Bổ đề 04.27) |
| Bài tập cuối mạch | `s06-11` | có | **Lệch 9:** bài tập đòi lập hệ $LL^{\mathsf T}h=\nu h$, nhưng trên trang chiếu chưa từng có $LL^{\mathsf T}$ hay một hệ như vậy (`s06-09` chỉ cho kết quả $\lambda_1$) |

## 3. Vấn đề và đề xuất theo trang

Mọi đề xuất giữ nguyên 12 trang của mạch, không thêm trang, nên deck vẫn 71 trên trần 72. Số đếm ghi là ước lượng và cần đo lại bằng `deck_lint.py`.

### `s06-00`: nói ngay hai vai trò

- **Vấn đề:** dòng dẫn chỉ nêu cách tính, không nêu hai điểm đo gì.
- **Đề xuất:**
  - `p.strand-lead`: "Trang trung tâm trỏ tới trang uy tín tốt; trang uy tín được trang trung tâm tốt trỏ tới." (19 âm tiết, dưới mức 20 hiện có).
  - `p.strand-keys`: "hai lượt cộng xen kẽ · chuẩn hóa · lặp lũy thừa trên $LL^{\mathsf T}$ · chi phí một vòng".

### `s06-01`: ma trận kề cạnh đồ thị, và vì sao cần chia

1. **Thêm hình:** dùng lại `hinh-5-18-slide.svg` (xem H1 ở mục 4) bên trái ma trận.
2. **Sửa dòng tăng:** thay "Không chuẩn hóa: $h_{\mathrm A}$ bằng 6, 29, 139 sau ba vòng" bằng:
   - câu: "Cộng hai tổng lặp lại, không chia: điểm trung tâm tăng mãi."
   - công thức hiển thị (không tính vào số đếm): $h:\ (6,3,1,4,0)\to(29,12,1,20,0)\to(139,53,1,98,0)$.

   Đủ cả véc-tơ thì về sau nối được với $h^2$ ở `s06-06` và bất biến ở `s06-08`.
3. **Chuyển định nghĩa $N$ sang `s06-02`**, chỗ nó được dùng.
4. **Sửa việc của sinh viên** thành: "đọc hàng A, cột B của $L$ trên hình". Bỏ phần so với $M_0$, vì bảng ở `s06-03` đã có.
5. **Số đếm:** khoảng 20, dưới trần 30 của trang có hình.

### `s06-02`: định nghĩa có nghĩa "thỏa", thế số không mâu thuẫn

1. **Chú thích:** thêm nhãn (3) "$N$: chia cho số lớn nhất; $N(cz)=N(z)$, giữ tỉ số". Như vậy tính chất được nêu kèm chứng minh một dòng đúng ở bước tính chất. NT31 cho phép tới 4 nhãn.
2. **Thay dòng thế số** $(La)_{\mathrm A}=2+2+2=6$ với $a=(1,2,2,2,1)$ bằng phép kiểm điểm cố định:
   $$a^*\approx(0{,}209;1;1;0{,}791;0):\quad La^*=(\underbrace{1+1+0{,}791}_{\mathrm A};\,1;\,0;\,2;\,0)\xrightarrow{\ N\ }(1;\,0{,}358;\,0;\,0{,}717;\,0)=h^*$$
   Mọi số đã kiểm lại theo $L$:
   - $a^*_{\mathrm A}+a^*_{\mathrm D}=1$;
   - $2/2{,}791=0{,}717$;
   - $1/2{,}791=0{,}358$.

   Phép kiểm này cho sinh viên thấy "cặp thỏa" nghĩa là gì, cho một đích để so khi chạy tay, và nêu sớm kết quả của mạch: A có điểm trung tâm 1 nhưng điểm uy tín chỉ 0,209.
3. **Dòng "Trực quan.":** "Hai điểm định nghĩa lẫn nhau; cặp trên tìm bằng phép lặp (`s06-04`)."
4. **Số đếm:** khoảng 38 đến 40, dưới trần 40. Nếu vượt, bỏ cụm "$N(cz)=N(z)$" khỏi nhãn và giữ ý "giữ tỉ số".

### `s06-03`, `s06-04`

Giữ nguyên. Chỉ đổi nhãn hàng của bảng chạy tay cho trùng nhãn trong listing (xem bên dưới).

### `s06-05` và `s06-06`: chạy tay có đồ thị, hình hiện cùng số

1. **Thêm hình H2** (mục 4) bên trái, bảng bên phải.
2. **Bảng:**
   - Hàng đầu: "*khởi tạo* $h^0$ | 1 | 1 | 1 | 1 | 1". Bỏ dòng chữ khởi tạo; đưa $\tau=10^{-3}$ vào dòng *đo thay đổi*.
   - Đổi nhãn hàng thành *lượt uy tín*, *chuẩn hóa* (÷2), *lượt trung tâm*, *chuẩn hóa* (÷3).
3. **Dòng mẫu của A:** thay câu "A: $a^1_{\mathrm B}+a^1_{\mathrm C}+a^1_{\mathrm D}=1+1+1=3$" bằng ba mũi tên tô đậm trên hình, mỗi mũi tên mang nhãn "+1". Như vậy là chuyển chữ vào nhãn hình.
4. **Fragment cuối của `s06-06`** (chỉ thêm, đúng quy ước):
   - "$h^2=(29,12,1,20,0)/29$: đúng dòng không chia ở `s06-01`, chia cho 29";
   - "A: trung tâm 1, uy tín 3/10";
   - "C giảm vì chỉ trỏ tới E".

   Những câu này nối chạy tay với tính chất và nêu được ý hai vai trò.
5. **Số đếm:** `s06-05` hiện 36. Có hình thì trần là 30; sau khi chuyển khởi tạo vào bảng và dòng mẫu vào hình, ước khoảng 28 đến 30. `s06-06` ước khoảng 30. Cần đo lại. Nếu vượt, đưa câu "C giảm…" vào ghi chú diễn giả.
6. **Câu hỏi của mạch (tùy chọn):** câu hỏi về E đúng nhưng chỉ kiểm tổng rỗng. Câu "A đứng đầu về trung tâm; về uy tín A đứng thứ mấy?" chạm đúng ý đồ của mạch hơn. Lời giải đã có trong bảng $a^2$: A có 3/10, đứng cuối trừ E.

### `s06-07`: cài đặt

1. Bổ sung lý do cho ý 2: "… cho cùng thứ tự trang, vì hai cách chỉ khác một hệ số dương ($N(cz)=N(z)$, `s06-02`)."
2. Thêm ý 3 (xem Lệch 8): "Không nhân sẵn $L$ với $L^{\mathsf T}$: tích có thể dày hơn $L$ nhiều; hai lượt chỉ duyệt $\ell$ liên kết hai lần."
3. **Số đếm:** khoảng 40, cần rút gọn chữ của ý 1 và ý 2.

### `s06-08`: bất biến khép kín và nối với chạy tay

1. **Mệnh đề kèm lý do một dòng:** "Trang có liên kết vào nhận ít nhất $h$ của một nguồn có liên kết ra, mà $h$ đó dương."
2. **Bước duy trì đi hết chuỗi:**
   $h^{t+1}=N(LL^{\mathsf T}h^t)=N\big(LL^{\mathsf T}(LL^{\mathsf T})^th^0\big)=N\big((LL^{\mathsf T})^{t+1}h^0\big)$, dùng $N(cz)=N(z)$.
3. **Hiển thị $LL^{\mathsf T}$** của đồ thị năm trang (công thức hiển thị, không tính số đếm), kèm nhãn "(A, D) = 2: A, D cùng trỏ tới B, C".
4. **Dòng kiểm:** $LL^{\mathsf T}\mathbf 1=(6,3,1,4,0)$, $(LL^{\mathsf T})^2\mathbf 1=(29,12,1,20,0)$, chia cho 29 ra $h^2$. Đây là ba con số đã gặp ở `s06-01` và `s06-06`.
5. **Thay ý "kết thúc":** "Khi dừng, $h=N((LL^{\mathsf T})^t\mathbf 1)$: HITS là phép lặp lũy thừa của Bài 03 trên $LL^{\mathsf T}$."
6. **Số đếm:** khoảng 50, đúng trần của trang "Tính đúng:".

### `s06-09`: giới hạn có nguồn gốc và có ý tưởng chứng minh

1. Bỏ dòng "Nhắc lại"; đưa ý "$LL^{\mathsf T}$ đối xứng, có cơ sở véc-tơ riêng" vào chú thích.
2. **Thêm ý tưởng chứng minh** (công thức hiển thị):
   $$\frac{(LL^{\mathsf T})^t\mathbf 1}{\lambda_1^t}=\underbrace{\gamma_1\psi_1}_{(1)}+\sum_{i\ge2}\gamma_i\underbrace{(\lambda_i/\lambda_1)^t}_{(2)}\psi_i$$
   Chú thích: "(1) phần còn lại · (2) co về 0 khi $\lambda_i<\lambda_1$".
3. **Thế số:**
   - "$LL^{\mathsf T}h=\nu h$ cho $\nu^2-5\nu+1=0$", sau đó là $\lambda_1$, $h^*$, $a^*$, cùng một hàng so với $h^3\approx(1;\,0{,}381;\,0{,}007;\,0{,}705;\,0)$.
   - Phần này cũng là mẫu cho Bài tập 04.5 (sửa Lệch 9).
4. **Trường hợp biên đủ để kể lại:** "chỉ A → B, C → D: $\lambda_1=\lambda_2=1$; $h^0=(1,1,1,1)$ dừng ở $(1,0,1,0)$, $h^0=(1,1,\tfrac12,1)$ dừng ở $(1,0,\tfrac12,0)$."
5. **Số đếm:** khoảng 36, dưới trần 40 của trang chữ, vì các công thức hiển thị không tính.

### `s06-10`: đánh giá đủ ba trường hợp

1. **Rút gọn bảng:** bỏ cột "Số lần" (giống nhau ở mọi hàng) và dòng "Mô hình"; hàng tổng ghi "một vòng, mọi đồ thị | $8n+2\ell$, gấp đôi PageRank".
2. **Bộ nhớ:** "ba véc-tơ $h,a,h'$: $24n$ byte".
3. **Thêm hình H3** (mục 4) về số vòng. Hình thay cho phần tốt nhất, xấu nhất, trung bình mà hiện trang còn thiếu.
4. **Số đếm:** khoảng 28, dưới trần 30.

### `s06-11`

Giữ nguyên. Sau khi `s06-09` có hệ $LL^{\mathsf T}h=\nu h$, sinh viên làm được bài này chỉ từ trang chiếu.

## 4. Hình đề xuất

Không hình nào mới vẽ từ đầu: H1, H2 là biến thể của `hinh-5-18-slide.svg`, H3 là hình mới đơn giản.

- **H1, `s06-01`:** đồ thị năm trang, cùng bố cục với `s01-11`.
  - Ba cạnh ra của A tô viền đậm, nhãn "hàng A". Hai cạnh vào B (từ A và D) nét đôi, nhãn "cột B".
  - E viền nét đứt, nhãn "không liên kết ra".
  - Hàng A của ma trận và cột B có nền nhạt cùng kiểu với tô trên hình, kèm nhãn chữ, không chỉ dựa vào màu.
- **H2, `s06-05` và `s06-06`:** cùng đồ thị, nhỏ hơn. Mỗi lớp hiện cùng một hàng bảng, chỉ thêm, không ẩn:
  - với hàng *chuẩn hóa* của lượt uy tín: nhãn "$a$ = 1/2, 1, 1, 1, 1/2" dưới mỗi đỉnh;
  - với hàng *lượt trung tâm*: ba cạnh A → B, C, D tô đậm, mỗi cạnh nhãn "+1" gần đầu nguồn;
  - với hàng *chuẩn hóa* của lượt trung tâm: nhãn "$h$ = 1, 1/2, 1/6, 2/3, 0" trên mỗi đỉnh;
  - `s06-06` làm tương tự với các số của vòng 2. Lớp cuối của `s06-06` thêm khung nhãn "trung tâm nhất" quanh A và "uy tín nhất" quanh B, C.
- **H3, `s06-10`:** biểu đồ cột.
  - Trục ngang là vòng 1, 2, 3; trục dọc là sai số $\max_i\lvert h^t_i-h^*_i\rvert$. Ba cột 0,167; 0,056; 0,023, số ghi trên đầu cột.
  - Mũi tên giữa cột 2 và cột 3 nhãn "× 0,42 ≈ λ₂/λ₁".
  - Đường ngang nét đứt nhãn "τ = 10⁻³: dừng ở vòng 7" (số liệu của ghi chú §6.2).
  - Góc phải ghi chú ngắn "λ₂ gần λ₁: chậm".
  - Câu khẳng định trên trang: "Mỗi vòng tốn như nhau; số vòng do $\lambda_2/\lambda_1$ quyết định, và không có cận chọn trước như PageRank."

## 5. Kiểm số liệu

Tôi đã tính lại theo $L$ mọi số trên mặt trang của mạch 6, và tất cả khớp với ghi chú:

- vòng 1: $(1,2,2,2,1)$, $a^1$, $(3,\tfrac32,\tfrac12,2,0)$, $h^1$, $\Delta_0=1$ ở E;
- vòng 2: $(\tfrac12,\tfrac53,\tfrac53,\tfrac32,\tfrac16)$, $a^2$, $(\tfrac{29}{10},\tfrac65,\tfrac1{10},2,0)$, $h^2$, $\Delta_1=\tfrac{23}{174}$ ở C;
- giới hạn: $\lambda_1\approx4{,}791$, $h^*$, $\lambda_2/\lambda_1=5-\sqrt{21}\approx0{,}417$;
- chi phí: $8n+2\ell$.

Lỗi duy nhất là cách dùng số ở `s06-02`: véc-tơ $a=(1,2,2,2,1)$ chưa chuẩn hóa nhưng được đặt vào công thức có $N$.

## 6. Chấm điểm

Không tiêu chí nào đạt 9, vì sinh viên chưa kể lại được đầy đủ chỉ từ mặt trang. Chưa rút ra được nghĩa của hai vai trò (`s06-00`, `s06-01`), vì sao HITS hội tụ (`s06-08`, `s06-09`), và nghĩa của các thành phần trong định lý giới hạn (`s06-09`).

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 5,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 7 |
