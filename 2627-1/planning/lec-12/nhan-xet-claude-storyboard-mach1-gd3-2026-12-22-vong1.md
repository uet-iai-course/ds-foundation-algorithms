# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `008bc55` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Đã đọc xong storyboard mạch 1, phần chung và ghi chú (§1, Tình huống 12.1). Báo cáo đầy đủ ở dưới.

---

# Rà storyboard Mạch 1 "Mở đầu", Bài 12

**Tóm tắt.** Mạch 1 đặt được câu hỏi rõ: đọc khối ở chỗ mới rất đắt, cần cấu trúc chỉ ra phải đọc khối nào. Mạch có hai bài toán, mỗi bài có ví dụ số, và câu hỏi dự đoán ở `s01-07` nhắm đúng hiểu nhầm. Chỗ yếu nhất nằm ở một quy tắc. Sinh viên cần quy tắc **"khối liền nhau chỉ định vị một lần, khối rời thì mỗi khối một lần"** để trả lời câu hỏi của mạch, nhưng quy tắc này không có trên mặt trang nào của mạch 1. Nó chỉ xuất hiện ở `s02-01`, sau khi câu hỏi đã được giải. Ngoài ra có hai con số và một khái niệm hiện lên mà không có nguồn gốc trên trang:
- con số "2" trong $2(4+0{,}1)$ ở `s01-04b`;
- "khối 3" ở `s01-09`;
- "ít nhất $k$ trong $q$ tập" ở `s01-09`.

---

## Kể lại như sinh viên

*(Chỉ dựa trên mục "Mặt trang" và hình dự kiến.)*

### 1. Ý đồ của phần này

Bảng dữ liệu nằm trên đĩa, chia thành khối. Mỗi lần đọc tốn thời gian truyền khối (0,1 ms) và thời gian định vị (4 ms). Ta cần tìm các bản ghi thỏa một điều kiện: theo một khóa, theo một khoảng, hay theo nhiều điều kiện cùng lúc.

Với 100 truy vấn mỗi giây trên bảng `takes` 400 khối, quét cả bảng cho mỗi truy vấn tốn 4 400 ms mỗi giây, vượt quá 1 000 ms có trong một giây (`s01-04b`). Vì vậy cần một cấu trúc chỉ ra khối nào phải đọc (`s01-05`). Phần này đi qua các bước sau:
1. phát biểu bài toán và công thức chi phí;
2. đưa ra một ví dụ ngược trực giác ("đọc ít khối hơn mà vẫn chậm hơn");
3. ra mục tiêu 10 ms mỗi truy vấn;
4. nêu bài toán thứ hai (giao các tập);
5. kể nơi các bài toán này xuất hiện trong hệ thật;
6. kết bằng câu hỏi trung tâm.

→ Kể lại được gần đủ. **Riêng câu "vì sao 10 ms là khó" thì không rút ra được từ trang chiếu (`s01-04b`).** Trang không nói 10 ms tương đương bao nhiêu lần đọc rời, và không nói vì sao làn thứ hai đọc 2 khối.

### 2. Các phương pháp xuất hiện

**Quét tuyến tính** (`s01-07`, `s01-08`)
- *Ý tưởng:* đọc lần lượt từng khối từ đầu đến khi gặp bản ghi.
- *Từng bước:* đặt đầu đọc vào khối 1, đọc liền các khối 1, 2, 3, 4, xem từng bản ghi. Mã 76766 là bản ghi đầu của khối 4 nên dừng ở đó.
- *Vì sao giải được:* cách này luôn tìm thấy và chỉ định vị một lần.
- **Câu "vì sao chỉ một lần định vị" (S = 1) thì không rút ra được từ trang chiếu (`s01-06`, `s01-08`).** `s01-08` ghi "Quét: $b=4$, $S=1$" nhưng không trang nào nói các khối liền nhau chỉ cần một lần định vị. Sinh viên chỉ chép lại số chứ không tự suy ra được.

**Tìm nhị phân trên khối** (`s01-07`, `s01-08`)
- *Ý tưởng:* mỗi lần đọc khối ở giữa đoạn còn lại rồi bỏ đi một nửa.
- *Từng bước:* đọc khối 2, thấy mã cần tìm lớn hơn nên sang nửa phải; đọc khối 3, vẫn lớn hơn; đọc khối 4 thì thấy. Kể được nhờ hình "đường tìm nhị phân 1–3".
- **Ba điều sau không rút ra được từ trang chiếu (`s01-07`, `s01-08`):**
  - mỗi vòng so với khóa nhỏ nhất và khóa lớn nhất của khối;
  - vì sao khối giữa của đoạn [1, 4] là khối 2;
  - vì sao "sang phải" ở mỗi vòng.

  Bảng vết đã chuyển sang `s02-03`. Hình có thể bù phần này nếu ghi `Kmin`, `Kmax` dưới mỗi khối, nhưng mô tả hình hiện chưa nói hình có số đó.
- *Khác quét ở đâu:* đọc ít khối hơn (3 so với 4), nhưng mỗi khối cần một lần định vị riêng, vì phải so xong mới biết khối kế (`s01-08`). Ý này kể lại được.

**Giao các tập định danh** (`s01-09`)
- *Ý tưởng:* mỗi điều kiện cho một tập số thứ tự bản ghi; lấy giao rồi chỉ đọc khối chứa phần giao.
- *Từng bước:* Finance cho {2, 9}, lương 80 000 cho {9, 12}, giao là {9}, chỉ đọc khối 3.
- **Ba điều sau không rút ra được từ trang chiếu (`s01-09`):**
  1. Tập {2, 9} lấy từ đâu mà không phải đọc bảng. Trang không nói mỗi thuộc tính có một chỉ mục trả tập.
  2. Vì sao bản ghi 9 nằm ở khối 3. Trên trang không có $f_r=3$, không có hình ranh giới khối.
  3. Giao trước thì lợi bao nhiêu so với cách làm thường. Trang không so "đọc khối 1 và 3 rồi lọc" với "chỉ đọc khối 3".
- **"Với $q$ từ khóa: có trong ít nhất $k$ tập" cũng không rút ra được từ trang chiếu (`s01-09`).** Trang không có ngữ cảnh văn bản, không có ví dụ, không nói $q$ và $k$ là gì.
- *Khác bài toán 1 ở đâu:* bài toán 1 tìm theo một khóa; bài toán 2 kết hợp nhiều tập. Ý này kể lại được.

**B+-Tree, băm, bitmap, chỉ mục đảo** (`s01-10`): sinh viên chỉ biết đến tên của chúng. Các ô "chỉ mục trong bộ nhớ" và "đếm bản ghi thỏa, không đọc bảng" không cho biết cấu trúc làm gì. Đây là bản xem trước nên chấp nhận được, nhưng ô của băm dễ bị hiểu là một ưu điểm (xem `s01-10` bên dưới).

### 3. Các công thức chính

| Công thức | Kể lại từ trang | Chỗ hổng |
|---|---|---|
| $b\,t_T+S\,t_S$ (`s01-06`) | (1) $b$ là số khối truyền, mỗi khối 0,1 ms; (2) $S$ là số lần định vị, mỗi lần 4 ms; cộng lại ra thời gian đọc, dùng để so hai cách tìm. | **Cách đếm $S$ không rút ra được từ trang chiếu (`s01-06`)**: trang không nói khi nào phải định vị lại. Cũng không có câu so sánh "một lần định vị bằng 40 lần truyền"; câu này nằm ở `s02-01`. |
| $0{,}4+4=4{,}4<12{,}3=0{,}3+12$ (`s01-08`) | Bên trái là quét, bên phải là tìm nhị phân; phần màu B (định vị) quyết định kết quả. | Kể được, với điều kiện đã có $S$. |
| $1\,000/100=10$; $100(4+400\cdot0{,}1)=4\,400>1\,000$; $2(4+0{,}1)=8{,}2\le10$ (`s01-04b`) | Mỗi truy vấn được 10 ms; quét cả bảng cho 100 truy vấn cần 4 400 ms nên không đủ. | **Không rút ra được từ trang chiếu (`s01-04b`)** ba điều: "2" là hai lần đọc của cách nào; vì sao mỗi lần đọc lại có định vị riêng; vì sao dòng 2 tính cho 100 truy vấn (ms mỗi giây) còn dòng 3 tính cho một truy vấn. Thứ tự số hạng cũng đảo: $t_S$ đứng trước, ngược với công thức ở `s01-06`. |
| $\{2,9\}\cap\{9,12\}=\{9\}$ (`s01-09`) | Tập Finance giao tập lương 80 000 ra bản ghi 9. | Bước từ {9} sang "khối 3" không rút ra được (xem ở trên). |

---

## Vấn đề và đề xuất theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1: chỗ sinh viên không kể lại được

**`s01-06`, quy tắc đếm định vị.** Thay dòng "**Mô hình:** bộ nhớ giữ ít khối, bộ đệm rỗng" bằng:
> "**Mô hình:** khối liền nhau: một lần định vị; khối rời: mỗi khối một lần. Thời gian I/O:"

Đây là câu cuối của Định nghĩa 12.3 trong ghi chú, viết lại. Sửa như vậy cũng bỏ được "bộ đệm", một thuật ngữ đến `s02-15` mới định nghĩa; "bộ đệm rỗng" chuyển xuống ghi chú diễn giả. Chú giải công thức nên thành:
> "(1) truyền $b$ khối, 0,1 ms mỗi khối · (2) định vị $S$ lần, 4 ms mỗi lần, bằng 40 lần truyền"

Câu này đưa trực giác của `s02-01` lên trước câu hỏi. Nếu vượt trần 40 từ, ghi "0,1 ms" và "4 ms" vào chính các thanh của hình đề xuất H1.

**`s01-04b`, con số "2".** Hiện trang đưa trước một kết quả của mạch 2 (B+-Tree với ba mức trên nằm trong bộ đệm) mà không nói. Hai cách sửa, cách (b) tốt hơn:
- (a) Ghi tên làn: "cấu trúc cần tìm: 2 lần đọc (mạch 2)".
- (b) Biến làn này thành **mục tiêu**: "mỗi truy vấn ≤ 10 ms, tức tối đa **2 lần đọc rời**: $2\cdot4{,}1=8{,}2\le10<12{,}3=3\cdot4{,}1$". Số 12,3 chính là số của tìm nhị phân ở `s01-08`, nên sinh viên thấy ngay "tìm nhị phân trên 4 khối đã quá chậm". Chuỗi này chỉ là phép tính trên các số $t_S$, $t_T$ và 820 ms của Tình huống 12.1. Nhận xét "không có trong ghi chú" ở quyết định của `s01-05` nên xét lại ở đây.

Thêm một làn thứ ba: **tìm nhị phân trên `takes`: 9 lần đọc, 36,9 ms**. Số này đã có trong storyboard ở `s02-03` và ở Mệnh đề 12.7. Nếu thiếu làn này, sinh viên vừa học xong tìm nhị phân sẽ tự hỏi "vậy tìm nhị phân có đủ không?". Cả ba làn nên dùng cùng một đơn vị, **ms cho một truy vấn**: 44; 36,9; mục tiêu ≤ 10. Còn 4 400 ms mỗi giây thì ghi một dòng riêng.

**`s01-09`, nguồn của tập, vị trí khối, cái lợi.**
- Câu đầu vào nên viết: "mỗi điều kiện có một chỉ mục, trả một tập định danh (identifier): số thứ tự bản ghi 1–12".
- Thêm hình H3. Hình cho thấy {9} nằm ở khối 3 và so hai cách: "dùng chỉ mục khoa rồi lọc lương: đọc khối 1, 3" với "giao trước: chỉ khối 3". Số liệu suy ra từ Ví dụ 12.2 và 12.5.
- Đưa "với $q$ từ khóa: ít nhất $k$ tập" sang hàng "máy tìm kiếm" của `s01-10`, nơi có ngữ cảnh "từ khóa", hoặc viết rõ "với $q$ từ khóa tìm kiếm, tài liệu chứa ít nhất $k$ từ". Không để câu này lơ lửng trong phần đầu ra chung.
- "hội, tuyển, phủ định" nên kèm nghĩa thường: "hội (và), tuyển (hoặc), phủ định (không)". Ở `s01-10` sinh viên sẽ gặp "AND, OR".

### Ưu tiên 2: tăng sức nặng của ví dụ

**`s01-07`.**
- Kiểm hình `instructor-blocks-search-slide.svg`: bản của ghi chú ghi "4,4 ms", "12,3 ms" trong alt và có thể trên hình. **Hình trên trang câu hỏi không được hiện thời gian**, nếu không thì lộ đáp án.
- Hình nên có `Kmin`–`Kmax` dưới mỗi khối, ví dụ "22222–33456", và đánh dấu 76766 ở đầu khối 4.
- Thêm vào dòng dữ kiện: "76766 nằm ở khối cuối". Như vậy quét rơi vào trường hợp xấu nhất mà vẫn thắng, và lời giải ở `s01-08` thuyết phục hơn.

**`s01-08`.** Thêm một dòng nối sang `s01-04b`: "Trên `takes` 400 khối: quét 44 ms, tìm nhị phân 36,9 ms, cả hai vượt 10 ms." Nếu vượt trần 30 từ, bỏ dòng "Lời giải: quét xong trước", vì phép so trên công thức đã nói đủ.

**`s01-10`.**
- Cột "Vai trò" đang nói cấu trúc làm gì, trong khi sinh viên chưa biết cấu trúc. Nên chuyển sang **nơi bài toán xuất hiện**, ví dụ hàng B+-Tree: "mỗi lần chèn tra khóa chính để kiểm trùng" (§14.7 trong ghi chú). Hàng này cho thấy bài toán 1 chạy ngay trong thao tác chèn, nên là ví dụ ứng dụng mạnh nhất.
- Ô của băm "chỉ mục trong bộ nhớ" dễ bị đọc là ưu điểm. Nên viết "trong bộ nhớ; trên đĩa ít dùng (truy vấn khoảng)".
- Thêm cột "Mạch" (2, 3, 4, 5) để bảng nối với trang Nội dung.

**`s01-05`.** Câu hỏi trung tâm nên gắn với con số của `s01-04b`: "… để mỗi truy vấn chỉ tốn ≤ 10 ms, tức ≤ 2 lần đọc rời?". Cụm "vài khối" mơ hồ.

### Ưu tiên 3: nhất quán

- Bảng thuật ngữ (storyboard chung, mục 3) ghi "chỉ mục (index)" xuất hiện lần đầu ở `s01-10`. Nhưng bìa `s01-01` đã thêm "(index)", nên cần sửa cột "Trang đầu tiên" thành `s01-01` và bỏ "(index)" ở `s01-10` nếu có.
- `s01-04b` viết $\tB{4}+400\cdot\tA{0{,}1}$, ngược thứ tự $b\,t_T+S\,t_S$ của `s01-06`. Nên viết $400\cdot\tA{0{,}1}+\tB{4}$ cho đồng bộ với `s01-08`.

---

## Kiểm trình tự NT-DSFA-14

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| 1 | Bước 2 (ví dụ) dùng một tính chất mà đến bước 4 (`s02-01`, "định vị đắt", 44 so với 1 640 ms) mới nêu. Câu hỏi của mạch chỉ trả lời được khi đã biết quy tắc định vị. | `s01-07`, `s01-08` so với `s02-01` | nặng: đưa quy tắc lên `s01-06` |
| 2 | Bước 3 của bài toán 1 dùng kết quả đánh giá (bước 8) của B+-Tree, tức "2 lần đọc, 8,2 ms", trước khi có ý tưởng của B+-Tree, và không ghi đó là gì. | `s01-04b` | vừa: chuyển thành mục tiêu (đề xuất (b)) |
| 3 | Bài toán 2 gộp bước 1 và bước 2 vào một trang. Bước 3 chỉ có lời (`s01-10`), không có số, trong khi bài toán 1 có tình huống số. Hai bài toán không cân xứng. | `s01-09`, `s01-10` | vừa: một dòng số "2 khối so với 1 khối" ở H3 là đủ |
| 4 | Ở bước 3, bảng ứng dụng nêu vai trò của bốn cấu trúc chưa có ý tưởng (bước 5), thay vì nêu vai trò của hai bài toán trong hệ thật. | `s01-10` | nhẹ: đổi cột "Vai trò" |
| 5 | Thứ tự các trang ứng dụng: ứng dụng của bài toán 1 tách đôi (`s01-04b` có số, `s01-10` có lời), với bài toán 2 nằm giữa. Chấp nhận được theo NT-DSFA-13(b). | `s01-04b`, `s01-10` | ghi nhận |
| 6 | Bước 10, bài tập cuối mạch: mạch 1 không có. Câu hỏi tự kiểm tra §1 (10 khối liền so với 10 khối rời; Comp. Sci. và lương từ 80 000) chỉ nằm ở ghi chú diễn giả. | sau `s01-10` | nhẹ: là mạch mở đầu nên có thể miễn. Nếu còn chỗ trong trần chữ, đặt câu 1 lên `s01-06` hoặc `s01-08` dưới nhãn "Câu hỏi:" thay cho dòng thừa |
| 7 | Các bước 4–9 không có ở mạch 1, đúng như thiết kế: QUÉT và TÌM-NHỊ-PHÂN-KHỐI đi đủ phần mã giả và chạy tay ở `s02-02`, `s02-03`. | — | không lệch |

---

## Hình đề xuất

**H1, `s01-06`: "Thước thời gian đọc".** Hai dải ngang cùng tỉ lệ.
- Dải trên "4 khối liền": một thanh màu B dài 4 ms, nhãn "định vị", rồi bốn ô màu A, mỗi ô 0,1 ms, nhãn "truyền". Tổng 4,4 ms.
- Dải dưới "4 khối rời": bốn cặp gồm thanh B và ô A. Tổng 16,4 ms.
- Chú thích bên phải: "1 định vị = 40 truyền".
- Màu theo `\tA`/`\tB` để khớp công thức. Nhãn không quá 5 âm tiết.

Lưu ý: thêm hình thì trần chữ giảm từ 40 xuống 30. Để bù, chuyển dòng "Đầu ra" thành một cụm ngắn ("mọi bản ghi thỏa: phép chọn (selection)").

**H2, sửa `instructor-blocks-search-slide.svg` cho `s01-07`.**
- Bốn khối, mỗi khối có `Kmin`–`Kmax` bên dưới; ô 76766 tô viền.
- Đường quét là một mũi tên liền qua cả bốn khối, kèm một dấu "định vị" ở đầu.
- Đường tìm nhị phân là ba mũi tên cong ①②③ tới khối 2, 3, 4, mỗi mũi tên có dấu "định vị".
- Không ghi ms.

**H3, `s01-09`: "Mười hai ô, bốn khối".**
- Một hàng 12 ô đánh số 1–12, chia thành 4 nhóm có khung (khối 1–4).
- Hàng "Finance" đánh dấu ô 2, 9; hàng "80 000" đánh dấu ô 9, 12; hàng "giao" chỉ ô 9 được tô.
- Khung khối 3 viền đậm, nhãn "đọc".
- Chú thích dưới hình: "chỉ mục khoa rồi lọc: 2 khối · giao trước: 1 khối".

**H4, sửa `takes-lookup-lanes-slide.svg` cho `s01-04b`.** Ba làn, đơn vị ms cho một truy vấn:
- quét 44;
- tìm nhị phân 36,9;
- mục tiêu 8,2, ghi "2 lần đọc rời".

Một vạch dọc đứt ở 10 ms, nhãn "ngân sách".

---

## Điểm

Theo storyboard chung, mạch 1 được miễn ba tiêu chí ở vòng rà: Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán. Ba tiêu chí này vẫn được chấm dưới đây để tham khảo. Mục Kể lại có những chỗ không rút ra được ở `s01-06`, `s01-04b` và `s01-09`, nên "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa đạt 9. Ý 3 của mục Kể lại chưa làm được đầy đủ (cách đếm $S$, con số "2"), nên "Liên kết ví dụ–toán" cũng chưa đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |
