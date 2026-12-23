# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `d163b2b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach1-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà storyboard mạch 1 "Mở đầu", Bài 09, bản sau chỉnh sửa (`lec09-s01-01` … `s01-13`)

Trong báo cáo, mã trang viết tắt: `s01-06` là `lec09-s01-06`. Nhận xét lần trước dùng mã cũ, vì khi ấy mạch có 12 trang. Bản này có 13 trang, nên mã cũ `s01-10`, `s01-11`, `s01-12` nay là `s01-11`, `s01-12`, `s01-13`. Số đếm chữ trong báo cáo là ước lượng tay, cần đo lại bằng `deck_lint.py`.

---

## Kể lại như sinh viên

*Chỉ dựa vào mục "Mặt trang" và hình dự kiến, không dùng ghi chú diễn giả hay trường "Mục đích".*

### 1. Ý đồ của phần này

Một trang web nhận dữ liệu thành dòng và muốn đếm ba thứ:
- số IPv4 khác nhau trong tháng;
- số yêu cầu của một IP;
- số yêu cầu của một IP trong $10^9$ yêu cầu cuối.

Đếm chính xác tốn 512 MiB, $d$ bộ đếm và 125 MB. Câu hỏi là: dùng ít bộ nhớ hơn rất nhiều thì đếm sai bao nhiêu (`s01-05`).

Phần này đi từ một dòng 15 phần tử với bốn câu hỏi (`s01-06`), đặt tên $f_u$, $F_p$ (`s01-07`), rồi nêu hai bài toán. Mỗi bài toán có đặc tả, ví dụ và bảng hệ thống thật: đếm trên toàn dòng (`s01-08`–`s01-10`) và đếm bit 1 trong cửa sổ (`s01-11`–`s01-13`).

Những chỗ em không rút ra được:
- **Hàng giữa của bảng ở `s01-05`.** Ký hiệu $d$ chưa được định nghĩa (đến `s01-07` mới có). "$d$ bộ đếm" không đổi ra byte nên không so được với hai hàng kia. Em cũng không hiểu vì sao đếm yêu cầu của **một** IP lại cần $d$ bộ đếm. Ba hàng lại tính theo ba đơn vị khác nhau: mỗi trang, mọi IP, mỗi IP.
- **512 MiB từ đâu ra** (`s01-05`, `s01-08`). Trang không nói lời giải chính xác giữ gì (một bit cho mỗi địa chỉ, $2^{32}$ bit). `s01-08` vừa nói "ít hơn nhiều so với $d$ phần tử", vừa nói "512 MiB". Nếu chỉ có 1 000 IP thì giữ 1 000 địa chỉ đâu có tốn 512 MiB?

### 2. Các phương pháp xuất hiện

Mạch 1 không có thuật toán chính. Em gặp các lời giải chính xác và tên các cấu trúc gần đúng.

**(a) Lời giải chính xác của bài toán 1** (`s01-06`, `s01-08`)
- Ý tưởng em đoán được: nhớ số lần của từng phần tử. Lý do là ba câu đầu ở `s01-06` tính được từ số lần.
- Cách làm và vì sao tốn 512 MiB: **không rút ra được từ trang chiếu (`s01-08`)**. Trang chỉ có con số, không có cấu trúc (véc-tơ bit hay bảng băm).

**(b) Lời giải chính xác của bài toán 2** (`s01-11`, `s01-12`)
- Từ H3 em kể được: cửa sổ 8 ô trượt sang phải. Bit 16 là 0 nên $y_8$ vẫn bằng 3. Bit 17 cũng là 0, nhưng bit 1 ở vị trí 9 rời cửa sổ nên $y_8$ còn 2.
- Kết luận "bộ đếm tổng không biết, phải nhớ vị trí" đã có trên mặt trang. Em kể lại được.
- Em vẫn không biết vì sao lời giải chính xác tốn 125 MB (giữ $N$ bit cuối, $10^9/8$ byte): **không rút ra được (`s01-11`)**.
- Ở `s01-11`, "dòng bit" xuất hiện đột ngột. Mối nối với câu (4) "a trong 8 vị trí cuối" chỉ hiện ra ở trang sau, qua nhãn "a ↦ 1": **không rút ra được từ `s01-11`**.
- Hai lời giải chính xác khác nhau ở chỗ nào thì em kể được: một bên nhớ số lần, một bên nhớ vị trí (`s01-06` "Câu cuối cần vị trí", `s01-12`).

**(c) Các cấu trúc trong hệ thống thật** (`s01-10`, `s01-13`)
- Redis, BigQuery, Spark dùng HyperLogLog, HyperLogLog++. HyperLogLog là gì và liên quan gì tới Flajolet–Martin: **không rút ra được (`s01-10`)**.
- Bảng không nói các cấu trúc này *gần đúng*. Em có thể hiểu là chúng đếm đúng: **không rút ra được (`s01-10`)**. Count-Min thì em nhận ra nhờ trang "Nội dung".
- Flink `AggregateFunction` "một giá trị mỗi cửa sổ" nghe như đã giải xong bài toán. Vậy cần DGIM làm gì: **không rút ra được (`s01-13`)**.
- Hàng "nhân Linux | tải trung bình | trọng số giảm theo tuổi" là bài toán cửa sổ ở chỗ nào: **không rút ra được (`s01-13`)**.

**(d) Flajolet–Martin, AMS, Count-Min, DGIM, suy giảm** (`s01-03`, `s01-04`): chỉ có tên. Lưới hai cột "Trên toàn dòng" và "Trong cửa sổ" cho em thấy hai nhánh của bài. Ở mạch mở đầu như vậy là hợp lý.

### 3. Các công thức chính

- **Bộ đếm tới $r$ cần $\lceil\log_2(r+1)\rceil$ bit** (`s01-02`). Em đọc được và tính ra 30 bit cho $10^9$. Nhưng con số này không xuất hiện lại ở trang nào của mạch 1, nên em không biết nó dùng vào đâu.
- **Markov** (`s01-02`). Biến $Z\ge0$, ngưỡng $\alpha$: xác suất $Z$ vượt $\alpha$ không quá kỳ vọng chia $\alpha$. Đọc được, nhưng mạch 1 không dùng (chấp nhận được với một trang nhắc lại).
- **$F_p=\sum_u f_u^{\,p}$, $0^0=0$** (`s01-07`):
  - $f_u$ đếm số vị trí mang $u$; $p$ là bậc. Cộng trên mọi $u$, và nhờ $0^0=0$ phần tử vắng mặt không được tính.
  - $F_0=d$ là số phần tử khác nhau, $F_1=r$ là độ dài dòng. Dòng thay số $F_0=4$, $F_1=15$, $F_2=5^2+4^2+3^2+3^2=59$ em theo được.
  - Em kể lại đủ. Riêng câu "bậc cao nhấn phần tử lặp nhiều" là lời phải tin, không có gì để nhìn: trang không cho thấy 25 của $\mathrm a$ lấn 16, 9, 9.
- **$F_2=910$ và $8\,110$** (`s01-09`). Có nhãn cột 10, 9, 90, 1 và hai dòng thay số, nên em tự kiểm được. Câu "đầu ra cần thêm $F_2$" nối được về bài toán. Kể lại đủ.
- **Bảo đảm của bài toán 1** (`s01-08`): $\delta$ là xác suất được phép sai quá mức cho trước. "Mức" tính theo hệ số hay theo lượng thì chưa rõ. Chấp nhận được, vì mạch 2 và 3 sẽ nói.
- **$y_k$, $\widehat y_k$** (`s01-11`). $y_k$ là số bit 1 trong $k$ vị trí cuối, $\widehat y_k$ sai tương đối có chặn. Vì sao cần cả $k$ lẫn $N$ thì **không rút ra được (`s01-11`, `s01-12`)**, vì ví dụ chỉ có $k=N=8$.

**Tóm lại:** so với lần trước, ý 3 đã gần đủ. Các chỗ hổng còn lại tập trung ở **nguồn gốc con số giá** (`s01-05`, `s01-08`, `s01-11`) và **vai trò của cấu trúc trong bảng ứng dụng** (`s01-10`, `s01-13`).

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước (mã cũ) | Trang nay | Đã làm? | Đánh giá |
|---|---|---|---|
| `s01-02`: thay hồ chứa bằng mô hình một lượt và số bit của bộ đếm; việc của sinh viên "30 bit" | `s01-02` | Đủ | Tốt. Còn thiếu một chỗ dùng lại số 30 bit trong mạch (xem `s01-05`). |
| `s01-05`: đưa 512 MiB, 125 MB lên trang | `s01-05` | Đủ, ở dạng tốt hơn đề xuất (bảng ba yêu cầu khớp `s06-02`) | Hàng giữa dùng $d$ trước khi định nghĩa và không đổi ra byte; "của một IP" gây hiểu nhầm; ba đơn vị khác nhau. Bỏ "vài trăm byte" là đúng, vì Count-Min cần $14\,000$ bộ đếm. |
| `s01-06` + `s01-07`: gộp, thêm bảng $f_u^p$, quy ước $0^0=0$, $F_1=r$ | `s01-06`, `s01-07` | Một phần: không gộp; có fragment bốn đáp số, bỏ cột đếm của H1, thêm $0^0=0$ và $F_1=r$ | Bốn vấn đề lần trước đều đã giải quyết. Bảng $f_u$, $f_u^2$ thì không làm, nên "bậc cao nhấn…" vẫn chỉ là câu chữ. Không gộp nên dùng hết chỗ trống: phần giảng nay đúng 72/72. |
| `s01-08`: định lượng "sai", thêm "đọc một lượt", $2^{32}$ bit | `s01-08` | Một phần | Đã có "sai quá mức cho trước với xác suất $\le\delta$" và 512 MiB. Còn thiếu cấu trúc của lời giải chính xác, $2^{32}$ bit và "đọc một lượt". |
| `s01-09`: dòng thay số, nhãn chiều cao cột, câu nối về đầu ra | `s01-09` | Đủ | Tốt. Sinh viên đã tự kiểm được. |
| Trang ứng dụng riêng cho bài toán 1, đặt ngay sau ví dụ | `s01-10` | Có trang, đúng vị trí, chọn nêu `PFMERGE` tại đây | Thiếu tính chất "gần đúng" và câu nối HyperLogLog với Flajolet–Martin (mạch 2). Đây là chỗ hổng mới nặng nhất. |
| `s01-10` cũ: "sai tương đối", 125 MB, "a ↦ 1" | `s01-11` | Phần lớn | Thiếu mối nối với câu (4) trên chính trang và nguồn gốc 125 MB ("giữ $N$ bit cuối"). |
| `s01-11` cũ: vẽ lại H3 thành ba hàng, hàng chữ, kết luận "nhớ vị trí" | `s01-12` | Đủ | Tốt nhất mạch. Mục H3 ở `storyboard-chung.md` §5 chưa ghi hàng chữ $\mathrm{a\,b\,c\ldots}$ và số vị trí, cần đồng bộ. |
| `s01-12` cũ: Flink có số liệu, không gán DGIM, câu nối sang mạch 2 | `s01-13` | Phần lớn: có $86\,400$, có `AggregateFunction`; cột "Cách làm" trung tính | Không có câu nối sang mạch 2. Hàng Linux mới thêm chưa nói được nó là bài toán gì. Hàng `AggregateFunction` dễ bị đọc là "đã giải xong". |
| `s01-04`: hình lộ trình (tùy chọn) | `s01-04` | Thay bằng lưới HTML hai cột | Đủ cho mục đích. |
| Bảng mạch: cột "Đầu ra" khớp mặt trang | chung §1 | Đủ | "Năm con số" và "512 MiB và 125 MB" nay đều có trên mặt trang. |

---

## Kiểm trình tự NT-DSFA-14

Mạch 1 chỉ làm bước 1–3 của hai bài toán, đúng với bố cục của tác giả. Bước 4 (tính chất) của hai bài toán nằm ở `s02-01` và `s04-01`.

| # | Trang | Trình tự chuẩn | Thực tế | Mức |
|---|---|---|---|---|
| L1 | `s01-06`, `s01-07` | bài toán, rồi ví dụ | Ví dụ 09.1 (dòng 15 phần tử) và định nghĩa đứng trước đặc tả `s01-08`. Storyboard ghi đây là "dữ liệu mở bài toán, bước 1". | nhẹ, chấp nhận được |
| L2 | `s01-11` | bài toán 2 nối từ dữ liệu đã đặt | Trường "Mục đích" nói bài toán 2 sinh ra từ câu (4) của `s01-06`, nhưng mặt trang không nhắc. Mối nối cách năm trang, và chỉ lộ ra qua nhãn "a ↦ 1" ở trang sau. | vừa |
| L3 | `s01-09` | ví dụ *của bài toán* (đầu vào, đầu ra, bảo đảm) | Đã có câu "đầu ra cần thêm $F_2$". Vẫn là ví dụ về đại lượng: không cho thấy một ước lượng chấp nhận được, cũng không nói gì về bộ nhớ. | nhẹ (đã cải thiện) |
| L4 | `s01-10` | ứng dụng = vai trò của thuật toán trong hệ thống thật | Cột "Cấu trúc" chỉ ghi tên, không nói cấu trúc đổi sai số lấy bộ nhớ, cũng không nói nó là thuật toán nào của bài. | vừa |
| L5 | `s01-13` | ứng dụng của bài toán 2 | Hàng Linux là ứng dụng của cải tiến ở mạch 5, mặt trang không nói. Hàng Flink nêu cách lưu của hệ thống, không nêu vai trò của cấu trúc gần đúng. Ghi chú không có hệ thống nào dùng DGIM, nên cách này chấp nhận được nếu nói rõ. | vừa |
| L6 | cả bài | ứng dụng chỉ nêu một lần | Cần kiểm các mạch sau không nêu lại thành ứng dụng: `PFMERGE` ở `s02-08` (Nhận xét 09.12), `CMS.INITBYPROB` ở mạch 3 (Nhận xét 09.28, có tên trong danh sách VP-DSFA-10 nên có lẽ có trên mặt trang), nhân Linux ở mạch 5 (Nhận xét 09.40). Nếu có, chỉ được ở dạng điểm cài đặt hay nhắc tên, không thành bảng ứng dụng thứ hai. | cần kiểm |
| L7 | cuối mạch | bài tập cuối mạch | Không có. Câu hỏi ở `s01-12` thay vai này; Bài tập 09.1 chỉ có ở `s06-06`. Storyboard-mạch nên ghi rõ đây là chủ ý. | nhẹ |
| L8 | `s01-13` cuối mạch | liên kết sang mạch sau (NT13) | Mặt trang không có câu chuyển. Mạch 1 kết thúc bằng một bảng, và trang tiêu đề `s02-00` phải gánh mối nối. | nhẹ |

---

## Vấn đề và đề xuất theo trang (theo thứ tự ưu tiên)

### 1. `s01-05`: nói rõ lời giải chính xác giữ gì, bằng cùng một đơn vị
- **Vấn đề:** $d$ chưa được định nghĩa. "Của một IP" mà lại cần $d$ bộ đếm. Ba hàng tính theo ba đơn vị.
- **Đề xuất:** sửa bảng thành `Yêu cầu | Đếm chính xác giữ` (ô số không tính vào số đếm):
  - IPv4 khác nhau trong tháng | $2^{32}$ bit: 512 MiB
  - số yêu cầu của **mỗi** IP | mỗi IP một bộ đếm 30 bit
  - như trên, trong $10^9$ yêu cầu cuối | mỗi IP $10^9$ bit: 125 MB
- Rút câu hỏi thành "**Câu hỏi:** bộ nhớ ít hơn nhiều thì sai bao nhiêu?" để bù số chữ (ước ~40; đo lại).
- **Lợi ích:**
  - Số "30 bit" của `s01-02` được dùng ngay.
  - Nguồn gốc của 512 MiB và 125 MB nằm sẵn trên trang trung tâm.
  - `s06-01` (H18, "$2^{32}$ bit", "$10^9$ bit") đóng bài bằng đúng các con số đã mở bài.

### 2. `s01-08`: nêu hai lời giải chính xác
- **Vấn đề:** hai dòng "ít hơn nhiều so với $d$ phần tử" và "512 MiB" trông như mâu thuẫn. Đây là câu tự kiểm tra 3 của ghi chú.
- **Đề xuất:** gộp hai dòng cuối thành "Bộ nhớ ít hơn nhiều so với đếm chính xác: bảng băm $d$ địa chỉ, hay $2^{32}$ bit (512 MiB)." Câu này lấy từ hàng đầu của Nhận xét 09.3.
- Thêm "đọc một lượt" vào dòng "Đầu vào". Nếu vượt 40, bỏ "cho trước" ở dòng "Đầu ra".

### 3. `s01-10`: nói vai trò của cấu trúc
- **Đề xuất:**
  - Thêm một dòng trên bảng: "Cả ba đổi sai số lấy bộ nhớ nhỏ."
  - Thêm một dòng dưới bảng: "HyperLogLog giữ độ dài đuôi như Flajolet–Martin (mạch 2); Count-Min ở mạch 3." (Nhận xét 09.12)
  - Sửa ô "gộp ngày" thành "gộp ngày thành tháng".
- Ước thêm ~18 chữ; trang bảng còn dưới 40. Sinh viên khi ấy nối được hệ thống với lộ trình của bài.

### 4. `s01-09`: vẽ lại H2 thành hình vuông
Phương án nên làm. Mỗi phần tử là một **hình vuông cạnh $f_u$**, xếp sát nhau trên một đường đáy, hai bảng cùng tỉ lệ (khoảng 4 px mỗi đơn vị):
- **Trái, "đều nhất":** một hình vuông 10×10 và mười hình vuông 9×9. Tổng bề rộng 100, dải thấp 40 px.
- **Phải, "lệch nhất":** một hình vuông 90×90 cao 360 px, cùng mười ô 1×1 nhỏ như chấm.
- **Nhãn (5, trong giới hạn ≤ 7):** "đều nhất", "lệch nhất", "rộng 100", "diện tích 910", "diện tích 8 110".
- **Khẳng định trên mặt trang:** "Số hình $=F_0$, bề rộng $=F_1$, diện tích $=F_2$." Câu này thay "Cùng $F_0$, $F_1$; $F_2$ chênh gần 9 lần." nên số chữ gần như không đổi.

Với cách vẽ này, sinh viên *thấy* ba mômen cùng lúc: cùng 11 hình, cùng bề rộng 100, diện tích chênh gần 9 lần. Đó chính là "bậc cao nhấn phần tử lặp nhiều".

Phương án tối thiểu: giữ biểu đồ cột, đổi nhãn "9" thành "10 × 9" và "1" thành "10 × 1", vẫn 7 nhãn.

### 5. `s01-07`: thêm bảng tần suất
- **Đề xuất:** thay dòng thay số hiển thị bằng bảng HTML `$u$ | $f_u$ | $f_u^2$`:
  - $\mathrm a$ | 5 | 25
  - $\mathrm b$ | 4 | 16
  - $\mathrm c$ | 3 | 9
  - $\mathrm d$ | 3 | 9
  - hàng tổng: 4 hàng ($F_0$) | 15 ($F_1$) | 59 ($F_2$)
- Ô 25 viền đậm. Ô số không tính vào số đếm; ước 36 lên ~38.
- **Lợi ích:**
  - Sinh viên thấy ngay $\mathrm a$ chiếm 25/59 của $F_2$ nhưng chỉ 5/15 của $F_1$, tức dòng "Trực quan." có thứ để nhìn.
  - Bảng này chính là lời giải chính xác của bài toán 1 ("$d$ bộ đếm"), nên đặt sẵn ý cho `s01-08`.

### 6. `s01-11`: nối với câu (4)
- **Đề xuất:** "**Đầu vào:** dòng bit ($\mathrm a$ thành 1); cửa sổ trượt (sliding window) $N$ bit; truy vấn $k\le N$." Thêm ~3 chữ, ước 37 lên ~40.
- Nguồn gốc 125 MB đã đưa lên `s01-05` (đề xuất 1), nên dòng cuối giữ nguyên.

### 7. `s01-12`: chi tiết H3
- Lớp 0 có hàng số vị trí 1–17, ô 16 và 17 để trống nét đứt kèm "?". Như vậy câu hỏi nằm ngay trên hình, và "bit 9" ở lời giải được định vị.
- Lớp 2 thêm một nhãn "tổng vẫn 5", đặt cạnh "y₈ = 2". Tổng 7 nhãn, vừa giới hạn. Sinh viên khi ấy *thấy* bộ đếm tổng đứng yên trong khi $y_8$ giảm. Đó là lời giải bằng hình, không chỉ bằng chữ.
- Đồng bộ mục H3 ở `storyboard-chung.md` §5 với quyết định của `s01-12`: hàng chữ, số vị trí, nhãn mới.
- Kiểm `SVGLABEL5`: hai nhãn "y₈ = 3" ở hai hàng liền nhau phải cách nhau hơn 1,5 lần cỡ chữ hoặc lệch $x$.

### 8. `s01-13`: nói rõ vì sao bảng chưa đóng bài toán
- **Đề xuất:**
  - Sửa ô "một giá trị mỗi cửa sổ" thành "một giá trị mỗi cửa sổ, $86\,400$ giá trị mỗi khóa". Số này suy thẳng từ hàng trên: mỗi lúc có $86\,400$ cửa sổ đang mở.
  - Sửa ô "trọng số giảm theo tuổi" thành "trọng số giảm theo tuổi (mạch 5)".
  - Thêm một câu chuyển dưới bảng: "Mạch 2–5 thay các con số này bằng vài nghìn bit." Câu này khớp H18: 147 bit và $2\,130$ bit.

### 9. `s01-06`: nói nửa còn lại của khẳng định
- **Đề xuất:** thay "Câu cuối cần vị trí." bằng "Câu 1–3: số lần; câu 4: vị trí." Bỏ chữ "của" ở câu 2 để giữ ≤ 30.
- **Nhỏ:** H1 tô sẵn năm ô $\mathrm a$, và tô đậm hơn ba ô trong ngoặc, ngay ở trạng thái đầu. Câu 2 và câu 4 vì thế thành đếm ô tô màu. Nếu muốn sinh viên thật sự đếm, chỉ để viền đậm ba ô trong ngoặc hiện cùng fragment thứ tư (fragment được phép ở trang này).

### Cân trần trang
- Mọi đề xuất trên **không thêm trang**. Mạch 1 giữ 13 trang; phần giảng giữ 72, đúng trần NT-DSFA-16.
- Bản này đã dùng hết chỗ trống, vì không gộp `s01-06` với `s01-07`. Mọi trang thêm sau này phải kèm một trang gộp. Ứng viên sẵn có là gộp `s01-06` với `s01-07`: chuyển bảng $f_u$ của đề xuất 5 vào làm fragment cuối của `s01-06`.

---

## Chấm điểm

- "Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9, vì phần Kể lại còn các ô "không rút ra được" ở `s01-05`, `s01-08`, `s01-10`, `s01-11`, `s01-13`.
- "Liên kết ví dụ–toán" dưới 9, vì ý 3 còn hở ở hai chỗ: vai của $k$ so với $N$, và số 30 bit không được dùng lại.
- So với lần trước, tăng rõ nhất là mạch dẫn dắt (thứ tự bài toán → ví dụ → ứng dụng nay đúng cho cả hai bài toán) và liên kết ví dụ–toán ($0^0=0$, $F_1=r$, dòng thay số của H2).
- Storyboard ghi ba tiêu chí được miễn ở vòng rà; ở đây vẫn chấm theo yêu cầu.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7 |
