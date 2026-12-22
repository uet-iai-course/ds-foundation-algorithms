# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Tìm bản ghi theo khóa trên đĩa và B+-Tree", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `e1f7819` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach2-gd3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Tìm bản ghi theo khóa trên đĩa và B+-Tree", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Rà storyboard mạch 2, bản sửa v2: Tìm bản ghi theo khóa trên đĩa và B+-Tree (Bài 12)

Tôi đã đọc `storyboard-mach.md`, `nhan-xet-truoc.md`, `storyboard-chung.md` (mục 0–5) và §1.2–§2.4 của `ghi-chu.md`.

---

## Kể lại như sinh viên

*Tôi chỉ đọc mục "Mặt trang" và hình dự kiến của `s02-00` … `s02-18`.*

### 1. Ý đồ của phần này

Bảng nằm trên đĩa. Mỗi lần nhảy tới một chỗ mới tốn khoảng 4 ms, còn đọc thêm một khối kề chỉ tốn 0,1 ms, nên muốn tìm bản ghi theo khóa nhanh thì phải giảm số lần nhảy (`s02-01`). Mạch rút ra bốn tính chất: định vị đắt, tệp xếp theo khóa, một khối chứa nhiều mục, tệp thay đổi. Song song, mạch xét ba cách làm mốc: quét, tìm nhị phân, chỉ mục nhiều mức. Sau đó mạch ghép bốn tính chất thành B+-Tree (`s02-06`) và đi đủ các phần: định nghĩa, tìm một khóa, tìm một khoảng, chèn có tách nút, cài đặt, tính đúng, cận chiều cao, chi phí, bài tập.

**Không rút ra được từ trang chiếu:**
- **`s02-00`, `s02-01`, `s02-15`:** cần nhanh tới mức nào. Mục tiêu 10 ms mỗi truy vấn của mạch 1 không xuất hiện ở trang nào của mạch 2. Vì vậy tôi không biết 20,5 ms là đạt hay chưa.
- **`s02-15` … `s02-18`:** mạch dừng ở đâu. Không câu nào nói B+-Tree vẫn đọc 5 khối, vẫn chưa đạt mục tiêu khi bộ đệm rỗng, nên tôi không thấy lý do học mạch 3.
- **`s02-01` … `s02-05`:** tên bốn tính chất ("định vị đắt", "khối nhiều mục", …) chỉ xuất hiện lần đầu ở `s02-06`. Khi đang đọc trang tính chất, tôi không biết mình đang ở tính chất thứ mấy. Tới `s02-06` tôi phải tự lần ngược về.

### 2. Từng phương pháp

**QUÉT (`s02-02`)**
- *Ý tưởng:* định vị một lần rồi đọc liền mọi khối, kiểm từng bản ghi.
- *Các bước:* định vị khối 1, đọc lần lượt, xuất bản ghi khớp, dừng sớm nếu tìm theo khóa chính và đã gặp.
- *Chi phí:* $t_S+b_r t_T$, 44 ms trên `takes`. Kể được.
- *Còn thiếu:* câu ý tưởng riêng của QUÉT, vì dòng dẫn chỉ nói về tìm nhị phân. Chỗ này không cản việc kể lại.

**TÌM-NHỊ-PHÂN-KHỐI (`s02-02`, `s02-03`)**
- *Ý tưởng:* đọc khối giữa, so $v$ với khóa nhỏ nhất và lớn nhất của khối đó, rồi bỏ nửa không thể chứa $v$.
- *Các bước:* kể lại được đầy đủ nhờ hình chồng lớp. Hình có ngoặc $[lo,hi]$ thu dần, nhãn "v > Kmax", "lo ← 3" và "thấy 76766" ở vòng 3.
- *Vì sao đúng:* dòng bất biến có vế duy trì.
- *Khác QUÉT:* đọc ít khối hơn, nhưng mỗi khối tốn một lần định vị.
- *Còn thiếu (`s02-03`):*
  - Với 400 khối, tìm nhị phân tốn 36,9 ms, còn QUÉT tốn 44 ms. Hai số nằm ở hai trang. Tôi ghép được, nhưng trang không nói "tìm nhị phân chỉ thắng quét 7,1 ms". Đây chính là lý do cần chỉ mục.
  - Bất biến "khối chứa $v$ thuộc $[lo,hi]$" không nói trường hợp $v$ không có trong tệp.

**Chỉ mục thưa, chỉ mục nhiều mức (`s02-04`)**
- *Ý tưởng:* lập bảng khóa đầu của mỗi khối, lập tiếp bảng trên bảng đó. Mỗi mức đọc một khối và chọn một trong 100 nhánh.
- *Quy tắc chọn mục:* đọc được từ nhãn "khóa ≤ v lớn nhất" trên khung phóng.
- **Không rút ra được từ trang chiếu (`s02-04`):**
  - "Chỉ mục dày" là gì. Trang chỉ cho tên tiếng Anh trong ngoặc, không có định nghĩa.
  - Định nghĩa "chỉ mục thưa trên chỉ mục dày" chỉ tả hai mức, trong khi hình có ba mức. Ý "lặp tới khi vừa một khối" bị thiếu.
  - 10 001 ở đâu ra. Trang `s02-03` dạy dạng $\lfloor\log_2b\rfloor+1$, còn trang này viết $\lceil\log_2 10\,001\rceil$.

**Khối tràn (`s02-05`)**
- *Kể lại được:* khối 2 đầy, nên 32222 vào khối tràn. TÌM-NHỊ-PHÂN-KHỐI trả "không có", tức là sai. Theo con trỏ thì đúng nhưng tốn thêm 4,1 ms.
- **Không rút ra được từ trang chiếu (`s02-05`):**
  - Vì sao đây là vấn đề lớn. Một lần thêm 4,1 ms trông như nhỏ. Ý "chèn nhiều thì chậm dần, phải tổ chức lại" đã xuống ghi chú diễn giả.
  - Giới hạn thứ hai: tệp xếp theo `ID` thì không tìm nhị phân theo tên được. Cây ở `s02-06` lại xếp theo tên, nên tôi không hiểu vì sao làm được.

**B+-Tree: ý tưởng và định nghĩa (`s02-06`, `s02-07`)**
- *Kể lại được:* bốn cặp "tính chất: đặc điểm" (mỗi nút một khối; tới $n$ con; lá nối theo khóa; đầy từ nửa, tràn thì tách).
- **Không rút ra được từ trang chiếu (`s02-06`):**
  - Vì sao chỉ đòi đầy từ một nửa. Lý do là chừa chỗ cho phép chèn mà nút vẫn có ít nhất $\lceil n/2\rceil$ nhánh.
  - Tính chất "xếp theo khóa" chỉ được nối với chuỗi lá. Bước chọn đúng một cây con ở mỗi nút (chính là CHỌN-CON) không gắn với tính chất nào.
  - Ví dụ dùng $n=4$, nên "nút tới $n$ con" trông không khác tìm nhị phân bao nhiêu. Trang không nhắc rằng thực tế $n\approx100$.

**CHỌN-CON, TÌM-LÁ, TÌM, TÌM-KHOẢNG (`s02-08`, `s02-09`)**
- Kể lại được đầy đủ: ở mỗi nút trong đi vào cây con duy nhất có thể chứa $v$; tới lá thì tìm trong lá. Với một khoảng, xuống lá của $lb$ rồi đi dọc chuỗi lá tới khi gặp khóa lớn hơn $ub$. Các nhãn ①②③ và a–d giúp tôi chạy lại.

**CHÈN và bốn thủ tục con (`s02-10` … `s02-12`)**
- *Kể lại được:* lá thừa một khóa thì tách đôi và chép khóa đầu của lá mới lên cha. Cha thừa một con thì tách, chuyển khóa giữa lên trên. Chỉ khi gốc tách thì cây cao thêm. Lamport: chép Kim, chuyển Gold, gốc thành [Gold | Mozart]. Nhãn "thừa 1" khớp với bất biến ở `s02-14`.
- **Không rút ra được từ trang chiếu:**
  - **`s02-11`:** vì sao lá *chép* còn nút trong *chuyển*. Lý do: lá phải giữ mọi khóa kèm con trỏ bản ghi, còn khóa ở nút trong chỉ là biển chỉ đường.
  - **`s02-12`:** Califieri và lá [Adams, Brandt] ở lớp 0 từ đâu ra. Trang chỉ có nhãn "sau Adams".
  - **`s02-12`:** cây kết quả trông thế nào. Tôi phải tự ghép từ các hàng trạng thái.

**Cận chiều cao (`s02-17`)**
- *Kể lại được:* trừ gốc, mỗi nút trong chia ít nhất $\lceil n/2\rceil$ nhánh, nên chiều cao tăng theo logarit. Với $n=4$, cây cao 2, 3, 4 cần ít nhất 4, 8, 16 khóa.
- **Không rút ra được từ trang chiếu (`s02-17`):** "bước then chốt" $2\lceil(n-1)/2\rceil>\lceil n/2\rceil$ dẫn tới định lý thế nào. Trang thiếu dòng nối $N\ge2\delta^{h_i-2}\lceil(n-1)/2\rceil>\delta^{h_i-1}$.

### 3. Từng công thức chính

**$b\,t_T+S\,t_S$ (`s02-01`)**
- $b$ khối nhân giá một lần truyền, $S$ lần nhảy nhân giá một lần nhảy. Liền nhau thì $S=1$, rải rác thì $S=400$. Kể được.

**$(\lfloor\log_2b_r\rfloor+1)(t_S+t_T)$ (`s02-03`)**
- (1) là số vòng, (2) là giá một lần đọc rời. Thay số $b_r=4$ ra 12,3 ms, $b_r=400$ ra 36,9 ms. Kể được.

**$\lceil\log_2 10\,001\rceil\cdot4{,}1$ so với $3\cdot4{,}1$ (`s02-04`)**
- Vế phải là một khối mỗi mức, ba mức. Kể được.
- **Không rút ra được từ trang chiếu (`s02-04`):** 10 001, và vì sao công thức đổi dạng so với `s02-03`.

**$(h_i+1)(t_S+t_T)$ và bảng chi phí (`s02-15`)**
- $h_i$ nút cộng 1 khối bản ghi, mỗi lần đọc một nhảy và một truyền. Kể được.
- **Không rút ra được từ trang chiếu (`s02-15`):**
  - Vì sao $n=20$, khi `s02-04` nói một khối chứa 100 mục.
  - Hàng "bộ nhớ 421" và hàng "ba mức trên ở bộ đệm" liên quan thế nào. Ý nối: nút trong ít nên giữ được trong bộ đệm.

**$h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ (`s02-16`)**
- (1) đường a xuống lá đầu, 3 nút; (2) lá giữa c, mỗi lá giữa chỉ chứa khóa khớp và đầy từ một nửa; (3) lá cuối d. Ra $5\le6$. Kể được.
- $(4+m)\cdot4{,}1\le44$: 4 nút tới lá cộng $m$ lần đọc rời, so với quét. Kể được.

**Đọc $h_i$, ghi từ 1 tới $2h_i+1$; Lamport "$2+2+1=5\le7$" (`s02-14`)**
- **Không rút ra được từ trang chiếu (`s02-14`):**
  - $2+2+1$ là những nút nào.
  - Vì sao xấu nhất là $2h_i+1$: mỗi mức tách ghi 2 nút, cộng 1 nút cuối.

**Bảng "Chia | Cho phép | Giữ" (`s02-14`)**
- Kể được nhờ cột "Cho phép, $n=4$".

**$h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$ và $N\ge2\cdot2^{h_i-2}\cdot2$ (`s02-17`)**
- Cơ số là số nhánh tối thiểu, $N$ là số khóa. Kể được ý.
- **Không rút ra được từ trang chiếu (`s02-17`):** ba thừa số $2$, $2^{h_i-2}$, $2$ không có nhãn. Ý nghĩa của chúng (gốc ≥ 2 con, mỗi mức trong ×2, mỗi lá ≥ 2 khóa) tôi phải tự đoán.

**Tóm lại:** phần thuật toán đã kể lại được gần đủ. Phần kể còn hở ở ba chỗ: mục tiêu và điểm dừng của mạch; vài thành phần công thức ($10\,001$, $2+2+1$, ba thừa số của $2^{h_i}$); hai lý do thiết kế (đầy từ nửa, chép hay chuyển).

---

## Đề xuất lần trước đã làm đến đâu

| Đề xuất (nhận xét trước) | Trạng thái | Đánh giá |
|---|---|---|
| A1. Đưa cận chiều cao lên trước chi phí; tính đúng của phép tìm có cách giữ | **Một phần** | `s02-17` đã đứng trước `s02-15`, nên hết tham chiếu tới trước. Tính đúng của phép tìm vẫn chỉ là một dòng "Bất biến:" nằm giữa trang chi phí `s02-15`, chưa có vế "CHỌN-CON giữ nhờ tính chất khoảng". Phần tìm khoảng không có dòng tính đúng nào. Mã trang `s02-17` đứng trước `s02-15` dễ gây nhầm cho người dựng deck và cho `deck_lint`. |
| A2. Nối ý tưởng B+-Tree với bốn tính chất | **Đã làm, tốt** | Bốn dòng "tính chất: đặc điểm" và tiêu đề dạng câu ý tưởng. Còn hai chỗ: "xếp theo khóa" chỉ ứng với chuỗi lá; "đầy từ nửa" chưa có lý do. |
| A3. Khôi phục "TÌM-NHỊ-PHÂN-KHỐI: không có" ở `s02-05` | **Đã làm** | Nhãn dùng đúng tên thủ tục. Nhưng nửa "chèn nhiều thì chậm dần, phải tổ chức lại" đã xuống ghi chú diễn giả, nên trang mất động lực dẫn sang "tràn thì tách". |
| A4. `s02-12`: lớp 0 chỉ phần đổi sau Adams; vẽ cây kết quả; nhãn "thừa 1" | **Một phần** | "thừa 1" và hàng trạng thái đã có. Lớp 0 chỉ có nhãn "sau Adams", không đánh dấu phần đổi. Cây kết quả không vẽ ở đâu. |
| A5. `s02-03`: một dạng cận, bất biến có vế giữ, phép so trên hình | **Đã làm, tốt** | Hình chồng lớp thay bảng vết là cải tiến lớn nhất của bản này. Mốc "> 4,4 ms" bị bác với lý do chấp nhận được. Riêng mốc 44 ms cho 400 khối thì không lặp `s01-08` (xem B4). |
| A6. `s02-02`: chi phí QUÉT | **Đã làm** | Câu ý tưởng của QUÉT vẫn thiếu. Chỗ này nhỏ. |
| A7. `s02-04`: nguồn 10 001, quy tắc chọn mục, nối sang CHỌN-CON | **Một phần** | Quy tắc đã lên khung phóng của hình. Nhãn "chỉ mục dày", "3 mức" đã có. Còn thiếu: dạng $\lceil\log_2 10\,001\rceil$ vẫn lệch với `s02-03` (storyboard còn ghi "kế thừa cận $\lfloor\log_2\cdot\rfloor+1$" mà không dùng); câu nối "CHỌN-CON: cùng quy tắc" ở `s02-08` chưa có. |
| A8. `s02-15`: nguồn của $n_r$, $n$; lý do của giả thiết bộ đệm | **Một phần** | $n_r=10\,000$, $n=20$ đã lên đầu cột; hàng bộ nhớ 421 đã có. Vẫn thiếu "giả định của ví dụ" cho $n=20$, và câu nối "nút trong ít nên giữ được ở bộ đệm". |
| A9. `s02-16`: thay số theo nhãn a–d; câu cho $(4+m)$ | **Đã làm, tốt** | $\underbrace{3}_a+\underbrace{1}_c+\underbrace{1}_d$ khớp hình `s02-09`. |
| A10. `s02-14`: thay số Lamport; cột "Cho phép" | **Đã làm, thiếu nhãn** | Có $2+2+1=5\le7$ nhưng không nói đó là 2 lá, 2 nút trong, gốc. |
| A11. `s02-17`: dòng $2^{h_i}$; vế $n\ge4$ | **Đã làm** | Thiếu dòng nối bước then chốt với kết luận; ba thừa số chưa có nhãn. |
| A12. Tốt nhất, xấu nhất, bộ nhớ | **Phần lớn** | Truy vấn điểm có "mọi trường hợp"; chèn có "ghi 1 … nhiều nhất $2h_i+1$"; bộ nhớ chỉ tính nút trong. Không câu nào về trung bình. Ghi chú cũng không có trung bình, nên chỉ cần ghi "tốt nhất bằng xấu nhất". |
| A13. Giới hạn để mở mạch 3 | **Chưa làm trên mặt trang** | Chỉ có ở mục "Mục đích" của `s02-15`. |
| A14. Một dòng ứng dụng trên `s02-10` | **Chưa làm** | |
| C1. Tiêu đề `s02-01` "41 lần" | **Đã làm** | |
| C2. Hình chạy tay cho `s02-03` | **Đã làm** | |
| C3. `s02-12`: chọn hàng trạng thái | **Đã làm** | Có một xung đột mới với quy tắc fragment (xem A3 dưới đây). |
| D1. Thanh "đích đến" 44 / 36,9 / 20,5 / 8,2 ms với vạch 10 ms | **Chưa làm** | Hình tương tự đã có ở `s01-04b` và `s06-01`, nên chỉ cần gọi lại (xem A1 dưới đây). |
| D2. Hai hình nhỏ: tràn và tách | **Chưa làm** | Tùy chọn. |

**Tóm lại:** 11 trên 18 mục đã làm hết hay gần hết; phần chạy tay (`s02-03`, `s02-12`) tiến bộ rõ. Ba mục ảnh hưởng nhất tới sinh viên vẫn treo: mục tiêu và lối sang mạch 3 (A13, D1), cách giữ bất biến của phép tìm (A1), và các con số chưa có nguồn trên mặt trang (A7, A10).

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Chỗ lệch |
|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 | Mạch 2 không nhắc lại đầu vào và đầu ra của bài toán 1 (điểm, khoảng, tệp nhận bản ghi mới), cũng không nhắc mục tiêu 10 ms. Vai trò của B+-Tree trong hệ thật (chỉ mục mặc định trên khóa chính, tra ở mỗi lần chèn) không xuất hiện, kể cả ở `s02-06` và `s02-10`. **Lệch nhẹ.** |
| 4. Tính chất | `s02-01` … `s02-05` | (a) Bước 4 chứa listing, chạy tay và bất biến của hai cách cơ sở (tức bước 6 và 8); storyboard đã khai ở mục 12, chấp nhận được. (b) Không trang nào đánh dấu "tính chất k/4", nên `s02-06` phải gọi tên một danh sách sinh viên chưa thấy. (c) Giới hạn thứ hai của NX 12.8 (tìm theo khóa khác khóa xếp tệp) bị bỏ, trong khi cây ví dụ lại xếp theo `name`. |
| Thuật toán phụ, vòng rút gọn | `s02-02`, `s02-04` | QUÉT thiếu câu ý tưởng. Chỉ mục nhiều mức thiếu mã giả; quy tắc tra chỉ có trên nhãn hình. Ghi chú cũng không có khối thuật toán riêng, nên một câu quy tắc là đủ, miễn được nối với CHỌN-CON. |
| 5. Ý tưởng | `s02-06`, `s02-07` | Đúng chỗ, ý tưởng đứng trước định nghĩa. Thiếu lý do của "đầy từ nửa". Thiếu câu nối "B+-Tree là chỉ mục nhiều mức tự tách nút, không cần tổ chức lại". |
| 6. Mã giả và chạy tay | `s02-08`→`s02-09`; `s02-10`, `s02-11`→`s02-12` | Đúng trình tự, thủ tục có tên và gọi lại (CHÈN-VÀO-CHA đệ quy). Phép chèn đơn giản (Adams, chỉ tách lá) bị bỏ qua: sinh viên gặp ngay ca tách hai mức. `s02-03` gộp ba bước *đọc khối giữa*, *so với khoảng khóa*, *thu hẹp đoạn* vào một lượt bấm, nên sinh viên không dự đoán riêng được phép so. |
| 7. Cài đặt | `s02-13` | Đạt. Bảng thuật ngữ ở phần chung vẫn ghi "thuộc tính phân biệt (uniquifier)" xuất hiện lần đầu ở `s02-13`, nhưng hàng "khóa trùng" đã bị bỏ khỏi mặt trang. |
| 8. Đánh giá | `s02-14`, `s02-17`, `s02-15`, `s02-16` | (a) Tính đúng của phép tìm nằm sau tính đúng của phép chèn và không có cách giữ. (b) Tính đúng của TÌM-KHOẢNG (MĐ 12.18(a), vế khoảng) không có. (c) Bộ nhớ chỉ đếm nút trong. (d) Không có dòng gộp chi phí theo $N$: $(h_i+1)\le\lceil\log_{\lceil n/2\rceil}N\rceil+1$. Dòng này nối `s02-17` với `s02-15`. |
| 9. Cải tiến | — | Cải tiến dời sang mạch 3 là hợp lệ, nhưng mặt trang mạch 2 không nêu giới hạn mở mạch 3. **Lệch.** |
| 10. Bài tập | `s02-18` | Đạt. |

---

## Vấn đề còn lại và đề xuất (xếp theo ưu tiên)

### A. Sửa trước: chỗ sinh viên chưa kể lại được

1. **`s02-15`: đặt mục tiêu và giới hạn lên mặt trang.** Thêm một hàng vào bảng chi phí: `mốc so sánh | — | quét 44; nhị phân 36,9; mục tiêu 10 ms`. Trong ô bảng, số không tính vào số đếm, nên hàng này tốn khoảng 6 từ.
   - Thay dòng dẫn "Bộ đệm rỗng: …" bằng câu kết: "**Kết luận:** bộ đệm rỗng vẫn đọc 5 khối, chưa đạt 10 ms; mạch 3 tìm cách đọc 1 khối." Câu này vừa trả lời "đủ chưa" vừa mở bước 9.
   - Không cần vẽ thêm hình: thanh 44 / 36,9 / 8,2 ms với vạch 10 ms đã có ở `s01-04b`. Ghi chú diễn giả gọi lại hình đó.

2. **`s02-15` (hay `s02-14`): bất biến của phép tìm phải có cách giữ.** Sửa thành "**Bất biến:** $v$ có thì thuộc cây con gốc $C$; CHỌN-CON giữ nó nhờ tính chất khoảng." Câu này thêm khoảng 7 từ; bù bằng cách rút dòng dẫn như ở mục 1.
   - Tùy chọn: một lượt cuối ở `s02-09` dùng phản ví dụ của ghi chú (đổi chỗ $P_2$, $P_3$ của [Einstein | Gold], tìm Katz dừng sai ở lá [Einstein, El Said]). Nhãn "hỏng khoảng: sai" cho thấy bất biến cần tính chất khoảng. Phương án này tốn một lớp hình.

3. **`s02-04`: thống nhất dạng cận và sửa định nghĩa.**
   - Viết vế trái $(\lfloor\log_2 10\,000\rfloor+1)\cdot4{,}1=14\cdot4{,}1=57{,}4$ ms, cùng dạng với `s02-03`, bỏ 10 001.
   - Sửa định nghĩa thành "Chỉ mục dày (dense index): một mục cho mỗi khóa. Chỉ mục nhiều mức: chỉ mục thưa trên chỉ mục, lặp tới khi vừa một khối." Định nghĩa này khớp hình ba mức.
   - Nếu vượt trần 30, chuyển "(multilevel index)" thành nhãn hình.

4. **`s02-14`: gắn nhãn cho số ghi.** Viết "Lamport: đọc 3; ghi 2 lá, 2 nút trong, gốc: $5\le2\cdot3+1$." và thêm vế "mỗi mức tách ghi 2 nút, cộng 1 nút cuối". Để giữ trần 40, rút câu "Kết luận:" thành "Phép chèn giữ định nghĩa B+-Tree."

5. **`s02-17`: nối bước then chốt với kết luận.** Thay dòng $n=4$ bằng hai dòng hiển thị; công thức hiển thị không tính vào số đếm:
   - $N\ge\underbrace{2}_{(1)}\cdot\underbrace{\delta^{h_i-2}}_{(2)}\cdot\underbrace{\lceil(n-1)/2\rceil}_{(3)}>\delta^{h_i-1}$, với $\delta=\lceil n/2\rceil$;
   - $n=4$: $2\cdot2^{h_i-2}\cdot2=2^{h_i}$, cho 4, 8, 16.
   - Chú giải (1) gốc, (2) nút trong, (3) lá đặt thành ba nhãn ≤ 5 âm tiết trên `bplus-min-trees-slide.svg`: "gốc 2 con", "mỗi nút 2 con", "mỗi lá 2 khóa". Nhãn ngắn như vậy không tính số đếm.

6. **`s02-11`: lý do của chép lên và chuyển lên.** Đây là chỗ sinh viên hay nhầm nhất. Trang còn chỗ (24 trên 40), nên thêm: "Lá giữ mọi khóa kèm con trỏ bản ghi, nên khóa chép lên vẫn ở lá; khóa ở nút trong chỉ để chọn nhánh, nên chuyển lên."

7. **`s02-06`: hai đặc điểm cần sửa chữ.**
   - Đổi "xếp theo khóa: lá nối theo khóa" thành "xếp theo khóa: chọn một con, lá nối nhau". Khi đó CHỌN-CON có tính chất làm gốc.
   - Đổi "tệp thay đổi: đầy từ nửa, tràn thì tách" thành "tệp thay đổi: chừa nửa chỗ, đầy thì tách".
   - Thêm nhãn hình "thực tế $n\approx100$" cạnh "$n=4$".

### B. Bổ sung để mạch dẫn dắt liền hơn

1. **`s02-01` … `s02-05`: đánh dấu tính chất.** Mỗi trang tính chất có một nhãn nhỏ ở góc, ví dụ "Tính chất 1/4: định vị đắt" (`s02-01`), "2/4: xếp theo khóa" (`s02-02`), "3/4: khối nhiều mục" (`s02-04`), "4/4: tệp thay đổi" (`s02-05`). Trang `s02-03` dùng nhãn "2/4". Tới `s02-06`, bốn tên đã quen. Có thể dùng nhãn hình ≤ 5 âm tiết hoặc chữ nhỏ ở đầu trang.

2. **`s02-05`: trả lại nửa động lực.** Thay "Kết luận" bằng "**Kết luận:** mỗi khối tràn thêm 4,1 ms; chèn nhiều thì tệp phải sắp lại." Rút dòng đầu thành "Chèn 32222: khối 2 đầy, vào khối tràn (overflow block)." để giữ trần 30.

3. **`s02-12`: lớp 0 và trạng thái cuối.**
   - **Lớp 0:** viền nhạt ở lá [Adams, Brandt], lá [Califieri, Crick] và khóa Califieri ở cha, kèm nhãn "Adams: tách lá". Cách này thay cho trang Adams bị bỏ.
   - **Lượt 6:** thay hàng chữ "gốc [Gold | Mozart]" bằng một sơ đồ hai tầng thu nhỏ: [Gold | Mozart] ở trên, ba ô [Califieri | Einstein], [Kim], [Srinivasan] ở dưới, nhãn "3 con: dừng". Sinh viên thấy cây kết quả mà không cần vẽ lại cây lớn.
   - **Xung đột quy tắc:** ý "lớp 2 và 3 dùng chung một hàng" mâu thuẫn với quy tắc "fragment chỉ thêm, không thay" (mục 2 phần chung). Nếu cần dùng chung, chia hàng đó thành hai ô trái và phải: lượt 2 điền ô trái "lá tạm …, thừa 1", lượt 3 điền ô phải "[Gold, Katz] · [Kim, Lamport]".
   - **Bố cục:** cây ba mức, năm hàng trạng thái, hai dòng chữ, bốn phương án và lời giải khó vừa 720 px. Đề xuất cây chiếm khoảng 60% bề ngang bên trái; các hàng trạng thái thành một cột "nhật ký" bên phải, mỗi dòng mở đầu bằng tên thủ tục.

4. **`s02-03`: một mốc cho 400 khối.** Viết vế $b_r=400$ thành "$9\cdot4{,}1=36{,}9<44$ ms (QUÉT)". Mốc này khác mốc 4,4 ms đã bị bác, vì chỉ ra tìm nhị phân thắng quét có 7,1 ms. Đây là lý do mở `s02-04`.
   - Sửa bất biến thành "nếu $v$ có, khối chứa $v$ thuộc $[lo,hi]$".

5. **`s02-07`: cho kiểm điều kiện ngay trên trang.** Thêm cột "Cây $n=4$" vào bảng `Nút | Khác gốc | Gốc`: lá "2, 3 khóa", nút trong "3, 2 con", gốc "2 con". Số trong ô bảng không tính số đếm. Sinh viên làm được việc "kiểm từng điều kiện" mà không lật về `s02-06`.

6. **`s02-08`: nối CHỌN-CON với chỉ mục thưa.** Viết dòng dẫn "Ở mỗi nút trong, chọn con như chỉ mục thưa: khóa lớn nhất không vượt $v$; …". Câu này nối thuật toán phụ ở `s02-04` với thuật toán chính.

7. **`s02-10`: một dòng ứng dụng.** "Hệ quản trị tạo B+-Tree trên khóa chính, tra nó ở mỗi lần chèn để kiểm không trùng." (§1.3 của ghi chú.) Dòng này giải thích luôn giả thiết "$v$ chưa có" ở Đầu vào. Trang đang ở 34 trên 40, đủ chỗ nếu rút câu ý tưởng.

8. **`s02-15`: nối hai hàng của bảng.**
   - Hàng bộ nhớ ghi "421 nút trong: đủ nhỏ để giữ ở bộ đệm" để hàng 8,2 ms có lý do.
   - Ghi "$n=20$ (giả định của ví dụ)".
   - Ô "$h_i\le\lceil\log_{10}10\,000\rceil=4$: 5" đổi thành "$h_i\le4$, nên 5".

### C. Nhỏ, nhất quán

- **Mã trang:** `s02-17` đứng trước `s02-15` trong tệp và trong deck. Nên đánh lại mã theo thứ tự trình chiếu (cận chiều cao thành `s02-15`, chi phí điểm `s02-16`, khoảng `s02-17`) để `data-slide-id` tăng dần.
- **Thuật ngữ:** bảng thuật ngữ ở phần chung ghi "uniquifier" lần đầu ở `s02-13`, nhưng mặt trang không còn hàng đó. Sửa bảng thuật ngữ hoặc dời thuật ngữ sang ghi chú diễn giả.
- **`s02-09` lượt 4:** nhãn "a" có thể thêm phép so "≥ Einstein" (≤ 5 âm tiết), như ①② của Katz.
- **`s02-14`, hàng TẠO-GỐC-MỚI:** cột "Giữ" ghi "lá thêm 1 mức". Ghi "mọi lá cùng sâu thêm 1" thì rõ đó là tính cân bằng.

---

## Điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |
