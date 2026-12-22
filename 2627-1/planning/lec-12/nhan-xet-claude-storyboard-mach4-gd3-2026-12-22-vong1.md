# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `008bc55` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,0; Trực quan hóa 5,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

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
# Rà soát storyboard mạch 4, Bài 12: chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp

**Nhận định chung.** Thứ tự các trang gần đúng trình tự NT-DSFA-14. Listing TRỘN gọn, và nhãn bước trùng với ghi chú. Ví dụ VD 12.20 được dùng xuyên suốt `s04-01`, `s04-03` và `s04-05`. Còn ba chỗ yếu:

- **Ý đồ.** Sinh viên vào mạch 4 không được nhắc lại bài toán 2 và vai trò của nó trong hệ thật. Lý do cần cả hợp và hiệu không có trên trang nào.
- **Trực quan.** Phần chạy tay chỉ là một bảng chỉ số $i$, $j$. Hình hai con trỏ chỉ có một ảnh tĩnh ở `s04-05`.
- **Đánh giá.** Trang có nêu bất biến nhưng không nói cách giữ bất biến. Trang cũng thiếu bộ nhớ, trường hợp tốt nhất và xấu nhất, và giới hạn dẫn sang mạch 5.

---

## 1. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" và hình dự kiến của `s04-00` … `s04-06`.)*

### 1.1 Ý đồ của phần này

> Một truy vấn có hai điều kiện, "khoa Comp. Sci." và "lương từ 90 000". Mỗi điều kiện cho một tập định danh, $\{1,7,11\}$ và $\{2,4,11\}$. Cần lấy phần chung của hai tập để chỉ phải đọc bản ghi khớp cả hai ("giao trước, đọc sau", "3 khối so với 1"). Mạch đi theo thứ tự: năm tính chất, rồi phép trộn hai con trỏ cho giao, hợp và hiệu, chạy tay, cài đặt, bất biến và chi phí, cuối cùng là bài tập về phủ định.

Các chỗ sinh viên không kể lại được:

- **Hai tập định danh từ đâu ra** (mỗi điều kiện tra một chỉ mục, B+-Tree hay băm của mạch 2–3): không rút ra được từ trang chiếu (`s04-00`, `s04-01`). Dòng "chỉ mục trả tập con trỏ" chỉ có ở bảng mạch, không có trên mặt trang.
- **"3 khối so với 1" so sánh cái gì.** Ba khối đó là khối nào? Là đọc theo một điều kiện rồi lọc, hay đọc theo từng điều kiện? Không rút ra được từ trang chiếu (`s04-01`). Ô bảng chỉ ghi "3 khối so với 1" và "giao trước, đọc sau".
- **Vì sao cần hợp và hiệu**, tức truy vấn "hoặc" và "A và không B" ứng với phép nào: không rút ra được từ trang chiếu (`s04-00`, `s04-02`).
- **Bài toán 2 trong hệ thật** (hệ CSDL xử lý phép chọn hội, máy tìm kiếm giao danh sách theo từ khóa): không rút ra được từ trang chiếu của mạch 4. Nội dung này chỉ có ở `s01-10`, cách đó khoảng 40 trang.

### 1.2 Thuật toán

**TRỘN**

- **Ý tưởng trong một câu.** Hai con trỏ đi song song trên hai danh sách đã xếp. Mỗi lần so hai phần tử đang chỉ, xuất phần tử theo phép toán, rồi đẩy con trỏ ở phía nhỏ hơn đi tiếp. Kể được (`s04-02`).
- **Từng bước, kể bằng lời.**
  - Đặt hai con trỏ ở đầu hai danh sách.
  - Nếu hai phần tử bằng nhau, phần tử đó có ở cả hai danh sách. Giao và hợp xuất nó, hiệu bỏ qua. Cả hai con trỏ tiến.
  - Nếu phần tử bên trái nhỏ hơn, giao bỏ qua, hợp và hiệu xuất nó. Con trỏ trái tiến.
  - Nếu phần tử bên phải nhỏ hơn, chỉ hợp xuất nó. Con trỏ phải tiến.
  - Khi một danh sách hết, xuất phần còn lại theo phép toán.

  Kể được, nhờ listing và bảng vết (`s04-02`, `s04-03`). Có hai chỗ hở:
  - Nhánh "*$L_2[j]$ nhỏ hơn*: hợp xuất $L_2[j]$" không bao giờ chạy thật, vì bảng vết không có cột $\cup$. Sinh viên không thấy nhánh này hoạt động thế nào (`s04-03`).
  - Bước *xử lý phần còn lại* chỉ chạy với phần còn lại rỗng, vì hai danh sách hết cùng lúc. Sinh viên chưa từng thấy bước này xuất gì: không rút ra được từ trang chiếu (`s04-03`).
- **Vì sao thuật toán giải được vấn đề.** Ý then chốt là: khi $L_1[i]<L_2[j]$, giá trị $L_1[i]$ không thể nằm trong $L_2$, vì mọi phần tử trước $j$ đều nhỏ hơn nó, còn mọi phần tử từ $j$ trở đi đều lớn hơn nó. Ý này không rút ra được từ trang chiếu (`s04-02`, `s04-05`). Trang `s04-05` chỉ phát biểu bất biến (i), (ii), không nói vì sao mỗi nhánh giữ được bất biến.

  Vì sao đầu vào phải *tăng nghiêm ngặt* cũng không rút ra được từ trang chiếu (`s04-02` chỉ ghi điều kiện này ở dòng Đầu vào). Sinh viên không biết danh sách có phần tử trùng thì hỏng ở đâu.
- **Khác phương pháp trước ở đâu.** Mạch 4 không đặt cạnh TRỘN một cách làm cơ sở nào: so từng cặp, tức $|L_1|\cdot|L_2|=9$ phép so sánh, hoặc dùng một chỉ mục rồi lọc bằng cách đọc bản ghi. Vì vậy sinh viên không thấy TRỘN hơn cách khác ở đâu: không rút ra được từ trang chiếu (`s04-01`, `s04-02`). Liên hệ với mạch 3 (băm chỉ trả lời một điều kiện trên một khóa) cũng không có trên mặt trang.

**Bước phụ "xếp lại danh sách của điều kiện khoảng"** ($[2,11,4]$ thành $[2,4,11]$, ở `s04-01` và `s04-04`). Vì sao chỉ mục lương trả $[2,11,4]$: vì chỉ mục trả theo thứ tự lương 90 000, 92 000, 95 000, không theo định danh. Điều này không rút ra được từ trang chiếu (`s04-01`).

### 1.3 Công thức chính

- **$\le|L_1|+|L_2|$ phép so sánh** (`s04-05`, "Trực quan."). Mỗi lần so, ít nhất một con trỏ tiến, mà mỗi con trỏ chỉ đi được hết chiều dài danh sách của nó. Kể được. Ví dụ "5 phép so sánh $\le6$" ở `s04-03` kể được.

  Trang không nói 5 chính là mức cao nhất có thể với hai danh sách 3 phần tử, tức $|L_1|+|L_2|-1$, cũng không có trường hợp tốt nhất. Hai ý này không rút ra được từ trang chiếu.
- **$2t_S+(b_1+b_2)\,t_T$** (`s04-05`). Số hạng (1) là mỗi danh sách một lần định vị, số hạng (2) là truyền tổng số khối của hai danh sách. Kể được. Ba chỗ không rút ra được từ trang chiếu (`s04-05`):
  - **Vì sao $b_1=b_2=1$.** Trang không nói ba định danh vừa một khối.
  - **Vì sao chỉ 2 lần định vị** khi hai con trỏ đọc xen kẽ. Giả thiết "mỗi danh sách lưu liền nhau, đọc tuần tự hay đọc trọn vào bộ nhớ" không có trên mặt trang.
  - **Kết quả 8,2 ms dùng để làm gì.** Công thức chỉ đo việc đọc danh sách. Trang không cộng chi phí đọc khối bản ghi của phần giao, cũng không so với cách "một chỉ mục rồi lọc". Vì vậy con số không khép lại được câu "giao trước, đọc sau" của `s04-01`.
- **Bất biến (i) và (ii)** (`s04-05` cùng hình `merge-invariant-slide.svg`).
  - (i): mọi phần tử đã vượt qua nhỏ hơn phần tử nhỏ nhất đang được chỉ. Kể được nhờ hình: các ô 1, 2, 4 tô nền, nhãn "< min = 7".
  - (ii): các phần tử đã vượt qua được xuất khi và chỉ khi thuộc kết quả. Kể được với phép hiệu (xuất 1). Hình không có hàng xuất của giao và hợp.
  - Cách giữ bất biến qua ba nhánh, và lý do phần còn lại được xuất đúng khi kết thúc: không rút ra được từ trang chiếu.

---

## 2. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Trạng thái | Chỗ lệch |
|---|---|---|---|
| 1. Bài toán | `s01-09` (mạch 1) | lệch nhẹ | Mạch 4 không nhắc lại đầu vào và đầu ra của bài toán 2 (tổ hợp hội, tuyển, phủ định). `s04-00` chỉ có dòng dẫn. |
| 2. Ví dụ | `s01-09` (VD 12.5) | lệch | Mạch 4 đổi sang VD 12.20 mà không nói lý do. `s04-01` ghi "dữ kiện kế thừa: VD 12.5" nhưng mặt trang dùng VD 12.20, và hàng 3 lại dùng Finance của VD 12.5. Lý do đổi ví dụ không được nêu: điều kiện khoảng trả danh sách chưa xếp. |
| 3. Ứng dụng | `s01-10` | lệch | Mạch 4 không có dòng nào nói TRỘN chạy ở đâu trong hệ thật (phép chọn hội trong hệ CSDL, AND/OR trong máy tìm kiếm). |
| 4. Tính chất | `s04-01` | đạt, chưa gọn | Ba trong năm hàng dùng thuật ngữ chưa giới thiệu: bitmap, chỉ mục đảo, bitmap tồn tại. Hàng "phủ định" không nối với phép hiệu của TRỘN. Không cần chứng minh. |
| 5. Ý tưởng | `s04-02` | đạt | Có một câu, nhưng không có hình. Ý tưởng chung trang với listing nên không có chỗ cho trực giác "nhánh nào ứng với vùng nào của hai tập". |
| 6. Mã giả và chạy tay | `s04-02`, `s04-03` | đạt một phần | Listing đủ và nhãn khớp ghi chú. Chạy tay có fragment, nhưng **chỉ có bảng, không có hình hiện dần**. Không có cột $\cup$ nên nhánh xuất $L_2[j]$ không chạy. Bước *xử lý phần còn lại* chỉ chạy với phần rỗng. |
| 7. Cài đặt | `s04-04` | đạt, ít giá trị | Hai hàng "phép toán" và "so sánh" chỉ là chi tiết tên gọi. Trang thiếu các lỗi hay gặp: danh sách có trùng, quên phần còn lại, quên xếp lại. Trang cũng thiếu giả thiết đọc khối. |
| 8. Đánh giá | `s04-05` | **lệch** | Có bất biến nhưng **thiếu cách giữ** (khởi tạo, duy trì, kết thúc). Có thời gian (số so sánh, I/O). **Thiếu bộ nhớ.** **Thiếu tốt nhất, xấu nhất, trung bình**: chỉ có cận trên, và không nói VD 12.20 đạt đúng mức xấu nhất. |
| 9. Cải tiến | (mạch 5) | lệch | Cải tiến nằm ở mạch 5 theo bố cục chung, nhưng giới hạn mở ra cải tiến (tới 10 000 phép so sánh với hai điều kiện khớp 5 000 bản ghi, câu cuối §4.3) không nằm trên trang nào của mạch 4. Đây là liên kết 4 → 5 (NT13). |
| 10. Bài tập | `s04-06` | lệch | Bài tập 12.16 không cần chạy TRỘN. Đề dùng quan hệ `branch` mới, và không nói câu (b) giải được bằng hợp hai khoảng. |
| Thuật toán phụ | — | — | Mạch 4 không có thuật toán phụ. Bước "xếp lại" không cần đi một vòng riêng. |

---

## 3. Góp ý theo trang

### `lec12-s04-00` (trang tiêu đề)

- Thống nhất "trừ" hay "hiệu": dòng dẫn ghi "trừ", từ khóa ghi "hiệu", mã ghi `'hieu'`. Đề xuất dùng "hiệu" ở mọi chỗ.
- Thêm vào dòng dẫn một vế nói vai trò trong hệ thật, ví dụ: "…trong một lượt; hệ CSDL làm việc này cho phép chọn hội, máy tìm kiếm làm cho truy vấn nhiều từ khóa." Dòng này thay cho bước ứng dụng mà mạch 4 đang thiếu.

### `lec12-s04-01` (năm tính chất)

1. **Thêm một dòng nhắc lại bài toán và nguồn của hai danh sách:** "**Nhắc lại:** chỉ mục `dept_name` trả $[1,7,11]$; B+-Tree trên `salary`, truy vấn khoảng từ 90 000, trả $[2,11,4]$ theo thứ tự lương." Dòng này nối mạch 2 sang mạch 4 và giải thích $[2,11,4]$ ở hàng 1.
2. **Viết rõ hàng 2.** Thay "3 khối so với 1" bằng "theo Comp. Sci. rồi lọc: khối 1, 3, 4; giao trước: khối 4".
3. **Hàng 5 nối với phép hiệu.** Ở cột "Dùng cho", ghi "A và không B: $L_A\setminus L_B$ bằng TRỘN; chỉ 'không B' mới cần mọi định danh". Dòng này trả lời câu "vì sao cần phép hiệu" và chuẩn bị cho `s04-06`.
4. **Thuật ngữ đi trước định nghĩa.** Mục 3 của phần chung ghi "bitmap" xuất hiện lần đầu ở `s05-01` và "chỉ mục đảo" ở `s05-04`, nhưng `s04-01` đã dùng cả hai. Ở hàng 3–5, thay bằng mô tả: "hàng $n_r$ bit (mạch 5)", "danh sách theo từ khóa (mạch 5)", "tập định danh còn tồn tại". Nếu không, phải sửa bảng thuật ngữ. Mục "Sản phẩm" nhắc ký hiệu $E$, nhưng $E$ không có trên mặt trang: đổi thành "tập mọi định danh còn tồn tại".
5. **Hình đề xuất, nếu tác giả chấp nhận dời hàng 3–4 sang `s05-01` để trang còn khoảng 30 từ.** Hình "Giao trước, đọc sau":
   - bốn khối nằm ngang: khối 1: 1 2 3; khối 2: 4 5 6; khối 3: 7 8 9; khối 4: 10 11 12;
   - định danh của Comp. Sci. (1, 7, 11) viền liền, định danh lương từ 90 000 (2, 4, 11) viền đứt, ô 11 tô nền;
   - nhãn dưới hình: "Comp. Sci.: khối 1, 3, 4", "≥ 90 000: khối 1, 2, 4", "giao: khối 4".

   Hình biến câu "giao trước, đọc sau" thành thứ nhìn thấy được. Nếu không dời được hàng nào, làm tối thiểu ý 2.
6. **Việc của sinh viên.** "Ghép tính chất với thuật toán" không còn là việc gì, vì cột "Dùng cho" đã cho sẵn đáp án. Đổi thành "chỉ ra 3 khối nào được đọc và vì sao giao trước chỉ còn 1".

### `lec12-s04-02` (ý tưởng và listing TRỘN)

- **Thêm cột phải (`div.ex-grid2`): hình Venn "nhánh ứng với vùng nào".**
  - Hai vòng tròn: $L_1=\{1,7,11\}$ và $L_2=\{2,4,11\}$.
  - Vùng chỉ thuộc $L_1$ (1, 7) mang nhãn "*$L_1[i]$ nhỏ hơn*". Vùng chung (11) mang nhãn "*bằng nhau*". Vùng chỉ thuộc $L_2$ (2, 4) mang nhãn "*$L_2[j]$ nhỏ hơn*".
  - Dưới hình là ba hình nhỏ: $\cap$ tô vùng giữa, $\cup$ tô cả ba vùng, $\setminus$ tô vùng trái.

  Hình làm rõ vì sao dòng xuất có điều kiện "≠ ∖", "≠ ∩", "= ∪". Dạng phủ định "≠" trong listing khó đọc với người mới. Nếu không đủ chỗ cho hình, dùng một bảng ba hàng (*bằng nhau*, *$L_1[i]$ nhỏ hơn*, *$L_2[j]$ nhỏ hơn*) và ba cột $\cap$, $\cup$, $\setminus$, ô ghi ✓ hoặc —. Ô gần như không có chữ nên không tăng số đếm.
- Bỏ chú thích `▷ ⊙ ∈ {∩, ∪, ∖}` ở dòng đầu listing, vì dòng Đầu vào đã nói. Thêm vào dòng Đầu vào nửa câu giải thích "tăng nghiêm ngặt", ví dụ "không trùng: mỗi giá trị xuất một lần".

### `lec12-s04-03` ▶ (chạy tay)

- **Thêm cột $\cup$ vào bảng vết.** Số trong ô không tính vào số đếm, nên gần như không tốn chữ. Lần so 2 và 3 sẽ xuất 2 và 4, nhánh "*$L_2[j]$ nhỏ hơn*" chạy thật. Lời giải thêm "$\cup=[1,2,4,7,11]$", có sẵn ở câu hỏi tự kiểm tra 2 của ghi chú §4.3.
- **Đổi bảng chỉ số thành hình hai con trỏ hiện dần** (`merge-run-0..6.svg`, chồng lớp theo mục 2 của phần chung):
  - **Lớp 0:** hai hàng ô $L_1$: 1 7 11 và $L_2$: 2 4 11. Mũi tên ▲$i$ dưới ô 1 và ▼$j$ trên ô 2. Bên phải là ba hàng kết quả rỗng "∩:", "∪:", "∖:".
  - **Mỗi lớp $k=1..5$:** hai ô đang so có viền đậm, nhãn nhánh ≤ 5 âm tiết ("$L_1$ nhỏ hơn", "bằng nhau"), số vừa xuất hiện ở hàng kết quả tương ứng. Mũi tên dời sang vị trí mới. Ô đã vượt qua tô nền nhạt.
  - **Lớp 6:** hai mũi tên ra sau cuối danh sách, nhãn "hết; phần còn lại rỗng".

  Bảng vết thu lại còn các cột `Bước | ∩ | ∪ | ∖`, vì $i$, $j$, $L_1[i]$, $L_2[j]$ đã có trên hình. Phần lớn chữ chuyển vào nhãn SVG ngắn, nhờ vậy trang về được trần 30 của trang có hình. Hình ở `s04-05` dùng lại lớp 4 của bộ này, nên hai trang đồng nhất.
- **Cho bước *xử lý phần còn lại* chạy với phần còn lại khác rỗng.** Dùng VD 12.5 (đã có ở mạch 1) trong dòng "Lời giải:": "$\{2,9\}\cup\{9,12\}$: 2; 9; $L_1$ hết, phần còn lại: 12." Có thể thêm phương án nhiễu tương ứng.
- Bốn phương án của câu hỏi đã tốt: $\{2,4\}$ bắt lỗi nhầm chiều, $\{1,2,4,7\}$ bắt lỗi hiệu đối xứng, $\{11\}$ bắt lỗi nhầm với giao. Giữ nguyên.

### `lec12-s04-04` (cài đặt)

Thay hai hàng ít giá trị ("phép toán: chuỗi", "so sánh: hàm `so`") bằng các lỗi hay gặp, mỗi lỗi kèm một số liệu:

| Điểm | Trong `tron_danh_sach.py` |
|---|---|
| đầu vào có trùng | $[1,2,2,5]\cup[2,5]$ xuất 2 hai lần (câu hỏi tự kiểm tra 1, §4.3) |
| quên phần còn lại | $\{2,9\}\cup\{9,12\}$ mất 12 |
| quên xếp lại danh sách khoảng | $[1,7,11]\cup[2,11,4]$ cho $[1,2,7,11,4]$, không tăng |
| chỉ số | giữ hàng hiện có |
| đọc khối | một khối đệm cho mỗi danh sách; muốn chỉ 2 lần định vị thì đọc trọn mỗi danh sách trước |

Hàng 2 và 3 là số tự tính, ghi chú chưa có, nên cần thêm vào §4.3 trước (P1). Hàng "đọc khối" nối thẳng với giả thiết của công thức ở `s04-05`. Nếu hai con trỏ đọc xen kẽ từ đĩa với $b_1,b_2>1$, mỗi lần chuyển danh sách có thể tốn thêm một lần định vị, nên $2t_S$ chỉ đúng khi có giả thiết này. Ghi chú cũng nên nói rõ điểm này.

### `lec12-s04-05` (tính đúng và chi phí)

Trang này phải gánh cả bước 8 nhưng đang ở trần 30 từ. Đề xuất **tách thành hai trang**. Mục 0.2 của phần chung đã ghi rằng không cắt bước bắt buộc; điều phối viên hỏi tác giả về trang thứ 65.

- **`s04-05` Tính đúng (có hình).**
  - Giữ dòng "Bất biến:" (i), (ii).
  - Thêm ba vế ngắn:
    - khởi tạo: chưa vượt qua phần tử nào;
    - duy trì: phần tử nhỏ hơn không có ở danh sách kia;
    - kết thúc: phần còn lại lớn hơn mọi phần tử của danh sách đã hết.
  - Mở rộng hình `merge-invariant-slide.svg` ở lần so thứ tư (7 với 11) để hình chứng minh luôn vế duy trì:
    - ngoặc dưới các ô 2, 4 của $L_2$ ghi "< 7, theo (i)";
    - ngoặc dưới ô 11 trở đi ghi "≥ 11 > 7";
    - kết luận ở giữa: "7 ∉ $L_2$: ∖ xuất 7".
  - Thêm ba hàng kết quả ∩ (rỗng), ∪ (1, 2, 4), ∖ (1) để sinh viên kiểm cả (ii).
  - Thêm một dòng: "Tăng nghiêm ngặt dùng ở nhánh *bằng nhau*: $u$ không xuất hiện lại."
- **`s04-05b` Chi phí (bảng chi phí, trần 60).** Bảng `Đại lượng | Tốt nhất | Xấu nhất | VD 12.20`:
  - **Số so sánh:** tốt nhất $\min(|L_1|,|L_2|)$, ví dụ hai danh sách bằng nhau; xấu nhất $|L_1|+|L_2|-1$, khi hai danh sách đan xen; VD 12.20 tốn **5**, chính là mức xấu nhất.
  - **Bộ nhớ:** ngoài kết quả chỉ cần $i$, $j$ và một khối đệm cho mỗi danh sách, hoặc cả hai danh sách khi đọc trọn.
  - **I/O:** giữ công thức có nhãn và dòng thay số 8,2 ms, thêm giả thiết "mỗi danh sách liền nhau, 3 định danh vừa một khối".
  - **Trung bình:** một dòng nói số so sánh bằng số phần tử đã vượt qua khi danh sách đầu tiên hết, nằm giữa hai mức trên.
  - **Một dòng khép lại `s04-01`:** đọc hai danh sách 8,2 ms rồi đọc khối 4; nên so với cách theo Comp. Sci. rồi lọc 3 khối. Các số này cần được ghi vào §4.3 trước.
  - **Dòng mở sang mạch 5:** "Hai điều kiện, mỗi điều kiện khớp 5 000 trong 10 000 bản ghi `takes`: tới 10 000 phép so sánh."
- **Màu.** Theo NT32, chỉ tô $\tA{}$, $\tB{}$ khi trang có biểu diễn thứ hai của cùng đại lượng. Hình hiện tại vẽ danh sách, không vẽ lần định vị hay lần truyền, nên không đủ điều kiện tô màu. Hoặc bỏ màu, hoặc thêm vào bảng chi phí cột "định vị, truyền" có cùng màu.

### `lec12-s04-06` (bài tập)

- Bài 12.16 luyện phủ định nhưng không chạy TRỘN. Đề xuất giữ bài này và thêm một ý luyện thuật toán chính, lấy từ ghi chú: câu hỏi tự kiểm tra 1 của §4.3, tức chạy TRỘN với phép $\cup$ trên $L_1=[1,2,2,5]$, $L_2=[2,5]$ và chỉ ra bước chứng minh bị vi phạm. Ý này kiểm bất biến và lý do cần tăng nghiêm ngặt.
- Thêm một dòng gợi ý nối với hàng 5 của `s04-01`, ví dụ: "(b) có thể viết thành hợp của hai khoảng." Sinh viên sẽ thấy phủ định đưa về phép hợp của TRỘN.

---

## 4. Thứ tự ưu tiên sửa

1. `s04-03`: hình hai con trỏ hiện dần, cột $\cup$, phần còn lại khác rỗng (VD 12.5). Đây là chỗ hở lớn nhất về hiểu trực quan.
2. `s04-05`: cách giữ bất biến ngay trên hình; tách bảng chi phí có tốt nhất, xấu nhất, bộ nhớ và dòng giới hạn mở sang mạch 5.
3. `s04-02`: hình Venn hoặc bảng ✓ nối nhánh với phép toán.
4. `s04-01`: dòng nhắc lại bài toán và nguồn danh sách, hàng 2 viết bằng số khối, hàng 5 nối với phép hiệu, bỏ thuật ngữ mạch 5.
5. `s04-00`: thêm vai trò trong hệ thật. `s04-04`: thêm lỗi hay gặp và giả thiết đọc khối. `s04-06`: thêm ý chạy TRỘN.

---

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,0 |
| Hiểu trực quan thuật toán | 7,0 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 5,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,0 |
| Từ lý thuyết đến thuật toán | 7,0 |
