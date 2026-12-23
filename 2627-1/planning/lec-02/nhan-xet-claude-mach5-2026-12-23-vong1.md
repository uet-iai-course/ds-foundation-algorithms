# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chia dải véc-tơ", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d3e7583` cộng thay đổi chưa commit; 5 trang (lec02-s05-00, lec02-s05-01, lec02-s05-02, lec02-s05-03, lec02-s05-04).
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chia dải véc-tơ" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/5

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 5 trang của phần này, đúng thứ tự trình chiếu (lec02-s05-00, lec02-s05-01, lec02-s05-02, lec02-s05-03, lec02-s05-04), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý mạch 5 «Chia dải véc-tơ» (lec02-s05-00 … lec02-s05-04)

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 4, mỗi tác vụ Map đọc cả véc-tơ $v$, và điều này chỉ làm được khi $v$ vừa bộ nhớ. Với một nghìn tỷ thành phần, $v$ chiếm 8 TB, không vừa hộp «bộ nhớ 64 GB». Vì vậy phần này cắt cột của $A$ và cắt $v$ ở cùng chỗ thành $\beta$ dải, để mỗi tác vụ chỉ giữ và đọc một đoạn $v$.

Phần này đi theo thứ tự: chỗ yếu của nhân theo hàng (đọc thừa, $v$ quá lớn) → ý tưởng dải → mã giả → chạy tay với $\beta=2$ → chi phí. Chi phí cho thấy lượng đọc $I$ và bộ nhớ giảm, còn số cặp gửi đi $H$ khi có Combine thì tăng.

Có hai chỗ sinh viên phải tự đoán:
- **Không rút ra được từ trang chiếu (lec02-s05-00, lec02-s05-01):** 64 GB là bộ nhớ của một máy hay một tác vụ. Hộp trên hình chỉ ghi «bộ nhớ 64 GB».
- **Không rút ra được từ trang chiếu (lec02-s05-00, lec02-s05-01):** vấn đề bắt nguồn từ giả thiết «$v$ vừa bộ nhớ» của nhân theo hàng (lec02-s04-03). Trang không nhắc lại giả thiết này, sinh viên phải tự nhớ.

### 2. Từng phương pháp

**Mốc so sánh: nhân theo hàng (mạch 4)**
- Mỗi tác vụ đọc cả $v$, rồi phát cặp (hàng $i$, $a_{ij}v_j$).
- Trang lec02-s05-01, phần «trước», vẽ đúng chỗ yếu: khối $A_{11}$ nối tới cả bốn ô $v$, trong đó $v_3$ và $v_4$ bị gạch xám, ghi «đọc thừa».

**CHIA-DẢI (lec02-s05-02)**
- Ý tưởng: gom các cột liền nhau thành $\beta$ dải cùng bề rộng, rồi cắt $v$ đúng chỗ đó để mỗi dải đi kèm đoạn $v$ của nó.
- Các bước, kể bằng lời:
  1. Với mỗi số thứ tự dải, lấy mọi bản ghi có cột thuộc dải đó.
  2. Lấy các thành phần $v$ có cùng số thứ tự dải.
  3. Trả về từng cặp (phần ma trận, đoạn $v$).
- Vì sao giải được vấn đề: bản ghi ở cột $j$ chỉ nhân với $v_j$, nên một dải chỉ cần đoạn $v$ của chính nó.

**NHÂN-THEO-DẢI (lec02-s05-02)**
- Ý tưởng: chạy nhân theo hàng, nhưng mỗi tác vụ Map chỉ nằm trong một dải và chỉ đọc đoạn $v$ của dải đó.
- Các bước, kể bằng lời:
  1. Chia dải.
  2. Trong mỗi dải, chia bản ghi cho một số tác vụ.
  3. Mỗi tác vụ nhân từng bản ghi với thành phần $v$ cùng cột (lấy từ đoạn của dải), rồi gộp theo hàng bằng Combine.
  4. Hệ thống gửi các cặp theo khóa hàng.
  5. Reduce cộng các giá trị của mỗi hàng.
  6. Hàng nào vắng thì điền 0.
- Vì sao đúng: các cặp phát ra giống hệt nhân theo hàng. Trang có câu «Đúng vì cột $j$ dùng $v_j$ của dải mình».
- Khác nhân theo hàng ở ba điểm: tác vụ không được vắt qua hai dải; mỗi tác vụ đọc $N/\beta$ số thay vì $N$ số; một hàng nay nhận giá trị từ nhiều dải (hình ở lec02-s05-03 ghi «từ hai dải»).
- **Không rút ra được từ trang chiếu (lec02-s05-02):** các dải chạy tuần tự hay cùng lúc. Dòng 2 viết «với δ = 1,…,β:» và không có chữ «song song», nên đọc như chạy từng dải một.
- **Không rút ra được từ trang chiếu (lec02-s05-02, lec02-s05-04):** việc chia bản ghi thành dải trên hệ thống thật tốn bao nhiêu, và vì sao công thức $I$ không tính bước này. Đây là giả thiết ngầm rằng $A$ và $v$ đã được lưu sẵn theo dải.
- **Không rút ra được từ trang chiếu (lec02-s05-02):** $m_\delta$ được chọn ra sao. Hình ở lec02-s05-03 ngầm dùng $m_1=m_2=2$ nhưng không ghi.

### 3. Các công thức

**$v:\ 10^{12}\cdot 8\,\mathrm B = 8\,\mathrm{TB}$ và $8\,\mathrm{TB}/\beta\le 64\,\mathrm{GB}\iff\beta\ge125$ (lec02-s05-01)**
- $10^{12}$ là số thành phần của $v$; 8 B là cỡ một số.
- Chia cho $\beta$ cho ra cỡ một đoạn; đoạn đó phải vừa bộ nhớ, suy ra cần ít nhất 125 dải. Kể lại được.
- **Không rút ra được từ trang chiếu (lec02-s05-01, lec02-s05-04):** nên chọn $\beta$ nào trong các giá trị $\ge125$ (đúng 125 hay lớn hơn), và vì sao.

**$\lceil j\beta/N\rceil=\delta$ (lec02-s05-02)**
- Cho biết cột $j$ nằm ở dải nào. Ví dụ $\lceil 3\cdot2/4\rceil=2$ trên lec02-s05-03 giúp kiểm tra được.
- Tuy vậy, dạng $j\beta/N$ không cho thấy đây là «$j$ chia cho bề rộng dải $N/\beta$, làm tròn lên». Sinh viên dùng được công thức nhưng khó tự giải thích nó.

**$\sum_\delta m_\delta=m$ (lec02-s05-02)**
- Tổng số tác vụ của các dải bằng $m$. Kể lại được.

**$I=n+m\cdot N/\beta$ (lec02-s05-04)**
- $n$: mỗi bản ghi được đọc một lần.
- $m$: số tác vụ; mỗi tác vụ đọc thêm một đoạn $v$ dài $N/\beta$.
- Kể lại được. Trang không đặt cạnh công thức cũ $n+mN$ của lec02-s04-06, nên sinh viên phải tự thấy rằng chỉ số hạng thứ hai bị chia cho $\beta$.

**$I=16+4\cdot2=24$ (lec02-s05-03)**
- 16 bản ghi, cộng 4 tác vụ, mỗi tác vụ đọc 2 số. Kể lại được.

**Bảng ở lec02-s05-04**
- Cột «Bộ nhớ» bằng $N/\beta$. Kể lại được nếu sinh viên nhớ giả thiết ở lec02-s05-02.
- Cột «$H$, Combine» (4, 8, 16):
  - **Không rút ra được từ trang chiếu (lec02-s05-04):** quy tắc «cộng số hàng mỗi phần chạm tới» chỉ có ở lec02-s04-06, không có trên trang này.
  - **Không rút ra được từ trang chiếu (lec02-s05-04):** các cách chia «hàng / khối 2×2 / cột» trông thế nào và vì sao chúng đi với $\beta=1, 2, 4$.
- Hai cột «$I$ theo hàng» (luôn 32) và «$H$» (luôn 16) không đổi, nên không chở thông tin gì.

**«Trực quan. Mỗi hàng cắt $\beta$ dải nên gửi ít nhất $\beta$ cặp» (lec02-s05-04)**
- Câu này chỉ đúng khi hàng có bản ghi ở mọi dải. Một hàng thưa, không có bản ghi trong một dải, thì không gửi cặp nào từ dải đó.

**$C=I+H=2n+mN/\beta=24+16=40$ (lec02-s05-04)**
- Không có Combine thì mỗi bản ghi tạo một cặp, nên $H=n$. Phần tính kể lại được.
- **Không rút ra được từ trang chiếu (lec02-s05-04):** đề của Bài tập 02.3. Trang chỉ ghi «Bài tập 02.3 (không Combine). Lời giải:» rồi đưa lời giải ngay.

---

## Đối chiếu trình tự NT-DSFA-14

Chia dải là cải tiến của nhân theo hàng (mạch 4), nên đi vòng rút gọn: ý tưởng → mã giả → độ phức tạp, rồi bài tập cuối mạch.

| Bước | Trang | Nhận xét |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (lec02-s01-09, s01-11) | Đúng: không lặp lại ứng dụng. Trang lec02-s05-00 chỉ nói «một nghìn tỷ thành phần» mà không chỉ về PageRank $N\approx10^{12}$ ở lec02-s01-11. Nên thêm một chỉ dẫn ngắn, không phải nêu lại ứng dụng. |
| Ý tưởng | lec02-s05-01 | Đúng vị trí. Lệch nhỏ: trang không có lượt bấm nào, cả «trước», «sau» và dải 8 TB hiện cùng lúc. |
| Mã giả, hàm con có tên | lec02-s05-02 | Đạt: CHIA-DẢI được đặt tên và gọi lại; các hàm của mạch 2–4 được dùng lại. Lệch: MAP-TÍCH chỉ đổi hành vi qua một chú thích («đọc $v^{(\delta)}$ thay $v$»), trong khi định nghĩa ở lec02-s04-03 ghi «đọc $v$». Thiếu dòng «Đầu ra». Vòng «với δ» bị hiểu là chạy tuần tự. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | lec02-s05-03 | Đạt: bốn lớp hình rồi lời giải ở lượt bấm 5. Với vòng rút gọn thì trang này là phần thêm, nhưng nên giữ vì đây là trang trực quan nhất của mạch. |
| Cài đặt | không có | Vòng rút gọn cho phép bỏ. Nhưng có một điểm cần lưu ý thiết yếu chưa được nêu: $A$ và $v$ phải lưu sẵn theo dải (mỗi dải một tệp), nên $I$ không tính bước chia. |
| Tính đúng | lec02-s05-02, dòng cuối | Nằm trước ví dụ, tức đánh giá đứng trước ví dụ. Chấp nhận được với vòng rút gọn, vì nó dựa trên bất biến của lec02-s04-05. Nên chỉ rõ là dựa trên trang đó. |
| Độ phức tạp | lec02-s05-04 | Thiếu thời gian ($n$ phép nhân). Không gắn nhãn tốt nhất / xấu nhất cho ba cách chia (lec02-s04-06 có gắn). Không rút ra cách chọn $\beta$ từ thế đánh đổi $I$ và bộ nhớ với $H$. |
| Bài tập cuối mạch | lec02-s05-04 | Lệch: bài tập nhét chung vào trang chi phí, thiếu đề, và lời giải hiện cùng lúc (không có lượt bấm). Các mạch 2, 4, 6 đều có trang bài tập riêng. |

**Trần 72 trang:** mạch 1–8 hiện có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = 72 trang, tức đã chạm trần. Mọi đề xuất dưới đây giữ nguyên 5 trang và không thêm trang nào.

---

## Vấn đề và đề xuất theo trang

### lec02-s05-00

- **Vấn đề:** không nói vì sao 8 TB là vấn đề, cũng không nối với giả thiết của mạch 4.
- **Đề xuất:** viết lại câu dẫn thành: «Theo hàng giả thiết $v$ vừa bộ nhớ (s04-03); PageRank có $N\approx10^{12}$ (s01-11): $v$ cần 8 TB, máy chỉ có 64 GB. Chia dải để mỗi tác vụ chỉ giữ một đoạn.»

### lec02-s05-01

- **Vấn đề 1:** cả trang hiện cùng lúc, nên hai động cơ (đọc thừa và vượt bộ nhớ) bị trộn vào nhau.
  - Đề xuất: chia thành ba lượt bấm.
    1. Lượt 1: phần «trước», kèm dòng chữ «theo hàng: mỗi tác vụ đọc cả $v$, $I=n+mN$».
    2. Lượt 2: phần «sau», kèm câu «Bản ghi cột $j$ chỉ nhân với $v_j$».
    3. Lượt 3: dải «v: 8 TB → 125 đoạn», kèm ba dòng công thức.
- **Vấn đề 2:** nhãn «giữ 2 số» nằm đè lên đường cắt, nên đọc như «đường cắt giữ 2 số».
  - Đề xuất: đặt hai nhãn «giữ 2 số», mỗi nhãn ngay dưới một đoạn $(v_1,v_2)$ và $(v_3,v_4)$, cùng màu với dải.
- **Vấn đề 3:** hộp ghi «bộ nhớ 64 GB» mà không nói là của ai.
  - Đề xuất: sửa thành «bộ nhớ một máy: 64 GB». Ghi thêm «mỗi đoạn 64 GB» trên dải 125 ô, để phép chia $8\,\mathrm{TB}/125$ hiện ngay trên hình.

### lec02-s05-02

- **Vấn đề 1:** dòng 2 «với δ = 1,…,β:» bị hiểu là chạy các dải lần lượt.
  - Đề xuất: gộp dòng 2–4 thành «song song với mọi δ và mọi $X_p$ của $X^{(\delta)}$:», kèm chú thích «▷ một công việc, mọi dải cùng lúc». Ở dòng 6 cũng ghi «song song với z».
- **Vấn đề 2:** viết $\lceil j\beta/N\rceil$ khó đọc.
  - Đề xuất: viết $\lceil j/(N/\beta)\rceil$, kèm chú thích «▷ bề rộng dải $N/\beta$».
- **Vấn đề 3:** MAP-TÍCH thay đổi hành vi chỉ qua một chú thích.
  - Đề xuất: thêm dòng «MAP-TÍCH-DẢI: như MAP-TÍCH, bảng $j\mapsto v_j$ chỉ chứa $v^{(\delta)}$». Dòng này nối với «Lưu ý» ở lec02-s04-03.
- **Vấn đề 4:** thiếu Đầu ra và giả thiết lưu trữ.
  - Đề xuất: thêm «Đầu ra: $y=Av$». Viết giả thiết thành: «mỗi tác vụ giữ được $N/\beta$ số; $A$, $v$ lưu sẵn theo dải nên CHIA-DẢI không tốn đọc thêm».
- **Vấn đề 5:** câu «Đúng vì …» không chỉ về bất biến cụ thể nào.
  - Đề xuất: sửa thành «… cặp phát ra như nhân theo hàng, nên bất biến ở s04-05 giữ nguyên».

### lec02-s05-03

Đây là trang tốt nhất của mạch: số liệu khớp với lec02-s04-04, theo dõi được $y_4$, và câu hỏi có ba lựa chọn đúng bằng ba giá trị trong bảng chi phí.

- **Vấn đề 1:** hai ô «1, 2» và «3, 4» trên đầu ma trận dễ bị đọc thành *chỉ số cột*. Lý do là $v=(1,2,3,4)$ có $v_j=j$.
  - Đề xuất: ghi rõ «$v^{(1)}=(1,2)$» và «$v^{(2)}=(3,4)$». Thêm hàng chỉ số cột «cột 1 2 | 3 4» phía trên.
- **Vấn đề 2:** bốn hộp tác vụ cùng một màu, nên không thấy chúng thuộc dải nào. Ở lec02-s05-01 hai dải đã có hai màu riêng (lam và lục).
  - Đề xuất về màu: tô $A_{11}$, $A_{21}$ và các cặp của chúng màu lam; tô $A_{12}$, $A_{22}$ và các cặp của chúng màu lục.
  - Đề xuất về nhãn: thêm ngoặc «dải 1» và «dải 2» ở cột «chia đầu vào».
  - Ở cột Reduce, viết $L_4=[\,3,\ 8\,]$ với số 3 màu lam và số 8 màu lục. Như vậy nhãn «từ hai dải» được thấy bằng màu, không chỉ bằng chữ.
- **Vấn đề 3:** sinh viên không thấy ngay ví dụ này khác ví dụ ở lec02-s04-04 ở đâu, vì hai bên có cùng 8 cặp và cùng $y$.
  - Đề xuất: dưới cột «chia đầu vào», thay nhãn «đọc đoạn» bằng dòng so sánh: «theo hàng: 4 tác vụ × 4 số = 16; chia dải: 4 × 2 = 8». Dòng này là chính số hạng $m\cdot N/\beta$ của lời giải.
  - Thêm một nhãn nhỏ ở cột Map: «cặp, $y$ như s04-04».

### lec02-s05-04

- **Vấn đề 1:** bảng có hai cột hằng (32 và 16). Trong khi đó điều cần thấy thì không có: cách chia trông ra sao, và vì sao $\beta$ quyết định cách chia.
  - Đề xuất: bảng còn năm cột, gồm $\beta$, cách chia, $I$, $H$ (Combine), bộ nhớ mỗi tác vụ.
    - Cột «cách chia» là ba lưới 4×4 thu nhỏ. Mỗi lưới có vạch dải đậm và bốn phần tô theo màu dải. Lưới đầu chia theo hàng, không có vạch. Lưới thứ hai chia thành khối 2×2 với một vạch. Lưới thứ ba chia theo cột với ba vạch.
    - Thêm ghi chú dưới bảng: «không Combine: $H=n=16$ mọi $\beta$; theo hàng: $I=32$ mọi cách chia. Với cùng cách chia, $H$ như s04-06: chia dải chỉ bớt $I$ và bộ nhớ.»
    - Thêm nhãn cạnh bảng: «$m=4$, mỗi tác vụ nằm trong một dải nên $\beta=4$ buộc chia theo cột».
- **Vấn đề 2:** câu «Trực quan» chưa chính xác và chưa rút ra kết luận nào.
  - Đề xuất: sửa thành «Hàng có bản ghi ở cả $\beta$ dải gửi ít nhất $\beta$ cặp dù có Combine, vì Combine không gộp qua tác vụ (s03-05).»
  - Thêm dòng kết luận: «$\beta$ tăng: $I$ và bộ nhớ giảm, $H$ tăng; chọn $\beta$ nhỏ nhất vừa bộ nhớ: $\beta=125$.» Dòng này cũng chuẩn bị cho câu tự kiểm tra ở lec02-s08-05.
- **Vấn đề 3:** thiếu thời gian và thiếu nhãn trường hợp.
  - Đề xuất: thêm «$n$ phép nhân, như theo hàng». Gắn nhãn «$H$ nhỏ nhất» cho $\beta=1$ và «$H$ lớn nhất, $I$ nhỏ nhất» cho $\beta=4$.
- **Vấn đề 4:** bài tập thiếu đề, và lời giải hiện cùng lúc với đề.
  - Đề xuất: viết đề là «Bài tập 02.3: không Combine, tính $C$ theo $n, m, N, \beta$; thử với ví dụ.»
  - Đặt lời giải sau một lượt bấm. Nếu thiếu chỗ, công thức $C$ thu về một dòng: $C=2n+mN/\beta=40$.
  - Nếu muốn có trang bài tập riêng như các mạch khác, phải gộp một trang khác trong mạch. Tôi không khuyên làm vậy, vì trang nào trong năm trang cũng đang mang một bước riêng của vòng rút gọn.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |
