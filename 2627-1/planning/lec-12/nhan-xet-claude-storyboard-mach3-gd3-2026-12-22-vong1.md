# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Băm tĩnh và băm mở rộng", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `008bc55` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Băm tĩnh và băm mở rộng", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 3: Băm tĩnh và băm mở rộng (Bài 12)

## Kể lại như sinh viên

*Phần này chỉ dựa vào mục "Mặt trang" và hình dự kiến của `s03-00` … `s03-11`.*

### 1. Ý đồ của phần này

Với truy vấn điểm, B+-Tree phải đọc $h_i+1$ khối. Băm tính thẳng ra thùng chứa khóa nên chỉ đọc 1 khối, miễn là thùng chưa tràn (`s03-01`). Băm tĩnh có số thùng cố định. Bảng càng lớn thì chuỗi tràn càng dài, tới 9 khối (`s03-02`). Muốn đổi số thùng thì phải băm lại cả tệp. Băm mở rộng tránh việc đó: thùng nào đầy thì dùng thêm một bit để tách riêng thùng đó (`s03-03`). Mạch kết thúc ở giới hạn chung của cả hai cách băm: với truy vấn khoảng, băm phải đọc mọi thùng (52 ms), chậm hơn quét cả bảng (44 ms), nên truy vấn khoảng vẫn dùng B+-Tree (`s03-10`).

Có hai chỗ chưa kể được:
- Vì sao băm lại cả tệp là đắt. `s03-03` chỉ ghi "$2\cdot400$ lần truyền", không đổi ra ms và không đặt cạnh chi phí tách một thùng. Một sinh viên có thể tự tính 800 · 0,1 = 80 ms rồi nghĩ "cũng không đắt lắm". **Không rút ra được từ trang chiếu (`s03-03`).**
- Con số "chuỗi 9 khối" từ đâu ra. **Không rút ra được từ trang chiếu (`s03-02`).**

### 2. Từng phương pháp

**Băm tĩnh** (`s03-01`, `s03-02`)
- *Ý tưởng:* dùng hàm $h$ tính ra số thùng của khóa rồi đọc đúng thùng đó.
- *Các bước:*
  - Tra cứu: tính $h(v)$, đọc thùng, đi hết chuỗi tràn và lấy mọi bản ghi khớp.
  - Chèn: tính $h(v)$, đi tới khối cuối của chuỗi. Khối cuối còn chỗ thì đặt vào đó, hết chỗ thì nối thêm một thùng tràn.
- *Vì sao giải được vấn đề:* khi không tràn, chỉ đọc 1 khối thay cho 5 khối.
- *Khác B+-Tree ở đâu:* không đi từ gốc xuống lá. Cái giá phải trả: số thùng cố định và thùng có thể tràn.
- **Chỗ chưa kể được:**
  - Vì sao thùng 5 tràn trong khi thùng 4 rỗng, tức hàm băm phân phối lệch. Hình chỉ ghi "thùng 4 rỗng" mà không gọi tên hiện tượng. **Không rút ra được từ trang chiếu (`s03-02`).**
  - Trường hợp xấu nhất và trung bình của băm tĩnh. **Không rút ra được từ trang chiếu (`s03-02`).**

**Băm mở rộng** (`s03-03` … `s03-07`)
- *Ý tưởng:* chọn thùng bằng $g$ bit đầu của giá trị băm. Thùng nào tràn thì dùng thêm một bit để chia đôi riêng thùng đó.
- *Các bước,* kể theo listing `s03-05`:
  1. Lấy $g$ bit đầu, tra bảng ra thùng.
  2. Thùng còn chỗ thì chèn vào rồi dừng.
  3. Nếu mọi bản ghi trong thùng cùng giá trị băm với bản ghi mới, hoặc $g_j=32$, thì nối thùng tràn rồi dừng.
  4. Nếu độ sâu của thùng bằng độ sâu của bảng thì nhân đôi bảng: mỗi mục thành hai mục cùng trỏ thùng cũ.
  5. Tách thùng: tạo thùng mới, nửa sau các mục đang trỏ thùng cũ chuyển sang thùng mới, bản ghi có bit thứ $\beta$ bằng 1 sang thùng mới.
  6. Thử lại từ bước 1.
- *Vì sao giải được vấn đề:* mỗi lần chỉ tách một thùng, không băm lại cả tệp.
- *Khác băm tĩnh ở đâu:* số thùng tăng dần, bảng địa chỉ nằm trong bộ nhớ, nhân đôi bảng chỉ là chép con trỏ.
- **Chỗ chưa kể được:**
  - Vì sao chỉ nhân đôi khi $g_j=g$. Lý do là khi đó chỉ một mục trỏ tới thùng, không có "nửa sau" để chuyển sang thùng mới. Lý do này nằm ở (I2), mà (I2) mãi tới `s03-09` mới xuất hiện. **Không rút ra được từ trang chiếu (`s03-04`, `s03-05`).**
  - Số 32 ở đâu ra (độ dài giá trị băm), và vì sao các bản ghi cùng giá trị băm thì phải nối thùng tràn (thêm bit nào cũng không tách được chúng). **Không rút ra được từ trang chiếu (`s03-05`).**
  - Vòng "lặp … thử lại" có chắc dừng không. **Không rút ra được từ trang chiếu (`s03-05`, `s03-09`).**
  - Các mục trỏ tới cùng một thùng nằm liền nhau. Listing `s03-05` dùng điều này nhưng tới `s03-09` mới nói.

**TRA-BẢNG** (`s03-04`): lấy $g$ bit đầu làm chỉ số rồi trả về thùng của mục đó. Kể lại được.

### 3. Từng công thức chính

| Công thức | Kể lại bằng lời | Trang |
|---|---|---|
| $(1+c)(t_S+t_T)$ | đọc thùng chính cộng $c$ thùng tràn, mỗi khối một lần định vị và một lần truyền. Kể lại được nhờ mạch 2 đã quen $(h_i+1)(t_S+t_T)$ | `s03-02` |
| $n_B=400\cdot1{,}2=480$ | 400 là số khối của `takes`, nhưng **1,2 là gì thì không rút ra được từ trang chiếu**: hệ số dự phòng $d$ và công thức $n_B=(n_r/f_r)(1+d)$ không có trên trang | `s03-02` |
| $10\,000/480\approx20{,}8<25$ | **không rút ra được từ trang chiếu**: trang không nói đây là số bản ghi kỳ vọng mỗi thùng khi băm đều, cũng không nói 25 là sức chứa $f_r$ của một thùng | `s03-02` |
| "$2\cdot400$ lần truyền" | đọc và ghi mọi khối. Kể lại được, nhưng không biết đem so với gì | `s03-03` |
| $2^{g}$ mục; $2^{g-g_j}$ mục trỏ tới $j$ | mỗi bit $g$ hơn $g_j$ làm số mục trỏ tới thùng nhân đôi, minh họa bằng [Mozart]: 1, 2, 4 mục. Kể lại được | `s03-04`, `s03-09` |
| Bảng `Thủ tục \| Khối đọc, ghi \| Trong bộ nhớ` | mỗi thủ tục tốn bao nhiêu khối. Kể lại được. Chi phí của **cả một lần chèn**, gồm tốt nhất, xấu nhất và số lần thử lại, thì **không rút ra được từ trang chiếu** | `s03-10` |
| $4+480\cdot0{,}1=52>44$ ms | 4 là một lần định vị, $480\cdot0{,}1$ là truyền 480 thùng. **Giả thiết "480 thùng nằm liền nhau" và việc 44 ms là chi phí quét `takes` đều không rút ra được từ trang chiếu**. Câu "không có thùng kế theo thứ tự khóa" chỉ nằm ở mục Mục đích, không có trên mặt trang | `s03-10` |

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 3 là bước 9 (cải tiến) của bài toán 1. Theo đầu mạch, băm tĩnh đi vòng rút gọn còn băm mở rộng đi vòng đủ.

| # | Bước | Trang | Đúng/lệch | Ghi chú |
|---|---|---|---|---|
| 1 | Băm tĩnh: ý tưởng, mã giả | `s03-01` | đúng | |
| 2 | Băm tĩnh: chạy tay ngay sau mã giả, có fragment | `s03-02` | đúng | |
| 3 | Băm tĩnh: độ phức tạp | `s03-02` lượt 5 | **lệch** | chỉ có $(1+c)$ và thay số. Thiếu xấu nhất ($\lceil n_r/f_r\rceil$ khối, MĐ 12.25(b)) và trung bình ($f_r/(1+d)$ bản ghi mỗi thùng, MĐ 12.25(c)). Vòng rút gọn vẫn phải có độ phức tạp đủ ba trường hợp |
| 4 | Băm mở rộng: giới hạn của băm tĩnh dẫn tới ý tưởng | `s03-02` cuối, `s03-03` | lệch nhẹ | giới hạn bị chẻ ra hai trang và thiếu phép so sánh then chốt "băm lại cả tệp so với tách một thùng" |
| 5 | Băm mở rộng: ví dụ trước mã giả | `s03-03`, `s03-04` | **lệch** | `s03-03` đã chạy một lượt chèn đủ (Mozart: nhân đôi $g$ 0→1 rồi tách) khi chưa có mã giả. Hình `s03-04` vẽ trạng thái "$g=2$ sau nhân đôi" khi NHÂN-ĐÔI-BẢNG chưa được định nghĩa: sinh viên gặp kết quả trước khi gặp thủ tục |
| 6 | Mã giả đủ bước, hàm con có tên | `s03-04`, `s03-05` | đúng phần lớn | TRA-BẢNG định nghĩa một lần rồi gọi lại. Thiếu thủ tục tra cứu đầy đủ (TRA-BẢNG, đọc thùng, đi chuỗi tràn); `s03-10` tính chi phí tra cứu mà không có listing tương ứng |
| 7 | Chạy tay ngay sau mã giả, hiện dần | `s03-06`, `s03-07` | đúng | trường hợp tách thùng có 4 mục (Kim) chỉ nằm trong ghi chú diễn giả |
| 8 | Cài đặt | `s03-08` | đúng thứ tự, có phụ thuộc ngược | dòng `bang.index(j)` và "nửa sau sang $z$" đúng nhờ (I2), mà (I2) tới `s03-09` mới có. Thiếu điểm "chuỗi tràn đi theo bản ghi khi tách" |
| 9a | Đánh giá: bất biến **và cách giữ** | `s03-09` | **lệch** | mặt trang chỉ phát biểu (I1)–(I3). Thủ tục nào giữ bất biến nào chỉ có trong hình. Thiếu điều kiện dừng. (I3) bị cắt mất vế "có chuỗi tràn thì thùng đầy và mọi bản ghi cùng giá trị băm", mà vế này là căn cứ cho dòng "chuỗi tràn đi theo bản ghi" của TÁCH-THÙNG |
| 9b | Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | `s03-10` | **lệch** | chỉ có chi phí từng thủ tục. Chưa có chi phí một lần chèn trong trường hợp tốt nhất và xấu nhất (nhiều lần thử lại), tra cứu khi có chuỗi tràn ($1+c$), hay bộ nhớ $2^g$ con trỏ |
| 10 | Cải tiến lặp lại | — | lệch nhẹ | mạch kết bằng giới hạn với truy vấn khoảng, đúng chức năng nối sang mạch 4. Có thể thêm một dòng trỏ tới băm tuyến tính (Đọc thêm của ghi chú) |
| 11 | Ứng dụng thực tế | — | thiếu | không trang nào của mạch nói vai trò của băm trong hệ thật. Ghi chú §1.3 có: "phần lớn hệ dùng chỉ mục băm cho bộ nhớ, không cho đĩa, vì truy vấn khoảng" (DSC §24.5) |
| 12 | Bài tập cuối mạch | `s03-11` | lệch về nội dung | Bài tập 12.3 chỉ nói về băm tĩnh. Băm mở rộng, cải tiến chính của mạch, không có bài tập cuối mạch. Ghi chú có sẵn hai câu tự kiểm tra rất hợp (bỏ NHÂN-ĐÔI-BẢNG; chèn Music) |
| — | Nhất quán với `storyboard-chung.md` | | **lệch** | mục 4 của phần chung ghi "`s03-10`: bốn ý của chứng minh theo tên thủ tục", nhưng mặt trang `s03-10` không có nội dung đó, và `s03-09` cũng không |

---

## Đề xuất sửa, xếp theo mức ưu tiên

### A. Lấp các chỗ "không rút ra được"

**A1. `s03-04`: nói rõ $g_j$ dùng để làm gì, trước khi có listing.** Thêm một dòng "Trực quan.":
> "Trực quan. $\tD{g_j}<\tC{g}$: thùng có từ 2 mục trở lên, tách được mà không đụng tới bảng. $\tD{g_j}=\tC{g}$: thùng chỉ có 1 mục, phải nhân đôi bảng trước."

Việc của sinh viên ("đếm số mục trỏ tới mỗi thùng") nên kết bằng một con số hiện trên hình: dưới [Mozart] ghi "2 mục", dưới [Srinivasan, Wu] ghi "2 mục". Thêm vào định nghĩa: "$h$ cho giá trị 32 bit." Câu "số bit đầu chung …" nếu cần chỗ thì chuyển sang ghi chú diễn giả như phương án dự phòng đã nêu, vì dòng mới quan trọng hơn.

Về hình: thay `extendable-hash-depths-slide.svg` (trạng thái $g=2$ giữa lần chèn Einstein) bằng trạng thái cuối của `s03-03` ($g=1$), hoặc giữ hình cũ và thêm chú thích "trạng thái giữa lần chèn Einstein, xem `s03-06`". Như vậy sinh viên không gặp phép nhân đôi trước khi gặp thủ tục.

**A2. `s03-05`: gắn lý do vào luật dừng.** Đổi chú thích thành `▷ kiểm luật dừng: cùng giá trị băm thì thêm bit không tách được`. Ngay dưới listing, thêm một dòng: "Mỗi lần *thử lại*, $g_j$ của thùng chứa $v$ tăng 1; tới 32 thì luật dừng chặn." Dòng này trả lời câu hỏi "vòng lặp có dừng không".

**A3. `s03-02`: giải nghĩa từng số, đưa độ phức tạp đủ ba trường hợp.** Trang đã chạm trần 30, nên đề xuất tách thành `s03-02b` "Chi phí băm tĩnh". Storyboard đã dự trù phương án này: phần giảng 65 trang, cần báo tác giả.
- `s03-02` giữ hình chạy tay. Dưới mỗi mã ghi tổng chữ số, ví dụ "45565 (25)", để sinh viên tự kiểm $h$. Thêm nhãn "lệch: thùng 4 rỗng, thùng 5 tràn" ở lượt 2.
- `s03-02b` gồm:
  - công thức $\underbrace{(1+c)}_{(1)}(\tB{t_S}+\tA{t_T})$;
  - ba dòng: **tốt nhất** 1 khối, 4,1 ms; **xấu nhất** mọi khóa vào một thùng, $\lceil n_r/f_r\rceil$ khối; **trung bình** (băm đều) $f_r/(1+d)$ bản ghi mỗi thùng;
  - dòng thay số `takes`: "$n_B=(n_r/f_r)(1+d)=400\cdot1{,}2=480$; mỗi thùng kỳ vọng $20{,}8$ bản ghi, $<f_r=25$".
- **Hình đề xuất** cho `s03-02b`: hai cột khối cạnh nhau, cùng tỉ lệ.
  - Cột trái "10 000 bản ghi": 1 khối, 25 ô, tô 21 ô, nhãn "20,8 / 25".
  - Cột phải "100 000 bản ghi, vẫn 480 thùng": chuỗi 9 khối xếp dọc, nhãn "208,3 bản ghi, 9 khối".
  - Bên cạnh vạch mốc "B+-Tree: 5 khối". Sinh viên thấy ngay băm tĩnh trên bảng đã lớn đọc nhiều khối hơn B+-Tree.
  - Con số 9 khối = $\lceil208{,}3/25\rceil$ nên ghi trên hình.

**A4. `s03-03`: đặt hai chi phí cạnh nhau.** Câu "$2\cdot400$ lần truyền" đứng một mình không cho thấy vì sao đắt. Đề xuất **hình hai nửa**:
- Nửa trái "Băm lại cả tệp": 400 khối cũ, mũi tên tỏa sang dãy thùng mới, nhãn "đọc 400 + ghi 400 khối".
- Nửa phải "Tách một thùng": một thùng đầy thành hai thùng, nhãn "ghi 2 khối".

Hình hiện có (ba lần chèn đầu) đặt dưới, làm ví dụ cho nửa phải. Thêm vào hình **dải chú giải bảy khoa và bốn bit đầu** (Biology 0010 … Physics 1001), bit đầu tách ra bằng khoảng trắng: `1 111`. Dùng lại dải này ở `s03-04` … `s03-07`, để ở mỗi bước sinh viên tự đọc được tiền tố. Ghi rõ "Srinivasan (Comp. Sci., 1111)" thay cho "Srinivasan 1111", và thêm một câu "Băm theo khoa (`dept_name`), không theo mã như `s03-02`". Nếu không, sinh viên sẽ hỏi vì sao đổi khóa, và sẽ không hiểu vì sao Brandt phải vào thùng tràn ở `s03-07`.

**A5. `s03-09`: viết cách giữ bất biến lên mặt trang.** Thay câu "Trực quan" đơn lẻ bằng bảng `Thủ tục | (I1) | (I2) | (I3)`, mỗi ô vài chữ:

| Thủ tục | (I1) | (I2) | (I3) |
|---|---|---|---|
| chèn khi còn chỗ, luật dừng | không đổi | không đổi | $v$ mang tiền tố của $j$; tràn chỉ khi cùng giá trị băm |
| NHÂN-ĐÔI-BẢNG | $g$ tăng | mỗi mục thành hai mục liền nhau | không bản ghi nào dời |
| TÁCH-THÙNG | $\beta\le g$ | khối mục chia đôi theo bit $\beta$ | bản ghi theo bit $\beta$; chuỗi tràn đi theo |

Thêm một dòng **phản ví dụ** từ câu tự kiểm tra 1 của ghi chú: "Bỏ NHÂN-ĐÔI-BẢNG ở lần chèn Einstein: không mục nào trỏ tới [Wu], tra Wu báo không có." Dòng này cho sinh viên thấy bất biến dùng để làm gì. Hình: dùng **lần chèn Kim** (đang chỉ ở ghi chú diễn giả) làm ô "TÁCH-THÙNG". Bốn mục 000–011 trỏ [Mozart, Crick] tách thành 00x giữ [Mozart, Crick] và 01x trỏ thùng mới. Đây là trường hợp duy nhất trong ví dụ mà "nửa sau" có nhiều hơn một mục, nên nó minh họa đúng dòng thứ hai của TÁCH-THÙNG. Cuối cùng, sửa `storyboard-chung.md` mục 4 cho khớp: chứng minh nằm ở `s03-09`.

**A6. `s03-10`: tách hai ví dụ, nêu rõ lý do và giả thiết.**
- Dòng truy vấn khoảng chia hai câu:
  - "Trên 8 thùng của `s03-02`: 10101, 12121, 15151 cùng trong khoảng nhưng vào thùng 3, 7, 5; không có thùng kế theo thứ tự khóa."
  - "Trên `takes`, 480 thùng liền nhau: 1 định vị + 480 truyền = $\tB{4}+480\cdot\tA{0{,}1}=52$ ms, hơn 44 ms của quét cả bảng."
- Hình nhỏ (nếu đủ chỗ): trục số 10 000–20 000 có ba mã, mũi tên tỏa về thùng 3, 7, 5. Bên dưới, ba mã đó nằm kề nhau trên chuỗi lá B+-Tree.
- Thêm hai dòng đánh giá:
  - "Chèn tốt nhất: 1 đọc, 1 ghi. Xấu hơn: mỗi lần *thử lại* thêm 1 đọc và 2 ghi." Ví dụ chèn Music từ câu tự kiểm tra 2: tách, nhân đôi, tách, tổng 3 đọc, 5 ghi. Đây là số tôi đếm theo bảng chi phí của TL 12.28, nhờ tác giả kiểm lại.
  - "Tra cứu: 1 thùng; có chuỗi tràn thì $1+c$. Bộ nhớ: $2^{g}$ con trỏ."
- Thêm vào dòng "Kết luận:" vai trò trong hệ thật: "phần lớn hệ dùng băm cho chỉ mục trong bộ nhớ, B+-Tree cho đĩa (`s01-10`)."
- Trang có bảng cộng hình có thể vượt trần. Khi đó tách truy vấn khoảng thành trang riêng; cần tác giả quyết.

### B. Tăng độ trực quan của phần chạy tay

**B1. `s03-06`: bố cục hình.** Sáu hàng trạng thái chồng dọc trên 720 px thì mỗi hàng chỉ còn khoảng 90 px, trong khi hàng $g=3$ có 8 mục. Đề xuất:
- Chia hai cột: Einstein (lượt 1–3) bên trái, El Said và Gold (lượt 4–6) bên phải.
- Mỗi hàng gồm:
  - bên trái: bit của bản ghi mới, **bit đang dùng đóng khung**, ví dụ `1 0 | 0 1`;
  - cột mục, có nhãn $g$ màu term-c;
  - các thùng, mỗi thùng có huy hiệu $g_j$ màu term-d và số mũi tên tới nó;
  - phần đổi viền đậm.
- Hiện tại trang có $g$, $g_j$ trong hình mà chưa dùng `\tC`, `\tD`. Nên dùng, để màu khớp với `s03-04` và `s03-09` (NT32).
- Trước lượt 5, thêm một dòng hỏi trên hình: "Gold vào 10: nhân đôi hay chỉ tách?". Câu hỏi này khớp "Việc của sinh viên" và chuẩn bị cho câu hỏi ở `s03-07`.

**B2. `s03-07`, lượt 4.** Thêm nhãn "Brandt, Katz, Srinivasan: cùng Comp. Sci., cùng giá trị băm". Như vậy luật dừng có lý do ngay trên hình. Kết hình bằng một dòng đếm "8 mục, 6 thùng" để `s03-09` dùng lại.

**B3. `s03-03`.** Hình ba lần chèn đầu nên ghi tên bước bằng chữ mờ (nhân đôi, tách) và kèm câu "lượt đầy đủ đầu tiên của thủ tục ở `s03-05`". Khi tới `s03-05`, sinh viên nhận ra mình đã thấy thủ tục chạy một lần rồi.

### C. Cài đặt, bài tập, chi tiết

- **`s03-08`:**
  - Thêm hàng `chuỗi tràn khi tách | đi theo bản ghi: Z["tran"], B["tran"]`.
  - Ở hàng "mục trỏ tới $j$" ghi thêm "đúng nhờ các mục của $j$ liền nhau, (I2) ở `s03-09`".
  - Có thể thêm hàng `vòng thử lại | while True; thoát khi chèn được hay luật dừng`.
- **`s03-11`:** thêm câu tự kiểm tra 1 hoặc 2 của ghi chú làm bài thứ hai về băm mở rộng. Trang đề bài có trần 60 nên còn chỗ.
- **`s03-02`, `s03-10`:** $t_S$, $t_T$ đang được tô màu trên trang không có biểu diễn thứ hai của thời gian. Bỏ màu, hoặc thêm hình như đề xuất A3 và A6 (NT32).
- **`s03-01`:** in đậm "**cố định**" trong định nghĩa. Đây là mầm của giới hạn mà `s03-02` và `s03-03` khai thác.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
