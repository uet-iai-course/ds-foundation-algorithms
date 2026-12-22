# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Băm tĩnh và băm mở rộng", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `e1f7819` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach3-gd3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Băm tĩnh và băm mở rộng", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc xong bản storyboard mạch 3, nhận xét lần trước, phần chung và §3 của ghi chú. Dưới đây là báo cáo.

# Rà soát lần 2: storyboard mạch 3 "Băm tĩnh và băm mở rộng" (Bài 12)

Mã trang viết gọn theo storyboard: `s03-02` là `lec12-s03-02`.

**Tóm tắt.** Bản sửa đã làm phần lớn các đề xuất về hình và listing: dải bit, tổng chữ số, "2 mục", "Dừng:", "Trực quan.", bảng bất biến và bài tập băm mở rộng. Có hai chỗ lùi lại:
- Câu "100 000 bản ghi … 9 khối" và số $2\cdot400$ đã xuống ghi chú diễn giả. Vì vậy mặt trang không còn câu nào nói **vì sao** cần băm mở rộng.
- Câu nói nghĩa của $g_j$ ("số bit đầu chung") đã bị bỏ khỏi `s03-04`, nên $g_j$ chỉ còn là một cái tên cho tới `s03-09`.

Phần chạy tay của băm mở rộng tốt. Các chỗ còn thiếu tập trung ở số liệu của băm tĩnh (`s03-02`) và ở đánh giá phép chèn (`s03-10`).

---

## Kể lại như sinh viên

*Chỉ dựa vào mục "Mặt trang" và hình dự kiến của `s03-00` … `s03-11`.*

### 1. Ý đồ của phần này

Với một khóa, B+-Tree phải đọc $h_i+1$ khối. Băm tính thẳng ra thùng chứa khóa, nên chỉ đọc 1 khối nếu thùng chưa tràn (`s03-01`). Băm tĩnh có số thùng **cố định**. Thùng nào đầy thì nối thêm thùng tràn, và mỗi thùng tràn làm lần tra đọc thêm một khối (`s03-02`). Băm mở rộng tách riêng thùng đầy thay vì băm lại cả tệp (`s03-00`, `s03-03`). Mạch khép lại ở giới hạn chung của cả hai cách băm: không có "thùng kế theo thứ tự khóa", nên truy vấn khoảng phải đọc cả 480 thùng, mất 52 ms, chậm hơn 44 ms (`s03-10`).

Những chỗ chưa kể được:
- **Vì sao số thùng cố định lại là vấn đề.** Mặt trang chỉ in đậm "cố định" mà không nói tệp lớn lên thì sao: chuỗi tràn dài ra, phải đổi $n_B$, và đổi $n_B$ nghĩa là băm lại. Ví dụ "100 000 bản ghi, chuỗi 9 khối" đã xuống ghi chú diễn giả. **Không rút ra được từ trang chiếu (`s03-02`, `s03-03`).**
- **Băm lại đắt tới mức nào so với tách một thùng.** `s03-03` chỉ ghi "đọc, ghi mọi khối", không có số và không có gì để so. Sinh viên phải tự ghép với dòng "TÁCH-THÙNG: 2 ghi" ở `s03-10`, cách đó bảy trang. **Không rút ra được từ trang chiếu tại chỗ cần nó (`s03-03`).**
- 44 ms là chi phí gì. **Không rút ra được từ trang chiếu (`s03-10`).** Sinh viên phải nhớ lại từ `s01-06`.

### 2. Từng phương pháp

**Băm tĩnh** (`s03-01`, `s03-02`)
- *Ý tưởng:* dùng hàm $h$ tính ra số thùng của khóa, rồi chỉ đọc thùng đó.
- *Các bước:*
  - Tra: tính $h(v)$, đọc thùng, đi hết chuỗi tràn và lấy mọi bản ghi khớp.
  - Chèn: tính $h(v)$, đi tới khối cuối của chuỗi. Khối cuối còn chỗ thì đặt vào đó, hết chỗ thì nối thêm một thùng tràn.
  - Hình chạy tay giúp kể được cả hai thủ tục: 22222 đọc 1 khối, 98345 đọc 2 khối.
- *Vì sao giải được vấn đề:* khi không tràn chỉ đọc 1 khối thay cho $h_i+1$ khối. Nhưng trang không cho số cụ thể (5 khối của `takes`), dù mục Mục đích của `s03-01` hứa "bằng một số".
- *Khác B+-Tree ở đâu:* không đi từ gốc xuống lá. Đổi lại, thùng có thể tràn.
- **Chưa kể được:**
  - Vì sao thùng 5 tràn trong khi thùng 4 rỗng, tức hàm băm phân phối **lệch**. Hình ghi "thùng 4 rỗng" mà không gọi tên hiện tượng. **Không rút ra được từ trang chiếu (`s03-02`).**
  - Khi nào xảy ra trường hợp xấu nhất $\lceil n_r/f_r\rceil$ ("mọi khóa vào một thùng"). **Không rút ra được từ trang chiếu (`s03-02`).**

**TRA-BẢNG** (`s03-04`): lấy $g$ bit đầu của giá trị băm làm chỉ số mục, rồi trả về thùng mà mục đó trỏ tới. Lượt tra Wu ("10" của Finance 1010) cho kể lại trọn vẹn.

**Băm mở rộng** (`s03-03` … `s03-07`)
- *Ý tưởng:* chọn thùng bằng vài bit đầu của giá trị băm. Thùng đầy thì dùng thêm một bit để chia đôi riêng thùng đó.
- *Các bước,* kể theo `s03-05` và hai trang chạy tay:
  1. Tra bảng ra thùng.
  2. Thùng còn chỗ thì chèn vào rồi dừng.
  3. Nếu mọi bản ghi trong thùng cùng giá trị băm với bản ghi mới, hoặc độ sâu của thùng đã là 32, thì nối thùng tràn rồi dừng.
  4. Nếu độ sâu của thùng bằng độ sâu của bảng thì nhân đôi bảng, mỗi mục thành hai mục cùng trỏ thùng cũ.
  5. Tách thùng: nửa sau các mục chuyển sang thùng mới, bản ghi có bit kế tiếp bằng 1 chuyển theo.
  6. Thử lại từ bước 1.

  Dòng "Dừng:" cho biết vòng lặp chắc chắn dừng.
- *Vì sao giải được vấn đề:* mỗi lần chỉ tách một thùng, còn nhân đôi bảng chỉ là chép con trỏ (`s03-08`, `s03-10`).
- *Khác băm tĩnh ở đâu:* số thùng tăng dần theo dữ liệu, và có thêm một bảng địa chỉ nằm trong bộ nhớ.
- **Chưa kể được:**
  - **Độ sâu cục bộ $g_j$ đo cái gì.** `s03-04` chỉ gọi tên nó. Câu "thùng $j$ có $g_j$ bit chung" xuất hiện lần đầu ở `s03-09` dưới nhãn "**Nhắc lại**", tức nhắc lại một điều chưa từng nói. **Không rút ra được từ trang chiếu (`s03-04`).**
  - **Vì sao số mục trỏ tới một thùng quyết định nhân đôi hay không.** "Trực quan." ở `s03-05` nêu đúng kết luận ($g_j=g$ thì chỉ một mục), nhưng quan hệ "số mục $=2^{g-g_j}$" mãi tới `s03-09` mới có. Ở `s03-05`, sinh viên chỉ có thể học thuộc quy tắc. *Kể được một phần.*
  - **Vì sao cùng giá trị băm thì phải nối thùng tràn** (thêm bit nào thì các bản ghi đó vẫn trùng nhau). Nhãn "cùng giá trị băm" ở `s03-07` nêu hiện tượng nhưng không nêu lý do. **Không rút ra được từ trang chiếu (`s03-05`, `s03-07`).**
  - **Vì sao khi tách, chuỗi tràn đi nguyên khối theo bản ghi.** Lý do nằm ở vế sau của (I3): có chuỗi tràn thì thùng đầy và mọi bản ghi chung một giá trị băm. Vế này không có trên trang nào. **Không rút ra được từ trang chiếu (`s03-05`, `s03-09`).**
  - **Vì sao các mục trỏ tới một thùng nằm liền nhau.** Listing `s03-05` dùng điều này ("$2^{g-g_j}$ mục liên tiếp"), nhưng phải tới `s03-09` mới có lý do. Câu "Bit sau tiền tố không đổi thùng" ở đó cũng khó hiểu.

### 3. Từng công thức chính

| Công thức | Kể lại bằng lời | Trang |
|---|---|---|
| $(1+c)(t_S+t_T)$ | đọc thùng chính và $c$ thùng tràn, mỗi khối một lần định vị và một lần truyền. Kể được nhờ đã quen $(h_i+1)(t_S+t_T)$ | `s03-02` |
| $1\le1+c\le\lceil n_r/f_r\rceil$ | vế trái: không tràn. Vế phải: **không rút ra được từ trang chiếu** vì sao chuỗi dài nhất là $\lceil n_r/f_r\rceil$ (mọi bản ghi dồn vào một chuỗi) | `s03-02` |
| $f_r/(1+d)=10\,000/480\approx20{,}8<25$ | **không rút ra được từ trang chiếu**: $d$ (hệ số dự phòng) không được định nghĩa. Không có $n_B=(n_r/f_r)(1+d)=400\cdot1{,}2=480$ nên không biết 480 từ đâu ra và vì sao hai vế bằng nhau. Trang cũng không nói 25 là $f_r$ của `takes`. **Bản trước còn có "$400\cdot1{,}2$", bản này mất luôn** | `s03-02` |
| $2^{g}$ mục; $2^{g-g_j}$ mục trỏ tới thùng $j$ | mỗi bit $g$ hơn $g_j$ làm số mục trỏ tới thùng nhân đôi. [Mozart] được 1, 2, 4 mục. Kể được, nhưng chỉ từ `s03-09` | `s03-04`, `s03-09` |
| bảng `Bước \| Khối \| Bộ nhớ` | mỗi thủ tục tốn bao nhiêu khối. Kể được. Ô "$\le f_r$ bản ghi" nằm ở cột **Bộ nhớ**, nhưng thật ra đó là số bản ghi phải băm lại, nên dễ đọc sai. Chi phí của **cả một lần chèn** (tốt nhất, xấu nhất, số lần thử lại) thì **không rút ra được từ trang chiếu** | `s03-10` |
| $4+480\cdot0{,}1=52>44$ ms | 4 là một lần định vị, $480\cdot0{,}1$ là truyền 480 thùng. **Không rút ra được từ trang chiếu**: vì sao chỉ một lần định vị (480 thùng liền nhau), và 44 ms là chi phí quét cả bảng | `s03-10` |

---

## Các đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất | Trạng thái | Đánh giá |
|---|---|---|
| A1 `s03-04`: "Trực quan." về $g_j$ | **đã làm, chuyển sang `s03-05`** | đặt cạnh nhánh `nếu gⱼ = g` là hợp lý. Nhưng lý do $2^{g-g_j}$ vẫn chưa có ở đó (xem D2) |
| A1: "2 mục" dưới thùng, "32 bit", chú thích trạng thái hình | **đã làm tốt** | chú thích "sau nhân đôi, khi chèn Einstein" và lượt TRA-BẢNG(Wu) biến `s03-04` thành trang chạy tay ngay sau listing, đúng bước 6 |
| A1: câu "số bit đầu chung" (nghĩa của $g_j$) | **bị bỏ** | đây là lỗ hổng lớn nhất của phần băm mở rộng (D1) |
| A2 `s03-05`: dòng "Dừng:" | **đã làm tốt** | |
| A2: lý do của luật dừng | **chưa làm** | chú thích vẫn chỉ là "▷ kiểm luật dừng" |
| A3 `s03-02`: tổng chữ số dưới mã | **đã làm tốt** | |
| A3: ba trường hợp tốt nhất, xấu nhất, kỳ vọng | **làm một nửa** | có bất đẳng thức và $f_r/(1+d)$, nhưng không chữ nào nói trường hợp nào, và $d$, 480 thiếu căn cứ (D3) |
| A3: nhãn "lệch", hình 9 khối, thay số $n_B$ | **chưa làm hoặc lùi lại** | ví dụ 9 khối xuống ghi chú diễn giả. Đó lại là động cơ của cả cải tiến 2 |
| A4 `s03-03`: dải bit, tên khoa, `dept_name`, tên bước chữ xám, thuật ngữ | **đã làm tốt** | dải bit dùng lại qua `s03-04` … `s03-07` là điểm mạnh nhất của bản sửa |
| A4: đặt hai chi phí cạnh nhau | **bác hình hai nửa; số $2\cdot400$ cũng xuống ghi chú diễn giả** | tôi chấp nhận việc bác hình, nhưng bỏ luôn con số làm trang yếu hơn bản trước (D3) |
| A5 `s03-09`: bảng thủ tục × bất biến | **đã làm tốt** | bảng `Bất biến \| chèn \| NHÂN-ĐÔI \| TÁCH` đọc được theo hàng lẫn theo cột. Dòng [Mozart] 1, 2, 4 nối bảng với ví dụ |
| A5: vế "có chuỗi tràn thì cùng giá trị băm" của (I3) | **chưa làm** | dòng "chuỗi tràn đi theo bản ghi" của TÁCH-THÙNG vẫn thiếu căn cứ |
| A5: phản ví dụ Wu | **chuyển thành bài tập ở `s03-11`** | là cách dùng tốt, nhưng đề trên trang chưa rõ (D7) |
| A5: hình lần chèn Kim | chưa làm | chấp nhận được, ghi chú diễn giả đã có |
| A5: đồng bộ `storyboard-chung.md` | **đã làm** | MĐ 12.29 đã ở `s03-09` |
| A6 `s03-10`: "Mô hình: $2^g$ mục", ví dụ ba mã | **đã làm** | |
| A6: chi phí một lần chèn; tra cứu $1+c$; giả thiết "liền nhau"; "44 ms quét" | **chưa làm** | (D4) |
| A6: vai trò trong hệ thật | **bác** | xem phần đối chiếu trình tự, bước 3 |
| B1 `s03-06`: `\tC`, `\tD`, viền đậm, bit đóng khung, hai cột | **đã làm** | còn rủi ro mật độ hình (D5) |
| B2 `s03-07`: "cùng giá trị băm"; số mục, số thùng | **đã làm, và sửa đúng số** | "8 mục, 5 thùng" đúng lúc chèn Brandt. Nhận xét trước ghi "6 thùng" là trạng thái sau Kim |
| B3: tên bước chữ xám ở `s03-03` | đã làm | câu dẫn "lượt đầy đủ đầu tiên của thủ tục ở `s03-05`" chưa có, nhưng không cần thiết |
| C `s03-08`: hàng "chuỗi tràn" | đã làm | các hàng vẫn là nhãn, chưa phải "điểm cần lưu ý" (D6) |
| C `s03-11`: bài băm mở rộng | **đã làm** | |
| C: bỏ màu $t_S$, $t_T$ ở trang không có biểu diễn thứ hai | **chưa làm** | `s03-02`, `s03-10` vẫn tô $\tB{t_S}$, $\tA{t_T}$ |
| C `s03-01`: in đậm "cố định" | đã làm | nhưng mầm này không còn trang nào khai thác (D3) |

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 3 là bước 9 (cải tiến) của bài toán 1. Băm tĩnh đi vòng rút gọn, băm mở rộng đi vòng đủ.

| Bước | Trang | Đúng hay lệch | Ghi chú |
|---|---|---|---|
| Băm tĩnh: ý tưởng, mã giả | `s03-01` | đúng | |
| Băm tĩnh: chạy tay ngay sau mã giả | `s03-02` | đúng | vòng rút gọn không bắt buộc chạy tay, có thêm là tốt |
| Băm tĩnh: độ phức tạp tốt nhất, xấu nhất, trung bình | `s03-02` lượt 5 | **lệch nhẹ** | có đủ ba số nhưng không gọi tên trường hợp, và $d$, $n_B$ thiếu căn cứ |
| Băm mở rộng, bước 1 (bài toán): giới hạn của băm tĩnh | `s03-03` | **lệch** | chỉ còn câu "Băm lại cả tệp: đọc, ghi mọi khối." Thiếu cả nguyên nhân (tệp lớn dần, chuỗi dài, 9 khối) lẫn phép so "băm lại so với tách" |
| Bước 2: ví dụ | `s03-03` | đúng | ví dụ chạy trước mã giả, có tên bước chữ xám, là ví dụ dẫn ý tưởng nên chấp nhận được |
| Bước 3: ứng dụng thực tế | — | **lệch nhẹ** | với cải tiến, vòng "lặp lại từ ý tưởng" không bắt buộc bước này. Nhưng `s03-10` đã có 52 ms, chỉ cần thêm một mệnh đề "vì vậy hệ thật dùng băm cho chỉ mục trong bộ nhớ, B+-Tree cho đĩa (`s01-10`)" (ghi chú §1.3) |
| Bước 4: tính chất của bài toán | `s03-04` | **lệch** | trong ghi chú, (I1)–(I3) là **điều kiện hợp lệ của Định nghĩa 12.27**, đứng trước thuật toán. Storyboard đẩy chúng tới `s03-09`, nên listing `s03-05` ("mục liên tiếp", "Đầu vào: cấu trúc …" không có chữ "hợp lệ") dùng tính chất chưa được nêu |
| Bước 5: ý tưởng | `s03-03`, `s03-04` | đúng | |
| Bước 6: mã giả đủ bước, thủ tục con có tên, gọi lại | `s03-04`, `s03-05` | **đúng phần lớn** | TRA-BẢNG định nghĩa một lần rồi gọi lại. Còn hai chỗ: (a) luật dừng viết lại nguyên đoạn "đi theo chuỗi tràn tới khối cuối … nối thùng tràn" của CHÈN-BĂM-TĨNH thay vì gọi một thủ tục có tên, trong khi `s03-08` lại có hàm `noi_thung_tran`; (b) không có thủ tục tra cứu đủ (TRA-BẢNG, đọc thùng, đi chuỗi tràn), mà `s03-10` vẫn tính chi phí tra cứu |
| Bước 6: chạy tay ngay sau mã giả, hiện dần | `s03-04`, `s03-06`, `s03-07` | đúng | |
| Bước 7: cài đặt | `s03-08` | đúng chỗ, nội dung mỏng | mỗi ô chỉ nhắc lại listing, chưa nêu "chỗ dễ sai" |
| Bước 8: bất biến và cách giữ | `s03-09` | đúng | thiếu vế sau của (I3) |
| Bước 8: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | `s03-10` | **lệch** | chỉ có chi phí từng thủ tục. Thiếu chi phí cả lần chèn (tốt nhất 1 đọc, 1 ghi; xấu nhất theo số lần thử lại, chặn bởi dòng "Dừng:"), tra cứu khi có chuỗi tràn ($1+c$), và một câu về trường hợp trung bình (ghi chú không phân tích, nên nói rõ trên trang là không xét) |
| Bước 9: cải tiến | — | lệch nhẹ, chấp nhận | mạch khép bằng giới hạn với truy vấn khoảng. Băm tuyến tính ở phần Đọc thêm có thể là một dòng trong ghi chú diễn giả |
| Bước 10: bài tập | `s03-11` | đúng | đề băm mở rộng chưa rõ (D7) |
| Đồng bộ phần chung | | lệch nhỏ | mục 3 của `storyboard-chung.md` ghi trang đầu tiên của "bảng địa chỉ thùng (bucket address table)" là `s03-03`, nhưng thuật ngữ này chỉ xuất hiện ở mặt trang `s03-04` |

---

## Đề xuất sửa, xếp theo mức ưu tiên

### D1. `s03-04`, `s03-05`: nói $g_j$ đo gì, và lý do $2^{g-g_j}$ ngay tại listing

- **`s03-04`:** đưa nghĩa vào định nghĩa, không thêm dòng mới: "… $\tD{g_j}$ là độ sâu cục bộ (local depth): **số bit đầu chung của các bản ghi trong thùng $j$**." Để giữ trần 30, chuyển các con số "$g=2$", "$g_j=1$" lên hình thành huy hiệu màu term-c, term-d. Hình đã có "2 mục" dưới mỗi thùng, nên sinh viên tự thấy $2=2^{2-1}$.
- **`s03-05`:** viết lại dòng "Trực quan." để mang luôn (I2): "**Trực quan.** Thùng $j$ được $2^{\tC g-\tD{g_j}}$ mục liền nhau trỏ tới. $g_j<g$: ít nhất 2 mục, chia đôi được. $g_j=g$: 1 mục, nhân đôi trước." Số chữ xấp xỉ dòng cũ. Như vậy (I2) xuất hiện lần đầu đúng chỗ nó được dùng, và `s03-09` thật sự chỉ còn là "nhắc lại".
- **"Đầu vào":** đổi thành "cấu trúc băm mở rộng hợp lệ" cho khớp ghi chú.

### D2. `s03-05`, `s03-07`: lý do của luật dừng

- **Listing:** đổi chú thích thành `▷ kiểm luật dừng: cùng giá trị băm thì thêm bit cũng không tách được`. Chữ trong `<pre>` không tính vào trần.
- **Tên thủ tục:** đặt tên **NỐI-THÙNG-TRÀN(j, bản ghi)** cho hai dòng "đi theo chuỗi tràn … nối thùng tràn". Định nghĩa nó ở `s03-01` rồi gọi lại từ CHÈN-BĂM-TĨNH và CHÈN-MỞ-RỘNG. Listing ngắn đi một dòng, khớp tên `noi_thung_tran` ở `s03-08`, và sinh viên thấy luật dừng chính là "lùi về băm tĩnh".
- **`s03-07` lượt 4:** đổi nhãn thành "cùng giá trị băm: bit nào cũng trùng". Để bù chữ, bỏ câu "Đã chèn: Califieri, Singh, Crick." trên mặt trang, vì ba tên đó đã hiện trong thùng trên hình.
- **`s03-06` lượt 5 (Gold):** thêm nửa câu "*kiểm luật dừng*: Wu khác khoa, không dừng". Gold và Einstein cùng Physics, nên đây là phép đối chiếu sẵn có với Brandt: chỉ cần **một** bản ghi khác giá trị băm là tách được.

### D3. `s03-02`, `s03-03`: khôi phục động cơ của băm mở rộng mà không vượt trần

Công thức hiển thị không tính vào NT17, nên đưa số liệu vào đó.

- **`s03-02` lượt 5:** dòng hiển thị thành ba vế:
  $$n_B=\tfrac{n_r}{f_r}(1+d)=400\cdot1{,}2=480;\quad \tfrac{10\,000}{480}\approx20{,}8<f_r=25;\quad \tfrac{100\,000}{480}\approx208{,}3\ \Rightarrow\ \lceil208{,}3/25\rceil=9\text{ khối}>5$$
  Chú giải đổi thành: "(1) thùng và $c$ thùng tràn · $d$: hệ số dự phòng · tốt nhất không tràn, xấu nhất mọi khóa một thùng". Khoảng 8 chữ thêm, bù bằng cách bỏ "8 thùng" ở dòng hiện sẵn (hình đã vẽ tám thùng).
- **Hình `static-hash-run`, lượt 2:** thêm nhãn "lệch" cạnh cặp thùng 4 rỗng và thùng 5 tràn.
- **`s03-03`:** thêm một dòng hiển thị so hai cách:
  $$\underbrace{2\cdot400}_{\text{băm lại}}=800\ \text{khối}\qquad\text{so với}\qquad\underbrace{1+2}_{\text{tách}}=3\ \text{khối}$$
  Giữ câu "Băm lại cả tệp: đọc, ghi mọi khối." làm lời dẫn. "1 + 2" là một lần đọc thùng cộng hai lần ghi, khớp bảng `s03-10`. Đây là thay thế bằng chữ, nhỏ hơn hình hai nửa đã bị bác.

### D4. `s03-10`: đánh giá đủ cho phép chèn, nói rõ giả thiết của 52 ms

- **Bảng:**
  - đổi cột "Bộ nhớ" thành "Trong bộ nhớ";
  - ô TÁCH-THÙNG ghi "băm lại $\le f_r$ bản ghi";
  - thêm hàng "tra cứu, có chuỗi tràn | $1+c$ đọc | —".
- **Thêm một dòng:** "Chèn: tốt nhất 1 đọc, 1 ghi; mỗi lần *thử lại* thêm 1 đọc, 2 ghi; số lần thử $\le32-\tD{g_j}$ (dòng Dừng)." Nếu cần thay số: chèn Music (câu tự kiểm tra 2 của ghi chú) là tách, nhân đôi, tách, tổng 3 đọc và 5 ghi. Số này tôi đếm theo bảng chi phí TL 12.28, nhờ tác giả kiểm lại.
- **Trường hợp trung bình:** ghi một câu nói rõ là không xét, hoặc để ở ghi chú diễn giả kèm lý do (ghi chú bài giảng không phân tích).
- **Câu truy vấn khoảng:** "… đọc cả 480 thùng liền nhau, 1 lần định vị: $\tB4+480\cdot\tA{0{,}1}=52$ ms, hơn **44 ms quét cả bảng**." Nối thêm "nên hệ thật dùng băm chủ yếu cho chỉ mục trong bộ nhớ (`s01-10`)". Câu này lấp bước 3 mà không thêm trang.
- **Trần chữ:** nếu chạm trần 60, chuyển dòng ba mã 10101, 12121, 15151 thành hình nhỏ. Trục số 10 000–20 000 có ba chấm, ba mũi tên tỏa về thùng 3, 7, 5; nhãn "kề nhau trên khóa", "rời nhau trên thùng". Nhãn hình ngắn hơn câu.

### D5. `s03-06`: giảm mật độ hình chạy tay

Hình chỉ có nửa phải trang, lại chồng 7 hàng (lớp 0 và 6 lượt). Mỗi hàng còn khoảng 85 px, trong khi hàng $g=3$ có 8 mục và 4 thùng. Đề xuất gộp thành **4 hàng trạng thái**, mỗi hàng là một trạng thái ổn định; fragment thêm chú thích vào hàng tương ứng, không thêm hàng mới.
1. $g=1$, Einstein tới, thùng [Srinivasan, Wu] viền đậm, nhãn "đầy" (lượt 1).
2. $g=2$: lượt 2 hiện cột 4 mục với nhãn "NHÂN-ĐÔI". Lượt 3 thêm thùng [Wu, Einstein] và [Srinivasan], nhãn "TÁCH bit 2", "thử lại".
3. El Said vào [Srinivasan, El Said] (lượt 4).
4. $g=3$: lượt 5 hiện 8 mục với nhãn "NHÂN-ĐÔI". Lượt 6 thêm thùng [Einstein, Gold] và [Wu], nhãn "TÁCH bit 3".

Mỗi hàng giữ dải bit bên trái, bit đang dùng đóng khung, huy hiệu $g$ (term-c), $g_j$ (term-d), và số mũi tên tới mỗi thùng. Đây đúng là thứ (I2) đếm.

### D6. `s03-08`: biến nhãn thành "điểm cần lưu ý"

Mỗi ô nêu một chỗ dễ sai, không nhắc lại listing:

| Điểm | Hàm |
|---|---|
| $g=0$ | `tra_bang`: tiền tố rỗng, dùng mục 0 |
| nhân đôi | `nhan_doi_bang`: mục $i$ thành $2i$, $2i+1$ |
| tách | `tach_thung`: mục đầu là `bang.index(j)`, đúng nhờ các mục liền nhau |
| thử lại | `chen_mo_rong`: đọc lại thùng sau khi tách |
| luật dừng | `noi_thung_tran`: so đủ 32 bit, không chỉ $g$ bit |
| chuỗi tràn | `tach_thung`: đi theo bản ghi |

Bảng không tính số trong ô. Thêm một hàng vẫn nằm dưới trần 40.

### D7. `s03-09`, `s03-11`: lấp (I3) và làm rõ đề bài

- **`s03-09`, hàng (I3):** thêm vế "có chuỗi tràn thì thùng đầy, cùng giá trị băm". Ô TÁCH-THÙNG ghi "chia theo bit $\beta$; chuỗi tràn sang một phía". Thay câu "Bit sau tiền tố không đổi thùng." bằng "**Trực quan.** Các mục chỉ khác nhau ở bit sau tiền tố trỏ cùng thùng, nên chúng liền nhau."
- **`s03-11`, câu băm mở rộng:** đề hiện tại có hai đáp án. Với **một** mục trỏ tới thùng, "nửa sau" có thể hiểu là chính mục đó, khi đó Wu không tra được. Cũng có thể hiểu là rỗng, khi đó Srinivasan không tra được. Ghi chú đã chốt cách hiểu thứ nhất bằng `dau + so_muc // 2`. Thêm vào đề: "(TÁCH-THÙNG chuyển mục duy nhất sang thùng mới)".

### D8. Chi tiết

- **`s03-01`:** thêm "(5 khối với `takes`)" sau "$h_i+1$ khối". Mục Mục đích hứa "bằng một số".
- **Màu (NT32):**
  - `s03-02`, `s03-10`: tô $t_S$, $t_T$ mà không có biểu diễn thứ hai của thời gian. Bỏ màu, hoặc giữ màu chỉ ở dòng 52 ms nếu có hình trục thời gian.
  - `s03-05`, `s03-09`: tô $g$, $g_j$ mà không có hình. Chấp nhận được nếu coi đây là màu nối sang `s03-04` và `s03-06`, nhưng nên ghi ngoại lệ này ở mục 2 của phần chung.
- **`s03-07`:** lượt 1 đã ghi "$g_j=2<3$", tức lộ lời giải trước lượt 3. Để lượt 1 chỉ tô đường 111 và hai mũi tên tới thùng. Bất đẳng thức để dành cho "Lời giải:".
- **`storyboard-chung.md` mục 3:** sửa trang đầu tiên của "bảng địa chỉ thùng" thành `s03-04`.

---

## Chấm điểm

Giải thích ngắn:
- **Ý đồ của mạch** và **Hiểu trực quan thuật toán** chưa được 9. Mục Kể lại còn chỗ "không rút ra được" ở `s03-02`, `s03-03` (động cơ, phép so chi phí) và `s03-04`, `s03-05`, `s03-09` (nghĩa của $g_j$, lý do luật dừng, chuỗi tràn khi tách).
- **Liên kết ví dụ–toán** chưa được 9. Ý 3 còn hỏng ở $d$, 480, 44 ms và chi phí một lần chèn.
- Phần chạy tay, dải bit và bảng bất biến tiến bộ rõ so với bản trước.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |
