# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Bài tập trên lớp", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `022f7c2` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,0; Hiểu trực quan thuật toán 5,5; Mạch dẫn dắt 7,0; Trực quan hóa 5,0; Liên kết ví dụ–toán 6,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Bài tập trên lớp", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 7, "Bài tập trên lớp" (Bài 09)

Phạm vi rà: 13 trang `lec09-s07-00` … `lec09-s07-12` trong `storyboard-mach.md`, đối chiếu với phần chung (`storyboard-chung.md`: bảng mạch, quy ước, hình H12) và ghi chú bài giảng (`ghi-chu.md` §1.1, §2.2, §3.2, §4.2–4.4). Tệp `exercises.md` không có trong thư mục, nên mình tính lại tay toàn bộ số liệu của sáu bài (xem mục 2).

---

## 1. Kể lại như sinh viên

*(Vai sinh viên học lần đầu, chỉ đọc "Mặt trang" và hình dự kiến của 13 trang. Nhớ mang máng là có học trên lớp, nhưng không mở lại trang giảng.)*

### 1.1. Ý đồ của mạch

Đây là giờ luyện tập gồm sáu bài. Mỗi bài có một trang đề và một trang lời giải. Các bài đi từ việc tính mômen của một dòng chín số, qua cận trên và cận dưới của $F_2$, độ dài đuôi dưới ba hàm băm, giá trị các biến AMS, rồi tới truy vấn và cập nhật thùng DGIM. Trang chiếu không nói **vì sao** chọn sáu bài này, mỗi bài luyện thuật toán nào của mạch nào, và cần mang theo định nghĩa gì. Vì vậy mình chỉ hiểu được là "luyện tính tay". **Không rút ra được từ trang chiếu (s07-00):** mục đích của giờ luyện và mối nối giữa các bài với các thuật toán.

### 1.2. Từng phương pháp, thuật toán

**a) Mômen của một dòng (s07-01, s07-02).**
- *Ý tưởng:* đếm số lần mỗi phần tử xuất hiện, rồi cộng các lũy thừa của chúng.
- *Các bước:* lập bảng số lần (phần tử 1 xuất hiện 3 lần, ba phần tử còn lại mỗi phần tử 2 lần). Bình phương rồi cộng được 21. Lập phương rồi cộng được 51.
- *Vì sao đúng:* định nghĩa $F_p$ không có trên trang. Mình chỉ đoán được nó từ dòng thay số $3^2+3\cdot2^2$.
- **Không rút ra được (s07-02):** dòng kiểm tra "$F_2$ đếm cặp vị trí cùng phần tử, $9+6+3\cdot2=21$". Mình không biết "cặp" có kể cặp $(i,i)$ hay không. Mình cũng không biết số 9 là $3^2$ của phần tử 1 hay là 9 vị trí, và số 6 là gì.

**b) $F_2$ lớn nhất và nhỏ nhất (s07-03, s07-04).**
- *Ý tưởng:* chuyển một lần xuất hiện từ phần tử này sang phần tử khác, rồi xem $F_2$ đổi bao nhiêu.
- *Các bước:* dồn hết các lần lặp vào một phần tử thì được giá trị lớn nhất. Chia đều để các tần suất lệch nhau không quá 1 thì được giá trị nhỏ nhất.
- *Khác bài a:* chuyển từ một dòng cụ thể sang cận cho mọi dòng có cùng $r$ và $d$.
- **Không rút ra được (s07-04):**
  - vì sao lượng $2(f_{u'}-f_u)+2$ quyết định hướng dồn hay san (trang không nói dấu của nó);
  - $Q'$ và $Q$ là gì ($Q'$ phần tử nào có $Q+1$ lần);
  - ở câu (c), cặp số nào là lớn nhất, cặp nào là nhỏ nhất ("910 và 8 110; 57 và 147" xếp nhỏ trước, trong khi đề hỏi (a) lớn nhất trước).

**c) Độ dài đuôi và ước lượng $2^R$ (s07-05, s07-06).**
- *Ý tưởng (đoán):* băm mỗi số ra 5 bit, đếm số bit 0 ở cuối, giữ giá trị lớn nhất $R$, rồi báo $2^R$.
- *Các bước:* tính $h(x)$, viết dạng nhị phân, đếm số 0 ở cuối, lấy max.
- **Không rút ra được (s07-05, s07-06):**
  - định nghĩa "độ dài đuôi". Bảng chỉ có các con số 0, 1, 2, 3, 4, không có giá trị băm nhị phân, nên mình không tự kiểm được;
  - $2^R$ ước lượng đại lượng gì. Trang không nêu số phần tử phân biệt thật là 7 để so với 1, 16, 16;
  - vì sao hàm (c) $4x$ hỏng: mọi đuôi đều ≥ 2. Dòng kiểm tra chỉ giải thích được hàm (a).

**d) Biến AMS (s07-07, s07-08).**
- *Ý tưởng:* ở mỗi vị trí, đếm phần tử ở vị trí đó còn xuất hiện bao nhiêu lần từ đó về sau, kể cả chính nó.
- *Các bước:* đọc bảng thì suy ra được quy tắc. Ví dụ vị trí 1 mang số 3, số 3 xuất hiện ở vị trí 1 và 5, nên $v_1=2$. Mỗi ước lượng bằng $9(2v-1)$, rồi lấy trung bình.
- *Khác bài a:* cùng dòng chín số, ra cùng số 21, nhưng không cần bảng tần suất. Mình tự nhận ra hai bài dùng chung dòng; trang không nói điều này.
- **Không rút ra được (s07-08):**
  - vì sao trung bình đúng bằng $F_2$. Trang chỉ trích "Định lý 09.19";
  - vì sao lại là $2v-1$;
  - dòng "tổng các $v_i$ bằng 15" kiểm cái gì.

**e) Truy vấn DGIM (s07-09, s07-10).**
- *Ý tưởng (từ H12):* các bit 1 được gom thành thùng có cỡ 8, 4, 4, 2, 1, 1. Để trả lời truy vấn, cộng đủ các thùng nằm trọn trong đoạn được hỏi và cộng một nửa thùng bị cắt ngang.
- *Khác các bài trước:* đây là bài toán cửa sổ, bảo đảm "cận 50%".
- **Không rút ra được (s07-09, s07-10):**
  - $b^*$ và $T$ là gì, "mốc phải" là gì, vì sao chỉ cộng một nửa $\lvert b^*\rvert$;
  - cách tìm vị trí $r-4$, $r-14$ trên H12 (hình không có nhãn chỉ số; đề không cho danh sách thùng);
  - số $y_{15}=9$ lấy từ đâu;
  - "cận 50%" chỉ được nêu tên, không có phép kiểm.

**f) Cập nhật DGIM (s07-11, s07-12).**
- *Ý tưởng (đoán từ bảng):* mỗi bit 1 mới là một thùng cỡ 1, và đôi khi các thùng gộp lại.
- **Không rút ra được (s07-11, s07-12):**
  - quy tắc gộp (ba thùng cùng cỡ thì gộp hai thùng cũ nhất);
  - cột "Gộp: 1, 2, 4" gộp thùng nào với thùng nào, mốc phải mới là gì, vì sao dừng ở cỡ 8;
  - trạng thái đầy đủ ở câu (b): trang chỉ ghi "thêm $(16,r-23)$ thay hai thùng cỡ 8 cũ nhất".

### 1.3. Các công thức chính

- **$F_2=3^2+3\cdot2^2$, $F_3=3^3+3\cdot2^3$ (s07-02):** số 3 là tần suất của phần tử 1, hệ số 3 là ba phần tử có tần suất 2, số mũ là bậc. Kể lại được nhờ bảng $f_u$.
- **$2(f_{u'}-f_u)+2$ (s07-04):** $f_{u'}$ là tần suất của phần tử nhận, $f_u$ là tần suất của phần tử cho. **Không rút ra được:** số $+2$ từ đâu ra, và dấu của biểu thức dẫn tới (a), (b) thế nào.
- **$F_2^{\max}=(r-d+1)^2+(d-1)$ (s07-04):** một phần tử có $r-d+1$ lần, $d-1$ phần tử còn lại mỗi phần tử 1 lần. Kể lại được một phần. Cụm "nhận mọi lần lặp" mơ hồ.
- **$F_2^{\min}=Q'(Q+1)^2+(d-Q')Q^2$ (s07-04):** **không rút ra được** ý nghĩa của $Q'$ và $d-Q'$.
- **$2^R$ (s07-06):** $R$ là đuôi dài nhất. **Không rút ra được:** $2^R$ ước lượng gì.
- **$9(2v_i-1)$ (s07-07, s07-08):** 9 là độ dài dòng (đề có ghi $r=9$), $v_i$ là bộ đếm hậu tố. **Không rút ra được:** vì sao nhân đôi rồi trừ 1, vì sao trung bình bằng $F_2$.
- **$\widehat y_5=2+2/2$, $\widehat y_{15}=8+4/2$ (s07-10):** số hạng thứ hai là nửa cỡ của $b^*$. **Không rút ra được:** $T$ đo gì (tổng cỡ các thùng mới hơn $b^*$), và vì sao (a) đúng khít còn (b) thừa 1.

**Các chỗ cần sửa trước hết** (mỗi chỗ đều "không rút ra được"): s07-00 (mục đích), s07-02 (dòng kiểm tra), s07-04 (dấu của lượng đổi, $Q'$, thứ tự (c)), s07-05/06 (định nghĩa đuôi, giá trị băm, $d=7$, hàm hỏng), s07-08 (cơ chế của định lý), s07-09/10 ($b^*$, $T$, vị trí, $y_{15}$), s07-11/12 (quy tắc gộp, các lượt gộp).

---

## 2. Kiểm số liệu (tính lại độc lập)

Mọi số trên mặt trang đều **đúng**.

- **09.7:** tần suất $f=(3,2,2,2)$; $F_2=21$; $F_3=51$. Dòng kiểm tra $9+6+6$ cũng đúng nếu hiểu là 9 cặp $(i,i)$, cộng 6 cặp có thứ tự $i\ne j$ của phần tử 1, cộng $3\cdot2$ cặp của phần tử 2, 3, 4.
- **09.15:** lượng đổi là $(f_{u'}+1)^2-f_{u'}^2+(f_u-1)^2-f_u^2=2(f_{u'}-f_u)+2$.
  - $r=100$, $d=11$: nhỏ nhất 910 với $Q=9$, $Q'=1$; lớn nhất $90^2+10=8\,110$.
  - $r=15$, $d=4$: nhỏ nhất $3\cdot16+9=57$; lớn nhất $12^2+3=147$.
- **09.8:**
  - (b) $3x+7 \bmod 32$ cho $x=1,2,3,4,5,6,9$ ra 10, 13, 16, 19, 22, 25, 2, tức đuôi 1, 0, 4, 0, 1, 0, 1.
  - (c) $4x \bmod 32$ ra 4, 8, 12, 16, 20, 24, 4, tức đuôi 2, 3, 2, 4, 2, 3, 2.
  - $R=0,4,4$. Số phần tử phân biệt thật là $d=7$.
- **09.9:** $v=(2,3,2,2,1,1,2,1,1)$, tổng 15. Ước lượng có tổng 189, trung bình 21.
- **09.11** (25 bit của H12):
  - $k=5$: 5 bit cuối là `10110`, nên $y_5=3$; $b^*=(2,r-4)$, $T=2$, $\widehat y_5=3$.
  - $k=15$: $y_{15}=9$; $b^*=(4,r-14)$, $T=8$, $\widehat y_{15}=10$.
- **09.12:**
  - Bit $r+1$: hai thùng cỡ 1, không gộp.
  - Bit $r+2$: ba lượt gộp lần lượt cho $(2,r+1)$, $(4,r-2)$, $(8,r-9)$, rồi dừng vì còn hai thùng cỡ 8.
  - Bit $r+3$: không gộp. Trạng thái cuối khớp s07-12.
  - Câu (b) đúng: thùng cỡ 16 có mốc $r-23$.

---

## 3. Trình tự NT-DSFA-14 và vị trí của mạch 7

Mạch 7 là mạch thực hành, đứng sau Tổng kết. Bước 10 (bài tập cuối mạch) đã nằm trong các mạch 2–5 (`s02-12`, `s03-17`, `s04-12`, `s05-07`), nên trình tự mười bước không áp trực tiếp vào mạch 7. Phần đã đúng:

- thứ tự bài theo mạch 1 → 2 → 3 → 4;
- không nêu lại ứng dụng (ứng dụng chỉ nêu một lần ở `s01-12`);
- không có đoạn mã trên trang chiếu;
- mỗi bài có một trang đề và một trang lời giải cùng tiêu đề.

**Các chỗ lệch hoặc đứt mạch so với trình tự:**

1. **Thiếu cải tiến và thuật toán phụ (cả mạch).** Không bài nào luyện GỘP-ƯỚC-LƯỢNG/mẹo trung vị (cải tiến của mạch 3), COUNT-MIN (thuật toán phụ của mạch 3) hay PHẦN-TỬ-PHỔ-BIẾN (cải tiến, mạch 5). Mục tiêu 4 và 6 của bài không có bài luyện trên lớp. Câu "Thứ tự theo mạch 1 → 2 → 3 → 4" ở đầu mạch xác nhận mạch 5 vắng mặt.
2. **Mất mối nối "hàm con có tên, gọi lại".** Các trang lời giải không gọi tên bước của listing:
   - *đo đuôi*, *giữ đuôi dài nhất* ở s07-06;
   - *tăng đếm* ở s07-08;
   - *tìm thùng biên*, *cộng thùng* ở s07-10;
   - *thêm thùng*, *gộp dây chuyền* ở s07-12.

   Sinh viên vì thế không nối được bài luyện về listing ở `s02-05`, `s03-07`, `s04-04`.
3. **Bước đánh giá chỉ được gọi lại ở hai bài.** s07-08 trích Định lý 09.19 và s07-10 trích cận 50%. Ba bài sau không gọi lại kết quả đánh giá tương ứng:
   - s07-06: mô hình băm lý tưởng (Định nghĩa 09.7) và tính bất biến của $R$ khi phần tử lặp (Mệnh đề 09.10);
   - s07-12: Định lý 09.32 (cập nhật giữ sáu quy tắc) và Mệnh đề 09.35 (khấu hao một lượt gộp cho mỗi bit 1);
   - s07-04: không nói kết quả cho biết gì về vai trò của $F_2$.
4. **Bước kiểm tra lại không đồng đều.** s07-02, s07-06, s07-08 có dòng "Kiểm tra". s07-04, s07-10, s07-12 không có. Đầu mạch lại nói mọi trang lời giải đều nêu bước kiểm tra (dù ở ghi chú diễn giả).
5. **Hiện dần theo lượt bấm.** Quy tắc NT-DSFA-16 c không cho mạch 7 dùng fragment. s07-12 thực chất là một trang chạy tay (dây chuyền ba mức), nên cần bảng tĩnh tách từng lượt (đề xuất ở mục 4). Không nên xin ngoại lệ fragment.

---

## 4. Góp ý từng trang

### `lec09-s07-00`
- **Vấn đề:** lead chỉ kể tên chủ đề, không nói mục đích (mục 1.1).
- **Đề xuất:** đổi lead thành "Chạy tay lại mômen, độ dài đuôi, biến AMS và thùng DGIM trên dữ liệu mới." Câu này nói rõ việc phải làm (chạy tay) và đối tượng (dữ liệu mới), dài tương đương bản cũ. Ghi chú diễn giả nêu bảng "bài ↔ mạch ↔ listing".

### `lec09-s07-01` (đề 09.7)
- Thêm "**Nhắc lại:** $f_u$ là số lần $u$ xuất hiện; $F_p=\sum_uf_u^{\,p}$." Trang đề có trần 60, còn rộng.

### `lec09-s07-02` (lời giải 09.7)
- **Vấn đề:** dòng kiểm tra khó hiểu (mục 1.2a).
- **Đề xuất:** đổi thành "Kiểm tra: tổng hàng $f_u$ bằng $F_1=9$; $F_2$ đếm cặp $(i,j)$ có $x_i=x_j$: 9 cặp $i=j$, thêm $3\cdot2+3\cdot2$ cặp $i\ne j$."
- Thêm một dòng liên kết với "Trực quan" ở `s01-07`: "Phần tử 1 góp 9 trong 21 ở $F_2$, 27 trong 51 ở $F_3$: bậc cao nhấn phần tử lặp nhiều." Dòng này nối ví dụ với kết luận đã học, không tốn trang.

### `lec09-s07-03` (đề 09.15)
- Ghi rõ ràng buộc: "mỗi phần tử trong $d$ phần tử xuất hiện ít nhất một lần".
- Gợi ý "xét việc chuyển một lần xuất hiện giữa hai phần tử" đặt ở ghi chú diễn giả, để giảng viên đưa ra khi lớp bí.

### `lec09-s07-04` (lời giải 09.15): cần sửa nhiều nhất
- **Dấu của lượng đổi:** thêm câu "Dồn về phần tử đông hơn thì $F_2$ tăng; san từ phần tử hơn ít nhất 2 lần thì $F_2$ giảm."
- **Nhãn công thức (NT31, mỗi nhãn ≤ 6 âm tiết):**
  - $F_2^{\min}=\underbrace{Q'(Q+1)^2}_{Q'\ \text{phần tử}}+\underbrace{(d-Q')Q^2}_{\text{còn lại}}$;
  - $F_2^{\max}=\underbrace{(r-d+1)^2}_{\text{một phần tử}}+\underbrace{(d-1)}_{\text{mỗi phần tử 1}}$.
- **Câu (c):** xếp theo thứ tự đề hỏi: "(c) lớn nhất 8 110 và 147; nhỏ nhất 910 và 57. Cặp đầu là hai dòng một trăm phần tử."
- **Kiểm tra:** thêm "$d=r$ cho cả hai bằng $r$; $d=1$ cho $r^2$."
- **Diễn giải:** thêm "$F_2$ chạy từ khoảng $r^2/d$ tới khoảng $r^2$, nên $F_2$ đo độ lệch mà $F_0$, $F_1$ không thấy." Câu này trả lời "vì sao làm bài này".
- **Hình mới H19 `f2-don-san-slide.svg` (so sánh), cùng ngôn ngữ với H2 ở `s01-09`:**
  - hai biểu đồ cột với $r=15$, $d=4$: trái "đều nhất" gồm các cột 4, 4, 4, 3, nhãn "F₂ = 57"; phải "lệch nhất" gồm các cột 12, 1, 1, 1, nhãn "F₂ = 147";
  - một mũi tên cong từ đỉnh một cột thấp sang cột cao, nhãn "chuyển 1 lần";
  - nhãn chung "r = 15, d = 4"; cột 12 nền nhạt viền đậm;
  - 6 nhãn, mỗi nhãn ≤ 5 âm tiết.
- **Ngân sách chữ:** trang có hình thì trần là 30. Cần chuyển số của câu (c) vào nhãn hình và đo lại bằng `deck_lint.py`. Nếu vượt trần, bỏ hình và giữ trang chữ (trần 40) với các dòng trên.

### `lec09-s07-05` (đề 09.8)
- Thêm "**Nhắc lại:** độ dài đuôi là số bit 0 ở cuối $h(x)$ viết 5 bit; $R$ là đuôi dài nhất trên dòng."
- Thêm câu "(d) so với số phần tử phân biệt của dòng." để sinh viên tự so ước lượng với $d$.

### `lec09-s07-06` (lời giải 09.8)
- **Bảng:** mỗi hàm thêm một hàng giá trị băm nhị phân, các bit 0 cuối nền nhạt viền đậm, cột đạt $R$ tô `\tA`.
  - (b): `01010`, `01101`, `10000`, `10011`, `10110`, `11001`, `00010`;
  - (c): `00100`, `01000`, `01100`, `10000`, `10100`, `11000`, `00100`.

  Chữ số trong ô bảng không tính vào số đếm, nên bảng dài thêm mà không tốn trần.
- **Thay dòng kiểm tra bằng diễn giải:** "Diễn giải: $d=7$. Hàm (a) luôn có bit cuối 1, hàm (c) luôn có hai bit cuối 0: cả hai trái mô hình băm lý tưởng. Hàm (b) cho 16, nằm trong $(d/4,4d)$." Đây là ý dạy chính của bài. Nó nối với ví dụ $2x\bmod32$ ở §2.2 của ghi chú.
- **Ghi chú diễn giả:**
  - giá trị 1 và 5 lặp lại cho cùng đuôi (Mệnh đề 09.10);
  - trung vị của 1, 16, 16 là 16: trung vị không sửa được hàm hỏng có hệ thống. Ý này nối với cải tiến của mạch 3 mà không tốn trang.

### `lec09-s07-07` (đề 09.9)
- Thêm "**Nhắc lại:** $v_i$ đếm $x_i$ từ vị trí $i$ về sau, kể cả $i$."
- Nêu rõ "dòng của bài mômen" (VP-DSFA-6) và thêm câu "(c) so với $F_2$ của bài mômen."

### `lec09-s07-08` (lời giải 09.9)
- **Bảng chính:** thay hàng "ước lượng" bằng hàng $2v_i-1$ (3, 5, 3, 3, 1, 1, 3, 1, 1). Ghi một dòng: "ước lượng $=9(2v_i-1)$; trung bình $=\sum_i(2v_i-1)=21$, số 9 triệt tiêu." Dòng này chính là bước một của chứng minh.
- **Bảng nhóm theo phần tử**, cột `Phần tử | Vị trí | 2v−1 | Tổng`:
  - 1 | 2, 4, 8 | 5, 3, 1 | 9;
  - 2 | 7, 9 | 3, 1 | 4;
  - 3 | 1, 5 | 3, 1 | 4;
  - 4 | 3, 6 | 3, 1 | 4.

  Mỗi phần tử góp $1+3+\cdots+(2f-1)=f^2$. Đây là chứng minh Định lý 09.19 chạy trên số.
- **Kiểm tra:** thay dòng "tổng $v_i$ bằng 15" (sinh viên không biết vì sao là 15) bằng "Kiểm tra: $9+4+4+4=21=F_2$ của bài mômen."
- **Diễn giải về phương sai:** "Một biến lẻ cho 9 hoặc 45; chỉ trung bình mới bằng 21." Câu này nối với kết quả 55 so với 59 ở `s03-08`.
- **Ngân sách chữ:** trang không có hình, trần 40, còn đủ chỗ.

### `lec09-s07-09` (đề 09.11)
- **Vấn đề:** H12 không có nhãn chỉ số, đề không cho mốc phải.
- **Đề xuất:** thêm vào hộp đề danh sách thùng dưới dạng một công thức: "thùng (cỡ, mốc phải) $(8,r-22),(4,r-14),(4,r-8),(2,r-4),(1,r-2),(1,r-1)$". Một cụm `$…$` chỉ tính 1 đơn vị.
- Thêm câu "Ước lượng chỉ dùng danh sách thùng; giá trị đúng đếm trên 25 bit của hình." Câu này cho thấy DGIM chỉ lưu các cặp (cỡ, mốc).
- **Ngân sách chữ:** trang có hình, trần 30, nên đo lại. Nếu vượt, bỏ cụm "so với giá trị đúng" và chuyển thành câu (c).

### `lec09-s07-10` (lời giải 09.11)
- **Nhắc lại và tên bước:** thêm "**Nhắc lại:** $b^*$ là thùng cũ nhất có mốc phải trong đoạn hỏi; $T$ là tổng cỡ các thùng mới hơn." Gọi tên hai bước *tìm thùng biên* và *cộng thùng*.
- **Công thức hiển thị theo phân rã $y_k=T+\pi$ của Định lý 09.34:**
  - (a) $\widehat y_5=2+\tD{2}/2=3$, $y_5=2+\pi=2+1=3$;
  - (b) $\widehat y_{15}=8+\tD{4}/2=10$, $y_{15}=8+1=9$.
- **Kiểm tra:** thêm "$4{,}5\le10\le13{,}5$" thay cho cụm "trong cận 50%".
- **Diễn giải:** "Đoán $\lvert b^*\rvert/2$; đúng khít khi thùng biên có đúng $\lvert b^*\rvert/2$ bit trong đoạn."
- **Hình mới H20 `dgim-hai-truy-van-slide.svg`:**
  - hai hàng, mỗi hàng là 25 ô bit của H12;
  - hàng (a): vạch nét đứt trước $r-4$, nhãn "k = 5"; thùng $(2,r-4)$ nền `term-d` nhạt; bit 1 ở $r-7$ nét đứt;
  - hàng (b): vạch trước $r-14$, nhãn "k = 15"; thùng $(4,r-14)$ nền `term-d`; ba bit 1 ở $r-21$, $r-19$, $r-18$ nét đứt;
  - nhãn mỗi hàng: "T = 2" / "T = 8" và một nhãn "ngoài" chung, tổng ≤ 7 nhãn.

  Cách vẽ giống H14 của `s04-06` ($k=10$), nên ba truy vấn $k=5$, 10, 15 cho thấy đủ hai trường hợp đúng khít và thừa.
- **Ngân sách chữ:** trần 30 khi có hình. Chữ hiện khoảng 16 đơn vị, các dòng đề xuất đưa lên khoảng 28; đo lại bằng `deck_lint.py`.

### `lec09-s07-11` (đề 09.12)
- Thêm "**Nhắc lại:** có ba thùng cùng cỡ thì gộp hai thùng cũ nhất; mốc phải mới là mốc của thùng mới hơn."
- Nói rõ trạng thái đầu chính là "cửa sổ hai mươi lăm bit sau một bit 1 mới" (trang chạy tay `s04-05`), với $r$ là vị trí hiện tại.

### `lec09-s07-12` (lời giải 09.12)
- **Bảng mới**, cột `Bước | Thùng gộp | Thành | Các cỡ`, gọi tên bước như trang chạy tay:
  - $r+1$ *thêm thùng* | — | — | 8, 4, 4, 2, 2, 1, 1;
  - $r+2$ *gộp dây chuyền* | $(1,r),(1,r+1)$ | $(2,r+1)$ | …;
  - lượt tiếp | $(2,r-5),(2,r-2)$ | $(4,r-2)$ | …;
  - lượt tiếp | $(4,r-15),(4,r-9)$ | $(8,r-9)$ | 8, 8, 4, 2, 1, dừng vì còn hai thùng cỡ 8;
  - $r+3$ *thêm thùng* | — | — | 8, 8, 4, 2, 1, 1.
- **Câu (b):** ghi trạng thái đầy đủ sau $r+3$: $(16,r-23)$, $(8,r-9)$, $(4,r-2)$, $(2,r+1)$, $(1,r+2)$, $(1,r+3)$. Dùng chữ "thay", không dùng "thêm".
- **Kiểm tra:** thêm "tổng cỡ 21 lên 24, đúng ba bit 1 mới."
- **Liên kết đánh giá:** thêm "Ba bit 1, ba lượt gộp: khớp cận khấu hao một lượt mỗi bit 1." Câu này nối với Mệnh đề 09.35. Cũng nhắc phép "nhớ" khi cộng 1 nhị phân của §4.3 trong ghi chú.
- **Ngân sách chữ:** trang không có hình, trần 40, chữ ước khoảng 35.

### Bổ sung bài luyện cho cải tiến và thuật toán phụ (tùy chọn)
- Cách không tốn trang: ghi chú diễn giả của s07-06 nối ba ước lượng với trung vị (đã nêu ở trên).
- Nếu muốn phủ Mục tiêu 4: **thay** cặp 09.7 (s07-01, s07-02) bằng một bài chạy COUNT-MIN trong `exercises.md` (nếu tệp có bài như vậy; mình không mở được tệp này).
  - Lý do bỏ 09.7: s07-08 đã tái tạo $F_2=21$ trên cùng dòng.
  - Câu hỏi $F_3$ chuyển vào ghi chú diễn giả của s07-08.
  - Số trang mạch 7 không đổi.

---

## 5. Ngân sách trang

- **Phần giảng:** 71/72 trang. Không đề xuất nào ở trên chạm vào phần giảng.
- **Mạch 7:** 13/14 trang. Không đề xuất nào thêm trang:
  - H19 và H20 đặt trên trang có sẵn (s07-04, s07-10);
  - bảng mới thay bảng cũ;
  - phương án COUNT-MIN là thay cặp s07-01/02, số trang không đổi.
- **Ba trang đổi trần chữ khi thêm hình:** s07-04 và s07-10 xuống trần 30. Phải đo lại bằng `deck_lint.py`; với s07-04 đã nêu phương án dự phòng (bỏ hình).

## 6. Thứ tự ưu tiên sửa

1. s07-12, s07-10, s07-09: quy tắc gộp, $b^*$ và $T$, danh sách thùng, phân rã $T+\pi$, và H20.
2. s07-06, s07-05: giá trị băm nhị phân, $d=7$, hàm hỏng trái mô hình băm lý tưởng.
3. s07-08: bảng nhóm theo phần tử (chứng minh chạy trên số).
4. s07-04: dấu của lượng đổi, nhãn $Q'$, thứ tự (c), H19.
5. Các dòng "Nhắc lại" trên trang đề; s07-02; lead của s07-00.

---

## 7. Chấm điểm

Mục Kể lại như sinh viên chưa làm được đầy đủ chỉ từ "Mặt trang" và hình dự kiến: nhiều chỗ ở ý 2 và ý 3 phải ghi "không rút ra được". Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 5 |
| Liên kết ví dụ–toán | 6 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6 |
