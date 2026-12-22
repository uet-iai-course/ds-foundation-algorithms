# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `e1f7819` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-gd3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 12, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Rà lại storyboard Bài 12, phần kế hoạch chung (`storyboard-chung.md`, bản sửa v2)

## 0. Phạm vi

- Tệp vẫn dừng ở tiêu đề mục 6 "Từng trang", nên **không trang nào có mục "Mặt trang"**. Tệp cũng dẫn tới các mục 10–14, nhưng các mục đó không có trong tệp. Đề xuất Đ15 lần trước (thêm mục 6) chưa thấy kết quả trong tệp được gửi.
- Mục **Kể lại như sinh viên** chỉ dùng những gì chắc chắn lên mặt trang:
  - hình dự kiến (mục 5);
  - chú giải, dòng thay số, dòng "Trực quan." của công thức trung tâm (mục 4);
  - tên các listing.
- Nhật ký sửa ở đầu tệp (dòng 10–18) cho biết trang nào *được hứa* thêm gì. Tôi dùng nó để kiểm việc sửa, không dùng như mặt trang.
- Mã trang viết theo tệp: `sKK-mm`, ứng với `lec12-sKK-mm`.

---

## 1. Kể lại như sinh viên

### 1.1 Ý đồ của bài

> "Bảng đăng ký học 400 khối nằm trên đĩa. Giờ cao điểm có 100 truy vấn mỗi giây, nên mỗi truy vấn chỉ được 10 ms (vạch trên `s01-04b`), mà quét cả bảng mất 44 ms. Trên đĩa, cái đắt là nhảy tới chỗ mới (định vị 4 ms), không phải đọc khối (0,1 ms). Vì vậy tìm nhị phân đọc 3 khối vẫn thua quét đọc 4 khối (`s01-08`, mỗi thanh tách hai màu). Có hai việc phải làm nhanh: tìm theo một khóa hay một khoảng, và gộp nhiều điều kiện để chỉ đọc khối chứa phần giao (`s01-09`: chỉ đọc khối 3). Bài đi từ quét và tìm nhị phân, qua chỉ mục nhiều mức, tới B+-Tree rồi băm; sau đó là trộn danh sách, bitmap, chỉ mục đảo; cuối cùng so năm cách cho 100 truy vấn (`s06-01`)."

So với lần trước, phần này kể được nhiều hơn hẳn nhờ hình `s01-08` và `s01-09`. Còn ba chỗ **không rút ra được từ trang chiếu**:

- **Câu hỏi trung tâm thành một câu.** Bảng mạch ghi "đặt câu hỏi: cấu trúc nào chỉ ra các khối cần đọc" nhưng không giao cho trang nào. `s01-05` chỉ được tả là "hai câu ≤ 20 từ", và hình `chapter-structure` "không có bản trang chiếu".
- **Lộ trình.** Không có gì cho sinh viên biết vì sao sau B+-Tree lại sang băm, rồi đổi sang bài toán 2 ở `s04-00`. Chưa có bản đồ "loại điều kiện → mạch".
- **`s01-04b` gây hai thắc mắc.**
  - Nhãn "B+-Tree, đệm 8,2 ms" dùng hai khái niệm chưa học, và đưa luôn đáp số của mạch 2.
  - Thanh "tìm nhị phân 36,9 ms" nhanh hơn quét 44 ms. Ba trang sau, `s01-08` lại cho thấy tìm nhị phân *chậm* hơn quét (12,3 so với 4,4 ms). Không trang nào giải thích chênh lệch này: tệp 4 khối thì tìm nhị phân thua, tệp 400 khối thì chỉ nhanh hơn 7,1 ms.

### 1.2 Từng phương pháp

**QUÉT** (`s01-07`, listing `s02-02`)
- Ý tưởng: đọc liền mọi khối từ đầu.
- Các bước: định vị một lần, đọc khối 1, 2, 3, 4, kiểm từng bản ghi. Kể được.
- Vì sao dùng: đây là mốc so sánh, 44 ms trên `takes`. Kể được.

**TÌM-NHỊ-PHÂN-KHỐI** (`s02-03` ▶)
- Ý tưởng: đọc khối giữa, so $v$ với `Kmin` và `Kmax` của khối, rồi bỏ một nửa.
- Các bước: hình hiện dần ngoặc $[1,4]$, rồi $[3,4]$, rồi $[4,4]$; khối giữa 2, 3, 4 viền đậm; nhãn "v > Kmax", "lo ← 3", "thấy 76766". Kể được từng bước.
- Khác quét: đọc ít khối hơn, nhưng mỗi khối một lần định vị (`s01-08`). Kể được.

**Chỉ mục thưa, chỉ mục nhiều mức** (`s02-04`, `s02-05`)
- Quy tắc chọn mục đã có trên hình: "khóa ≤ v lớn nhất", mục (45565, 3), tìm 58583. Hình có ba tầng 1, 100, 10 000 khối. Khối tràn có nhãn "theo con trỏ: +1 khối". Kể được.
- Đây là chỗ sửa tốt so với lần trước.

**B+-Tree: cấu trúc và ý tưởng** (`s02-06`)
- Hình: cây $n=4$, khung phóng ba khoảng của [Einstein | Gold]. Sinh viên kể được tính chất khoảng.
- Không rút ra được từ trang chiếu (`s02-06`):
  - quy tắc cân bằng: "nút đầy từ một nửa; quá đầy thì chia đôi; cây chỉ cao thêm khi gốc chia". Câu ý tưởng "gọi tên bốn tính chất" có thể chứa ý này, nhưng tệp không cho đọc câu đó;
  - lý do cây thấp: thực tế một nút là một khối chứa khoảng 100 khóa, trong khi hình chỉ có $n=4$.

**TÌM, TÌM-KHOẢNG** (`s02-09` ▶)
- Đường Katz ①②③, đường El Said a–d, bốn tên tô nền, Mozart gạch "dừng". Kể được đủ.

**CHÈN** (`s02-12` ▶)
- Kể được qua các hàng trạng thái: lá tạm 4 khóa, "thừa 1"; "chép Kim"; cha 5 con, "thừa 1"; "chuyển Gold"; gốc [Gold | Mozart], "3 con: dừng".
- Không rút ra được từ trang chiếu:
  - lớp 0 ghi "sau Adams", nhưng lần chèn Adams không có ở trang nào (`s02-12`);
  - vì sao lá thì *chép* còn nút trong thì *chuyển*: hai chữ chỉ là nhãn (`s02-11`, `s02-12`).

**Băm tĩnh** (`s03-01`, `s03-02` ▶)
- Ý tưởng: tính thùng từ khóa rồi đọc đúng thùng đó.
- Các bước: tám thùng; mỗi mã có tổng chữ số ghi bên dưới; thùng 5 tràn; tìm 22222 tốn "1 khối", tìm 98345 tốn "2 khối". Kể được.
- Phép "mod 8" không có trên nhãn hình, nhưng suy được từ "tám thùng".

**Băm mở rộng** (`s03-03` tới `s03-07`)
- Ý tưởng: chọn thùng bằng $g$ bit đầu; thùng tràn thì dùng thêm một bit để chia nó.
- Các bước: kể được nhờ nhãn thủ tục trên từng hàng trạng thái và bit đang xét đóng khung. Katz tách mà không nhân đôi. Brandt vào thùng tràn với nhãn "cùng giá trị băm". Lớp 4 đã ghi Califieri, Singh, Crick.
- Không rút ra được từ trang chiếu:
  - **vì sao cần băm mở rộng** (`s03-03`): bảng tăng lên 100 000 bản ghi thì chuỗi tràn dài 9 khối, còn băm lại tốn $2\cdot400$ lần truyền;
  - **giới hạn với truy vấn khoảng**: 52 ms > 44 ms. Số này chỉ có ở bảng mạch và liên kết 5 → 6, không ở trang hay hình nào.

**TRỘN** (`s04-02`, `s04-03` ▶)
- Hình mới cho thấy hai mũi tên $i$, $j$ tiến dần, ô đã vượt qua tô xám, số rơi vào dải $\cap$, $\cup$, $\setminus$. Thao tác "tiến phía nhỏ hơn" giờ nhìn thấy được. Đây là chỗ sửa tốt nhất của bản này.
- Không rút ra được từ trang chiếu:
  - câu ý tưởng: không trang nào được giao;
  - lớp 7 đổi sang dữ liệu khác ($[2,9]$, $[9,12]$). Sinh viên không biết dải kết quả lúc đó thuộc truy vấn nào (`s04-03`).

**Bitmap: VÀ, HOẶC, KHÔNG** (`s05-01`, `s05-03` ▶)
- Kể được đủ: OR hai hàng khoa; AND ra 3 ô; xóa bản ghi 4; "đã xóa, bù thành 1"; AND với $E$ ra 8 ô.

**Chỉ mục đảo** (`s05-04`)
- Kể được: mỗi từ có một danh sách tăng dần. Hai thanh ($10^6$ bit so với 64 000 bit) giải thích vì sao quay lại danh sách.
- Không rút ra được từ trang chiếu: chữ "đảo" nghĩa là gì. Hình thiếu cột tài liệu ("data clean", …), nên không thấy phép đảo từ "tài liệu → từ" thành "từ → tài liệu".

**TRỘN-LẦN-LƯỢT** (`s05-05`, `s05-06` ▶)
- Kể được: danh sách đếm $D$ sau mỗi lần trộn, cuối cùng tô các ô có số lần ≥ 2. Lý do tốn kém đã có trong dòng "Trực quan.".
- Không rút ra được từ trang chiếu: cách sửa điểm yếu này. Phần giảng không trỏ sang `s07-09`.

**Chọn cấu trúc** (`s06-01`)
- Kể được: năm thanh cho 100 truy vấn; đường $(4+m)\cdot4{,}1$ cắt vạch 44 ms.
- Có một số tự mâu thuẫn trên cùng hình (xem 1.3).

### 1.3 Từng công thức

| Công thức (trang) | Sinh viên kể được | Không rút ra được, hoặc mâu thuẫn |
|---|---|---|
| $b\,t_T+S\,t_S$ (`s01-06`) | (1) số khối truyền nhân thời gian truyền; (2) số lần định vị nhân thời gian định vị; thay số 44 ms; "định vị bằng 40 lần truyền" | Ghi chú §2.1 nói "một lần đọc ngẫu nhiên bằng 41 lần truyền". Cả hai số đều đúng, nhưng tệp không cho biết `s02-01` viết thế nào |
| $(\lfloor\log_2b_r\rfloor+1)(t_S+t_T)$ (`s02-03`) | (1) số vòng; (2) giá một lần đọc rời; 12,3 ms và 36,9 ms; "mỗi vòng bỏ nửa đoạn" | Không ai nói ra vì sao 36,9 < 44 còn 12,3 > 4,4 |
| $(h_i+1)(t_S+t_T)$ (`s02-15`) | Mỗi mức một khối, cộng khối bản ghi; 16,4 / 20,5 / 8,2 ms | $h_i=4$ của `takes` vẫn không được suy ra: `s02-17` thay số với $n=4$ và với $n=100$, $N=10^6$, không với $n=20$, $N=10\,000$ |
| $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ (`s02-16`) | Đường xuống lá đầu, các lá giữa, lá cuối | Dòng thay số "$3+1+1=5\le6$" lấy số nút đếm thật đặt vào chỗ của số hạng (2). Theo công thức, số hạng (2) bằng $\lfloor4/2\rfloor=2$, nên cận là $3+2+1=6$. Sinh viên sẽ không khớp được (2) với 1 |
| $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$ (`s02-17`) | Gốc 2 con, mỗi mức nhân ít nhất $\lceil n/2\rceil$; ba cây ít khóa nhất 4, 8, 16 | Như trên: thiếu thay số `takes` |
| $(1+c)(t_S+t_T)$; $f_r/(1+d)$ (`s03-02`) | Thùng cộng $c$ thùng tràn; tốt nhất, xấu nhất, kỳ vọng; 20,8 < 25 | Đủ |
| $2^{g-g_j}$ (`s03-09`) | Số bit tự do sau tiền tố; [Mozart] 1, 2, 4 | Đủ |
| $2t_S+(b_1+b_2)t_T$; số phép so (`s04-05`) | (1) mỗi danh sách một lần định vị; (2) truyền $b_1+b_2$ khối; 8,2 ms; 5 phép so | Không có dòng "Trực quan." cho cận $\lvert L_1\rvert+\lvert L_2\rvert-1$. Số 8,2 ms trùng với B+-Tree có bộ đệm, dễ lẫn |
| $\lceil n_r/w\rceil$ (`s05-02`) | Một phép trên từ máy xử lý $w$ vị trí; 313 | Đủ |
| $T(q+1)/2-T/q$ (`s05-06`) | $5\le10$; $\approx16{,}5\,T$; mỗi định danh của $L(x_1)$ bị so $q-1$ lần | Vì sao lần trộn thứ $i$ tốn khoảng $iT/q$ (danh sách đếm dài dần) |
| $(4+m)\cdot4{,}1$ (`s06-01`, hình) | Chi phí qua chỉ mục tăng theo $m$; quét không đổi | Mũi tên "$m=2\,000$: ≥ 8 646,9 ms" đặt trên đường $(4+m)\cdot4{,}1$. Đọc đường đó tại $m=2\,000$ ra 8 216,4 ms; con số 8 646,9 là $(109+2\,000)\cdot4{,}1$ của Tình huống 12.2. Nhãn "giao tại $m=6$" cũng chưa chính xác: $m=6$ tốn 41 ms, $m=7$ tốn 45,1 ms, nên phải nói "rẻ hơn khi $m\le6$" |

---

## 2. Đối chiếu với nhận xét lần trước

| Đề xuất | Trạng thái | Đánh giá |
|---|---|---|
| Đ1 Bản đồ bài, câu hỏi trung tâm, câu hỏi dẫn đường ở `s0K-00` | **Chưa** | Câu hỏi trung tâm vẫn chỉ nằm trong bảng mạch. `s01-05` không có hình. Trang tiêu đề mạch không có câu hỏi |
| Đ2 Thước "ngân sách một giây" | Một phần | Vạch "10 ms mỗi lượt" ở `s01-04b` và năm thanh ở `s06-01` là đúng hướng. Nhưng `s01-04b` vẫn đưa trước 8,2 ms và còn thêm 36,9 ms. Hai hình dùng hai đơn vị (ms mỗi lượt, ms cho 100 lượt), không cùng thước |
| Đ3 Thang chi phí lặp lại qua các mạch | Một phần | Thang chỉ xuất hiện ở đầu bài và cuối bài. Ở `s02-15`, `s03-02`, `s03-10` không thêm thanh |
| Đ4 Tách màu thanh `s01-08` | **Đã làm, tốt** | 4 + 0,4 và 12 + 0,3, tô `term-b` và `term-a`, có nhãn chữ. `s01-06` có dòng thay số |
| Đ5 Bước ý tưởng của B+-Tree | Một phần | Có câu ý tưởng ở `s02-06` và khung phóng ba khoảng. Chưa có hình đối chiếu "khối tràn / chia đôi" và chưa có phản ví dụ đổi $P_2$, $P_3$ |
| Đ6 Ví dụ Adams, chép và chuyển | **Chưa** | Lớp 0 vẫn là "sau Adams". "Chép", "chuyển" chỉ là nhãn |
| Đ7 Phụ thuộc ngược trong mạch 2 | Phần lớn | `s02-17` đã lên trước `s02-15`. Có tốt nhất và xấu nhất của phép chèn (Lamport 5 ≤ 7) và có bộ nhớ. **Thiếu thay số `takes` với $n=20$**, nên phụ thuộc vẫn còn về nội dung |
| Đ8 Mạch 3 | Một phần | Đã có: ba trường hợp và $f_r/(1+d)$ ở `s03-02`; lớp 4 của `s03-07`; nhãn "cùng giá trị băm"; câu về băm mở rộng ở `s03-11`. **Chưa có:** trang hay hình cho 52 ms; cầu nối "100 000 bản ghi → chuỗi 9 khối". `s03-04` thành trang ▶ thay vì gộp trang, nên không có chỗ cho §3.4 |
| Đ9 Vòng tập hợp → danh sách → hàng bit | Phần lớn | Hình `s01-09` và `s05-01` (Ví dụ 12.21) tốt. `s04-01` không dùng lại hình, và mạch 4 vẫn đổi truy vấn mà không báo |
| Đ10 Chạy tay TRỘN có hình | **Đã làm, tốt** | Bảng đánh giá ở `s04-05` đủ. Lưu ý lớp 7 trộn hai bộ dữ liệu, và dải $\cup$ không có số trong ghi chú (P1) |
| Đ11 Hình chỉ mục đảo | Phần lớn | Có danh sách và hai thanh cùng tỉ lệ. Thiếu cột tài liệu |
| Đ12 Cuối mạch 5 | Một phần | Có "vai trò của $k$". Chưa có hình bậc thang và chưa trỏ sang cấu trúc heap |
| Đ13 Dòng "Trong hệ thật:" tại chỗ | **Chưa** | Bảng `s01-10` vẫn nêu tên cấu trúc trước khi sinh viên học chúng |
| Đ14 Cây quyết định ở mạch 6 | Bị bác (giữ bảng) | Ô phải mới của `s06-01` ($m\le6$, Tình huống 12.2) bù lại tốt cho phần "giả thiết hỏng", nhưng mang lỗi số nêu ở 1.3 |
| Đ15 Sửa nhỏ | Một phần | "chỉ mục bitmap" đã viết thường; `s03-11` đã có câu về băm mở rộng. Chênh 40/41 chưa rõ. Mục 6 vẫn chưa có trong tệp |

Các ý khác của lần trước:

- **Đã sửa:**
  - liên kết 2 → 3 nêu cả 20,5 ms và 8,2 ms;
  - liên kết 4 → 5 nói phép so sánh và phép trên từ máy cùng là một phép toán;
  - thuật ngữ "bộ đệm" xuất hiện từ `s01-04b`;
  - cầu nối bitmap → chỉ mục đảo (hai thanh ở `s05-04`).
- **Chưa sửa:**
  - câu hỏi dẫn đường ở `s02-00`;
  - liên kết băm tĩnh → băm mở rộng;
  - phản ví dụ: kế hoạch hình chưa có phản ví dụ nào;
  - chi phí bitmap đặt trước chạy tay (`s05-02` trước `s05-03`).

---

## 3. Mạch truyện

### 3.1 Thứ tự các mạch

Thứ tự 1 → 2 → 3 (bài toán 1) → 4 → 5 (bài toán 2) → 6 → 7 vẫn hợp lý. Xương sống số liệu trên `takes` mạnh hơn lần trước: 44 → 36,9 → 20,5 → 8,2 → 4,1 ms, rồi 10 000 phép so sánh → 313 phép AND, rồi năm thanh ở `s06-01`. Còn ba chỗ hụt:

1. **Chỗ gãy 3 → 4.** Sinh viên chuyển từ "một khóa" sang "nhiều điều kiện" mà không có tín hiệu nào. Bài toán 2 đã treo từ `s01-09` (khoảng 76 phút).
2. **Mạch 4 mở bằng truy vấn khác `s01-09`** (Comp. Sci. và lương từ 90 000, so với Finance và 80 000), mà không trang nào nói ra điều đó.
3. **Mạch 3 hứa nhưng không giao.** Bảng mạch hứa đầu ra "52 ms cho truy vấn khoảng" và đóng góp "vì sao B+-Tree vẫn giữ truy vấn khoảng". Mười hai trang của mạch 3 (`s03-00` tới `s03-11`) không có trang nào cho §3.4. Liên kết 5 → 6 và bảng `s06-02` lại dùng kết quả này.

### 3.2 Câu hỏi và đầu ra từng mạch

| Mạch | Nhận xét |
|---|---|
| 1 | Câu hỏi `s01-07` ("cách nào đọc xong trước") là câu đoán có đáp án ngược trực giác, rất tốt. Câu hỏi trung tâm của bài vẫn chưa có trang |
| 2 | Câu hỏi nằm ở `s02-12` (trang 13 trên 19) và là một bước tính. Giữ được theo quyết định E9, nhưng `s02-00` cần một câu hỏi dẫn đường. Đầu ra đủ, trừ thay số $h_i=4$ |
| 3 | Câu hỏi `s03-07` tốt. Đầu ra 52 ms không có trang. Trạng thái cuối của `s03-07` ("8 mục, 5 thùng") dừng **trước Kim**; nếu câu thêm ở `s03-11` là câu tự kiểm tra 2 của ghi chú (chèn Music), câu đó cần trạng thái *sau* Kim (6 thùng, [Kim] ở 010, 011), và trạng thái này không trang nào vẽ |
| 4 | Câu hỏi `s04-03` tốt. Đầu ra "chỉ đọc khối của phần giao" chưa được nói ra trên hình: lớp cuối nên ghi "∩ = {11}: chỉ đọc khối 4" để khớp với "chỉ đọc khối 3" của `s01-09` |
| 5 | Câu hỏi `s05-03` tốt. Mạch kết thúc với một thuật toán đã biết là kém mà không trỏ tới cách sửa |
| 6 | `s06-01` trả lời câu hỏi trung tâm có điều kiện ($m\le6$), tốt, nhưng cần sửa nhãn số (mục 1.3) |

### 3.3 Liên kết

- 1 → 2, 2 → 3 và 4 → 5 tốt và có số.
- 3 → 4 chỉ là câu chuyển, không có giới hạn nào mở ra mạch sau (đề xuất P1).
- 5 → 6 dựa vào kết quả 52 ms chưa được trình bày (đề xuất P3).

---

## 4. Kiểm trình tự NT-DSFA-14

| Bước | B+-Tree (chính) | Băm tĩnh (phụ) | Băm mở rộng (vòng đủ) | TRỘN (chính) | Bitmap (phụ) | Chỉ mục đảo (phụ) | TRỘN-LẦN-LƯỢT (phụ) |
|---|---|---|---|---|---|---|---|
| Bài toán | `s01-06` ✓ | chung | chung | `s01-09` ✓ | chung | chung | `s05-05` ✓ |
| Ví dụ | `s01-07`, `s01-08` ✓ | trong `s03-02` | `s03-03` ✓ | `s01-09`, nhưng khác dữ liệu chạy tay | `s05-01` ✓ | `s05-04` ✓ | `s05-06` |
| Ứng dụng | **`s01-04b` đứng trước bài toán**; `s01-10` ✓ | — | **thiếu** (băm dùng cho chỉ mục trong bộ nhớ, §1.3) | `s01-10` ✓ | `s01-10` | `s01-10` | `s01-10` |
| Tính chất | `s02-01` tới `s02-05`, **xen listing và chạy tay của QUÉT, TÌM-NHỊ-PHÂN-KHỐI**; `s02-06` gọi lại bốn tính chất ✓ | — | lý do "tệp lớn dần" **thiếu** | `s04-01` ✓, chỉ có chữ | — | — | `s05-05` ✓ |
| Ý tưởng | `s02-06` ✓ (câu) | **không giao** | **không giao**: ví dụ `s03-03` đứng thay ý tưởng | **không giao** | `s05-01` ✓ | hình `s05-04`, không có câu | `s05-05` ✓ |
| Mã giả → chạy tay | `s02-08` → `s02-09` ✓; `s02-10`, `s02-11` → `s02-12` ✓ (thiếu Adams) | `s03-01` → `s03-02` ✓ | `s03-04` ▶, `s03-05` → `s03-06`, `s03-07` ✓ | `s04-02` → `s04-03` ✓ (lớp 7 lẫn dữ liệu) | `s05-02` → `s05-03`; **chi phí đặt trước chạy tay** | dùng lại TRỘN, chấp nhận được | `s05-05` → `s05-06` ✓ |
| Cài đặt | `s02-13` ✓ | — | `s03-08` ✓ | `s04-04` ✓ | — | — | — |
| Bất biến | `s02-14`, `s02-15` ✓ | `s03-02` ✓ | `s03-09` ✓ | `s04-05` ✓ | — | — | `s05-05` ✓ |
| Thời gian: tốt nhất, xấu nhất, trung bình | ✓ (chèn 1 tới $2h_i+1$; có và không có bộ đệm; khoảng) | ✓ ba trường hợp | `s03-10`: **thiếu xấu nhất** (tách liên tiếp, chuỗi tràn) | ✓ (từ $\min$ tới $\lvert L_1\rvert+\lvert L_2\rvert-1$) | ✓ | hai thanh | ✓ cận |
| Bộ nhớ | ✓ | $n_B=480$ | theo MĐ 12.30 | ✓ | $(n_A+1)n_r$ không có trên bảng công thức | ✓ | — |
| Cải tiến | mạch 3 ✓ | băm mở rộng ✓ | — | mạch 5 ✓ | — | — | **K-TRONG-Q chỉ ở recitation, không có lời trỏ** |
| Bài tập cuối mạch | `s02-18` ✓ | `s03-11` ✓ | `s03-11` (câu thêm) | `s04-06` ✓ | `s05-07`, **đặt sau chỉ mục đảo** | — | — |

Các chỗ lệch:

- **Ứng dụng đứng trước bài toán** (`s01-04b` trước `s01-06`). Chấp nhận được như trang tình huống mở đầu (NT-DSFA-13), với điều kiện trang này không đưa đáp số (đề xuất P2).
- **Thiếu bước ý tưởng** của TRỘN (thuật toán chính), băm mở rộng (vòng đủ) và băm tĩnh. Mục 2 chỉ ghi câu ý tưởng cho `s02-06`, `s05-01`, `s05-05`.
- **Bước tính chất của mạch 2 xen listing và chạy tay của hai cách cơ sở.** Đây là quyết định đã ghi ở mục 0, và cách mỗi trang mang một tính chất kèm một hình là hợp lý. Để bước này rõ, tiêu đề `s02-01`, `s02-03`, `s02-04`, `s02-05` nên là câu nêu tính chất, để câu ở `s02-06` gọi lại được.
- **Chi phí bitmap đứng trước chạy tay** (`s05-02` trước `s05-03`).
- **Chạy tay chèn B+-Tree bắt đầu ở giữa** ("sau Adams"). Lần chèn đơn giản nhất, chỉ TÁCH-LÁ, bị bỏ qua.
- **Chưa có phản ví dụ nào** trên deck: đổi $P_2$, $P_3$; (I3) bị phá; bitmap một bit mỗi khối; $L(\text{data})=[2,1]$. Ghi chú có đủ cả bốn.

---

## 5. Đề xuất, xếp theo mức ưu tiên

**P1. Câu hỏi trung tâm và "bảng lộ trình rỗng"** (`s01-05`, `s06-02`, mọi `s0K-00`)
- Bảng tổng kết được giữ theo quyết định của điều phối viên, nên dùng chính khung bảng đó làm bản đồ.
- `s01-05`: câu hỏi trung tâm "Cấu trúc nào chỉ ra khối cần đọc, để mỗi truy vấn đọc vài khối thay cho 400?", và bên dưới là bảng năm hàng:
  - một giá trị (ID = 76766) — mạch 2, 3;
  - một khoảng (El Said ≤ tên ≤ Kim) — mạch 2;
  - nhiều điều kiện trên thuộc tính ít giá trị (Finance và 80 000) — mạch 4, 5;
  - từ khóa (data và clean) — mạch 5;
  - khớp phần lớn bảng — mạch 6.

  Hai cột "cấu trúc" và "chi phí" để trống.
- `s06-02` là cùng bảng đó, đã điền.
- Mỗi `s0K-00` tô hàng đang học, kèm một số kế thừa và một câu hỏi:
  - `s02-00`: "Tìm nhị phân trên `takes`: 9 lần định vị, 36,9 ms. Làm sao chỉ định vị vài lần, kể cả khi tệp nhận bản ghi mới?"
  - `s03-00`: "B+-Tree: 5 khối, 20,5 ms. Đọc 1 khối được không?"
  - `s04-00`: "Hai chỉ mục trả hai tập con trỏ. Làm sao chỉ đọc khối của phần giao?"
  - `s05-00`: "TRỘN: tới 10 000 phép so sánh. Làm ít hơn được không?"

**P2. `s01-04b` không đưa đáp số**
- Giữ thanh quét 44 ms và vạch 10 ms; hai làn còn lại để thanh nét đứt "?".
- Con số 36,9 ms chuyển về `s02-03`. Ở đó thêm một dòng: "4 khối: thua quét 7,9 ms; 400 khối: nhanh hơn 7,1 ms. Số khối giảm theo log, nhưng mỗi khối là một lần định vị."
- `s06-01` ghi trên vạch 1 000 ms: "= 10 ms mỗi truy vấn", để khớp với `s01-04b`.

**P3. Nội dung §3.4 và cầu nối sang băm mở rộng** (không thêm trang)
- `s03-02` (trang ▶, được dùng fragment): fragment cuối ghi "`takes` tăng lên 100 000 bản ghi, vẫn 480 thùng: khoảng 208 bản ghi mỗi thùng, chuỗi 9 khối; băm lại tốn $2\cdot400$ lần truyền."
- `s03-03`: câu ý tưởng "Chọn thùng bằng $g$ bit đầu; thùng tràn thì dùng thêm một bit để chia nó."
- `s03-10`, cột phải, hình nhỏ:
  - trái: ba mã 10101, 12121, 15151 trong khoảng [10 000, 20 000], mũi tên tỏa ra thùng 3, 7, 5, ghi tổng chữ số 3, 7, 13 dưới mỗi mã;
  - phải: ba mã đó nằm liền trên một lá B+-Tree;
  - chú thích: "băm: đọc cả 480 thùng, 4 + 480·0,1 = 52 ms > 44 ms quét".
- Thêm một dòng "Trong hệ thật: phần lớn hệ dùng băm cho chỉ mục trong bộ nhớ."

**P4. Sửa số và nhãn**
- `s02-16`: tách thành hai dòng, "đếm thật: 3 + 1 + 1 = 5 nút" và "cận: $3+\lfloor4/2\rfloor+1=6$", kèm câu "cận coi lá giữa chỉ đầy một nửa (2 khóa); lá giữa thật có 3 khóa".
- `s02-17`: thêm dòng `takes`: $n=20$, $\lceil20/2\rceil=10$, $\lceil\log_{10}10\,000\rceil=4$, rồi chuyển sang `s02-15`.
- `s06-01`: đổi nhãn thành "$(109+2\,000)\cdot4{,}1\ge8\,646{,}9$ ms (đọc cả lá)", hoặc dùng đúng giá trị trên đường, 8 216,4 ms. "Giao tại $m=6$" đổi thành "rẻ hơn quét khi $m\le6$ (41 ms); $m=7$: 45,1 ms".
- `s02-01`: ghi cả "định vị = 40 lần truyền" và "đọc ngẫu nhiên = 41 lần truyền".
- `s04-05`: viết "8,2 ms để đọc hai danh sách", tránh lẫn với 8,2 ms của B+-Tree; thêm dòng "Trực quan. Mỗi lần so, ít nhất một con trỏ tiến."

**P5. Adams, chép và chuyển** (`s02-11`, `s02-12`)
- Lớp 0 của `bplus-lamport-run` có một ô nhỏ cố định "Adams: [Brandt, Califieri, Crick] thành [Adams, Brandt] [Califieri, Crick]; chép Califieri; cha 4 con; dừng". Ô này đứng trước cây "sau Adams", nên không phạm quy tắc "fragment chỉ thêm".
- Hàng "chép Kim" thêm nhãn "Kim ở lá và ở cha". Hàng "chuyển Gold" thêm nhãn "Gold chỉ còn ở gốc".
- `s02-11` thêm một dòng ngoài `<pre>`: "Lá giữ mọi khóa cho chuỗi lá; nút trong chỉ dẫn đường."

**P6. Câu ý tưởng cho TRỘN và băm tĩnh**
- `s04-02`, dòng dẫn: "Cho hai con trỏ đi song song trên hai danh sách đã xếp, luôn tiến con trỏ ở phía nhỏ hơn."
- `s03-01`: "Tính thùng từ khóa, rồi đọc đúng thùng đó."

**P7. Dọn `merge-run`** (`s04-03`) và mở mạch 4 bằng hình (`s04-01`)
- Bỏ lớp 7, hoặc đưa ví dụ "phần còn lại" của Ví dụ 12.5 thành một hàng riêng có tiêu đề.
- Dải $\cup$: thêm vết $\cup$ vào ghi chú theo P1, hoặc bỏ dải này.
- Lớp cuối ghi "∩ = {11}, Brandt: chỉ đọc khối 4".
- `s04-01` dùng lại bố cục `instructor-ids-blocks`: Comp. Sci. tô ô 1, 7, 11; lương từ 90 000 tô ô 2, 4, 11; ô 11 viền đậm. Nhãn "từng điều kiện: 3 khối; giao trước: 1 khối". Hình này minh họa tính chất 2 và báo việc đổi truy vấn so với `s01-09`.

**P8. Cuối mạch 5** (`s05-04`, `s05-06`, `s05-02`)
- `s05-04`: thêm cột trái "tài liệu 1: data clean; 2: data base; 3: clean base" và mũi tên "đảo".
- `s05-06`: thêm hình bậc thang, $q-1$ cột cao $2T/q,\dots,qT/q$, nhãn "danh sách đếm dài dần". Fragment cuối: "Ý tưởng sửa: giữ một phần tử của mỗi danh sách trong một cấu trúc heap; mỗi định danh qua heap một lần (Bài tập 12.15)".
- `s05-02`: chuyển dòng chi phí $\lceil n_r/w\rceil$ xuống fragment cuối của `s05-03`.

**P9. Dòng "Trong hệ thật:"** (một dòng, ở trang đánh giá)
- `s02-15`: chỉ mục khóa chính được tra ở mỗi lần chèn.
- `s04-05`: giao tập con trỏ khi xử lý phép chọn hội.
- `s05-02`: đếm trong phân tích dữ liệu.
- `s05-06`: máy tìm kiếm trả tài liệu chứa ít nhất $k$ trong $q$ từ.

**P10. Ít nhất hai phản ví dụ**, đặt ở trang không dùng fragment:
- `s02-07`: ô nhỏ "đổi $P_2$, $P_3$: tìm Katz dừng ở [Einstein, El Said]";
- `s03-09`: thêm hàng "đổi thành [Srinivasan] ở 0, [Mozart, Wu] ở 1: (I3) hỏng, tra Mozart báo không có".

**P11. Kiểm tính nhất quán của mạch 3**
- Nếu `s03-11` hỏi chèn Music, cho `s03-07` thêm lớp "Kim" (6 thùng). Nếu không, đổi câu hỏi theo trạng thái "8 mục, 5 thùng".

**P12. Gửi kèm mục 6** (và các mục 10–14 được dẫn) trong vòng rà sau. Không có mục 6, ba tiêu chí có điều kiện không thể đạt 9.

---

## 6. Chấm điểm

Bản sửa cải thiện rõ phần hình. Các hình chạy tay mới ở `s02-03`, `s02-09`, `s03-02`, `s03-06`, `s03-07`, `s04-03`, `s05-03`, `s05-06`, cùng `s01-08`, `s01-09`, `s05-01`, `s05-04`, `s06-01`, giúp sinh viên kể được phần lớn các thuật toán.

Mục Kể lại như sinh viên vẫn chưa làm được đầy đủ:
- tệp không có mục "Mặt trang";
- câu hỏi trung tâm và lộ trình chưa lên trang;
- chưa có lý do cần băm mở rộng, giới hạn 52 ms, chép/chuyển và Adams;
- ý 3 có ba chỗ số không khớp (`s02-16`, `s02-17`, `s06-01`).

Vì vậy ba tiêu chí có điều kiện đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8 |
