# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Tổng kết", Bài 05 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-05/storyboard.md` tại `38d9d3b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach6-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 05: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 6 "Tổng kết", Bài 05 (bản sau chỉnh sửa vòng 2)

Trong báo cáo, `s06-xx` là viết tắt của `lec05-s06-xx`.

---

## Kể lại như sinh viên

*(Tôi chỉ đọc mục "Mặt trang", hình H17, H18 và phần mô tả fragment của `s06-00` … `s06-08`.)*

### 1. Ý đồ của phần này

Kho có $10^6$ tài liệu, tức $5\cdot10^{11}$ cặp, và tôi cần đo nhanh Jaccard của mọi cặp (`s06-01`, H17). So hai tập mã tốn tới $10^5$ phép so mỗi cặp, cả kho tới 579 ngày (1 ns mỗi phép so). So hai chữ ký $1\,024$ byte chỉ tốn 256 phép so, cả kho 1,48 ngày, và sai số không quá $1/32$. Phần tổng kết đi theo chuỗi tài liệu → tập shingle → tập mã → chữ ký (H18). Chữ ký có ba cách tính, mỗi cách sau sửa một giới hạn ghi trên mũi tên đỏ của cách trước. Cuối phần là cách xử lý tập rỗng và bài tập.

Những chỗ tôi chưa kể được:
- **Bài toán 1 đòi gì.** Hộp câu hỏi ghi "tập nào giữ Jaccard". Tôi không biết là giữ Jaccard của cái gì, vì tài liệu không phải tập. Tôi cũng không biết yêu cầu thật là "bản gần trùng có Jaccard cao". Chỗ này **không rút ra được từ trang chiếu** (`s06-01`). Dòng "thay một ký tự, Jaccard $\ge0{,}9996$" chỉ cho tôi đoán ra một chiều.
- **1,48 ngày là kết quả tốt hay là giới hạn.** Dòng "Mọi cặp chữ ký: 1,48 ngày." không có chữ "vẫn". Phải nhìn nhãn "Bài 06: cặp ứng viên" trên H17 tôi mới đoán được đó là giới hạn (`s06-01`).
- **Cận $1/32$ đúng cho cách tính chữ ký nào.** Dòng "$n=256$: độ lệch chuẩn $\le1/32$" không kèm điều kiện, nên tôi hiểu là mọi chữ ký đều đạt cận này, kể cả chữ ký theo nhóm. Điều kiện **không rút ra được từ trang chiếu** (`s06-01`).

### 2. Từng thuật toán

**TẠO-TẬP-SHINGLE** (`s06-02` … `s06-04`)
- *Ý tưởng:* trượt một cửa sổ dọc tài liệu, gom các đoạn cắt được thành một tập.
- *Từng bước:* đặt cửa sổ ở đầu, cắt đoạn, cho vào tập nếu chưa có, dịch sang phải. Bất biến "trước lượt $j$: cửa sổ $i<j$" vẫn thiếu vị ngữ. Tôi phải đoán nó nghĩa là "tập chứa đúng các đoạn của cửa sổ $i<j$, mỗi đoạn một bản" (`s06-04`).
- *Vì sao giải được:* thay một ký tự thì giao mất và hợp thêm không quá $k$ cửa sổ, nên Jaccard giảm ít.
- *Ví dụ:* nhãn "`abcdabd`, `abcxabd`: $3/7$" có trên H18. Vì sao $3/7$ đúng bằng cận ($\lvert A\rvert=5$, $k=2$) thì **không rút ra được từ trang chiếu** (`s06-02`). Tôi chỉ thấy một con số.
- $w$ là gì: tôi đoán là số chuỗi, nhờ nhãn "$\le w$ chuỗi". Quan hệ giữa $w$, $\ell$ và $k$ không có trên trang.

**TẠO-TẬP-MÃ** (cùng CHUẨN-HÓA-KHOẢNG-TRẮNG) (`s06-02`, `s06-03`)
- *Ý tưởng:* chuẩn hóa khoảng trắng rồi băm mỗi shingle thành một mã 4 byte.
- *Từng bước tôi kể theo H18:* lấy tập shingle, chuẩn hóa từng shingle, băm. **Cách kể này sai thứ tự.** Mũi tên TẠO-TẬP-MÃ đi từ hộp "tập shingle", nên tôi kể "cắt rồi chuẩn hóa". Đó chính là lỗi mà H27 ở `s03-06` cảnh báo. Thứ tự đúng (chuẩn hóa tài liệu trước, rồi mới cắt cửa sổ) **không rút ra được từ trang chiếu**, và hình còn dẫn tôi kể theo thứ tự sai (`s06-02`).
- *Vì sao giải được:* "giữ nếu đơn ánh", "$g$ đơn ánh trên $S\cup T$".
- *Khác cách trước:* giới hạn "gấp chín; ngắt dòng". H17 cho tôi kiểm được: $449\,928$ byte gần gấp chín $50\,000$. Ví dụ "$1/3$ thành $1$" giữa hai bản `ab␣ab` và `ab␣␣↵ab` đã đọc được.

**CHỮ-KÝ-HOÁN-VỊ** (cùng MINHASH, ƯỚC-LƯỢNG-JACCARD) (`s06-02` … `s06-05`)
- *Ý tưởng:* với mỗi hoán vị, ghi phần tử đầu tiên của tập theo thứ tự đó.
- *Từng bước:* duyệt theo hoán vị, bỏ qua phần tử không thuộc tập, ghi phần tử đầu tiên thuộc tập. Làm $n$ lần thì được chữ ký $n$ số.
- *Ước lượng tính thế nào* (tỷ lệ tọa độ trùng): vẫn **không rút ra được trực tiếp** (`s06-02`, `s06-03`). Tôi suy ngược từ "256 phép so" mỗi cặp (H17) và từ hàng "toàn $+\infty$ → $1$" (`s06-05`).
- *Vì sao giải được:* nhờ nhãn "80/120 hoán vị trùng" và "$S_1,S_4$: $2/3$", tôi kể được: trong 120 hoán vị có 80 hoán vị cho cùng phần tử đầu, đúng bằng Jaccard. Đây là tiến bộ so với vòng trước. Còn vì sao "đầu hợp thuộc giao" cho ra xác suất giao/hợp (mỗi phần tử của hợp đều có thể đứng đầu như nhau) thì **không rút ra được từ trang chiếu** (`s06-02`, `s06-03`).
- *Giới hạn "lưu hoán vị":* tôi không biết vì sao lưu hoán vị lại là vấn đề, vì trang không có số nào như $1{,}7\cdot10^{10}$ byte. Chỗ này **không rút ra được từ trang chiếu** (`s06-02`).

**TÍNH-CHỮ-KÝ** (cùng CẬP-NHẬT-HÀNG) (`s06-02` … `s06-04`)
- *Ý tưởng:* quét từng hàng một lần, mỗi ô giữ giá trị băm nhỏ nhất.
- *Từng bước:* mọi ô bắt đầu là $+\infty$ (tôi suy ra từ `s06-05`). Với mỗi hàng, tính $n$ giá trị băm, rồi ở mỗi cột có ô 1 tại hàng đó, giữ giá trị nhỏ hơn.
- Hàng, cột, ô 1 là gì: dòng "$R$ mã, $R'$ hàng có ô 1" gợi rằng hàng là mã. Cột là tài liệu và ô 1 nghĩa là "mã thuộc tài liệu" thì **không rút ra được từ trang chiếu** (`s06-04`).
- *Vì sao giải được:* nhãn "$f_1,f_2$ cho đúng $\pi_1,\pi_2$" và "như hoán vị đều" cho tôi kể được rằng hàm băm thay được hoán vị. Còn $\gcd(\alpha,R)=1$ thì $\alpha$, $R$ và hàm $(\alpha r+\beta)\bmod R$ **không rút ra được từ trang chiếu** (`s06-03`).
- *Khác cách trước:* không lưu hoán vị, chỉ một lượt đọc. Tôi kể được.

**TÍNH-CHỮ-KÝ-THEO-NHÓM** (cùng ƯỚC-LƯỢNG-BỎ-VÔ-CỰC) (`s06-02` … `s06-05`)
- *Ý tưởng:* chỉ một hàm băm, chia hàng thành $n$ nhóm, mỗi nhóm cho một tọa độ. Nhờ bản thu nhỏ của H16 (tám hàng, hai khối, mỗi khối nối tới một ô), **lần này tôi kể được**.
- *Từng bước:* băm mỗi hàng một lần, tìm nhóm của hàng, cập nhật giá trị nhỏ nhất của tọa độ ứng với nhóm đó. Nhóm nào không có phần tử thì ô giữ $\infty$.
- *Vì sao phải bỏ $\infty$:* hàng 4 của `s06-05` cho thấy $(\infty,0)$ và $(\infty,6)$ cho ước lượng $1/2$, trong khi SIM bằng $0$. Bỏ hai ô $\infty$ thì ra $0$. **Tôi kể được.**
- *"Theo mã: lệch", "theo giá trị: đúng":* tôi không biết "theo giá trị" là chia theo giá trị gì. Ô $\lfloor f(r)/m\rfloor$ ở `s06-03` dùng $m$, mà $m$ chưa được định nghĩa. Vì sao chia theo mã lại lệch ("kỳ vọng $1/6$, SIM $1/5$") **không rút ra được từ trang chiếu** (`s06-02`, `s06-03`). Tôi chỉ thấy là có lệch.
- *Khác cách trước:* hai số hạng đóng khung $nR'+nL$ và $R'+L$ cho thấy $n$ biến mất. Tôi kể được.

### 3. Từng công thức chính

| Công thức | Kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $\mathrm{SIM}\ge\frac{\lvert A\rvert-k}{\lvert A\rvert+k}$ (`s06-03`) | tử số: giao mất tối đa $k$; mẫu số: hợp thêm tối đa $k$; $\lvert A\rvert$ là cỡ tập shingle (nhãn trên H17); $k$ là độ dài, suy từ "7 ký tự, ít hơn $k=9$" (`s06-05`) | không có dòng thay số $49\,983/50\,001$; không nối với $3/7$ của H18 |
| $\mathbb E\widehat s=s$, độ lệch chuẩn $\le\frac1{2\sqrt n}$ (`s06-01`, `s06-03`) | $\widehat s$ là ước lượng, $s$ là Jaccard, $n$ là số tọa độ ("$n$ số" trên H18); $n=256$ cho $1/32$ | $\widehat s$ là tỷ lệ tọa độ trùng; cận chỉ đúng khi hoán vị đều và độc lập (`s06-01`) |
| xác suất trùng bằng giao/hợp ($x/(x+y)$) | chỉ dạng số: $80/120=2/3$ | công thức và ba loại hàng không có ở mạch 6 |
| $\gcd(\alpha,R)=1$ (`s06-03`) | — | $\alpha$, $R$, hàm affine |
| $\lfloor f(r)/m\rfloor$ (`s06-03`) | — | $m$ là độ rộng nhóm |
| $O(1+wk)$, $O(w^2k)$, $O(\ell+w^*k)$, $\le4w^*$ (`s06-04`) | có kỳ vọng và xấu nhất; $\ell$, $w$ có trên H18 | $w^*$ là gì |
| từ $nC$ tới $nRC$; $nR+nC$ (`s06-04`) | đi từ trường hợp tốt nhất tới xấu nhất (tôi đoán) | chữ "tốt nhất"/"xấu nhất" không có trên trang |
| $nC+nR'+nL$ và $nC+R'+L$ (`s06-04`) | $C$, $R'$, $L$ có ký hiệu; $nR'$ ứng với mũi tên "$n$ băm mỗi hàng" | số hạng nào ứng với bước nào (khởi tạo, băm hàng, so ô 1) |

**Kết luận phần kể lại.** So với vòng trước, tôi đã kể được cơ chế chia nhóm, lý do bỏ $\infty$, nghĩa của $80/120$ và cả bốn giới hạn. Còn bốn chỗ hổng:
- bài toán 1 (`s06-01`);
- thứ tự "chuẩn hóa rồi mới cắt": hình hiện dẫn sai (`s06-02`);
- nghĩa của $\alpha$, $R$, $m$, $w^*$, hàng, cột, ô 1 và $\widehat s$;
- lý do cho xác suất giao/hợp.

---

## Đối chiếu với nhận xét trước

| Đề xuất vòng trước | Trạng thái | Đánh giá |
|---|---|---|
| `s06-00` lead mới | **Làm tốt** | đúng nguyên văn đề xuất |
| `s06-01` hộp câu hỏi hai vế, có "bản gần trùng" | **Một phần** | hai vế gộp thành "tập nào giữ Jaccard, đo nhanh mọi cặp?", mất chữ "bản gần trùng", nên bài toán 1 vẫn không được hỏi |
| `s06-01` "Tập 9-shingle, mã 4 byte: thay…" | **Một phần** | đã đổi "sửa" thành "thay", nhưng chủ ngữ là "Tập mã". Cận thật ra thuộc tập shingle; tập mã chỉ giữ cận khi $g$ đơn ánh |
| H17: "$\lvert A\rvert=49\,992$", "1 ns mỗi phép so" | **Làm tốt** | |
| `s06-01` rút dòng cận và dòng cuối | **Làm, nhưng gây hệ quả** | bỏ "TÍNH-CHỮ-KÝ" làm cận $1/32$ thành vô điều kiện. Giả thiết có chuyển sang `s06-03` (mục dưới) nhưng chưa đủ |
| H18: kích thước dưới hộp | **Một phần** | có "$\ell$ ký tự", "$\le w$ chuỗi", "$n$ số", nhưng thiếu "$k$ ký tự", nên $k$ không được định nghĩa |
| H18: tên thủ tục con ("gọi …") | **Làm tốt** | sửa xong lệch 6 của vòng trước |
| H18: nhánh theo nhóm, "$n$ nhóm hàng", H16 thu nhỏ có ô $\infty$ | **Làm tốt** | sửa xong lệch 5, là chỗ hổng lớn nhất của vòng trước |
| H18: tách dải bảo đảm theo nhánh | **Làm, khá** | hết mâu thuẫn ở nhánh theo nhóm. Nhãn "Jaccard trên tập" của TẠO-TẬP-SHINGLE rỗng nghĩa (xem dưới) |
| H18: mũi tên đỏ thứ tư, ngoặc "bài toán 1/2" | **Làm tốt** | |
| H18: số ví dụ đặt dưới mũi tên | **Làm tốt** | đúng nhãn đề xuất, có "kỳ vọng $1/6$" |
| H18: đổi thứ tự fragment, thêm lớp 3 | **Làm tốt** | câu hỏi không còn bị lộ đáp án |
| `s06-02` dòng "Ký hiệu:" hàng, cột, ô 1 (tùy chọn) | **Chưa làm** | vẫn là chỗ "không rút ra được" |
| `s06-03` ô TẠO-TẬP-SHINGLE | **Làm, khá** | đọc được, nhưng thiếu nhãn "tính chất" (chấp nhận) |
| `s06-03` ô TÍNH-CHỮ-KÝ: thêm "độc lập" và hàm affine | **Một phần** | vẫn "$f_i$ như hoán vị đều; $\gcd(\alpha,R)=1$": thiếu "độc lập", $\alpha$ đứng trơ |
| `s06-03` ô theo nhóm | **Một phần** | Bảo đảm đã đúng. "Vì sao đúng" vẫn là "Jaccard từng nhóm; $f$ đều; bỏ $+\infty$", không đọc thành câu, và $m$ chưa định nghĩa |
| `s06-03` bỏ "bền với khoảng trắng" | **Làm** | |
| `s06-04` dòng Ký hiệu thêm $n$, $w^*$ | **Chưa làm** | dòng Ký hiệu không đổi |
| `s06-04` rút bất biến, đóng khung số hạng, "xấu nhất" | **Làm tốt** | nối được mũi tên đỏ với số hạng chi phí |
| `s06-05` hai lượt mỗi hàng, hàng nhóm rỗng, rút câu "Giá sốc" | **Làm tốt** | hàng 4 giải đúng chỗ khó nhất của vòng trước |
| `s06-05` vế "nhóm rỗng cũng cho $\infty$" trong Lời giải | **Làm** | "sai ở hai tập rỗng và nhóm rỗng" |
| `s06-06` câu 3 | **Làm** | gọi tên "bốn tập đặc trưng" |
| `s06-06` câu 4: "hai cách", "kết quả nào bảo đảm" | **Một phần** | "Quét hàng: chi phí theo $n$ và điều kiện không chệch?" không nói là so hai cách |
| `s06-06` câu 1 "Thay" | **Làm** | |
| `storyboard-chung.md`: 27 tệp lớp, H18 ba lớp | **Một phần** | mục 5 và mục 0.11 đã sửa. Mục 2 dòng "Fragment ngoài trang ▶" vẫn ghi "`s06-02` (hai lớp H18 và lời giải)". Bảng mạch hàng 6 vẫn ghi "hai bảng tổng kết" |

**Việc giữ sổ.** Trường "Quyết định" của mọi trang vẫn chỉ ghi "vòng 1". Trường này ở `s06-01` còn ghi "gắn cận với TÍNH-CHỮ-KÝ", trái với mặt trang hiện tại. Nên ghi thêm thay đổi của vòng 2. Storyboard mạch 6 cũng không có tóm tắt ghi chú diễn giả, nên tôi không kiểm được hai việc mà vòng trước giao cho ghi chú diễn giả: lời giải `s06-06` và câu "khởi tạo $+\infty$, không phải $0$" ở `s06-05`.

---

## Kiểm trình tự NT-DSFA-14 ở mạch Tổng kết

Mạch 6 tóm lại hai bài toán. Tôi kiểm xem mỗi bước của trình tự có dấu vết trên mặt trang không, và có bước nào bị đảo không.

| Bước | Bài toán 1 | Bài toán 2 | Lệch |
|---|---|---|---|
| Bài toán | `s06-01`: chỉ có "giữ Jaccard" | `s06-01`: đủ, có số | **lệch 1**: bài toán 1 chưa nêu yêu cầu "gần trùng → Jaccard cao" |
| Ví dụ | H18 lớp 2: $3/7$ | H17, H18: $2/3$, 80/120 | đạt |
| Ứng dụng | không nhắc lại (đúng quy tắc) | không nhắc lại | đạt; `s06-08` chỉ là nguồn |
| Tính chất | `s06-03`: cận $\frac{\lvert A\rvert-k}{\lvert A\rvert+k}$ | **vắng** $x/(x+y)$, ba loại hàng | **lệch 2** |
| Ý tưởng | H18 "trượt cửa sổ", "chuẩn hóa, băm" | "phần tử đầu", "quét hàng", "một hàm băm, $n$ nhóm hàng" | đạt |
| Mã giả | tên thủ tục và thủ tục con trên H18 | như bên trái | đạt ở mức tổng kết |
| Cài đặt | **H18 vẽ TẠO-TẬP-MÃ đi từ tập shingle**, trái điểm cài đặt "chuẩn hóa trước khi cắt" (`s03-06`) | "khởi tạo $+\infty$" chỉ suy ra được | **lệch 3** (mới phát hiện) |
| Đánh giá | `s06-04`: bất biến thiếu vị ngữ | bất biến, chi phí, bộ nhớ; "cố định" | **lệch 4** (nhỏ): bất biến TẠO-TẬP-SHINGLE không đọc thành câu; "tốt nhất/xấu nhất" của CHỮ-KÝ-HOÁN-VỊ không gọi tên; "cách giữ" bất biến không có (chấp nhận ở tổng kết) |
| Cải tiến | mũi tên đỏ "gấp chín; ngắt dòng" | ba nhánh, ba mũi tên đỏ | **lệch 5** (nhỏ): `s06-02` hứa "giới hạn có số" nhưng "lưu hoán vị" và "$n$ băm mỗi hàng" không có số |
| Bài tập | `s06-05` … `s06-07` | | đạt |

Thứ tự trang (vấn đề → bản đồ → bảo đảm → bất biến và chi phí → bài tập) đúng. Ngân sách trang: không đề xuất nào dưới đây thêm trang. Mạch 6 giữ 9 trang, phần giảng giữ 72.

---

## Đề xuất theo trang

### `s06-02`: sửa H18 để hình kể đúng thứ tự và tự định nghĩa ký hiệu (sửa trước)

1. **Đổi chỗ mũi tên TẠO-TẬP-MÃ (sửa lệch 3).** Đề xuất một ngữ pháp hình chung: "cải tiến là một nhánh song song thay cho nhánh cũ; mũi tên đỏ đi từ nhánh cũ sang nhánh mới".
   - Hàng trên: "tài liệu" → TẠO-TẬP-SHINGLE → "tập shingle" (viền đứt, "mạch 2").
   - Hàng dưới: "tài liệu" → TẠO-TẬP-MÃ → "tập mã". Nhãn mũi tên là "chuẩn hóa, cắt, băm", dòng nhỏ "gọi CHUẨN-HÓA-KHOẢNG-TRẮNG".
   - Mũi tên đỏ đi xuống từ hộp "tập shingle" sang mũi tên TẠO-TẬP-MÃ, nhãn "gấp chín; ngắt dòng".
   - Ba nhánh chữ ký đã theo đúng ngữ pháp này (xếp dọc, mũi tên đỏ đi xuống), nên cả hình đọc theo một quy tắc.
   - Có thể thêm một nhãn đỏ nhỏ trên nhánh dưới: "chuẩn hóa trước" (4 âm tiết). Nhãn này là điểm cài đặt duy nhất của mạch 6 trên mặt trang.
2. **Định nghĩa ký hiệu bằng nhãn hình.** Nhãn hình không tính vào số đếm nên không tốn chỗ trên trang.
   - "$\le w$ chuỗi" đổi thành hai nhãn: "$w$ cửa sổ", "dài $k$ ký tự".
   - Cạnh hộp "tập mã", thêm biểu tượng lưới $3\times2$ với hai nhãn "hàng: một mã", "cột: tài liệu" và một ô tô đậm nhãn "ô 1: mã thuộc".
   - Trên bản thu nhỏ H16, thêm nhãn "$m$ hàng mỗi nhóm".
   - Ba nhãn này lấp được các chỗ "không rút ra được" ở `s06-03` và `s06-04` mà không đụng trần 58/60 và 57/60 của hai trang đó.
3. **Lớp 1, nhánh TẠO-TẬP-SHINGLE.** Đổi "Jaccard trên tập" (không nói bảo đảm gì) thành "$\le k$ cửa sổ đổi".
4. **Lớp 1, nhánh CHỮ-KÝ-HOÁN-VỊ.** Thêm nhãn "$\widehat s$: tỷ lệ ô trùng". Đây là định nghĩa của ước lượng, hiện không có ở trang nào của mạch 6.
5. **Lớp 2, nối ví dụ với công thức.**
   - TẠO-TẬP-SHINGLE: "`abcdabd`, `abcxabd`: $3/7$" thêm "$\lvert A\rvert=5$, $k=2$" và "đúng bằng cận". Cận $(5-2)/(5+2)=3/7$ đạt dấu bằng, nên sinh viên thấy công thức của `s06-03` chạy trên ví dụ của chính họ.
   - CHỮ-KÝ-HOÁN-VỊ: "$S_1,S_4$: $2/3$" đổi thành "$S_1,S_4$: giao 2, hợp 3". Cùng với "80/120 hoán vị trùng" và "đầu hợp thuộc giao", nhãn này cho sinh viên kể lại được $x/(x+y)$ bằng số (sửa lệch 2 ở mức tối thiểu).
   - THEO-NHÓM: "theo mã: lệch" đổi thành "theo mã: có thể lệch" (5 âm tiết), khớp `s06-03`.
6. **Lớp 3, giới hạn có số (sửa lệch 5).** Đổi "lưu hoán vị" thành "$1{,}7\cdot10^{10}$ byte/hoán vị", và "$n$ băm mỗi hàng" thành "$1{,}1\cdot10^{12}$ phép băm". Cả hai số đều có trong ghi chú (§4 câu cuối, §5.4).
7. **Dòng "Lời giải:".** Câu hiện tại ("mỗi mũi tên đỏ là giới hạn của bước trước; bước sau sửa nó") chỉ là cách đọc hình. Đề xuất nêu quy luật mà hình cho thấy:
   - "**Lời giải:** mỗi bước sau bỏ chi phí trên mũi tên đỏ, đổi lại một giả thiết mới: $g$ đơn ánh, hoán vị đều, hàm như hoán vị đều, chia theo giá trị băm."
   - Câu này khớp từ khóa "giả thiết" của `s06-00` và đầu ra "giả thiết không được bỏ" của bảng mạch. Số đếm khoảng 25 + 12, dưới trần 60.
8. **Mật độ hình.** Với các nhãn trên, H18 có khoảng 50 `<text>`.
   - Đề xuất lưới ba cột: bài toán 1 bên trái, ba nhánh bài toán 2 xếp dọc bên phải, dải bảo đảm và số ví dụ đặt ngay dưới từng nhánh.
   - Bản thu nhỏ H16 rút còn hai khối bốn hàng, hai ô chữ ký, không ghi số trong ô.
   - Người vẽ hình kiểm cỡ chữ ≥ 18 px ở 1280 × 720. Nếu không vừa, bỏ các dòng "gọi …" ở hai nhánh TÍNH-CHỮ-KÝ trước, vì `s06-04` đã gọi tên MINHASH.

### `s06-01`: hỏi đủ bài toán 1, gắn điều kiện cho cận

Đổi tiêu đề thành "Tổng kết: vấn đề trung tâm" để được trần 60 (vòng trước đã nêu cách này làm phương án dự phòng; giờ cần dùng, vì trang đang 29/30). Mặt trang:
- "**Câu hỏi:** tập nào cho bản gần trùng Jaccard gần 1? Đo nhanh Jaccard mọi cặp thế nào?"
- "Tập 9-shingle: thay một ký tự, Jaccard $\ge0{,}9996$; tập mã giữ nguyên nếu $g$ đơn ánh."
- "$n=256$ hoán vị đều: độ lệch chuẩn $\le1/32$; theo nhóm: không chệch, chưa có cận." (Tình huống 05.1 ghi rõ cận của Hệ quả 05.19 không áp dụng cho cách theo nhóm.)
- "Mọi cặp chữ ký vẫn 1,48 ngày."

Tổng khoảng 48, dưới trần 60. H17 giữ nguyên.

### `s06-03`: ba ô

- Ô "Vì sao đúng" của TÍNH-CHỮ-KÝ: "$f_i$ như hoán vị đều, độc lập; $(\alpha r+\beta)\bmod R$ song ánh khi $\gcd(\alpha,R)=1$".
- Ô "Bảo đảm" của theo nhóm: đổi "theo $\lfloor f(r)/m\rfloor$" thành "theo giá trị băm" (bỏ $m$ và phép lấy phần nguyên, khớp H18).
- Ô "Vì sao đúng" của theo nhóm: "mỗi nhóm như MinHash riêng; $f$ đều; bỏ ô $+\infty$".
- Số chữ thêm ở ô đầu được bù bằng số chữ bớt ở ô thứ hai. Người viết deck đo lại (58/60).

### `s06-04`: bỏ $w^*$, gọi tên trường hợp

- Thay $w^*$ bằng $w$ ở hàng TẠO-TẬP-MÃ: "$O(\ell+wk)$ kỳ vọng", "$\le4w$ byte". Tóm tắt chương và §3.3 của ghi chú đều viết như vậy, và $w^*\le w$. Như vậy không cần định nghĩa thêm ký hiệu.
- Hàng CHỮ-KÝ-HOÁN-VỊ: "$nC$ tốt nhất; $nRC$ xấu nhất", để khớp "Việc của sinh viên".
- Bất biến TẠO-TẬP-SHINGLE: "đã có đúng cửa sổ $i<j$". Thêm một từ là đủ thành câu.
- Dòng Ký hiệu: "$R$ mã" đổi thành "$R$ hàng" (hàng là mã đã có trên H18).
- Người viết deck đo lại (57/60). Nếu vượt, rút "như trên" thành "như trên".

### `s06-05`: hàng 3 cho đủ kết quả của hai hàm

- Ô "Cặp" của hàng 3: "“Mua ngay”, “Giá sốc”" (Tình huống 05.2), vì hai tập rỗng cần hai mẩu tin. Dòng trên bảng đổi thành "“Giá sốc”, “Mua ngay”: $\ell<k=9$." (bớt khoảng 3 từ).
- Ô $\widehat s$ của hàng 3: "$1$; bỏ: không xác định", cho khớp hàng 4 ("$1/2$; bỏ: $0$").
- Lời giải: "**Lời giải:** sai ở hàng 3, 4; ƯỚC-LƯỢNG-BỎ-VÔ-CỰC sửa cả hai." Phần chữ bớt đi bù cho chữ thêm vào. Trang đang 60/60, nên người viết deck đo lại.

### `s06-06`

- Câu 4: "Hai cách quét hàng: chi phí theo $n$; kết quả nào bảo đảm kỳ vọng $s$?" Muốn giữ 40/40 thì rút dòng mở đầu thành "**Câu hỏi:** nêu kết quả đã dùng."

### `storyboard-chung.md` và trường "Quyết định"

- Mục 2, dòng "Fragment ngoài trang ▶": "hai lớp H18" đổi thành "ba lớp H18".
- Bảng mạch hàng 6: "hai bảng tổng kết" đổi thành "bản đồ H18 và một bảng tổng kết".
- Ghi thay đổi vòng 2 vào trường "Quyết định" của `s06-01` … `s06-06`, và bỏ câu "gắn cận với TÍNH-CHỮ-KÝ" ở `s06-01`.

### `s06-00`, `s06-07`, `s06-08`

Giữ nguyên.

---

## Chấm điểm

So với vòng trước có bốn tiến bộ rõ: H18 đã cho kể lại được cơ chế chia nhóm và cả bốn giới hạn, hàng nhóm rỗng ở `s06-05` đã giải được lý do bỏ $\infty$, $80/120$ đã có nghĩa, và hai số hạng đóng khung ở `s06-04` nối được với mũi tên đỏ.

Ba tiêu chí có ngưỡng vẫn dưới 9, vì phần Kể lại còn chỗ "không rút ra được":
- **Ý đồ của mạch:** bài toán 1 chưa được hỏi đủ, cận $1/32$ không kèm điều kiện (`s06-01`).
- **Hiểu trực quan thuật toán:** H18 dẫn sinh viên kể TẠO-TẬP-MÃ sai thứ tự; $\widehat s$ chưa được định nghĩa; "theo giá trị" chưa rõ (`s06-02`, `s06-03`).
- **Liên kết ví dụ–toán:** ý 3 chưa đủ: thiếu $\alpha$, $R$, $m$, $w^*$, hàng/cột/ô 1, xác suất giao/hợp, và cận $3/7$ chưa nối với công thức.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |
