# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Nhân ma trận–véc-tơ theo hàng", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `e399cc5` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach4-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 9,0; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét storyboard mạch 4, bản sau chỉnh sửa (vòng 3): Nhân ma trận–véc-tơ theo hàng

Tôi đã đọc `storyboard-mach.md`, `nhan-xet-truoc.md`, `storyboard-chung.md` và các mục §1.3, §4 của `ghi-chu.md`. Mọi số trên mặt trang tôi đều tính lại và thấy đúng:
- bốn khối của `s04-04`, $L_1,\dots,L_4$, $y=(9,8,9,11)$;
- cột 4 cho $4,0,4,8$ và tổng 16; hai cụm «1, 2», «0, 8» cho 11;
- $I=32$;
- ba cách chia cho $H=4$, 8, 16.

Mã trang viết gọn: `s04-02` là `lec02-s04-02`.

**Tóm tắt.** Ba lỗi nặng nhất của lần trước đã được sửa:
- nghĩa và cách tính $H$;
- lý do Map đọc cả $v$;
- tính chất của bước 4 chưa có trên mặt trang.

Hình `s04-02` giờ đã có đủ số để bác bỏ (A). Bảng chạy tay đã cho thấy khóa trong từng ô. Còn lại năm việc:
1. Lead `s04-00` vẫn nói trước đáp án của câu hỏi mạch. Đề xuất này bị bỏ qua mà không có quyết định ghi lại.
2. Mặt trang vẫn chưa cho biết vì sao một hàng có thể vắng (`s04-03`). Chú thích mới còn gộp hai trường hợp khác nhau.
3. Câu "giữ được cả một đoạn $v$" khó hiểu (`s04-03`).
4. Bước 8 chưa có trường hợp trung bình (`s04-06`).
5. Ví dụ $2\times3$ ở `s04-07` bị gạt đi với lý do "ví dụ tự dựng". Lý do này sai: ví dụ đó nằm ngay trong lời giải Bài tập 02.2 của ghi chú, phần "Kiểm tra lại".

---

## 1. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" và hình dự kiến.)*

### 1.1 Ý đồ của mạch

Ta phải tính $y=Av$. Các bản ghi của một hàng nằm rải ở nhiều máy, giống các lần xuất hiện của một từ trong đếm từ, nên không máy nào tự cộng đủ một $y_i$ (`s04-00`). Mạch đi theo thứ tự sau:
- thấy $y_i$ là một tổng có cùng dạng với $c(w)$, và mỗi bản ghi góp vào đúng một $y_i$ (`s04-01`);
- chọn khóa là hàng (`s04-02`);
- viết thuật toán (`s04-03`) và chạy tay trên ma trận $4\times4$ (`s04-04`);
- chứng minh đúng bằng bất biến (`s04-05`);
- tính chi phí $I$, $H$, bộ nhớ và số phép nhân (`s04-06`);
- tổng quát hóa cho ma trận chữ nhật (`s04-07`).

**Kể được.** Còn một chỗ hụt về dẫn dắt: lead đã viết sẵn "khóa hàng gom đủ mỗi thành phần", keys lại có "khóa hàng". Vì vậy câu hỏi ở `s04-01` không còn gì để đoán.

### 1.2 Thuật toán NHÂN-MA-TRẬN-VÉC-TƠ (MAP-TÍCH; Combine và Reduce đều là REDUCE-CỘNG)

**Ý tưởng trong một câu.** Mỗi phần tử $a_{ij}$ được nhân với $v_j$ rồi gắn nhãn "hàng $i$", nên mọi số hạng của $y_i$ về cùng một chỗ và chỉ còn việc cộng. Kể được từ hình `s04-02`: «1, 2» ở khối $A_{21}$ và «0, 8» ở khối $A_{22}$ cùng về «khóa 4: 11».

**Kể từng bước:**
1. Hệ thống chia bản ghi thành các phần; ở ví dụ, mỗi tác vụ nhận một khối (`s04-04`, fragment 1). **Kể được.**
2. Lần gọi đầu tiên trong mỗi tác vụ, Map đọc cả $v$ vào bộ nhớ. Lý do: phần nào cũng có thể chứa mọi cột (`s04-02`, dòng 3). **Kể được.** Vẫn còn vướng: ma trận ở `s04-04` cho thấy $A_{11}$ chỉ cần $v_1,v_2$, và hình `s01-09` ở mạch 1 cũng ghi «cần $v_1, v_2$». Sinh viên chấp nhận được chữ "có thể", nhưng sẽ hỏi "vậy đọc phí à?". Mạch chưa đáp lại câu đó trên mặt trang (xem đề xuất ở `s04-06`).
3. Với mỗi bản ghi, Map phát cặp (hàng, tích). **Kể được:** ô bảng giờ ghi $(3,2\cdot1)$, nên thấy ngay khóa 4 xuất hiện ở hai tác vụ.
4. Combine cộng các tích cùng hàng trong một tác vụ (cột "Sau Combine"). **Kể được.**
5. Phân phối gom các giá trị thành $L_i$, rồi Reduce cộng (fragment 5–6). **Kể được.**
6. Bước *điền hàng vắng* tạo $y$ toàn số 0, rồi chép các $y_i$ có trong $Y$ sang. Kể được việc bước này làm. **Vì sao một hàng có thể vắng trong $Y$: không rút ra được từ trang chiếu (`s04-03`).**
   - Chú thích "▷ hàng toàn 0 hay vắng: yᵢ = 0" không nói rằng hàng vắng là hàng không có bản ghi nào.
   - Chữ "hay" còn gộp hai trường hợp khác nhau. Một hàng toàn 0 nhưng vẫn lưu bản ghi (ví dụ này lưu cả số 0, $n=16$) không vắng: nó cho cặp $(i,0)$ trong $Y$. Chỉ hàng không có bản ghi mới vắng.
   - Ở `s04-04`, "đủ bốn khóa, không hàng nào vắng" cho biết bước này không làm gì. Nhưng trong cả mạch, sinh viên không gặp trường hợp nào bước này có việc để làm.

**Điểm cài đặt "giữ được cả một đoạn $v$"** (`s04-03`). **Không rút ra được từ trang chiếu** nó nghĩa là gì và để làm gì. Sinh viên đọc ra là "giữ được trọn một đoạn" và không thấy hệ quả gì.

**Vì sao giải được vấn đề.** **Kể được.** Mọi tích của hàng $i$ mang khóa $i$. Bất biến "tổng các giá trị khóa $i$ bằng $y_i$" được giữ qua Map, Combine, Phân phối, Reduce, và bước điền hàng vắng cho tổng rỗng bằng 0 (`s04-05`).

**Khác đếm từ ở đâu.** **Kể được:**
- khóa phải tự chọn (hàng "khóa": $w$ / ? ở `s04-01`);
- giá trị là tích $a_{ij}v_j$ chứ không phải số 1;
- Map cần thêm $v$;
- có thêm bước điền hàng vắng.

Riêng ý "số hạng cần $v_j$, thứ không có trong bản ghi" chỉ suy ra gián tiếp từ tiêu đề `s04-02`. Ở bước tính chất (`s04-01`) ý này chưa có.

**Vì sao không chọn (A), (C).** **Kể được.**
- (A): cột 4 cho bốn tích 4, 0, 4, 8, tổng 16, không phải 11.
- (C): mỗi nhóm một số, "không cộng gì". Câu này vẫn hơi cụt.

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $c(w)=\sum_ic_i(w)$ cạnh $y_i=\sum_ja_{ij}v_j$ (`s04-01`) | Hai tổng cùng dạng. Đếm từ chạy theo văn bản, nhân ma trận chạy theo cột. Số hạng lần lượt là số lần gặp $w$ ở văn bản $i$ và tích $a_{ij}v_j$. Thứ đứng ngoài dấu tổng là khóa: $w$, và ô "?" chờ điền "hàng $i$". | Kể được. |
| Bất biến (`s04-05`) | Từ sau Map, cộng mọi giá trị mang khóa $i$ đang ở trên các máy thì luôn ra $y_i$. Map tạo các số hạng; Combine thay một nhóm bằng tổng của nhóm; phân phối chỉ dời chỗ; Reduce gom về một số; hàng không có giá trị nào thì tổng rỗng, bằng 0. | Kể được. Một chi tiết nhỏ chưa có: các ô không có bản ghi bằng 0, nên tổng các tích được phát ra đúng bằng $y_i$. |
| $y_4:\ 1+2+0+8\to3+8\to11$ (`s04-04`, `s04-05`) | Bốn tích của hàng 4, rồi hai tổng sau Combine, rồi $y_4$. | Kể được. Phải tự gán mũi tên nào ứng với bước nào. |
| $\tA I=n+mN$, thay số $16+4\cdot4=32$ (`s04-06`) | (1) mỗi bản ghi được đọc một lần; (2) mỗi tác vụ trong $m$ tác vụ đọc một bản $v$ dài $N$. Một nửa $I$ là bản sao $v$. Ba cách chia đều có $I=32$. | Kể được. |
| $\tB H$ (cặp gửi đi): $16\to8$ (`s04-04`); «$H=4$, 8, 16» (`s04-06`) | Map phát 16 cặp, Combine còn 8. Có Combine thì $H$ bằng tổng số hàng mà mỗi phần chạm tới: 4 phần × 1 hàng, 4 × 2, 4 × 4. | Kể được. Chưa biết "tốt nhất" là tốt nhất trong ba cách chia hay tốt nhất có thể (mỗi hàng ít nhất một cặp). Chưa có trường hợp trung bình. |
| Bộ nhớ $N$; $n$ phép nhân (`s04-06`) | Mỗi tác vụ giữ cả $v$; mỗi bản ghi cho một phép nhân. | Kể được. |
| $\tA I=n+mN_2$ (`s04-07`) | $v$ dài bằng số cột, nên mỗi bản sao tốn $N_2$. Dòng 2 tạo $N_1$ số 0. | Kể được. |

### 1.4 Danh sách cần sửa trước hết

1. `s04-03`: vì sao một hàng có thể vắng; chú thích dòng 2 đang gộp hai trường hợp.
2. `s04-03`: dòng "Lưu ý" phải nói được hệ quả: tác vụ có thể chỉ giữ một đoạn $v$.
3. `s04-00`: lead nói trước đáp án của `s04-01`.
4. `s04-06`: trường hợp trung bình; câu trả lời cho "đọc cả $v$ có phí không".

---

## 2. Các đề xuất lần trước đã xử lý đến đâu

| Đề xuất lần trước | Trang | Tình trạng | Đánh giá |
|---|---|---|---|
| Lead thành câu hỏi "…; khóa nào gom đủ $y_i$?" | `s04-00` | **Không làm**, không có quyết định ghi lại | Lead vẫn lộ đáp án; keys cũng lộ ("khóa hàng"). Đây là đề xuất duy nhất bị bỏ mà không giải thích. |
| Thêm hàng "khóa" ($w$ / ?) | `s04-01` | **Đã làm** | Tốt. Gỡ được việc $i$ mang hai nghĩa, và làm (A) thành phương án sai có lý do. |
| Đưa "Mỗi bản ghi góp vào đúng một $y_i$" lên mặt trang | `s04-01` | **Đã làm** | Tốt: bước 4 đã có mặt. Nửa sau của tính chất ("số hạng chỉ cần $a_{ij}$ và $v_j$") vẫn ở ghi chú diễn giả (xem mục 4). |
| Rút hộp câu hỏi | `s04-01` | **Đã làm** | Gọn. |
| Hình: $v_j$ trên đầu cột; bốn tích 4, 0, 4, 8 và «tổng 16» | `s04-02` | **Đã làm** | Tốt. (A) bị bác bằng hai con số đặt cạnh nhau. Mô tả hình chưa nói có ghi các phần tử $a_{ij}$ trong lưới hay không. Không có chúng, sinh viên không tự kiểm được 1·1, 1·2. |
| Dòng 3: lý do đọc cả $v$ | `s04-02` | **Đã làm** | Đạt; thiếu chủ ngữ "Map". |
| "Đầu vào: $X$: …" | `s04-03` | **Đã làm** | Khớp tên $X$ ở dòng 1. |
| "Trường hợp biên: hàng toàn 0 không có bản ghi; …" | `s04-03` | **Làm một phần**: thành chú thích ▷ "hàng toàn 0 hay vắng: yᵢ = 0" | Mất vế quan trọng nhất ("không có bản ghi"). Chữ "hay" còn gây hiểu sai (mục 1.2). |
| Lưu ý: "giữ được cả một đoạn $v$" | `s04-03` | **Đã làm** | Cách viết làm mất ý (mục 1.2). |
| Khóa hiện trong ô bảng chạy tay | `s04-04` | **Đã làm** | Cải thiện lớn nhất của vòng này. |
| Sơ đồ nhãn khối $A_{11},\dots,A_{22}$ cạnh ma trận | `s04-04` | **Không làm**, không ghi lý do | Sinh viên phải tự đoán khối nào là $A_{12}$. `s04-02` chỉ gắn nhãn $A_{21}$, $A_{22}$. |
| Fragment 5 tô $L_4$; fragment 6 tô $y_4$ | `s04-04` | **Làm một phần** | Đã có $y_4$ ở fragment 6; $L_4$ chưa được tô. |
| "đủ bốn khóa, không hàng nào vắng" | `s04-04` | **Đã làm** | Tốt. |
| Nhắc nghĩa $H$ | `s04-04` | **Đã làm** | Tốt (NT9). |
| "từ sau Map" | `s04-05` | **Đã làm** (vẫn giữ "luôn") | Chữ "luôn" giờ vô hại. |
| Thêm hàng Phân phối | `s04-05` | **Đã làm** | Tốt. |
| Cột "Vai trò" (tạo, giữ, giữ, gom) | `s04-05` | Không làm (đề xuất tùy chọn) | Chấp nhận được, vì trang ở 49/50. |
| Hình: «1 hàng», «2 hàng», «4 hàng»; «tốt nhất», «ví dụ», «xấu nhất»; «cùng $I=32$»; «nửa là bản sao $v$» | `s04-06` | **Đã làm** | Tốt. Hình giờ tự giải thích 4, 8, 16. |
| Tiêu đề lưới «liệt kê theo hàng / khối / cột» | `s04-06` | Không làm | Điểm cài đặt "thứ tự liệt kê quyết định các phần" vẫn chưa nối với $H$ thành lời. |
| "Có Combine, $H$: cộng số hàng mỗi phần chạm tới"; "$n$ phép nhân" | `s04-06` | **Đã làm** | Tốt. MĐ 02.30(b), (c) đã có mặt. |
| Câu về trường hợp trung bình | `s04-06` | **Không làm** | Bước 8 vẫn thiếu một ý. |
| Ví dụ $2\times3$ thành công thức hiển thị | `s04-07` | **Không làm**, lý do "ví dụ tự dựng" | **Lý do sai:** đây là phần "Kiểm tra lại" của lời giải Bài tập 02.2 trong ghi chú (§4.2). Công thức hiển thị không tính vào số đếm, nên không có lý do để bỏ. |
| "không phải $N_2$" | `s04-07` | **Đã làm** | Tốt. |

**Đánh giá chung:** khoảng 85% đề xuất đã làm, và làm tốt. Ba đề xuất bị bỏ (lead, nhãn khối, ví dụ $2\times3$) đều không tốn số đếm hoặc tốn rất ít.

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Tình trạng |
|---|---|---|
| 1 Bài toán, 2 Ví dụ, 3 Ứng dụng | mạch 1 (`s01-09`, `s01-11`) | **Đúng.** Ứng dụng (PageRank) chỉ nêu một lần ở mạch 1, mạch 4 không lặp lại. |
| 4 Tính chất | `s04-01` | **Đạt, còn hụt một nửa.** "Mỗi bản ghi góp vào đúng một $y_i$" đã lên mặt trang, đủ để suy ra khóa. Nửa "số hạng cần $v_j$, mà $v_j$ không nằm trong bản ghi" chưa có. Vì vậy ý "Map đọc $v$" ở bước 5 xuất hiện mà không có tính chất nào làm nền. Tính chất hiển nhiên, không cần chứng minh. |
| — Câu hỏi của mạch (NT33) | `s04-00` → `s04-01` → `s04-02` | **Lệch:** đáp án (lead, keys) đứng trước câu hỏi. |
| 5 Ý tưởng | `s04-02` | Đúng vị trí. |
| 6 Mã giả, hàm con có tên, gọi lại | `s04-03` | **Đạt.** Gọi lại CÔNG-VIỆC-MAPREDUCE và REDUCE-CỘNG; MAP-TÍCH có tên; chú thích ▷ mang nhãn bước. |
| 6' Chạy tay ngay sau mã giả, hiện dần | `s04-04` | **Đạt.** Sáu fragment theo nhãn bước, khóa hiện trong vết chạy. Lệch nhỏ: ma trận không có nhãn khối, và không có fragment nào nối hàng của bảng với khối trên ma trận. |
| 7 Cài đặt (không mã) | "Lưu ý" ở `s04-03`; "mỗi tác vụ một khối" ở `s04-04` | **Lệch thứ tự, đã ghi nhận** (đứng trước chạy tay, theo tiền lệ `s06-02`), chấp nhận được. Hai chỗ còn hụt: (a) dòng "Lưu ý" chưa nói hệ quả; (b) điểm "thứ tự liệt kê quyết định các phần" nằm lẫn trong dòng chạy tay, chưa nối với $H$ ở `s04-06`. |
| 8 Đánh giá | `s04-05`, `s04-06` | **Gần đủ.** Có bất biến và cách giữ qua năm bước; thời gian ($n$ phép nhân); bộ nhớ ($N$); tốt nhất và xấu nhất của $H$; $I$ không phụ thuộc cách chia. **Thiếu trường hợp trung bình** (đề xuất ở mục 4). |
| 9 Cải tiến | mạch 5 | Đúng: tách thành mạch vòng ngắn. Cầu nối 4 → 5 hiện chỉ có "Bộ nhớ $N$". Chưa có dấu hiệu nào trên mặt trang cho thấy phần lớn $v$ đọc vào bị bỏ phí, dù đó chính là thứ mạch 5 cải tiến ($I$: 32 còn 24). |
| 10 Bài tập cuối mạch | `s04-07` | Đúng vị trí. Lời giải hiện cùng câu hỏi, do quy định chỉ dùng fragment ở trang ▶; chấp nhận được. |

---

## 4. Góp ý theo trang

Mọi đề xuất sửa tại chỗ, không thêm trang. Số đếm là ước lượng; cần đo lại bằng bộ đếm của cổng.

### `s04-00`: trang tiêu đề

Lead đổi thành câu hỏi, đúng 20 âm tiết. Cách viết này cũng gỡ chỗ dễ đọc nhầm "nằm rải… như một từ":

> "Bản ghi của một hàng rải ở nhiều máy, như các lần gặp một từ; khóa nào gom đủ $y_i$?"

Keys đổi "khóa hàng" thành "chọn khóa": "chọn khóa · tích từng phần tử · Combine theo hàng · lượng đọc". Nếu tác giả muốn giữ lead khẳng định, cần ghi quyết định vào mục "Quyết định" và bỏ câu hỏi trắc nghiệm ở `s04-01`. Không nên giữ cả hai.

### `s04-01`: tính chất

Thêm một hàng cuối vào bảng: **"số hạng cần" | "$d_i$" | "$a_{ij}$, $v_j$"**. Khoảng +3, trang lên khoảng 33/40. Hàng này đặt nửa còn lại của tính chất lên mặt trang, ngay trong bảng so sánh. Sinh viên thấy bằng mắt rằng đếm từ chỉ cần văn bản, còn nhân ma trận cần một thứ không có trong bản ghi là $v_j$. Ý "mỗi tác vụ Map đọc $v$" ở `s04-02` khi đó có nền.

### `s04-02`: ý tưởng

- **Dòng 3:** "Khóa hàng: phần nào cũng có thể chứa mọi cột, nên **Map** đọc cả $v$." (+1)
- **Dòng (C):** "Khóa $(i,j)$: mỗi nhóm một số, không cộng gì." (+3). Nếu vượt trần 30 thì bỏ "không cộng gì".
- **Hình:** ghi rõ trong mô tả hình rằng lưới có các phần tử $a_{ij}$ của hàng 4 và cột 4, đủ để tự nhân ra «1, 2», «0, 8» và «4, 0, 4, 8». Ghi thêm nhãn $A_{11}$, $A_{12}$ cho đủ bốn khối, để `s04-04` dùng lại cùng tên.

### `s04-03`: mã giả

- **Chú thích dòng 2** (trong `pre`, không tính số đếm): đổi "▷ hàng toàn 0 hay vắng: yᵢ = 0" thành
  `▷ hàng không bản ghi (thưa, bỏ số 0): không cặp trong Y`.
  Sinh viên khi đó đọc được nguyên nhân (ma trận thưa không lưu số 0) và hệ quả (khóa vắng trong $Y$). Chữ "hay" sai cũng mất.
- **Lưu ý:** "giữ $v$ dạng bảng $j\mapsto v_j$, nên bảng chỉ chứa một đoạn $v$ vẫn dùng được." (khoảng +2, trang lên 30/40). Chữ "chỉ" thay cho "cả" là chỗ quyết định nghĩa câu.

### `s04-04`: chạy tay ▶

- **Nhãn khối trên ma trận** (công thức hiển thị, không tính số đếm): đặt $\begin{bmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{bmatrix}$ ngay bên phải $A$. Cột "Tác vụ" khi đó đọc được ngay.
- **Fragment 5:** tô viền $L_4=[3,8]$. **Fragment 6:** tô viền $y_4$. Sợi chỉ hàng 4 khi đó liền từ `s04-01` (câu hỏi về $y_4$) qua `s04-02` («khóa 4: 11») tới đây.
- Fragment 1: "đọc thêm $v$" đổi thành "đọc cả $v$" cho trùng thuật ngữ của `s04-02`; số đếm không đổi.
- Trang đang 39/40, nên không thêm chữ.

### `s04-05`: tính đúng

- **Gắn tên bước vào mũi tên** (công thức hiển thị, không tính số đếm; "Combine", "Reduce" là tiếng Anh giữ nguyên nên được đặt trong `\text{}`):
  $y_4:\ 1+2+0+8\ \xrightarrow{\text{Combine}}\ 3+8\ \xrightarrow{\text{Reduce}}\ 11$.
  Dòng kiểm tra khi đó khớp từng hàng của bảng.
- Ý "ô không có bản ghi bằng 0, nên tổng các tích được phát ra bằng $y_i$" để ở ghi chú diễn giả, vì trang đang 49/50.

### `s04-06`: chi phí

- **Nhãn hình trên đoạn «bản sao $v$» của thanh $I$:** «8 số không dùng» (4 âm tiết, không tính số đếm). Trong ví dụ, mỗi khối chỉ dùng hai thành phần của $v$, nên 8 trong 16 số đọc vào không dùng tới. Nhãn này trả lời câu "đọc cả $v$ có phí không" ngay trên hình. Nó cũng là cầu nối số học sang mạch 5: chia hai dải cho $I=16+8=24$, đúng số "32 còn 24" của `s08-03`.
- **Nhãn dưới lưới «xấu nhất»:** thêm «như không Combine» (4 âm tiết). $H=16=n$, trùng số "16" ở `s04-04`.
- **Trường hợp trung bình.** Thuật toán tất định, nên "trung bình" ở đây là trung bình theo thứ tự liệt kê bản ghi. Tôi đã tính: nếu 16 bản ghi được chia ngẫu nhiên thành 4 phần, mỗi phần 4 bản ghi, thì mỗi phần chạm trung bình $4\,(1-\binom{12}{4}/\binom{16}{4})=4\,(1-495/1820)\approx2{,}91$ hàng, nên $H\approx11{,}6$, nằm giữa 4 và 16. Số này **không có trong ghi chú**, nên cần tác giả duyệt. Có hai cách đặt:
  - (a) ghi chú diễn giả: "liệt kê ngẫu nhiên, $H$ trung bình khoảng 11,6";
  - (b) nếu tác giả chấp nhận đưa lên mặt trang: nhãn hình «ngẫu nhiên: ≈ 11,6» cạnh ba lưới. Nhãn này dài hơn 5 âm tiết nên phải tính vào số đếm; trang đang khoảng 26/30, vẫn còn chỗ.
- Nếu còn chỗ trong hình: đặt nhãn dưới ba lưới «liệt kê theo hàng / khối / cột» để nối điểm cài đặt (thứ tự liệt kê) với $H$.

### `s04-07`: bài tập

Thêm công thức hiển thị lấy nguyên từ lời giải Bài tập 02.2 của ghi chú (không tính số đếm):
$$A=\begin{bmatrix}1&2&3\\4&5&6\end{bmatrix},\ v=(1,1,1)\ \Rightarrow\ y=(6,15).$$
Sinh viên có một phép kiểm trong đó $N_1\ne N_2$ nhìn thấy được: $y$ có 2 số, $v$ có 3 số. Mục "Quyết định" cần sửa lại lý do: đây không phải ví dụ tự dựng.

---

## 5. Ngân sách trang

Mạch 4 vẫn 8 trang. Phần giảng vẫn 72 trang (NT-DSFA-16), không thêm, gộp hay bỏ trang nào. Ước tính số đếm sau sửa:

| Trang | Số đếm sau sửa / trần |
|---|---|
| `s04-01` | ≈ 33 / 40 |
| `s04-02` | ≈ 30–31 / 30 (bỏ "không cộng gì" nếu vượt) |
| `s04-03` | ≈ 30 / 40 |
| `s04-04` | 39 / 40 (không đổi) |
| `s04-05` | 49 / 50 (không đổi) |
| `s04-06` | ≈ 26 / 30, hay khoảng 30 nếu chọn cách (b) |
| `s04-07` | 30 / 40 (không đổi) |

---

## 6. Chấm điểm

So với vòng trước, bốn tiêu chí tăng rõ vì $H$, lý do đọc $v$ và tính chất của bước 4 đã kể lại được:
- **Ý đồ của mạch** và **Hiểu trực quan thuật toán** vẫn dưới 9. Mục Kể lại còn hai chỗ "không rút ra được từ trang chiếu", cả hai ở `s04-03`: hàng vắng và "đoạn $v$". Lead cũng còn lộ đáp án.
- **Liên kết ví dụ–toán** đạt 9: mọi công thức ở ý 3 đều kể lại được từ mặt trang và hình.
- **Cân bằng trực giác–chứng minh** chưa tới 9 vì còn thiếu trường hợp trung bình.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 9 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
