# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Băm tĩnh và băm mở rộng", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach3-gd3-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Băm tĩnh và băm mở rộng", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc xong storyboard mạch 3, nhận xét trước, phần chung và §3 của ghi chú. Báo cáo ở dưới.

# Rà soát lần 3: storyboard mạch 3 "Băm tĩnh và băm mở rộng" (Bài 12)

Mã trang viết gọn: `s03-02` là `lec12-s03-02`.

**Tóm tắt.** Bản v3 đã làm gần hết tám nhóm đề xuất D1–D8. Mạch giờ có đủ chuỗi lý do: 5 khối, rồi 1 khối, rồi "lệch", rồi chuỗi 9 khối, rồi 800 ≫ 3, rồi tách một thùng, cuối cùng là 52 ms. Phần chạy tay băm mở rộng (`s03-04` … `s03-07`) đã kể lại được từng bước. Còn năm chỗ sinh viên chưa tự kể lại được:

- $d$, 400, 1,2 và đơn vị "khối" của số 9 ở `s03-02`;
- 2 và 400 trong "2·400" ở `s03-03`;
- câu "số bit đầu chung" ở `s03-04` mơ hồ, và hiểu sát chữ thì sai với thùng chỉ có một bản ghi;
- "cấu trúc hợp lệ" ở `s03-05` được dùng trước khi (I1)–(I3) xuất hiện;
- số 4, số 44 và giả thiết "480 thùng liền nhau" ở `s03-10`.

Có thêm ba chỗ lệch đồng bộ với `storyboard-chung.md`.

---

## Kể lại như sinh viên

*Chỉ dựa vào mục "Mặt trang" và hình dự kiến của `s03-00` … `s03-11`.*

### 1. Ý đồ của phần này

B+-Tree đọc 5 khối cho một truy vấn điểm. Băm tính thẳng ra thùng chứa khóa nên chỉ đọc 1 khối khi thùng không tràn (`s03-01`). Băm tĩnh giữ số thùng cố định. Hàm băm lệch làm thùng 5 tràn trong khi thùng 4 rỗng, và tệp lớn lên 100 000 bản ghi thì chuỗi dài 9 (`s03-02`). Băm lại cả tệp tốn 800, còn tách một thùng chỉ tốn 3, nên băm mở rộng chỉ tách thùng đầy (`s03-03`). Mạch khép lại ở giới hạn chung của băm: không có thùng kế theo thứ tự khóa, nên truy vấn khoảng đọc cả 480 thùng, 52 ms, chậm hơn 44 ms. Kết luận là băm chủ yếu dùng cho chỉ mục trong bộ nhớ (`s03-10`).

Chỗ chưa kể được:

- **Vì sao tệp lớn thì phải băm lại cả tệp.** Trang không nói rằng muốn bớt chuỗi tràn thì phải tăng $n_B$, và đổi số chia "mod 8" làm gần như mọi khóa đổi thùng. Sinh viên có "9" ở `s03-02` và "băm lại cả tệp" ở `s03-03`, nhưng không có mắt xích giữa hai số. **Không rút ra được từ trang chiếu (`s03-02`, `s03-03`).**
- **9 là 9 cái gì, và tệ hơn ai.** Dòng $\lceil208{,}3/25\rceil=9$ không ghi "khối", không so với 5 khối của B+-Tree. **Không rút ra được từ trang chiếu (`s03-02`).**
- **Vì sao 52 > 44 dẫn tới "chỉ mục trong bộ nhớ".** Trang không nói 44 ms là quét cả bảng, cũng không nói hệ trên đĩa vì thế dùng B+-Tree. **Không rút ra được từ trang chiếu (`s03-10`).**

### 2. Từng phương pháp

**Băm tĩnh** (`s03-01`, `s03-02`)

- *Ý tưởng:* hàm $h$ chỉ ra thùng của khóa, nên chỉ đọc thùng đó.
- *Các bước:*
  - Tra: tính $h(v)$, đọc thùng, đi hết chuỗi tràn và lấy mọi bản ghi khớp.
  - Chèn: tính $h(v)$, đi tới khối cuối của chuỗi. Khối cuối còn chỗ thì đặt vào đó, hết chỗ thì nối một thùng tràn mới.
  - Hình chạy tay đủ để kể: tổng chữ số mod 8; 22222 đọc 1 khối; 98345 đọc 2 khối.
- *Vì sao giải được vấn đề:* đọc 1 khối thay cho 5 khối.
- *Khác B+-Tree ở đâu:* không đi từ gốc xuống lá, nhưng thùng có thể tràn.
- **Chưa kể được:**
  - Trang ghi "kỳ vọng $f_r/(1+d)$" ngay cạnh một hình đang **lệch**. Sinh viên không biết con số kỳ vọng cần giả thiết băm đều. Tính theo ví dụ thì 12/8 = 1,5 < 2 mà thùng 5 vẫn tràn, và trang không nói vì sao. **Không rút ra được từ trang chiếu (`s03-02`).**

**TRA-BẢNG** (`s03-04`): lấy $g$ bit đầu của giá trị băm làm chỉ số mục, rồi trả thùng mà mục đó trỏ tới. Lượt tra Wu ("10" của 1010) kể lại trọn vẹn.

**Băm mở rộng** (`s03-03` … `s03-07`)

- *Ý tưởng:* chọn thùng bằng vài bit đầu của giá trị băm. Thùng đầy thì dùng thêm một bit để chia đôi riêng thùng đó.
- *Các bước,* kể theo `s03-05` và hai trang chạy tay:
  1. Tra bảng ra thùng.
  2. Thùng còn chỗ thì chèn vào rồi dừng.
  3. Mọi bản ghi trong thùng cùng giá trị băm với bản ghi mới, hoặc độ sâu của thùng đã là 32, thì đặt bản ghi vào chuỗi tràn rồi dừng. Lý do: thêm bit nào cũng không tách được.
  4. Nếu chỉ một mục trỏ tới thùng ($g_j=g$), nhân đôi bảng: mỗi mục thành hai mục, cùng trỏ thùng cũ.
  5. Tách thùng: nửa sau các mục trỏ sang thùng mới, bản ghi có bit kế tiếp bằng 1 chuyển theo.
  6. Thử lại. Mỗi lần thử lại $g_j$ tăng 1, nên vòng lặp dừng.
  - Katz cho thấy trường hợp "tách mà không nhân đôi". Brandt cho thấy luật dừng. Gold có nhãn "Wu khác khoa" làm phép đối chiếu với Brandt.
- *Vì sao giải được vấn đề:* mỗi lần chỉ dời bản ghi của **một** thùng (3 khối so với 800), còn nhân đôi bảng chỉ chép con trỏ trong bộ nhớ (`s03-10`, 0 khối).
- *Khác băm tĩnh ở đâu:* số thùng tăng theo dữ liệu, có thêm bảng địa chỉ trong bộ nhớ, và chuỗi tràn chỉ còn cho các bản ghi cùng giá trị băm.
- **Chưa kể được:**
  - **$g_j$ đo gì.** Theo `s03-04`, $g_j$ là "số bit đầu chung", nhưng chung giữa những gì thì trang không nói. Hiểu sát chữ thì sai:
    - [Mozart] chỉ có một bản ghi nên "chung" cả 32 bit, vậy mà $g_j=1$;
    - [Einstein, Gold] cùng khoa nên chung 32 bit, vậy mà $g_j=3$.

    Đúng ra $g_j$ là **độ dài tiền tố của thùng**. Hình đã có nhãn "tiền tố 0", "tiền tố 1", nhưng chữ trên trang dẫn sai hướng. **Kể được một phần, dễ hiểu sai (`s03-04`).**
  - **"Cấu trúc hợp lệ"** trong dòng Đầu vào ở `s03-05` chưa được định nghĩa. (I1)–(I3) chỉ xuất hiện ở `s03-09`. **Không rút ra được từ trang chiếu (`s03-05`).**
  - **Vì sao các thùng khác không phải dời bản ghi.** $h$ giữ nguyên, chỉ số bit dùng tăng lên, nên bản ghi ở thùng khác vẫn nằm đúng chỗ. Ý then chốt này không có trên chữ lẫn hình. Sinh viên chỉ đoán được từ hình `s03-03`. **Không rút ra được từ trang chiếu (`s03-03`).**
  - **TÁCH-THÙNG ghi bao nhiêu khối.** Listing không có dòng "ghi j, ghi z", trong khi bảng `s03-10` ghi "2 ghi". Sinh viên không đối chiếu được listing với bảng chi phí (`s03-05`).

### 3. Từng công thức chính

| Công thức | Kể lại bằng lời | Trang |
|---|---|---|
| $(1+c)(t_S+t_T)$ | đọc thùng và $c$ thùng tràn; mỗi khối một lần định vị và một lần truyền. Kể được | `s03-02` |
| $1\le1+c\le\lceil n_r/f_r\rceil$ | vế trái: không tràn. Vế phải: "xấu nhất một chuỗi". Sinh viên phải tự đoán "mọi bản ghi dồn vào một chuỗi". Kể được một phần | `s03-02` |
| $n_B=400\cdot1{,}2=480$ | **không rút ra được từ trang chiếu**: 400 là $n_r/f_r$ và 1,2 là $1+d$, nhưng trang không ghi cả hai. $d$ chưa được định nghĩa ở đâu | `s03-02` |
| $10\,000/480\approx20{,}8<25$; kỳ vọng $f_r/(1+d)$ | **không rút ra được từ trang chiếu**: trang không nói 25 là $f_r$, cũng không nói "kỳ vọng" cần băm đều | `s03-02` |
| $\lceil208{,}3/25\rceil=9$ | chuỗi dài 9 khối. **Không rút ra được** đơn vị "khối" và phép so với 5 khối | `s03-02` |
| $2\cdot400=800\gg1+2=3$ | chú giải gọi tên hai vế. **Không rút ra được** nghĩa của 2 (đọc và ghi), 400 (số khối của `takes`), 1 + 2 (1 đọc, 2 ghi) và đơn vị | `s03-03` |
| $2^{g}$ mục; $2^{g-g_j}$ mục trỏ tới thùng | hình `s03-04` có "2 mục" với $g=2$, $g_j=1$; "Trực quan." ở `s03-05`; [Mozart] 1, 2, 4 ở `s03-09`. Kể được | `s03-04`, `s03-05`, `s03-09` |
| bảng `Bước \| Khối \| Bộ nhớ` | kể được từng dòng. Ô "$\le f_r$ bản ghi" ở cột Bộ nhớ dễ đọc thành "tốn $f_r$ bản ghi bộ nhớ", thật ra đó là số bản ghi được băm lại. Chưa có tổng của cả một lần chèn (tốt nhất, xấu nhất), chưa có trường hợp trung bình | `s03-10` |
| $4+480\cdot0{,}1=52>44$ ms | **không rút ra được từ trang chiếu**: chỉ có màu gợi ý rằng 4 là định vị và 0,1 là truyền. Trang không nói vì sao chỉ 1 lần định vị (480 thùng liền nhau), cũng không nói 44 ms là quét cả bảng | `s03-10` |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất | Trạng thái | Đánh giá |
|---|---|---|
| D1 `s03-04`: nghĩa của $g_j$ | **đã làm, chưa chính xác** | "số bit đầu chung" thiếu chủ ngữ và sai với thùng một bản ghi (xem E2) |
| D1: chuyển $g$, $g_j$ lên hình | đã làm | nhãn "$g_j=1$", "tiền tố 0/1", "2 mục" tốt |
| D1 `s03-05`: "Trực quan." mang $2^{g-g_j}$ | **đã làm tốt** | "hơn một thì tách ngay, một thì nhân đôi trước" ngắn, đúng chỗ |
| D1: "Đầu vào: cấu trúc hợp lệ" | đã làm, **lộ ra lỗ hổng mới** | "hợp lệ" được dùng trước khi định nghĩa (E2) |
| D2: lý do luật dừng trong listing | **đã làm tốt** | dòng `▷ cùng giá trị băm: thêm bit cũng không tách được` |
| D2: thủ tục NỐI-THÙNG-TRÀN | không làm | chấp nhận được, vì TL 12.28 của ghi chú cũng viết liền. Nhưng lý do bỏ hàng `noi_thung_tran` ở `s03-08` ("không có trong ghi chú") sai: §3.3 nêu tên hàm và gọi nó ở `chen_mo_rong` |
| D2 `s03-07`: tách nhãn Brandt; bỏ "Đã chèn" | **đã làm tốt** | |
| D2 `s03-06` lượt 5: "Wu khác khoa" | **đã làm tốt** | Gold và Brandt thành cặp đối chiếu rõ |
| D3 `s03-02`: khối `aligned` 480, 20,8, 208,3, 9 | **đã làm một nửa** | đủ số, nhưng thiếu $d$, 400, "khối" và phép so với 5 (E1) |
| D3: nhãn "lệch" | **đã làm** | nhưng câu "kỳ vọng" chưa nói cần băm đều, mâu thuẫn ngầm với hình lệch |
| D3 `s03-03`: $800\gg3$ | **đã làm, thiếu chú giải thành phần** | câu "đọc, ghi mọi khối" bị bỏ nên số 2 mất nghĩa |
| D4 `s03-10`: hàng tra cứu $1+c$, thử lại, số lần thử | **đã làm tốt** | |
| D4: cột "Trong bộ nhớ", ô "băm lại $\le f_r$" | **chưa làm** | mục Quyết định ghi "cột Trong bộ nhớ", nhưng bảng trên Mặt trang vẫn ghi "Bộ nhớ" |
| D4: 44 ms là "quét cả bảng", "480 thùng liền nhau" | **chưa làm** | |
| D4: trường hợp trung bình | chuyển xuống ghi chú diễn giả | mặt trang không có chữ nào, vẫn lệch bước 8 |
| D4: kết luận về hệ thật | đã làm | câu kết chưa nối được với 52 > 44 (E4) |
| D5 `s03-06`: bốn hàng trạng thái | **đã làm** | còn rủi ro chật vì hình chỉ chiếm nửa trang (E5) |
| D6 `s03-08`: "chỗ dễ sai" | **đã làm một nửa** | các ô nêu cách đúng, không nêu cái sai (E6) |
| D7 `s03-09`: vế sau của (I3), ô TÁCH, phi ví dụ | **đã làm tốt** | ô phi ví dụ chưa nói hậu quả (tra Mozart không thấy) |
| D7 `s03-11`: "chuyển mục duy nhất sang thùng mới" | **đã làm tốt** | đề có một đáp án |
| D8 `s03-01`: "5 khối của B+-Tree" | **đã làm tốt** | |
| D8: màu $t_S$, $t_T$ | **chưa làm** | `s03-02`, `s03-10` vẫn tô màu mà không có biểu diễn thứ hai (NT32) |
| D8 `s03-07` lượt 1 không lộ $g_j<g$ | **đã làm tốt** | |
| D8 `storyboard-chung.md`: trang đầu của "bảng địa chỉ thùng" | **đã làm** | còn chỗ lệch khác (E8) |

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 3 là bước 9 (cải tiến) của bài toán 1. Băm tĩnh đi vòng rút gọn, băm mở rộng đi vòng đầy đủ.

| Bước | Trang | Đúng hay lệch | Ghi chú |
|---|---|---|---|
| Đầu mạch: tuyên bố vòng | dòng mở của mạch 3 | **lệch nhỏ** | dòng mở ghi "mỗi cải tiến một vòng rút gọn", trong khi mục 0.3 của phần chung ghi băm mở rộng "vòng đầy đủ". Cần thống nhất là vòng đầy đủ |
| Băm tĩnh: ý tưởng, mã giả | `s03-01` | đúng | |
| Băm tĩnh: chạy tay, độ phức tạp | `s03-02` | đúng, **thiếu căn cứ số** | ba trường hợp đã có tên; $d$ và "băm đều" chưa có |
| Băm mở rộng, bước 1: bài toán (giới hạn băm tĩnh) | `s03-02` lượt 5, `s03-03` | đúng phần lớn | thiếu mắt xích "tăng $n_B$ thì mọi khóa đổi thùng" |
| Bước 2: ví dụ | `s03-03` | đúng | ví dụ dẫn ý tưởng, chạy trước mã giả: chấp nhận |
| Bước 3: ứng dụng thực tế | `s03-10` (câu Kết luận) | **lệch vị trí, chấp nhận** | với cải tiến, đặt câu ứng dụng ở cuối cùng phần đánh giá là hợp lý, nhưng câu cần nêu lý do (E4) |
| Bước 4: tính chất | `s03-04` chỉ có phần cấu trúc; (I1)–(I3) ở `s03-09` | **lệch** | ghi chú đặt (I1)–(I3) trong Đ 12.27, **trước** thuật toán. `s03-05` dùng "hợp lệ" và "mục liên tiếp" khi chưa nêu (E2) |
| Bước 5: ý tưởng | `s03-03` | đúng | thiếu ý "$h$ giữ nguyên, chỉ thêm bit" (E1) |
| Bước 6: mã giả, thủ tục con có tên, gọi lại | `s03-04`, `s03-05` | đúng | TÁCH-THÙNG thiếu dòng ghi hai thùng (E3) |
| Bước 6: chạy tay ngay sau mã giả, hiện dần | `s03-04` ▶, `s03-06` ▶, `s03-07` ▶ | đúng | chú thích hình `s03-04` dễ đọc nhầm thời điểm (E2) |
| Bước 7: cài đặt | `s03-08` | đúng chỗ, nội dung chưa phải "chỗ dễ sai" | (E6) |
| Bước 8: bất biến và cách giữ | `s03-09` | đúng | ô phi ví dụ thiếu hậu quả |
| Bước 8: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | `s03-10` | **lệch nhẹ** | thiếu tổng chi phí cả lần chèn và một chữ về trường hợp trung bình trên mặt trang |
| Bước 9: cải tiến | — | chấp nhận | mạch khép bằng giới hạn truy vấn khoảng; băm tuyến tính để ở Đọc thêm |
| Bước 10: bài tập | `s03-11` | đúng | |

---

## Đề xuất sửa, xếp theo mức ưu tiên

### E1. `s03-02`, `s03-03`: hoàn tất chuỗi lý do "tại sao cần băm mở rộng"

Công thức hiển thị không tính vào NT17, nên đưa nghĩa của các thành phần vào `\underbrace`.

- **`s03-02` lượt 5**, viết lại hai dòng cuối của khối `aligned`:
  $$\texttt{takes}\colon\ n_B=\underbrace{400}_{n_r/f_r}\cdot\underbrace{1{,}2}_{1+d}=480;\quad\tfrac{10\,000}{480}\approx20{,}8<\underbrace{25}_{f_r}$$
  $$n_r=100\,000\colon\ \lceil208{,}3/25\rceil=9\ \text{khối}\ >\ 5\ \text{khối (B+-Tree)}$$
  - Chú giải: "(1) thùng và $c$ thùng tràn · $d$: hệ số dự phòng". Thêm khoảng 4 chữ.
  - Dòng ba trường hợp: "Tốt nhất 1 khối; xấu nhất mọi khóa một chuỗi; kỳ vọng (băm đều) $f_r/(1+d)$." Thêm khoảng 5 chữ. Trang đang ở khoảng 21/30 nên vẫn dưới trần.
- **`s03-03`**, dòng hiển thị:
  $$\underbrace{2}_{\text{đọc, ghi}}\cdot\underbrace{400}_{\text{khối}}=800\ \gg\ \underbrace{1}_{\text{đọc}}+\underbrace{2}_{\text{ghi}}=3\ \text{khối}$$
  Giữ chú giải "(1) băm lại cả tệp · (2) một lần tách".
- **Hình `s03-03`:** thêm hai nhãn ≤ 5 âm tiết.
  - "h không đổi" đặt cạnh dải bit. Ý cần nói: hàm băm cố định, chỉ số bit dùng tăng.
  - "đổi mod: mọi khóa dời" đặt cạnh mũi tên "băm lại", đối lập với "thêm 1 bit". Nhãn này cũng có thể để ở lớp cuối của hình `s03-02`, cạnh nhãn "mod 8".

  Đây là mắt xích sinh viên đang thiếu: vì sao thêm bit thì không phải băm lại.

### E2. `s03-04`, `s03-05`: định nghĩa $g_j$ chính xác và đưa (I1)–(I3) lên trước listing

- **`s03-04`, định nghĩa:** đổi "số bit đầu chung" thành "**độ dài tiền tố của thùng $j$**". Câu ngắn hơn, đúng với cả [Mozart] lẫn [Einstein, Gold], và khớp nhãn "tiền tố 0", "tiền tố 1" trên hình.
- **Hình `s03-04`, lớp 0:** dưới mỗi thùng, ba nhãn ngắn ứng với ba điều kiện hợp lệ:
  - "$g_j=1\le g$" (I1);
  - "2 mục liền nhau" (I2), thay nhãn "2 mục";
  - "bit đầu = tiền tố" (I3), mũi tên chỉ bit đầu "1" của 1111 và 1010.

  Góc hình thêm nhãn "hợp lệ: (I1)–(I3)". Nhãn hình ≤ 5 âm tiết nên không tốn số đếm. Nhờ vậy tính chất xuất hiện trước thuật toán, đúng bước 4. `s03-09` trở thành phần "giữ bất biến" đúng nghĩa.
- **Chú thích hình `s03-04`:** đổi "sau nhân đôi, chèn Einstein" thành "đang chèn Einstein: vừa nhân đôi, chưa tách". Chú thích hiện tại dễ đọc thành "đã chèn xong Einstein", trong khi hình chưa có Einstein.
- **`s03-05`, dòng Đầu vào:** giữ "cấu trúc hợp lệ" và thêm "(I1)–(I3)". Lần này ký hiệu đã có trên hình của trang trước.

### E3. `s03-05`: listing phải khớp bảng chi phí

Thêm vào cuối TÁCH-THÙNG một dòng `ghi j; ghi z`. Cột phải lên 12 dòng, vẫn ≤ 14. Từ đó sinh viên đọc "1 đọc, 2 ghi" của `s03-10` thẳng từ listing: dòng `đọc thùng j` cộng hai lần ghi.

### E4. `s03-10`: nói rõ 52 ms và kết luận

- **Dòng hiển thị:**
  $$\underbrace{\tB{4}}_{1\ \text{định vị}}+\underbrace{480\cdot\tA{0{,}1}}_{480\ \text{thùng liền}}=52>\underbrace{44}_{\text{quét cả bảng}}\ \text{ms}$$
  Câu "Không thùng kế theo khóa: khoảng đọc cả 480 thùng." rút thành "Không thùng kế theo khóa." vì số 480 đã nằm trong công thức. Nhờ vậy màu có biểu diễn thứ hai (nhãn chữ), giải quyết luôn NT32.
- **Kết luận:** "**Kết luận:** vì truy vấn khoảng, hệ trên đĩa dùng B+-Tree; băm dùng cho chỉ mục trong bộ nhớ." Câu này theo ghi chú §1.3, dòng 216.
- **Bảng:**
  - đổi cột thành "Trong bộ nhớ" cho khớp mục Quyết định;
  - ô thử lại ghi "băm lại $\le f_r$ bản ghi";
  - thêm hàng "cả lần chèn | tốt nhất 1 đọc, 1 ghi; xấu nhất thêm $(32-\tD{g_j})$ lần thử lại | —". Số trong ô không tính;
  - thêm hàng "trung bình | ghi chú không phân tích | —".

### E5. `s03-06`: cho hình chạy tay toàn bộ bề ngang

Cột trái chỉ có hai câu, nên mỗi hàng trạng thái chỉ còn khoảng 600 × 130 px, trong khi hàng D có 8 mục và 4 thùng.

- Bỏ bố cục hai cột. Hai câu đặt thành một dòng trên hình: "Từ $\tC g=1$ (hàng A), chèn Einstein, El Said, Gold."
- Hình rộng hết trang.
- Hàng B lớp 1 vẽ **đúng bố cục** hình `s03-04` lớp 0, để sinh viên nhận ra đó là trạng thái vừa thấy ở lượt TRA-BẢNG.
- Mỗi thùng ghi số mũi tên tới nó ("2 mục", "1 mục"). Đây là đại lượng mà dòng "Trực quan." của `s03-05` dùng để chọn giữa nhân đôi và tách.

### E6. `s03-08`: ghi cái sai, không chỉ cái đúng

Bảng ba cột `Hàm | Dễ sai | Đúng`. Chỉ tính chữ trong ô, ước khoảng 38/40.

| Hàm | Dễ sai | Đúng |
|---|---|---|
| `tra_bang` | tiền tố rỗng khi $g=0$ | dùng mục 0 |
| `nhan_doi_bang` | chép nối đuôi: $i$, $i+2^g$ | $i$ thành $2i$, $2i+1$ (bit đầu) |
| `tach_thung` | nửa sau tính từ mục 0 | từ `dau + so_muc // 2` |
| `tach_thung` | bit $\beta$: `chuoi[beta]` | `chuoi[beta - 1]` |
| `tach_thung` | bỏ quên chuỗi tràn | chuỗi đi theo bản ghi |
| `chen_mo_rong` | so $g$ bit đầu | luật dừng so đủ 32 bit |

Dòng "chép nối đuôi" là lỗi thật, hay gặp ở sinh viên đã học băm theo bit cuối. Cũng nên sửa lý do bỏ hàng `noi_thung_tran` trong mục Quyết định: hàm này có tên và được gọi trong ghi chú §3.3, chỉ thân hàm không được in.

### E7. `s03-09`: phi ví dụ có hậu quả

- Ô phi ví dụ: "0: [Srinivasan], 1: [Mozart, Wu]; tra Mozart: không thấy". Số trong ô không tính, nên chỉ thêm khoảng 3 chữ. Có thể bù bằng cách rút dòng "Trực quan.".
- Ô (I1) × TÁCH-THÙNG: "$\beta\le g$ vì $g_j<g$". Câu này nối với "Trực quan." của `s03-05`.

### E8. Đồng bộ `storyboard-chung.md` và dòng mở mạch

- **Mục 4, công thức `s03-02`:** "dòng tên ba trường hợp: đều, lệch, tràn" không khớp mặt trang ("tốt nhất, xấu nhất, kỳ vọng").
- **Mục 4, công thức $2^{g-g_j}$:** vẫn ghi chú giải "Nhắc lại:" và "Trực quan. Bit sau tiền tố không đổi thùng.", trong khi `s03-09` đã đổi cả hai.
- **Dòng mở của mạch 3:** "mỗi cải tiến một vòng rút gọn" mâu thuẫn mục 0.3. Sửa thành "băm tĩnh vòng rút gọn, băm mở rộng vòng đầy đủ".

---

## Chấm điểm

- **Ý đồ của mạch** và **Hiểu trực quan thuật toán** chưa được 9, vì mục Kể lại còn chỗ "không rút ra được":
  - `s03-02`, `s03-03`: $d$, 400, đơn vị của 9, nghĩa của 2·400, và mắt xích "đổi $n_B$ thì mọi khóa dời";
  - `s03-04`, `s03-05`: $g_j$ dễ hiểu sai, "hợp lệ" chưa được định nghĩa;
  - `s03-10`: 4, 44 và giả thiết "liền nhau".
- **Liên kết ví dụ–toán** chưa được 9, vì ý 3 còn hỏng ở $n_B$, 800 và 52 ms.
- So với bản trước, phần chạy tay (`s03-04` … `s03-07`), lý do luật dừng, bảng bất biến và bài tập đều tiến bộ rõ.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
