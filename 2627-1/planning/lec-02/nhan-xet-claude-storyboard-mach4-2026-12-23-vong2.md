# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Nhân ma trận–véc-tơ theo hàng", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `2d13b51` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach4-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Nhân ma trận–véc-tơ theo hàng", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 4, bản sau chỉnh sửa: Nhân ma trận–véc-tơ theo hàng

Tôi đã đọc `storyboard-mach.md`, `nhan-xet-truoc.md`, `storyboard-chung.md` và các mục §1.3, §4 của `ghi-chu.md`. Mọi số trên mặt trang tôi đã tính lại. Bảng chạy tay của `s04-04` đúng. $L_1,\dots,L_4$ đúng, $y=(9,8,9,11)$ đúng, $y_4=1+2+0+8=3+8=11$ đúng. Ở `s04-06`, $I=32$ đúng; ba cách chia cho $H=4$, 8 và 16, cũng đúng.

Trong báo cáo, mã trang viết gọn, ví dụ `s04-02` là `lec02-s04-02`.

**Tóm tắt:** Bản này sửa được phần lớn các lỗi nặng của lần trước:
- trang chạy tay đã có ma trận, có vạch khối và có $v_j$ ghi trên đầu cột;
- đã có trang tính đúng với bất biến;
- trang chi phí đã có hình ba lưới;
- phương án (C) đã bị bác bỏ;
- lead đã nêu lý do "nằm rải ở nhiều máy".

Còn bốn chỗ sinh viên chưa tự kể lại được:
1. $H$ đo gì, và vì sao $H$ ra 4, 8, 16.
2. Vì sao mỗi tác vụ Map phải đọc **cả** $v$. Ví dụ khối còn làm câu hỏi này rối thêm, vì mỗi khối chỉ cần nửa $v$.
3. "Hàng vắng" là gì.
4. Tính chất của bước 4 chưa có trên mặt trang.

Ngoài ra lead mới **nói trước đáp án** của câu hỏi ở `s04-01`, và bảng chạy tay giấu khóa vào tiêu đề cột.

---

## 1. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" và hình dự kiến.)*

### 1.1 Ý đồ của mạch

Ta cần tính $y=Av$, nhưng các bản ghi của một hàng nằm rải ở nhiều máy, giống các lần xuất hiện của một từ. Vì vậy không máy nào tự cộng đủ một $y_i$ (lấy từ lead `s04-00`). Mạch đi theo thứ tự sau:
- nhận ra $y_i$ là một tổng giống $c(w)$ (`s04-01`);
- chọn khóa là hàng (`s04-02`);
- viết mã giả (`s04-03`);
- chạy tay trên ma trận $4\times4$ (`s04-04`);
- chứng minh tính đúng bằng bất biến (`s04-05`);
- tính chi phí $I=n+mN$, và thấy $H$ thay đổi theo cách chia (`s04-06`);
- cuối cùng tổng quát hóa cho ma trận chữ nhật (`s04-07`).

Phần này kể được. Còn một chỗ hụt: lead đã khẳng định luôn "khóa hàng gom đủ mỗi thành phần". Vì thế ở `s04-01` sinh viên không còn gì để đoán.

### 1.2 Thuật toán NHÂN-MA-TRẬN-VÉC-TƠ (MAP-TÍCH; Combine và Reduce đều là REDUCE-CỘNG)

**Ý tưởng trong một câu:** mỗi phần tử $a_{ij}$ được nhân với $v_j$ rồi gắn nhãn "hàng $i$". Mọi số hạng của $y_i$ vì thế về cùng một chỗ, và chỉ còn việc cộng. Kể được từ `s04-02` và hình `khoa-hang-slide.svg`: hai cụm «1, 2» và «0, 8» cùng đổ về «khóa 4: 11».

**Thuật toán làm gì, kể từng bước:**
1. Mỗi tác vụ Map nhận một phần bản ghi. Lần gọi đầu tiên, nó đọc $v$ vào bộ nhớ. Kể được từ `s04-03` và fragment 1 của `s04-04`.
   - **Vì sao phải đọc cả $v$: không rút ra được từ trang chiếu** (`s04-02`, `s04-04`). `s04-02` chỉ khẳng định điều này. Ma trận ở `s04-04` còn cho thấy điều ngược lại: khối $A_{11}$ chỉ cần $v_1, v_2$. Sinh viên sẽ hỏi: "đọc thêm $v_3, v_4$ để làm gì?"
2. Với mỗi bản ghi, Map phát cặp (hàng, tích). Kể được từ listing. Có điều trong bảng `s04-04` khóa không hiện trong ô: tôi phải tự suy ra rằng "hàng dưới" của $A_{21}$ là hàng 4.
3. Combine cộng các tích cùng hàng ngay trong tác vụ. Kể được từ cột "Sau Combine".
4. Các cặp được nhóm theo hàng thành $L_i$, rồi Reduce cộng lại. Kể được từ fragment 5–6.
5. Bước *điền hàng vắng* đặt $y_i=0$ cho hàng không có cặp nào trong $Y$.
   - **Vì sao một hàng có thể vắng: không rút ra được từ trang chiếu** (`s04-03`). Trang chỉ ghi "hàng vắng: dòng 2 cho $y_i=0$", không nói rằng hàng toàn số 0 thì không được lưu.
   - Ở `s04-04`, fragment 6 có nhãn "điền hàng vắng" nhưng không có hàng nào để điền. Sinh viên không biết bước này đã làm gì.

**Vì sao giải được vấn đề:**
- Kể được: mọi tích của hàng $i$ mang cùng khóa $i$ nên về chung một danh sách (`s04-02`). Bất biến "tổng các giá trị mang khóa $i$ trên mọi máy bằng $y_i$" được giữ qua Map, Combine và Reduce (`s04-05`).
- Thiếu bước phân phối, tức chặng các cặp đi qua mạng (`s04-05`). Đây lại đúng là chặng có "nhiều máy".

**Khác đếm từ ở đâu:** kể được ba điểm:
- khóa phải tự chọn;
- giá trị là một tích chứ không phải số 1;
- Map cần thêm dữ liệu phụ là $v$.

Điểm "mỗi bản ghi góp vào **đúng một** $y_i$" (tính chất cho liên kết 5 → 6) không có ở `s04-01`. Đến `s04-05` nó mới hiện gián tiếp qua ô "phát … khóa $i$ một lần".

**Vì sao không chọn (A) hay (C):**
- (C) kể được ở mức "nhóm chỉ có một số, Reduce không cộng gì" (`s04-02`).
- Với (A), con số 16 **không rút ra được từ trang chiếu** (`s04-02`). Hình chỉ vẽ cột 4 bằng nét đứt, không ghi bốn giá trị $4,0,4,8$, cũng không ghi $v$.

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $c(w)=\sum_ic_i(w)$ cạnh $y_i=\sum_ja_{ij}v_j$ (`s04-01`) | Mỗi tổng chạy theo một chỉ số: văn bản $i$ ở bên trái, cột $j$ ở bên phải. Số hạng tương ứng là $c_i(w)$ và $a_{ij}v_j$. Từ hàng "chạy theo" tôi suy ra được $c_i(w)$ là số lần $w$ xuất hiện ở văn bản $i$. | Kể được. Nhưng thứ đứng **ngoài** dấu tổng ($w$ và $i$) mới là khóa, và bảng không có hàng nào nói điều đó. Chữ $i$ còn mang hai nghĩa: bên trái là văn bản, bên phải là hàng. |
| Bất biến (`s04-05`) | Cộng mọi giá trị mang khóa $i$ đang nằm trên mọi máy thì luôn được $y_i$. Map tạo ra các số hạng, Combine thay một nhóm số bằng tổng của nhóm, Reduce gom về một số. | Chữ "luôn" sai trước khi Map chạy, vì lúc đó tổng bằng 0. Thiếu bước phân phối. |
| $y_4=1+2+0+8=3+8=11$ (`s04-04`, `s04-05`) | Bốn tích của hàng 4, rồi hai tổng sau Combine, rồi $y_4$. | Kể được. |
| $\tA I=n+mN$ (`s04-06`) | (1) mỗi bản ghi được đọc một lần; (2) mỗi tác vụ trong $m$ tác vụ đọc một bản $v$ dài $N$. Thay số: $16+4\cdot4=32$. Nghĩa của $m$ lấy từ chú thích "m tác vụ: m bản sao v" ở `s04-03`; $N$ lấy từ "$\in\mathbb R^N$". | Kể được. |
| $\tB H$: $16\to8$ (`s04-04`); «$H=4$», «$H=8$», «$H=16$» (`s04-06`) | Combine làm $H$ giảm, và $H$ thay đổi theo cách chia. | **$H$ đo gì: không rút ra được từ trang chiếu** (`s04-04`, `s04-06`). Lần nhắc nghĩa gần nhất là ở `s02-08`, cách hơn 10 trang (NT9). **Quy tắc ra 4, 8, 16: không rút ra được từ trang chiếu** (`s04-06`). Mặt trang không có công thức "cộng, qua các phần, số hàng mà mỗi phần chạm tới" (MĐ 02.30b). Hình cũng không ghi số hàng của mỗi phần. |
| Bộ nhớ $N$ mỗi tác vụ (`s04-06`) | Mỗi tác vụ giữ cả $v$. | Kể được. |
| $\tA I=n+mN_2$ (`s04-07`) | $v$ dài $N_2$ (số cột), nên mỗi bản sao tốn $N_2$. | Kể được. |

### 1.4 Danh sách cần sửa trước hết

1. `s04-04`, `s04-06`: $H$ chưa được nhắc nghĩa, quy tắc tính $H$ khi có Combine cũng không có.
2. `s04-02`, `s04-04`: chưa có lý do "một phần có thể chứa mọi cột". Ví dụ khối còn gợi ý điều ngược lại.
3. `s04-03`, `s04-04`: chưa nói hàng vắng là gì, và trong ví dụ bước này không làm gì.
4. `s04-02`: hình không ghi $v$ và không ghi các giá trị của cột 4, nên không thấy được 16 từ đâu ra.
5. `s04-01`: thiếu tính chất của bước 4. `s04-00`: lead nói trước đáp án của câu hỏi.

---

## 2. Các đề xuất lần trước đã được xử lý đến đâu

| Đề xuất lần trước | Trang | Tình trạng | Đánh giá |
|---|---|---|---|
| Lead nêu lý do bản ghi nằm rải | `s04-00` | **Đã làm** | Tốt về nội dung. Nhưng lead viết thành câu khẳng định, nói luôn "khóa hàng", nên làm mất câu hỏi của mạch. Đề xuất lần trước kết thúc lead bằng câu hỏi. |
| Hàng "chạy trong tổng" | `s04-01` | **Đã làm** ("chạy theo") | Tốt: giờ suy ra được $c_i(w)$. Chưa có hàng "khóa", nên chưa gỡ được việc $i$ mang hai nghĩa. |
| Dòng tính chất của bước 4 | `s04-01` | **Không làm** (chuyển xuống ghi chú diễn giả vì đo vượt 40) | Bước 4 vẫn không có trên mặt trang. Mục 4 bên dưới chỉ cách cho vừa trần. |
| Rút gọn câu hỏi | `s04-01` | Không làm | — |
| Hình có vạch khối, nhãn $A_{21}$, $A_{22}$, hai cụm về «khóa 4: 11» | `s04-02` | **Đã làm** | Tốt. Thiếu $v$ trên đầu cột và thiếu số của cột 4. |
| Bác bỏ (C) | `s04-02` | **Đã làm** | Đủ dùng. Câu "không cộng gì" hơi cụt. |
| Lý do đọc cả $v$ | `s04-02` | **Không làm** | Chỗ hổng lớn thứ hai của mạch. |
| Lời gọi CÔNG-VIỆC-MAPREDUCE kèm chú thích Combine | `s04-03` | **Đã làm** theo quyết định chung (không thêm tham số) | Chấp nhận được. |
| `y ← (0,…,0) ∈ ℝᴺ` | `s04-03` | **Đã làm** | Tốt: bài tập `s04-07` chỉ thẳng được vào dòng 2. |
| Chú thích "m tác vụ: m bản sao v" | `s04-03` | **Đã làm** | Tốt: dòng mã nối thẳng với số hạng $mN$. |
| Giải thích hàng vắng (ma trận thưa bỏ số 0) | `s04-03` | **Không làm** | Chỉ còn "hàng vắng: dòng 2 cho $y_i=0$". |
| "Đầu vào: $X$: …" | `s04-03` | Làm một phần | Mặt trang ghi "cặp …", nhưng không có tên $X$ mà listing dùng. |
| Dòng "Lưu ý: $v$ dạng $j\mapsto v_j$" | `s04-03` | **Đã làm** | Mới nêu sự việc, chưa nêu hệ quả (tra $v_j$ theo $j$; giữ được một đoạn $v$, mở đường cho mạch 5). |
| Ma trận có vạch khối trên trang chạy tay | `s04-04` | **Đã làm** | Cải thiện lớn nhất. Thiếu nhãn $A_{11},\dots,A_{22}$ cạnh các khối. |
| Gom tích theo hàng | `s04-04` | **Đã làm** (cột "hàng trên" và "hàng dưới") | Gom thì đúng, nhưng khóa bị giấu vào tiêu đề cột (xem mục 4). |
| Vế "đọc thêm $v$" ở fragment 1 | `s04-04` | **Đã làm** | Tốt. |
| Fragment *điền hàng vắng* | `s04-04` | Làm một phần | Có nhãn, thiếu "không hàng nào vắng". |
| Tô liền mạch cho $y_4$ | `s04-04` | Làm một phần | Mới tô hàng 4 ở fragment 1–4. Chưa tô $L_4$ ở fragment 5 và $y_4$ ở fragment 6. |
| Trang tính đúng có bất biến | `s04-05` | **Đã làm** | Tốt. Thiếu bước phân phối; chữ "luôn" chưa chính xác. |
| Hình ba lưới và thanh $I$ | `s04-06` | **Đã làm** | Tốt, nhưng thiếu chú thích để đọc được hình (mục 4). |
| Nhắc nghĩa $H$; công thức $H$ có Combine | `s04-06` | **Không làm** | Chỗ hổng lớn nhất còn lại. |
| Gọi tên trường hợp tốt nhất và xấu nhất; $n$ phép nhân; "$I$ không phụ thuộc cách chia" | `s04-06` | **Không làm** | Bước 8 còn thiếu. |
| "Trực quan: một nửa $I$ là bản sao $v$" | `s04-06` | Không làm | Dòng hiện tại chỉ nhắc lại số hạng (2). |
| Đặt ví dụ $2\times3$ làm câu hỏi | `s04-07` | Không làm (để ở ghi chú diễn giả) | Xem mục 4: có cách làm không tốn số đếm. |
| Phương án trang (giữ 8 trang; `s04-05` thành tính đúng, `s04-06` thành chi phí) | cả mạch | **Đã làm** | Đúng phương án chính. |

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Tình trạng |
|---|---|---|
| 1 Bài toán, 2 Ví dụ, 3 Ứng dụng | mạch 1 | **Đúng.** Ứng dụng chỉ nêu một lần (PageRank, `s01-11`), mạch 4 không lặp lại; `CoordinateMatrix` ở ghi chú diễn giả. Lead `s04-00` nhắc lại bài toán. Dạng bản ghi hiện lại ở "Đầu vào" của `s04-03`. |
| 4 Tính chất | `s04-01` | **Còn lệch.** Trang chỉ có phép so sánh hai tổng và câu hỏi. Tính chất "mỗi bản ghi góp vào đúng một $y_i$, số hạng cần $v_j$" nằm ở ghi chú diễn giả. Tính chất này hiển nhiên nên không cần chứng minh, nhưng phải được phát biểu trên mặt trang. |
| 5 Ý tưởng | `s04-02` | Đúng vị trí. Thiếu lý do đọc cả $v$. |
| 6 Mã giả, hàm con có tên, gọi lại | `s04-03` | **Đạt.** Gọi lại CÔNG-VIỆC-MAPREDUCE và REDUCE-CỘNG; thủ tục MAP-TÍCH có tên; dòng nối không đánh số. |
| 6' Chạy tay ngay sau mã giả, hiện dần | `s04-04` | **Đạt.** Có ma trận, sáu fragment theo nhãn bước. Lệch nhỏ: fragment *điền hàng vắng* không có nội dung; khóa không hiện trong vết chạy. |
| 7 Cài đặt (không có mã) | dòng "Lưu ý:" ở `s04-03`; vế "mỗi tác vụ một khối" ở `s04-04` | **Lệch thứ tự, đã ghi nhận:** bước 7 đứng trước bước chạy tay, theo tiền lệ `s06-02`. Đánh đổi này chấp nhận được. Nhưng điểm cài đặt "thứ tự liệt kê bản ghi quyết định các phần" chưa được gọi là điểm cài đặt ở đâu cả, và cũng không nối với hệ quả lên $H$ ở `s04-06`. |
| 8 Đánh giá: bất biến, thời gian, bộ nhớ, tốt nhất, xấu nhất, trung bình | `s04-05`, `s04-06` | **Đã khá hơn nhiều, vẫn còn thiếu.** Đã có bất biến và cách giữ; đã có bộ nhớ $N$. Còn thiếu: bước phân phối trong bảng giữ bất biến; thời gian ($n$ phép nhân); tên "tốt nhất" và "xấu nhất" cho $H$ (ba lưới đã có số nhưng không gọi tên); một câu về trường hợp trung bình. Thuật toán tất định nên $I$ cố định với mỗi $m$; câu đó nói ra được qua nhãn «cùng $I=32$». |
| 9 Cải tiến | mạch 5 | Đúng: tách thành mạch vòng ngắn. |
| 10 Bài tập cuối mạch | `s04-07` | Đúng vị trí. Lời giải hiện cùng lúc với câu hỏi; quy định chỉ dùng fragment ở trang ▶ nên đây là giới hạn chấp nhận được. |

---

## 4. Góp ý theo trang

Mọi đề xuất dưới đây sửa tại chỗ, không thêm trang. Số đếm là ước lượng, người viết cần đo lại bằng `deck_lint.py --counts`.

### `s04-00`: trang tiêu đề

Đổi lead sang dạng câu hỏi để không lộ đáp án của `s04-01`. Câu mới 18 âm tiết, dưới trần 20:

> "Bản ghi của một hàng nằm rải ở nhiều máy như một từ; khóa nào gom đủ $y_i$?"

Dãy keys giữ nguyên.

### `s04-01`: tính chất

- **Thêm một hàng "khóa" vào cuối bảng:** ô đếm từ ghi "$w$", ô ma trận ghi "?". Bảng khi đó cho thấy bằng hình thứ đứng ngoài dấu tổng là khóa. Nó cũng gỡ được việc $i$ mang hai nghĩa: ở đếm từ, $i$ là thứ "chạy theo" chứ không phải khóa. Phương án sai (A) chính là lấy nhầm thứ "chạy theo" làm khóa, nên câu hỏi trở nên sắc hơn. Thêm khoảng +1 từ, vì trong ô bảng chỉ tính từ có chữ cái.
- **Đưa nửa đầu của tính chất lên mặt trang** để làm đúng bước 4: "Mỗi bản ghi góp vào đúng một $y_i$." (khoảng 8). Để bù, rút hộp câu hỏi thành "**Câu hỏi:** khóa nào gom đủ số hạng của $y_4$? (A) cột (B) hàng (C) cặp $(i,j)$", tức bỏ vế "Map phát (khóa, $a_{ij}v_j$)" (khoảng −4). Ước tính tổng: 30 + 1 + 8 − 4 ≈ 35, dưới trần 40.
- Vế "phần đầu vào có thể chứa mọi cột" chuyển sang `s04-02`, nơi nó trực tiếp sinh ra ý "đọc cả $v$".

### `s04-02`: ý tưởng

- **Hình `khoa-hang-slide.svg`:**
  - ghi $v_j$ = 1, 2, 3, 4 trên đầu bốn cột, như ma trận ở `s04-04`, để sinh viên tự nhân ra «1, 2», «0, 8»;
  - trên cột 4 nét đứt, ghi nhãn bốn tích «4, 0, 4, 8» và «tổng 16», đặt cạnh hộp «khóa 4: 11». Hai con số đứng cạnh nhau đủ để bác bỏ (A) mà không cần chữ.
- **Dòng thứ ba của cột phải** đổi thành: "Khóa hàng; phần nào cũng có thể chứa mọi cột, nên Map đọc cả $v$." Thêm khoảng +5, trang lên khoảng 30, đúng trần. Nếu vượt trần, rút dòng (C) thành "Khóa $(i,j)$: nhóm một số hạng."

### `s04-03`: mã giả

- "**Đầu vào:** $X$: cặp $((i,j),(i,j,a_{ij}))$; $v\in\mathbb R^N$." Tên $X$ khi đó khớp với dòng 1 của listing.
- "**Trường hợp biên:** hàng toàn 0 không có bản ghi; dòng 2 cho $y_i=0$." Thêm khoảng +4.
- "**Lưu ý:** giữ $v$ dạng bảng $j\mapsto v_j$; giữ được cả một đoạn $v$." Nửa câu sau là điểm cài đặt có hệ quả, và nó mở đường cho mạch 5. Thêm khoảng +6.
- Ước tính tổng: 30 + 1 + 4 + 6 ≈ 41, vượt trần 40 một chút. Bỏ "vào bộ nhớ" ở "Giả thiết" ("$v$ vừa bộ nhớ" giữ nguyên ý) hoặc bỏ chữ "bảng" để về 40.

### `s04-04`: chạy tay ▶

- **Cho khóa hiện ra trong vết chạy.** Đây là điểm trực quan quan trọng nhất, vì cả mạch xoay quanh khóa. Tiêu đề hai cột giữa đổi thành "cặp, hàng trên" và "cặp, hàng dưới". Mỗi ô ghi theo đúng dạng của ghi chú, ví dụ ở hàng $A_{21}$: $(3,2\cdot1),\ (3,0\cdot2)$ và $(4,1\cdot1),\ (4,1\cdot2)$. Mỗi ô vẫn là một công thức, nên số đếm không đổi. Sinh viên thấy ngay khóa 4 xuất hiện ở hai tác vụ.
- **Gắn nhãn khối:** đặt sơ đồ $\begin{bmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{bmatrix}$ cạnh ma trận, trong cùng công thức hiển thị (không tính vào số đếm). Như vậy cột "Tác vụ" đọc được ngay.
- **Fragment 5** tô $L_4=[3,8]$. **Fragment 6** tô $y_4=11$, và thêm vế "đủ bốn khóa, không hàng nào vắng" (khoảng +6). Mọi bước của listing khi đó đều để lại dấu vết.
- **Nhắc nghĩa $H$** tại chỗ dùng lần đầu trong mạch: "$\tB H$ (cặp gửi đi): $16\to8$." Thêm khoảng +2.
- Ước tính tổng: 29 + 6 + 2 ≈ 37, dưới trần 40.

### `s04-05`: tính đúng

- Bất biến viết lại: "**Bất biến:** từ sau Map, tổng các giá trị khóa $i$ trên mọi máy bằng $y_i$." Đổi "luôn" thành "từ sau Map", vì trước Map tổng bằng 0.
- **Thêm hàng "Phân phối | chỉ chuyển chỗ"** giữa Combine và Reduce. Đây là chặng duy nhất đi qua mạng, nên cũng là nơi sinh viên hay ngờ là sai. Thêm khoảng +4.
- Để vừa trần 50: rút ô Reduce thành "một lần gọi, đủ $L_i$"; bỏ nhãn "Kiểm tra $y_4$:", vì dòng hiển thị $1+2+0+8\to3+8\to11$ đã tự nói đủ. Thêm cột thứ ba "Vai trò" (tạo, giữ, giữ, gom), giống bảng khởi tạo–duy trì–kết thúc ở `s03-04`, chỉ khi còn chỗ.

### `s04-06`: chi phí

- **Hình `ba-luoi-h-slide.svg`:**
  - thanh $I$ vẽ hai đoạn **dài bằng nhau**: «16 bản ghi» và bốn ô «$v$». Thay dòng "Trực quan" bằng nhãn hình «nửa là bản sao $v$»;
  - dưới mỗi lưới, ghi số hàng một phần chạm tới: «1 hàng mỗi phần», «2 hàng mỗi phần», «4 hàng mỗi phần». Chỉ khi có số này sinh viên mới tự suy ra được $4=4\cdot1$, $8=4\cdot2$, $16=4\cdot4$;
  - đặt nhãn «tốt nhất», «ví dụ», «xấu nhất» trên ba lưới, viền đậm lưới theo khối vì đó là cách chia của `s04-04`;
  - một nhãn chung «cùng $I=32$» cho cả ba lưới: $I$ không phụ thuộc cách chia, $H$ thì có;
  - tiêu đề lưới ghi «liệt kê theo hàng», «theo khối», «theo cột» thay cho «chia theo …». Như vậy điểm cài đặt (thứ tự bản ghi quyết định các phần) có hệ quả nhìn thấy được.
- **Cột phải:**
  - đổi "Có Combine, $\tB H$ đổi theo cách chia." thành "Có Combine, $\tB H$: cộng số hàng mỗi phần chạm tới." Đây là MĐ 02.30(b) bằng lời;
  - đổi "Bộ nhớ: $N$ mỗi tác vụ." thành "Bộ nhớ $N$ mỗi tác vụ; $n$ phép nhân." Thời gian khi đó có mặt trên trang;
  - bỏ dòng "**Trực quan.** …" (khoảng −8, nội dung đã chuyển thành nhãn hình).
- Ước tính tổng: 29 + 2 + 3 − 8 ≈ 26, dưới trần 30.
- Ở ghi chú diễn giả: "$A_{11}$ chỉ dùng $v_1,v_2$, nhưng hệ thống không biết trước phần nào chứa cột nào". Câu này nối sang mạch 5.

### `s04-07`: bài tập

- Thêm một công thức hiển thị (không tính vào số đếm): $A=\begin{bmatrix}1&2&3\\4&5&6\end{bmatrix},\ v=(1,1,1)\ \Rightarrow\ y=(6,15)$. Bài tập có thêm một phép kiểm cụ thể.
- Câu "Dòng 2 của listing tạo $N_1$ số 0" thêm "không phải $N_2$", vì đó là lỗi dễ mắc nhất (khoảng +3).

---

## 5. Ngân sách trang

Mạch 4 vẫn 8 trang. Tổng phần giảng vẫn 72 trang (NT-DSFA-16). Mọi đề xuất trên đều sửa tại chỗ; không thêm, gộp hay bỏ trang nào.

---

## 6. Chấm điểm

So với lần trước, cả bảy tiêu chí đều tăng. Ba tiêu chí bị chặn dưới 9 vì những lý do sau:
- **Ý đồ của mạch** và **Hiểu trực quan thuật toán**: mục Kể lại còn năm chỗ "không rút ra được từ trang chiếu" (`s04-02` hai chỗ, `s04-03`, `s04-04`, `s04-06`).
- **Liên kết ví dụ–toán**: ở ý 3, $H$ chưa kể lại được.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |
