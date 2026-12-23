# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `2615e9b` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 5,0; Mạch dẫn dắt 6,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 5,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà storyboard mạch 1 "Mở đầu", Bài 09 (`lec09-s01-01` … `s01-12`)

Mã trang viết tắt: `s01-06` là `lec09-s01-06`. Số đếm chữ trong báo cáo là ước lượng tay, cần đo lại bằng `deck_lint.py`.

---

## Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" và hình dự kiến; không dùng ghi chú diễn giả, ghi chú bài giảng hay trường "Mục đích".)*

### 1. Ý đồ của phần này

Dữ liệu đến thành dòng. Mỗi phần tử chỉ được đọc một lần, và bộ nhớ chỉ có vài trăm byte. Với điều kiện đó, em muốn đếm hai thứ: có bao nhiêu địa chỉ IPv4 khác nhau, và có bao nhiêu lượt truy cập gần đây. Câu hỏi là đếm như vậy thì sai bao nhiêu (`s01-05`).

Phần này đi từ một dòng 15 phần tử nhỏ (`s01-06`), đặt tên cho các đại lượng $f_u$, $F_0$, $F_1$, $F_2$ (`s01-07`), rồi nêu hai bài toán: đếm trên toàn dòng (`s01-08`, `s01-09`) và đếm bit 1 trong cửa sổ trượt (`s01-10`, `s01-11`). Cuối cùng là bảng hệ thống thật (`s01-12`).

Có ba điều em không rút ra được từ trang chiếu:

- **Vì sao đếm chính xác là không được** (`s01-05`, `s01-08`, `s01-10`). Không trang nào của mạch 1 cho biết lời giải chính xác tốn bao nhiêu bộ nhớ. Em có câu "vài trăm byte" nhưng không biết so với cái gì. Con số 512 MiB đã bị dời sang `s02-01`, còn 125 MB chỉ nằm trong ghi chú. Bảng mạch thì lại ghi đầu ra của mạch 1 là "lời giải chính xác tốn 512 MiB và 125 MB".
- **"Sai nhiều" là sai bao nhiêu** (`s01-08`) và **"gần" là gần thế nào** (`s01-10`): không rút ra được.
- **Vì sao một hệ thống cần $F_2$**, ngoài câu "đo mức lặp" (`s01-09`): không rút ra được.

### 2. Các phương pháp xuất hiện trong mạch

Mạch 1 không có thuật toán chính. Các "phương pháp" em gặp như sau.

**(a) Lời giải chính xác cho bài toán 1** (`s01-08`)
- Ý tưởng trong một câu: chỉ đoán được là "giữ mọi phần tử đã gặp", từ cụm "ít hơn nhiều so với $d$ phần tử".
- Cách làm từng bước, cấu trúc nào, tốn bao nhiêu: **không rút ra được từ trang chiếu (`s01-08`)**. Bảng của Nhận xét 09.3 đã bị chuyển sang ghi chú diễn giả.
- Hệ quả: việc của sinh viên ở `s01-08` ("nêu một lời giải chính xác và bộ nhớ của nó") không có đáp án ở đâu trên trang chiếu.

**(b) Lời giải chính xác cho bài toán 2** (`s01-10`, `s01-11`)
- Từ hình H3, em kể được: cửa sổ dời sang phải; khi bit 17 đến, bit 1 ở vị trí 9 rời cửa sổ, nên $y_8$ giảm từ 3 xuống 2 dù bit mới là 0.
- Từ đó em đoán được rằng một bộ đếm tổng là không đủ. Nhưng trang không nói ra kết luận này.
- Cách đếm đúng (giữ $N$ bit cuối) và giá của nó (125 MB mỗi URL): **không rút ra được từ trang chiếu (`s01-10`, `s01-11`)**.

**(c) Các cấu trúc gần đúng trong hệ thống thật** (`s01-12`)
- Em biết có Redis `PFCOUNT` đếm người ghé một trang, có "Redis Count-min" "có thể đếm thừa", có Flink "giữ mọi phần tử".
- Cấu trúc trong Redis, BigQuery, Spark là gì, liên quan gì tới các thuật toán sẽ học, và nó làm gì trong hệ thống: **không rút ra được từ trang chiếu (`s01-12`)**.
- Cột "Việc" ở mỗi hàng nói một kiểu khác nhau: hàng thì là thứ được đếm, hàng thì là tính chất, hàng thì là chi phí.

**(d) Flajolet–Martin, AMS, Count-Min, DGIM, suy giảm** (`s01-03`, `s01-04`): chỉ có tên. Điều này hợp lý ở mạch mở đầu.

### 3. Các công thức chính

**Markov** (`s01-02`): $Z$ không âm, $\alpha$ là ngưỡng. Xác suất $Z$ vượt $\alpha$ không quá kỳ vọng chia $\alpha$; với $\mathbb E[Z]=4$, $\alpha=8$ thì được $1/2$. Em đọc được công thức, nhưng nó phục vụ gì trong mạch này thì **không rút ra được từ trang chiếu (`s01-02`)**: mạch 1 không dùng nó.

**$F_p=\sum_{u}f_u^{\,p}$** (`s01-07`):
- $f_u$ đếm số vị trí mang $u$. Lũy thừa $p$ ("bậc") làm phần tử lặp nhiều nặng hơn. Cộng trên mọi $u$ của $\mathcal U$.
- Dòng thay số $F_2=5^2+4^2+3^2+3^2=59$ thì em theo được.
- Còn "$F_0=d$" thì em tự tính ra sai: theo đúng công thức, $\sum_{u\in\mathcal U}f_u^0$ cộng 1 cho cả phần tử *không* xuất hiện, nên ra $\lvert\mathcal U\rvert$. Quy ước $0^0=0$ không có trên trang: **không rút ra được (`s01-07`)**.
- Trang cũng không nói $F_1$ là độ dài dòng. Em chỉ thấy con số 15.

**Bảo đảm của bài toán 1** (`s01-08`): $\delta$ là xác suất được phép thất bại. "Thất bại" nghĩa là sai bao nhiêu (theo hệ số hay theo lượng): **không rút ra được (`s01-08`)**.

**$y_k$, $\widehat y_k$** (`s01-10`): $y_k$ là số bit 1 trong $k$ vị trí cuối, $N$ là độ dài cửa sổ. Em không biết vì sao cần cả $k$ lẫn $N$: ví dụ `s01-11` chỉ có $k=N=8$. Mức "gần" được bảo đảm là bao nhiêu: **không rút ra được (`s01-10`)**.

**$F_2=910$ và $8\,110$** (`s01-09`): các nhãn của H2 không ghi chiều cao cột, cũng không có dòng thay số. Em phải đọc trục để tự dựng lại $10^2+10\cdot9^2$. Việc của sinh viên ("tính $F_2$ từ hai biểu đồ") chỉ làm được nếu trục đủ rõ.

---

## Kiểm trình tự NT-DSFA-14

Theo storyboard, mạch 1 chỉ làm bước 1–3 của hai bài toán. Bước 4 trở đi nằm ở `s02-01` (bài toán 1) và `s04-01` (bài toán 2). Các chỗ lệch:

| # | Trang | Trình tự chuẩn | Thực tế | Mức |
|---|---|---|---|---|
| L1 | `s01-06`, `s01-07` | bài toán, rồi ví dụ | Dữ liệu ví dụ (dòng 15 phần tử) và định nghĩa đại lượng đứng **trước** đặc tả bài toán `s01-08`. Bài toán 1 chạy theo thứ tự ví dụ → định nghĩa → bài toán → ví dụ. | vừa: chấp nhận được nếu ghi rõ đây là "dữ liệu đặt bài toán" thuộc bước 1 |
| L2 | `s01-09` | ví dụ **của bài toán** (đầu vào → đầu ra kèm bảo đảm → bộ nhớ) | Đây là ví dụ của **đại lượng** $F_2$. Nó không cho thấy một câu trả lời chấp nhận được trông thế nào, cũng không nói gì về bộ nhớ. | vừa |
| L3 | `s01-12` | Bài toán 1: bài toán → ví dụ → **ứng dụng** → tính chất | Ứng dụng của bài toán 1 đứng **sau** đặc tả và ví dụ của bài toán 2 (`s01-10`, `s01-11`). Sinh viên học bài toán 2 rồi mới quay lại hệ thống của bài toán 1. | nặng |
| L4 | `s01-12`, hàng Flink | ứng dụng = vai trò của thuật toán trong hệ thống thật | Hàng Flink nêu **chi phí của lời giải chính xác**, không nêu vai trò của một cấu trúc gần đúng. Quyết định không gán DGIM cho Flink là đúng, nhưng mặt trang phải nói rõ điều đó; nếu không, cột "Việc" dễ được đọc thành "Flink dùng DGIM". | vừa |
| L5 | `s01-08`, `s01-10` | Bài toán nêu đủ giới hạn | Thiếu "số phép mỗi phần tử không tăng theo $r$", thiếu "$\lvert\mathcal U\rvert$ bit" (`s01-08`) và "mỗi bit xử lý trước bit sau" (`s01-10`). Thiếu giá của lời giải chính xác, là thứ khiến giới hạn này có ý nghĩa. | vừa |
| L6 | cuối mạch | bài tập cuối mạch | Mạch 1 không có bài tập; câu hỏi `s01-11` đóng vai này. Bài tập 09.1 (mômen; bảng tần suất không trả lời được câu hỏi cửa sổ) khớp đúng mạch 1 nhưng chỉ có ở bài về nhà `s06-06`. | nhẹ: chấp nhận được với mạch giới thiệu, nên ghi rõ là cố ý |
| L7 | `s01-02` | tiên quyết dùng ngay | Hồ chứa, Markov, cận hợp không được dùng ở mạch 1. Thứ thật sự dùng ngay (mô hình đọc một lượt; bộ đếm tới $r$ cần $\lceil\log_2(r+1)\rceil$ bit) thì không có trên mặt trang, dù trường "Mục đích" có nhắc "thuật toán dòng". | vừa (không phải lệch NT-DSFA-14, mà là lệch NT11 "dùng ngay") |

Yêu cầu "mỗi bài toán nêu ứng dụng một lần ở mạch 1" được đáp ứng: có đúng một bảng cho hai bài toán. Chỗ lệch nằm ở **vị trí** của bảng (L3), không ở số lần. Nếu đưa `PFMERGE` lên mặt trang (xem bên dưới), cần kiểm để `s02-08` (phép gộp của $R$) không nêu lại `PFMERGE` thành ứng dụng lần hai.

---

## Vấn đề và đề xuất theo trang

### `s01-02` — Tiên quyết
- **Vấn đề:** L7. Việc của sinh viên (chặn $\Pr[Z\ge8]$) không nối với câu hỏi "bao nhiêu byte" của mạch.
- **Đề xuất:**
  - Thay dòng hồ chứa bằng: "**Nhắc lại:** thuật toán dòng đọc mỗi phần tử một lần, chỉ giữ trạng thái; bộ đếm tới $r$ cần $\lceil\log_2(r+1)\rceil$ bit."
  - Giữ dòng hiển thị Markov và cụm "cận hợp, độc lập".
  - Đổi việc của sinh viên thành "bộ đếm tới $10^9$ cần mấy bit?" (đáp án 30, câu ôn nhanh 1 của ghi chú). Câu này dẫn thẳng vào phép tính bộ nhớ ở `s01-05`, `s01-08`.
  - Hồ chứa để "Nhắc lại" tại chỗ ở `s03-10` (Nhận xét 09.21). Số đếm gần như không đổi (~33).

### `s01-05` — Vấn đề trung tâm
- **Vấn đề:** chỉ có ngân sách "vài trăm byte" mà không có mốc so sánh. Việc của sinh viên ("đoán cần bao nhiêu byte") không khớp với mặt trang, vì trang đã cho sẵn con số.
- **Đề xuất:** giữ một hộp, hai đoạn:
  - "**Câu hỏi:** đếm chính xác tốn 512 MiB mỗi trang web, 125 MB mỗi URL." (~13)
  - "Đọc mỗi phần tử một lần, giữ vài trăm byte: đếm sai bao nhiêu?" (~13)
  - Đây là mâu thuẫn trung tâm của bài, nói bằng số. Nó cũng khớp với H18 (`s06-03`) ở cuối bài: mở bằng con số nào thì đóng bằng con số đó. `s02-01` khi ấy chỉ cần nhắc lại 512 MiB.

### `s01-06` + `s01-07` — Dòng 15 phần tử; tần suất và mômen
- **Vấn đề:**
  1. Tiêu đề hứa "bốn câu hỏi đếm", nhưng mặt trang chỉ cho hai đáp số (4 và 3). "Ba số đầu" nói tới những số không có trên trang (5 và 59).
  2. Không có fragment, nên cột đếm của H1 hiện ngay và việc "đếm trước khi xem" bị lộ đáp án.
  3. Thiếu quy ước $0^0=0$ (sinh viên sẽ tính $F_0=\lvert\mathcal U\rvert$) và thiếu "$F_1=r$".
  4. Dòng thay số chỉ khai triển $F_2$, còn $F_0$, $F_1$ thì không.
- **Đề xuất: gộp hai trang thành một**, "Dòng mười lăm phần tử: tần suất và mômen". Đây là trang được gộp để bù cho trang ứng dụng tách ra ở dưới.
  - **Hình H1** giữ nguyên dải 15 ô, số vị trí, ngoặc "8 vị trí cuối", nhãn "3 lần". Bỏ bốn nhãn "a: 5" … ở bên phải, vì bảng dưới đây thay chúng.
  - **Bảng HTML** `u | f_u | f_u^0 | f_u^1 | f_u^2`: hàng $\mathrm a$: 5, 1, 5, 25; $\mathrm b$: 4, 1, 4, 16; $\mathrm c$: 3, 1, 3, 9; $\mathrm d$: 3, 1, 3, 9; hàng "tổng": —, $F_0=4$, $F_1=15$, $F_2=59$.
  - Ô số không tính vào số đếm. Đặt cột $f_u^2$ cạnh cột $f_u^1$ thì sinh viên **thấy** ngay ô 25 của $\mathrm a$ lấn hẳn các ô khác. Đó chính là "bậc cao nhấn phần tử lặp nhiều", không cần câu chữ.
  - **Mặt trang:**
    - "**Định nghĩa.** Tần suất (frequency) $f_u$: số vị trí mang $u$; mômen (moment) bậc $p$, quy ước $0^0=0$:"
    - công thức $F_p$ với hai nhãn như cũ
    - "Ba tổng chỉ cần cột $f_u$; $\mathrm a$ trong 8 vị trí cuối cần vị trí."
    - Ước ~30, sát trần có hình.
  - Dòng "**Trực quan.**" chuyển sang `s01-09`, nơi H2 minh họa đúng ý đó.
  - Việc của sinh viên đổi thành "điền cột $f_u^2$ trước khi đọc hàng tổng".
  - **Rủi ro:** trang đặc. Nếu `deck_lint.py` báo vượt 30, rút câu cuối vào nhãn hình ("3 lần, cần vị trí").

### `s01-08` — Bài toán đếm trên toàn dòng
- **Vấn đề:** L5. "Sai nhiều" không định lượng. Việc của sinh viên không có đáp án trên trang.
- **Đề xuất:**
  - "**Đầu vào:** dòng trên $\mathcal U$, đọc một lượt."
  - "**Đầu ra:** ước lượng $F_0$, $F_2$ hay $f_u$; sai quá mức cho trước với xác suất $\le\delta$."
  - "Bộ nhớ ít hơn nhiều so với $d$ phần tử; đếm chính xác cần $2^{32}$ bit, 512 MiB."
  - Ước ~39. Giới hạn "số phép mỗi phần tử không tăng theo $r$" để ở ghi chú diễn giả nếu chạm trần.

### `s01-09` — Hai dòng cùng $d$, khác $F_2$
- **Vấn đề:** L2. H2 không ghi chiều cao cột, nên dòng "$F_2$ chênh gần 9 lần" phải tin chứ không tự kiểm được.
- **Đề xuất:**
  - Thêm hai dòng thay số hiển thị (không tính số đếm): $F_2=10^2+10\cdot9^2=910$ và $F_2=90^2+10\cdot1^2=8\,110$.
  - Trên H2, ghi "10", "9" trên cột trái và "90", "1" trên cột phải (4 nhãn, tổng 7 nhãn).
  - Thay câu "$F_2$ đo mức lặp mà $F_0$ không thấy" bằng hai câu nối về đầu ra của bài toán:
    - "Biết $F_0$, $F_1$ chưa tách được hai dòng: đầu ra cần thêm $F_2$."
    - "**Trực quan.** Bậc cao nhấn phần tử lặp nhiều."
  - Như vậy trang trở thành ví dụ *của bài toán*: cùng đầu vào thì đầu ra nào phân biệt được hai dòng.

### Trang mới sau `s01-09` — Ứng dụng của bài toán đếm trên toàn dòng (tách từ `s01-12`)
- **Vấn đề:** L3. Cột "Việc" không nói vai trò của cấu trúc. Sinh viên không biết HyperLogLog liên quan gì tới bài học.
- **Đề xuất:** bảng `Hệ thống | Đếm gì | Cấu trúc, đổi lại`:
  - Redis `PFADD`, `PFCOUNT` | người khác nhau ghé một trang | HyperLogLog; gần đúng
  - BigQuery `HLL_COUNT.*`, Spark `approx_count_distinct` | giá trị khác nhau của một cột | HyperLogLog++; gần đúng
  - Redis `CMS.INCRBY`, `CMS.QUERY` | lượt của từng khóa | Count-min; có thể đếm thừa
- Một dòng dưới bảng: "HyperLogLog giữ độ dài đuôi như Flajolet–Martin (mạch 2); Count-min là phác thảo của mạch 3." Câu này lấy từ Nhận xét 09.12, và nó nối hệ thống với lộ trình bài học.
- `PFMERGE` (gộp ngày thành tháng) là vai trò đáng nêu, nhưng chỉ nêu ở **một** nơi: tại đây hoặc ở `s02-08`.

### `s01-10` — Bài toán đếm bit 1 trong cửa sổ trượt
- **Vấn đề:**
  - Liên kết với câu hỏi thứ tư ở `s01-06` nằm cách bốn trang, và mặt trang không nhắc lại.
  - "Gần" không định lượng.
  - Phép đổi $\mathrm a\mapsto1$ (việc của sinh viên) không có trên trang.
- **Đề xuất:**
  - "**Đầu ra:** $\widehat y_k$ sai tương đối không quá mức cho trước so với $y_k$, số bit 1 ở $k$ vị trí cuối."
  - Thêm "Đếm chính xác giữ $N$ bit cuối: $N=10^9$ cần 125 MB." (~10, tổng ~35)
  - Phép đổi $\mathrm a\mapsto1$ đưa vào H3 (xem dưới) để giữ trần.

### `s01-11` — Ví dụ: cửa sổ trên dòng bit của $\mathrm a$
- **Vấn đề:**
  1. Fragment chỉ được thêm, không ẩn. Vì vậy ba khung cửa sổ (8–15, 9–16, 10–17) và ba nhãn $y_8$ chồng lên **cùng một dải ô**. Ở trạng thái cuối, sinh viên khó biết khung nào ứng với lúc nào.
  2. Hình không cho thấy bit 1 đến từ $\mathrm a$.
  3. Kết luận then chốt ("một bộ đếm tổng không đủ, phải nhớ vị trí") không có trên mặt trang.
- **Đề xuất vẽ lại H3 thành ba hàng xếp dọc:**
  - **Lớp 0:** hàng chữ $\mathrm{a\,b\,c\,b\,d\,a\ldots}$ phía trên, nhãn "a ↦ 1". Hàng bit tại $r=15$ với khung vị trí 8–15, nhãn "N = 8", "y₈ = 3".
  - **Lớp 1:** hàng $r=16$ ngay dưới, thêm ô 16 = 0, khung 9–16, nhãn "y₈ = 3".
  - **Lớp 2:** hàng $r=17$, khung 10–17, ô 9 nét đứt nhãn "rời", nhãn "y₈ = 2".
  - Ô vị trí 9 viền đậm ở cả ba hàng. Tổng 6 nhãn. Trạng thái cuối là một bảng vết đọc được từ trên xuống, đúng tinh thần NT23.
- **Mặt trang:**
  - "**Câu hỏi:** bit 16, 17 đều là 0; $y_8$ sau mỗi bit?"
  - Fragment cuối: "**Lời giải:** 3, rồi 2: bit 1 ở vị trí 9 rời cửa sổ; bộ đếm tổng không biết điều này, phải nhớ vị trí." (~30 khi hiện hết)

### `s01-12` — Ứng dụng của bài toán cửa sổ
- **Vấn đề:** L4. Một hàng Flink với "giữ mọi phần tử" không có số liệu và dễ bị đọc thành "Flink dùng DGIM".
- **Đề xuất:**
  - "Apache Flink, hàm cửa sổ cần mọi phần tử: cửa sổ một ngày trượt mỗi giây lưu mỗi phần tử trong $86\,400$ cửa sổ."
  - "Flink không dùng DGIM; hàm gộp dần (`AggregateFunction`) giữ một giá trị mỗi cửa sổ."
  - Câu nối sang mạch 2: "Mạch 2–5 thay 512 MiB và 125 MB bằng vài trăm byte."

### `s01-04` — Nội dung (tùy chọn)
- Thêm một hình nhỏ `lo-trinh-slide.svg` cạnh danh sách, làm lại ý của `note-cau-truc-chuong-09.svg` (NT25: không sửa hình gốc của ghi chú):
  - cột "toàn dòng" gồm mạch 2 → mạch 3, mũi tên nhãn "lũy thừa của 2";
  - cột "cửa sổ" gồm mạch 4 → mạch 5, mũi tên nhãn "biên cứng".
- Sinh viên khi ấy thấy được bài học đi từ đâu tới đâu. Nếu `deck_lint.py` áp trần 30 cho trang có hình kể cả với tiêu đề CAP60, đặt hình này ở `s01-12` thay cho câu nối.

---

## Phương án sắp lại mạch 1 (vẫn 12 trang; phần giảng vẫn 71 ≤ 72)

| Thứ tự | Trang | Bước NT-DSFA-14 | Thay đổi |
|---|---|---|---|
| 1 | `s01-01` Bìa | khung | — |
| 2 | `s01-02` Tiên quyết | khung | đổi nội dung nhắc lại (L7) |
| 3 | `s01-03` Mục tiêu | khung | — |
| 4 | `s01-04` Nội dung | khung | thêm hình lộ trình (tùy chọn) |
| 5 | `s01-05` Vấn đề trung tâm | khung | thêm 512 MiB, 125 MB |
| 6 | `s01-06` (**gộp `s01-06` + `s01-07`**) | bước 1 bài toán 1 (dữ liệu, đại lượng) | H1 cộng bảng $f_u^p$, có $0^0=0$ |
| 7 | `s01-08` Bài toán 1 | bước 1 | định lượng "sai", thêm giá lời giải chính xác |
| 8 | `s01-09` Ví dụ bài toán 1 | bước 2 | thêm dòng thay số, câu nối về đầu ra |
| 9 | **mới:** Ứng dụng bài toán 1 | bước 3 | ba hàng hệ thống, nối tới mạch 2, 3 |
| 10 | `s01-10` Bài toán 2 | bước 1 | định lượng "gần", thêm bộ đệm vòng |
| 11 | `s01-11` Ví dụ bài toán 2 | bước 2, câu hỏi của mạch | H3 vẽ thành ba hàng, kết luận "nhớ vị trí" |
| 12 | `s01-12` Ứng dụng bài toán 2 | bước 3 | chỉ Flink, có số liệu, câu nối sang mạch 2 |

**Cân trần:** thêm một trang (ứng dụng bài toán 1) và gộp `s01-07` vào `s01-06`. Mạch 1 giữ 12 trang, phần giảng giữ 71. Sau thay đổi, mỗi bài toán đi đúng thứ tự bài toán → ví dụ → ứng dụng, rồi sang tính chất ở `s02-01` và `s04-01`.

Cần cập nhật theo:
- bảng mạch: cột "Đầu ra" phải khớp với mặt trang, nay đã có 512 MiB và 125 MB;
- quyết định ở `s01-08` ("số 512 MiB đứng trên `s02-01`").

---

## Chấm điểm

Hai tiêu chí "Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9, vì phần Kể lại có các ô "không rút ra được" ở `s01-05`, `s01-08`, `s01-10`, `s01-12`. "Liên kết ví dụ–toán" dưới 9, vì ý 3 hỏng ở $F_0$ (thiếu $0^0=0$), ở $\delta$ và "gần", và ở dòng thay số của H2. Storyboard ghi ba tiêu chí được miễn ở vòng rà; ở đây vẫn chấm theo yêu cầu.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 5,5 |
