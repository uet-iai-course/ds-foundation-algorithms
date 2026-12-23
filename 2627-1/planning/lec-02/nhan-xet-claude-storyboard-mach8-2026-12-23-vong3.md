# Nhận xét của Claude CLI (thay Codex): storyboard mạch 8 "— Tổng kết", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `e399cc5` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach8-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 6,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 8 "— Tổng kết", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét bản sửa vòng 3: storyboard mạch 8 "Tổng kết", Bài 02 (`lec02-s08-00` … `lec02-s08-07`)

**Tóm tắt.** Bản này sửa được ba lỗ hổng lớn của lần trước:

- **Khóa đã lên trang.** Khóa nằm trong ngoặc ở ô Thuật toán của `s08-02` và trên hình ở `s08-03`.
- **Số của các ví dụ xuyên suốt đã có** ở `s08-01`, `s08-02` và trên hình.
- **Mạch đã có một hình:** ba ô khóa ở `s08-03`.

Bảng ở `s08-04` có cột $H\cdot q$, nên sinh viên thấy được ý "phải so ở cùng $q$". Đây là thay đổi đáng giá nhất của vòng này.

Còn năm việc chính phải sửa:

1. **Ô 3 của hình `s08-03` không khớp số của nó.** Khối vẽ trên hình có $q=16$, nhưng dòng số lại nói về $q=8$. Số 96 thuộc hàng 4 (fragment 4) lại hiện từ fragment 3.
2. **Ô 1 của hình không cho thấy Combine làm gì.** Hình vẽ hai cặp chó gom qua mạng, mà đó là việc Combine không làm được. Nhãn «kho web: 400 TB» nêu lại ứng dụng, và 400 TB là lượng đọc $I$, không phải lượng gửi $H$.
3. **Câu hỏi "gửi ít nhất bao nhiêu" không khớp bài toán $Av$.** Cải tiến của $Av$ giảm lượng đọc $I$, và hàng 2 chỉ cho cận trên $H\le n$.
4. **$\rho$ không được nhắc nghĩa** ở `s08-01` và `s08-02`, trái NT9. Số 288 ở `s08-04` cũng mất nguồn gốc, vì dòng $2N^2=288$ đã bị bỏ.
5. **Bảng mạch ở `storyboard-chung` §1 chưa sửa theo quyết định NT33 mới.**

Tôi đã tính lại mọi số của mạch, và tất cả đều đúng:

- $16+4\cdot4/2=24$; ở cấp 2, $2N^3=16$; với $N=4$, $q=16$ thì $4N^4/q=64$.
- Ở cấp 12: $3456\cdot24=864\cdot96=82944=4\cdot12^4$; $1296\cdot32=41472$; $\rho\ge288/32=9$; $H\ge2592$.
- Với $N=4$, $q=8$: một công việc 128, hai công việc 96.
- Điều kiện $3\sqrt2N^3/\sqrt q<4N^4/q\iff q<8N^2/9$ đúng.

---

## Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" của `s08-00` … `s08-07` và mô tả hình `khoa-ba-bai-toan-slide.svg`.)*

### 1. Ý đồ của phần này

"Bài này có ba bài toán: đếm từ, nhân ma trận với véc-tơ, nhân hai ma trận. Dữ liệu nằm trên nhiều máy. Với mỗi bài, phải chọn một khóa để mọi số hạng của một tổng về cùng một chỗ, và chọn sao cho lượng đọc, lượng gửi qua mạng ít nhất. Phần tổng kết nhắc lại giả thiết giữ tính đúng (`s08-01`), rồi chi phí của bảy thuật toán (`s08-02`), rồi trả lời câu hỏi trung tâm bằng hình ba ô khóa (`s08-03`). Sau đó là một bài tập so ba thuật toán nhân ma trận ở cấp 12 (`s08-04`)."

So với lần trước, ý 1 đã kể lại được. Còn hai chỗ vướng:

- **Câu hỏi nói "gửi ít nhất", nhưng ô 2 của hình chỉ đưa ra lượng đọc «$I$: 32 còn 24».** Hàng $Av$ của bảng ghi $H\le n$, một cận trên, nên không trả lời "ít nhất". Sinh viên không biết cải tiến của bài $Av$ bớt được gì (`s08-03`).
- **Vì sao phải giảm lượng gửi.** Chỉ có nhãn «kho web: 400 TB». Nhãn này đo lượng đọc, không đo lượng gửi qua mạng (`s08-03`).

### 2. Từng thuật toán

| Thuật toán | Ý tưởng trong một câu | Làm gì, từng bước | Vì sao giải được | Khác thuật toán trước |
|---|---|---|---|---|
| Đếm từ (khóa: từ) | Mọi lần xuất hiện của cùng một từ được gom về một chỗ rồi cộng. | Hình ô 1 kể được: mỗi máy phát (chó, 1), hai cặp hội về «chó: 2». | `s08-01` hàng "tính đúng": REDUCE chạy một lần cho mỗi khóa. "Phần rời nhau của $X$": **không rút ra được** $X$ là gì. "$h$ là hàm": **không rút ra được** vì sao điều này cần (`s08-01`). | Thuật toán đầu tiên. |
| Có Combine | **Không rút ra được từ trang chiếu (`s08-03`, `s08-02`).** Hình chỉ cho thấy «5 còn 4 cặp», không cho thấy cặp nào bị gộp, cũng không cho thấy gộp ở đâu. | Không rút ra được. Mũi tên (chó, 1) trên hình là việc gom *qua mạng*, đúng phần Combine không làm thay được. | `s08-01`: "Combine gọi mấy lần cũng đúng" khi $\oplus$ kết hợp, giao hoán. Đọc được. | `s08-02`: tốt nhất 4, xấu nhất 5. Ô Bảo đảm không nêu giới hạn mà Combine sửa (`s08-02`). |
| Trung bình (khóa $\kappa_0$) | Gửi cặp (tổng, số lượng) thay cho trung bình. Đoán được từ $(6,2)\oplus(9,1)=(15,3)\to5$. | Đoán được: cộng từng thành phần, chia ở cuối. | **Không rút ra được** vì sao không gửi trung bình cục bộ (`s08-01`, `s08-02`). $\phi$, $L$ không được giải nghĩa (`s08-01`). | Không rút ra được. |
| Theo hàng (khóa: hàng $i$) | Mọi tích của hàng $i$ về khóa $i$. | Hình ô 2 kể được: bốn số 1, 2, 0, 8 về «$y_4$ = 11». Không có nhãn nói đó là các tích $a_{4j}v_j$, không phải phần tử của $A$. | Đọc được. | — |
| Theo dải | Cắt $v$ thành $\beta$ dải để vừa bộ nhớ. Đọc được từ "$\beta$ dải", "$v$ vượt bộ nhớ", bộ nhớ $N/\beta$. | **Không rút ra được** cách mỗi tác vụ chỉ cần một dải $v$. Hình ô 2 không vẽ dải (`s08-03`). | Bộ nhớ giảm $\beta$ lần. | $I$ từ 32 còn 24. |
| Một công việc (khóa: ô $(i,k)$) | Mỗi ô của $AB$ là một reducer. | **Không rút ra được** vì sao mỗi phần tử phải gửi tới $N$ ô. Mặt trang không có $\rho=N$ và không có hình (`s08-02`). | $q=2N$ đọc được. | — |
| Nhóm hàng–cột (khối $(\hat\imath,\hat k)$) | Gom ô thành khối. Mỗi khối nhận một nhóm hàng của $A$, một nhóm cột của $B$. | Hình ô 3 kể được: khối (1, 2) nhận hàng 1–2 của $A$, cột 3–4 của $B$. | Mỗi phần tử gửi tới ít reducer hơn. **Không rút ra được** "ít hơn" là đại lượng nào, vì $\rho$ không được giải nghĩa (`s08-01`, `s08-02`). | Chọn được $q$ lớn hơn để $H$ nhỏ hơn. |
| Hai công việc (khối $(\hat\imath,\hat\jmath,\hat k)$) | **Không rút ra được từ trang chiếu (`s08-02`, `s08-03`).** Hình không có khối ba chỉ số. | Không rút ra được công việc 1 và công việc 2 làm gì. Từ 864 + 432 ở `s08-04` chỉ đoán được "hai lần gửi". | "Ít hơn cận một công việc khi $q<8N^2/9$". Đọc được. | Đọc được: cùng $q$, gửi một nửa (`s08-04`). |

### 3. Từng công thức chính

| Công thức (trang) | Kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $I=H=\sum_i\ell_i$ (5) (`s08-02`) | "Đọc bao nhiêu từ thì gửi bấy nhiêu cặp, ở ví dụ là 5." | $\ell_i$ là số từ của văn bản $i$ (`s08-02`). |
| $\sum_p\lvert\mathcal K(Z_p)\rvert$ (4) (`s08-02`, `s08-03`) | "Tốt nhất 4." | $\mathcal K(Z_p)$ là tập khóa khác nhau ở tác vụ $p$ (`s08-02`). |
| $T_P=(n/P+P-2)\tau$, nhỏ nhất ở $P=\sqrt n$ (`s08-01`) | "Cộng $n$ số trên $P$ máy, nhanh nhất khi $P=\sqrt n$." | $\tau$; $n/P$ là pha Map, $P$ là pha Reduce (`s08-01`). |
| $(6,2)\oplus(9,1)=(15,3)$; Reduce là $\phi(\bigoplus L)$ (`s08-01`) | "Cộng từng thành phần." | $\phi$ là phép chia cuối $15/3=5$ (`s08-01`). |
| $I=n+mN$ (32), $n+mN/\beta$ (24) (`s08-02`, `s08-03`) | "Phần thứ hai giảm $\beta$ lần." | $n$ ở đây là số bản ghi. Cùng bảng, $d_1,\dots,d_n$ và $a_1,\dots,a_n$ dùng $n$ theo hai nghĩa khác. Không biết $m$ là số tác vụ, không biết $mN$ là $m$ bản sao của $v$ (`s08-02`). |
| $\rho\ge2N^2/q$ (`s08-01`) | "Có một cận dưới cho một công việc." | $\rho$ là số bản sao mỗi phần tử; $2N^2$ là số phần tử đầu vào. Câu "reducer giữ hàng $i$, cột $k$" bỏ mất chữ "trọn", mà chữ này là cốt lõi của lập luận (`s08-01`). |
| $H=4N^4/q$, $q=2N^2/g$; $3\sqrt2N^3/\sqrt q$, $q=2N^2/g^2$ (`s08-02`) | Thay số được, vì $g$ nay là "số nhóm". | Số 3 trong $3gN^2$ gồm hai phần ($2gN^2$ của công việc 1, $gN^2$ của công việc 2). Chỉ đoán được qua 864 + 432 (`s08-02`). |
| Cột $H\cdot q$ ở cấp 12 (`s08-04`) | "Mọi thuật toán một công việc có cùng tích $H\cdot q=4N^4$; hai công việc chỉ được một nửa." Rất rõ. | 288 trong $\rho\ge288/32$ (là $2N^2$) không có nguồn trên trang (`s08-04`). |

**Tổng hợp.**

- **Ý 1:** gần đủ.
- **Ý 2:** khoảng năm trên tám thuật toán kể được ý tưởng. Combine, trung bình và hai công việc vẫn không kể được cách chạy.
- **Ý 3:** khoảng 60%. Phần thiếu là nghĩa của $\rho$, $\ell_i$, $\mathcal K(Z_p)$, $n$, $m$ và số 288.

Phần lớn những chỗ này sửa được bằng số trong ô bảng, và số trong ô bảng không tốn chữ (đề xuất bên dưới).

---

## Đề xuất lần trước đã làm đến đâu

| Đề xuất lần trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Lead chỉ giữ chữ "khóa" khi có trang trả lời | `s08-00` | **Làm** (gián tiếp) | Khóa đã có ở `s08-02`, `s08-03`. Còn một lệch nhỏ (xem góp ý). |
| Tách hai mệnh đề ở hàng Combine; ô công thức là $(15,3)$ | `s08-01` | **Làm tốt** | Cận $H$ đã chuyển sang `s08-02`. |
| "Gọi mấy lần cũng đúng" sang cột Kết quả | `s08-01` | **Làm** | — |
| "Mỗi bản ghi một phần" | `s08-01` | Làm một phần | Đổi thành "phần rời nhau của $X$", nhưng $X$ chưa được giải nghĩa. |
| "Cộng $n$ số" thay "thời gian pha" | `s08-01` | **Làm** | — |
| "Reducer giữ trọn hàng, cột" | `s08-01` | Làm một phần | Mất chữ "trọn". |
| Ghi khóa ở `s08-02` | `s08-02` | **Làm tốt, theo cách khác** | Khóa ghi trong ngoặc ở ô Thuật toán, giữ được bốn cột P4. Đây là cách gọn. |
| Hàng "đếm từ, có Combine" có tốt nhất / xấu nhất | `s08-02` | **Làm** | Ô Bảo đảm của hàng này chưa nêu giới hạn mà nó sửa, trái chính quy ước của trang. |
| $q$ theo $g$ | `s08-02` | **Làm tốt** | Mắt xích tới 96 và 32 ở `s08-04` đã có. |
| Theo hàng: $H=n$, có Combine $H\ge N$ | `s08-02` | **Làm** | Nhỏ: $H\ge N$ chỉ đúng khi mọi hàng có bản ghi (MĐ 02.30(b)). |
| "Chọn được $q\ge2N$" | `s08-02` | **Làm** | — |
| $\rho$ vào dòng chú | `s08-02` | Bác (vượt 60) | $\rho$ vẫn không được nhắc nghĩa trên mặt trang nào của mạch, trái NT9 (lần dùng trước ở mạch 7, cách quá năm trang). Có cách làm không tốn chữ (xem góp ý). |
| Số ví dụ trong bảng | `s08-02` | **Làm phần lớn** | Hàng theo hàng thiếu số $H$ (16 còn 8). Hàng hai công việc thiếu số 96. Hàng trung bình dùng "→" thay cho ngoặc. |
| Câu hỏi "khóa nào gom đủ mỗi tổng, gửi ít nhất bao nhiêu?" | `s08-03` | **Làm** | Vế "gửi" không khớp hàng $Av$ (xem góp ý). |
| Hàng 1 có Combine; hàng 3 "mọi một công việc" | `s08-03` | **Làm tốt** | — |
| Hàng 2 điều kiện "$v$ vượt bộ nhớ" | `s08-03` | Không làm | Cột "Điều kiện" vẫn trộn điều kiện ("có Combine", "$q<8N^2/9$") với tên thuật toán ("theo dải"). |
| Hình ba ô khóa | `s08-03` | **Làm**, có lỗi | Ô 3 lệch số; ô 1 không cho thấy Combine; nhãn kho web thừa (xem góp ý). |
| Theo ô $g=N$; cột $H\cdot q$; $q$ cạnh công thức; hàng cận; kết luận | `s08-04` | **Làm tốt** | Tác dụng phụ: bỏ dòng $2N^2=288$ làm số 288 mất nguồn gốc. |
| Câu 1 đủ $F_A$, $F_v$ | `s08-05` | **Làm** | — |
| Câu hỏi của mạch chuyển sang `s08-04` | `s08-04`, `s08-05` | Làm ở mạch, **chưa sửa bảng mạch** | `storyboard-chung` §1 hàng 8 vẫn ghi "ba câu tự kiểm tra (`s08-05`) / ghi chú diễn giả". |
| Liên kết tới lời giải câu hỏi ôn | `s08-06` | **Chưa làm** | Sinh viên xem lại deck không có đường tới lời giải. |
| 02.3 gắn "(trên lớp)" | `s08-06` | **Làm** | — |

---

## Kiểm trình tự NT-DSFA-14

Mạch 8 là mạch tổng kết theo NT15. Thứ tự trang đúng NT15: hai bảng → vấn đề trung tâm → bài tập tổng hợp → tự kiểm tra → về nhà → tham khảo. Mạch này không phải đi đủ mười bước, nhưng các bảng phải giữ dấu vết của từng bước cho mỗi bài toán.

| # | Bước | Chỗ lệch | Trang |
|---|---|---|---|
| 1 | Bài toán | Đạt: câu hỏi trung tâm có khóa. Câu hỏi chỉ hỏi "gửi", trong khi cải tiến của $Av$ giảm "đọc". Lead "một lượng gửi qua mạng" cũng thiếu lượng đọc. | `s08-00`, `s08-03` |
| 2 | Ví dụ | Phần lớn đạt. Thiếu số $H$ của theo hàng (16 còn 8) và số 96 của hai công việc ở `s08-02`. Số trong ngoặc chỉ cho kết quả (5, 32), không cho cấu trúc ($3+2$, $16+4\cdot4$), nên không nối được về nghĩa của $\ell_i$, $n$, $m$. | `s08-02` |
| 3 | Ứng dụng | **Lệch.** Nhãn «kho web: 400 TB» ở ô 1 nêu lại ứng dụng của mạch 1, trái quy tắc "ứng dụng nêu một lần ở mạch 1". Chỉ bài đếm từ có nhãn này, và nó đo $I$ chứ không đo $H$. | `s08-03` |
| 4 | Tính chất | Thứ tự hàng `s08-01` không theo thứ tự bài: "Combine" (mạch 3) đứng trước "cộng $n$ số" (mạch 2). Bài toán 2 không có hàng nào. Chấp nhận được, vì giả thiết bộ nhớ $N$ có ở `s08-02`. | `s08-01` |
| 5 | Ý tưởng | Khóa trong ngoặc đóng vai câu ý tưởng: đạt. Thiếu ý tưởng của Combine (gộp cặp trùng *trong một tác vụ*) và của hai công việc (thêm nhóm $j$, cộng tổng bộ phận). Hình không có hai thứ này. | `s08-02`, `s08-03` |
| 6 | Mã giả, chạy tay | Không áp dụng cho tổng kết. | — |
| 7 | Cài đặt, không mã | **Đạt.** | — |
| 8 | Đánh giá | Tốt nhất / xấu nhất của Combine đã có nhãn. $\rho$ không có nghĩa trên trang (NT9). Thiếu "trọn" ở giả thiết cận dưới. $\tau$ ở $T_P$ chưa giải nghĩa. | `s08-01`, `s08-02` |
| 9 | Cải tiến | Ô Bảo đảm nêu giới hạn được sửa ở bốn trên năm cải tiến. Hàng "có Combine" chỉ ghi $(w,c(w))$, giống hệt hàng gốc. Hàng "trung bình" ghi "Combine $(s,c)$", tức cơ chế chứ không phải giới hạn ("trung bình cục bộ sai"). | `s08-02` |
| 10 | Vấn đề trung tâm | Ô 3 của hình lệch số. Hàng 4 (hai công việc) không có phần hình. Cột "Điều kiện" trộn hai loại thông tin. | `s08-03` |
| 11 | Bài tập cuối mạch | Đạt hơn hẳn nhờ cột $H\cdot q$. Thiếu nguồn của 288. | `s08-04` |
| 12 | Câu hỏi của mạch (NT33) | Trang `s08-04` trả lời trên mặt trang (fragment 4–5). Bảng mạch chưa sửa theo. | `storyboard-chung` §1, `s08-04` |

---

## Góp ý theo trang

Mọi đề xuất **giữ nguyên 8 trang**. Phần giảng vẫn 72 trang, không trang nào phải gộp hay bỏ. Theo §2 của `storyboard-chung`, trong ô bảng chỉ tính từ có chữ cái, nên số và công thức trong ô không tốn chữ, và nhãn SVG ≤ 5 âm tiết không được tính. Các đề xuất dưới đây dựa vào điều đó. Số chữ thêm bớt là ước lượng; người dựng đo lại bằng `chk-sb-dem.py`.

### `s08-00`: trang tiêu đề

Đổi lead thành "Mỗi bài toán: khóa gom đủ số hạng, giả thiết giữ tính đúng, lượng đọc và gửi." (18 âm tiết). Lý do:

- `s08-01` liệt kê nhiều giả thiết cho mỗi kết quả, không phải "một giả thiết".
- Cải tiến của bài $Av$ giảm lượng đọc, không giảm lượng gửi.

### `s08-01`: Bảng tổng kết (giả thiết)

Trang đang ở trần 60, nên mọi chỗ thêm đều có chỗ bù.

1. **Đổi chỗ hàng 2 và hàng 3**, để "cộng $n$ số" (mạch 2) đứng trước "Combine" (mạch 3). Không tốn chữ.
2. **Giải nghĩa $\rho$:** Kết quả "cận dưới" đổi thành "số bản sao $\tC\rho$" (+1 chữ). Ô công thức thêm số của `s07-04`: "$\tC\rho\ge2N^2/\tD q$; $N=1000$, $\tD q=2\cdot10^4$: $\tC\rho\ge100$" (0 chữ).
3. **Giả thiết cận dưới:** "một công việc; reducer ô $(i,k)$ giữ trọn hàng $i$, cột $k$" (+1 chữ "trọn"). Chữ "trọn" là lý do một phần hàng không dùng được.
4. **Bù 2 chữ:** viết "$\mathrm{Reduce}=\phi(\bigoplus L)$" trọn trong KaTeX (−2: "Reduce", "là").
5. **Ô công thức của Combine:** "$(6,2)\oplus(9,1)=(15,3)$, $\phi=15/3=5$" (0 chữ). Sinh viên thấy $\phi$ là bước chia ở cuối.
6. **Ô $T_P$:** thêm "$n=16$, $P=4$: $(4+4-2)\tau=6\tau$" (0 chữ). Số này nối về bảng $n=16$ của `s02-10`. Thay số xong, sinh viên thấy được $n/P$ là pha Map và $P$ là pha Reduce.

### `s08-02`: Bảng tổng kết (tiếp)

1. **Số trong ngoặc ghi cấu trúc, không chỉ ghi kết quả.** Không tốn chữ, và sửa được phần lớn ý 3:
   - đếm từ: $(3+2=5)$, ứng với $\ell_1=3$, $\ell_2=2$;
   - có Combine, tốt nhất: $(2+2=4)$, mỗi máy hai từ khác nhau;
   - theo hàng: $\tA I$ $(16+4\cdot4=32)$; $\tB H$ $(16)$, có Combine $(8)$;
   - theo dải: $(16+4\cdot4/2=24)$;
   - hai công việc: "($N=4$, $\tD q=8$: 96)".
2. **Bỏ xung đột ký hiệu $n$.** Ô Đầu vào viết "$d_1,d_2,\dots$" và "$a_1,a_2,\dots$" (0 chữ). Khi đó trong bảng $n$ chỉ còn nghĩa "số bản ghi" ở $I=n+mN$, và số $16$ trong $(16+4\cdot4)$ chỉ ra nghĩa đó.
3. **Ô Bảo đảm của hai cải tiến đếm từ nêu giới hạn được sửa:**
   - có Combine: "bớt cặp trùng" thay cho $(w,c(w))$ (+3);
   - trung bình: "$\mu$ đúng dù Combine" thay cho "$\mu$; Combine $(s,c)$" (+2).

   Bù 5 chữ: ở hàng theo hàng, viết "Combine: $\tB H\ge N$" (−1). Nếu vẫn vượt, ưu tiên giữ ô "có Combine" và để ô "trung bình" như cũ.
4. **Chiều cao bảng.** Có 9 hàng (kể tiêu đề), và nhiều ô Chi phí dài hai dòng ở 1280 × 720. Đặt vạch phân cách mảnh giữa ba nhóm bài toán (lớp `ex-table` sẵn có, nếu có kiểu viền) và giới hạn mỗi ô Chi phí hai dòng. Dựng thử sớm.

### `s08-03`: Vấn đề trung tâm

1. **Câu hỏi:** "khóa nào gom đủ mỗi tổng; đọc, gửi ít nhất bao nhiêu?" (+1 chữ). Bù: để trống ô "tích $AB$" ở hàng 4 (−1), vì nó lặp hàng 3.
2. **Ô 1 phải cho thấy Combine.** Máy 1 «mèo chó mèo» phát hai cặp (mèo, 1). Hai cặp này gộp ngay trong khung máy 1 thành (mèo, 2), viền đậm, nhãn «gộp tại máy». Hai mũi tên (chó, 1) vẫn hội về «chó: 2», nhãn «gom qua mạng». Dòng số «5 còn 4 cặp» đặt ngay dưới cặp (mèo, 2). Sinh viên khi đó kể được: "Combine bớt cặp trùng trong một máy; cặp trùng giữa hai máy vẫn phải gửi". Đây đúng là ý của cận $\sum_p\lvert\mathcal K(Z_p)\rvert$.
3. **Bỏ nhãn «kho web: 400 TB».** Nhãn này nêu lại ứng dụng của mạch 1, đo $I$ chứ không đo $H$, và chỉ xuất hiện ở một trong ba ô. Lý do "vì sao cần giảm" để ở ghi chú diễn giả.
4. **Ô 2 vẽ dải.** Thêm vạch đứt dọc giữa cột 2 và cột 3 của lưới $4\times4$, nhãn «2 dải». Trên đầu hai nửa ghi «$v_1,v_2$» và «$v_3,v_4$». Bốn số 1, 2, 0, 8 đi về «$y_4$ = 11» kèm nhãn «tích hàng 4». Dòng số «$I$: 32 còn 24» khi đó có hình giải thích: mỗi tác vụ chỉ đọc nửa $v$.
5. **Ô 3 tách hai lớp, khớp hàng 3 và hàng 4.**
   - **Fragment 3:** lưới $4\times4$ chia bốn khối $2\times2$, khối (1, 2) viền đậm. Bên trái có dải «hàng 1–2 của $A$», bên trên có dải «cột 3–4 của $B$». Nhãn «khóa: khối ô», thống nhất với "khối $(\hat\imath,\hat k)$" của `s08-02`. Dòng số «$q$ = 16: 64 = cận», số của `s07-03`, đúng $4N^4/q$.
   - **Fragment 4 (thêm lớp, không ẩn):** khối (1, 2) chia đôi theo $j$, hai nửa nét đứt, nhãn «thêm nhóm $j$». Dòng số thứ hai «$q$ = 8: 96 < 128», nhãn phụ «hai việc» cạnh 96 và «cận» cạnh 128.

   Mỗi con số khi đó thuộc đúng hàng của nó, và khóa của hai công việc có mặt trên hình.
6. **Cột "Điều kiện"** đổi tiêu đề thành "Nhờ", giữ nội dung ("có Combine", "theo dải", "mọi một công việc", "$q<8N^2/9$"). Khi đó cột không còn bị đọc như một loạt điều kiện cùng loại. Không tốn chữ.
7. **Fragment:** 1–3: ô $k$ cùng hàng $k$; 4: hàng 4 cùng lớp thứ hai của ô 3.

### `s08-04`: Bài tập cấp 12

1. **Trả lại nguồn của 288 trong ô (0 chữ):** "$\tC\rho\ge2N^2/\tD q=288/32=9$" và "$\tB H\ge\tC\rho\cdot2N^2=2592$".
2. **Kết luận:** "theo ô, nhóm đạt dấu bằng" đổi thành "theo ô, nhóm đạt cận" (−1). Như vậy câu không còn phụ thuộc vào việc sinh viên nhớ "dấu bằng" là của bất đẳng thức nào.
3. **Kiểm lại trần.** Trang ghi trần 40. Trang đã bỏ dòng "Lời giải:", và tiêu đề "Bài tập …" có thể khớp trần 60 theo §2. Nếu trần là 60, có thể khôi phục dòng "$2N^2=288$, $4N^4=82944$" dưới bảng.

### `s08-05`: Câu hỏi tự kiểm tra

- Đạt.
- Tùy chọn: câu 4 của ghi chú ($N=100$, $q=200$: thuật toán nào gửi ít nhất) là câu tự kiểm tốt cho trường hợp biên $q=2N$, nơi một công việc chỉ còn thuật toán theo ô. Nếu thêm câu này, phải rút câu 2 để giữ trần 40.

### `s08-06`: Bài tập về nhà

- Đổi dòng liên kết thành "Ghi chú bài giảng (lời giải câu hỏi ôn) · Bài tập" (+4 chữ, trang ≈ 35/60). Lời giải của `s08-05` chỉ nằm ở ghi chú diễn giả, nên sinh viên xem lại deck cần đường này.

### `s08-07`: Tài liệu tham khảo

Đạt.

### `storyboard-chung`

- §1 hàng 8, cột "Câu hỏi của mạch / trang trả lời": sửa thành "ba thuật toán ở cấp 12 (`s08-04`) / fragment 4–5".
- §5, dòng `khoa-ba-bai-toan-slide.svg`: sửa theo đề xuất hình ở `s08-03` (bỏ kho web, thêm «gộp tại máy», «2 dải», hai lớp ô 3).

---

## Ngân sách trang

| Thay đổi | Trang | Thêm / bỏ trang | Chữ (ước) |
|---|---|---|---|
| Lead | `s08-00` | 0 | 18 âm tiết |
| Đổi chỗ hàng; $\rho$; "trọn"; số trong ô | `s08-01` | 0 | +2 −2 |
| Số có cấu trúc; $d_1,d_2,\dots$; ô Bảo đảm | `s08-02` | 0 | +5 −1 (đo lại) |
| Câu hỏi; hình sửa ba ô; cột "Nhờ" | `s08-03` | 0 | +1 −1 |
| 288 trong ô; kết luận | `s08-04` | 0 | −1 |
| Dòng liên kết lời giải | `s08-06` | 0 | +4 (trần 60) |
| **Tổng mạch 8** | | **8 trang; phần giảng giữ 72** | |

---

## Chấm điểm

So với lần trước, điểm tăng nhờ bốn thay đổi:

- khóa đã lên trang ở `s08-02` và trên hình `s08-03`;
- số ví dụ có mặt ở hai bảng;
- cột $H\cdot q$ ở `s08-04` làm rõ "so ở cùng $q$";
- hàng "có Combine" có tốt nhất / xấu nhất.

Ba tiêu chí có điều kiện vẫn dưới 9, vì mục Kể lại như sinh viên chưa làm được đầy đủ chỉ từ mặt trang và hình:

- Combine, trung bình và hai công việc chưa kể được cách chạy.
- $\rho$, $\ell_i$, $\mathcal K(Z_p)$, $n$, $m$, 288 chưa có nghĩa trên trang.
- Câu hỏi trung tâm lệch với hàng $Av$.

Trực quan hóa tăng rõ nhờ hình ba ô, nhưng ô 3 lệch số và ô 1 chưa cho thấy Combine.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,0 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,0 |
| Từ lý thuyết đến thuật toán | 7,5 |
