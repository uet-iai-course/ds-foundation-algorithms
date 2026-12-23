# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Ba bài toán trên nhiều máy", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `d7c7cd0` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach1-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Ba bài toán trên nhiều máy", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 1 "Ba bài toán trên nhiều máy" (Bài 02), bản sau chỉnh sửa vòng 2

Phạm vi gồm 11 trang, từ `lec02-s01-01` đến `lec02-s01-11`; bên dưới viết tắt là `s01-kk`. Tôi đối chiếu bản này với `nhan-xet-truoc.md`, `storyboard-chung.md` (gồm §0, §3, §5) và §1 của `ghi-chu.md`.

---

## 1. Kể lại như sinh viên

Phần này viết trong vai sinh viên. Tôi chỉ đọc mục "Mặt trang" và hình dự kiến.

### 1.1 Ý đồ của mạch

Một máy đọc kho web 400 TB với tốc độ 35 MB/s thì mất 132 ngày. Chia cho 1 000 máy thì mỗi máy đọc 400 GB và chỉ mất 3,2 giờ (`s01-05`). Tôi tự chia lại được cả hai con số. Vì dữ liệu nằm rải trên nhiều máy, và máy có thể hỏng nên mỗi khối có bản sao (`s01-06`), nên mỗi kết quả cần tính là một tổng có số hạng nằm ở nhiều máy. Kết quả đó có thể là số lần một từ xuất hiện, một thành phần $y_i$, hay một ô của $AB$ (`s01-08` đến `s01-11`). Mạch đặt câu hỏi: tính đúng tổng đó bằng cách nào mà ít dữ liệu đi qua mạng nhất. Mạch đi từ con số kho web, qua mô hình cụm máy và thước đo $C=I+H$, tới ba bài toán và bảng so sánh có ứng dụng.

Còn hai chỗ hở:

- **Vì sao 1 000 máy nhanh mà không tốn mạng.** Từ phép chia, tôi đoán được các máy đọc cùng lúc. Nhưng mỗi máy đọc phần nằm trên đĩa của chính nó, không kéo dữ liệu qua mạng: điều này **không rút ra được từ trang chiếu** (`s01-05`, `s01-06`). Chính ý này nối bảng thời gian với câu hỏi "ít dữ liệu qua mạng".
- **"Qua mạng" là $H$.** Hình `s01-07` ghi «(2) gửi tới Reduce» và «tùy thiết kế». Không nhãn nào nói phần này đi qua mạng. Tôi phải tự đoán rằng câu hỏi ở `s01-05` nói về $H$. **Không rút ra được từ trang chiếu** (`s01-07`).

### 1.2 Các cách làm và mô hình

Mạch 1 không có thuật toán. Những gì sinh viên cần kể lại là các mô hình và cách nhìn bài toán.

| Cách làm | Ý tưởng một câu | Từng bước bằng lời | Vì sao giải được | Khác cách trước |
|---|---|---|---|---|
| Đọc trên một máy rồi trên 1 000 máy (`s01-05`) | Chia kho cho nhiều máy, mỗi máy đọc một phần. | Một máy đọc 400 TB, 1 000 máy mỗi máy đọc 400 GB. Chia cho tốc độ ra 132 ngày và 3,2 giờ. | Thời gian giảm 1 000 lần vì các máy đọc cùng lúc. **Đọc tại chỗ: không rút ra được** (`s01-05`). | Dữ liệu được chia ra, không gom về một máy. |
| Hệ thống tệp phân tán có bản sao (`s01-06`) | Mỗi khối có ba bản, đặt ở hai tủ. | Khối A ở máy 1, 3, 4; khối B ở máy 1, 2, 3. Máy 1 hỏng, hay cả tủ 1 mất, thì A và B vẫn còn. Phép tính chỉ đọc một bản, đọc thêm thì đếm trùng. | Không mất dữ liệu, không đếm trùng. **Trên hình, bản nào được đọc: không rút ra được** (`s01-06`). Một bản sao A vừa viền đậm «vẫn đọc được» vừa tô xám «không được đọc» (mục 4.2). | Dữ liệu vừa được chia ra vừa được chép thêm. |
| Thước đo $C=I+H$ (`s01-07`) | Đếm mọi dữ liệu đi vào các tác vụ. | Đợt 1 (Map) đọc từ đĩa vào bộ nhớ, kể cả đĩa của chính máy: đó là $I$. Đợt 2 (Reduce) nhận dữ liệu gửi tới: đó là $H$. Đầu ra không tính vì đã đếm ở tác vụ sau. | $I$ có mức sàn 400 TB, $H$ tùy thiết kế, nên thiết kế nhắm vào $H$. **$H$ là phần qua mạng: không rút ra được** (`s01-07`). | Đây là thước đo đầu tiên của mạch. |
| Ba bài toán (`s01-08` đến `s01-10`) | Mỗi đầu ra là một tổng có số hạng ở nhiều máy. | **Đếm từ:** máy 1 có một lần chó, máy 2 có một lần chó, gửi qua mạng, cộng ra 2. **$y=Av$:** hàng 4 nằm ở hai máy; bốn số hạng gom về 11; mỗi máy cần một nửa $v$. **$AB$:** số 7 góp vào hai ô 19 và 43, nên phải tới hai nơi. | Thấy rõ không máy nào tự tính được kết quả. | Một bản ghi góp vào 1 tổng (bài 1, 2) hay $N$ tổng (bài 3). Cột "Góp vào" ở `s01-11` cho phép so sánh này. **Ai góp vào: không rút ra được** từ tiêu đề cột (`s01-11`). |

### 1.3 Các công thức chính

- **Bảng thời gian (`s01-05`).** 400 TB chia cho 35 MB/s ra khoảng 132 ngày; 400 GB chia cho 35 MB/s ra khoảng 3,2 giờ. Tôi kể lại được đầy đủ.
- **$C=I+H$ (`s01-07`).**
  - Kể lại được: $I$ là lượng đọc vào Map, đo bằng phần đi từ đĩa vào bộ nhớ; $H$ là lượng gửi tới Reduce, tùy thiết kế; đầu ra không tính.
  - Dễ hiểu sai: nhãn «mọi cách: 400 TB» cạnh dòng "$I\ge4\cdot10^{14}$ B" làm tôi hiểu rằng $I$ cố định với mọi thiết kế. Ở mạch 4–5 thì $I=n+mN$ rồi $I=n+mN/\beta$, tức $I$ giảm từ 32 xuống 24 nhờ chia dải. Nhãn đang gieo một hiểu lầm mà mạch 5 phải gỡ.
  - Không rút ra được từ trang chiếu (`s01-07`): $H$ là phần qua mạng. $m$, $r$ ở `s01-02` cũng không gắn với ba hộp Map và hai hộp Reduce trên hình.
- **$c(w)=\sum_ic_i(w)$ (`s01-08`).** Kể lại đầy đủ: $c_i(w)$ là số lần $w$ có trong văn bản $d_i$; trên hình, 1 + 1 đi qua mạng ra 2.
- **$y_i=\sum_ja_{ij}v_j$ (`s01-09`).** Kể lại đầy đủ nhờ dòng $y_4=11$ và hình bốn khối. Riêng "$n$ bản ghi" so với cấp $N$: tôi không biết $n$ ở đây bằng bao nhiêu và vì sao không viết $N^2$. **Không rút ra được** (`s01-09`). Ở `s01-11`, sinh viên gặp PageRank $N\approx10^{12}$ mà chưa biết ma trận thưa chỉ lưu số khác 0.
- **$(AB)_{ik}=\sum_ja_{ij}b_{jk}$ (`s01-10`).** Kể lại đầy đủ cho $N=2$ nhờ hai dòng có $\boxed7$. Vì sao trong trường hợp tổng quát là đúng $N$ ô thì chỉ đoán theo mẫu. **Không rút ra được** phép tổng quát (`s01-10`).

---

## 2. Đề xuất lần trước đã được thực hiện đến đâu

| Trang | Đề xuất trước (mục) | Trạng thái | Đánh giá |
|---|---|---|---|
| `s01-11` | Sửa bảng: lỗi gõ, cột "Góp vào", giới hạn của bài 2, ứng dụng, "bản ghi hàng $i$" (4.1) | **Đủ**, theo đúng bảng đề xuất. | Hết lỗi gõ và hết mâu thuẫn với mạch 4. Phép so sánh 1 / 1 / $N$ đã có cột riêng. Còn hai chỗ: tiêu đề "Góp vào" thiếu chủ ngữ (cái gì góp vào?); "khối" trong "MLlib: khối tới ô cần" trùng chữ với khối DFS ở `s01-06` (mục 4.6). |
| `s01-07` | Năm nhãn hình (đợt 1/2, đĩa vào bộ nhớ, «mọi cách: 400 TB», «tùy thiết kế», «đếm ở tác vụ sau») (4.2) | **Đủ.** | Hình đã mang ba lý do còn thiếu ở bản trước. Nhưng chính nhãn «mọi cách: 400 TB» do vòng trước đề xuất lại sai so với mạch 4–5, cần sửa thành mức sàn. Vẫn chưa có nhãn «qua mạng». |
| `s01-02` | Cho "tác vụ", $m$, $r$ một nghĩa; chuyển "(task)" (4.3) | **Phần lớn.** Viết "mỗi tác vụ một máy"; "(task)" đã chuyển về đây. | Gọn. Có thể đọc thành tương ứng một–một giữa tác vụ và máy, trái với ghi chú ($m=200\,000$ tác vụ trên 2 000 máy). $m$, $r$ vẫn không dùng ở trang nào của mạch. |
| `s01-05` | Bảng có tốc độ, lượng mỗi máy đọc, "song song tại chỗ" (4.4) | **Một phần.** Có 35 MB/s và hàng "mỗi máy đọc". Không có "song song tại chỗ". | Phép chia tự kiểm được: tốt. Ô tiêu đề đề xuất trước dài 7 chữ, vượt `CELL6`, nên việc tác giả bỏ là hợp lý. Nhưng ý "tại chỗ" vẫn chưa có trên mặt trang (mục 4.1). |
| `s01-06` | Bốn nhãn: máy hỏng, mất cả tủ, vẫn đọc được, đếm trùng (4.5) | **Đủ.** | Ý thì đủ, nhưng ba trạng thái chồng lên sáu hộp của cùng một hình, nên một bản sao A mang hai trạng thái trái nhau (mục 4.2). |
| `s01-09` | Nhãn «cần $v_1,v_2$», «cần $v_3,v_4$»; khẳng định "một phần $v$" (4.6) | **Đủ.** | Tốt. Mạch 5 đã có chỗ dựa. Chỗ hở "$n$ bản ghi" từ vòng trước vẫn còn. |
| `s01-10` | Dòng "$b_{21}$ phải gửi tới hai nơi", tô ô 7 cùng màu 19 và 43 (4.7) | **Đủ, và làm tốt hơn đề xuất:** dòng nằm trong fragment lời giải nên không lộ đáp án. | Câu "phải gửi tới hai nơi" mặc nhiên coi mỗi ô tính ở một nơi. Đó là thiết kế của mạch 6, và mạch 7 bỏ đúng giả định này (mục 4.4). |
| `s01-01` | Thêm "tính đúng" vào luận điểm (4.8) | **Đủ.** | Khớp với hộp câu hỏi ở `s01-05`. |
| Ngân sách | Giữ 11 trang (4.9) | **Đạt.** | |

Kết quả: 8 trên 9 nhóm đề xuất đã được làm, phần lớn làm đủ. Chỗ còn lại của bản trước là "tại chỗ" ở `s01-05`. Các vấn đề mới chủ yếu nằm ở chất lượng hình: chồng trạng thái ở `s01-06`, nhãn $I$ ở `s01-07`.

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 1 nhận bước 1–3 (bài toán, ví dụ, ứng dụng) cho cả ba bài toán. Các bước 5–9 thuộc mạch 2–7, nên ở mạch này không tính là lệch.

| # | Trang | Lệch | Mức | Đề xuất |
|---|---|---|---|---|
| T1 | `s01-11` | Bước 3 (ứng dụng) gom ở cuối mạch, không đứng ngay sau ví dụ của từng bài toán. Thứ tự cột trong bảng cũng trộn bước: Số hạng ở (bước 4), Góp vào (bước 4), Giới hạn (bước 1), Hệ thống (bước 3). | Thấp | Chấp nhận gom cuối vì ngân sách trang. Đổi thứ tự cột thành **Bài toán · Giới hạn · Hệ thống · Số hạng ở · Góp vào**. Bảng khi đó đi đúng bước 1 → 3 → 4, và dòng khẳng định "mỗi đầu ra là một tổng…" đứng ngay sau hai cột tính chất. Không tốn chữ. |
| T2 | `s01-08` đến `s01-10` | Giới hạn tài nguyên (bước 1) tách khỏi trang bài toán, nằm ở `s01-11`. | Thấp | Chấp nhận, vì trang có hình đã sát trần 30. |
| T3 | `s01-10` | Bước 4 nói "có chứng minh nếu có". Tính chất "một phần tử $B$ góp vào $N$ ô" chỉ được kiểm ở $N=2$, chưa có phép tổng quát (ghi chú có sẵn ở lời giải câu tự kiểm tra 2). | Trung bình | Thêm một dòng công thức hiển thị tổng quát (mục 4.4). Công thức hiển thị không tính vào số đếm. |
| T4 | `s01-09`, `s01-10` | Tính chất (bước 4) xuất hiện trước ứng dụng (bước 3) ở `s01-11`. | Thấp | Chấp nhận: đây là câu mồi NT33 cho mạch 4 và 6. |
| T5 | `s01-07` | Thước đo dựng trên cấu trúc Map/Reduce, trong khi mạch 2 mới giới thiệu cấu trúc này. | Thấp | Đã giảm nhờ nhãn «đợt 1», «đợt 2». Gắn thêm $m=3$, $r=2$ vào hình để ký hiệu ở `s01-02` có chỗ dùng (mục 4.3). |
| T6 | cuối mạch | Bước 10: không có bài tập cuối mạch. Hai câu tự kiểm tra của §1 đã thành dòng "Trực quan." ở `s01-07` và câu hỏi `s01-10`. | Thấp | Chấp nhận. |

**Ứng dụng nêu một lần cho mỗi bài toán: đạt.** Mỗi bài toán có đúng một ô "Hệ thống" ở `s01-11`. Kho web ở `s01-05` và `s01-07` là ví dụ dẫn nhập và dòng thay số, không phải ứng dụng. Tuy vậy, `s01-07` nêu số 400 TB hai lần, một lần ở nhãn «mọi cách: 400 TB» và một lần ở dòng "$I\ge4\cdot10^{14}$ B". Sửa nhãn theo mục 4.3 thì hết lặp.

---

## 4. Những chỗ cần sửa, theo trang

Các mục xếp theo mức ảnh hưởng tới việc sinh viên tự kể lại được. Không thêm trang nào. Số đếm là ước lượng và cần đo lại bằng `chk-sb-dem.py`.

### 4.1 `s01-05`: nói "tại chỗ, cùng lúc" (ưu tiên 1)

Dưới bảng, trước hộp câu hỏi, thêm một dòng:

> "Mỗi máy đọc phần trên đĩa của mình, cùng lúc."

- Dòng này thêm khoảng 9 chữ, số đếm khoảng 39/40.
- Sinh viên kể được: thời gian chia cho 1 000 vì các máy đọc song song, và việc đọc không đi qua mạng. Câu hỏi "ít dữ liệu qua mạng" ngay dưới vì thế có lý do: đọc thì rẻ vì làm tại chỗ, còn gom kết quả mới phải đi qua mạng.
- Ghi chú diễn giả nói "phép tính được đưa tới máy giữ dữ liệu".

### 4.2 `s01-06`: tách hai trạng thái của hình (ưu tiên 1)

**Vấn đề.** Ba bản sao của A nằm ở máy 1 (bị gạch X), máy 3 và máy 4. Hai bản ở máy 3 và 4 viền đậm «vẫn đọc được». Đồng thời "hai bản sao A không được đọc" tô xám. Như vậy ít nhất một hộp vừa viền đậm vừa tô xám, và nhãn «đọc một bản» không chỉ vào hộp nào.

**Đề xuất.** Hình hiện dần theo hai lượt bấm. NT-DSFA-16 (c) cho phép fragment ở mạch mở đầu; cần ghi ngoại lệ `STRUCT` như đã làm ở `s01-10`.

- **Lớp gốc:** hai tủ, bốn máy, khối A ở máy 1, 3, 4, khối B ở máy 1, 2, 3.
- **Fragment 1, «khi hỏng»:** X đỏ trên máy 1 «máy hỏng»; tủ 1 viền nét đứt «mất cả tủ». A ở máy 3, 4 và B ở máy 3 viền đậm «vẫn còn».
- **Fragment 2, «khi đọc»:** một hộp tác vụ đặt ngay trên máy 3; mũi tên ngắn từ bản A ở máy 3 vào tác vụ, nhãn «đọc tại chỗ», kèm «đọc một bản». Hai bản A ở máy 1 và máy 4 tô xám, nhãn «đọc thêm: đếm trùng».

Nếu không muốn thêm fragment, vẽ hai ô con trái và phải trong cùng SVG, tiêu đề «khi hỏng» và «khi đọc». Mặt trang giữ khoảng 30 chữ, vì nhãn không quá 5 âm tiết không tính vào số đếm.

Nhãn «đọc tại chỗ» lặp lại ý của 4.1 bằng hình. Sinh viên thấy bản sao không chỉ để chống hỏng mà còn để tác vụ đọc được ngay trên máy mình. Đó là cầu nối sang dòng "Trực quan." của `s01-07`.

### 4.3 `s01-07`: sửa nhãn $I$, thêm «qua mạng», gắn $m$ và $r$ (ưu tiên 1)

Chỉ sửa nhãn hình `chi-phi-i-h-slide.svg`; mặt trang giữ khoảng 29/30.

- Đổi «mọi cách: 400 TB» thành **«ít nhất cả kho»**. Nhãn này khớp dấu $\ge$ của dòng "Kho web: $I\ge4\cdot10^{14}$ B", bỏ việc nêu 400 TB hai lần và không hứa rằng $I$ cố định. Ghi chú diễn giả thêm: "phần $I$ vượt mức sàn, như bản sao $v$ ở bài nhân ma trận, cũng tùy thiết kế".
- Giữa hai đợt vẽ một dải ngang, nhãn **«mạng»**. Các mũi tên $H$ cắt qua dải này, cùng màu `\tB`. Sinh viên đọc được ngay: $H$ là phần qua mạng mà câu hỏi `s01-05` muốn giảm.
- Dưới nhóm ba hộp Map ghi **«$m=3$»**, dưới nhóm hai hộp Reduce ghi **«$r=2$»**. Ký hiệu ở `s01-02` có chỗ dùng ngay trong mạch 1 (lệch T5).

### 4.4 `s01-10`: tổng quát hóa và nói rõ giả định (ưu tiên 2)

Trong fragment lời giải:

- Thêm dòng thứ ba vào `aligned`: $(AB)_{i1}=a_{i1}\cdot5+a_{i2}\cdot\boxed{7},\quad i=1,\ldots,N$. Đây là công thức hiển thị nên không tính chữ. Sinh viên thấy số 7 nằm trong cả cột 1 của tích, tức đúng $N$ ô. Đây là phép chứng minh của bước 4 (lệch T3).
- Đổi "$b_{21}$ phải gửi tới hai nơi tính hai ô." thành **"Mỗi ô tính một nơi thì $b_{21}$ tới $N$ nơi."** Số đếm từ khoảng 37 lên khoảng 39/40.
  - Câu mới nêu rõ điều kiện "mỗi ô tính một nơi". Mạch 6 dùng đúng điều kiện này, $\rho=N$.
  - Câu mới cũng để ngỏ cách sửa của mạch 7: gom nhiều ô về một nơi. Câu cũ trình bày một hệ quả của thiết kế như thể đó là tính chất của bài toán.

### 4.5 `s01-11`: tiêu đề cột và thứ tự cột (ưu tiên 2)

- Đổi tiêu đề "Góp vào" thành **"Bản ghi góp vào"**. Có thể ghi "1 tổng", "1 tổng", "$N$ tổng" trong ô nếu còn chữ.
- Đổi thứ tự cột theo lệch T1: Bài toán · Giới hạn · Hệ thống · Số hạng ở · Bản ghi góp vào.
- Bù chữ, vì trang đang khoảng 59/60: rút dòng khẳng định thành "Mỗi đầu ra: một tổng, số hạng ở nhiều máy." Rút 3 chữ, bù 2 chữ thêm ở tiêu đề, số đếm khoảng 58.

### 4.6 Chữ "khối" mang ba nghĩa (ưu tiên 3)

Trong 11 trang, "khối" mang ba nghĩa khác nhau:

- `s01-02`: khối đĩa ("quét $F$ khối");
- `s01-06`: khối DFS (chunk);
- `s01-09` (hình bốn khối $2\times2$) và `s01-11` ("MLlib: khối tới ô cần"): khối ma trận.

Ghi chú đã phải giải thích riêng sự khác nhau giữa khối đĩa và khối DFS. Đề xuất:

- `s01-11`: viết "MLlib: khối con tới ô cần";
- hình `s01-09`: ghi «máy 1»…«máy 4» trên bốn phần ma trận, thay vì gọi chúng là "khối";
- ghi chú diễn giả `s01-06` nói một câu phân biệt khối DFS với khối đĩa của Bài 01.

### 4.7 `s01-09` và `s01-08`: nhãn nhỏ, không tốn chữ (ưu tiên 3)

- **`s01-09`:** thêm nhãn «16 bản ghi» cạnh ma trận. Sinh viên thấy được $n=16=N^2$ ở ví dụ này. Ghi chú diễn giả nói "ma trận thưa chỉ lưu số khác 0, nên $n$ có thể nhỏ hơn nhiều so với $N^2$", gắn với PageRank ở `s01-11`.
- **`s01-08`:** tô mũi tên «qua mạng» màu `\tB`, cùng màu với $H$ ở `s01-07`. Đây là biểu diễn thứ hai của $H$ nên được tô màu theo NT32. Thước đo vừa định nghĩa có ngay một chỗ áp dụng trên ví dụ, và dòng dẫn `s02-00` ("$H=5$") có điểm tựa.

### 4.8 `s01-02` (nhỏ)

Viết "mỗi tác vụ chạy trên một máy" thay cho "mỗi tác vụ một máy". Thêm 2 chữ, khoảng 32/40, và tránh cách đọc một–một với máy.

### 4.9 Ngân sách trang (NT-DSFA-16)

Mạch 1 vẫn 11 trang, phần giảng vẫn 72/72. Không thêm trang, nên không cần gộp hay bỏ trang nào.

| Thay đổi | Trang | Cách bù |
|---|---|---|
| Dòng "tại chỗ, cùng lúc" | `s01-05` | Trang chữ, trần 40; khoảng 39. |
| Hai lớp hình, «đọc tại chỗ» | `s01-06` | Nhãn hình hay fragment; số đếm không đổi. Ghi ngoại lệ `STRUCT`. |
| «ít nhất cả kho», «mạng», $m=3$, $r=2$ | `s01-07` | Chỉ nhãn hình. |
| Dòng tổng quát, câu "mỗi ô tính một nơi" | `s01-10` | Công thức hiển thị không tính; câu thay câu; khoảng 39/40. |
| Tiêu đề cột, thứ tự cột | `s01-11` | Rút dòng khẳng định; khoảng 58/60. |
| «16 bản ghi», màu `\tB` | `s01-09`, `s01-08` | Nhãn hình, màu. |

---

## 5. Sau khi sửa, sinh viên kể lại được gì

- **Ý đồ.** Mỗi máy đọc phần trên đĩa của mình, cùng lúc, nên 132 ngày còn 3,2 giờ (`s01-05`), và việc đọc không đi qua mạng (`s01-06`, «đọc tại chỗ»). Máy hỏng thì đọc bản sao khác, và chỉ đọc một bản (`s01-06`). $I$ có mức sàn là cả kho; $H$ là phần qua mạng và tùy thiết kế, nên câu hỏi "ít qua mạng" là câu hỏi về $H$ (`s01-07`).
- **Ba bài toán.** Bài 1: chó 1 + 1 đi qua mạng, theo màu $H$. Bài 2: hàng 4 ở hai máy, mỗi máy cần nửa $v$, ma trận có 16 bản ghi. Bài 3: số 7 nằm trong cả cột 1 của tích, nên tính mỗi ô một nơi thì nó phải tới $N$ nơi.
- **Mở các mạch sau.** Một bản ghi góp vào 1 tổng hay $N$ tổng (`s01-11`). Mức sàn của $I$ và phần $I$ dư (mạch 4–5). "Mỗi ô một nơi" so với gom nhóm ô (mạch 6–7).

---

## 6. Chấm điểm

Tôi chấm bản hiện tại, chưa tính các đề xuất ở mục 4.

- **Tăng so với lần trước:** bảng `s01-11` đã đúng, hình `s01-07` mang được lý do, `s01-05` có phép chia tự kiểm, và fragment `s01-10` đặt đúng chỗ.
- **Chưa đạt 9 ở "Ý đồ của mạch" và "Hiểu trực quan thuật toán":** mục 1 còn các chỗ "không rút ra được" ở `s01-05` ("tại chỗ"), `s01-06` (bản nào được đọc), `s01-07` ($H$ là phần qua mạng), `s01-09` ($n$), `s01-10` (tổng quát $N$) và `s01-11` ("Góp vào" thiếu chủ ngữ).
- **Chưa đạt 9 ở "Liên kết ví dụ–toán":** ý 3 còn hở ở $C=I+H$, và nhãn «mọi cách: 400 TB» gieo hiểu lầm rằng $I$ cố định.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |
