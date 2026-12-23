# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Bài tập trên lớp", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `d163b2b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach7-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Bài tập trên lớp", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 7 "Bài tập trên lớp", Bài 09 (bản sau chỉnh sửa)

Bản này có 14 trang, từ `lec09-s07-00` tới `lec09-s07-13`. Tôi đối chiếu với `nhan-xet-truoc.md`, `storyboard-chung.md` (bảng mạch, hình H12 và H19, quy ước đếm chữ) và ghi chú §1.1, §2.2, §3.2, §4.2–4.4. Lời giải 09.15 được tách thành hai trang, nên các trang từ lời giải 09.8 trở đi lùi một mã so với nhận xét trước:

| Nhận xét trước | Bản này | Nội dung |
|---|---|---|
| s07-04 | s07-04, s07-05 | lời giải 09.15 (phép chuyển, câu (a); câu (b), (c), kiểm tra) |
| s07-05, s07-06 | s07-06, s07-07 | 09.8 (đề, lời giải) |
| s07-07, s07-08 | s07-08, s07-09 | 09.9 |
| s07-09, s07-10 | s07-10, s07-11 | 09.11 |
| s07-11, s07-12 | s07-12, s07-13 | 09.12 |

---

## 1. Kể lại như sinh viên

*(Tôi đóng vai sinh viên học lần đầu, chỉ đọc "Mặt trang" và hai hình H12, H19.)*

### 1.1. Ý đồ của phần này

Đây là giờ luyện tập sáu bài, chạy tay lại bốn thứ đã học: mômen, độ dài đuôi, biến AMS và thùng DGIM. Hai bài đầu tính đáp số chính xác (mômen của một dòng, rồi $F_2$ lớn nhất và nhỏ nhất). Bốn bài sau chạy ba cấu trúc ước lượng và so kết quả với đáp số đúng. Tôi chỉ nhận ra mạch "đáp số đúng, rồi ước lượng, rồi so" khi đã đọc tới trang lời giải ($d=7$ ở s07-07, "đúng $F_2$" ở s07-09, $y_5$, $y_{15}$ ở s07-11).

**Không rút ra được từ trang chiếu (s07-00):**
- vì sao luyện đúng sáu bài này;
- sợi chỉ chung "so ước lượng với đáp số đúng";
- mỗi bài luyện thuật toán nào của mạch nào. Lead chỉ liệt kê tên chủ đề.

### 1.2. Từng phương pháp, thuật toán

**a) Mômen của một dòng (s07-01, s07-02)**
- *Ý tưởng:* đếm số lần mỗi phần tử xuất hiện, rồi cộng các lũy thừa bậc $p$.
- *Các bước:* lập bảng tần suất (phần tử 1 ba lần, ba phần tử còn lại mỗi phần tử hai lần). Bình phương rồi cộng được 21, lập phương rồi cộng được 51. Phần tử 1 góp 9/21 rồi 27/51, nên bậc càng cao càng nhấn phần tử lặp nhiều.
- *Vì sao đúng:* dòng "Nhắc lại" ở s07-01 cho định nghĩa, nên tôi tự kiểm được.
- **Không rút ra được (s07-02):** dòng "cặp $(i,i')$ cùng phần tử: $9+6+3\cdot2$". Tôi đọc "9" là $3^2$ của phần tử 1, nhưng khi đó $6+3\cdot2=12$ lại không phải $3\cdot4$. Trang không nói cặp là cặp có thứ tự, có kể $i=i'$, và rằng 9 là số cặp $i=i'$ (chín vị trí).

**b) $F_2$ lớn nhất và nhỏ nhất (s07-03 … s07-05)**
- *Ý tưởng:* chuyển một lần xuất hiện từ phần tử này sang phần tử khác, rồi xem $F_2$ đổi bao nhiêu.
- *Các bước:*
  - chuyển sang phần tử đông hơn hay bằng thì $F_2$ tăng ít nhất 2;
  - san từ phần tử đông hơn ít nhất 2 lần thì $F_2$ giảm;
  - dồn mãi thì được giá trị lớn nhất: một phần tử đông, mỗi phần tử khác một lần;
  - san tới khi các tần suất lệch nhau không quá 1 thì được giá trị nhỏ nhất: $Q'$ phần tử có $Q+1$ lần, còn lại $Q$ lần;
  - thay số: lớn nhất 8 110 và 147, nhỏ nhất 910 và 57; hai trường hợp biên $d=1$, $d=r$ khớp.
- *Khác bài a:* đi từ một dòng cụ thể sang cận cho mọi dòng có cùng $r$ và $d$.
- **Không rút ra được:**
  - (s07-04) vì sao phần tử đông có đúng $r-d+1$ lần. Cụm "nhận mọi lần lặp" không nói có $r-d$ lần lặp;
  - (s07-05) bài này dạy gì về $F_2$. Trang không nói cặp $(100,11)$ chính là "hai dòng một trăm phần tử" ở mở đầu (910 và 8 110), tức hai dòng đó là hai cực.

**c) Độ dài đuôi và $2^R$ (s07-06, s07-07)**
- *Ý tưởng:* băm mỗi giá trị ra 5 bit, đếm số bit 0 ở cuối, giữ đuôi dài nhất $R$, báo $2^R$.
- *Các bước:* bảng cho giá trị băm nhị phân, các bit 0 cuối nền nhạt và ô đạt $R$ được tô, nên tôi tự kiểm được. Kết quả là $R=0,4,4$, ước lượng 1, 16, 16, so với $d=7$.
- **Không rút ra được:**
  - (s07-06) $2^R$ ước lượng đại lượng gì. Tôi chỉ đoán được nhờ dòng "$d=7$" ở trang sau;
  - (s07-07) vì sao bảng chỉ có bảy cột khi dòng có chín số. Hai số 1 và 5 lặp lại, nhưng trang không nói phần tử lặp cho lại cùng đuôi nên $R$ không đổi;
  - (s07-07) "khác băm lý tưởng" nghĩa là gì: băm lý tưởng cho đuôi $\ge1$ ở khoảng nửa số giá trị, còn hàm (a) không cho giá trị nào;
  - (s07-07) 16 so với 7 là tốt hay tệ: khoảng $(d/4,4d)$ không có trên trang.

**d) Biến AMS (s07-08, s07-09)**
- *Ý tưởng:* ở mỗi vị trí, đếm phần tử ở vị trí đó còn xuất hiện bao nhiêu lần từ đó về sau, kể cả chính nó.
- *Các bước:* bảng $v_i$, rồi $2v_i-1$, rồi ước lượng $9(2v_i-1)$. Lấy trung bình thì số 9 triệt tiêu, còn $\sum(2v_i-1)=21$, đúng $F_2$ của bài mômen. Bảng nhóm theo phần tử cho thấy phần tử 1 góp $5+3+1=9$, mỗi phần tử khác góp $3+1=4$.
- *Khác bài a:* không cần bảng tần suất. Mỗi vị trí chỉ giữ một bộ đếm.
- **Không rút ra được (s07-09):**
  - vì sao lấy trung bình trên chín vị trí. Trang không nói biến AMS chọn một vị trí ngẫu nhiên đều, nên trung bình trên mọi vị trí chính là kỳ vọng;
  - vì sao nhân đôi rồi trừ 1. Tôi thấy $9=3^2$ và $4=2^2$, nhưng trang không nêu quy luật $1+3+\cdots+(2f-1)=f^2$, cũng không nối $2v_i-1$ với các "cặp" ở dòng kiểm tra của s07-02.

**e) Truy vấn DGIM (s07-10, s07-11)**
- *Ý tưởng (đọc từ H12, H19):* các bit 1 được gom thành thùng mang cặp (cỡ, mốc phải). Truy vấn cộng đủ các thùng mới hơn thùng biên, cộng thêm nửa thùng biên.
- *Các bước:*
  - *tìm thùng biên:* thùng cũ nhất có mốc phải trong đoạn hỏi, có ở dòng "Nhắc lại" và nhãn "thùng biên";
  - *cộng thùng:* $T=2$ rồi $T=8$, được ước lượng 3 và 10, so với giá trị đúng 3 và 9.
- *Khác các bài trước:* bài toán cửa sổ, chỉ dùng danh sách thùng.
- **Không rút ra được (s07-11):**
  - $T$ đo gì. Trên trang chỉ có con số $T$ và nhãn trên hình;
  - số "+1" trong $y_5=2+1$, $y_{15}=8+1$ là gì. Phải nhìn kỹ H19 mới thấy đó là số bit 1 của thùng biên nằm trong đoạn;
  - vì sao (a) đúng khít còn (b) thừa 1;
  - hai khoảng $[1{,}5;4{,}5]$, $[4{,}5;13{,}5]$ ở dòng "Kiểm tra" là gì. Cận $\tfrac12y\le\widehat y\le\tfrac32y$ không được nêu tên.

**f) Cập nhật DGIM (s07-12, s07-13)**
- *Ý tưởng:* mỗi bit 1 mới là một thùng cỡ 1. Khi có ba thùng cùng cỡ, gộp hai thùng cũ nhất và giữ mốc phải của thùng mới hơn (có ở "Nhắc lại").
- *Các bước (bảng):*
  - $r+1$: thêm thùng, hai thùng cỡ 1, không gộp;
  - $r+2$: thêm thùng, rồi gộp dây chuyền ba lượt (1, 2, 4), còn hai thùng cỡ 8;
  - $r+3$: thêm thùng;
  - câu (b) thêm một lượt gộp hai thùng cỡ 8 thành $(16,r-23)$.
- **Không rút ra được (s07-13):**
  - lượt gộp cỡ 8 của câu (b) xảy ra ở bước nào;
  - trạng thái đầy đủ sau cùng của câu (b);
  - dòng "tổng cỡ 21 thành 24" áp cho câu nào (chỉ đúng với (a));
  - đề hỏi "sau mỗi bit" nhưng chỉ bước cuối có danh sách (cỡ, mốc).

### 1.3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Rút ra được? |
|---|---|---|
| $F_p=\sum_uf_u^p$ (s07-01) | $f_u$ đếm số lần $u$ xuất hiện, $p$ là bậc; cộng theo mọi phần tử | được |
| $F_2=3^2+3\cdot2^2$ (s07-02) | 3 là tần suất của phần tử 1; hệ số 3 là ba phần tử có tần suất 2 | được |
| $\Delta F_2=\ldots=2(f_{u'}-f_u)+2$ (s07-04) | hai hạng tử bình phương sau trừ hai hạng tử trước của hai phần tử bị đổi; dấu quyết định dồn hay san (câu ngay dưới) | được |
| $F_2^{\max}=(r-d+1)^2+(d-1)$ (s07-04) | phần tử đông, bình phương; $d-1$ phần tử còn lại góp 1 mỗi phần tử | **một phần:** vì sao $r-d+1$ |
| $F_2^{\min}=Q'(Q+1)^2+(d-Q')Q^2$ (s07-05) | $Q$ là thương $r/d$, $Q'$ là số dư; $Q'$ phần tử đông hơn một lần | được |
| $2^R$ (s07-06, s07-07) | $R$ là đuôi dài nhất | **một phần:** ước lượng gì, so với gì |
| $9(2v_i-1)$ (s07-08, s07-09) | 9 là độ dài dòng, $v_i$ là bộ đếm hậu tố | **một phần:** vì sao $2v-1$; vì sao trung bình là kỳ vọng |
| $\widehat y_5=2+\tD{2}/2$, $\widehat y_{15}=8+\tD{4}/2$ (s07-11) | số hạng màu D là nửa cỡ thùng biên | **một phần:** $T$ đo gì |
| $y_5=2+1$, $y_{15}=8+1$ (s07-11) | phần cộng đủ cộng phần thật của thùng biên | **không rút ra được** nghĩa của số hạng 1 nếu không nhìn H19 |
| khoảng ở dòng "Kiểm tra" (s07-11) | | **không rút ra được** |

**Các chỗ cần sửa trước hết:**
- s07-00: mục đích;
- s07-02: dòng kiểm tra;
- s07-07: phần tử lặp, nghĩa của "băm lý tưởng", khoảng $(d/4,4d)$;
- s07-09: vì sao $2v-1$, vì sao trung bình là kỳ vọng;
- s07-11: $T$, số hạng "+1", đúng khít hay thừa, tên cận 50%;
- s07-13: câu (b);
- s07-04, s07-05: $r-d$ lần lặp, mối nối với hai dòng một trăm phần tử.

---

## 2. Kiểm số liệu

Tôi tính lại tay toàn bộ. **Mọi số đều đúng.**

- **09.7:** $f=(3,2,2,2)$, $F_2=21$, $F_3=51$; tỷ phần 9/21 và 27/51.
- **09.15:**
  - $\Delta F_2=2(f_{u'}-f_u)+2$;
  - $(100,11)$: $90^2+10=8\,110$; $Q=9$, $Q'=1$, $100+10\cdot81=910$;
  - $(15,4)$: $12^2+3=147$; $Q=3$, $Q'=3$, $48+9=57$;
  - $d=1$ cho $r^2$, $d=r$ cho $r$ ở cả hai công thức.
- **09.8:** mọi giá trị băm trong bảng đúng (ví dụ $3\cdot9+7=34\equiv2$, ra `00010`); $R=0,4,4$; $d=7$.
- **09.9:** $v=(2,3,2,2,1,1,2,1,1)$; $\sum(2v_i-1)=21$; bảng nhóm đúng.
- **09.11:**
  - $k=5$: hậu tố `10110` có 3 bit 1; $b^*=(2,r-4)$, $T=2$;
  - $k=15$: hậu tố `101110110010110` có 9 bit 1; $b^*=(4,r-14)$, chỉ bit $r-14$ của nó nằm trong đoạn; $T=8$;
  - hai khoảng $[y/2,3y/2]$ đúng.
- **09.12:**
  - trạng thái đầu khớp Ví dụ 09.11 viết lại theo $r'=r+1$;
  - ba lượt gộp ở $r+2$ cho $(2,r+1)$, $(4,r-2)$, $(8,r-9)$;
  - (a) đúng;
  - (b) đúng: thùng cỡ 16 lấy mốc của thùng mới hơn, $r-23$.
  - **Lưu ý:** "tổng cỡ 21 thành 24" chỉ đúng cho (a). Ở (b), thùng cỡ 8 cũ hơn làm tổng thành 29 rồi 32.

---

## 3. Đối chiếu với nhận xét trước

| Đề xuất trước | Trang nay | Trạng thái | Nhận xét |
|---|---|---|---|
| Lead nói mục đích ("trên dữ liệu mới") | s07-00 | **chưa** | lead vẫn chỉ kể tên chủ đề |
| "Nhắc lại" $f_u$, $F_p$ | s07-01 | đã làm | tốt |
| Viết lại dòng kiểm tra (cặp $i=j$, $i\ne j$; $F_1=9$) | s07-02 | **một phần** | có chữ "cặp $(i,i')$" nhưng vẫn mơ hồ như trước (mục 1.2a) |
| Dòng "phần tử 1 góp 9/21, 27/51" | s07-02 | đã làm | tốt, nối với "Trực quan" ở `s01-07` |
| Câu về dấu của lượng đổi | s07-04 | đã làm | đúng ý; cụm "san khi hơn $\ge2$" khó đọc |
| Nhãn hạng tử cho $F_2^{\max}$, $F_2^{\min}$ | s07-04, s07-05 | đã làm | dùng `(1)`, `(2)` cộng `.formula-legend`, khớp quy ước công thức trung tâm |
| (c) theo thứ tự đề | s07-05 | đã làm | tốt |
| "Kiểm tra" $d=1$, $d=r$ | s07-05 | đã làm | nên nói "cả hai công thức" |
| "Diễn giải" $F_2$ đo độ lệch | s07-05 | **chưa** | đây là chỗ trả lời "vì sao làm bài này" |
| Hình H19 dồn/san | (bỏ) | thay bằng tách trang | đúng phương án dự phòng; tách hai trang là hợp lý vì trang có hình chỉ có trần 30 |
| "Nhắc lại" độ dài đuôi | s07-06 | đã làm | tốt |
| Câu (d) so với $d$ | s07-06 | **chưa** | trang lời giải có $d=7$ nhưng đề không hỏi |
| Giá trị băm nhị phân, tô bit 0, tô $R$ | s07-07 | đã làm | tốt nhất trong các thay đổi: sinh viên tự kiểm được |
| "Diễn giải" hàm hỏng, $(d/4,4d)$ | s07-07 | **một phần** | có "(a) luôn 0, (c) luôn $\ge2$"; thiếu lý do (lẻ, chia hết cho 4) và khoảng $(d/4,4d)$ |
| "Nhắc lại" $v_i$; gọi dòng bằng tên | s07-08 | **một phần** | có "Nhắc lại"; dòng gọi là "của Bài tập 09.7", chưa theo tên đối tượng (VP-DSFA-6) |
| Hàng $2v_i-1$; câu "9 triệt tiêu" | s07-09 | đã làm | tốt |
| Bảng nhóm theo phần tử | s07-09 | đã làm | thiếu câu "mỗi phần tử góp $f_u^2$" nên chứng minh chưa thành lời |
| "Kiểm tra" $9+4+4+4=21$ | s07-09 | đã làm | tốt |
| Diễn giải phương sai (9 hay 45) | s07-09 | chưa | không bắt buộc |
| Danh sách thùng trong đề | s07-10 | thay bằng nhãn trên H12 | đủ: H12 có nhãn cặp (cỡ, mốc phải) |
| "Nhắc lại" $b^*$ và $T$ | s07-11 | **một phần** | có $b^*$, chưa có $T$ |
| Gọi tên *tìm thùng biên*, *cộng thùng* | s07-11 | đã làm | tốt |
| Phân rã $y_k=T+\pi$ | s07-11 | **một phần** | có $2+1$, $8+1$ nhưng số hạng 1 chưa có tên |
| "Kiểm tra" bằng khoảng | s07-11 | đã làm | chưa gọi tên cận 50% |
| Diễn giải đúng khít hay thừa | s07-11 | **chưa** | |
| Hình hai truy vấn | s07-11 (H19) | đã làm | 6 nhãn; nên đổi nhãn để hình chở số hạng "+1" (mục 5) |
| "Nhắc lại" quy tắc gộp | s07-12 | đã làm | tốt, gọn |
| Gọi trạng thái đầu bằng tên | s07-12 | **chưa** | vẫn ghi "trạng thái cuối của Ví dụ 09.11" |
| Bảng gộp có tên bước | s07-13 | đã làm | tốt; thiếu chữ "dừng" |
| Trạng thái đầy đủ của câu (b) | s07-13 | **chưa** | |
| "Kiểm tra" 21 thành 24 | s07-13 | đã làm | cần ghi "(a)" |
| Nối với cận khấu hao | s07-13 | chưa | để ở ghi chú diễn giả là đủ |
| Mục tiêu 4, 6 (Count-Min, phần tử phổ biến) | cả mạch | **chưa, không ghi lý do** | xem mục 4 |

**Đánh giá chung:** khoảng hai phần ba đề xuất đã được làm, và làm đúng chỗ. Ba thay đổi có tác dụng rõ nhất:
- bảng băm nhị phân ở s07-07;
- bảng nhóm theo phần tử ở s07-09;
- H19 cùng tên bước ở s07-11.

Phần còn thiếu nằm ở các dòng "Diễn giải", tức các câu nói bài tập cho thấy điều gì. Vì vậy sinh viên làm được phép tính nhưng chưa tự kể được ý.

---

## 4. Trình tự NT-DSFA-14

Mạch 7 là phần thực hành sau Tổng kết. Bước 10 của từng thuật toán đã nằm ở `s02-12`, `s03-17`, `s04-12`, `s05-07`, nên trình tự mười bước không áp nguyên vào mạch này. Các điểm đã đúng:
- thứ tự bài theo mạch 1 → 2 → 3 → 4;
- không nêu lại ứng dụng (ứng dụng chỉ ở `s01-10`, `s01-13`);
- không có đoạn mã;
- không dùng fragment (NT-DSFA-16 c). s07-13 dùng bảng tĩnh tách từng lượt gộp, đúng cách thay thế.

**Các chỗ lệch:**

1. **Cải tiến và thuật toán phụ vắng mặt, không có quyết định ghi lại.**
   - Không bài nào luyện GỘP-ƯỚC-LƯỢNG, COUNT-MIN hay PHẦN-TỬ-PHỔ-BIẾN; s07-00 ghi Mục tiêu 1, 2, 3, 5.
   - Đề xuất A (không tốn trang): thêm vào "Diễn giải" của s07-07 một vế "trung vị ba ước lượng là 16: trung vị không sửa được hàm hỏng có hệ thống". Vế này nối với cải tiến của mạch 3.
   - Đề xuất B (đổi bài, số trang không đổi): 09.12 trùng dạng với Bài tập 09.5 ở `s04-12` (cả hai đều là gộp dây chuyền nhiều mức). Nếu `exercises.md` có bài Count-Min (số hiệu 09.10, nằm giữa bài AMS 09.9 và bài DGIM 09.11, gợi ý điều đó), có thể thay cặp s07-12, s07-13 bằng bài đó để phủ Mục tiêu 4.
   - Dù chọn thế nào, cần ghi một dòng "**Quyết định:**" ở đầu mạch giải thích vì sao Mục tiêu 4 và 6 không có bài luyện trên lớp.
2. **Gọi tên hàm con không đồng đều.**
   - DGIM đã gọi tên bước (s07-11, s07-13).
   - Flajolet–Martin (s07-07) chưa gọi *đo đuôi*, *giữ đuôi dài nhất*.
   - AMS (s07-09) chưa gọi *tăng đếm*, *ước lượng*.
   - Sinh viên vì thế khó nối hai bài này về listing `s02-05`, `s03-07`.
3. **Bước đánh giá được gọi lại nhưng không nêu tên.**
   - s07-11 có khoảng nhưng không có chữ "cận 50%".
   - s07-09 có số nhưng không có cơ chế của Định lý 09.19 thành lời.
   - s07-07 nêu "băm lý tưởng" nhưng không nói mô hình đòi gì.
4. **Gọi ví dụ bằng số hiệu (VP-DSFA-6).**
   - s07-08 ghi "dòng … của Bài tập 09.7";
   - s07-12 ghi "trạng thái cuối của Ví dụ 09.11". Ví dụ 09.11 chỉ có ở ghi chú; trên deck nó là trang chạy tay `s04-05`.

---

## 5. Góp ý từng trang

Số đếm chữ dưới đây là ước lượng; người dựng deck đo lại bằng `deck_lint.py`. Công thức hiển thị và nhãn trong KaTeX không tính vào số đếm, nên tôi dùng chúng để thêm ý mà không vượt trần.

### `lec09-s07-00`
- **Lead mới:** "Tính đáp số đúng, rồi chạy tay ba cấu trúc và so với nó." (14 âm tiết). Câu này nói luôn sợi chỉ của cả mạch.
- Ghi chú diễn giả: bảng "bài ↔ mạch ↔ listing ↔ mục tiêu", kèm lý do Mục tiêu 4, 6 vắng mặt.

### `lec09-s07-02`
- **Thay dòng kiểm tra:** "Kiểm tra: $F_2$ đếm cặp có thứ tự $(i,i')$ cùng phần tử, kể $i=i'$: 9 cặp $i=i'$, thêm $6+3\cdot2$ cặp $i\ne i'$." Dòng này dài hơn khoảng 8 đơn vị; trang lên khoảng 31/40.
- Dòng này là "hạt giống" cho s07-09 (xem dưới). Nên giữ cách đếm theo cặp.

### `lec09-s07-04`
- Thay "(a) một phần tử nhận mọi lần lặp:" bằng "(a) dồn $r-d$ lần lặp vào một phần tử:". Khi đó $r-d+1$ hiện ra là 1 lần riêng cộng $r-d$ lần dồn vào.
- Thay "san khi hơn $\ge2$: giảm" bằng "san từ phần tử hơn ít nhất 2 lần: giảm". Trang lên khoảng 37/40.

### `lec09-s07-05`
- Chuyển số của câu (c) vào công thức hiển thị: $(100,11)$: $F_2^{\max}=8\,110$, $F_2^{\min}=910$; $(15,4)$: $147$, $57$. Việc này giải phóng khoảng 11 đơn vị.
- **Thêm:** "Diễn giải: $(100,11)$ là hai dòng một trăm phần tử ở mở đầu: hai cực của $F_2$." Câu này cho sinh viên thấy H2 ở `s01-09` không phải ví dụ tình cờ: đó là hai dòng đều nhất và lệch nhất có thể.
- Thêm "cả hai" vào dòng kiểm tra: "Kiểm tra: $d=1$: cả hai bằng $r^2$; $d=r$: cả hai bằng $r$." Trang ở khoảng 38/40.

### `lec09-s07-06`
- Sửa câu hỏi: "Tìm độ dài đuôi và ước lượng $2^R$ của số phần tử phân biệt khi". Thêm khoảng 5 đơn vị; trần 60 nên còn rộng.

### `lec09-s07-07`
- **Bảng chín cột theo thứ tự dòng** `3, 1, 4, 1, 5, 9, 2, 6, 5`, thay cho bảy cột sắp theo $x$. Hai cột lặp (1 và 5) có tiêu đề nét đứt, cho thấy cùng giá trị băm và cùng đuôi. Đây là Mệnh đề 09.10 hiện trên số. Ô bảng chỉ có chữ số nên không tốn số đếm. Cần kiểm bề ngang: khoảng 110 px mỗi cột.
- **Gọi tên bước:** "Lời giải: *đo đuôi* từng giá trị; *giữ đuôi dài nhất*: $R=0,4,4$; ước lượng 1, 16, 16."
- **Diễn giải:** "$d=7$. (a) $2x+1$ luôn lẻ, (c) $4x$ chia hết cho 4: khác băm lý tưởng. (b) cho 16, trong $(d/4,4d)$." Hàm (a) là ảnh gương của ví dụ $2x\bmod32$ ở ghi chú §2.2 (ở đó $R\ge1$, ở đây $R=0$). Trang ước khoảng 34/40.
- Ghi chú diễn giả:
  - "lý tưởng" nghĩa là khoảng nửa số giá trị có đuôi $\ge1$;
  - hệ số 3 lẻ nên hàm (b) là hoán vị của 32 giá trị;
  - trung vị của 1, 16, 16 (đề xuất A, mục 4).

### `lec09-s07-08`
- "dòng $3,1,4,1,3,4,2,1,2$ của Bài tập 09.7" → "dòng chín số của bài mômen, $3,1,4,1,3,4,2,1,2$".
- Mở rộng "Nhắc lại": "biến AMS chọn một vị trí đều, giữ bộ đếm $v$ của nó, báo $r(2v-1)$." Trần 60 nên còn rộng.

### `lec09-s07-09`, chỗ quan trọng nhất cho "Liên kết ví dụ–toán"
- **Lời giải:** "vị trí chọn đều, nên kỳ vọng là trung bình chín ước lượng, tức $\sum_i(2v_i-1)=21$, đúng $F_2$."
- **Cột cuối bảng nhóm:** đổi tiêu đề thành `Tổng = $f_u^2$`.
- **Diễn giải (mới):** "$2v_i-1$ đếm các cặp của bài mômen có vị trí đầu là $i$: một cặp $(i,i)$, hai cặp với mỗi lần lặp về sau." Ví dụ vị trí 2: $(2,2)$, $(2,4)$, $(4,2)$, $(2,8)$, $(8,2)$, tức $5=2\cdot3-1$.
  - Câu này cho sinh viên lý do *vì sao* $2v-1$ mà không cần công thức tổng các số lẻ.
  - Nó nối thẳng với dòng kiểm tra đã sửa ở s07-02.
  - Mỗi vị trí nhận các cặp mà nó đứng đầu; cộng lại được đủ mọi cặp, tức $F_2$.
- Gọi tên bước trong ghi chú diễn giả: *tăng đếm* tới cuối dòng, rồi *ước lượng*.
- Trang ước khoảng 38/40.

### `lec09-s07-10`
- Câu hỏi: "… trong (a) $k=5$, (b) $k=15$ vị trí cuối của cửa sổ hai mươi lăm bit; ước lượng chỉ dùng các cặp (cỡ, mốc phải) trên hình; so với giá trị đúng." Cần đo lại vì trần là 30.

### `lec09-s07-11`
- **Thay dòng "Nhắc lại" bằng công thức hiển thị** (không tốn số đếm): $\widehat y_k=\underbrace{T}_{\text{thùng mới hơn}}+\underbrace{\tD{\lvert b^*\rvert}/2}_{\text{nửa thùng biên}}$. Công thức này định nghĩa luôn $T$. Định nghĩa $b^*$ chuyển sang nhãn hình và ghi chú diễn giả.
- **Gắn nhãn số hạng "+1":** $y_5=2+\underbrace{1}_{\text{phần trong }b^*}$, tương tự cho $y_{15}$.
- **Đưa dòng kiểm tra vào công thức hiển thị:** $\tfrac12y\le\widehat y\le\tfrac32y$ (cận 50%): $1{,}5\le3\le4{,}5$; $4{,}5\le10\le13{,}5$.
- **Diễn giải:** "đúng khít khi thùng biên còn đúng nửa; thừa nhiều nhất khi còn 1 bit."
- **H19, đổi nhãn (vẫn ≤ 7):** "k = 5", "k = 15", "T = 2", "T = 8", "thùng biên", "1 trong 2" (ở thùng $(2,r-4)$, hàng a), "1 trong 4" (ở thùng $(4,r-14)$, hàng b). Bỏ nhãn "ngoài"; kiểu nét đứt của các bit ngoài đoạn được giải thích trong `alt`. Thêm ngoặc nét liền trên các thùng mới hơn ở mỗi hàng, gắn với nhãn $T$. Như vậy hai hàng cho thấy ngay hai trường hợp đúng khít và thừa 1.
- Trang ước khoảng 28/30.

### `lec09-s07-12`
- "trạng thái cuối của Ví dụ 09.11:" → "cửa sổ hai mươi lăm bit sau một bit 1 mới:".
- Sửa câu (a): "(a) ghi các thùng sau mỗi bit, nếu $(8,r-23)$ là thùng cỡ 8 duy nhất;". Hiện câu (a) thiếu động từ.
- Trang ước khoảng 52/60.

### `lec09-s07-13`
- Ô "Các cỡ" của lượt gộp cuối ở $r+2$: "8, 8, 4, 2, 1; dừng: hai thùng cỡ 8".
- **Câu (b):** "(b) ở $r+2$ có ba thùng cỡ 8: gộp hai thùng cũ nhất thành $(16,r-23)$:", rồi công thức hiển thị trạng thái cuối $(16,r-23),(8,r-9),(4,r-2),(2,r+1),(1,r+2),(1,r+3)$.
- Đưa trạng thái cuối của câu (a) lên công thức hiển thị để bớt số đếm.
- "Kiểm tra: (a) tổng cỡ 21 thành 24."
- Nối với cận khấu hao (ba bit, ba lượt gộp; câu (b) bốn lượt vì khấu hao tính trên cả lịch sử) để ở ghi chú diễn giả.
- Trang ước khoảng 40/40, phải đo lại. Nếu vượt, bỏ chữ "*thêm thùng*" lặp ở hàng $r+3$.

---

## 6. Ngân sách trang

- **Phần giảng:** 72/72. Không đề xuất nào chạm vào.
- **Mạch 7:** 14/14, đã đúng trần. Mọi đề xuất trên đều sửa trên trang có sẵn:
  - đưa chữ vào công thức hiển thị và nhãn hình;
  - đổi bảng (chín cột ở s07-07, tiêu đề cột ở s07-09);
  - đề xuất B là thay cặp s07-12, s07-13 bằng một cặp khác nên số trang không đổi.
- **Ba trang sát trần cần đo lại:** s07-05, s07-09, s07-13 (trần 40) và s07-11 (trần 30).

## 7. Thứ tự ưu tiên

1. s07-09 và s07-02: cách đếm theo cặp làm cầu nối giữa ví dụ và Định lý 09.19; câu "vị trí chọn đều".
2. s07-11 cùng H19: nhãn $T$, số hạng "+1", "1 trong 2" và "1 trong 4", cận 50% có tên.
3. s07-07: bảng chín cột, diễn giải hàm hỏng và khoảng $(d/4,4d)$, tên bước.
4. s07-00: lead mới; quyết định về Mục tiêu 4, 6 (đề xuất A hay B).
5. s07-05, s07-04: hai cực của $F_2$, "$r-d$ lần lặp".
6. s07-13, s07-12, s07-08: câu (b) đầy đủ, gọi ví dụ bằng tên.

---

## 8. Chấm điểm

Mục Kể lại như sinh viên đã làm được phần lớn; so với vòng trước, số chỗ "không rút ra được" giảm khoảng một nửa. Tuy vậy vẫn còn chỗ thiếu ở s07-00, s07-07, s07-09 và s07-11, và ý 3 chưa đầy đủ (số hạng "+1" của DGIM, $2v-1$, khoảng kiểm tra). Vì vậy ba tiêu chí có điều kiện vẫn dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |
