# Nhận xét của Claude CLI (thay Codex): mạch 8 "Tổng kết", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d3e7583` cộng thay đổi chưa commit; 8 trang (lec02-s08-00, lec02-s08-01, lec02-s08-02, lec02-s08-03, lec02-s08-04, lec02-s08-05, lec02-s08-06, lec02-s08-07).
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 5,0; Mạch dẫn dắt 6,0; Trực quan hóa 6,0; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 5,5; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 8) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/8

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 8 trang của phần này, đúng thứ tự trình chiếu (lec02-s08-00, lec02-s08-01, lec02-s08-02, lec02-s08-03, lec02-s08-04, lec02-s08-05, lec02-s08-06, lec02-s08-07), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s08-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý — Mạch 8 «Tổng kết» (lec02-s08-00 … lec02-s08-07)

## Kể lại như sinh viên

*Chỉ dựa vào ảnh và chữ trên 8 trang của mạch này. Ký hiệu đã học ở các mạch trước được coi là sinh viên đã biết, nhưng chỗ nào mặt trang mạch 8 không đủ để kể lại thì ghi rõ.*

### 1. Ý đồ của phần này

Phần này nhìn lại cả bài. Cả ba bài toán (đếm từ, nhân ma trận với véc-tơ $Av$, nhân hai ma trận $AB$) đều là tính các tổng mà số hạng nằm rải trên nhiều máy. Với mỗi bài, cần chọn một khóa để gom đủ số hạng về một chỗ, giữ một số giả thiết để kết quả đúng, rồi đếm xem phải đọc bao nhiêu ($I$) và gửi qua mạng bao nhiêu ($H$) (lec02-s08-00, lec02-s08-03). Thứ tự của phần: bảng các kết quả và giả thiết → bảng chi phí của từng thuật toán → bức tranh ba bài toán → bài tập so sánh ba cách nhân hai ma trận ở cấp 12 → câu hỏi tự kiểm tra, bài tập về nhà, tài liệu.

- **Vì sao phải giải quyết** (dữ liệu lớn hơn một máy, đi qua mạng tốn kém, vì thế mới cần đếm $H$): **không rút ra được từ trang chiếu** (lec02-s08-00, lec02-s08-03). Mạch này không nhắc lại số liệu 400 TB, 1 000 máy, 132 ngày so với 3,2 giờ của lec02-s01-05.
- **Vì sao bảng tổng kết lại có dòng «cộng $n$ số» và dòng «trung bình»** (hai bài không nằm trong ba bài toán của câu hỏi trung tâm): **không rút ra được từ trang chiếu** (lec02-s08-01, lec02-s08-02).

### 2. Từng phương pháp

| Phương pháp | Ý tưởng (một câu) | Kể từng bước bằng lời | Vì sao giải được | Khác cách trước ở đâu |
|---|---|---|---|---|
| Công việc MapReduce chung | Gom mọi cặp cùng khóa về một lần gọi Reduce. | Map phát cặp, hệ thống gom cặp cùng khóa, Reduce chạy một lần cho mỗi khóa. Ba giả thiết: đầu vào chia rời nhau, $h$ là hàm, Reduce không phụ thuộc thứ tự (lec02-s08-01). Việc **$h$ làm gì** (gửi khóa tới tác vụ nào) không có trên trang. | Kể được một phần: ba giả thiết có nêu, nhưng **vì sao ba giả thiết đó là đủ thì không rút ra được từ trang chiếu** (lec02-s08-01 không có bất biến nào). | — |
| Cộng $n$ số trên $P$ máy | **Không rút ra được từ trang chiếu** (lec02-s08-01). | Trang chỉ có công thức $T_P$. Không thấy được rằng mỗi máy cộng phần của mình rồi một máy cộng $P$ tổng, cũng không thấy rằng điều này cần Map cộng tại máy. | Không kể được. | Không kể được. |
| Đếm từ | Khóa là từ: mọi lần gặp «chó» về cùng một hộp. | Hình 1 ở lec02-s08-03: máy 1 đọc «mèo chó mèo», máy 2 đọc «chó chim». Hai cặp (chó, 1) đi qua mạng về hộp «chó: 2». | Kể được: không máy nào có đủ, nên phải gom. | — |
| Combine | Gộp các cặp cùng khóa ngay tại máy trước khi gửi. | Máy 1 gộp hai (mèo, 1) thành (mèo, 2), nên «5 còn 4 cặp» (lec02-s08-03). | Kể được *vì sao giảm $H$*. **Vì sao vẫn đúng thì không rút ra được từ trang chiếu**: chỉ có nhãn «⊕ kết hợp, giao hoán» (lec02-s08-01). | Gửi ít cặp hơn, đầu ra như cũ. |
| Trung bình | Gửi cặp (tổng, số lượng) thay cho trung bình cục bộ. | Đoán được từ $(6,2)\oplus(9,1)=(15,3)$ rồi $15/3=5$ (lec02-s08-01): cộng từng thành phần, chia ở bước cuối. **(6,2) lấy từ đâu ([2, 4]) và vì sao gửi trung bình cục bộ thì sai (ra 6 thay vì 5): không rút ra được từ trang chiếu** (lec02-s08-01, lec02-s08-02). | Không kể được phần vì sao. | Không kể được. |
| Nhân $Av$ theo hàng | Khóa là chỉ số hàng $i$, reducer của hàng $i$ cộng các tích. | Hình 2 ở lec02-s08-03: hàng 4 cho các tích 1, 2, 0, 8, cộng lại thành $y_4 = 11$. | Kể được. **Vì sao $I=n+mN$ (mỗi tác vụ Map phải đọc cả $v$): không rút ra được từ trang chiếu** (lec02-s08-02). Trên trang không có hình tác vụ nào đọc phần nào của $v$. | — |
| Nhân $Av$ theo dải | Cắt cột của $A$ và cắt $v$ thành dải, mỗi tác vụ chỉ đọc đoạn $v$ của dải mình. | Đoán được từ vạch đứt giữa $v_1,v_2$ và $v_3,v_4$ cùng nhãn «I: 32 còn 24» (lec02-s08-03). Trên hình không có tác vụ nào đang đọc nửa $v$, nên con số 24 phải tự suy từ công thức. | Kể được một phần: bộ nhớ $N/\beta$. | Đọc ít hơn, bộ nhớ nhỏ hơn. Lý do (cột $j$ chỉ cần $v_j$) không có trên trang. |
| Nhân $AB$ theo ô (một công việc) | Khóa là ô $(i,k)$, reducer giữ trọn hàng $i$ của $A$ và cột $k$ của $B$. | **Không rút ra được từ trang chiếu** rằng mỗi $a_{ij}$ được gửi tới $N$ ô, nên $H=2N^3$ (lec02-s08-02). Chỉ có gợi ý «reducer giữ trọn hàng $i$, cột $k$» (lec02-s08-01). | Kể được một phần. | — |
| Nhóm hàng–cột | Một reducer tính cả một khối của $AB$. | Hình 3 ở lec02-s08-03: khối (1, 2) nhận hàng 1–2 của $A$ và cột 3–4 của $B$; nhãn «q = 16: 64 = cận». | **Vì sao $H$ giảm (mỗi phần tử chỉ gửi $g$ bản thay vì $N$ bản): không rút ra được từ trang chiếu** (lec02-s08-02, lec02-s08-03). | Reducer lớn hơn, ít bản sao hơn. Phải tự suy. |
| Hai công việc (khối vuông) | **Không rút ra được từ trang chiếu** (lec02-s08-03). | Nhãn «thêm nhóm j» và hai khung nét đứt lệch nhau không cho biết công việc 1 tính tổng bộ phận và công việc 2 cộng chúng lại. | Kể được nhiều nhất là «96 < 128». **Vì sao có thể thấp hơn cận: không rút ra được.** Phải tự nối với giả thiết «reducer giữ trọn hàng $i$, cột $k$» ở lec02-s08-01 mới hiểu được. | Không kể được. |
| Cận dưới một công việc | Không công việc nào làm tốt hơn $\rho\ge2N^2/q$. | Chỉ có kết luận. Không có câu trực giác kiểu «mỗi reducer phủ nhiều nhất $q^2/4N^2$ ô» (lec02-s08-01). | Kể được *kết luận*, **không kể được vì sao**. | — |

### 3. Từng công thức chính

- $T_P=(n/P+P-2)\tau$ (lec02-s08-01): $\tau$ là gì, $n/P-1$ là số phép cộng ở mỗi máy, $P-1$ là số phép cộng ở bước cuối. **Không rút ra được từ trang chiếu.** Trang chỉ có tổng gộp sẵn «−2», nên con số này trông như từ trên trời rơi xuống.
- $(s,c)\oplus(s',c')$ và $\phi=s/c$: suy được từ ví dụ (15, 3) → 5. Nhưng (6, 2) đến từ đâu thì **không rút ra được** (lec02-s08-01).
- $\rho\ge2N^2/q$: $q$ là cỡ reducer (chú giải ở lec02-s08-02). $2N^2$ là số bản ghi của $A$ và $B$, $\rho$ là số bản gửi đi của mỗi bản ghi: **không rút ra được từ trang chiếu** (lec02-s08-01 chỉ ghi «số bản sao»).
- $\sum_p|\mathcal K(Z_p)|$: $\mathcal K(Z_p)$ là gì thì **không rút ra được** (lec02-s08-02, lec02-s08-03). Có thể đoán từ «2 + 2».
- $I=n+mN$ và $I=n+mN/\beta$: trên các trang này không chú giải $n$, $m$, $N$, $\beta$. Sinh viên đoán được phần nào nhờ «16 + 4·4», nhưng ý nghĩa của số hạng $mN$ («$m$ bản sao $v$») thì **không rút ra được** (lec02-s08-02).
- $H=2N^3$, $H=4N^4/q$, $H=3\sqrt2N^3/\sqrt q$, ngưỡng $q<8N^2/9$: từng thừa số đến từ đâu, ví dụ $3=2$ bản sao $+1$ tổng bộ phận, thì **không rút ra được từ trang chiếu** (lec02-s08-02, lec02-s08-03).
- $I=2N^2+gN^2$ (lec02-s08-03): công thức **mới, chưa trang nào trong bài suy ra**. Số hạng $gN^2$ (công việc 2 đọc các tổng bộ phận) **không rút ra được**.
- $H\cdot q$ ở lec02-s08-04: vì sao nhân $H$ với $q$ và vì sao 82 944 là «đạt cận». Chỉ suy được nếu sinh viên tự ghép $Hq\ge4N^4$ ở dòng cuối của bảng.

**Tóm lại:** sinh viên kể lại được *kết quả* và *ba ví dụ hình* (đếm từ, hàng 4, khối (1, 2)). Họ chưa kể lại được *cơ chế* của theo ô, nhóm, hai công việc, Combine trung bình và cận dưới. Họ cũng không nói được thành phần nào của mỗi công thức chi phí đo cái gì.

---

## Điểm mạnh

- lec02-s08-03 trả lời đúng câu hỏi trung tâm của lec02-s01-05 bằng ba khung hình dùng **lại đúng các ví dụ đã học**: mèo/chó, hàng 4 → 11, khối (1, 2) ở $N=4$. Mỗi khung có một con số cuối ngắn: «5 còn 4», «32 còn 24», «64 = cận».
- Các số trong bảng đều đúng khi kiểm lại: $4\cdot256/16=64$; $3\sqrt2\cdot64/\sqrt8=96$; $4N^4/8=128$; ở $N=12$: $3456\cdot24=864\cdot96=82944$, $1296\cdot32=41472$, $\rho\ge9$, $H\ge2592$.
- lec02-s08-04 là bài tập tổng hợp đúng nghĩa: cùng một $N$, bốn dòng, và cột $H\cdot q$ cho thấy «đạt cận». Kết luận «cùng $q=32$, hai công việc gửi một nửa» là đúng: $1296/2592=0{,}5$.
- Mạch không lặp lại phần ứng dụng (đã nêu ở lec02-s01-11) và không có mã nguồn: đúng quy tắc. Dòng «Bài 03, PageRank» ở lec02-s08-07 là cầu nối sang bài sau, không phải ứng dụng nêu lại.

---

## Đối chiếu trình tự NT-DSFA-14

Mạch tổng kết không có thuật toán mới, nên không phải đi lại cả vòng. Tuy vậy, có những chỗ lệch sau.

1. **Lời đáp đứng trước câu hỏi.** Trang mở mạch xếp «bảng tổng kết · vấn đề trung tâm · bài tập» (lec02-s08-00), nên hai bảng (lec02-s08-01, lec02-s08-02) đến trước câu hỏi «khóa nào gom đủ tổng; đọc, gửi ít nhất bao nhiêu?» (lec02-s08-03). Trình tự bài toán → … nghĩa là câu hỏi phải đi trước.
2. **Bảng tổng kết không theo các trục của vòng.** lec02-s08-01 trộn «tính đúng» với «thời gian» (cộng $n$ số) và «cận dưới» trên cùng một cột «Kết quả». lec02-s08-02 có $I$, $H$, $q$ nhưng:
   - Thiếu **bất biến**, dù các mạch trước đều có: lec02-s02-07, lec02-s03-04, lec02-s04-05, lec02-s06-04.
   - Thiếu **thời gian / số phép tính**: $n$ phép nhân (lec02-s04-06), $N^3$ phép nhân (lec02-s06-04), $N^2(g-1)$ phép cộng (lec02-s07-06).
   - Thiếu **tốt nhất / xấu nhất**. Chỉ dòng Combine có khoảng; lệch tải của lec02-s02-10 không xuất hiện.
3. **Bước «cải tiến» bị mất.** Thuật toán chính (công việc chung, theo hàng, theo ô) và các cải tiến (Combine, theo dải, nhóm, hai công việc) được xếp ngang hàng trong lec02-s08-02. Không có cột «điểm nghẽn của cách trước → đổi gì», nên sinh viên không kể được «khác phương pháp trước ở đâu».
4. **Có nội dung mới chưa được suy ra trong tổng kết:**
   - $I=2N^2+gN^2$ (lec02-s08-03). Hơn nữa, lec02-s07-09 đã ghi «$I$ của công việc 2 không tính».
   - «nhỏ nhất ở $P=\sqrt n$» (lec02-s08-01). Câu này mạnh hơn câu đã dạy «hai pha bằng nhau khi $P=\sqrt n$» ở lec02-s02-10.
   - Trạng thái gộp cho phương sai (lec02-s08-05). Dùng làm câu hỏi mở rộng thì chấp nhận được, nhưng cần có đáp án.
5. **Giả thiết bị rút thiếu.** Dòng «cộng $n$ số» ở lec02-s08-01 chỉ ghi «chia đều $P$ máy». Giả thiết không được bỏ là *Map cộng tại máy (Combine)*: nếu bỏ, lec02-s02-10 cho $T_P=15\tau$ với mọi $P$.
6. **Bài tập không phải trang cuối của mạch.** lec02-s08-04 bị ba trang hành chính theo sau. Mạch 9 «Bài tập trên lớp» lại đến *sau* «Tài liệu tham khảo / Bài 03» (lec02-s08-07), nên sinh viên tưởng bài đã hết.
7. Ứng dụng và mã nguồn: **đúng quy tắc**. Đừng thêm ứng dụng vào đây (PageRank đã nêu ở lec02-s01-11).

---

## Vấn đề theo trang

**lec02-s08-00.** Câu phụ đề tốt nhưng không nhắc lại vì sao cần làm. Nên thêm nửa câu gợi lại lec02-s01-05, ví dụ: «400 TB trên 1 000 máy: mỗi đầu ra là một tổng rải khắp cụm». Đồng thời đổi thứ tự trong danh sách mục thành «vấn đề trung tâm · bảng tổng kết · bài tập».

**lec02-s08-01.**
- Cột «Kết quả» không đồng loại: tính đúng / thời gian / tính đúng của Combine / cận dưới.
- Dòng «cộng $n$ số» thiếu giả thiết Combine và không tách $n/P-1$ với $P-1$.
- Thuật ngữ trôi: «số bản sao $\rho$» ở đây, «tỷ lệ nhân bản» ở lec02-s06-05.
- Ví dụ $(6,2)\oplus(9,1)$ không ghi nguồn ([2, 4] | [9]). Vì vậy cái bẫy «trung bình cục bộ cho 6», bài học chính của mạch 3, không còn trên trang.

**lec02-s08-02.**
- Cỡ ví dụ trộn nhau: «một công việc» dùng $N=2$ ($H=16$), hai dòng $AB$ còn lại dùng $N=4$, nên không so được.
- Cột «Bảo đảm» chứa thứ không phải bảo đảm: «$q\ge2N$» là phạm vi; «$y$, $v$ vượt bộ nhớ» đọc thành «$y$ và $v$ vượt bộ nhớ».
- Dòng «theo dải» thiếu $H$. Dòng «trung bình» thiếu $I$.
- Lỗi dàn trang: dấu «)» rơi xuống dòng riêng ở «một công việc (ô $(i,k)$)».
- Không có chú giải $n$, $m$, $N$, $\beta$, $\ell_i$, $\mathcal K(Z_p)$.

**lec02-s08-03** (trang quan trọng nhất).
- **Bảng thiếu cột «Khóa»**, dù câu hỏi đầu trang là «khóa nào…». Khóa chỉ nằm trong tiêu đề của ba khung hình.
- **Dấu trong cột $H$ mang nghĩa khác nhau từng dòng**:
  - đếm từ «≥»: cận dưới của chính cách dùng Combine;
  - $Av$ «≤ n»: cận *trên*;
  - $AB$ «≥ 4N⁴/q»: cận dưới cho *mọi* thuật toán một công việc;
  - hai công việc «=».

  Câu hỏi «gửi *ít nhất* bao nhiêu» lại được trả lời bằng «≤ 16».
- **Hai dòng $AB$ (64 và 96) dùng hai $q$ khác nhau (16 và 8), và bảng không có cột $q$.** Sinh viên đọc bảng sẽ kết luận «hai công việc tệ hơn», ngược với ý tác giả. lec02-s07-07 đã nhắc «phải so cùng $q$», trang này lại vi phạm.
- Trong khung 3, nhãn «128 cận» không nói rằng 128 cũng chính là $H$ thực của *theo ô* ($g=4$, $q=8$). Đây là phép so cùng $q$ đẹp nhất có sẵn.
- Khung 2 ghi «I: 32 còn 24» nhưng hình lại vẽ chuyện khác (các tích của hàng 4). Không có hình tác vụ đọc nửa $v$.
- Trong khung 3, «hàng 1–2 của A» vẽ thành ô đứng hẹp nên trông như một *cột*. Lớp «thêm nhóm j» chỉ là hai khung nét đứt lệch nhau, không cho thấy tổng bộ phận.
- $I=2N^2+gN^2$ chưa được suy ra (xem mục trình tự, ý 4).

**lec02-s08-04.**
- Câu hỏi quá nén («$N=12$, $g=3$: $H$, $q$; cận ở $q=32$»). Không nói rằng «theo ô» dùng $g=N$, cũng không nói phải so sánh cái gì.
- Không có câu giải thích vì sao lấy cột $H\cdot q$ («một công việc: $Hq\ge4N^4$; bằng nhau là đạt cận»).
- Bỏ lỡ một ý đáng giá: với $q\le32$, cách nhóm cần $g$ chia hết 12 và $288/g\le32$, nên $g=12$ (chính là theo ô) và $H=3456$. Như vậy hai công việc gửi chỉ khoảng 0,37 lần so với một công việc *làm được thật*, không chỉ một nửa so với cận.

**lec02-s08-05.** Ba câu hỏi tốt (câu 3 kiểm $\beta\ge10$, $I=10^7+100\cdot10^6/10=2\cdot10^7$) nhưng **không có đáp án hiện theo lượt bấm**. Trang còn hơn nửa chỗ trống. Câu 2 (phương sai) vượt ngoài nội dung đã dạy mà không có gợi ý.

**lec02-s08-06.**
- Phạm vi của «(trên lớp)» mơ hồ: ở «02.6, 02.7 (trên lớp)», cả 02.6 lẫn 02.7 đều được giải ở lec02-s09-01 và lec02-s09-04.
- 02.9 (giá trị phân biệt, nội dung mạch 3) lại xếp ở mục 7.
- «02.14 (trên lớp: b, c)» không có trang nào ở mạch 9.

  Cần đối chiếu lại.

**lec02-s08-07.** Nội dung ít, ghép được với lec02-s08-06. Vị trí «Bài 03» đứng trước mạch 9 làm sinh viên tưởng bài đã kết thúc.

---

## Đề xuất (giữ trần 72 trang)

Theo `cac-mach-khac.md`, mạch 1–8 hiện có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72 trang, đã chạm trần**. Đề xuất dưới đây đưa mạch 8 từ **8 xuống 7 trang**, không thêm trang nào ròng.

| Mới | Từ trang | Thay đổi |
|---|---|---|
| 1 | lec02-s08-00 | Sửa phụ đề, đổi thứ tự danh sách mục |
| 2 | lec02-s08-03 | Đưa lên đầu, vẽ lại khung 2 và 3, bảng có cột Khóa và $q$ |
| 3 | lec02-s08-01 (**thay hẳn**) | «Một bất biến, ba giả thiết» |
| 4 | lec02-s08-02 | «Chuỗi cải tiến», cùng cỡ ví dụ |
| 5 | lec02-s08-04 | Sửa câu hỏi, thêm dòng «nhóm làm được ở $q\le32$» |
| 6 | lec02-s08-05 | Thêm đáp án theo lượt bấm |
| 7 | lec02-s08-06 + lec02-s08-07 (**gộp**) | Bài tập về nhà + tài liệu + Bài 03 |

### Trang 2 (lec02-s08-03 vẽ lại): trả lời câu hỏi trung tâm

- **Dải gợi lại phía trên** (một dòng nhỏ): «lec02-s01-05: 400 TB, 1 000 máy → mỗi đầu ra là một tổng rải khắp cụm».
- **Khung 1 (khóa: từ):** giữ nguyên. Đây là khung tốt.
- **Khung 2 (khóa: hàng):** chia làm hai tầng.
  - Tầng trên giữ hàng 4: «1 + 2 + 0 + 8 → $y_4=11$».
  - Tầng dưới vẽ bốn hộp tác vụ $A_{11}, A_{12}, A_{21}, A_{22}$. Bên cạnh mỗi hộp là một thanh $v$ gồm 4 ô.
    - Lượt bấm a («theo hàng»): cả 4 ô $v$ ở mọi hộp đều tô, nhãn «4 × 4 = 16 số $v$».
    - Lượt bấm b («theo dải»): hộp $A_{11}, A_{21}$ chỉ tô $v_1, v_2$; hộp $A_{12}, A_{22}$ chỉ tô $v_3, v_4$; các ô còn lại gạch xám; nhãn «4 × 2 = 8».
  - Thanh tổng: «16 bản ghi + 16 = 32 → 16 + 8 = 24».
- **Khung 3 (khóa: khối):** thay lưới bằng **một biểu đồ nhỏ $H$ theo $q$ ở $N=4$**.
  - Trục hoành $q\in\{8,16\}$, trục tung $H$.
  - Đường cong $4N^4/q$ (nhãn «cận một công việc») đi qua chấm (8, 128) «theo ô, $g=4$» và chấm (16, 64) «nhóm, $g=2$», chú thích chung «đạt cận».
  - Lượt bấm cuối thêm chấm (8, 96) «hai việc, $g=2$» nằm *dưới* đường cong, kèm mũi tên dọc 128 → 96, nhãn «cùng $q=8$».
  - Một ô nhỏ cạnh đó: khối (1, 1) của $AB$ = $A_{[1\text{–}2],[1\text{–}2]}B_{[1\text{–}2],[1\text{–}2]}$ + $A_{[1\text{–}2],[3\text{–}4]}B_{[3\text{–}4],[1\text{–}2]}$; mỗi số hạng là một reducer có $q=4+4=8$; mũi tên «việc 2 cộng»; nhãn «reducer chỉ tính tổng bộ phận → không bị cận ràng buộc».
- **Bảng** (hiện dần từng dòng). Cột: Bài toán | Khóa | $I$ | $H$ | $q$ | Đổi gì. Ví dụ cùng cỡ, mọi ô ghi số thực, không dùng «≥»/«≤»:

  | Bài toán | Khóa | $I$ | $H$ | $q$ | Đổi gì |
  |---|---|---|---|---|---|
  | đếm từ | $w$ | 5 | 5 → 4 | — | Combine |
  | $Av$ ($N=4$, $m=4$) | $i$ | 32 → 24 | 16 → 8 | — | dải $\beta=2$; Combine |
  | $AB$ theo ô ($N=4$) | $(i,k)$ | 32 | 128 | 8 | — |
  | nhóm $g=2$ | $(\hat\imath,\hat k)$ | 32 | 64 | 16 | đạt cận |
  | hai việc $g=2$ | $(\hat\imath,\hat\jmath,\hat k)$ | 32 + 32 | 96 | 8 | < 128 cùng $q$ |

  Chú thích: «việc 2 đọc $gN^2$ tổng bộ phận».

### Trang 3 (thay lec02-s08-01): một bất biến, ba giả thiết

- **Hình:** đường ống bốn cột Map → Combine → Phân phối → Reduce, ba làn ngang dùng đúng các ví dụ đã học:
  - mèo: [1, 1] → [2] → [2] → **2**
  - trung bình: [(2,1),(4,1)] | [(9,1)] → [(6,2)] | [(9,1)] → [(6,2),(9,1)] → (15, 3) → **5**. Thêm một nhánh xám: «gửi 3 và 9 → 6 ≠ 5: chia quá sớm».
  - $y_4$: [1, 2] | [0, 8] → [3] | [8] → [3, 8] → **11**
- Trên đầu mỗi cột ghi cùng một câu: **«tổng ⊕ các giá trị của khóa trên mọi máy không đổi»**. Đây là bất biến chung của lec02-s02-07, lec02-s03-04 và lec02-s04-05.
- Dưới mỗi cột ghi giả thiết mà bước đó cần:
  - Map: đầu vào chia rời nhau;
  - Combine: ⊕ kết hợp, giao hoán, Reduce $=\phi(\bigoplus L)$;
  - Phân phối: $h$ là hàm (cùng khóa, cùng đích);
  - Reduce: một lần mỗi khóa, thứ tự tùy ý (Bổ đề).
- **Hộp bên phải** cho $AB$: «khóa phải gom trọn hàng $i$, cột $k$ → mỗi $a_{ij}$ đi tới nhiều reducer: $\rho$ bản. Mỗi reducer cỡ $q$ phủ nhiều nhất $q^2/4N^2$ ô → $\rho\ge2N^2/q$, chỉ đúng khi reducer tính trọn ô».
- **Dòng thời gian** (dưới cùng): «$T_P=(\underbrace{n/P-1}_{\text{mỗi máy}}+\underbrace{P-1}_{\text{bước cuối}})\tau$, *cần Combine*; không Combine: $15\tau$ mọi $P$; lệch tải: pha Reduce $\ge(c(w^*)-1)\tau$».

### Trang 4 (lec02-s08-02 sửa): chuỗi cải tiến

- Thay cột «Đầu vào» (ít thông tin) bằng hai cột **«Điểm nghẽn của cách trước»** và **«Đổi gì»**. Dòng cải tiến thụt vào dưới thuật toán gốc, có mũi tên:
  - Combine ← «Map gửi (mèo, 1) hai lần»;
  - trạng thái (s, c) ← «trung bình cục bộ sai»;
  - dải ← «$v$ 8 TB không vừa 64 GB»;
  - nhóm ← «theo ô gửi $2\cdot10^9$ cặp ở $N=1000$»;
  - hai việc ← «cận chỉ ràng buộc reducer tính trọn ô».
- Thêm cột **«phép tính»** ($n$ nhân; $N^3$ nhân; $+N^2(g-1)$ cộng).
- Dùng $N=4$ cho mọi dòng $AB$, khớp với trang 2.
- Thêm một dòng chú giải ký hiệu: «$n$ bản ghi, $N$ cấp, $m$ tác vụ Map, $\ell_i$ số từ của $d_i$, $\mathcal K(Z_p)$ khóa khác nhau ở tác vụ $p$».
- Mỗi công thức $H$ có dấu ngoặc dưới, giống lec02-s07-08:
  - $2N^3=\underbrace{2N^2}_{\text{bản ghi}}\cdot\underbrace{N}_{\text{bản sao}}$;
  - $3gN^2=\underbrace{2gN^2}_{\text{bản sao}}+\underbrace{gN^2}_{\text{tổng bộ phận}}$.

### Trang 5 (lec02-s08-04 sửa)

- Viết đủ câu hỏi: «$N=12$. Tính $H$, $q$ của (a) theo ô ($g=N$), (b) nhóm $g=3$, (c) hai việc $g=3$; (d) cận một công việc tại $q$ của (c); (e) so sánh cùng $q$».
- Thêm một dòng chú giải cho cột $H\cdot q$: «một công việc: $Hq\ge4N^4=82944$; bằng là đạt cận».
- Thêm lượt bấm 6: «nhóm ở $q\le32$: $g\mid12$ và $288/g\le32$ ⇒ $g=12$ (theo ô), $H=3456$; hai việc 1296 ≈ 0,37 lần».

### Trang 6 (lec02-s08-05 sửa)

Mỗi câu có đáp án ngắn hiện ở lượt bấm riêng:

- Câu 1: $F_A+mF_v$ (mỗi tác vụ đọc cả $v$).
- Câu 2: $(\Sigma x,\Sigma x^2,c)$, ⊕ cộng từng thành phần, $\phi=\Sigma x^2/c-(\Sigma x/c)^2$.
- Câu 3: $\beta=10$, $I=2\cdot10^7$.

### Trang 7 (gộp lec02-s08-06 và lec02-s08-07)

- Bảng bài tập rút gọn còn 2 dòng: «trên lớp: …» và «về nhà: …», ghi rõ từng mã. Sửa vị trí của 02.9 và kiểm lại 02.14.
- Ba tài liệu viết một dòng mỗi tài liệu.
- Câu cầu nối «Bài 03: PageRank lặp $y=Av$ — dùng lại *theo dải*». Không thêm phần giải thích ứng dụng.
- Nếu được sắp lại cả bài: chuyển tài liệu và Bài 03 xuống cuối mạch 9.

**Ngân sách trang:** gộp lec02-s08-06 với lec02-s08-07 bớt 1 trang. lec02-s08-01 được thay bằng trang 3 mới, không tính là thêm. Mạch 8 còn 7 trang, phần giảng còn 71/72.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 5 |
| Mạch dẫn dắt | 6 |
| Trực quan hóa | 6 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 5,5 |
| Từ lý thuyết đến thuật toán | 6,5 |
