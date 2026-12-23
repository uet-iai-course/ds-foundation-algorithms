# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Đếm từ bằng một công việc MapReduce", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `8bf00e8` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Đếm từ bằng một công việc MapReduce", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 2: Đếm từ bằng một công việc MapReduce (`lec02-s02-00` … `lec02-s02-11`)

Cả báo cáo gọi trang bằng mã ngắn `s02-kk`, ứng với `lec02-s02-kk`.

---

## 1. Kể lại như sinh viên

*Tôi là sinh viên mới học học phần này. Tôi chỉ đọc mục "Mặt trang" và phần mô tả hình dự kiến của 12 trang.*

### 1.1 Ý đồ của mạch

Mạch này dạy tôi viết một công việc MapReduce để đếm từ và chứng minh nó đúng (`s02-00`). Mạch đi từ một tính chất của phép cộng: cộng từng phần ở nhiều máy rồi gộp lại thì vẫn ra cùng tổng (`s02-01`). Sau đó mạch nêu ba pha Map, nhóm theo khóa, Reduce và hàm phân phối $h$ (`s02-02`, `s02-03`), cho mã giả và chạy tay trên hai văn bản (`s02-04` đến `s02-06`), rồi kết thúc bằng tính đúng, chi phí truyền thông và thời gian (`s02-08` đến `s02-10`).

**Vấn đề và lý do phải giải quyết: không rút ra được từ trang chiếu (`s02-00`, `s02-01`).** Không trang nào trong mạch nhắc lý do không gom cả kho về một máy để đếm. Cũng không trang nào nói rằng một máy không tự tính được tổng số lần một từ xuất hiện. Phải tới `s02-06` tôi mới thấy hai máy, mỗi máy giữ một văn bản, và tự đoán ra vấn đề.

### 1.2 Các phương pháp và thuật toán

**(a) Gộp tổng bộ phận (`s02-01`)**
- *Ý tưởng:* mỗi máy cộng các số của mình, sau đó cộng các tổng bộ phận lại.
- *Cách làm:* máy 1 có 2 và 1, cộng ra 3. Máy 2 có 4 và 3, ra 7. Máy 3 có 9 và 5, ra 14. Gộp 3, 7, 14 theo hai thứ tự khác nhau đều ra 24.
- *Vì sao đúng:* phép gộp kết hợp và giao hoán. Phép lấy trung bình thì không kết hợp nên cho hai kết quả khác nhau.
- *Liên quan gì tới đếm từ: không rút ra được từ trang chiếu (`s02-01`).* Trang chỉ có số, không có từ. Trang không nói số lần xuất hiện của một từ là một tổng các số 1 nằm rải trên nhiều máy. Trang cũng không nói mỗi từ là một tổng riêng.

**(b) CÔNG-VIỆC-MAPREDUCE với MAP-ĐẾM-TỪ và REDUCE-CỘNG (`s02-02`, `s02-04`, `s02-05`, `s02-06`)**
- *Ý tưởng:* Map biến mỗi lần xuất hiện của một từ thành cặp (từ, 1). Các cặp cùng từ được gom về một danh sách. Reduce cộng danh sách đó.
- *Các bước, theo lần chạy tay:*
  1. Chia đầu vào: máy 1 giữ "mèo chó mèo", máy 2 giữ "chó chim".
  2. Chạy Map: máy 1 phát (mèo,1) (chó,1) (mèo,1); máy 2 phát (chó,1) (chim,1).
  3. Phân phối và nhóm: $h$ gửi mèo và chim tới tác vụ 0, chó tới tác vụ 1. Hai cặp chó từ hai máy gặp nhau trong danh sách [1,1].
  4. Chạy Reduce: mỗi danh sách được cộng lại, ra mèo 2, chim 1, chó 2.
- *Vì sao giải được vấn đề:* mọi cặp cùng khóa về một danh sách (`s02-02`). Nhờ vậy có một chỗ thấy đủ các lần xuất hiện của "chó".
- *Khác phương pháp (a) ở đâu: không rút ra được từ trang chiếu (`s02-01`, `s02-02`, `s02-05`).* Ở (a), mỗi máy cộng trước. Ở đây Map không cộng gì mà gửi từng số 1. Không trang nào nói vì sao, và cũng không nói tính chất ở `s02-01` được dùng ở bước nào.
- *Phần nào người lập trình viết, phần nào hệ thống làm: không rút ra được từ trang chiếu (`s02-02`, `s02-04`).*
- *MAP-ĐẾM-TỪ được cắm vào khung ở đâu: không rút ra được từ trang chiếu (`s02-05`).* Listing định nghĩa hai hàm nhưng không dòng nào gọi CÔNG-VIỆC-MAPREDUCE với chúng. Tôi chỉ đoán ra nhờ `s02-06`.

**(c) Hàm phân phối $h$ (`s02-03`)**
- *Ý tưởng:* $h$ chọn tác vụ Reduce cho mỗi khóa. Một tác vụ có thể chạy nhiều reducer, mỗi reducer lo một khóa.
- *Vì sao cần $h$ và $h$ trông như thế nào: không rút ra được từ trang chiếu (`s02-03`).* Trang không nói số tác vụ ít hơn số từ. Trang cũng không nói $h$ là hàm băm lấy dư cho $r$. Ở `s02-07` có ghi "mặc định CRC-32" nhưng không giải thích vì sao.

**(d) Lập luận tính đúng (`s02-08`)**
- Hai hàng đầu tôi kể lại được. Sau Map, mỗi vị trí trong văn bản cho đúng một cặp. Vì $h$ là hàm, các cặp cùng khóa về một tác vụ và danh sách đủ phần tử.
- *Hàng 3: không rút ra được từ trang chiếu (`s02-08`).* Hàng này ghi "Reduce không theo thứ tự" dẫn tới "một lần mỗi khóa". Tôi không thấy vì sao việc không phụ thuộc thứ tự lại cho ra "một lần".
- *Đầu ra là (w, c(w)): không rút ra được từ trang chiếu.* Trang không có câu nào nối kết luận chung với bài toán đếm từ.

**(e) Mô hình cộng $n$ số trên $P$ máy (`s02-10`)**
- *Ý tưởng:* thêm máy thì pha Map ngắn lại nhưng pha Reduce dài ra.
- *Mỗi pha làm gì, và mô hình này có phải đếm từ không: không rút ra được từ trang chiếu (`s02-10`).*

### 1.3 Các công thức chính

| Công thức | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $(x\oplus y)\oplus z=x\oplus(y\oplus z)$; $x\oplus y=y\oplus x$ (`s02-01`) | Vế đầu: đổi cách nhóm không đổi kết quả. Vế sau: đổi thứ tự không đổi kết quả. Phản ví dụ trung bình: hai cách nhóm cho 6 và 4,25. | Từ hai tính chất này suy ra "mọi cách chia, mọi thứ tự" thế nào: **không rút ra được từ trang chiếu (`s02-01`)**. Trang chỉ có một ví dụ ra 24. |
| $I=\sum\ell_i$, $H=\sum\ell_i$, $C=2\sum\ell_i$ (`s02-09`) | $\ell_i$ là số từ của văn bản $i$. Mỗi văn bản được đọc một lần, mỗi từ phát một cặp. Hai văn bản: 5, 5, 10. | $I$ và $H$ đo cái gì, vì sao $C=I+H$: **không rút ra được từ trang chiếu (`s02-09`)**. Định nghĩa nằm ở `s01-07`, trước đó 12 trang nội dung. |
| $T_P=(n/P-1+P-1)\tau$, $S_P=T_1/T_P$ (`s02-10`) | (1) là pha Map, (2) là pha Reduce, $\tau$ là thời gian một phép cộng. $S_P$ là số lần nhanh hơn so với một máy. Bảng cho thấy $P=4$ nhanh nhất. | Vì sao pha Map là $n/P-1$ và pha Reduce là $P-1$; vì sao điểm tốt nhất là $P=4$: **không rút ra được từ trang chiếu (`s02-10`)**. |
| $C=2n$ (`s02-11`) | Mỗi bản ghi được đọc một lần và phát một cặp. | Không thiếu. |

**Các trang cần sửa trước:** `s02-00` và `s02-01` (vấn đề và cầu nối từ tính chất sang thuật toán), `s02-02` và `s02-05` (lý do Map phát số 1, ai viết phần nào, chỗ gọi lại hàm), `s02-03` (lý do cần $h$), `s02-08` hàng 3 và hệ quả, `s02-09` ($I$ và $H$ đo gì), `s02-10` (mô hình hai pha).

---

## 2. Đối chiếu với trình tự NT-DSFA-14

| Bước | Trang | Hiện trạng | Lệch |
|---|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 | Ứng dụng chỉ nêu ở `s01-11`, mạch 2 không lặp lại. | Đúng quy định ứng dụng nêu một lần. **Lệch NT13 (storyboard chung §1):** giới hạn mạch 1 để lại, gồm "132 ngày" và "không máy nào có số đếm 2 của chó", phải có số trên `s02-00` (lead) hoặc `s02-01`. Cả hai trang đều không có. |
| 4. Tính chất, kèm chứng minh nếu có | `s02-01` | Có định nghĩa, hình 24 và phản ví dụ trung bình. | **Lệch.** (i) Bổ đề 02.7 không được phát biểu trên mặt trang, chứng minh chỉ có ở ghi chú diễn giả. (ii) Thiếu hai tính chất mà thuật toán chính thật sự dùng: mỗi từ là một tổng độc lập, và mỗi số hạng góp đúng một lần (bản sao làm tổng thành 26, ghi chú §2.1). (iii) Hình minh họa "cộng trước ở từng máy", là ý của `s02-10` và mạch 3, không phải của CÔNG-VIỆC-MAPREDUCE. |
| 5. Ý tưởng | `s02-02`, `s02-03` | Ba pha với khóa chung $\kappa_i$; $h$ và reducer ở một trang riêng. | **Lệch nhẹ.** Thiếu phần "vì sao": phép so sánh với `words \| sort \| uniq -c` của ghi chú §2.2, và việc chia người viết / hệ thống. Mục "Việc của sinh viên" ở `s02-02` (theo dõi cặp chó) mâu thuẫn với hình dùng $\kappa_1,\kappa_2$. |
| 6. Mã giả đủ bước, hàm con có tên và được gọi lại | `s02-04`, `s02-05` | Đủ bốn hàm con của khung và hai hàm của đếm từ. | **Lệch:** MAP-ĐẾM-TỪ và REDUCE-CỘNG có định nghĩa nhưng không được gọi ở đâu. Ghi chú TT 02.11 có câu "Với đếm từ, $X=((1,d_1),…)$, MAP là MAP-ĐẾM-TỪ…", còn storyboard không đưa câu này lên trang. |
| 6. Chạy tay ngay sau mã giả, hiện theo lượt bấm | `s02-06` | Bốn lớp hình xếp chồng theo nhãn bước, lời giải ở fragment 5. | Đúng. Lỗi nhỏ: lớp 4 "tô ba lần gọi REDUCE" hiện đáp án trước fragment 5. |
| 7. Cài đặt (điểm lưu ý, không mã) | `s02-07` | Có ba điểm. | Đúng về vị trí. Các điểm thiếu "vì sao / sai thì ra sao", và bỏ sót bẫy "Map phải trả dãy, không trả tập" (ghi chú, sau Đ 02.8). |
| 8. Đánh giá: bất biến và cách giữ | `s02-08` | Bảng ba bước. | **Lệch:** hàng 3 sai logic. "Một lần mỗi khóa" đến từ việc mỗi khóa nằm trong đúng một nhóm, không đến từ thứ tự. Thiếu Hệ quả 02.14, tức đầu ra là $(w,c(w))$. Không gọi tên "bất biến". |
| 8. Thời gian, bộ nhớ | `s02-09`, `s02-10` | Có chi phí truyền thông. Thời gian được tính cho "cộng $n$ số". | **Lệch:** mặt trang không nối mô hình $T_P$ với công việc đếm từ. Không có bộ nhớ (một reducer giữ cả $L_\kappa$). Không có số phép cộng $\sum\ell_i-\lvert\mathcal W\rvert$ của TT 02.11. |
| 8. Tốt nhất, xấu nhất, trung bình | (không trang nào) | Lệch tải (Nhận xét 02.18) chỉ có trong ghi chú diễn giả `s02-10`. | **Lệch:** thiếu hẳn trường hợp xấu nhất trên mặt trang. |
| 9. Cải tiến | mạch 3 | Thuộc mạch cặp, đúng bố cục NT-DSFA-16 (d). | Không lệch. Chỉ thiếu móc nối trên mặt trang (máy 1 gửi (mèo,1) hai lần). |
| 10. Bài tập cuối mạch | `s02-11` | Bài tập 02.1, có lời giải. | Đúng. Lời giải hiện cùng lúc với đề (giới hạn fragment), nên giảng viên cần dừng lại trước khi đọc lời giải. |

---

## 3. Góp ý theo trang

### `s02-00`: viết lại lead để mang vấn đề kế thừa (sửa lệch NT13)
- **Lead đề xuất:** "Không máy nào tự có số đếm 2 của chó; mỗi từ là một tổng riêng, gom số hạng về một chỗ rồi cộng." (khoảng 24 âm tiết; trang tiêu đề không tính số đếm)
- Câu "sinh viên viết được… và chứng minh nó đúng" đã có trên trang Mục tiêu, có thể bỏ ở đây.

### `s02-01`: phát biểu bổ đề, thêm điều kiện "đúng một lần", nói rõ tính chất dùng ở đâu
- Chuyển hai đẳng thức của định nghĩa sang công thức hiển thị (không tính số đếm). Như vậy có chỗ cho bổ đề:
  - "**Định nghĩa.** $\oplus$ kết hợp (associative), giao hoán (commutative):" kèm công thức hiển thị;
  - "**Bổ đề.** Khi đó mọi cách chia, mọi thứ tự gộp cho cùng kết quả." Câu này thay dòng khẳng định "cùng 24", vì 24 đã có trong hình;
  - giữ dòng phản ví dụ trung bình.
- **Hình `cong-sau-so-slide.svg`:** thêm một ô nhỏ góc phải. Trong ô, số $a_1=2$ có bản sao trên máy 2 và tổng bị gạch thành **26**, nhãn "bản sao: 26". Ô này cho thấy điều kiện "mỗi số hạng góp đúng một lần" và báo trước giả thiết 1 của `s02-08`.
- Ghi chú diễn giả nêu ý chứng minh trong một câu: mọi hoán vị là chuỗi các lần đổi chỗ hai phần tử kề nhau. Ghi chú cũng nói rõ thuật toán chính dùng phần (b), tức thứ tự trong $L_\kappa$ không quan trọng, ở REDUCE-CỘNG. Hình "cộng trước ở máy" sẽ được dùng lại ở `s02-10` và mạch 3.
- Số đếm ước khoảng 27, dưới trần 30.

### `s02-02` + `s02-03`: gộp thành một trang ý tưởng (giải phóng một trang, xem §4)
- **Lý do gộp:** $h$ là một phần của "nhóm theo khóa". Sinh viên nên thấy cả luồng trong một hình, và câu hỏi của mạch ở `s02-06` cần đúng phân biệt tác vụ / reducer này.
- **Hình mới `y-tuong-mapreduce-slide.svg`** (toàn chiều ngang):
  - *Dải trên, mảnh:* "một máy" kèm ba ô "tách từ", "sắp xếp", "đếm". Mỗi ô có mũi tên dọc xuống cột tương ứng ở dải dưới.
  - *Dải dưới:* ba cột "Map", "nhóm theo khóa", "Reduce". Trên cột Map và Reduce có nhãn "người viết", trên cột giữa có nhãn "hệ thống".
  - Cột Map gồm hai máy phát cặp. Đường đi của **chó** được tô viền đậm: (chó,1) từ máy 1 và từ máy 2 đi qua ô "$h$" tới "tác vụ 1". Đây là hai văn bản mà sinh viên đã gặp ở `s01-08`.
  - Các khóa khác vẽ xám, nhãn $\kappa_2,\kappa_3$, cùng vào "tác vụ 0". Trong tác vụ 0 có hai hộp "reducer".
  - Nhãn chốt (không quá 5 âm tiết): "cùng khóa, cùng đích".
- **Mặt trang (khoảng 30):**
  - "Map phát cặp khóa–giá trị (key-value pair); hàm phân phối (partitioning function) $h$ gửi mọi cặp khóa $\kappa$ tới tác vụ Reduce $h(\kappa)$, thường $h(\kappa)=$ băm của $\kappa$ lấy dư cho $r$."
  - "Reducer: một lần gọi Reduce trên $(\kappa,L_\kappa)$."
- Hình không cho biết số lần gọi REDUCE với cả ba từ, nên câu hỏi ở `s02-06` vẫn còn giá trị.
- Sửa mục "Việc của sinh viên" cho khớp với hình mới.

### `s02-04`: nói rõ phần người viết và phần hệ thống
- Dòng dưới listing: "Một lần chạy là một công việc (job); người lập trình viết MAP, REDUCE, hệ thống làm phần còn lại." Số đếm ước khoảng 37, dưới 40.

### `s02-05`: gọi lại hàm con và nói rõ Map không cộng trước
- Thêm dòng "**Diễn giải:** đếm từ gọi CÔNG-VIỆC-MAPREDUCE với $X=((1,d_1),\ldots,(n,d_n))$, MAP-ĐẾM-TỪ, REDUCE-CỘNG; Map không cộng trước, mọi phép cộng ở Reduce." Dòng này sửa lệch "gọi lại" ở bước 6 và lấp chỗ trống giữa (a) và (b) trong phần kể lại.
- Giữ dòng "Trường hợp biên". Số đếm ước khoảng 37.

### `s02-06`: chạy tay (đã tốt, chỉnh ba điểm)
1. **Không lộ đáp án:** ở lớp 4, bỏ phần "tô ba lần gọi REDUCE". Đưa chi tiết này sang fragment 5, viền ba reducer cùng lúc với lời giải. Ghi chú diễn giả dặn hỏi lớp ngay sau fragment 2. Lúc đó sinh viên thấy 5 cặp và $r=2$, nên phương án (A) và (C) đều còn hấp dẫn.
2. **Nối hình với listing:** nhãn mỗi lớp kèm số dòng, ví dụ "chạy Map · d.2–3", "nhóm · d.4". Nhãn không quá 5 âm tiết.
3. **Nối với chi phí:** lớp 2 thêm nhãn "5 cặp". Số này được dùng lại ở `s02-09` ($H=5$).

### `s02-07`: mỗi điểm cài đặt nói rõ hậu quả nếu làm sai
- "Map trả danh sách, không trả tập: tập gộp hai (mèo,1) thành một."
- "$h$ là tham số để vết chạy dùng $h$ của ví dụ; mặc định CRC-32 của khóa, cùng kết quả mọi lần chạy."
- "Hadoop Streaming sắp các dòng theo khóa; `reducer.py` cộng từng đoạn dòng cùng từ."
- Điểm "từ điển mỗi tác vụ" chuyển sang ghi chú diễn giả. Số đếm ước khoảng 40.

### `s02-08`: sửa hàng 3, gọi tên bất biến, thêm hệ quả và phản ví dụ
- **Bảng đề xuất** (bỏ dòng "Kết luận", vì cột thứ ba đã nói đủ):

| Bước | Giả thiết | Sau bước, luôn đúng | Bỏ giả thiết |
|---|---|---|---|
| *chạy Map* | mỗi văn bản một phần | mỗi lần xuất hiện một cặp | đọc hai bản sao: mèo 4 |
| *phân phối và nhóm* | $h$ là hàm | mọi cặp chó về một tác vụ | chó tách đôi |
| *chạy Reduce* | mỗi khóa một nhóm; Reduce không phụ thuộc thứ tự $L$ | một lần mỗi khóa, cộng đủ | lấy phần tử đầu: mèo 1 |

- Dòng dưới bảng: "**Hệ quả.** $L_w$ gồm $c(w)$ số 1, nên REDUCE-CỘNG phát $(w,c(w))$."
- Ba phản ví dụ lấy từ ghi chú §2.4, cùng trên hai văn bản. Chúng cho thấy mỗi giả thiết đều cần thiết.
- Ô bảng chỉ tính từ có chữ cái, nên tổng ước khoảng 50. Nếu vượt trần, rút cột 4 còn "mèo 4", "chó tách đôi", "mèo 1".

### `s02-09`: nhắc $I$ và $H$ (NT9) và móc sang mạch 3
- Thay dòng lý do bằng: "$\tA I$: từ mà tác vụ Map đọc, mỗi văn bản một lần; $\tB H$: cặp mà tác vụ Reduce nhận, mỗi từ một cặp."
- Dòng thay số: "Hai văn bản: $\tA I=3+2=5$, $\tB H=5$, $C=10$; máy 1 gửi (mèo,1) hai lần."
- Số đếm ước khoảng 40. Nếu vượt trần, chuyển vế sau dấu chấm phẩy sang ghi chú diễn giả.

### `s02-10`: tách thành hai trang (dùng trang giải phóng ở §4)

**`s02-10a`: Thời gian pha** (trang có hình, khoảng 26)
- **Hình `thoi-gian-pha-slide.svg`:**
  - *Trái:* bốn thanh ngang cho máy 1 đến 4, dài 1, 1, 1, 5. Có đường đứt dọc tại 5 với nhãn "pha xong".
  - *Phải:* biểu đồ Gantt cho dãy 2, 4, 9, 1, 3, 5 trên ba máy, dùng lại dữ liệu của `s02-01`. Pha Map: mỗi máy làm một phép cộng (3, 7, 14), mất $1\tau$. Pha Reduce: một máy làm hai phép cộng (10, rồi 24), mất $2\tau$. Bên cạnh là một thanh cho một máy, dài $5\tau$.
  - Nhãn: "pha Map", "pha Reduce", "mỗi máy cộng", "một máy cộng".
- **Mặt trang:**
  - "**Định nghĩa.** Pha xong khi máy chậm nhất xong; $T_P$ cộng các pha; mức tăng tốc (speedup) $S_P=T_1/T_P$."
  - "Dãy sáu số trên ba máy: $T_3=3\tau$, $T_1=5\tau$." Kiểm lại bằng công thức: $(6/3+3-2)\tau=3\tau$.

**`s02-10b`: Cộng $n$ số trên $P$ máy; lệch tải** (khoảng 40)
- "**Mô hình:** $n$ số chia đều cho $P$ máy, mỗi phép cộng $\tau$."
- Công thức hiển thị như hiện tại. `.formula-legend` ghi "(1) mỗi máy cộng $n/P$ số; (2) một máy cộng $P$ tổng". Chú giải này trả lời câu hỏi vì sao có các số hạng "$-1$".
- Bảng $n=16$ thêm hai hàng **pha Map** (15, 7, 3, 1, 0) và **pha Reduce** (0, 1, 3, 7, 15) phía trên hàng $T_P/\tau$. Có hai hàng này thì dòng "Trực quan" tự hiện ra trên bảng. Cột $P=4$ vẫn tô viền.
- "**Trực quan.** Hai pha bằng nhau tại $P=\sqrt n=4$: nhanh nhất."
- "**Nhận xét.** Lệch tải (skew): pha Reduce chờ reducer của từ nhiều nhất, ít nhất $(c(w^\ast)-1)\tau$." Dòng này là trường hợp xấu nhất mà bước 8 đòi. Bảng tải đều phía trên là trường hợp tốt nhất. Cần chuyển "lệch tải (skew)" từ danh sách "chỉ ở ghi chú diễn giả" sang bảng thuật ngữ, mục 3 storyboard chung.
- Bộ nhớ (một reducer giữ $L_\kappa$, REDUCE-CỘNG chỉ cần một biến tổng) đặt ở ghi chú diễn giả. Nếu số đếm còn chỗ, thêm một vế vào dòng lệch tải.

### `s02-11`: bài tập
- Giữ nguyên nội dung. Ghi chú diễn giả dặn dừng khoảng 1 phút trước khi đọc lời giải, và nhắc gợi ý "lặp lại lý do của chi phí đếm từ".

---

## 4. Cân đối số trang (trần 72, NT-DSFA-16)

| Thay đổi | Số trang |
|---|---|
| Gộp `s02-02` và `s02-03` thành một trang ý tưởng | −1 |
| Tách `s02-10` thành `s02-10a` (thời gian pha) và `s02-10b` (công thức, lệch tải) | +1 |
| Các sửa khác đều làm tại chỗ | 0 |
| **Mạch 2 sau khi sửa** | **12 trang, phần giảng vẫn 72** |

Thời lượng 25 phút vẫn đủ. Trang ý tưởng gộp tốn khoảng 3 phút, ít hơn hai trang cũ khoảng 1 phút. Phút đó dùng cho `s02-10a`.

---

## 5. Thứ tự ưu tiên sửa

1. `s02-00`, `s02-01`: nêu vấn đề kế thừa, thêm bổ đề và điều kiện "đúng một lần".
2. `s02-05`, trang ý tưởng gộp: lý do Map phát 1, chỗ gọi lại hàm con, phần người viết / hệ thống.
3. `s02-08`: sửa hàng 3, thêm hệ quả $(w,c(w))$ và phản ví dụ.
4. `s02-10a` và `s02-10b`: mô hình hai pha kể lại được, có trường hợp xấu nhất.
5. `s02-09`, `s02-06`, `s02-07`: nhắc $I$ và $H$, không lộ đáp án, nói rõ hậu quả cài đặt sai.

---

## 6. Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |
