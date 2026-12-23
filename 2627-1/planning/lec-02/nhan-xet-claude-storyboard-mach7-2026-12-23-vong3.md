# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Nhóm hàng–cột và khối vuông", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `e399cc5` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach7-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Nhóm hàng–cột và khối vuông", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 7 "Nhóm hàng–cột và khối vuông" (Bài 02), bản sau chỉnh sửa vòng 2

Tôi đã đối chiếu `storyboard-mach.md` với `nhan-xet-truoc.md` (đề xuất P1–P7), `storyboard-chung.md` và §7 của `ghi-chu.md`, rồi tính lại mọi số trên mặt trang. Các số sau đều đúng:
- $b_{23}$ đi tới $(1,2)$, $(2,2)$, vì $\gamma(3)=2$.
- Reducer $(1,2)$ nhận hàng 1–2 của $A$ và cột 3–4 của $B$, ra 4 ô.
- $q=16$, $H=64$. Trên bảng `s07-09`: 128 và 96.
- Hai giá trị $2\cdot10^8$, $3\cdot10^7$ ở $q=2\cdot10^4$; $\rho\ge100$; $8N^2/9$; $1024=4\cdot4^4$.
- Ở `s07-07`: $a_{12}\to(1,2,1),(1,2,2)$, $b_{21}\to(1,2,1),(2,2,1)$; các tích và tổng 5, 14, 19, …, 50.
- Câu Trực quan: $N/g=\sqrt{q/2}$.

Lỗi nội dung $b_{21}$ của vòng trước đã được sửa. Dưới đây mã trang viết gọn `s07-xx`, tức `lec02-s07-xx`.

---

## 1. Kể lại như sinh viên (chỉ dựa vào "Mặt trang" và hình dự kiến)

### 1.1 Ý đồ của phần này

Ở mạch 6, nhân hai ma trận theo ô gửi $H=2\cdot10^9$ cặp khi $N=1000$, vì mỗi reducer chỉ nhận $q=2N$ giá trị. Nếu một reducer được nhận tới $q=2\cdot10^4$ giá trị (`s07-01`), mạch hỏi cách dùng chỗ đó để mỗi phần tử cần ít bản sao hơn. Mạch đi qua bốn chặng:
1. Nhóm hàng–nhóm cột: một công việc, $H=4N^4/q$.
2. Cận dưới: không thuật toán một công việc nào gửi ít hơn thế.
3. Khối vuông với hai công việc: thoát cận dưới vì reducer chỉ tính tổng bộ phận (`s07-05`).
4. Đồ thị $H$ theo $q$: hai công việc gửi ít hơn khi $q<8N^2/9$.

**Kể được.** Câu nối giữa cận dưới và khối vuông giờ đã có ở dòng mở `s07-05`. Còn một chỗ gây rối:
- **Không rút ra được từ trang chiếu (`s07-00`, `s07-01`):** "một công việc" ở đây là thuật toán nào. Lead `s07-00` viết "Một công việc gửi 2 tỷ cặp", dòng mở `s07-01` viết "Một công việc: $q=2N$, $H=2\cdot10^9$". Đến `s07-04`, "một công việc" lại là *mọi* thuật toán một công việc, và nhóm hàng–cột chỉ gửi $2\cdot10^8$. Trên `s07-09`, cụm này vừa là đường $4N^4/q$ trên đồ thị, vừa là hàng "một công việc ($g=N$)" trong bảng. Sinh viên dễ hiểu câu mở mạch thành "một công việc thì phải gửi 2 tỷ cặp", trái với kết quả mạch đưa ra sau đó.

### 1.2 Từng phương pháp

**(a) Nhóm hàng–nhóm cột (`s07-01` → `s07-03`)**

- **Ý tưởng:** một reducer tính cả một khối ô của $AB$, nên các ô trong khối dùng chung hàng của $A$ và cột của $B$.
- **Cách chạy:**
  - Map gửi mỗi phần tử của $A$ tới mọi reducer của nhóm hàng chứa nó, mỗi nhóm cột một reducer. Phần tử của $B$ đi tương tự theo nhóm cột.
  - Reducer duyệt từng ô trong khối, lấy hàng $i$ và cột $k$ ra khỏi danh sách nhận được, rồi gọi tích vô hướng của mạch 6.
- **Vì sao giải được:**
  - Mỗi phần tử có 2 bản sao thay cho 4.
  - Một reducer nhận 16 giá trị thay cho 32 của bốn reducer riêng (hình `s07-01`).
  - Mỗi giá trị gửi đi được dùng cho $N/g$ phép nhân (`s07-03`).
- **Khác thuật toán theo ô:** khóa là cặp nhóm, không còn là một ô; $g=N$ trở về nhân theo ô (chú thích ▷ ở `s07-02`).
- **Kể được**, với hai chỗ phải đoán:
  - `s07-01`, `s07-02`: $g$ là *số nhóm*. Không dòng nào nói điều này: "Đầu vào" chỉ ghi "thêm $g$ chia hết $N$", hình chỉ có «nhóm hàng 1» và «g = 2». Sinh viên đoán được, nhưng phải đoán.
  - `s07-03`: hai phần tử vừa theo dõi, $a_{12}$ và $b_{23}$, được nhân với nhau ở đâu. Bảng chỉ ghi "Ra: 4 ô", không thấy $a_{12}b_{23}$ là một số hạng của $(AB)_{13}$.

**Cận dưới cho một công việc (`s07-04`)**

- **Ý tưởng:** reducer chỉ dùng được hàng trọn và cột trọn, nên với $q_\omega$ giá trị nó phủ được rất ít ô. Muốn phủ đủ $N^2$ ô thì tổng số bản sao phải lớn.
- **Ba bước:**
  1. Tính ô $(i,k)$ phải có đủ hàng $i$ và cột $k$.
  2. Reducer nhận $q_\omega$ giá trị phủ nhiều nhất $q_\omega^2/(4N^2)$ ô.
  3. Cộng trên mọi reducer được $\sum q_\omega^2\ge4N^4$, rồi suy ra $\rho\ge2N^2/q$.
- **Không rút ra được từ trang chiếu (`s07-04`, bước 2):** vì sao lại là $q_\omega^2/(4N^2)$. Trang vẫn thiếu ràng buộc "$s$ hàng và $t$ cột tốn $N(s+t)\le q_\omega$ giá trị". Dòng "($s=t$: Bài tập 02.8)" chỉ nói chỗ đạt cực đại, không nói ngân sách nào bị chia. Đây là chỗ hụt **lặp lại từ vòng trước** và lớn nhất của mạch.
- **Rút ra được một phần (`s07-04`, bước 3):** $\sum_\omega q_\omega=2N^2\rho$. Sinh viên phải tự nối hai ý: tổng số cặp bằng $H$ (chưa trang nào nói), và $H=\rho\cdot2N^2$ (có ở `s07-03`).

**(b) Hai công việc với khối vuông (`s07-05` → `s07-08`)**

- **Ý tưởng:** nhóm thêm cả chỉ số $j$. Mỗi reducer chỉ nhận một khối của $A$ và một khối của $B$ và tính tổng bộ phận; công việc 2 cộng các tổng bộ phận của cùng một ô.
- **Cách chạy:**
  - Công việc 1: Map gửi mỗi phần tử tới $g$ reducer, khóa có thêm nhóm của $j$. Reduce làm như REDUCE-KHỐI nhưng chỉ trên các $j$ của nhóm đó, nên phát ra tổng bộ phận.
  - Công việc 2: Map chuyển nguyên từng cặp; REDUCE-CỘNG cộng $g$ tổng bộ phận của mỗi ô.
- **Vì sao giải được:** cận dưới cần reducer tính trọn ô; ở đây reducer chỉ tính tổng bộ phận, nên cận không áp dụng (`s07-05`, có câu nói rõ).
- **Khác (a):** khóa thêm $\gamma(j)$ (chú thích ▷ ở `s07-06`), reducer nhận khối thay cho hàng trọn và cột trọn, và cần thêm một công việc.
- **Không rút ra được từ trang chiếu:**
  - `s07-05`: một reducer nhận *những gì*, cỡ bao nhiêu, và vì sao gọi là "khối *vuông*". Hình chỉ có hai nhãn tổng bộ phận và hai mũi tên tới ô (1,1). Không có khối nào được tô, không có cỡ $(N/g)\times(N/g)$, không có tên reducer $(1,2,1)$.
  - `s07-07`, fragment 4: câu "$N=g$: $H_1$ bằng một công việc, ở $q=4$" quá nén. Sinh viên không đọc ra thông điệp "hai công việc gửi 24 > 16 nhưng ở $q$ nhỏ hơn, nên chưa so được". Đây chính là hiểu nhầm (A) của câu hỏi `s07-08`.

### 1.3 Từng công thức

| Công thức (trang) | Sinh viên kể được | Không rút ra được từ trang chiếu |
|---|---|---|
| $\gamma(i)=\lceil ig/N\rceil$ (`s07-02`) | số thứ tự nhóm của hàng $i$; từ bảng `s07-03` thấy $\gamma(3)=2$ | rằng $g$ là số nhóm (`s07-02`) |
| $\rho=g$; $q=\frac NgN+\frac NgN$; $g=2N^2/q$ (`s07-03`) | số bản sao; $N/g$ hàng $A$ cộng $N/g$ cột $B$; chọn $g$ từ $q$ | — |
| $H=\rho\cdot2N^2=4N^4/q$ (`s07-03`) | bản sao nhân số phần tử; thế $g=2N^2/q$ | "$q$ gấp đôi" so với cái gì (mốc $q=8$, $H=128$ không có trên trang) |
| Bước 2–3 cận dưới (`s07-04`) | bước 1, bước 3 | $N(s+t)\le q_\omega$; vì sao $\sum q_\omega=2N^2\rho$ |
| $x_{i\hat\jmath k}$, $(AB)_{ik}=\sum_{\hat\jmath}x$, $x_{1\hat21}=a_{13}b_{31}+a_{14}b_{41}$ (`s07-05`) | tổng theo nhóm $j$, rồi cộng các nhóm; tổng bộ phận có hai số hạng | reducer nào tính $x_{1\hat21}$, nhận khối nào |
| $q=(N/g)^2+(N/g)^2$, $g=N\sqrt{2/q}$ (`s07-08`) | hai khối $A$, $B$ (ngoặc dưới) | vì sao một khối có $(N/g)^2$ phần tử: hình `s07-05` không có cỡ khối |
| $H_1+H_2=2gN^2+gN^2$ (`s07-08`) | (1) bản sao, (2) tổng bộ phận | $2N^2$ là số phần tử, $N^2$ là số ô: chú giải "$g$ bản sao" không nói của cái gì |
| tỷ số $\frac{2\sqrt2}{3}\frac N{\sqrt q}$ (`s07-09`) | đọc trên đồ thị: bên trái giao điểm | bước "lớn hơn 1 ⟺ $q<8N^2/9$" không viết ra |
| Bài tập 02.5 (`s07-10`) | đủ | — |

**Kết luận phần kể lại:**
- Ý 1 gần đủ: chỉ vướng nghĩa đôi của "một công việc".
- Ý 2 kể được trọn với (a). Với (b), cách chạy kể được, nhưng hình ảnh "reducer nhận hai khối vuông" vẫn chưa có.
- Ý 3 còn hụt ở bước 2 của cận dưới, cỡ khối, và các thừa số $2N^2$, $N^2$ trong $H_1+H_2$.

---

## 2. Đề xuất của lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất (lần trước) | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| P1: $b_{21}\to b_{23}$, hai phần tử gặp ở $(1,2)$ | `s07-03` | **Đã làm** | Tốt, số đúng; fragment 1 tô reducer $(1,2)$. |
| P1: hàng REDUCE-KHỐI: vào hàng 1–2/cột 3–4, ra 4 ô | `s07-03` | **Đã làm** | Tốt; "16 giá trị" chuyển sang công thức $q$, hợp lý. |
| P1: ô "$a_{12}b_{23}$ vào ô (1,3)" | `s07-03` | Chưa làm (tùy chọn) | Xem Đ4: làm được bằng công thức hiển thị, không tốn số đếm. |
| P1: $g=2N^2/q$, $H=\rho\cdot2N^2$ | `s07-03` | **Đã làm** | Tốt, ý 3 của (a) đã kín. |
| P1: sửa đặc tả fragment (bảng chỉ 3 hàng) | `s07-03` | **Làm một phần** | Dòng **Fragment:** đúng, nhưng mục Mặt trang vẫn ghi "hàng 1–2 hiện cùng fragment 1, **hàng 3–4** cùng fragment 2". Bảng không có hàng 4, nên hai dòng mâu thuẫn. |
| P2: dòng số $x_{1\hat21}$ | `s07-05` | **Đã làm** | Tốt: tổng bộ phận thành *tổng* thật. |
| P2: tô hai khối, nhãn «khối 2×2», ngoặc «công việc 2» | hình `khoi-vuong` | **Làm một phần** | Có hai mũi tên tới ô (1,1); **không có khối tô, không có cỡ khối**, không tên reducer. Chỗ hụt lớn thứ hai. |
| P2: $q$ viết thành tổng hai khối | `s07-08` | **Đã làm** | Tốt (ngoặc dưới $A$, $B$). |
| P2: chú giải "mỗi phần tử/mỗi ô" | `s07-08` | Không làm (số đếm) | Lý do hợp lệ; Đ5 sửa bằng công thức, không tốn chữ. |
| P3: "nhóm hàng $\hat\imath$, nhóm cột $\hat k$" | `s07-01` | **Đã làm** | Tốt. |
| P3: hình phẳng thống nhất, dải nhóm có nhãn, mũi tên từ $a_{12}$ | hình `nhom-hang-cot` | **Làm một phần** | Bố cục thống nhất ✓. Chỉ có «nhóm hàng 1», thiếu «nhóm hàng 2», «nhóm cột 1/2». «2 bản sao» không gắn vào phần tử nào. Mục `s07-01` không ghi "reducer (1,2) tô", trong khi bảng hình `storyboard-chung.md` §5 có. |
| P3: "$g=N$ là nhân theo ô" | `s07-02` | **Đã làm, tốt hơn đề xuất** | Đặt thành chú thích ▷ dưới chữ ký, không tốn số đếm. |
| P4: bước 2 thêm $N(s+t)\le q_\omega$ | `s07-04` | **Chưa làm** | Thay bằng "($s=t$: Bài tập 02.8)". Nguồn của $s=t$ có rồi, nhưng ràng buộc mấu chốt vẫn thiếu. |
| P4: vế $\sum q_\omega^2/(4N^2)\ge N^2$; $H\ge2\cdot10^8$ | `s07-04` | **Đã làm** | Tốt; thêm cả $\sum q_\omega=2N^2\rho$. |
| P4: câu "muốn ít hơn, cần hai công việc" | `s07-04`/`s07-05` | **Đã làm theo cách khác** | Dòng mở `s07-05` nêu giả thiết bị bỏ. Tốt hơn đề xuất vì nói *vì sao* thoát được cận. |
| P4: hình cận dưới cùng bố cục, «lớn nhất khi s = t» | hình `can-duoi` | **Làm một phần** | Bố cục ✓, nhãn «lớn nhất khi s = t» không có. |
| P5: giả thiết so sánh lên `s07-09`; nhãn «ngoài tầm một việc» | `s07-09` | **Đã làm** | Tốt. |
| P6: "mỗi khối một phần tử"; $b_{21}$ ở fragment 1; cột gọi tên reducer | `s07-07` | **Đã làm** | Tốt; hai phần tử gặp ở khóa $(1,2,1)$, thấy được nếu đọc kỹ. |
| P7: dòng "phát" không số, ▷ khác MAP-THEO-NHÓM, $N^2(g-1)$ | `s07-06` | **Đã làm** | Tốt. Nhưng REDUCE-KHỐI ở `s07-02` lại vi phạm đúng quy ước này (Đ3). |
| P7: "Bài tập 02.5" trong câu hỏi; ghi 1024 | `s07-10` | **Đã làm** | Thứ tự dòng kiểm chưa đổi (nhỏ). |
| P7: "tốt nhất = xấu nhất" ở ghi chú diễn giả `s07-03` | — | Không thấy trong storyboard | Vòng rút gọn không bắt buộc; nửa câu ghi chú diễn giả là đủ. |

**Nhận xét chung:** khoảng 80 % đề xuất đã được làm, nhiều chỗ làm gọn hơn đề xuất (chú thích ▷ $g=N$, dòng mở `s07-05`). Hai chỗ hụt chính chưa đóng: **ràng buộc ngân sách $N(s+t)\le q_\omega$** ở `s07-04` và **khối được tô kèm cỡ khối** trên hình `s07-05`. Cả hai sửa được bằng công thức hiển thị và nhãn hình, không tốn số đếm.

---

## 3. Kiểm trình tự NT-DSFA-14

Bài toán, ví dụ và ứng dụng của nhân hai ma trận ở mạch 1; thuật toán chính đi đủ vòng ở mạch 6. Mạch 7 là hai cải tiến, nên chỉ cần vòng rút gọn (ý tưởng → mã giả → độ phức tạp); chạy tay ngay sau mã giả là phần thêm hợp lệ.

| Bước | Trang | Đúng chỗ? | Lệch còn lại |
|---|---|---|---|
| Giới hạn mở cải tiến 1 | `s07-01` dòng mở | đúng | "Một công việc" phải là "theo ô" (Đ2) |
| Ý tưởng (a) | `s07-01` | đúng | $g$ chưa được gọi là số nhóm |
| Mã giả (a), hàm con có tên, gọi lại REDUCE-TÍCH-VÔ-HƯỚNG | `s07-02` | đúng | **REDUCE-KHỐI đánh số dòng nối** (dòng 2, 4), trái quy ước "dòng nối không số" (Đ3) |
| Chạy tay ngay sau mã giả, hiện dần | `s07-03` | đúng | đặc tả fragment mâu thuẫn; trang không có hình nên "hình hiện dần" không có (xem Đ4) |
| Độ phức tạp (a) | `s07-02` dòng dưới, `s07-03` fragment 3 | đúng | — |
| Tính chất bài toán (cận dưới, có ý tưởng chứng minh) | `s07-04` | **lệch có chủ ý** | NT-DSFA-14 đặt tính chất trước ý tưởng. Ở đây cận dưới đặt sau (a) vì nó vừa chứng (a) tối ưu, vừa mở cải tiến 2. Chấp nhận được, nhưng storyboard ghi trang này là "bước 8 cho bài toán" trong khi thực chất là bước 4 dời chỗ. Nên ghi ngoại lệ vào mục 11 của `storyboard-chung.md`. |
| Ý tưởng (b) | `s07-05` | đúng, có câu nối | hình chưa cho thấy khối |
| Mã giả (b) | `s07-06` | đúng | REDUCE-CỘNG được gọi lại mà không nhắc nguồn (mạch 2) |
| Chạy tay (b) | `s07-07` | đúng | fragment 4 khó đọc |
| Độ phức tạp (b) | `s07-08` | đúng | câu hỏi không nói đại lượng nào được so |
| So sánh (đánh giá) | `s07-09` | đúng; lời giải câu hỏi của mạch (NT33) | miền của đường "một công việc" (Đ7) |
| Cài đặt | — | vòng rút gọn không bắt buộc | giả thiết "Map công việc 2 tại chỗ" đã lên mặt trang thành dòng Giả thiết ở `s07-09`: đạt |
| Ứng dụng | — | chỉ ở mạch 1 | đạt |
| Bài tập cuối mạch | `s07-10` | đúng | — |

Không có lệch thứ tự ngoài cận dưới. Các lệch còn lại đều nằm trong trang.

---

## 4. Đề xuất theo trang (ưu tiên giảm dần)

Mọi đề xuất sửa tại chỗ: mạch 7 giữ 11 trang, phần giảng giữ 72 trang.

### Đ1. Ngân sách của reducer ở bước 2 cận dưới (`s07-04`), ưu tiên cao nhất

- **Bước 2 viết lại:** "Reducer $\omega$ nhận $q_\omega$ giá trị, $q_\omega\le\tD q$; $s$ hàng trọn, $t$ cột trọn tốn $N(s+t)$ trong số đó." Bỏ cụm "phủ $st\le\dots$ ô ($s=t$: Bài tập 02.8)" (khoảng −8, +7).
- **Công thức hiển thị của bước 3** đổi thành `aligned` ba dòng (không tính số đếm):
  1. $st\le\big(\tfrac{s+t}2\big)^2\le\dfrac{q_\omega^2}{4N^2}$
  2. $\sum_\omega q_\omega=\tB H=2N^2\tC\rho$. Viết "$=H$" để nối với $H=\rho\cdot2N^2$ của `s07-03`; trên dòng chữ, hai quan hệ sẽ vi phạm `INLINEREL`.
  3. $\sum_\omega\frac{q_\omega^2}{4N^2}\ge N^2\Rightarrow\sum q_\omega^2\ge4N^4\Rightarrow\tC\rho\ge\frac{2N^2}{\tD q}$
- **Hình `can-duoi-slide.svg`, dùng số của `s07-03`** ($N=4$, $q_\omega=16$):
  - Ngoặc dọc theo $s$ hàng của $A$, nhãn «sN số».
  - Ngoặc theo $t$ cột của $B$, nhãn «tN số».
  - Hộp «tổng ≤ $q_\omega$».
  - Ô phụ nhỏ hai cột: «2 hàng, 2 cột: 4 ô» (tô đậm) và «3 hàng, 1 cột: 3 ô» (tô nhạt), cùng tiêu đề «16 giá trị».
  - Nhãn «lớn nhất khi s = t».

  Sinh viên *thấy* bất đẳng thức AM–GM trên đúng reducer $(1,2)$ vừa chạy tay ($4=16^2/(4\cdot16)$). "Bài tập 02.8" chuyển sang ghi chú diễn giả.
- Dòng cuối có thể thêm "$g=100$": "nhóm hàng–cột, $g=100$, đạt cận" (+2). Nhờ vậy câu "cho phép $q=2\cdot10^4$" của `s07-01` được trả lời bằng số.
- Số đếm ước: 47 → khoảng 46/50.

### Đ2. Gọi đúng tên "theo ô" (`s07-00`, `s07-01`, `s07-07`)

- Lead `s07-00`: "Nhân theo ô gửi 2 tỷ cặp ở cấp 1 000; …" (số đếm không đổi).
- Dòng mở `s07-01`: "Theo ô: $q=2N$, $H=2\cdot10^9$ ở $N=1000$; cho phép $q=2\cdot10^4$." (±0).
- Từ đó "một công việc" chỉ dùng cho *mọi* thuật toán một công việc (`s07-04`, đường trên đồ thị `s07-09`). Bảng `s07-09` giữ nhãn "một công việc ($g=N$)" vì cột $g$ đã nói rõ.

### Đ3. Đánh số REDUCE-KHỐI (`s07-02`) và nghĩa của $g$

- **Listing phải:** dòng 2 và dòng 4 hiện là dòng nối nhưng mang số, trái quy ước ở `storyboard-chung.md` §0.4 và trái với chính MAP-THEO-NHÓM cùng trang. Viết lại:
  ```
  REDUCE-KHỐI((î, k̂), L)
  1  với mỗi hàng i của nhóm î
        và mỗi cột k của nhóm k̂:
  2      L_ik ← các (A, j, aᵢⱼ) của hàng i
               và (B, j, bⱼₖ) của cột k lấy từ L
  3      REDUCE-TÍCH-VÔ-HƯỚNG((i, k), L_ik)
  ```
  REDUCE-TỔNG-BỘ-PHẬN ở `s07-06` gọi "như REDUCE-KHỐI" nên không phải sửa.
- **"Đầu vào:":** "thêm **số nhóm** $g$, chia hết $N$; nhóm $\gamma(i)=\lceil ig/N\rceil$." (+2, khoảng 32/40).
- **Hình `nhom-hang-cot-slide.svg`:**
  - Ghi chỉ số hàng 1, 2 | 3, 4 cạnh $A$ và chỉ số cột trên $B$, để thấy $\gamma$ cho 1, 1, 2, 2.
  - Thêm nhãn «nhóm hàng 2», «nhóm cột 1», «nhóm cột 2».
  - Đánh dấu chính $a_{12}$ với hai mũi tên tới khối (1,1), (1,2), gắn «2 bản sao».
  - Đánh dấu $b_{23}$ với hai mũi tên tới (1,2), (2,2).
  - Ghi "reducer (1,2) tô" vào mục `s07-01` cho khớp bảng hình chung.

  Như vậy hình `s07-01` chính là bản vẽ của chạy tay `s07-03`.

### Đ4. Chạy tay `s07-03`: khép vòng hai phần tử và sửa đặc tả

- Xóa "(hàng 1–2 hiện cùng fragment 1, hàng 3–4 cùng fragment 2)", giữ đúng dòng **Fragment:** (hai hàng Map; hàng Reduce).
- Fragment 2 thêm một công thức hiển thị (không tính số đếm):
  $$(AB)_{13}=a_{11}b_{13}+\boxed{a_{12}b_{23}}+a_{13}b_{33}+a_{14}b_{43}$$
  Sinh viên thấy hai phần tử vừa theo dõi gặp nhau thành một số hạng ở ô (1,3) của reducer (1,2). Bước REDUCE-KHỐI (lấy $L_{13}$ rồi gọi tích vô hướng) có hình hài cụ thể.
- Trang đang ở trần 40 nên không thêm hình; vai trò "hình hiện dần" do hình `s07-01` mang (Đ3).

### Đ5. Khối vuông thấy được (`s07-05`, `s07-08`)

- **Hình `khoi-vuong-slide.svg`** ($N=4$, $g=2$, cùng bố cục):
  - Tô khối $A$ hàng 1–2, cột 3–4 và khối $B$ hàng 3–4, cột 1–2, cùng một màu, nhãn chung «reducer (1,2,1)», mỗi khối nhãn «2 × 2».
  - Hộp đếm «4 + 4 = 8», đặt song song «8 + 8 = 16» của hình `s07-01`.
  - Viền khối (1,1) của $AB$, nhãn «4 tổng bộ phận».
  - Khối của reducer (1,1,1) (cột 1–2 của $A$, hàng 1–2 của $B$) tô màu thứ hai, nhạt.
  - Giữ hai mũi tên «$x_{1\hat11}$», «$x_{1\hat21}$» tới ô (1,1), thêm ngoặc «công việc 2».

  Sinh viên kể được: "một reducer chỉ nhận hai khối vuông 2×2, 8 giá trị, thay cho 16 của nhóm hàng–cột". $q=2(N/g)^2$ ở `s07-08` có sẵn hình để đối chiếu, và $q=8$ khớp đúng hàng $N=4$, $q=8$ của bảng `s07-09`.
- **`s07-08`, công thức $H$:** viết các thừa số ra trong ngoặc dưới, $\underbrace{2N^2\cdot g}_{(1)}+\underbrace{N^2\cdot g}_{(2)}=3gN^2=\dots$, giữ chú giải ngắn "(1) $g$ bản sao; (2) $g$ tổng bộ phận". Thừa số $2N^2$ (phần tử) và $N^2$ (ô) hiện ngay cạnh, không tốn chữ.
- **`s07-08`, câu Trực quan:** "mỗi giá trị dùng cho $\sqrt{q/2}$ phép nhân" luôn lớn hơn $q/(2N)$ của nhóm hàng–cột khi $q<2N^2$. Câu này một mình đẩy sinh viên về phương án (A). Thêm vế giá phải trả: "Khối vuông: mỗi giá trị dùng cho $N/g=\sqrt{\tD q/2}$ phép nhân, nhưng thêm (2)." (+3). Nếu đo vượt 40 thì bỏ "Khối vuông:" (−2).

### Đ6. Câu hỏi và dòng đếm ở `s07-07`, `s07-08`

- **Câu hỏi `s07-08`:** "cùng $q$, **$H$** của hai công việc nhỏ hơn khi nào?" (+1). Nêu $H$ thì giả thiết "không tính $I$ của công việc 2" đã nằm sẵn trong câu hỏi, trước khi `s07-09` nói ra.
- **Fragment 4 `s07-07`:** thay câu nén bằng "Theo ô: $H=16$ ở $q=4$; ở đây $H_1+H_2=24$ ở $q=2$: phải so cùng $q$." (khoảng +5, ≈ 32/40). Câu này trả lại ý "khác $q$" mà quyết định vòng 1 (#60) đã định, và chặn trực tiếp hiểu nhầm (A).

### Đ7. Đồ thị và lời giải `s07-09`

- Công thức tỷ số thêm vế cuối trong công thức hiển thị: $\dots=\frac{2\sqrt2}3\cdot\frac N{\sqrt q}>1\iff q<\frac{8N^2}9$. Lời giải (B) khi đó đọc được từ công thức, không chỉ từ hình.
- **Miền của đường "một công việc":**
  - Một công việc cần $q\ge2N$, vì reducer phải nhận trọn một hàng và một cột. Đường $4N^4/q$ phải bắt đầu ở chấm $q=2N$; trục hoành nên chạy từ $2\cdot10^3$ tới $2\cdot10^6$.
  - Nếu vẽ đường liền sang trái, sinh viên sẽ đọc rằng một công việc chạy được với $q<2N$.
  - Chấm $q=2N$ đổi nhãn thành «theo ô, $g=N$», khớp Đ2.

### Đ8. Chi tiết nhỏ

- **`s07-06`:** chú thích dòng 2 thành "▷ công việc 2; REDUCE-CỘNG của đếm từ". REDUCE-CỘNG xuất hiện lần cuối ở `s02-04`, cách đây năm mạch.
- **`s07-10`:** đổi thứ tự hai dòng kiểm và thêm vế cận: $q_\omega=16$, $\sum_\omega q_\omega^2=4\cdot16^2=1024=4\cdot4^4$, và $2N^2/q=32/16=2=\rho$, cùng trong một công thức hiển thị. Như vậy "bằng cận" có số để đối chiếu.
- **Ghi chú diễn giả `s07-03`:** nửa câu "lượng truyền không phụ thuộc giá trị phần tử: tốt nhất bằng xấu nhất".

---

## 5. Ngân sách trang và số đếm

Không thêm, không bỏ trang; mạch 7 giữ 11 trang, phần giảng giữ 72 trang.

| Trang | Hiện tại | Sau sửa (ước) | Trần | Ghi chú |
|---|---|---|---|---|
| `s07-00` | — | — | — | đổi chữ, không đổi số đếm |
| `s07-01` | 29 | 29 | 30 | mọi thêm vào nằm trong nhãn hình ≤ 5 âm tiết |
| `s07-02` | 30 | 32 | 40 | |
| `s07-03` | 40 | 40 | 40 | thêm công thức hiển thị |
| `s07-04` | 47 | ≈ 46 | 50 | bước 2 viết lại, công thức `aligned` |
| `s07-07` | 27 | ≈ 32 | 40 | |
| `s07-08` | 38 | ≈ 40 | 40 | bù bằng bỏ "Khối vuông:" nếu cần |
| `s07-09` | 27 | 27 | 30 | |

Cần đo lại bằng `lec02/chk-sb-dem.py`.

---

## 6. Chấm điểm

Mục Kể lại như sinh viên chưa làm được đầy đủ. Còn thiếu:
- nghĩa đôi của "một công việc";
- ràng buộc $N(s+t)\le q_\omega$ ở bước 2 cận dưới;
- khối và cỡ khối của reducer khối vuông;
- các thừa số $2N^2$, $N^2$ trong $H_1+H_2$.

Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" chưa được từ 9 trở lên. So với vòng trước, nhánh (a) đã kể lại được trọn, và hai mạch nối (cận dưới → khối vuông, $g=N$ → theo ô) đã có trên mặt trang.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 9 |
