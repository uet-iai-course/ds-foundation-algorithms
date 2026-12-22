# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Bài tập trên lớp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `e1f7819` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach7-gd3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Bài tập trên lớp", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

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
# Nhận xét storyboard mạch 7 "Bài tập trên lớp", Bài 12 (bản sau chỉnh sửa)

**Đã đọc:** `storyboard-mach.md` (bản v2), `nhan-xet-truoc.md`, `storyboard-chung.md`, `ghi-chu.md` (§5.3: TL 12.39, TL 12.40, MĐ 12.41, VD 12.26). Tôi đã tự tính lại cả bốn lời giải:
- B+-Tree $n=4$: ba lần tách lá ở 7, 17, 23; lần chèn 31 tách lá, tách nút trong rồi tạo gốc mới; sau đó chèn 9, 10, 8.
- Băm $x \bmod 8$, thùng chứa 3 bản ghi.
- Bốn bitmap theo khoảng lương.
- Năm lượt của K-TRONG-Q.

Mọi số trên mặt trang đều khớp với kết quả tôi tính.

---

## 1. Kể lại như sinh viên

*(Tôi đóng vai sinh viên học phần lần đầu và chỉ đọc mục "Mặt trang" cùng hình dự kiến.)*

### 1.1. Ý đồ của phần này

Buổi này mình chạy tay bốn bài: chèn khóa vào B+-Tree đến lúc cây cao thêm, chèn vào bảng băm mở rộng đến lúc bảng nhân đôi, dùng bitmap theo khoảng lương để tìm giảng viên, và trộn nhiều danh sách bằng cấu trúc heap (s07-00). Trang cuối cho biết mỗi bước chạy tay giữ một bất biến của mạch tương ứng và có thể kiểm bằng một con số (s07-10).

**Không rút ra được từ trang chiếu** (s07-00):
- Bốn bài này nối với câu hỏi chung của bài ("cấu trúc nào chỉ ra các khối cần đọc") thế nào.
- Bài 12.15 không chỉ luyện lại mà còn đưa ra một thuật toán *mới*, cải tiến TRỘN-LẦN-LƯỢT. Dòng dẫn chỉ ghi "trộn bằng cấu trúc heap".

### 1.2. Từng phương pháp

**Chèn vào B+-Tree (12.9: s07-01 tới s07-03)**
- *Ý tưởng:* chèn vào lá. Lá tràn thì tách đôi và chép khóa đầu của lá mới lên cha. Cha tràn thì tách tiếp và chuyển khóa giữa lên. Gốc tràn thì có gốc mới.
- *Từng bước:* bảng s07-02 cho biết lá nào tách ở 7, 17, 23, 31 và khóa nào lên. s07-02b tách lần chèn 31 thành ba việc: lá [19, 23, 29, 31] tách và 29 được chép lên; gốc có 5 con nên tách 3 | 2 và 19 được chuyển lên; tạo gốc mới, chiều cao từ 2 lên 3. s07-03: 9 và 8 vào lá [5, 7] mà không tách; 10 làm lá tách thành [5, 7] và [9, 10], 9 được chép lên, cha có 4 con nên dừng.
- *Vì sao giải được:* mọi lá vẫn cùng mức (s07-10), vì cây chỉ cao thêm ở gốc.
- **Không rút ra được từ trang chiếu:**
  - s07-02: cây đầy đủ sau mỗi lần tách. Đề (a) yêu cầu "ghi cây sau mỗi lần tách", nhưng bảng chỉ cho gốc và cặp lá vừa tách, còn hình chỉ có cây cuối. Mình không có đáp án để so cây của mình sau 17 và sau 23.
  - s07-02b: thứ tự lời gọi CHÈN-VÀO-CHA giữa TÁCH-LÁ và TÁCH-NÚT-TRONG. Trang không có tên này, trong khi s07-03 lại dùng nó.
  - s07-02b: trên hình, chỗ nào thể hiện "chép" và chỗ nào thể hiện "chuyển".

**Chèn vào bảng băm mở rộng (12.11: s07-04 tới s07-05b)**
- *Ý tưởng:* tra $g$ bit đầu của giá trị băm để tìm thùng. Thùng đầy thì tách. Nếu thùng chỉ có một mục trỏ tới ($g_j=g$) thì nhân đôi bảng trước.
- *Từng bước:* (1) Kiểm luật dừng: $g_j=3$, tức đã dùng hết 3 bit, hoặc mọi bản ghi cùng giá trị băm; khi đó nối thùng tràn. (2) Nếu $g_j=g$: NHÂN-ĐÔI-BẢNG rồi TÁCH-THÙNG. (3) Nếu $g_j<g$: chỉ TÁCH-THÙNG, và số mục trỏ tới thùng giảm một nửa (4 còn 2 ở lần chèn 29).
- *Khác B+-Tree:* bảng địa chỉ lớn lên theo lũy thừa 2 thay vì cây cao thêm. Trang không nói ý này nhưng sinh viên tự so được.
- **Không rút ra được từ trang chiếu:**
  - s07-05: sau TÁCH-THÙNG thì chèn lại khóa đang chờ. Ở lần chèn 17, A(00) rỗng vì 2, 3, 11 đều sang 01, rồi 17 mới vào A. Bảng chỉ ghi kết quả, không cho thấy bước thử lại này.
  - s07-05: vì sao $g_j=g$ thì *phải* nhân đôi. Công thức $2^{g-g_j}$ chỉ xuất hiện ở s07-10.

**Bitmap theo khoảng và VÀ (12.13: s07-06, s07-07)**
- *Ý tưởng:* 11 mức lương mà chỉ dùng 4 bitmap theo khoảng. Lấy VÀ với bitmap Finance ra tập ứng viên, rồi kiểm lại lương trên bản ghi vì S4 rộng hơn điều kiện "từ 80".
- *Vì sao đúng:* S4 chứa mọi lương từ 80, nên không bỏ sót bản ghi nào. Bước kiểm lại loại những bản ghi thừa.
- **Không rút ra được từ trang chiếu** (s07-07): dòng chi phí cuối trang muốn nói gì. Mình đọc được "8,2 ms > 4,4 ms", nhưng không biết vì sao VÀ "không đọc khối nào", bản ghi 2 và 9 nằm ở khối nào, và kết luận là gì (chỉ mục thua quét trên bảng 4 khối?).
- Bước kiểm lại có trên trang nhưng không loại ai (2 và 9 đều đạt). Mình chưa *thấy* bước này có tác dụng.

**K-TRONG-Q (12.15: s07-08 tới s07-09b)**
- *Ý tưởng:* trộn cả $q$ danh sách trong một lượt bằng cấu trúc heap giữ phần tử đầu chưa lấy của mỗi danh sách (s07-09).
- *Từng bước:* dựng heap từ phần tử đầu của mỗi danh sách. Đọc định danh $u$ ở đỉnh. Lấy ra liên tiếp mọi phần tử bằng $u$ và đếm. Mỗi lần lấy từ danh sách nào thì đẩy phần tử kế của danh sách đó vào. Nếu đếm được ít nhất $k$ thì xuất $u$. Lặp cho tới khi heap rỗng. s07-09b chạy ba lượt $u=1, 2, 3$, mỗi lượt đếm được 2, và xuất cả 1, 2, 3.
- *Vì sao đúng:* dòng "Bất biến" nói heap giữ phần tử nhỏ nhất chưa lấy của mỗi danh sách, "nên mọi bản sao của $u$ ra liền nhau". Mình kể lại được gần đủ. Còn thiếu hai mắt xích: đỉnh heap là nhỏ nhất trong *mọi* phần tử còn lại nên các định danh ra theo thứ tự tăng; và vì vậy đếm đúng bằng số danh sách chứa $u$.
- **Không rút ra được từ trang chiếu:**
  - s07-09: TRỘN-LẦN-LƯỢT tốn ở chỗ nào. Trang chỉ đặt "≈ 16,5 T phép so" cạnh "$O(T\log(q+1))$". Hai đại lượng khác dạng nên mình không so được, và không biết 16,5 từ đâu ra.
  - s07-09b: vai trò của điều kiện "đếm ≥ k". Trong ví dụ, cả ba định danh đều được xuất.

### 1.3. Công thức

| Công thức (trang) | Kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $t=\lceil(n+1)/2\rceil$; $t=\lceil5/2\rceil=3$, $K_3=19$ (s07-02, s07-02b) | Nút tạm 5 con trỏ tách 3 \| 2; khóa thứ 3 được chuyển lên | — |
| $h_i=2\to3$ (s07-02b) | Gốc mới làm cây cao thêm 1 | — |
| $h(x)=x\bmod8$, 3 bit (s07-04, s07-05) | Ba bit đầu chọn thùng; 3 bit cũng là giới hạn của luật dừng | — |
| $g_j=g$ / $g_j<g$ (s07-05, s07-05b) | Phép so này chọn giữa "nhân đôi rồi tách" và "chỉ tách" | Lý do: khi $g_j=g$, thùng chỉ có $2^0=1$ mục trỏ tới nên không chia mục được (s07-05) |
| $2^{3-1}=4 \to 2^{3-2}=2$ (s07-05b) | Số mục trỏ tới B trước và sau khi tách | Dạng tổng quát $2^{g-g_j}$ chưa có trên trang này |
| $2+1+1+2+2=8=2^3$ (s07-05b) | Tổng số mục của năm thùng bằng kích thước bảng | — |
| $2(\tB{4}+\tA{0{,}1})=8{,}2$ ms > 4,4 ms (s07-07) | Hai lần đọc rời, mỗi lần một lần định vị và một lần truyền | Nguồn của 4,4 ms ($4+4\cdot0{,}1$); giả thiết bitmap nằm trong bộ nhớ; kết luận rút ra từ phép so |
| $O(q)+O(T\log(q+1))$ (s07-09b) | (1) dựng heap một lần; (2) mỗi phần tử ra heap một lần, mỗi lần tốn log | Vì sao là $\log(q+1)$; số cụ thể của ví dụ (6 LẤY-ĐỈNH, 3 ĐẨY-VÀO) |
| $\approx16{,}5\,T$ (s07-09) | Chi phí của TRỘN-LẦN-LƯỢT khi $q=32$ | Số này từ đâu ra; vì sao lớn hơn cách dùng heap |

**Kết luận bước kể lại:** khác bản trước, giờ cả bốn bài đều kể lại được ở mức diễn biến. Các chỗ hổng còn lại tập trung ở ba điểm: **lý do** của cải tiến K-TRONG-Q (s07-09), **ý nghĩa** dòng chi phí bitmap (s07-07), và **cây trung gian** của B+-Tree (s07-02).

---

## 2. Đề xuất lần trước đã thực hiện thế nào

| # | Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|---|
| 1 | Ghi mục "Mặt trang" cho mọi trang | **Đã làm, tốt** | Đủ 14 trang, có đề, bảng và mô tả hình có số. Đây là thay đổi lớn nhất. |
| 2a | s07-09 mở bằng điểm yếu của TRỘN-LẦN-LƯỢT | **Làm một phần** | Dòng "≈ 16,5 T" đã có nhưng nằm *cuối* trang, sau listing, và không nói lý do (mỗi định danh của $L(x_1)$ bị so ở $q-1$ lần trộn). |
| 2b | s07-09b: "mọi bản sao của $u$ ra liền nhau" | **Đã làm** | Thiếu vế "đếm = số danh sách chứa $u$" và vế duy trì của bất biến. |
| 3a | Thêm dòng $k=3$ để thấy "đếm ≥ k" có tác dụng | **Chưa làm** | |
| 3b | Bảng so sánh $q=3$ / $q=32$ | **Chưa làm** | |
| 4 | s07-07 lọc lại trên bản ghi | **Đã làm, khá** | Câu "S4 gồm cả lương dưới 80 (bản ghi 7, 10)…" rõ ràng. Chưa có phản ví dụ nên bước lọc vẫn không loại ai. |
| 5 | Băm: luật dừng trước; ghi đủ $h$, sức chứa, bit đầu; tên thùng; đổi "Quy ước:" | **Làm phần lớn** | Thứ tự đúng theo listing `s03-05`; thùng có tên A–E. **Nhãn "Quy ước:" vẫn còn** ở s07-01 và s07-04, trong khi danh sách nhãn được phép (`storyboard-chung` §2) không có nhãn này. |
| 6 | Lời giải B+-Tree và băm hiện dần | **Không làm** | Điều phối viên quyết định chỉ s07-09b là ▶. Đây là ràng buộc P7, không phải sơ suất. Xem mục 3.4. |
| 7 | s07-00 không hứa "kiểm bất biến sau mỗi bước" mà không làm | **Đã giải quyết** bằng cách bỏ lời hứa | Cột "Kiểm" trên từng trang lời giải chưa thêm. |
| 8 | Mô tả hình | **Đã làm** | Bốn hình có số. Tuy vậy, các trang vẫn chỉ có trạng thái cuối, chưa có dải trạng thái trung gian (mục 3.1). |
| 9 | Bố cục chồng lớp s07-09b, dải "dòng ra của heap", tên đầy đủ | **Làm một phần** | Đã có gạch ngang và dải "xuất". Chưa có dải dòng ra theo nhóm. Chỗ đặt các cây heap vẽ lại chưa định, trong khi fragment chỉ được thêm, không được xóa. Hình vẫn dùng chữ d, c, b. |
| 10 | s07-08: nói việc của từng phép heap | **Đã làm** | |
| 11 | Listing: "H khác rỗng" ở vòng trong | **Đã làm** | Con trỏ vị trí không vẽ riêng, nhưng gạch ngang thay được. |
| 12 | s07-03: kết quả tách | **Đã làm** | |
| 13 | s07-10: cột "Chỗ dễ sai" | **Chưa làm** | |

---

## 3. Còn cần sửa (theo mức ưu tiên)

### 3.1. Ưu tiên 1: những chỗ sinh viên chưa kể lại được

1. **s07-09: lý do cải tiến phải đứng trước ý tưởng và phải có cơ chế.** Đưa dòng so sánh lên ngay dưới tiêu đề, trước "Lời giải:", và viết lại cho gọn để giữ trần 40:
   - "TRỘN-LẦN-LƯỢT so lại danh sách đầu ở cả $q-1$ lần trộn; $q=32$: ≈ 16,5 $T$ phép so."
   - "Lời giải: trộn một lượt bằng cấu trúc heap; mỗi phần tử qua heap đúng một lần."

   Bỏ $O(T\log(q+1))$ khỏi trang này, vì s07-09b đã có công thức đó.

2. **s07-09b: cho thấy "đếm ≥ k" có tác dụng và đếm đúng bằng số danh sách.** s07-09b đã ở 28/30 từ, nên đặt hai ý này thành **nhãn hình** (nhãn ≤ 5 âm tiết không tính vào số đếm):
   - Lớp 4, cạnh dải "xuất": nhãn "k = 3: không xuất".
   - Dưới mỗi nhóm trong dải dòng ra (đề xuất 7): ngoặc kèm nhãn "2 danh sách".

3. **s07-09b: viết đủ vế duy trì của bất biến** ở dòng lượt 5: "lấy từ danh sách ℓ thì đẩy phần tử kế của ℓ; đỉnh là nhỏ nhất trong mọi phần còn lại, nên $u$ ra liền nhau." Bù số từ bằng cách rút chú giải công thức thành "(1) VUN-HEAP · (2) $T$ lần lấy, đẩy", rồi thêm dòng thay số "$T=6$: 6 LẤY-ĐỈNH, 3 ĐẨY-VÀO". Như vậy sinh viên đếm được trên hình.

4. **s07-07: dòng chi phí cần giả thiết và kết luận.** Viết: "bitmap nằm trong bộ nhớ, nên VÀ không đọc khối nào. Bản ghi 2, 9 ở khối 1, 3, đọc rời: $2(\tB{4}+\tA{0{,}1})=8{,}2$ ms > $\tB{4}+4\cdot\tA{0{,}1}=4{,}4$ ms của quét." Thêm "**Kết luận:** bảng 4 khối thì quét rẻ hơn." Câu kết luận này nối thẳng sang giao điểm $m=6$ của hình s06-01.

5. **s07-07: phản ví dụ cho bước lọc.** Thêm một hàng bảng "VÀ(Comp. Sci., S4) | `000000100010`", tức bản ghi 7 và 11, cùng dòng "lọc lại: bỏ 7 (Katz, 75)". Số trong bảng không tính, nên chỉ tốn khoảng 6 từ. Nếu vượt trần 40, rút dòng chi phí.

6. **s07-02: không cho xem đáp án lần chèn 31 trước khi giảng nó, và đưa đủ cây trung gian.** Hiện s07-02 đã có hình cây cuối (gốc [19]) trước khi s07-02b giảng lần chèn 31. Đề xuất đổi hình `recit-bplus-a-slide.svg` thành **một dải ba cây nhỏ**, phần mới viền đậm kèm nhãn "chép":
   - sau 7: gốc [5]; lá [2, 3], [5, 7];
   - sau 17: gốc [5 | 11]; lá [2, 3], [5, 7], [11, 17];
   - sau 23: gốc [5 | 11 | 19]; lá [2, 3], [5, 7], [11, 17], [19, 23, 29] (29 đã chèn, lá đầy, chờ 31).

   Hàng 31 trong bảng ghi "xem trang sau". Cây cuối chỉ xuất hiện ở s07-02b. Cách này đáp đúng yêu cầu (a) "ghi cây sau mỗi lần tách".

### 3.2. Ưu tiên 2: trực quan hóa

7. **s07-09b: bố cục cố định cho chồng lớp.**
   - *Trái:* ba hàng danh sách. Viết đủ "data", "clean", "base" (mỗi tên một âm tiết) thay cho d, c, b, vì "b" dễ lẫn với thùng B của bài trước. Phần tử đã lấy bị gạch ở lớp của lượt lấy nó.
   - *Giữa:* bốn ô cố định từ trái sang phải, nhãn "sau VUN-HEAP", "u = 1 xong", "u = 2 xong", "rỗng". Mỗi lớp điền một ô bằng một cây nhỏ, nên lớp sau không đè lên lớp trước.
   - *Dưới:* **dải dòng ra của heap** lớn dần theo lớp: "1 data · 1 clean | 2 data · 2 base | 3 clean · 3 base", mỗi nhóm có ngoặc "đếm 2". Dải "xuất" đặt ngay bên dưới.

   Dải dòng ra là hình giúp sinh viên thấy cốt lõi của thuật toán: heap nhả mọi phần tử theo thứ tự tăng, việc còn lại chỉ là đếm các nhóm giống nhau.

8. **s07-02b: phân biệt chép và chuyển trên hình.** Tô nền 29 ở *hai* chỗ, ở lá và ở nút [29], kèm nhãn "chép". Tô 19 ở *một* chỗ, ở gốc mới, và đặt ô trống viền đứt ở vị trí cũ của nó trong nút tạm, kèm nhãn "chuyển". Bên lề ghi chuỗi lời gọi có đánh số: 1 TÁCH-LÁ · 2 CHÈN-VÀO-CHA · 3 TÁCH-NÚT-TRONG · 4 CHÈN-VÀO-CHA · 5 TẠO-GỐC-MỚI, khớp listing s02-10, s02-11 và khớp cách gọi tên ở s07-03.

9. **s07-03: tô phần đổi trên cây cuối.** Viền đậm lá [9, 10] kèm nhãn "lá mới"; 9 ở nút cha kèm nhãn "chép 9"; 9 và 8 trong lá kèm nhãn "(b)", "(d)". Không tô thì cây cuối trông như một cây bất kỳ.

10. **s07-05: cho thấy bước thử lại và trường hợp tách ra thùng rỗng.** Ô hàng 17 ghi "A(00) rỗng sau tách; thử lại, 17 vào A". Ở s07-05b, thêm vào hình một nhãn tại D(011): "$g_D=3$, đầy: khóa kế vào 011 phải nối tràn". Nhãn này cho sinh viên thấy luật dừng sẽ chạy ở đâu mà không cần thêm dữ liệu ngoài đề.

11. **s07-05b: hình cho 4 mục còn 2.** Trong hình cuối, vẽ mũi tên của mục 110, 111 chuyển sang E bằng nét đứt, kèm nhãn "4 mục còn 2". Viết thêm dạng tổng quát cạnh dòng thay số: "mục trỏ tới thùng $j$: $2^{g-g_j}$". Như vậy s07-10 chỉ nhắc lại chứ không giới thiệu công thức lần đầu.

### 3.3. Ưu tiên 3: văn phong và tính nhất quán

12. **s07-01, s07-04:** đổi "Quy ước:" thành "Giả thiết:", theo danh sách nhãn được phép.
13. **s07-08:** "$T=6$" chưa được định nghĩa trên trang. Ghi "$T=6$ (tổng độ dài)". Nếu còn chỗ dưới trần 60, thêm vế đầu ra: "xuất định danh có trong ≥ $k$ danh sách, theo thứ tự tăng".
14. **s07-10, hàng 12.13:** "S4 chứa mọi lương từ 80" là tính chất bao phủ, không phải bất biến do một thủ tục giữ. Hoặc đổi tên cột thành "Tính chất được kiểm", hoặc thêm một cột hẹp "Chỗ dễ sai": chép hay chuyển; chỉ nhân đôi khi $g_j=g$; S4 rộng hơn điều kiện; $u$ ra liền nhau. Nếu thêm cột thì phải rút cột "Bước chạy tay" để giữ trần 60.
15. **s07-00:** thêm vào dòng dẫn chữ "thuật toán mới" cho bài 4, ví dụ "…và một thuật toán mới: trộn bằng cấu trúc heap". Cách này báo trước cho sinh viên rằng bài 12.15 không chỉ là luyện lại.

### 3.4. Về chuyện hiện dần trên các trang lời giải (s07-02 tới s07-07)

Tôi giữ quan điểm của lần trước. Ở buổi luyện tập, sinh viên cần đoán trước khóa nào lên, thùng nào tách, rồi mới xem đáp án. Bảng hiện trọn một lần làm mất bước đoán đó. Quyết định của điều phối viên ràng buộc việc này, nên đề xuất ở đây là **xin tác giả một ngoại lệ P7 riêng cho trang lời giải của recitation**, mỗi hàng bảng là một `<tr class="fragment">`. Nếu không được, việc tách s07-02 thành dải cây trung gian (đề xuất 6) cũng giảm được phần lớn tác hại.

---

## 4. Kiểm trình tự NT-DSFA-14

Mạch 7 là "bài tập cuối mạch" (bước 10) của cả bài. Ba bài 12.9, 12.11, 12.13 chỉ gọi lại thủ tục của mạch 2, 3, 5, nên không cần đi đủ vòng. Với các bài này, trình tự hợp lý là: đề → nhắc lại → lời giải → kiểm. **K-TRONG-Q là thuật toán phụ mới**, cải tiến TRỘN-LẦN-LƯỢT, nên phải đi vòng rút gọn: ý tưởng, mã giả, độ phức tạp, kèm lý do cải tiến.

| Bước | K-TRONG-Q (s07-08 tới s07-09b) | Ba bài còn lại |
|---|---|---|
| Bài toán, ví dụ | Có ở s07-08. **Lệch nhẹ:** $T$ không định nghĩa, không ghi đầu ra | Có ở s07-01, s07-04, s07-06 |
| Ứng dụng | Không bắt buộc ở vòng rút gọn | — |
| Lý do cải tiến (lặp lại từ ý tưởng) | **Lệch:** dòng "≈ 16,5 $T$" đứng *sau* listing và không nói cơ chế (mục 3.1, đề xuất 1) | — |
| Ý tưởng | Có, một câu ở s07-09 | Có ở dòng "Nhắc lại:" (s07-02) và "Quy ước:" (s07-04) |
| Mã giả và chạy tay ngay sau | Đạt: listing 11 dòng, chạy tay 5 fragment theo tên thủ tục ngay trang sau | **Lệch:** chạy tay tĩnh (mục 3.4). s07-02b không gọi tên CHÈN-VÀO-CHA |
| Hình hiện dần | Có chồng lớp. **Lệch nhẹ:** chỗ đặt các cây heap chưa định | **Lệch:** hình chỉ có trạng thái cuối. s07-02 cho xem cây cuối trước khi s07-02b giảng lần chèn 31 |
| Cài đặt | Không bắt buộc | — |
| Đánh giá | Có bất biến và chi phí. **Lệch:** thiếu vế duy trì và hệ quả "đếm đúng"; chưa thay số vào ví dụ. Bộ nhớ ($q$ phần tử trong heap) và thời gian đọc $q\,t_S+\sum b_i t_T$ của MĐ 12.41 không có; vòng rút gọn cho phép bỏ, nhưng một dòng bộ nhớ là rẻ | s07-10 tổng kết. Dòng chi phí ở s07-07 thiếu kết luận |
| Bài tập cuối mạch | s07-10 | s07-10 |

---

## 5. Tóm tắt

Bản sửa đã xử lý lỗi lớn nhất của lần trước: storyboard giờ ghi mặt trang cho mọi trang, mọi số đều kiểm được và khớp lời giải tự tính. Phần băm (luật dừng đứng trước) và phần bitmap (bước lọc lại) đã đúng logic.

Những chỗ còn yếu:
- Lý do cải tiến của K-TRONG-Q.
- Ví dụ không cho thấy "đếm ≥ k" hay bước lọc có tác dụng.
- Hình chỉ có trạng thái cuối, nên các bước trung gian không trực quan.
- Nhãn "Quy ước:" vẫn còn.

Sáu đề xuất có lợi nhất cho sinh viên:
1. s07-09: lý do "so lại danh sách đầu ở cả $q-1$ lần trộn" đứng trước listing.
2. s07-09b: dải dòng ra của heap và nhãn "k = 3: không xuất".
3. s07-02: dải cây trung gian, dời cây cuối sang s07-02b.
4. s07-02b: tô chép và chuyển.
5. s07-07: kết luận của dòng chi phí và phản ví dụ Katz.
6. s07-01, s07-04: đổi "Quy ước:" thành "Giả thiết:".

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
