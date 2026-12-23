# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `022f7c2` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 4: Đếm bit 1 trong cửa sổ trượt, thuật toán DGIM (`lec09-s04-00` … `s04-12`)

## Kể lại như sinh viên

*(Đóng vai sinh viên lần đầu học phần này. Tôi chỉ đọc mục "Mặt trang" và phần mô tả hình của 13 trang.)*

### 1. Ý đồ của phần này

Phần này đếm số bit 1 trong một cửa sổ trượt của dòng bit. `s04-01` cho thấy một thuật toán tất định giữ ít hơn $N$ bit thì sẽ trả sai trên một dòng nào đó, nên muốn tiết kiệm bộ nhớ thì phải chấp nhận sai. DGIM thay cả cửa sổ bằng "vài chục thùng" và sai không quá một nửa đáp số (`s04-00`). Mạch đi theo thứ tự: không thể đếm đúng gọn, nhóm bit 1 thành thùng, sáu quy tắc, cập nhật và truy vấn, chạy tay, cài đặt, chứng minh, chi phí, sai số 50%, bài tập.

- **Không rút ra được từ trang chiếu (`s04-00`, `s04-01`):** $y_k$, $k$, $N$ nghĩa là gì. Mặt trang chỉ ghi "có dòng sai $y_N$", không nhắc định nghĩa.
- **Không rút ra được từ trang chiếu (`s04-01`, `s04-09`):** vì sao phải giải bài này. Trong cả mạch, sinh viên không gặp con số "$N=10^9$, mỗi URL 125 MB". `s04-09` có "2 130" bit nhưng không có gì để so.

### 2. Từng phương pháp

**(a) Lập luận "ít trạng thái hơn số cửa sổ" (`s04-01`, H11)**

- **Ý tưởng trong một câu:** có nhiều cửa sổ hơn số trạng thái, nên hai cửa sổ khác nhau phải chung một trạng thái.
- **Các bước:** có $2^N$ cửa sổ, còn trạng thái dưới $N$ bit chỉ có dưới $2^N$ giá trị, nên có hai cửa sổ chung một $\sigma$. Ví dụ `1001` và `0101` đều có 2 bit 1, nên lúc này chưa thấy sai. Thêm một bit 0, chỗ khác nhau bị đẩy ra biên trái: còn `0010` (1 bit 1) và `1010` (2 bit 1). Hai cửa sổ vẫn chung trạng thái nên thuật toán trả cùng một số, và sai ở một bên.
- **Vì sao nó giải được vấn đề:** đây không phải thuật toán. Nó cho biết phải chấp nhận sai, và mở đường cho DGIM.
- **Không rút ra được từ trang chiếu (`s04-01`):**
  - nhãn "ν = 3" đo cái gì (vị trí khác nhau đầu tiên, tính từ phải);
  - vì sao thêm cùng một bit thì hai dòng vẫn chung trạng thái (vì phép cập nhật chỉ phụ thuộc trạng thái và bit mới);
  - câu kết "nên sai ở một trong hai".

**(b) Biểu diễn bằng thùng (`s04-02`, `s04-03`, H12)**

- **Ý tưởng trong một câu:** chia các bit 1 thành từng thùng liên tiếp. Mỗi thùng chỉ nhớ mốc phải và số bit 1. Thùng càng cũ càng lớn.
- **Các bước:** đi từ mới về cũ, các cỡ thùng là $1,1,2,4,4,8$. Thùng cỡ 2 phủ 4 ô nhưng chỉ có 2 bit 1. Sáu quy tắc giữ cho biểu diễn hợp lệ.
- **Vì sao nó giải được vấn đề:** không rút ra được từ trang chiếu (`s04-02`, `s04-03`). Hai trang không nói vì sao cỡ tăng theo lũy thừa của 2 thì số thùng ít (bộ nhớ nhỏ) và sai ít (chỉ một thùng bị cắt). Sinh viên chỉ đoán ra sau khi đọc `s04-06`, `s04-09`, `s04-10`.
- **Chỗ gây rối (`s04-02`):** "Việc của sinh viên" là đếm bit 1 trong từng khung. Khung trái cùng chỉ có 2 bit 1 trên hình nhưng mang nhãn "8". Sáu bit 1 cũ hơn chỉ nằm ở ghi chú diễn giả, nên sinh viên tự đếm sẽ thấy mâu thuẫn.
- **Không rút ra được từ trang chiếu (`s04-02`):** thuật toán lưu đúng những gì. Danh sách cặp $(8,r-22),\ldots,(1,r-1)$ không xuất hiện, trong khi `s04-05` và `s04-12` dùng ngay cách viết $(2,r-1)$.
- **Không rút ra được từ trang chiếu (`s04-03`):** mỗi quy tắc để làm gì. Ngoài ra, quy tắc 4 viết "mỗi cỡ: một hay hai thùng" nhưng không nói các cỡ từ 1 tới cỡ lớn nhất đều phải có mặt. Vì vậy sinh viên không suy ra được câu "mỗi cỡ dưới $2^\mu$ có thùng" ở `s04-11`.
- **Khác phương pháp trước:** lời giải chính xác giữ từng bit, còn DGIM giữ thùng. Ý này lấy từ lead của `s04-00`.

**(c) CẬP-NHẬT-DGIM (`s04-04`, `s04-05`, H13)**

- **Ý tưởng trong một câu:** bit 1 mới là một thùng cỡ 1. Khi một cỡ có ba thùng thì hai thùng cũ nhất hợp lại, và việc hợp có thể lan lên cỡ lớn hơn.
- **Các bước:** tăng $r$. Nếu thùng cũ nhất có mốc đã rời cửa sổ thì xóa nó. Nếu bit là 1 thì thêm thùng cỡ 1, rồi gộp lần lượt từ cỡ 1 lên cho tới khi không cỡ nào có ba thùng. Trên hình: ba thùng cỡ 1 thành một thùng cỡ 2 có mốc $r-1$; còn hai thùng cỡ 2, dừng.
- **Vì sao nó giải được vấn đề:** sau mỗi bit, sáu quy tắc vẫn đúng (`s04-08`).
- **Không rút ra được từ trang chiếu (`s04-04`, `s04-05`):**
  - vì sao phải gộp hai thùng **cũ nhất**: lời giải có đáp án nhưng không có lý do;
  - phép nhớ khi cộng 1 vào số nhị phân: chỉ có ở mục "Mục đích", không có trên mặt trang;
  - bước *xóa thùng hết hạn* trông ra sao: lượt 1 của `s04-05` ghi "không có", và cả mạch không lần nào cho thấy một thùng hết hạn.
- **Khác lời giải trước:** bit 0 gần như không làm gì, bit 1 chỉ đụng tới vài thùng mới nhất.

**(d) TRUY-VẤN-DGIM (`s04-04`, `s04-06`, H14)**

- **Ý tưởng trong một câu:** cộng đủ các thùng nằm trọn trong $k$ vị trí cuối, cộng một nửa thùng bị biên cắt.
- **Các bước:** tìm thùng cũ nhất có mốc còn trong $k$ vị trí cuối (thùng biên). Cộng cỡ các thùng mới hơn nó, rồi cộng nửa cỡ thùng biên. Với $k=10$: $4+2=6$, trong khi thật là 5.
- **Vì sao nó giải được vấn đề:** chỉ thùng biên bị đoán (`s04-06`), và phần đoán nhỏ so với đáp số (`s04-10`).
- **Không rút ra được từ trang chiếu (`s04-02`, `s04-04`, `s04-06`):**
  - ký hiệu $\tau$, $\lvert b\rvert$ và định nghĩa $b^*$ chỉ có trong listing, mặt trang `s04-06` không định nghĩa "thùng biên";
  - $r-k+1$ là vị trí đầu của $k$ vị trí cuối;
  - mười bit cuối thật sự là gì, để tự đếm ra số 5.
- **Chỗ lệch trạng thái:** theo đặc tả, H14 là "hình H13 thêm vạch". Nếu vậy thì có cả bit mới ở $r+1$, và $k=10$ cho kết quả khác. Sinh viên không biết truy vấn chạy trên trạng thái trước hay sau bit mới.

**(e) Chứng minh cập nhật giữ sáu quy tắc (`s04-08`)**

- **Kể lại được:** xóa thùng cũ nhất (thùng lớn nhất) không làm thiếu cỡ nào. Vòng gộp giữ "cỡ dưới $2^\chi$ có một hay hai thùng". Gộp hai thùng liền nhau cho đúng $2^{\chi+1}$ bit 1. Dừng khi cỡ $2^\chi$ còn tối đa hai thùng.
- **Không rút ra được từ trang chiếu (`s04-08`):**
  - bước khởi tạo của bất biến, tức sau *thêm thùng*;
  - vì sao hai thùng gộp "liền nhau" và giữa chúng không có bit 1 (quy tắc 2, 6);
  - vì sao quy tắc 6 vẫn giữ sau khi gộp;
  - trường hợp bit 0.

**(f) Chi phí (`s04-09`)**

- **Kể lại được:** 60 thùng, 35 bit mỗi thùng, xấu nhất 30 lượt gộp cho một bit, khấu hao 1 lượt gộp.
- **Không rút ra được từ trang chiếu (`s04-09`):**
  - vì sao có tối đa hai thùng mỗi cỡ và cỡ lớn nhất không vượt $N$;
  - vì sao số lượt gộp không vượt số bit 1;
  - trường hợp tốt nhất (bit 0);
  - DGIM nhỏ hơn bao nhiêu so với 125 MB.

**Khác các thuật toán của mạch 2–3:** `s04-10` ghi "bảo đảm tất định, mọi dòng", nên sinh viên phân biệt được với Flajolet–Martin vốn chỉ đúng với xác suất. Ý này đạt.

### 3. Từng công thức chính

| Công thức | Kể lại bằng lời (chỉ từ mặt trang) | Chỗ thiếu |
|---|---|---|
| "$2^N$ cửa sổ, dưới $2^N$ trạng thái" (`s04-01`) | Đếm số cửa sổ có thể gặp và số trạng thái bộ nhớ chứa được. Trạng thái ít hơn, nên có hai cửa sổ chung một trạng thái. | Đủ. |
| $\widehat y_k=T+\lvert b^*\rvert/2$ (`s04-06`) | $T$ cộng cỡ các thùng mới hơn thùng biên, phần này đếm đúng. $\lvert b^*\rvert/2$ đoán một nửa thùng biên vì không biết bao nhiêu bit 1 của nó còn trong cửa sổ. | "Mới hơn" so với cái gì, và $b^*$ là thùng nào, không có trên `s04-06`. Không rút ra được từ trang chiếu (`s04-06`). |
| $\tfrac12y_k\le\widehat y_k\le\tfrac32y_k$ (`s04-10`) | Ước lượng không lệch quá một nửa đáp số thật, với mọi dòng. | Đủ. |
| $y_k=T+\pi$, $\widehat y_k=T+2^{\mu-1}$ (`s04-11`) | Đáp số thật gồm phần cộng đủ và $\pi$ bit 1 của thùng biên còn trong cửa sổ. Ước lượng thay $\pi$ bằng nửa thùng biên. | Đủ (có H15 ở trang trước). |
| $T\ge2^\mu-1$, $\lvert\widehat y_k-y_k\rvert\le2^{\mu-1}\le\tfrac12y_k$ (`s04-11`) | Các cỡ nhỏ hơn thùng biên đều có mặt ở phía mới hơn, nên phần cộng đủ ít nhất $1+2+\cdots$. Sai số không vượt nửa thùng biên. | Bước cuối cần $y_k\ge2^\mu$, tức $\pi\ge1$ theo quy tắc 1, nhưng không có trên `s04-11`. Quy tắc 4 bị rút gọn nên vế "mỗi cỡ dưới $2^\mu$ có thùng" không suy được (`s04-03`). Không rút ra được từ trang chiếu (`s04-11`, `s04-03`). |
| $2(\lfloor\log_2N\rfloor+1)$ thùng (`s04-09`) | Có khoảng $\log_2N$ cỡ, mỗi cỡ hai thùng. | Vì sao cỡ lớn nhất $\le N$. Không rút ra được từ trang chiếu (`s04-09`). |
| $\lceil\log_2N\rceil+\lceil\log_2(\lfloor\log_2N\rfloor+1)\rceil$ (`s04-09`) | Số hạng đầu là số bit cho mốc lưu theo modulo $N$ (đoán được từ `s04-07`). | Số hạng sau là số bit cho số mũ của cỡ. Mặt trang chỉ nói "lưu cỡ", không nói lưu $\log_2$ cỡ. Không rút ra được từ trang chiếu (`s04-02`, `s04-09`). |
| $O(\log^2N)$, cột $N=10^9$ ghi "2 130" (`s04-09`) | Tự nhân ra $60\cdot35=2\,100$. | Phần dư 30 bit (cho $r\bmod N$) không giải thích. Sinh viên làm đúng "Việc của sinh viên" sẽ ra số lệch với bảng. Không rút ra được từ trang chiếu (`s04-09`). |
| Bất biến "cỡ dưới $2^\chi$ có một, hai thùng" (`s04-08`) | Sau mỗi lượt gộp, các cỡ nhỏ đã ổn. | Mặt trang thiếu nửa bất biến: "cỡ $2^\chi$ có một tới ba thùng; các cỡ lớn hơn chưa đổi". |

**Chỗ cần sửa trước hết:**
1. Nhắc lại bài toán và con số 125 MB (`s04-01`).
2. Ý tưởng "gần nhỏ, xa lớn, vì sao" và danh sách cặp được lưu (`s04-02`).
3. Quy tắc 4 viết đủ (`s04-03`).
4. Lý do gộp hai thùng cũ nhất (`s04-05`).
5. Định nghĩa thùng biên và trạng thái mà truy vấn chạy trên (`s04-06`).
6. Thêm $\pi\ge1$ (`s04-11`).
7. Hai số hạng bit và con số 2 130 (`s04-09`).

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đánh giá | Chỗ lệch |
|---|---|---|---|
| Bài toán, ví dụ | mạch 1 (`s01-10`, `s01-11`) | đặt đúng chỗ | Mạch 4 không nhắc lại. Theo `storyboard-chung.md` §3, "dòng bit và $y_k$ nhắc ở `s04-01` ("Nhắc lại:")", nhưng trường "Quyết định" của `s04-01` đã gộp mất dòng này. Hai tệp mâu thuẫn nhau. |
| Ứng dụng | `s01-12` | đúng quy tắc "một lần ở mạch 1" | Không lệch. Đề xuất nhắc 125 MB dưới đây là nhắc lại bài toán, không lặp ứng dụng. |
| Tính chất có chứng minh | `s04-01` | có | Phần chứng minh chủ yếu nằm ở hình, thiếu câu kết "hai đáp số lệch 1, cùng trạng thái, nên sai" và nghĩa của $\nu$. |
| Ý tưởng | `s04-02`, `s04-03`, dòng đầu `s04-04` | **lệch** | `s04-02` mở bằng "**Định nghĩa.** Thùng…", tức định nghĩa đứng trước ý tưởng. Câu ý tưởng của ghi chú §4.2 ("nhóm càng cũ càng lớn; truy vấn cắt ngang nhiều nhất một nhóm; nhóm mới hơn cộng đủ…") không có trên mặt trang nào. Phép nhớ nhị phân chỉ có ở mục "Mục đích" của `s04-04`. |
| Mã giả đủ bước, hàm con có tên | `s04-04` | gần đủ | Thiếu khởi tạo ($r\leftarrow0$, danh sách rỗng). Dùng $\tau$, $\lvert b^*\rvert$ và cặp $(1,r)$ mà chưa trang nào định nghĩa thứ tự (cỡ, mốc). |
| Chạy tay ngay sau, hiện dần | `s04-05`, `s04-06` | `s04-05` đạt; **`s04-06` lệch** | Ở `s04-06`, hình H14 "đứng sẵn" với nhãn "thùng biên", "ngoài", "T = 4". Hình không hiện dần, và đáp án lộ trước khi sinh viên làm việc được giao ("chỉ thùng biên trước khi bấm"). Bước *xóa thùng hết hạn* không lần nào chạy thật. |
| Cài đặt, không mã | `s04-07` | có | "Mục đích" ghi bốn điểm, mặt trang chỉ có ba. |
| Đánh giá: bất biến và cách giữ | `s04-08` | có | Thiếu khởi tạo bất biến. Bất biến ghi thiếu một nửa. |
| Đánh giá: thời gian, bộ nhớ | `s04-09` | có | Thiếu lý do của các cận. |
| Đánh giá: tốt nhất, xấu nhất, trung bình | `s04-09`, `s04-10` | **thiếu** | Không có tốt nhất (bit 0: $O(1)$). Khấu hao được trình bày như thể là trung bình mà không nói rõ hai khái niệm khác nhau. Sai số không có trường hợp tốt nhất và xấu nhất, dù ghi chú có: thừa nhiều nhất khi $\pi=1$, thiếu nhiều nhất khi $\pi=2^\mu$. |
| Cải tiến, lặp lại từ ý tưởng | không có trong mạch 4 | **lệch** | Cải tiến của bài toán 2 được giao cho mạch 5 (cửa sổ suy giảm mũ). Mạch 5 đổi mô hình cửa sổ chứ không đi lại từ ý tưởng DGIM. Cải tiến trực tiếp của DGIM (Nhận xét 09.41: $\omega-1$ tới $\omega$ thùng mỗi cỡ, sai $\le1/(\omega-1)$, bộ nhớ $O(\omega\log^2N)$) không xuất hiện trên mặt trang nào. Hệ quả: bài tập `s04-12` đứng ngay sau đánh giá, không có cải tiến xen giữa. |
| Bài tập cuối mạch | `s04-12` | có | Lời giải hiện ngay vì quy tắc fragment chung; đây là lựa chọn của tác giả nên tôi không coi là lỗi. |

---

## Vấn đề và đề xuất theo trang

### Ưu tiên 1: những chỗ làm hỏng phần Kể lại

**`s04-01`: nhắc lại bài toán và chốt hệ quả**
- Thay dòng mệnh đề bằng: "**Nhắc lại:** $y_k$: số bit 1 trong $k$ vị trí cuối; $N=10^9$ cần 125 MB mỗi URL."
- Gộp hai dòng sau làm một: "Hai cửa sổ chung $\sigma$; thêm bit 0, hai đáp số lệch 1, nên sai một bên."
- Phát biểu mệnh đề chuyển thành chữ đầy đủ ở dòng đầu.
- Ước lượng khoảng 30 token. Nếu vượt trần thì bỏ "Bit 0 đẩy…", vì nhãn "thêm bit 0" trên H11 đã chở ý đó.
- Trên H11, sửa nhãn "ν = 3" thành "khác ở ν = 3", và thêm mũi tên chỉ bit đó bị đẩy tới mép trái.

**`s04-02`: biến trang thành trang ý tưởng**
- Tiêu đề dạng câu (không quá 16 âm tiết): "Nhóm bit 1: gần thì nhỏ, xa thì lớn".
- Chuyển định nghĩa thùng sang `s04-03`.
- Mặt trang gồm:
  - "Lưu sáu cặp (cỡ, mốc phải): $(8,r-22)$, $(4,r-14)$, $(4,r-8)$, $(2,r-4)$, $(1,r-2)$, $(1,r-1)$ thay cho 25 bit."
  - "Đi về quá khứ, cỡ thùng là $1,1,2,4,4,8$." (giữ nguyên)
  - "Truy vấn cắt ngang nhiều nhất một thùng; các thùng mới hơn được cộng đủ."
- **Hình H12:**
  - đổi nhãn "8" thành "8, 6 ngoài hình", và vẽ dấu "…" ở mép trái để sinh viên đếm không bị vấp;
  - bỏ nhãn "4 ô, 2 bit 1", thay bằng câu trên mặt trang "Cỡ là số bit 1, không phải số ô";
  - dùng chỗ nhãn trống cho "r" ở ô phải cùng;
  - thêm một hàng chip dưới dải bit, mỗi chip ghi một cặp ngay dưới chấm mốc phải của thùng. Chip là phần tử không nhãn nếu đếm 7 nhãn theo khung, hoặc đưa vào mặt trang như dòng trên.
- Khẳng định của hình: "25 bit thành 6 cặp".

**`s04-03`: định nghĩa, quy tắc 4 đủ, và cầu sang listing**
- Đổi tiêu đề thành "Thùng và sáu quy tắc", trùng tên mục §4.2 của ghi chú.
- Dòng định nghĩa rút gọn: "Thùng (bucket): đoạn kết thúc ở bit 1; lưu (cỡ $\lvert b\rvert$, mốc phải (right end) $\tau_b$)."
- **Quy tắc 4 viết đủ:** "mỗi cỡ từ 1 tới lớn nhất: một hay hai thùng". Đây là lỗi nội dung: `s04-11` và `s04-09` dựa vào vế "không thiếu cỡ".
- Thêm một dòng nối sang `s04-04`: "Bit 1 mới có thể tạo ba thùng cỡ 1, phá quy tắc 4: phải gộp."
- Nếu vượt 40 token thì rút "Biểu diễn DGIM (DGIM representation): các thùng thỏa:" thành "Biểu diễn DGIM (DGIM representation):".

**`s04-05`: nói lý do gộp hai thùng cũ nhất**
- Sửa lời giải thành: "**Lời giải:** hai thùng cũ nhất, thành $(2,r-1)$. Gộp hai mới nhất thì $(2,r+1)$ mới hơn $(1,r-2)$: phá quy tắc 6."
- Ý "còn hai thùng cỡ 2, dừng" chuyển sang nhãn lớp 3 của H13, vốn đã có.
- **Hình H13:** giữ dải 25 bit của H12 và thêm ô $r+1$, để khi gộp sinh viên thấy khung mới phủ đúng hai ô `11` ở $r-2$, $r-1$. Dưới dải, mỗi lớp hiện bốn chip cặp đang đổi:
  - lớp 1: $(2,r-4)$, $(1,r-2)$, $(1,r-1)$, $(1,r+1)$;
  - lớp 2: $(2,r-4)$, $(2,r-1)$, $(1,r+1)$.
- Mục đích của hai sửa đổi trên: sinh viên thấy thuật toán chỉ thao tác trên cặp, không trên bit.
- Thêm một dòng phép nhớ ở `s04-04` (xem Ưu tiên 2) để lượt 2–3 đọc được như "nhớ 1, nhớ tiếp".

**`s04-06`: trạng thái rõ ràng, hình hiện dần**
- **Lỗi đặc tả:** H14 phải dựng từ **H12** (trạng thái Ví dụ 09.10, trước bit mới), không phải từ H13. Sửa ở bảng H14 của `storyboard-chung.md` §5. Trên hình thêm nhãn "trước bit mới".
- Đổi H14 thành chồng lớp `dgim-truy-van-run-0..2.svg` (trang ▶ được phép dùng fragment):
  - lớp 0: dải bit và vạch "k = 10";
  - lớp 1 (*tìm thùng biên*): thùng $(4,r-8)$ tô `term-d`, ba bit 1 nét đứt với nhãn "ngoài";
  - lớp 2 (*cộng thùng*): ngoặc "T = 4".
- Lượt 1 hiện dòng: "$b^*=(4,r-8)$: thùng cũ nhất có mốc $\ge r-9$." Định nghĩa thùng biên nằm luôn trong dòng này.
- Lượt 3: "Thật: `0110010110`, 5 bit 1. $b^*$ chỉ có 1 bit 1 trong cửa sổ, đoán 2: thừa 1." Dòng này đưa trước $\pi=1$ cho `s04-11`.
- Cần đo lại trần 30. Có thể bỏ dòng "**Trực quan.**" nếu thiếu chỗ, vì lượt 3 đã nói đúng ý đó bằng số.

**`s04-11` (hay trang gộp, xem dưới): thêm $\pi\ge1$**
- Đổi thành: "Quy tắc 4, 6: $T\ge2^\mu-1$; quy tắc 1: $\pi\ge1$; nên $y_k\ge2^\mu$."
- Thay "hậu tố" bằng "$k$ vị trí cuối". Thuật ngữ "hậu tố" của mạch 3 (AMS) mang nghĩa khác.

**`s04-09`: lý do của các cận và con số so sánh**
- Thêm cột thứ tư "so với 125 MB" hoặc một dòng: "2 130 bit ≈ 266 byte, nhỏ hơn 125 MB khoảng 470 nghìn lần." Phép tính: $125\cdot10^6/266 \approx 4{,}7\cdot10^5$.
- Hàng "bit mỗi thùng" ghi "mốc 30 + số mũ của cỡ 5". Hàng "bộ nhớ" ghi "$60\cdot35+30$ ($r\bmod N$)".
- Thay dòng định nghĩa khấu hao bằng lý do: "Mỗi bit 1 tạo một thùng, mỗi lượt gộp bớt một thùng: số lượt gộp không vượt số bit 1."
- Thêm hàng "bit 0 (tốt nhất) | $O(1)$". Ghi rõ "khấu hao là cận xấu nhất chia đều trên cả dòng, không phải trung bình theo xác suất".

### Ưu tiên 2: trình tự và đủ bước

- **`s04-04`:**
  - Sửa dòng ý tưởng thành: "Như cộng 1 vào số nhị phân: ba thùng một cỡ thì nhớ lên cỡ gấp đôi."
  - Thêm "**Giả thiết:** ban đầu $r=0$, danh sách rỗng; thùng ghi (cỡ, mốc phải $\tau$)."
  - Các ký hiệu đã có định nghĩa ở `s04-03` sau khi sửa.
- **`s04-07`:** viết đủ bốn điểm. Điểm thứ tư lấy từ "Trường hợp biên" của Thuật toán 09.31: "Mỗi bước xóa tối đa một thùng: các mốc khác nhau." Nếu còn chỗ, dùng **dòng bit của $\mathrm a$** của mạch 1 để lần đầu cho thấy thùng hết hạn.
  - Phép tính lại cho dòng `100001001000110` với $N=8$: tại $r=15$ trạng thái là $(2,9)$, $(1,13)$, $(1,14)$, và $\widehat y_8=2+1=3$, đúng. Tại bit 17, thùng $(2,9)$ hết hạn đúng lúc bit 9 rời cửa sổ, khớp lời giải của `s01-11`.
  - Cách này nối ví dụ của bài toán với thuật toán. Số cần thêm vào mục 9 của storyboard chung. Nếu vượt trần 40 thì đặt ví dụ ở ghi chú diễn giả hoặc recitation.
- **`s04-08`:**
  - Đặt ba nhãn rõ: "**Khởi tạo:** sau *thêm thùng*, cỡ 1 có một tới ba thùng." "**Duy trì:** …" "**Kết thúc:** …"
  - Bất biến ghi đủ: "cỡ dưới $2^\chi$: một, hai thùng; cỡ $2^\chi$: một tới ba; cỡ lớn hơn chưa đổi."
  - Dòng gộp thêm lý do: "liền nhau theo quy tắc 6, giữa không có bit 1 theo quy tắc 2".
  - Phân biệt hai bất biến: sáu quy tắc là bất biến của cấu trúc qua các bit; $\mathcal I_\chi$ là bất biến của vòng gộp.
- **`s04-10`:** chuyển "**Ký hiệu:** $\lvert b^*\rvert=2^\mu$" lên trước công thức. Thêm trường hợp xấu nhất của sai số: "thừa nhiều nhất khi $\pi=1$; thiếu nhiều nhất khi $\pi=2^\mu$."
- **Cải tiến:** thêm trang vòng rút gọn "Cải tiến: nhiều thùng hơn mỗi cỡ" sau phần sai số, trước `s04-12`. Đổi lại, **gộp `s04-10` vào `s04-11`** để mạch giữ 13 trang (chi tiết ở mục kế hoạch dưới).
  - **Ý tưởng:** mỗi cỡ có $\omega-1$ tới $\omega$ thùng (riêng cỡ 1 và cỡ lớn nhất có 1 tới $\omega$), nên phần cộng đủ lớn gấp $\omega-1$ lần.
  - **Mã giả đổi hai chỗ:** GỘP-DÂY-CHUYỀN đổi "ba thùng" thành "$\omega+1$ thùng". TRUY-VẤN-DGIM cộng đủ $b^*$ khi nó có cỡ 1.
  - **Độ phức tạp:** sai $\le1/(\omega-1)$, bộ nhớ $O(\omega\log^2N)$.
  - **Số minh họa** (tôi tính, cần kiểm ở mục 9): $\omega=11$ cho sai $\le10\%$, khoảng $11\cdot30=330$ thùng, cỡ 1,4 KB.
  - Ghi chú xếp nội dung này vào "Đọc thêm", nên tác giả có thể giữ nguyên quyết định cũ. Khi đó cần ghi chỗ lệch vào mục 12 của storyboard chung.

### Ưu tiên 3: hình

- **H15 (`s04-10`, hay trang gộp):** thêm tầng dưới là trường hợp $k=10$ thay số. Các thùng mới hơn có cỡ $2,1,1$, nên $T=4\ge3$; $\pi=1$; đoán 2. Sinh viên thấy hình tổng quát và ví dụ chồng lên nhau, và chuyển được dòng "$k=10$: …" vào nhãn hình.
- **`s04-08`:** đặt H13 lớp 2 thu nhỏ cạnh dòng bất biến thì "Việc của sinh viên" (kiểm bất biến trên lớp 2) làm được ngay trên trang. Cách này kéo trần xuống 30, nên chỉ làm nếu sau khi sửa trang còn dưới 30 token. Nếu không, giữ chỉ dẫn "lớp 2 của `s04-05`".
- **`s04-12`:** thêm dòng tự kiểm của ghi chú: "Kiểm tra: tổng cỡ từ 9 lên 11, đúng hai bit 1."

---

## Kế hoạch trang sau sửa (trần 72 không đổi)

| Mã | Nội dung | Thay đổi |
|---|---|---|
| `s04-00` | tiêu đề mạch | giữ |
| `s04-01` | tính chất | thêm "Nhắc lại", câu kết |
| `s04-02` | ý tưởng: gần nhỏ, xa lớn; 6 cặp thay 25 bit | định nghĩa chuyển đi; H12 sửa |
| `s04-03` | thùng và sáu quy tắc | nhận định nghĩa; quy tắc 4 đủ; dòng nối sang gộp |
| `s04-04` | listing | phép nhớ nhị phân; khởi tạo |
| `s04-05` ▶ | chạy tay cập nhật | lý do quy tắc 6; H13 có dải bit và cặp |
| `s04-06` ▶ | chạy tay truy vấn | H14 dựng từ H12, chồng lớp; định nghĩa $b^*$ |
| `s04-07` | cài đặt | đủ bốn điểm |
| `s04-08` | tính đúng | khởi tạo, duy trì, kết thúc |
| `s04-09` | chi phí | lý do các cận; 125 MB; tốt nhất |
| `s04-10` | **gộp `s04-10` và `s04-11`:** "Cận sai số 50%: ý tưởng chứng minh", có H15 hai tầng | định lý và chuỗi bất đẳng thức thành công thức hiển thị (không đếm); chữ gồm chú giải, dòng quy tắc 4, 6, 1, ký hiệu $\mu$, khoảng 30 token, cần đo lại |
| `s04-11` | **mới:** "Cải tiến: nhiều thùng hơn mỗi cỡ" | vòng rút gọn: ý tưởng, chỗ đổi của mã giả, sai số và bộ nhớ |
| `s04-12` | bài tập | thêm dòng kiểm tra |

Mạch vẫn 13 trang, phần giảng vẫn 71/72.

- **Rủi ro:** trang gộp cần đạt trần 30 vì có hình.
- **Phương án dự phòng** nếu đo vượt trần: giữ `s04-10` và `s04-11` riêng như cũ, bỏ trang cải tiến, chỉ thêm một dòng "Muốn sai ít hơn: thêm thùng mỗi cỡ (đọc thêm)" lên `s04-10`, và ghi chỗ lệch vào mục 12.

---

## Kiểm số liệu

Tôi tính lại mọi số trên mặt trang từ ghi chú, và tất cả đều khớp:

- 25 bit và vị trí các bit 1;
- các thùng $(8,r-22)$ … $(1,r-1)$;
- mười bit cuối `0110010110` có 5 bit 1, $T=4$, $\widehat y_{10}=6$, $\pi=1$;
- H11: `1001`/`0101`, $\nu=3$, thành `0010`/`1010`;
- 60 thùng, $30+5=35$ bit mỗi thùng, $60\cdot35+30=2\,130$ bit, 30 lượt gộp xấu nhất;
- lời giải Bài tập 09.5.

Chỗ lệch duy nhất là đặc tả H14 dựng trên H13, như đã nêu ở `s04-06`.

---

## Điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |
