# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `9ecd293` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 08: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 1 "Mở đầu", Bài 08 (`lec08-s01-01` … `s01-15`)

Mã trang viết tắt `s01-xx`, tức `lec08-s01-xx`.

---

## 1. Kể lại như sinh viên

*Tôi là sinh viên học phần này lần đầu. Tôi chỉ đọc mục "Mặt trang" và các hình H1, H2, H3.*

### 1.1 Ý đồ của phần này

Dữ liệu đến thành một dòng. Mỗi bản ghi chỉ đọc được một lần, nên phải chọn trước những gì cần giữ lại, gọi là "trạng thái". Phần này bắt đầu từ các câu hỏi đơn giản trên một dòng số cảm biến: số lớn nhất và trung bình chỉ cần giữ vài số mà vẫn trả lời đúng. Từ đó phần này dựng khuôn "khởi tạo, cập nhật, trả lời" và cách đếm chi phí. Cuối cùng, nó đặt hai bài toán của bài là lấy mẫu để đo "tỷ lệ lặp" và lọc thư trong 1 GB, rồi kể nơi dùng chúng trong thực tế.

Có ba chỗ tôi **không rút ra được từ trang chiếu**:
- Vì sao hai bài toán cuối khó hơn câu hỏi số lớn nhất, tức vì sao vài số không còn đủ. Không trang nào nói điều này, giữa `s01-10` và `s01-11` không có câu nối.
- Vì sao lịch sử không giữ được. `s01-06` không cho biết quy mô dữ liệu.
- "Tỷ lệ lặp" là gì. Từ này xuất hiện ở `s01-02`, `s01-05`, `s01-11`, `s01-12` nhưng chưa trang nào định nghĩa.

### 1.2 Các phương pháp, thuật toán

**a) Mô hình thuật toán dòng một lượt (`s01-06`, `s01-07`, H1)**
- *Ý tưởng:* giữ một trạng thái nhỏ, sửa nó mỗi khi có phần tử mới đến, và chỉ trả lời dựa vào trạng thái.
- *Từng bước (đọc từ H1):* phần tử $x_r$ đi vào hộp "cập nhật" cùng trạng thái cũ, cho ra trạng thái mới nằm trong bộ nhớ làm việc. Hộp "trả lời" chỉ đọc trạng thái. Dòng có thể được chép vào kho lưu trữ, nhưng mũi tên từ kho sang "trả lời" bị gạch.
- *Vì sao giải được vấn đề:* không phải đọc lại dữ liệu cũ. Tuy vậy, trang không nói trạng thái phải nhỏ hơn lịch sử bao nhiêu, và cũng không nói lịch sử lớn cỡ nào (3,5 TB mỗi ngày): **không rút ra được từ trang chiếu** (`s01-06`, `s01-07`).
- *Khác cách trước:* ở các bài trước dữ liệu đã lưu sẵn và đọc lại được. Tôi chỉ đoán được điều này qua nhãn "không đọc lại". Câu "phần cần giữ phải chọn trước khi dòng bắt đầu" và hệ quả "câu hỏi nào không tính được từ trạng thái thì không có câu trả lời" **không rút ra được từ trang chiếu** (`s01-06`).

**b) GIÁ-TRỊ-LỚN-NHẤT (`s01-08`, `s01-09`)**
- *Ý tưởng:* luôn giữ số lớn nhất đã gặp. Có số mới thì so với số đó và giữ số lớn hơn.
- *Từng bước:* lúc đầu $M$ là âm vô cùng. Mỗi khi một số đến, nếu nó lớn hơn $M$ thì $M$ lấy giá trị số đó, nếu không thì giữ nguyên. Khi có người hỏi thì trả $M$. Bảng vết cho thấy $M$ chỉ đổi ở các số 1, 5, 7.
- *Vì sao đúng:* dòng "Bất biến" nói sau mỗi số, $M$ là số lớn nhất của các số đã qua. Tôi kiểm được điều này trên từng hàng.
- *Khác cách trước:* đây là thuật toán đầu tiên của bài. Trang không nói ba thủ tục này là **khuôn mà mọi thuật toán sau sẽ dùng lại**, cũng không nói chúng khớp với ba hộp của H1: **không rút ra được từ trang chiếu** (`s01-08`). Dòng mở đầu của `s01-08` ("trạng thái là một số $M$, nằm gọn trong một từ máy") nói về bộ nhớ chứ không nêu ý tưởng.

**c) Trung bình chạy song song (`s01-09`):** cộng dồn vào $T$ và đếm $r$, khi được hỏi thì trả $T/r$. Phần này tôi kể lại được.

**d) Trung bình 24 số cuối (`s01-06`, `s01-10`):** tôi biết thuật toán giữ 24 số cuối. Nhưng vì sao bộ nhớ là "$24+3$" và vì sao mỗi phần tử tốn "4 phép" thì **không rút ra được từ trang chiếu** (`s01-10`), vì bộ đệm vòng, tổng, vị trí ghi và số đếm đều không xuất hiện.

**e) Lấy mẫu từng bản ghi (`s01-02`, `s01-12`)**
- *Ý tưởng:* giữ mỗi bản ghi một cách độc lập với xác suất 1/10.
- *Vì sao hỏng:* theo `s01-12`, nếu mẫu thiếu bộ $r=4$ thì tỷ lệ lặp của An thành 0.
- *Chỗ không rút ra được:* `s01-12` không nói mẫu "$r=1,3$" là kết quả của cách lấy mẫu từng bản ghi ở `s01-02`. Vì vậy tôi không nối được hai trang (`s01-02`, `s01-12`).

**f) Hai bài toán đích (`s01-11` đến `s01-14`)**
- *Bài toán 1:* đầu ra phải là "mẫu trọn khóa". Thế nào là "trọn khóa", và khóa ở đây là người dùng, **không rút ra được từ trang chiếu** (`s01-11`). Tôi không biết vì sao lại viết tỷ lệ là $a/b$ trong khi mọi chỗ khác dùng 1/10. Chữ "không bảng theo khóa" cũng không hiểu được trước mạch 2.
- *Bài toán 2:* cho qua mọi địa chỉ thuộc $S$ và cho qua càng ít địa chỉ ngoài $S$ càng tốt. Nhãn "chỉ khi cho qua" của H3 giúp tôi đoán rằng cho qua nhầm chỉ tốn một lần tra đĩa. Riêng con số "8 bit cho mỗi địa chỉ" ở tiêu đề thì **không rút ra được từ trang chiếu** (`s01-13`), vì trang không ghi $10^9$ địa chỉ, không đổi 1 GB ra $8\cdot10^9$ bit, và không nói một địa chỉ cần ít nhất 160 bit.
- *Ứng dụng (`s01-15`):* trang giao việc "chỉ khóa hay tập $S$ của từng hệ thống", nhưng bảng không có thông tin đó. Tôi cũng không hiểu "$s$ số đo" hay "trọn vết" nghĩa là gì: **không rút ra được từ trang chiếu** (`s01-15`).

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ hổng |
|---|---|---|
| $\frac{\mu_2}{10\mu_1+19\mu_2}<\frac{\mu_2}{\mu_1+\mu_2}$ (`s01-02`) | $\mu_1$, $\mu_2$ đếm số truy vấn gõ một lần và hai lần. Vế phải là phần truy vấn được gõ lại. Dấu "<" cho biết mẫu đo ra thấp hơn. | Trang không ghi vế nào là "trên mẫu", vế nào là "thật". Hệ số 10 và 19 từ đâu ra thì **không rút ra được từ trang chiếu** (chấp nhận được vì đây là phần nhắc lại). Trang yêu cầu tính 1/29 nhưng không có 1/2 để so. |
| Bất biến $M=\max\{x_1,\ldots,x_r\}$ (`s01-09`) | $M$ luôn bằng số lớn nhất trong các số đã qua, và tôi kiểm được trên từng hàng của bảng. | Cách bất biến được giữ (mỗi lần chỉ so một số mới với $M$) không được nói ra. |
| $T/r=27/8$ (`s01-06`, `s01-09`) | Tổng chia cho số phần tử đã đến. | Không có. |
| $24+3$ từ, 4 phép (`s01-10`) | Có 24 ô chứa 24 số cuối. | Ba từ thêm và bốn phép là gì: **không rút ra được từ trang chiếu**. |
| "mỗi khóa có mặt với xác suất $a/b$" (`s01-11`) | Mỗi người dùng được chọn vào mẫu với cùng một xác suất. | Trang không nói $a/b$ là 1/10 trong ví dụ, và "trọn khóa" chưa được định nghĩa. |
| 8 bit mỗi địa chỉ (`s01-13`) | Chia 1 GB cho số địa chỉ. | Thiếu cả số bị chia lẫn số chia: **không rút ra được từ trang chiếu**. |

**Những chỗ cần sửa trước hết:** định nghĩa tỷ lệ lặp (`s01-02`, `s01-11`), định nghĩa trọn khóa và khóa là người dùng (`s01-11`), câu nối "vì sao hai bài toán cần trạng thái khác" (`s01-10`), căn cứ của 8 bit (`s01-13`), cột khóa hay $S$ ở `s01-15`, và nói rõ GIÁ-TRỊ-LỚN-NHẤT là khuôn dùng lại (`s01-08`).

---

## 2. Kiểm trình tự NT-DSFA-14

| Đoạn | Trình tự hiện có | Chỗ lệch | Mức |
|---|---|---|---|
| Thuật toán phụ GIÁ-TRỊ-LỚN-NHẤT (vòng rút gọn) | bài toán `s01-06`, mô hình `s01-07`, mã giả `s01-08`, chạy tay `s01-09`, chi phí `s01-10` | (1) **Thiếu ý tưởng:** dòng đầu `s01-08` nói về từ máy chứ không nói cách làm. (2) Mã giả có hàm con có tên, có gọi lại, chạy tay đặt ngay sau và hiện dần: đạt. (3) **Bất biến** nằm ở trang chạy tay `s01-09`, không ở bước đánh giá, và "cách giữ" bất biến không được nêu. (4) Bước **đánh giá** `s01-10` chỉ có 3 trong 4 đại lượng của Định nghĩa 08.3 (thiếu "lượt đọc"), không có yêu cầu "không tăng theo $r$", và không có trường hợp tốt nhất và xấu nhất (số phép gán từ 1 đến $r$). | vừa |
| Bài toán 1 (lấy mẫu) | bài toán `s01-11`, ví dụ `s01-12`, *(bài toán 2 chen vào)*, ứng dụng `s01-15`, tính chất ở mạch 2 | (1) Bài toán 2 chen giữa ví dụ và ứng dụng của bài toán 1. (2) **Ứng dụng sai vai:** Dropwizard `UniformReservoir` là mẫu cỡ cố định *theo từng số đo*. Chính ghi chú §1.4 nói yêu cầu này "không thuộc Định nghĩa 08.4", vậy mà bảng xếp nó vào bài toán "lấy mẫu". (3) Hàng "máy tìm kiếm" là ví dụ dẫn từ MMDS, không phải hệ thống thật. (4) Tính chất của bài toán (Mệnh đề 08.6 với $\eta=1/10$) đã hiện ở `s01-02` trước khi bài toán được phát biểu. Chấp nhận được nếu ghi rõ đó là "kết quả Bài 01". | vừa (2) đến cao (2) |
| Bài toán 2 (lọc) | bài toán `s01-13`, ví dụ `s01-14`, ứng dụng `s01-15`, tính chất ở mạch 4 | Đúng thứ tự. Hàng ứng dụng thiếu vai của bộ lọc (bỏ qua việc đọc tệp khi bộ lọc trả "chắc chắn không có"). | thấp |
| Ứng dụng nêu một lần cho mỗi bài toán | OpenTelemetry (bài toán 1), Cassandra và RocksDB (bài toán 2) | Đạt, với điều kiện bỏ hoặc gắn lại nhãn cho Dropwizard và máy tìm kiếm. | — |
| Bài tập cuối mạch | không có, mạch kết thúc ở `s01-15` | Lệch: Bài tập 08.1 (trạng thái của phương sai) thuộc §1 nhưng chỉ nằm ở dòng bài tập về nhà. | thấp (mạch mở đầu) |

**Khuyến nghị về thứ tự ứng dụng:** giữ một bảng chung ở `s01-15`. Cách này đúng yêu cầu "nêu một lần cho mỗi bài toán ở mạch 1" và cho sinh viên một cái nhìn so sánh để khép mạch. Ghi chỗ lệch "ứng dụng của bài toán 1 đặt sau bài toán 2" vào mục Quyết định của trang. Bài tập cuối mạch cũng nên được ghi là ngoại lệ của mạch mở đầu, vì câu hỏi của mạch ở `s01-12` đã đóng vai luyện tập. Tôi không đề xuất thêm trang cho hai việc này.

---

## 3. Đề xuất theo trang

### Ưu tiên 1: để sinh viên tự kể lại được

**`s01-02` (Tiên quyết).** Gắn nhãn hai vế bằng `\underbrace`. Công thức hiển thị không tính vào số đếm, nên không tốn chỗ:
$\underbrace{\dfrac{\mu_2}{10\mu_1+19\mu_2}}_{\text{trên mẫu}}<\underbrace{\dfrac{\mu_2}{\mu_1+\mu_2}}_{\text{tỷ lệ lặp thật}}$
Sau đó thêm một dòng hiển thị thay số: $\mu_1=\mu_2=10:\ \tfrac1{29}\ \text{thay cho}\ \tfrac12$. Như vậy tỷ lệ lặp có định nghĩa ngay lần đầu xuất hiện, và việc giao cho sinh viên có đáp số để đối chiếu. Đổi "Nhắc lại:" thành "Nhắc lại (Ví dụ 01.4):" để báo đây là kết quả của Bài 01, không phải tính chất phát biểu trước bài toán.

**`s01-05` (Vấn đề trung tâm).** Câu "mỗi bản ghi chỉ được đọc một lần" là một mô tả, không phải câu hỏi. Tách thành:
- "**Mô hình:** mỗi bản ghi chỉ được đọc một lần, khi nó đến."
- "**Câu hỏi:** giữ trạng thái nào để đo tỷ lệ lặp truy vấn của người dùng, và lọc thư theo $10^9$ địa chỉ trong 1 GB?"

Cả hai nhãn đều nằm trong danh sách nhãn được phép. Vẫn là một hộp, mỗi đoạn không quá 20 âm tiết.

**`s01-06` (Trạng thái do câu hỏi quyết định).**
- Thêm dòng quy mô trên bảng: "Một triệu cảm biến: khoảng 3,5 TB mỗi ngày, không giữ được lịch sử."
- Thêm hàng thứ tư làm đối chứng: `số đo thứ ba? | M, T, r | không trả lời được`. Hàng này cho thấy câu hỏi quyết định trạng thái và trạng thái phải chọn trước.
- Ghi chú "(mới 8 số)" vào ô $27/8$ của hàng 24 số cuối, để sinh viên không thắc mắc vì sao hai câu trả lời trùng nhau.
- Trang giao việc "điền cột trước khi xem", nhưng storyboard chung (§2) lại cấm fragment ngoài `s01-12`. Nếu NT-DSFA-16 c cho dùng fragment ở mạch mở đầu (`s01-12` đang dựa vào điều này), hãy cho cột "Sau 8 số" hiện ở một lượt bấm. Nếu không, đổi việc của sinh viên thành "đoán miệng khi giảng viên che cột", và ghi điều đó vào ghi chú diễn giả.

**`s01-08` (Listing).** Thay dòng về từ máy bằng ý tưởng và câu nối khuôn:
- "So số mới với $M$, giữ số lớn hơn: trạng thái chỉ một từ."
- "Ba thủ tục ứng với ba hộp của hình trước; mọi thuật toán của bài theo khuôn này."

Nếu vượt trần thì chuyển chữ "Đầu vào/Đầu ra" vào dòng chú thích `▷`, vì chữ trong `<pre>` không tính vào số đếm.

**`s01-10` (Chi phí).** Trang này nên làm câu nối sang hai bài toán:
- Bổ sung đại lượng thứ tư bằng một dòng "Lượt đọc: 1 ở mọi hàng". Đổi tiêu đề cột thành "Phép mỗi phần tử (không tăng theo $r$)".
- Ô bộ nhớ của hàng 24 số cuối ghi "24 ô; tổng, vị trí, đếm" thay cho chỉ "$24+3$". Chữ trong ô chỉ tính từ có chữ cái, nên tốn rất ít.
- Thêm hai hàng **còn để dấu hỏi**: `tỷ lệ lặp mỗi người | ? | ? | ?` và `lọc thư, 10⁹ địa chỉ | ≤ 1 GB | ? | ?`. Dấu "?" không tính vào số đếm. Hai hàng này cho sinh viên thấy hai câu hỏi của bài chưa có trạng thái cỡ hằng nào trả lời đúng. Mạch 2–5 sẽ điền dần, và trang tổng kết `s06` có thể dùng lại chính bảng này với các ô đã điền, tạo một vòng khép kín cho cả bài.
- Thêm một dòng về số phép gán của GIÁ-TRỊ-LỚN-NHẤT: "Dòng cảm biến: 3 phép gán ($r=1,2,4$); ít nhất 1, nhiều nhất $r$ khi dòng tăng." Dòng này lấp phần tốt nhất và xấu nhất của bước đánh giá, và số liệu lấy thẳng từ `s01-09`.

**`s01-11` (Bài toán 1).** Trang đang ở trần 30, nên đưa định nghĩa vào nhãn hình H2 (nhãn không quá 5 âm tiết thì không tính vào số đếm):
- nhãn cạnh cột tên: "khóa: người dùng";
- ngoặc trùm ba ô của An: "trọn khóa: đủ ba bộ" (5 âm tiết);
- dưới "An: 1/2" thêm "1 lặp / 2 truy vấn";
- mũi tên dưới ô $r=1$: "giữ hay bỏ?" cộng nhãn "chưa thấy r = 4";
- góc trên: "chỉ lưu 1/10".

Để giữ trần 7 phần tử có nhãn, gộp năm nhãn "r = 1" … "r = 5" thành một trục ghi "r = 1 … 5". Trên mặt trang, sửa "tỷ lệ $a/b$" thành "tỷ lệ $a/b$ (ví dụ $1/10$)", và đổi "không bảng theo khóa" thành "ngoài mẫu, bộ nhớ cỡ hằng". Câu mới dài bằng câu cũ nhưng hiểu được ngay ở mạch 1.

**`s01-12` (Ví dụ bài toán 1).** Thêm vào bảng cột "Mẫu đúng": An "đủ $r=1,3,4$ hoặc vắng"; Bình, Chi "đủ hoặc vắng". Đổi câu hỏi thành: "Giữ từng bộ với xác suất 1/10 cho mẫu $r=1,3$, thiếu $r=4$. Tỷ lệ lặp của An…". Câu hỏi mới nối thẳng với $1/29$ của `s01-02` và với mạch 2. Có thể bỏ hàng Bình và Chi (tỷ lệ lặp 0, không dùng trong câu hỏi) để bù số đếm.

**`s01-13` (Bài toán 2).**
- Thêm nhãn H3: "10⁹ địa chỉ" ở cột S, "8·10⁹ bit" ở cột bộ nhớ.
- Thêm một dòng trên mặt trang: "Mỗi địa chỉ cần từ 160 bit; bộ nhớ chia đều chỉ được 8."
- Sửa "tập $S$ gồm $m$ khóa" thành "tập $S$ gồm $m$ khóa (địa chỉ)", để chữ "khóa" ở đây không bị nhầm với khóa người dùng của bài toán 1.

**`s01-15` (Ứng dụng).** Làm lại các cột thành `Hệ thống | Bài toán | Khóa hay tập S | Thuật toán quyết định gì`:
- OpenTelemetry `TraceIdRatioBased` | lấy mẫu theo khóa | mã vết | giữ hay bỏ cả vết, như nhau trên mọi máy
- Cassandra, RocksDB | lọc thành viên | khóa trong mỗi tệp SSTable | "chắc chắn không có" thì không đọc tệp
- Dropwizard `UniformReservoir` | *biến thể: mẫu cỡ cố định theo từng số đo (mạch 3)* | — | giữ một số cố định số đo để tính phân vị

Bỏ hàng "máy tìm kiếm": đó là ví dụ dẫn, đã có ở `s01-05` và `s01-11`. Bỏ ký hiệu $s$, vì $s$ chưa được định nghĩa trước mạch 3. Khi bảng đã có cột khóa hay $S$, việc của sinh viên đổi thành "chỉ ra khóa hay $S$ trước khi xem cột 3".

### Ưu tiên 2: để trực quan hơn

**`s01-07` (H1).**
- Vẽ dải "dòng" chạy tràn khỏi mép khung, ghi nhãn "3,5 TB/ngày". Hộp "trạng thái" vẽ nhỏ, ghi "vài từ", để chênh lệch kích thước tự nói lên ý "nhỏ hơn lịch sử".
- Trong hộp trạng thái ghi ví dụ "M, T, r" để nối với `s01-06`.
- Viết Định nghĩa 08.1 thành ba dòng con, mỗi thành phần kèm vai trò: "trạng thái: phần giữ lại"; "cập nhật: trạng thái cũ và $x_r$ cho trạng thái mới"; "trả lời: chỉ đọc trạng thái".

**`s01-09` (Chạy tay).**
- Tô nền xám nhạt cột $x_r$ và ghi tiêu đề "đến rồi đi". Tô nền màu cho các cột $M$, $T$, $r$ và ghi tiêu đề "trạng thái".
- Ở lượt 9, cùng với dòng *trả lời*, hiện thêm hai ngoặc: "8 số: không giữ" trên cột $x_r$ và "3 từ: giữ" trên các cột $M$, $T$, $r$.
- Viết lại dòng "Bất biến:" thành "Bất biến: sau $x_r$, $M=\max\{x_1,\ldots,x_r\}$; giữ vì mỗi lượt chỉ so $x_r$ với $M$." Dòng mới nêu luôn cách giữ.

**`s01-14` (Ví dụ bài toán 2).** Thay câu "Được cho qua 29, không được loại 159" bằng cột thứ tư "Nếu bộ lọc sai": 118 và 29 ghi "cho qua: được phép (tốn một lần tra đĩa)"; 159 ghi "loại: không được (mất thư)". Như vậy sai một phía hiện ngay trên bảng và nối với luận đề ở bìa. Nếu được dùng fragment ở mạch mở đầu, cho cột "Đầu ra đúng" hiện ở một lượt bấm, khớp với việc "điền trước khi xem".

**`s01-01` (Bìa).** Luận đề giữ nguyên. Ghi chú diễn giả nên gắn "đơn vị lấy mẫu" với bài toán 1 và "sai một phía" với bài toán 2, để lúc kết mạch ở `s01-15` có thể quay lại câu này.

---

## 4. Ngân sách trang

- Các đề xuất trên **không thêm trang nào**. Mạch 1 vẫn 15 trang, phần giảng vẫn 72 trang, đúng trần NT-DSFA-16.
- Phần chữ thêm vào được đặt ở những chỗ không tính số đếm: nhãn hình không quá 5 âm tiết, `\underbrace` trong công thức hiển thị, ô bảng chỉ có số hay dấu "?". Chữ cũ được cắt để bù: bỏ hàng Bình và Chi ở `s01-12`, bỏ hàng máy tìm kiếm ở `s01-15`, đổi câu "không bảng theo khóa". `s01-10` (38/40) và `s01-11` (30/30) là hai trang dễ vượt trần nhất. Cần đo lại bằng `deck_lint.py` sau khi sửa.
- Nếu tác giả muốn theo trình tự thật chặt (ứng dụng đặt ngay sau ví dụ của từng bài toán, rồi có bài tập cuối mạch), có một cách hoán đổi không làm tăng tổng số trang: đưa hàng OpenTelemetry xuống cuối `s01-12`, đưa hàng Cassandra và RocksDB xuống cuối `s01-14`, rồi dùng chỗ của `s01-15` cho Bài tập 08.1 có lời giải. Tôi **không khuyến nghị** cách này, vì `s01-12` đã ở 36/40 và sẽ mất bảng so sánh dùng để khép mạch.

---

## 5. Chấm điểm

Ghi chú: Ý đồ của mạch và Hiểu trực quan thuật toán dưới 9 vì mục Kể lại có các chỗ "không rút ra được": tỷ lệ lặp, trọn khóa, câu nối giữa `s01-10` và `s01-11`, căn cứ của 8 bit, vai của khuôn ba thủ tục. Liên kết ví dụ–toán dưới 9 vì ý 3 còn hở ở công thức của `s01-02`, ở $24+3$ và ở 8 bit.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |
