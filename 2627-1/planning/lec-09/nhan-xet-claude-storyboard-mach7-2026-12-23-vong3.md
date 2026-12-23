# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Bài tập trên lớp", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `a46d209` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach7-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét storyboard mạch 7 "Bài tập trên lớp", Bài 09 (bản sửa vòng 2)

Bản này có 14 trang, từ `lec09-s07-00` tới `lec09-s07-13`; dưới đây viết tắt là s07-xx. Mã trang giữ như vòng trước. Tôi đã tính lại tay mọi số trên mặt trang và dựng lại cửa sổ hai mươi lăm bit để kiểm H12, H19 và trạng thái đầu của 09.12.

---

## 1. Kể lại như sinh viên

*(Tôi đóng vai sinh viên học lần đầu. Tôi chỉ đọc "Mặt trang", H12 và H19.)*

### 1.1. Ý đồ của phần này

Đây là giờ luyện sáu bài, theo đúng thứ tự các mạch đã học: mômen của một dòng, cận của $F_2$, độ dài đuôi (Flajolet–Martin), biến AMS, rồi truy vấn và cập nhật DGIM. Lead ở s07-00 cho tôi sợi chỉ của cả mạch: "tính đáp số đúng, rồi chạy tay ba cấu trúc và so với đáp số đó". Vì vậy tôi biết mỗi bài cấu trúc sẽ kết thúc bằng một phép so (7 so với 1, 16, 16; 21 so với $F_2$; 3 và 9 so với 3 và 10). Mạch đi từ đáp số chính xác (09.7, 09.15) tới ước lượng của ba cấu trúc.

**Không rút ra được từ trang chiếu:**
- (s07-00) "ba cấu trúc" là ba cấu trúc nào, và bài nào luyện mạch nào. Tôi chỉ biết khi đọc tới tiêu đề từng trang.
- (s07-03 … s07-05, s07-12, s07-13) bài cận $F_2$ và bài cập nhật DGIM so với "đáp số đúng" nào. Hai bài này không có phép so như lead hứa. Ở s07-13, dòng "tổng cỡ 21 thành 24" thực ra chính là phép so (tổng cỡ thùng bằng số bit 1 đã thấy), nhưng trang không nói vậy.

### 1.2. Từng phương pháp, thuật toán

**a) Mômen của một dòng (s07-01, s07-02)**
- *Ý tưởng:* đếm số lần mỗi phần tử xuất hiện, rồi cộng lũy thừa bậc $p$ của các số đếm đó.
- *Các bước:*
  - lập bảng tần suất: phần tử 1 ba lần, các phần tử 2, 3, 4 mỗi phần tử hai lần;
  - bình phương rồi cộng được 21; lập phương rồi cộng được 51;
  - phần tử 1 góp 9/21 rồi 27/51, nên bậc càng cao càng nhấn phần tử lặp.
- *Dòng kiểm tra:* tôi hiểu $F_2$ đếm các cặp vị trí có thứ tự mang cùng phần tử, và 9 là số cặp $i=i'$.
- **Không rút ra được (s07-02):**
  - Số 9 trùng hai nghĩa. Ở dòng kiểm tra, 9 là số cặp trên đường chéo, tức $r=9$. Ngay dòng dưới, 9 lại là phần góp $3^2$ của phần tử 1. Tôi dễ đọc nhầm hai số 9 là một.
  - Trong "$6+3\cdot2$", trang không nói 6 là của phần tử 1 ($3\cdot2$ cặp) còn $3\cdot2$ là của ba phần tử còn lại (mỗi phần tử $2\cdot1$ cặp). Hai hạng tử viết theo hai kiểu khác nhau.
  - Vì sao phải đếm theo cặp. Trang không báo rằng cách đếm này sẽ dùng lại ở bài AMS.

**b) $F_2$ lớn nhất và nhỏ nhất (s07-03 … s07-05)**
- *Ý tưởng:* chuyển một lần xuất hiện từ phần tử này sang phần tử khác, rồi xem $F_2$ tăng hay giảm.
- *Các bước:*
  - chuyển sang phần tử đông hơn hay bằng thì $F_2$ tăng;
  - chuyển từ phần tử đông hơn ít nhất 2 lần thì $F_2$ giảm;
  - dồn hết $r-d$ lần lặp vào một phần tử thì được giá trị lớn nhất. Đó là lý do có $r-d+1$: một lần riêng cộng $r-d$ lần dồn vào. Chỗ này đã rõ;
  - san tới khi các tần suất lệch nhau không quá 1 thì được giá trị nhỏ nhất: $Q'$ phần tử có $Q+1$ lần, các phần tử còn lại có $Q$ lần;
  - thay số được 8 110, 910 và 147, 57. Hai trường hợp biên $d=1$, $d=r$ khớp;
  - hai dòng một trăm phần tử ở mạch 1 chính là hai cực.
- *Khác bài a:* đi từ một dòng cụ thể sang cận cho mọi dòng có cùng $r$ và $d$.
- **Không rút ra được:**
  - (s07-04) vì sao dừng ở dạng "một phần tử đông, các phần tử khác một lần" là đạt cực đại. Trang không nói: dạng nào khác cũng còn ít nhất hai phần tử lặp, nên còn một bước tăng. Trang cũng không nói vì sao không được chuyển lần xuất hiện cuối cùng của một phần tử (phải giữ đủ $d$ phần tử).
  - (s07-05) hai cực trông ra sao. "Hai dòng một trăm phần tử là hai cực" buộc tôi nhớ lại H2 của mạch 1, nhưng hình đó không có trên trang này.
  - (s07-05) dãy tần suất cụ thể của bốn đáp số, ví dụ $(12,1,1,1)$ và $(4,4,4,3)$.

**c) Độ dài đuôi và $2^R$ (s07-06, s07-07)**
- *Ý tưởng:* băm mỗi giá trị ra 5 bit, đo số bit 0 ở cuối, giữ đuôi dài nhất $R$, báo $2^R$ làm ước lượng số phần tử phân biệt.
- *Các bước:*
  - *đo đuôi* từng ô: bảng chín cột theo thứ tự dòng, bit 0 cuối nền nhạt;
  - *giữ đuôi dài nhất*: ô đạt $R$ được tô;
  - hai cột lặp (số 1 và số 5) cho lại đúng giá trị băm của lần đầu, nên $R$ không đổi;
  - được $R=0,4,4$ và ước lượng 1, 16, 16, so với $d=7$ và khoảng $(1{,}75;\,28)$.
- *Khác bài a:* không giữ bảng tần suất, chỉ giữ một số $R$.
- **Không rút ra được (s07-07):**
  - kết luận của phép so: trang không viết hàm nào cho ước lượng trong khoảng, hàm nào ra ngoài;
  - vì sao hàm (c) "khác băm lý tưởng" dù ước lượng 16 vẫn nằm trong khoảng. Trang không nói (c) cho mọi đuôi ≥ 2, nên $2^R\ge4$ kể cả khi dòng chỉ có một phần tử, và (c) trúng khoảng ở đây chỉ nhờ may;
  - băm lý tưởng đòi gì (khoảng nửa số giá trị có đuôi ≥ 1). Có chữ "luôn lẻ" tôi đoán được đuôi luôn 0, nhưng hậu quả "ước lượng không phụ thuộc $d$" không có trên trang.

**d) Biến AMS (s07-08, s07-09)**
- *Ý tưởng:* chọn đều một vị trí, đếm phần tử ở vị trí đó còn xuất hiện bao nhiêu lần từ đó về sau (kể cả chính nó), rồi báo $r(2v-1)$.
- *Các bước:*
  - bảng $v_i$, rồi $2v_i-1$, rồi chín ước lượng;
  - vị trí được chọn đều, nên kỳ vọng là trung bình chín ước lượng, bằng $\sum(2v_i-1)=21=F_2$;
  - $2v_i-1$ là một cặp $(i,i)$ cộng hai cặp cho mỗi lần lặp về sau;
  - bảng nhóm theo phần tử cho $5+3+1=9=3^2$ và $3+1=4=2^2$.
- *Vì sao giải được vấn đề:* mỗi vị trí nhận đúng các cặp mà nó đứng đầu, cộng lại được mọi cặp, tức $F_2$. Tôi kể được ý này **chỉ khi** đã hiểu dòng kiểm tra ở s07-02 (xem a).
- *Khác bài a:* mỗi biến giữ một bộ đếm thay cho cả bảng tần suất.
- **Không rút ra được (s07-09):**
  - một ví dụ cụ thể cho công thức đếm cặp. Ví dụ vị trí 2 có $5=1+2\cdot2$, gồm các cặp $(2,2)$, $(2,4)$, $(4,2)$, $(2,8)$, $(8,2)$;
  - phép "9 triệt tiêu" không hiện bằng số: trang không có $189/9=21$;
  - tên bước *tăng đếm*, *ước lượng*. Hai bài FM và DGIM có tên bước, bài này thì không.

**e) Truy vấn DGIM (s07-10, s07-11)**
- *Ý tưởng:* cộng đủ cỡ các thùng mới hơn thùng biên, rồi cộng thêm nửa cỡ thùng biên, vì chỉ thùng biên bị cắt.
- *Các bước:*
  - *tìm thùng biên*: $(2,r-4)$ khi $k=5$, $(4,r-14)$ khi $k=15$;
  - *cộng thùng*: $T=2$ và $T=8$ (ngoặc trên H19);
  - được ước lượng 3 và 10. Giá trị đúng là $T$ cộng phần thật của thùng biên: "1 trong 2" và "1 trong 4" trên H19, tức 3 và 9;
  - cả hai ước lượng nằm trong cận 50%.
- *Đúng khít hay thừa:* tôi tự suy được từ nhãn hình. Thùng biên còn đúng nửa thì ước lượng khít; còn 1 trong 4 thì thừa 1.
- *Khác các bài trước:* bài toán cửa sổ, kết quả tất định, không ngẫu nhiên.
- **Không rút ra được (s07-10):** cách trả lời câu hỏi khi chưa lật sang trang lời giải. Trang đề không có "Nhắc lại", trong khi bốn trang đề khác có.

**f) Cập nhật DGIM (s07-12, s07-13)**
- *Ý tưởng:* mỗi bit 1 mới là một thùng cỡ 1. Khi có ba thùng cùng cỡ thì gộp hai thùng cũ nhất, giữ mốc phải của thùng mới hơn, rồi lặp lại ở cỡ kế tiếp.
- *Các bước:*
  - $r+1$: thêm thùng, có hai thùng cỡ 1, không gộp;
  - $r+2$: ba lượt gộp dây chuyền, dừng với hai thùng cỡ 8;
  - $r+3$: thêm thùng;
  - câu (b) gộp thêm hai thùng cỡ 8 thành $(16,r-23)$.
- **Không rút ra được (s07-13):**
  - vì sao sau lượt gộp đầu phải gộp tiếp. Ô "Các cỡ" của hai lượt giữa ghi "—", nên tôi không thấy ba thùng cỡ 2, rồi ba thùng cỡ 4;
  - danh sách (cỡ, mốc) sau bit $r+1$ và sau bit $r+2$, trong khi đề hỏi "sau mỗi bit";
  - bảng là của (a) hay (b). Ô "dừng" chỉ đúng cho (a);
  - trạng thái đầu ở s07-12 lấy từ đâu. Trang chỉ ghi "các thùng sau một bit 1 mới", không nối với cửa sổ hai mươi lăm bit ở s07-10.

### 1.3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Rút ra được? |
|---|---|---|
| $F_p=\sum_uf_u^p$ (s07-01) | đếm số lần mỗi phần tử, nâng lên bậc $p$, cộng theo mọi phần tử | được |
| $F_2=3^2+3\cdot2^2$, $F_3=3^3+3\cdot2^3$ (s07-02) | 3 là tần suất của phần tử 1; hệ số 3 là ba phần tử có tần suất 2 | được |
| $9_{i=i'}+(6+3\cdot2)_{i\ne i'}=21$ (s07-02) | số cặp trên đường chéo cộng số cặp lệch chéo cùng phần tử | **một phần:** 9 trùng nghĩa, hai hạng tử $i\ne i'$ không gán phần tử |
| $\Delta F_2=2(f_{u'}-f_u)+2$ (s07-04) | sau trừ trước của hai phần tử bị đổi; dấu quyết định dồn hay san | được |
| $F_2^{\max}=(r-d+1)^2+(d-1)$ (s07-04) | phần tử đông nhận $r-d$ lần lặp; $d-1$ phần tử còn lại mỗi phần tử góp 1 | được (thiếu lý do vì sao dừng là cực đại) |
| $F_2^{\min}=Q'(Q+1)^2+(d-Q')Q^2$ (s07-05) | $Q$ là thương, $Q'$ là số dư; $Q'$ phần tử nhiều hơn một lần | được |
| (c), kiểm tra $d=1$, $d=r$ (s07-05) | thay số; hai biên khớp | được |
| $R$, $2^R$, $(d/4,4d)$ (s07-07) | đuôi dài nhất, ước lượng, khoảng bảo đảm | **một phần:** không có kết luận trong hay ngoài khoảng; vì sao (c) hỏng dù trúng |
| $9(2v_i-1)$, trung bình $=21$ (s07-09) | độ dài dòng nhân số lẻ của bộ đếm; vị trí chọn đều nên trung bình là kỳ vọng | được |
| $2v_i-1=1+2(v_i-1)$ (s07-09) | cặp $(i,i)$ cộng hai cặp cho mỗi lần lặp về sau | **một phần:** phụ thuộc s07-02, không có ví dụ số |
| $\widehat y_k=T+\tD{\lvert b^*\rvert}/2$ (s07-11) | cộng đủ thùng mới hơn, đoán nửa thùng biên | được |
| $y=T+(3)$ (s07-11) | phần thật của thùng biên, đọc trên H19 | được |
| $\tfrac12y\le\widehat y\le\tfrac32y$ (s07-11) | cận 50% của DGIM, thay số | được |
| bảng gộp, hai trạng thái cuối (s07-13) | thêm thùng rồi gộp dây chuyền | **một phần:** trạng thái giữa các lượt gộp bị ẩn |

**Các chỗ cần sửa trước hết:**
1. s07-07: kết luận phép so và lý do (c) hỏng.
2. s07-02: số 9 và cách viết hai hạng tử.
3. s07-13: trạng thái giữa các lượt gộp.
4. s07-05: thiếu hình hai cực.
5. s07-09: thiếu ví dụ số cho công thức cặp.
6. s07-10: thiếu nhắc lại cách truy vấn.

---

## 2. Kiểm số liệu

Tôi tính lại tay toàn bộ. **Mọi số đều đúng.**

- **09.7:** $f=(3,2,2,2)$, $F_2=21$, $F_3=51$.
- **09.15:**
  - $(100,11)$: $90^2+10=8\,110$; $Q=9$, $Q'=1$, $100+810=910$;
  - $(15,4)$: $144+3=147$; $Q=Q'=3$, $48+9=57$.
- **09.8:** 27 giá trị băm đều đúng (ví dụ $3\cdot9+7=34\equiv2$, ra `00010`); $d=7$; $(d/4,4d)=(1{,}75;\,28)$.
- **09.9:** $v=(2,3,2,2,1,1,2,1,1)$; tổng chín ước lượng là 189, $189/9=21$.
- **09.11:** dựng lại thùng từ chuỗi `1011011000101110110010110`:
  - thùng $(4,r-14)$ gồm các bit $r-21$, $r-19$, $r-18$, $r-14$;
  - thùng $(2,r-4)$ gồm $r-7$ và $r-4$;
  - $y_5=3$, $y_{15}=9$, khớp H19.
- **09.12:**
  - trạng thái đầu là kết quả của Ví dụ 09.11 viết lại với $r'=r+1$;
  - các lượt gộp ở $r+2$ đúng; trạng thái giữa các lượt là 8, 4, 4, 2, 2, 2, 1, rồi 8, 4, 4, 4, 2, 1;
  - kết quả (a) và (b) đúng.

---

## 3. Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Lead nói sợi chỉ của mạch | s07-00 | **đã làm** | tốt; nên nói "so" ở 09.12 là gì (mục 5) |
| Quyết định về Mục tiêu 4, 6; đề xuất B | đầu mạch | **đã làm** | ghi rõ: luyện ở 09.4, 09.6; đổi 09.12 chờ tác giả |
| Viết lại dòng kiểm tra theo cặp | s07-02 | **một phần** | có "cặp có thứ tự", có nhãn $i=i'$, $i\ne i'$; còn bẫy số 9 và hạng tử $6+3\cdot2$ |
| "dồn $r-d$ lần lặp" | s07-04 | **đã làm** | $r-d+1$ giờ đọc được |
| "san từ phần tử hơn ít nhất 2 lần" | s07-04 | **một phần** | "san khi hơn ít nhất 2" vẫn không rõ ai hơn ai |
| Số của (c) vào công thức hiển thị | s07-05 | **đã làm** | tốt |
| Diễn giải hai cực | s07-05 | **đã làm** | đúng ý; nên kèm hình (mục 5) |
| "cả hai" ở dòng kiểm tra | s07-05 | chưa | nhỏ |
| Đề 09.8 hỏi ước lượng số phần tử phân biệt | s07-06 | **đã làm** | tốt |
| Bảng chín cột, cột lặp nét đứt | s07-07 | **đã làm** | thay đổi tốt nhất của vòng này: Mệnh đề 09.10 hiện trên số |
| Tên bước *đo đuôi*, *giữ đuôi dài nhất* | s07-07 | **đã làm** | tốt |
| Lý do hai hàm hỏng; $(d/4,4d)$ | s07-07 | **một phần** | có "lẻ", "chia hết cho 4" và khoảng; thiếu kết luận trong hay ngoài khoảng và hậu quả với (c) |
| Trung vị ba ước lượng (đề xuất A) | s07-07 | chưa | không tốn chữ (mục 5) |
| Gọi dòng bằng tên; mở rộng "Nhắc lại" | s07-08 | **đã làm** | tốt |
| "vị trí chọn đều"; cột "Tổng $=f_u^2$" | s07-09 | **đã làm** | tốt |
| Diễn giải $2v_i-1$ bằng cặp | s07-09 | **đã làm** | thành công thức có nhãn; thiếu ví dụ số |
| Câu hỏi "chỉ dùng các cặp trên hình" | s07-10 | chưa | thay bằng: đưa công thức truy vấn lên trang đề (mục 5) |
| Công thức có nhãn thay "Nhắc lại"; nhãn "(3)"; tên cận 50% | s07-11 | **đã làm** | tốt |
| H19: "1 trong 2", "1 trong 4", ngoặc $T$ | s07-11 | **đã làm** | hình giờ chở được đúng khít hay thừa 1 |
| Diễn giải đúng khít hay thừa | s07-11 | thay bằng nhãn hình | đủ; thêm một dòng sai số hiển thị sẽ khóa ý (mục 5) |
| Gọi trạng thái đầu bằng tên | s07-12 | **một phần** | đã bỏ "Ví dụ 09.11" nhưng chưa nối với cửa sổ hai mươi lăm bit |
| Động từ cho câu (a) | s07-12 | chưa | nhỏ |
| "dừng"; trạng thái (b); "(a)" ở dòng kiểm tra | s07-13 | **đã làm** | tốt; bảng còn ẩn trạng thái giữa |

**Đánh giá chung:** gần như mọi đề xuất ưu tiên cao đã được làm. Các thay đổi trúng nhất là bảng chín cột ở s07-07, công thức truy vấn có nhãn cùng H19 ở s07-11, và chuỗi "cặp" nối s07-02 với s07-09. Phần còn thiếu hẹp hơn vòng trước. Ba chỗ chính:
- **kết luận của phép so ở s07-07:** sợi chỉ "so" là chỗ lead hứa, nên đây là thiếu sót nặng nhất;
- **bẫy số 9 ở s07-02:** chuỗi cặp chỉ chắc khi khâu đầu chắc;
- **trạng thái giữa các lượt gộp ở s07-13.**

---

## 4. Trình tự NT-DSFA-14

Mạch 7 là phần thực hành sau Tổng kết. Mười bước đã đi ở các mạch 2–5, nên ở đây chỉ kiểm phần tương ứng.

**Các điểm đã đúng:**
- thứ tự bài theo mạch 1 → 2 → 3 → 4;
- ứng dụng không nêu lại (chỉ ở mạch 1);
- không có đoạn mã;
- không dùng fragment, đúng NT-DSFA-16 c. Trang lời giải đứng riêng thay cho lượt bấm; s07-13 tách từng lượt gộp thành hàng bảng;
- bước đánh giá được gọi lại có tên: khoảng $(d/4,4d)$ ở s07-07, $\mathbb E[X]=F_2$ ở s07-09, cận 50% ở s07-11.

**Các chỗ lệch:**
1. **Gọi lại hàm con không đồng đều.**
   - FM (s07-07) có *đo đuôi*, *giữ đuôi dài nhất*.
   - DGIM có *tìm thùng biên*, *cộng thùng* (s07-11) và *thêm thùng*, *gộp dây chuyền* (s07-13).
   - AMS (s07-09) không gọi *tăng đếm*, *ước lượng*.
   - s07-13 bỏ qua XÓA-THÙNG-HẾT-HẠN, thủ tục đứng đầu CẬP-NHẬT-DGIM. Đề đã nói "không thùng hết hạn", nhưng nên có một ô "*xóa thùng hết hạn*: không" để thứ tự gọi khớp listing `s04-04`.
2. **Cải tiến và thuật toán phụ.** GỘP-ƯỚC-LƯỢNG, COUNT-MIN và PHẦN-TỬ-PHỔ-BIẾN không có bài luyện. Quyết định đã ghi lý do nên chỗ lệch này chấp nhận được. Vẫn có một chỗ nối không tốn chữ với GỘP-ƯỚC-LƯỢNG ở s07-07: trung vị của 1, 16, 16 là 16, nằm trong khoảng, tức một hàm hỏng bị hai hàm kia lấn phiếu.
3. **Đánh giá của DGIM cập nhật vắng mặt.** Câu (b) là ví dụ sẵn có của chi phí xấu nhất một bit: bốn lượt gộp trong một bước. Định lý khấu hao (một lượt gộp mỗi bit 1) chỉ ở ghi chú diễn giả. Nên nêu một dòng trên mặt trang (mục 5, s07-13).
4. **Sợi chỉ "so với đáp số đúng" đứt ở 09.15 và 09.12.**
   - Với 09.12, dòng kiểm tra "tổng cỡ 21 thành 24" chính là phép so (tổng cỡ thùng bằng số bit 1 đã thấy), chỉ cần gọi đúng tên.
   - 09.15 là bài tính chất của bài toán, không phải bài cấu trúc; lead nên tách hai nhóm này (mục 5, s07-00).

---

## 5. Góp ý từng trang

Số đếm là ước lượng theo quy tắc ở `storyboard-chung.md` §2; người dựng deck đo lại bằng `deck_lint.py`.

### `lec09-s07-00`
- Lead (đề xuất, 16 âm tiết): "Tính đáp số đúng, rồi chạy tay Flajolet–Martin, AMS, DGIM và so." Lead mới nêu được ba cấu trúc.
- Nếu muốn giữ lead hiện tại, ghi chú diễn giả cần bảng "bài, mạch, cấu trúc, phép so". Bảng đó nói rõ 09.15 là bài tính chất của $F_2$, còn phép so của 09.12 là tổng cỡ thùng.

### `lec09-s07-02` — đề xuất hình mới H21
- **H21 `cap-cung-phan-tu-slide.svg`: lưới cặp vị trí $9\times9$.**
  - Tiêu đề hàng và cột là dòng 3, 1, 4, 1, 3, 4, 2, 1, 2 (số vị trí 1–9 nhỏ phía trên).
  - Ô $(i,i')$ tô xám khi $x_i=x_{i'}$: 21 ô tô.
  - 9 ô chéo viền đậm. 9 ô của phần tử 1 (giao các hàng, cột 2, 4, 8) nền đậm hơn, tạo thành một khối $3\times3$ rải rác.
  - Nhãn (5): "9 ô chéo", "12 ô lệch chéo", "phần tử 1: 9 ô", "mỗi phần tử khác: 4", "tổng 21".
  - Khẳng định: "$F_2$ là số ô tô."
- Với hình, dòng "Kiểm tra:" bỏ được. Công thức hiển thị giữ lại và viết đều hai hạng tử: $\underbrace{9}_{\text{chéo},\ =r}+\underbrace{3\cdot2}_{\text{phần tử 1}}+\underbrace{3\cdot(2\cdot1)}_{\text{phần tử 2, 3, 4}}=21$. Nhãn "$=r$" gỡ bẫy số 9.
- Trang thành trang có hình (trần 30). Chữ còn khoảng 22 (bảng 3, "Lời giải:" 2, dòng "Phần tử 1 góp…" 17).
- Ghi chú diễn giả báo trước: lưới này dùng lại ở bài AMS.

### `lec09-s07-04`
- "san khi hơn ít nhất 2: giảm" → "san từ phần tử đông hơn ít nhất 2: giảm".
- Thêm lý do dừng: viết luôn vào nhãn công thức để không tốn số đếm, $\underbrace{(r-d+1)^2}_{\text{không còn bước tăng}}$. Nếu giữ `.formula-legend`, đổi (1) thành "phần tử đông; mọi dạng khác còn bước tăng" và đo lại, vì trang đang khoảng 40/40.
- Ghi chú diễn giả: mô tả hình học của $\Delta F_2$. Vuông cạnh $f_{u'}$ lớn thêm một dải chữ L diện tích $2f_{u'}+1$, vuông cạnh $f_u$ mất dải $2f_u-1$; cùng hình vuông của H2.

### `lec09-s07-05` — dùng lại H2
- **Đặt H2 (`hai-dong-tram-slide.svg`) lên trang.**
  - Vuông $10\times10$ và mười vuông $9\times9$ chính là $\underbrace{Q'(Q+1)^2}_{(1)}+\underbrace{(d-Q')Q^2}_{(2)}$ với $Q=9$, $Q'=1$.
  - Vuông $90\times90$ và mười ô $1\times1$ chính là $F_2^{\max}$ của s07-04.
  - Sinh viên thấy hai công thức thành diện tích. Không phải vẽ hình mới.
- Đưa dãy tần suất vào công thức hiển thị (c), không tốn số đếm: $(100,11)$: $(90,1,\ldots,1)\mapsto8\,110$, $(10,9,\ldots,9)\mapsto910$; $(15,4)$: $(12,1,1,1)\mapsto147$, $(4,4,4,3)\mapsto57$.
- Dòng "Diễn giải:" rút thành "**Diễn giải:** hình là hai cực khi $(r,d)=(100,11)$." để vừa trần 30 (ước 28–30, phải đo). Nếu vượt, bỏ hẳn dòng này, vì nhãn "đều nhất", "lệch nhất" của H2 đã nói ý đó.

### `lec09-s07-07`
- **Đưa kết luận vào công thức hiển thị**, không tốn số đếm: $2^R=\underbrace{1}_{\text{ngoài}},\ \underbrace{16,\ 16}_{\text{trong}}\ \text{khoảng}\ (1{,}75;\,28);\quad\text{trung vị }16$.
- **Diễn giải (đề xuất):** "(a) $2x+1$ luôn lẻ: đuôi luôn 0; (c) $4x$: đuôi luôn $\ge2$, nên (c) trúng chỉ nhờ may. Băm lý tưởng: nửa số giá trị có đuôi $\ge1$."
  - Câu này dài hơn dòng cũ khoảng 8 đơn vị; trang lên khoảng 39/40.
  - Đưa "$d=7$" lên công thức hiển thị để bù.
- Ghi chú diễn giả: hàm (a) là ảnh gương của ví dụ $2x\bmod32$ trong ghi chú §2.2. Ví dụ đó cho $R\ge1$ kể cả khi dòng có một phần tử; ở đây (c) cho $R\ge2$.

### `lec09-s07-09`
- Thay câu "trung bình chín ước lượng" bằng phép tính hiển thị: $\tfrac19(27+45+27+27+9+9+27+9+9)=\tfrac{189}{9}=21=F_2$. Câu chữ ngắn lại.
- Thêm ví dụ số dưới công thức đếm cặp: $\text{vị trí 2: }5=\underbrace{1}_{(2,2)}+\underbrace{2\cdot2}_{(2,4),(4,2),(2,8),(8,2)}$.
- Gọi tên lưới H21: nhãn của công thức đổi thành "ô chéo" và "hàng, cột sau $i$". Khi đó $2v_i-1$ là một "góc vuông" của lưới ở s07-02, và tổng các góc vuông là 21 ô.
- Tên bước *tăng đếm*, *ước lượng* trong dòng "Lời giải:", như FM và DGIM.
- **Rủi ro chiều dọc:** hai bảng (5 hàng và 5 hàng), hai công thức và hai dòng chữ có thể vượt 720 px. Đo khi dựng. Nếu tràn, gộp bảng nhóm vào bảng đầu bằng viền nhóm cột theo phần tử (kiểu nét, không thêm màu ngoài `\tB`).

### `lec09-s07-10`
- Thêm công thức hiển thị (không tốn số đếm): $\widehat y_k=T+\tD{\lvert b^*\rvert}/2$. Sinh viên có công cụ để làm bài trước khi lật trang, như bốn trang đề khác có "Nhắc lại". Trang đang khoảng 30/30, nên không thêm chữ.

### `lec09-s07-11`
- Thêm dòng sai số vào công thức hiển thị: $\widehat y-y=\tD{\lvert b^*\rvert}/2-(3):\quad1-1=0,\qquad2-1=1$. Dòng này khóa ý "đúng khít khi thùng biên còn đúng nửa".
- Trang đang khoảng 30/30. Có thể chuyển "$b^*=\ldots$, $T=\ldots$" của dòng "Lời giải:" vào công thức `aligned` để có chỗ thở. H19 đã có nhãn $T$.

### `lec09-s07-12`
- "các thùng sau một bit 1 mới:" → "cửa sổ hai mươi lăm bit, sau bit 1 mới:". Câu này nối với H12 và trang chạy tay `s04-05`.
- "(a) các thùng sau mỗi bit, …" → "(a) ghi các thùng sau mỗi bit, …".

### `lec09-s07-13`
- **Điền các ô "—" của cột "Các cỡ"** (chỉ là số, không tính số đếm): sau lượt 1 "8, 4, 4, 2, 2, 2, 1"; sau lượt 2 "8, 4, 4, 4, 2, 1"; sau lượt 3 "8, 8, 4, 2, 1; dừng". Sinh viên thấy ba thùng cỡ 2 rồi ba thùng cỡ 4, tức thấy chính lý do của dây chuyền.
- Đầu bảng thêm "(a)", hay đổi "dừng" thành "dừng ở (a)".
- Thêm hai trạng thái giữa vào công thức hiển thị (không tốn số đếm):
  - sau $r+1$: $(8,r-23),(4,r-15),(4,r-9),(2,r-5),(2,r-2),(1,r),(1,r+1)$;
  - sau $r+2$: $(8,r-23),(8,r-9),(4,r-2),(2,r+1),(1,r+2)$.
  Khi đó câu hỏi "sau mỗi bit" có đáp số đủ.
- Dòng kiểm tra gọi tên phép so: "Kiểm tra: tổng cỡ bằng số bit 1 đã thấy: (a) 21 thành 24." Thêm khoảng 6 đơn vị; để bù, bỏ "*thêm thùng*" lặp ở hàng $r+3$. Dòng này nối 09.12 vào sợi chỉ của lead.
- Một dòng đánh giá trên mặt trang nếu còn chỗ: "(b): một bit gây bốn lượt gộp; khấu hao vẫn một lượt mỗi bit." Nếu không đủ chỗ, để ở ghi chú diễn giả như hiện nay.

---

## 6. Ngân sách trang

- **Phần giảng:** 72/72. Không đề xuất nào chạm vào.
- **Mạch 7:** 14/14. Không thêm trang. Mọi đề xuất sửa trên trang có sẵn.
- **Hình:**
  - một hình mới, H21 ở s07-02;
  - một hình dùng lại, H2 ở s07-05.

  Cần cập nhật mục 5 của `storyboard-chung.md`:
  - thêm hàng H21;
  - thêm `s07-05` vào cột trang của H2;
  - danh sách trang có hình lên 24;
  - recitation có bốn hình.
- **Trần của hai trang đổi:** s07-02 và s07-05 thành trang có hình, trần 30, cả hai ước dưới 30.
- **Sát trần, phải đo lại:** s07-04, s07-07, s07-09, s07-13 (trần 40) và s07-10, s07-11 (trần 30).

## 7. Thứ tự ưu tiên

1. **s07-07:** kết luận trong hay ngoài khoảng, lý do (c) hỏng, trung vị 16.
2. **s07-02 cùng H21, rồi s07-09:** gỡ bẫy số 9, thêm lưới cặp, ví dụ vị trí 2, phép tính $189/9$.
3. **s07-13:** điền trạng thái giữa, thêm hai danh sách thùng, gọi tên phép so.
4. **s07-05:** dùng lại H2, đưa dãy tần suất vào công thức hiển thị.
5. **s07-10, s07-11:** công thức truy vấn trên trang đề, dòng sai số.
6. **s07-00, s07-04, s07-12:** lead nêu tên ba cấu trúc, lý do dừng, gọi trạng thái đầu bằng tên.

---

## 8. Chấm điểm

Mục Kể lại như sinh viên làm được phần lớn chỉ từ mặt trang và hình: mọi thuật toán kể lại được theo bước, và số chỗ "không rút ra được" giảm rõ so với vòng trước. Vẫn còn chỗ hở ở s07-07 (kết luận phép so), s07-02 (bẫy số 9), s07-13 (trạng thái giữa) và s07-10. Ý 3 cũng chưa đủ ở ba công thức. Vì vậy ba tiêu chí có điều kiện còn dưới 9. Trực quan hóa thấp nhất vì hai chỗ có hình sẵn trong tay (H2 cho hai cực, lưới cặp cho $F_2$ và AMS) chưa được dùng.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8 |
