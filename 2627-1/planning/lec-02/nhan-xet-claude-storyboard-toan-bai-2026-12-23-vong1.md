# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `8bf00e8` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 02, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Mặt trang và hình dự kiến của mọi mạch (không có ghi chú diễn giả) ở `storyboard-cac-mach.md`; dùng tệp này để kể lại và chấm cả bài.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo rà storyboard Bài 02: Mô hình tính toán MapReduce

Mã trang viết gọn: `s02-06` là `lec02-s02-06`. Phần kể lại chỉ dựa trên mục "Mặt trang" và hình dự kiến trong `storyboard-cac-mach.md`. Ghi chú bài giảng chỉ dùng để đối chiếu khi chấm.

## 0. Tóm tắt

- Bố cục tám mạch hợp lý: ba bài toán, mỗi bài một cặp "thuật toán chính, cải tiến", độ khó tăng dần. Ví dụ dùng xuyên suốt và giữ nguyên số liệu: hai văn bản, dãy 2, 4, 9, ma trận 4×4, hai ma trận 2×2. Trang chạy tay luôn đứng ngay sau mã giả. Sinh viên kể lại được phần lớn ý đồ và cách các thuật toán chạy.
- Có **12 chỗ sinh viên không kể lại được chỉ từ mặt trang** (mục 1.4). Bốn chỗ nặng nhất:
  - luận điểm nói "chuyển qua mạng", nhưng thước đo $C=I+H$ tính cả phần đọc đĩa;
  - mặt trang không nói hệ thống có thể gọi Combine không lần, một lần hay nhiều lần, nên bất biến ở `s03-04` và khoảng $\sum_p|\mathcal K(Z_p)|\le H\le|Z|$ ở `s03-05` trông vô cớ;
  - chạy tay hai công việc ở `s07-07` gửi 24 cặp, nhiều hơn 16 cặp của một công việc, mà mặt trang không nhắc phải so ở cùng $q$;
  - không trang nào giải thích vì sao hai công việc vượt được cận dưới.
- Có **13 chỗ lệch trình tự NT-DSFA-14** (mục 3). Đáng kể nhất:
  - đánh giá ở mạch 2, 4, 6 thiếu bộ nhớ và trường hợp tốt nhất, xấu nhất;
  - mã giả ở `s05-02` và `s03-08` không gọi hàm con bằng tên;
  - bước cài đặt của mạch 6 chỉ còn một dòng "Lưu ý", và dòng đó là tính chất thiết kế chứ không phải điểm cài đặt;
  - bảng ứng dụng `s01-11` nêu tên hệ thống nhưng không nêu vai trò của thuật toán trong hệ thống;
  - mạch 3 và mạch 5 không có bài tập cuối mạch.
- Phần lớn đề xuất sửa ngay trên trang hiện có. Đề xuất duy nhất làm thay đổi số trang thì tự cân bằng (+1, −1), nên tổng vẫn 72 trang.

---

## 1. Kể lại như sinh viên

### 1.1 Ý đồ của phần này

Kho web 400 TB đọc trên một máy mất 132 ngày, chia cho 1 000 máy thì còn 3,2 giờ (`s01-05`), nên dữ liệu phải nằm rải trên nhiều máy (`s01-06`). Nhưng mỗi kết quả cần tính là một tổng có số hạng nằm trên nhiều máy: số lần một từ xuất hiện, một thành phần $y_i$ của $Av$, một ô của $AB$. Hình `s01-08` cho thấy không máy nào tự biết "chó" có số đếm 2. Vì vậy phải gửi dữ liệu để gom số hạng lại, và câu hỏi của bài là tính đúng các tổng đó mà gửi ít nhất (bìa `s01-01`, hộp câu hỏi `s01-05`).

Bài đi theo thứ tự sau:

1. mô hình cụm máy và thước đo $C=I+H$;
2. khung MapReduce trên bài đếm từ, rồi Combine để gộp sớm;
3. áp khung đó cho nhân ma trận–véc-tơ, theo hàng rồi theo dải;
4. nhân hai ma trận: một công việc, nhóm hàng–cột, cận dưới, hai công việc;
5. bảng so sánh lượng truyền.

> **Không rút ra được từ trang chiếu (`s01-01`, `s01-05`, `s01-07`):** luận điểm nói "chuyển ít dữ liệu **qua mạng**", nhưng $C=I+H$ cộng cả $I$, tức phần tác vụ Map đọc, kể cả đọc từ đĩa của chính máy đó. Mạch 5 lại tối ưu đúng phần $I$ này (đọc $v$). Sinh viên sẽ hỏi phần đọc đĩa có phải là "qua mạng" không. Mặt trang không nói đầu vào được tính cả khi nằm trên máy của tác vụ.

### 1.2 Từng thuật toán

**(a) Công việc MapReduce cho đếm từ (CÔNG-VIỆC-MAPREDUCE, MAP-ĐẾM-TỪ, REDUCE-CỘNG), mạch 2.**

- *Ý tưởng:* mỗi lần một từ xuất hiện thì phát một cặp (từ, 1); hệ thống gom mọi cặp cùng từ về một chỗ, ở đó cộng lại.
- *Các bước:* chia đầu vào thành $m$ phần. Mỗi tác vụ Map đọc văn bản của mình và phát (mèo,1), (chó,1)… Hàm phân phối $h$ gửi mỗi cặp tới tác vụ Reduce $h(\text{từ})$, nơi giá trị cùng khóa được xếp vào một danh sách. Mỗi khóa được gọi Reduce đúng một lần, và Reduce cộng danh sách đó. Hình xếp lớp ở `s02-06` cho thấy đủ bốn bước, và câu hỏi "REDUCE được gọi mấy lần" buộc sinh viên phân biệt reducer với tác vụ Reduce.
- *Vì sao giải được:* mọi cặp cùng khóa tới cùng một tác vụ vì $h$ là hàm; thứ tự trong danh sách không làm đổi tổng (bảng `s02-08`).
- *Khác trước ở đâu:* đây là thuật toán đầu tiên. Cách làm thô "gom cả kho về một máy" không xuất hiện trên mặt trang để làm mốc so sánh.

> **Không rút ra được (`s02-01` sang `s02-02`):** `s02-01` dạy "tổng bộ phận gộp theo thứ tự bất kỳ", và hình `s01-08` vẽ sẵn "đếm cục bộ" (mèo 2, chó 1). Sinh viên vì thế đoán Map sẽ gửi số đếm cục bộ. Nhưng thuật toán ở `s02-04` đến `s02-06` gửi từng cặp (w,1). Mặt trang không nói tính chất nào thật sự được dùng ở mạch 2: tổng của các từ khác nhau độc lập với nhau, và Reduce không phụ thuộc thứ tự. Nó cũng không nói việc gửi số đếm cục bộ chính là Combine của mạch 3.

**(b) Hàm phân phối $h$ (hàm phụ), `s02-03`.** $h$ băm khóa thành số hiệu tác vụ Reduce. Một tác vụ Reduce chạy nhiều reducer, mỗi reducer một khóa. Kể lại được.

**(c) Combine (CHẠY-MAP-CÓ-COMBINE), mạch 3.**

- *Ý tưởng:* gộp các cặp cùng khóa ngay tại tác vụ Map trước khi gửi.
- *Các bước:* chạy Map như cũ; trong tác vụ, gom giá trị theo khóa thành $M_\kappa$; gọi COMBINE một lần cho mỗi khóa; chỉ gửi kết quả đi. Trên hai văn bản, tác vụ 1 gửi (mèo,2) thay cho hai cặp (mèo,1), nên $H$ giảm từ 5 xuống 4 (`s03-03`).
- *Vì sao đúng:* phép gộp kết hợp, giao hoán, nên thay một nhóm bằng tổng của nhóm không đổi tổng chung (`s03-04`).
- *Khác (a) ở đâu:* thêm một bước gộp cục bộ ở phía Map. Reduce giữ nguyên.

> **Không rút ra được (`s03-04`, `s03-05`):**
> - Bất biến "duy trì qua mỗi lần thay" ngầm hiểu Combine được gọi nhiều lần trên những phần tùy ý. Listing `s03-02` lại gọi đúng một lần mỗi khóa, nên sinh viên không hiểu vì sao cần bất biến, cũng không hiểu vì sao $H$ là một khoảng chứ không bằng $\sum_p|\mathcal K(Z_p)|$.
> - $\phi$ xuất hiện ở `s03-04` ("Reduce là $\phi(\bigoplus L)$") nhưng đến `s03-07` mới được giải nghĩa.
> - Ở `s03-02`, $M_\kappa$ là giá trị của khóa **trong một tác vụ**; ở `s03-04`, $M_\kappa$ là giá trị chờ gửi **trên mọi tác vụ**. Một ký hiệu mang hai nghĩa.

**(d) Trung bình cộng bằng trạng thái tổng–số lượng, mạch 3.**

- *Ý tưởng:* gửi cặp (tổng, số lượng) thay cho trung bình cục bộ.
- *Các bước:* Map phát $(a_i,1)$; Combine cộng từng thành phần; Reduce cộng rồi chia. Dãy 2, 4, 9 cho $(6,2)$ và $(9,1)$, gộp thành $(15,3)$, chia ra 5. Nhánh sai trong hình `s03-07` cho thấy gửi trung bình cục bộ thì ra 6.
- *Vì sao giải được:* trạng thái mang theo số lượng, nên gộp hai nhóm rời nhau vẫn đúng.
- *Khác (c) ở đâu:* giá trị trung gian không còn là kết quả cuối, và cần bước $\phi$ ở cuối. Kể lại được.

> **Không rút ra được (`s03-08`):** ba hàm được liệt kê rời nhau. Không có dòng gọi CÔNG-VIỆC-MAPREDUCE với MAP-TRẠNG-THÁI, REDUCE-TRUNG-BÌNH và COMBINE-TRẠNG-THÁI, nên sinh viên không thấy ba hàm được lắp vào khung thế nào.

**(e) Nhân ma trận–véc-tơ theo hàng (NHÂN-MA-TRẬN-VÉC-TƠ, MAP-TÍCH), mạch 4.**

- *Ý tưởng:* $y_i$ là một tổng theo khóa giống $c(w)$ (bảng `s04-01`), nên dùng khóa là hàng $i$, giá trị là $a_{ij}v_j$.
- *Các bước:* mỗi tác vụ Map đọc cả $v$ một lần rồi phát $(i,a_{ij}v_j)$; Combine và Reduce cộng theo hàng; hàng vắng điền 0. Bảng `s04-04` chạy bốn khối, 16 cặp còn 8.
- *Vì sao giải được:* mọi số hạng của $y_i$ về khóa $i$. Hình `s04-02` cho phản ví dụ: khóa cột 4 cho tổng 16, khác $y_4=11$.
- *Khác (a) ở đâu:* khóa không có sẵn mà phải chọn, và Map cần thêm dữ liệu phụ là $v$. Kể lại được.

**(f) Chia dải (CHIA-DẢI, NHÂN-THEO-DẢI), mạch 5.**

- *Ý tưởng:* cắt $A$ thành $\beta$ dải cột và $v$ thành $\beta$ đoạn; tác vụ của dải $\delta$ chỉ đọc đoạn $v^{(\delta)}$.
- *Các bước:* chia dải, chia mỗi dải thành phần, chạy Map với đoạn $v$ của dải, phần còn lại như (e). Với $\beta=2$, mỗi tác vụ đọc 4 bản ghi và 2 thành phần của $v$, nên $I=24$.
- *Vì sao giải được:* mỗi tác vụ chỉ cần giữ $N/\beta$ thành phần trong bộ nhớ.
- *Khác (e) ở đâu:* chỉ bước Map đọc ít $v$ hơn.

> **Không rút ra được:**
> - `s05-01`: "8 TB" và "$\beta\ge125$" không có phép tính trên mặt trang. $N=10^{12}$ chỉ nằm ở bảng ứng dụng `s01-11`, cách đó 30 trang.
> - `s05-04`: vì sao $\beta=4$ cho $H=16$, tức Combine không gộp được gì. Lý do là mỗi tác vụ chỉ giữ một cột, nên mỗi hàng chỉ có một bản ghi trong tác vụ; mặt trang không nói điều này.

**(g) Nhân hai ma trận bằng một công việc (MAP-NHÂN-BẢN, REDUCE-TÍCH-VÔ-HƯỚNG), mạch 6.**

- *Ý tưởng:* khóa là ô $(i,k)$. Mỗi $a_{ij}$ được gửi tới $N$ ô của hàng $i$, mỗi $b_{jk}$ tới $N$ ô của cột $k$, và reducer ghép từng cặp theo $j$.
- *Các bước:* xem listing `s06-03` và bảng chạy tay `s06-04`, trong đó 4 reducer cho ra 19, 22, 43, 50.
- *Vì sao giải được:* mỗi ô nhận đủ hàng $i$ và cột $k$.
- *Khác (e) ở đâu:* một bản ghi không còn ứng với một cặp mà phải nhân bản thành $N$ cặp, và không dùng Combine được.

> **Không rút ra được (`s06-02`):** hình vẽ nhân bản trong nhân hai ma trận, còn dòng số lại là "Nhân theo hàng, $4\times4$: $\rho=1$, $q=4$", tức một bài toán khác. Dòng đó cũng không nói $q=4$ là khi không có Combine.

**(h) Nhóm hàng–nhóm cột (MAP-THEO-NHÓM, REDUCE-KHỐI), mạch 7.**

- *Ý tưởng:* mỗi reducer tính cả một khối $(N/g)\times(N/g)$ của $AB$, nên mỗi phần tử chỉ cần $g$ bản sao thay cho $N$.
- *Các bước:* $a_{ij}$ đi tới $g$ reducer của nhóm hàng $\gamma(i)$; $b_{jk}$ đi tới $g$ reducer của nhóm cột $\gamma(k)$; REDUCE-KHỐI gọi lại REDUCE-TÍCH-VÔ-HƯỚNG cho từng ô.
- *Vì sao tốt hơn:* với $N=4$, $g=2$, $H$ giảm từ 128 xuống 64.
- *Khác (g) ở đâu:* reducer to hơn ($q$ lớn hơn) thì cần ít bản sao hơn. Kể lại được.
- *Cận dưới (`s07-04`):* một reducer nhận $q$ giá trị chỉ tính trọn được nhiều nhất $q^2/(4N^2)$ ô, mà phải phủ đủ $N^2$ ô, nên số bản sao không thể ít hơn $2N^2/q$. Kể lại được nhờ hình chữ nhật $s\times t$. Riêng lý do $s=t$ cho nhiều ô nhất chỉ nằm ở bài recitation 02.8.

**(i) Hai công việc với khối vuông (MAP-KHỐI-VUÔNG, REDUCE-TỔNG-BỘ-PHẬN, MAP-ĐỒNG-NHẤT), mạch 7.**

- *Ý tưởng:* nhóm thêm chỉ số $j$. Mỗi reducer nhận một khối vuông của $A$ và một khối vuông của $B$, tính tổng bộ phận $x_{i\hat\jmath k}$; công việc thứ hai cộng các tổng bộ phận theo ô.
- *Các bước:* xem listing `s07-06` và bảng chạy tay `s07-07`.
- *Khác (h) ở đâu:* reducer không còn tính trọn một ô.

> **Không rút ra được (`s07-05`, `s07-07`, `s07-08`):**
> - Vì sao cách này gửi được ít hơn cận dưới vừa chứng minh: cận dưới chỉ áp cho reducer tính trọn ô, còn khối vuông chỉ tính tổng bộ phận. Không trang nào nói ra điều này.
> - Chạy tay `s07-07` cho $H_1+H_2=24$, nhiều hơn $H=16$ của một công việc ở `s06-04`. Sinh viên tự so hai trang sẽ kết luận cải tiến tệ hơn, vì mặt trang không nhắc rằng $q=2$ khác $q=4$ và phải so ở cùng $q$.
> - Với $N=g=2$, mỗi khối chỉ có một phần tử, nên chạy tay không cho thấy một tổng bộ phận gồm nhiều số hạng.

### 1.3 Từng công thức chính

| Công thức | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $C=I+H$ (`s01-07`) | $I$ là tổng lượng các tác vụ Map đọc, $H$ là tổng lượng các tác vụ Reduce nhận. Đầu ra không tính vì nó là đầu vào của tác vụ sau. | Vì sao $I$ tính cả phần đọc trên máy của chính tác vụ (mục 1.1). |
| $T_P=(n/P-1+P-1)\tau$ (`s02-10`) | (1) mỗi máy cộng phần $n/P$ số của mình; (2) pha Reduce. Thêm máy thì pha Map ngắn lại, pha Reduce dài ra, và bảng cho thấy $P=4$ tốt nhất. | **Không rút ra được:** vì sao pha Reduce tốn $P-1$ phép cộng (một máy cộng $P$ tổng bộ phận); $P$ tốt nhất là $\sqrt n$; mô hình "cộng $n$ số" liên quan gì đến đếm từ. |
| $\sum_p\lvert\mathcal K(Z_p)\rvert\le H\le\lvert Z\rvert$ (`s03-05`) | Cận dưới: mỗi tác vụ gửi ít nhất một cặp cho mỗi khóa nó có. Cận trên: không gộp gì thì gửi mọi cặp. | **Không rút ra được:** vì sao là một khoảng, tức hệ thống có thể không gọi Combine. |
| $(s,c)\oplus(s',c')$, $\phi=s/c$ (`s03-07`) | Cộng tổng với tổng, số lượng với số lượng; chia một lần ở cuối. | Đủ. |
| $I=n+mN$ (`s04-06`) | Đọc $n$ bản ghi của $A$, cộng $m$ lần đọc cả $v$, mỗi tác vụ một lần. | Đủ. |
| $I=n+mN/\beta$ (`s05-04`) | Mỗi tác vụ chỉ đọc đoạn $v$ dài $N/\beta$. | Lý do $H$ tăng ở $\beta=4$ (mục 1.2 f). |
| $H=\rho\lvert\mathcal I\rvert$; $\rho=N$, $q=2N$, $H=2N^3$ (`s06-02`, `s06-05`) | Mỗi đầu vào sinh $\rho$ cặp; mỗi phần tử tới $N$ ô; một ô cần $2N$ giá trị. | Dòng "Trực quan. $\rho q=2N^2$: $q$ tăng thì $\rho$ giảm" đặt ở thuật toán có $q$ cố định bằng $2N$, nên sinh viên không thấy $q$ tăng ở đâu. |
| $\rho=g$, $q=2N^2/g$, $H=4N^4/q$ (`s07-03`) | Mỗi phần tử $g$ bản sao; reducer nhận $N/g$ hàng và $N/g$ cột; thế $g$ theo $q$ thì gấp đôi $q$, $H$ giảm một nửa. | Đủ. |
| $\rho\ge2N^2/q$ (`s07-04`) | Đã kể ở mục 1.2 (h). | Bước 3 rất nén, rồi lặp lại nguyên ở `s07-10`. |
| $H_1+H_2=2gN^2+gN^2=3\sqrt2N^3/\sqrt q$ (`s07-08`) | (1) mỗi phần tử $g$ bản sao; (2) công việc 2 nhận các tổng bộ phận. | **Không rút ra được:** vì sao (2) bằng $gN^2$ (mỗi ô có $g$ tổng bộ phận) và vì sao $H$ giảm theo $\sqrt q$; dòng "Trực quan." chỉ nhắc lại công thức. |

### 1.4 Danh sách chỗ không rút ra được (cần sửa trước tiên)

| # | Trang | Chỗ thiếu |
|---|---|---|
| K1 | `s01-01`, `s01-05`, `s01-07`, `s08-03` | "Qua mạng" lệch với $C=I+H$; $I$ tính cả phần đọc trên máy của chính tác vụ. |
| K2 | `s01-08`, `s02-01`, `s02-02` | Tính chất ở `s02-01` không phải tính chất mà thuật toán cơ bản dùng; hình "đếm cục bộ" báo trước Combine mà không nói ra. |
| K3 | `s02-10` | Pha Reduce gồm $P-1$ phép cộng; $P$ tốt nhất là $\sqrt n$; liên hệ với đếm từ (lệch tải). |
| K4 | `s03-04`, `s03-05` | Thiếu tiền đề "Combine được gọi 0, 1 hay nhiều lần"; $\phi$ dùng trước khi giải nghĩa; $M_\kappa$ hai nghĩa. |
| K5 | `s03-08` | Không có lời gọi khung nối ba hàm. |
| K6 | `s05-01` | 8 TB và $\beta\ge125$ không có phép tính. |
| K7 | `s05-04` | Vì sao $\beta=4$ cho $H=16$. |
| K8 | `s06-02` | Dòng số thuộc bài toán khác với hình. |
| K9 | `s06-05` | Dòng $\rho q=2N^2$ đặt sai chỗ. |
| K10 | `s07-05`, `s07-08` | Vì sao hai công việc vượt cận dưới; trực quan của $\sqrt q$; vì sao $H_2=gN^2$. |
| K11 | `s07-07` | 24 cặp so với 16 cặp, thiếu nhắc "so ở cùng $q$". |
| K12 | `s07-01` | Không nói giả định reducer được nhận $q=2\cdot10^4$ giá trị (gấp 10 lần $2N$), nên sinh viên không biết vì sao được phép nhóm. |

---

## 2. Mạch truyện của cả bài

### 2.1 Thứ tự các mạch

Thứ tự 1 → (2, 3) → (4, 5) → (6, 7) → 8 đúng mạch logic: từ khóa có sẵn (từ), sang khóa phải chọn (hàng $i$), rồi đến lúc một đầu vào góp vào nhiều đầu ra (ô $(i,k)$). Đặt Combine (mạch 3) trước nhân ma trận–véc-tơ là đúng, vì mạch 4 dùng Combine ngay trong thuật toán chính.

Có hai điểm nên chỉnh:

1. **Trung bình cộng là bài toán thứ tư nhưng không được đặt như một bài toán.** Ở `s03-06`, đầu vào và đầu ra chỉ hiện sau ý tưởng, tại listing `s03-08`. Nên thêm "**Đầu vào:** $n\ge1$ số ở nhiều máy. **Đầu ra:** $\mu$." vào `s03-06`. Câu này ngắn và không tốn thêm trang.
2. **Ví dụ trung tâm "kho web" bị bỏ dở.** Nó mở bài ở `s01-05` rồi không xuất hiện lại trên mặt trang. Ghi chú có câu "Trên kho web, $H$ bằng tổng số từ của 400 TB văn bản" (§2.4). Nên đưa câu này lên `s02-09`, và đưa vào `s08-03` để đóng vòng câu hỏi trung tâm.

### 2.2 Câu hỏi và đầu ra của từng mạch

| Mạch | Câu hỏi | Đầu ra | Nhận xét |
|---|---|---|---|
| 1 | $b_{21}$ góp vào ô nào | ba bài toán, $C=I+H$ | Câu hỏi chuẩn bị cho mạch 6, không cho mạch 2. Nên để lời giải tô hai ô (1,1), (2,1) trên tích $2\times2$, và gọi lại ở fragment 1 của `s06-04` (mục 4). |
| 2 | REDUCE gọi mấy lần | khung, tính đúng, $C=2\sum\ell_i$, $T_P$ | Câu hỏi tốt, đánh đúng chỗ dễ nhầm giữa reducer và tác vụ. |
| 3 | Combine gửi trung bình cục bộ thì Reduce trả gì | $H$ từ 5 còn 4; $(s,c)$ | Tốt. Phương án (C) 4,25 gắn với `s02-01`. |
| 4 | Khóa nào gom đủ số hạng của $y_4$ | $I=n+mN$ | Tốt nhất bài: bảng so sánh với $c(w)$ biến tính chất thành lựa chọn khóa. |
| 5 | $\beta=2$ thì $I$ bằng bao nhiêu | $I=n+mN/\beta$ | Ổn, nhưng câu hỏi chỉ kiểm phép thế số, không kiểm ý "bộ nhớ". |
| 6 | Map phát mấy cặp | $\rho=N$, $H=2N^3$ | Tốt. |
| 7 | Cùng $q$, hai công việc ít cặp hơn khi nào | so sánh ba thuật toán | Tốt, nhưng thiếu câu "vì sao vượt được cận dưới" (K10). |
| 8 | ba câu tự kiểm tra | bảng tổng kết | Cột "Gửi qua mạng" ở `s08-03` trộn $H$ với phần đọc $mN/\beta$ (K1). Dòng "ma trận–véc-tơ: $n$ cặp" là số không có Combine, lệch với mạch 4 vốn dùng Combine ($H=8$). |

### 2.3 Liên kết giữa các mạch

Bảng liên kết ở `storyboard-chung.md` mục 1 chặt chẽ. Tuy vậy vài liên kết khai là "có số trên mặt trang" nhưng mặt trang không có số đó:

- **2 → 3:** `s03-01` được ghi là "giới hạn kế thừa một dòng có số", nhưng mặt trang chỉ có Định nghĩa và dòng khẳng định. Nên thêm dòng: "Mạch 2: máy 1 gửi (mèo,1) hai lần; $H=5$ cặp cho 5 từ." Hình (the,1)×4 có thể đổi sang "mèo" để khớp ví dụ xuyên suốt. Nếu giữ "the" (DG04 §4.3) thì ghi nguồn.
- **4 → 5:** `s05-01` có "8 TB" nhưng không có phép tính (K6).
- **5 → 6:** `s06-01` nên có vế đối chiếu "Mạch 4: một bản ghi, một cặp; ở đây một phần tử, $N$ cặp".
- **6 → 7:** `s07-01` thiếu giả định $q=2\cdot10^4$ (K12).
- **Cận dưới → khối vuông:** thiếu câu nối "muốn ít hơn ở cùng $q$ thì phải hơn một công việc". Câu này có ở ghi chú (sau Nhận xét 02.39) nhưng không có trên `s07-04` hay `s07-05`.

---

## 3. Kiểm trình tự NT-DSFA-14

Trình tự chuẩn: bài toán → ví dụ → ứng dụng (một lần, ở mạch 1) → tính chất (kèm chứng minh nếu có) → ý tưởng → mã giả kèm chạy tay ngay sau → cài đặt → đánh giá → cải tiến → bài tập cuối mạch.

Phần đạt: mọi trang chạy tay đứng ngay sau listing, số liệu hiện dần bằng fragment, hàm con có tên và được gọi lại (CÔNG-VIỆC-MAPREDUCE được gọi lại ở `s04-03`, `s06-03`, `s07-02`, `s07-06`), ứng dụng chỉ nêu một lần ở `s01-11`, không có đoạn mã trên trang chiếu.

**Các chỗ lệch:**

| # | Mạch, bước | Trang | Lệch | Đề xuất |
|---|---|---|---|---|
| T1 | 1, bước 3 | `s01-11` | Bảng chỉ nêu hệ thống và quy mô ("Google, chỉ mục, 20 TB"), không nêu **vai trò của thuật toán trong hệ thống**. | Đổi cột "Việc tính" thành "Vai trò". Đếm từ: chỉ mục đảo, cho mỗi từ danh sách tài liệu, là một công việc trong chuỗi 5–10 công việc trên hơn 20 TB. PageRank: mỗi vòng lặp là một phép $y=Av$, $N$ cỡ $10^{12}$, 10–15 phần tử khác 0 mỗi hàng. `BlockMatrix.multiply`: gửi mỗi khối tới các khối kết quả cần nó, và `numMidDimSplits` chia chỉ số $j$, đúng ý khối vuông của mạch 7. Mọi số đều có trong ghi chú §1.2–§1.4. Chỉ thay chữ trong ô bảng. |
| T2 | 2, bước 4 | `s02-01` | Tính chất được nêu là gộp tổng bộ phận, vốn là tính chất mà Combine dùng. Tính chất mà thuật toán cơ bản dùng (tổng theo các khóa khác nhau độc lập; thứ tự không quan trọng) không có trên mặt trang. Bổ đề 02.7 có chứng minh nhưng mặt trang không có cả ý chứng minh. | Thêm hai dòng: "Tổng của hai từ khác nhau độc lập: tính được trên hai máy khác nhau." và "Ý chứng minh: mọi hoán vị là chuỗi đổi chỗ hai phần tử kề nhau." Để có chỗ, đưa dòng định nghĩa bằng ký hiệu ⊕ xuống chú thích hình. |
| T3 | 2, bước 8 | `s02-08` đến `s02-10` | Đánh giá thiếu **bộ nhớ** (reducer của từ $w$ giữ $c(w)$ giá trị) và **trường hợp xấu nhất** (lệch tải: pha Reduce mất ít nhất $(c(w^*)-1)\tau$, Nhận xét 02.18 của ghi chú). | Thêm một dòng "**Trường hợp xấu:** từ nhiều nhất $w^*$ giữ pha Reduce ≥ $(c(w^*)-1)\tau$" vào `s02-10`, đồng thời đổi bảng $T_P$ sang hình cột (mục 4, H2) và chuyển định nghĩa $S_P$ thành nhãn trục để giữ trong trần số đếm. |
| T4 | 3, bước 9 | `s03-08` | Mã giả không có thủ tục cấp trên gọi CÔNG-VIỆC-MAPREDUCE, trong khi Thuật toán 02.24 của ghi chú có lời gọi này. | Thêm vào cột phải hai dòng: `TRUNG-BÌNH-CỘNG(X, m, r, h)`, `1 trả CÔNG-VIỆC-MAPREDUCE(X, MAP-TRẠNG-THÁI, REDUCE-TRUNG-BÌNH, m, r, h, COMBINE-TRẠNG-THÁI)`. |
| T5 | 3, bước 6 | `s03-02`, `s04-03` | CÔNG-VIỆC-MAPREDUCE có sáu tham số, nhưng `s04-03` gọi nó kèm câu văn ", có Combine, COMBINE là REDUCE-CỘNG". Đây là cách gọi ngoài chữ ký thủ tục. | Ở `s03-02` ghi chữ ký mở rộng `CÔNG-VIỆC-MAPREDUCE(X, MAP, REDUCE, m, r, h, COMBINE)`, COMBINE có thể vắng, giống tham số `combine_fn=None` trong gói mã. Các lời gọi sau truyền COMBINE như một tham số. |
| T6 | 3, bước 8 trong vòng cải tiến | `s03-08` | Tính đúng của trạng thái (Hệ quả 02.25) chỉ nằm ở ghi chú diễn giả; chi phí "$H\le m$" đứng trên trang listing, trước chạy tay. | Chấp nhận được với vòng rút gọn. Chỉ cần thêm vào dòng kết `s03-09`: "Ba hàm thỏa giả thiết của `s03-04`: kết quả không đổi." |
| T7 | 3, bước 10 | — | Mạch 3 không có bài tập cuối mạch. | Xem đề xuất N1 (mục 5): có cách bù trang. |
| T8 | 4, bước 8 | `s04-06` | Đánh giá thiếu **bộ nhớ** (mỗi tác vụ giữ $N$ thành phần của $v$, Mệnh đề 02.30(c)) và **tốt nhất / xấu nhất** của $H$ khi có Combine: phần đầu vào là trọn hàng cho $H=N=4$, phần là một cột cho $H=n=16$, chia khối $2\times2$ cho 8. | Thêm dòng "Có Combine: $\tB H$ từ 4 (phần trọn hàng) tới 16 (phần một cột); khối $2\times2$: 8." Để giữ trần 40, chuyển dòng "**Tính đúng.**" sang fragment cuối của `s04-04`, nơi $y$ vừa được tính. Tại đó trang đang khoảng 38 chữ, nên người dựng deck phải rút bớt chữ trong một ô bảng. |
| T9 | 5, bước 6 | `s05-02` | NHÂN-THEO-DẢI không gọi hàm con bằng tên. Dòng 2 "chia mỗi $X^{(\delta)}$ thành $m_\delta$ phần" bỏ mất "bằng CHIA-ĐẦU-VÀO", dù ghi chú có ghi. Dòng 4 là câu văn "phân phối và nhóm, chạy Reduce…". | Dòng 2: `chia mỗi X⁽ᵟ⁾ bằng CHIA-ĐẦU-VÀO(X⁽ᵟ⁾, m_δ)`. Dòng 4: `G ← PHÂN-PHỐI-VÀ-NHÓM(…); Y_z ← CHẠY-REDUCE(G_z, REDUCE-CỘNG); điền hàng vắng`. Cột phải vẫn ≤ 14 dòng. |
| T10 | 5, bước 10 | — | Không có bài tập cuối mạch. Bài tập 02.3 bị chuyển sang bài về nhà. | Chấp nhận với vòng rút gọn nếu tác giả đồng ý, nhưng phải ghi vào `NGUYEN-TAC-HOC-PHAN.md` như storyboard đã đề xuất ở mục 13. |
| T11 | 6, bước 5 và 7 | `s06-02`, `s06-03` | (a) Thước đo $q$, $\rho$ (thuộc bước đánh giá) được định nghĩa trước mã giả. Chấp nhận được vì hình nhân bản minh họa luôn ý tưởng. (b) Bước cài đặt chỉ còn dòng "Lưu ý: không Combine", là tính chất thiết kế chứ không phải điểm cài đặt. | Đổi dòng Lưu ý thành hai điểm cài đặt thật: "bản ghi mang tên ma trận A/B; reducer ghép theo $j$ bằng hai từ điển $a'_j$, $b'_j$". Đưa "không Combine" vào dòng dưới listing. |
| T12 | 6, bước 8 | `s06-05` | Thiếu thời gian và tính toán (ghi chú: $N^3$ phép nhân ở reducer, mỗi reducer $2N$ giá trị), thiếu trường hợp ma trận thưa (các phép đếm trở thành cận trên). | Thay dòng "Trực quan. $\rho q=2N^2$…" (K9) bằng "**Trực quan.** Mỗi phần tử $N$ bản sao: $H$ gấp $N$ lần đầu vào." Thêm "$N^3$ phép nhân; ma trận thưa: các số trên là cận trên". Chuyển ý $\rho q=2N^2$ sang `s07-03`. |
| T13 | 7, bước 4 và 8 | `s07-04`, `s07-10` | Cận dưới là **tính chất của bài toán** (bước 4) nhưng đứng giữa mạch cải tiến; bước 3 của nó trùng nguyên lời giải `s07-10`. | Giữ vị trí, vì về mặt sư phạm nó nằm đúng chỗ: nhóm hàng–cột đạt cận, nên muốn ít hơn phải đổi mô hình. Gọi rõ trên tiêu đề là "Tính chất của bài toán: cận dưới cho một công việc". Rút bước 3 của `s07-04` còn "Cộng mọi reducer và chia (Bài tập 02.5, `s07-10`):" rồi công thức. Chỗ trống dùng cho câu nối K10: "Cận chỉ áp cho reducer tính trọn ô." |

---

## 4. Đề xuất cách trình bày trực quan hơn

Các đề xuất dưới đây sửa trên trang có sẵn và không đổi số trang. Mọi chỗ thêm chữ đều phải đo lại bằng `deck_lint.py --counts`, vì nhiều trang đã sát trần.

### Ưu tiên 1: để sinh viên tự kể lại được (K1–K12)

1. **K1, `s01-05`, `s01-07`, `s08-03`.**
   - Sửa hộp câu hỏi `s01-05` thành "…phải **đọc và gửi** bao nhiêu dữ liệu?".
   - `s01-07` thêm **hình mới `i-va-h-slide.svg`**: hai máy, mỗi máy một đĩa và một tác vụ Map. Mũi tên đĩa → Map mang nhãn "$I$: đọc, kể cả đĩa của máy mình". Mũi tên Map → tác vụ Reduce đi qua ô "mạng", mang nhãn "$H$: gửi". Mũi tên đầu ra gạch chéo, nhãn "không tính". Viền $I$ dùng term-a, viền $H$ dùng term-b, kèm nhãn chữ, để định khóa màu cho cả bài. Để về trần 30 của trang có hình, rút định nghĩa còn "Chi phí truyền thông (communication cost): tổng đầu vào mọi tác vụ (task)."
   - `s08-03` tách cột "Gửi qua mạng" thành hai cột $\tA I$ và $\tB H$. Hàng ma trận–véc-tơ: $I=n+mN/\beta$; $H$ từ $N$ đến $n$ khi có Combine.
2. **K2, `s02-02`.**
   - Thêm dòng nối: "Map gửi từng (w,1); gửi số đếm cục bộ là việc của Combine (mạch 3)."
   - Hình `luong-mapreduce-slide.svg`: thay khóa chung $\kappa_1$ bằng cặp (chó,1) của hai văn bản, tô đường của hai cặp (chó,1) hội về $L_{\text{chó}}=[1,1]$; các cặp khác để xám, chưa ghi tên. Như vậy hình khớp với "Việc của sinh viên: theo dõi cặp (chó, 1)" mà storyboard đã ghi, mà vẫn chưa lộ toàn bộ vết của `s02-06`.
3. **K4, `s03-01`, `s03-04`.**
   - Thêm vào Định nghĩa ở `s03-01`: "Hệ thống gọi Combine 0, 1 hay nhiều lần."
   - Ở `s03-04` thêm "**Giả thiết:** … $\phi$ là bước cuối ở Reduce (đếm từ: $\phi$ đồng nhất)" và đổi $M_\kappa$ của bất biến thành "$W_\kappa$: giá trị của $\kappa$ còn chờ gửi ở mọi tác vụ".
4. **K4, `s03-05`.** Biến khoảng thành số: "Hệ thống bỏ Combine ở tác vụ 1: $H=3+2=5$; gọi ở cả hai: $2+2=4$." Số lấy từ câu tự kiểm tra 3 của ghi chú §3.1. Đặt câu này thay dòng "Hai văn bản: $4\le H\le5$" để hai đầu khoảng đều có một tình huống cụ thể.
5. **K6, `s05-01`.** Thêm dòng thay số: "$v$: $10^{12}\cdot8$ B $=8$ TB; $8\cdot10^{12}/6{,}4\cdot10^{10}=125$." Để giữ trần 30, chuyển công thức $\lceil j\beta/N\rceil$ xuống `s05-02`, nơi listing đã dùng nó.
6. **K7, `s05-04`.** Ghi vào ô Bộ nhớ của hàng $\beta=4$, hoặc vào dòng Trực quan: "mỗi tác vụ một cột: Combine không gộp được".
7. **K8, `s06-02`.** Thay dòng số bằng "Hai ma trận $2\times2$: $\tC\rho=2$, $\tD q=4$; nhân theo hàng: $\tC\rho=1$." để khớp hình.
8. **K10, K11, `s07-05`, `s07-07`, `s07-08`.**
   - `s07-05` thêm: "Cận dưới chỉ áp cho reducer tính trọn ô; ở đây reducer tính tổng bộ phận." Hình `khoi-vuong-slide.svg` thêm hai nhãn số theo ghi chú: "$x_{1\,1\,1}$: cột 1–2", "$x_{1\,2\,1}$: cột 3–4", để sinh viên thấy một tổng bộ phận gồm nhiều số hạng, bù cho chạy tay $2\times2$ suy biến.
   - `s07-07` thêm fragment 4: "Một công việc: $H=16$ nhưng $q=4$; so phải cùng $q$ (`s07-09`)."
   - Chú giải `s07-08` đổi (2) thành "$g$ tổng bộ phận mỗi ô"; dòng Trực quan đổi thành "Khối vuông: mỗi giá trị nhận được dùng cho nhiều phép nhân hơn."
9. **K12, `s07-01`.** Dòng mở: "Một công việc: $H=2\cdot10^9$ với $q=2N$. Cho reducer nhận $q=2\cdot10^4$ giá trị thì sao?"
10. **K3, `s02-10`.** Chú giải (2) đổi thành "một máy cộng $P$ tổng bộ phận"; thêm "nhỏ nhất tại $P=\sqrt n=4$".

### Ưu tiên 2: hình mới hoặc hình đổi

| Mã | Trang | Hình đề xuất | Thay cho |
|---|---|---|---|
| H1 | `s01-07` | `i-va-h-slide.svg` (mô tả ở mục 1 ngay trên). | Trang chữ. |
| H2 | `s02-10` | Biểu đồ cột chồng. Trục ngang $P=1,2,4,8,16$; mỗi cột gồm đoạn "pha Map" 15, 7, 3, 1, 0 và đoạn "pha Reduce" 0, 1, 3, 7, 15, đơn vị $\tau$; nhãn tổng 15, 8, 6, 8, 15 trên đỉnh cột; cột $P=4$ viền đậm, nhãn "$\sqrt n$". Hình chữ U cho thấy ngay sự đánh đổi giữa hai pha. | Bảng $n=16$. Dòng $S_P$ chuyển thành nhãn phụ dưới trục. |
| H3 | `s07-09` | Đồ thị log–log, $N=1000$: trục ngang $q$ từ $2\cdot10^3$ đến $2\cdot10^6$, trục dọc $H$. Đường dốc −1 "một công việc $4N^4/q$" (cũng chính là cận dưới), đường dốc −1/2 "hai công việc $3\sqrt2N^3/\sqrt q$"; giao điểm đánh dấu "$q=8N^2/9\approx8{,}9\cdot10^5$"; ba điểm của bảng ($2\cdot10^9$; $2\cdot10^8$; $3\cdot10^7$) chấm trên hai đường. Câu hỏi "khi nào" trở thành "bên trái giao điểm". | Ba hàng $N=1000$ của bảng; giữ hai hàng $N=4$ và tỷ số. Hình mới vẽ lại từ Ví dụ 02.17, thay cho `note-so-sanh-nhan-ma-tran.svg` vốn không có trong thư mục hình. |
| H4 | `s01-10` | Fragment lời giải tô viền hai ô 19 và 43 của $AB$ và hai số hạng $2\cdot7$, $4\cdot7$, kèm nhãn "$b_{21}$". | Lời giải chỉ bằng chữ. |
| H5 | `s06-04` | Fragment 1 thêm: "$a_{12}=2$ tới (1,1), (1,2); $b_{21}=7$ tới (1,1), (2,1)", gọi lại câu hỏi mạch 1. Tiêu đề cột bảng ghi "$(j,a_{ij})$; $(j,b_{jk})$" để "(1,1),(2,2)" không bị đọc thành tọa độ. | — |

### Ưu tiên 3: chỉnh nhỏ

- `s02-09`: thêm "Kho web: $H$ bằng số từ của 400 TB" để đóng vòng ví dụ trung tâm.
- `s08-04`: viết $2\cdot3\cdot144$ thay cho "$288\cdot3$". Thêm dòng "Hai công việc 1296 < 2592: dưới cận của mọi thuật toán một công việc." Dòng này là bằng chứng bằng số cho K10.
- `s07-09`: hàng "$N=4$, $q=8$, một công việc, nhóm, $g=4$" ghi là "một công việc ($g=N$)", vì đây chính là thuật toán của mạch 6.
- `s01-05`: đưa vào hộp câu hỏi một hình nhỏ ba biểu tượng (văn bản, véc-tơ, ma trận) để câu hỏi "tổng theo từ, theo ô" không đi trước định nghĩa ba bài toán.

---

## 5. Ngân sách trang (trần 72, NT-DSFA-16)

Các đề xuất ở mục 3 và 4 không đổi số trang. Riêng T7 (mạch 3 thiếu bài tập), có một phương án tự cân bằng:

| Đề xuất | Thay đổi | Trang bù |
|---|---|---|
| N1: thêm `s03-10` "Bài tập: trạng thái gộp cho phương sai". Câu hỏi ôn cuối chương 2 của ghi chú, có lời giải: trạng thái $(s,s_2,c)$, $\phi=s_2/c-(s/c)^2$. Câu tự kiểm tra 2 ở `s08-05` đổi thành câu ôn cuối chương 4 ($N=100$, $q=200$: thuật toán nào gửi ít nhất), vốn hợp với Tổng kết hơn. | +1 (mạch 3: 11 trang) | −1: **gộp `s02-11` vào `s02-09`**, vì Bài tập 02.1 chỉ lặp lại chứng minh Mệnh đề 02.15. Trang chung gồm: Mệnh đề; dòng hai văn bản; "Câu hỏi (Bài tập 02.1): $n$ bản ghi, Map phát $(a,b)$, gộp theo $a$: $C$?"; "Lời giải: một cặp mỗi bản ghi, $I=H=n$, $C=2n$." Ước khoảng 40 chữ, đúng trần 40, phải đo lại. Đổi thứ tự `s02-09` ↔ `s02-10` để trang chi phí kèm bài tập đứng cuối mạch 2 (bước 10 vẫn ở cuối mạch), và để liên kết 2 → 3 xuất phát từ $H=\sum\ell_i$ ngay trang trước. |

Tổng sau đề xuất: 11 + 11 + 11 + 8 + 5 + 7 + 11 + 8 = **72**, không vượt trần. Phương án này cần tác giả duyệt, vì nó lấy bài tập từ câu ôn cuối chương thay cho bài cuối mục §3.

---

## 6. Chấm điểm

Mục Kể lại như sinh viên làm được phần lớn nhưng chưa đủ: có 12 chỗ không rút ra được từ trang chiếu, trong đó ý 3 thiếu ở $T_P$, ở khoảng Combine và ở $H_1+H_2$. Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
