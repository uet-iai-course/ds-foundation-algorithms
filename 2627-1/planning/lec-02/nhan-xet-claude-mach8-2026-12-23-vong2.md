# Nhận xét của Claude CLI (thay Codex): mạch 8 "Tổng kết", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d163b2b` cộng thay đổi chưa commit; 8 trang (lec02-s08-00, lec02-s08-01, lec02-s08-02, lec02-s08-03, lec02-s08-04, lec02-s08-05, lec02-s08-06, lec02-s08-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach8-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 7,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 8) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/8

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Nhận xét bản sửa — Mạch 8 «Tổng kết» (lec02-s08-00 … lec02-s08-07)

## Kể lại như sinh viên

*Tôi chỉ dựa vào ảnh và chữ trên 8 trang của mạch này. Ký hiệu đã học ở các mạch trước được coi là đã biết. Chỗ nào mặt trang của mạch 8 không đủ để kể lại thì ghi rõ.*

### 1. Ý đồ của phần này

Cả ba bài toán (đếm từ, nhân ma trận với véc-tơ, nhân hai ma trận) đều tính những tổng có số hạng nằm rải ở nhiều máy. Với mỗi bài phải chọn một khóa để gom đủ số hạng của từng tổng về một chỗ, rồi đếm xem phải đọc bao nhiêu ($I$) và gửi bao nhiêu ($H$) (lec02-s08-00, lec02-s08-01). Phần này đi theo thứ tự: câu hỏi trung tâm cùng ba ví dụ hình → bảng sáu thuật toán → một bất biến chung và các cận chi phí → bài tập so sánh ba cách nhân hai ma trận ở $N=12$ → câu hỏi tự kiểm tra, bài tập về nhà, tài liệu.

- **Vì sao phải giảm lượng gửi**, tức là dữ liệu lớn hơn một máy còn mạng thì chậm và dùng chung: **không rút ra được từ trang chiếu** (lec02-s08-00, lec02-s08-01). Trên trang chỉ có nhãn «gom qua mạng».

### 2. Từng phương pháp

| Phương pháp | Ý tưởng (một câu) | Kể từng bước bằng lời | Vì sao giải được | Khác cách trước ở đâu |
|---|---|---|---|---|
| Đếm từ (khóa $w$) | Mọi lần gặp một từ về cùng một hộp. | Máy 1 đọc «mèo chó mèo», máy 2 đọc «chó chim». Hai cặp (chó, 1) đi qua mạng về hộp «chó: 2» (lec02-s08-01). | Kể được: không máy nào có đủ hai lần «chó». | — |
| Combine | Gộp các cặp cùng khóa ngay tại máy rồi mới gửi. | Máy 1 gửi (mèo, 2) thay cho hai cặp (mèo, 1), nên còn 4 cặp thay vì 5 (lec02-s08-01). | Kể được vì sao $H$ giảm. Vì sao kết quả vẫn đúng thì kể được một phần nhờ dòng «⊕ kết hợp, giao hoán» ở lec02-s08-03. | Gửi ít cặp hơn, đầu ra như cũ. |
| Trung bình | **Không rút ra được từ trang chiếu** (lec02-s08-02). | Trên trang chỉ có «$\mu=5$; chia ở cuối». Gửi cái gì (cặp tổng–số lượng), lấy từ dữ liệu nào, và vì sao gửi trung bình cục bộ thì ra 6: đều không có. | Không kể được. | Không kể được. |
| $Av$ theo hàng (khóa $i$) | Reducer của hàng $i$ cộng các tích của hàng đó. | Hàng 4 cho các tích 1, 2, 0, 8, cộng lại được $y_4=11$ (lec02-s08-01). | Kể được: «$a_{ij}$ góp vào $y_i$». | — |
| $Av$ theo dải | Cắt cột của $A$ và cắt $v$ ở cùng chỗ, mỗi phần chỉ cần đoạn $v$ của mình. | Có vạch đứt giữa $v_1,v_2$ và $v_3,v_4$, nhãn «2 dải», «I: 32 còn 24». **Vì sao 32 và vì sao 24 thì không rút ra được từ trang chiếu** (lec02-s08-01, lec02-s08-02): không có hình tác vụ đọc $v$, không có phép tính $16+4\cdot4$ hay $16+4\cdot2$. | Kể được một phần. | Đọc ít hơn. Bộ nhớ nhỏ hơn thì không có trên trang. |
| $AB$ theo ô (khóa $(i,k)$) | Mỗi ô một reducer, nhận trọn hàng $i$ của $A$ và cột $k$ của $B$. | Ô (1, 3) viền đậm, dải hàng 1 của $A$, dải cột 3 của $B$; «một việc, q = 8: 128 = cận» (lec02-s08-01). «Mỗi phần tử tới $N$ ô» (lec02-s08-02). | Kể được. Riêng $2N^3$ là «$2N^2$ phần tử × $N$ ô» thì phải tự ghép. | — |
| Nhóm hàng–cột (khóa $(\hat\imath,\hat k)$) | Một reducer tính cả một khối của $AB$. | **Không rút ra được từ trang chiếu** (lec02-s08-01, lec02-s08-02). Không hình nào vẽ reducer của nhóm. Khối 2×2 ở khung 3 lại thuộc *hai công việc*, nên dễ lẫn hai thuật toán. | Chỉ biết kết luận «$g$ bản sao thay cho $N$, bằng cận». | Ít bản sao hơn. Đổi lại reducer phải lớn hơn: phải tự suy. |
| Hai công việc (khóa $(\hat\imath,\hat\jmath,\hat k)$) | Reducer chỉ nhận một khối của $A$ và một khối của $B$, tính tổng bộ phận; việc thứ hai cộng các tổng bộ phận. | Khối (1, 2) nhận «khối 2×2 của A», «khối 2×2 của B», nhãn «thêm nhóm j», «tổng bộ phận 96 < 128» (lec02-s08-01). **Việc 2 cộng những gì, cộng mấy tổng mỗi ô: không rút ra được từ trang chiếu** (lec02-s08-01). Trên hình không có mũi tên nào gộp tổng bộ phận. | Kể được nhờ ghép hai trang: cận chỉ áp dụng khi «reducer tính trọn ô» (lec02-s08-03), còn ở đây «reducer chỉ tính tổng bộ phận» (lec02-s08-02). Đây là chỗ tiến bộ rõ nhất so với bản trước. | Cùng $q=8$ gửi 96 thay vì 128. |
| Cận một công việc | Không thuật toán một công việc nào (reducer tính trọn ô) gửi dưới $4N^4/q$. | Chỉ có câu kết luận (lec02-s08-03). **Vì sao thì không rút ra được từ trang chiếu**: không có ý «reducer cỡ $q$ chỉ phủ được tối đa $q^2/4N^2$ ô». | Kể được kết luận và điều kiện áp dụng. | — |
| Bất biến chung | Với mỗi khóa, phép ⊕ của các giá trị đang nằm trên mọi máy không đổi. | Bảng bốn bước, mỗi bước kèm điều kiện giữ bất biến (lec02-s08-03). **«Không đổi» so với cái gì (có bằng $c(w)$ hay $y_i$ không), và bất biến nào dùng cho $AB$: không rút ra được từ trang chiếu** (lec02-s08-03). | Kể được một phần, và chỉ cho các bài tổng theo khóa. | — |

### 3. Từng công thức chính

- **«5 còn 4 cặp», «$y_4=11$»** (lec02-s08-01): kể được. Đó là số cặp gửi đi, và tổng của bốn tích.
- **«I: 32 còn 24»** (lec02-s08-01, lec02-s08-02): $I$ là lượng đọc. Thành phần «16 bản ghi + 4 tác vụ × 4 số $v$», rồi «× 2 số $v$»: **không rút ra được từ trang chiếu**.
- **$H=2N^3$** (lec02-s08-02): «mỗi phần tử tới $N$ ô» giải thích được thừa số $N$. Thừa số $2N^2$ (số phần tử của $A$ và $B$) thì phải tự ghép.
- **$H=4N^4/q$** (lec02-s08-02): ghép được nếu sinh viên đọc tiếp $q=2N^2/g$ ở lec02-s08-04: $H=2gN^2=4N^4/q$. Trên chính trang này thì **không rút ra được**.
- **$H=3\sqrt2N^3/\sqrt q$** (lec02-s08-02): số 3 = 2 phần bản sao + 1 phần tổng bộ phận. Ý này chỉ đoán được qua dòng «864 + 432» ở lec02-s08-04. Ở khung 3 của lec02-s08-01, con số 96 không được tách thành 64 + 32.
- **Bất biến «⊕ giá trị chờ gửi … không đổi»** và **Reduce $=\phi(\bigoplus L)$** (lec02-s08-03): $\phi$ là gì (ví dụ chia $s/c$): **không rút ra được từ trang chiếu**.
- **$\sum_p|\mathcal K(Z_p)|\le H\le|Z|$** (lec02-s08-03): $\mathcal K(Z_p)$ và $|Z|$ đo gì, và hai đầu là trường hợp tốt nhất, xấu nhất: **không rút ra được từ trang chiếu**.
- **$H\ge4N^4/q$** (lec02-s08-03): kể được kết luận. Từng thừa số đến từ đâu: không rút ra được.
- **Cột $H\cdot q$, $\rho\ge288/32=9$** (lec02-s08-04): dòng kết luận giờ nói rõ «$Hq=4N^4$, đạt cận», kể được. $\rho$ là số bản sao mỗi phần tử, $288=2N^2$: không ghi trên trang.
- **$(s,s_2,c)$, $\phi=s_2/c-(s/c)^2$** (lec02-s08-05): $s_2$ là tổng bình phương: **không rút ra được từ trang chiếu**.
- **$\beta=10$, $I=2\cdot10^7$** (lec02-s08-05): chỉ có đáp số, không có bước $10^6/10^5$ và $10^7+100\cdot10^5$.

**Tóm lại:** so với bản trước, sinh viên giờ kể được *vì sao hai công việc thoát được cận* và *so cùng $q$*. Họ vẫn chưa kể được cơ chế của trung bình, của nhóm hàng–cột, cách tính $I$ của theo dải, và cấu tạo của $96 = 64 + 32$.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|
| Đưa «vấn đề trung tâm» lên trước, đổi thứ tự danh sách mục (lec02-s08-00) | **Đã làm, tốt** | Thứ tự giờ là câu hỏi → ví dụ → bảng → đánh giá → bài tập. |
| Nhắc lại vì sao cần làm (400 TB, 1 000 máy) | **Chưa làm** | Phụ đề và lec02-s08-01 vẫn chưa nói vì sao phải gửi ít. |
| Khung 3: so cùng $q$ | **Đã làm, khá tốt** | Cùng $q=8$: 128 so với 96, câu chốt ở lượt bấm 4. Lỗi nặng nhất của bản trước (64 ở $q=16$ đặt cạnh 96 ở $q=8$) đã hết. Chưa làm biểu đồ $H$ theo $q$, nhưng cách mới cũng đủ. |
| Nói rõ 128 là $H$ thực của theo ô | **Đã làm** | «một việc, q = 8: 128 = cận» đặt trên hình ô (1, 3). |
| Khung 2: vẽ tác vụ đọc nửa $v$ | **Làm một phần** | Có vạch đứt và nhãn $v_1,v_2\,|\,v_3,v_4$, «2 dải». Không có tác vụ nào đang đọc, nên con số 24 không suy ra được. |
| Khung 3: hai khối không trông như cột/hàng; cho thấy tổng bộ phận | **Chưa đạt** | «Khối 2×2 của A» vẫn vẽ thành thanh đứng hẹp, «khối 2×2 của B» thành thanh ngang dẹt. Hai khung nét đứt lệch nhau không ghi $\hat\jmath$. Không có mũi tên «việc 2 cộng». |
| Bảng có cột Khóa | **Đã làm** | Khóa ghi trong cột 1. Dấu ngoặc kép «((i, k))» hơi rối. |
| Bảng có cột $q$, cùng cỡ $N=4$, số thực | **Chưa làm** | Ba dòng $AB$ chỉ còn công thức, không có số. Ba dòng đầu lại chỉ có số. |
| Bỏ dấu ≥/≤ mang nghĩa khác nhau | **Đã làm, tốt** | lec02-s08-02 dùng «=». lec02-s08-03 viết rõ «không dưới», «không quá». |
| Trang «một bất biến, ba giả thiết» | **Làm một phần** | Có bất biến và bảng «Bước – Giữ nhờ» (lec02-s08-03). Thiếu hình đường ống với ba làn ví dụ, thiếu trực giác của cận, thiếu dòng thời gian. Bất biến không áp dụng cho $AB$. |
| Chuỗi cải tiến «điểm nghẽn → đổi gì» | **Làm một phần** | Cột «Vì sao» có ý đổi gì («$g$ bản sao thay cho $N$», «dải chỉ cần đoạn $v$»). Không có điểm nghẽn, không phân biệt dòng gốc với dòng cải tiến. |
| Thêm cột phép tính, chú giải ký hiệu, ngoặc dưới cho $H$ | **Chưa làm** | |
| Bỏ nội dung chưa suy ra ($I=2N^2+gN^2$, «nhỏ nhất ở $P=\sqrt n$») | **Đã làm** | Nhưng bỏ luôn dòng cộng $n$ số. Vì vậy **thời gian pha và mức tăng tốc**, một mục tiêu học tập ở lec02-s01-03, không còn trong tổng kết. |
| Ví dụ trung bình $(6,2)\oplus(9,1)$ ghi nguồn, có bẫy «6 ≠ 5» | **Lùi lại** | Ví dụ bị bỏ hẳn, chỉ còn «$\mu=5$; chia ở cuối». |
| lec02-s08-04: viết đủ câu hỏi, giải thích cột $H\cdot q$, thêm dòng «nhóm ở $q\le32$» | **Làm một phần** | Đã thêm công thức $H$, $q$ của hai họ thuật toán và câu kết luận về $Hq=4N^4$: tốt. Câu hỏi vẫn nén. Dòng «nhóm ở $q\le32$» chưa có. |
| lec02-s08-05: đáp án hiện theo lượt bấm | **Đã làm** | Đáp án chỉ có đáp số, không có lý do. $s_2$ không được định nghĩa. |
| Gộp lec02-s08-06 với lec02-s08-07; sửa 02.9, 02.14 | **Chưa làm** | Mạch vẫn 8 trang. Phần giảng vẫn 72/72. |

---

## Điểm mạnh của bản sửa

- lec02-s08-01 là trang tổng kết tốt. Ba khung, mỗi khung một khóa (từ, hàng, ô/khối), dùng đúng ba ví dụ đã học, mỗi khung kết bằng một con số. Câu chốt «cùng $q=8$, $N=4$: hai công việc gửi 96, dưới cận 128 của một công việc» đúng và so sánh công bằng.
- Ghép lec02-s08-02 («reducer chỉ tính tổng bộ phận») với lec02-s08-03 («một công việc, reducer tính trọn ô») trả lời được câu hỏi khó nhất của bài: vì sao hai công việc thấp hơn cận.
- lec02-s08-04 giờ có sẵn công thức và câu kết luận giải thích cột $H\cdot q$. Tôi đã kiểm lại mọi số: $3456\cdot24=864\cdot96=82944=4\cdot12^4$; $1296\cdot32=41472$; $\rho\ge9$; $H\ge2592$. Tất cả đều đúng.
- Không lặp phần ứng dụng, không có mã nguồn. Dòng «Bài 03, PageRank» chỉ là cầu nối sang bài sau: đúng quy tắc.

---

## Đối chiếu trình tự NT-DSFA-14

Mạch tổng kết không có thuật toán mới. Trình tự lớn giờ đã đúng: bài toán (lec02-s08-01) → ví dụ (ba khung) → các thuật toán (lec02-s08-02) → đánh giá (lec02-s08-03) → bài tập (lec02-s08-04). Còn các chỗ lệch sau:

1. **Bước «đánh giá» thiếu ba trục.**
   - *Thời gian:* $T_P$, mức tăng tốc, $n$ / $N^3$ phép nhân, $N^2(g-1)$ phép cộng.
   - *Bộ nhớ:* $N$ → $N/\beta$ mỗi tác vụ; $q$ mỗi reducer.
   - *Tốt nhất / xấu nhất:* hai đầu của khoảng Combine không được gọi tên; lệch tải không xuất hiện.

   (lec02-s08-03)
2. **Bất biến chỉ phủ các bài «tổng theo khóa».** Với theo ô và nhóm, bất biến đã dạy là «$L_{(i,k)}$ gồm đúng hàng $i$, cột $k$» (lec02-s06-04). Với hai công việc là «mỗi $x_{i\hat\jmath k}$ đủ các $j$ của nhóm $\hat\jmath$». Cả hai đều không có ở lec02-s08-03, nên tính đúng của ba thuật toán $AB$ không được tổng kết.
3. **«Cải tiến» chưa thành chuỗi.** Ở lec02-s08-02, dòng gốc (đếm từ, theo hàng, theo ô) và dòng cải tiến (Combine, dải, nhóm, hai việc) xếp ngang hàng. Lại còn gộp từng cặp («Combine, trung bình», «theo hàng, dải»), nên không thấy được *điểm nghẽn → đổi gì*.
4. **Tính chất bài toán** «mỗi số hạng góp vào 1 hay $N$ tổng» (lec02-s01-11) quyết định việc phải nhân bản. Khung 3 của lec02-s08-01 chưa nói ra tính chất này.
5. **Bài tập không đứng cuối mạch.** Sau lec02-s08-04 còn câu hỏi tự kiểm tra, bài tập về nhà và tài liệu tham khảo. «Bài 03» lại đứng trước mạch 9.
6. **Hình không hiện dần ở lec02-s08-02 và lec02-s08-03.** Sáu dòng bảng và bốn bước bất biến hiện cùng lúc.
7. Ứng dụng, mã nguồn: **đúng quy tắc**.

---

## Vấn đề còn lại theo trang

**lec02-s08-00.** Phụ đề chỉ nêu cách làm (chọn khóa), không nêu lý do (gửi qua mạng tốn kém).

**lec02-s08-01.**
- Khung 1: nhãn «5 còn 4 cặp» không ghi đó là $H$. Câu hỏi đầu trang hỏi cả «đọc» lẫn «gửi», nên nên ghi $H$ (xanh lam) và $I$ (cam), đúng màu của lec02-s08-02.
- Khung 2: «I: 32 còn 24» không có phép tính. Hình đang vẽ chuyện khác (tích hàng 4), không vẽ lượng đọc.
- Khung 3:
  - Hai «khối 2×2» vẽ thành hai thanh không vuông.
  - Hai khung nét đứt không có nhãn $\hat\jmath=1$, $\hat\jmath=2$.
  - Không có bước việc 2 cộng.
  - Con số 96 không được tách thành $64+32$, nên sinh viên không thấy cái giá phải trả (phải gửi thêm tổng bộ phận).
- Không khung nào vẽ *nhóm hàng–cột*, dù thuật toán này «bằng cận» ở lec02-s08-02.

**lec02-s08-02.**
- Cột «Kết quả» vẫn không đồng loại:
  - một đầu ra, «$(w,c(w))$»;
  - số ví dụ, «5 còn 4», «32 còn 24»;
  - công thức tổng quát, cho ba dòng $AB$.
- Ba dòng $AB$ không có số ở $N=4$, nên không nối được với 128, 96 của trang trước. Dòng «nhóm» không có số 64 ở $q=16$.
- Dòng «Combine, trung bình» gộp hai ý khác nhau. Mất cái bẫy «trung bình cục bộ cho 6».
- Không có lượt bấm.

**lec02-s08-03.**
- Câu bất biến mơ hồ. «Chờ gửi» không đúng ở bước phân phối và Reduce, và câu không nói «bằng đầu ra cần tính».
- Dòng Map ghi «mỗi vị trí ở đúng một phần». Đó là việc của CHIA-ĐẦU-VÀO; nên nói «mỗi số hạng được đọc đúng một lần: không mất, không trùng».
- $\phi$, $\mathcal K(Z_p)$, $|Z|$ không có chú giải.
- Cận không kèm trực giác.
- Một phần ba dưới trang còn trống.

**lec02-s08-04.**
- Câu hỏi ghi «$g=3$» nhưng dòng đầu dùng $g=N=12$. Câu «cận ở $q=32$» chưa nói lý do (bộ nhớ reducer chỉ giữ 32 giá trị).
- **Bẫy đọc bảng:** cột $H$ cho thấy nhóm gửi 864, ít hơn 1296 của hai công việc. Không có dấu nào cho biết nhóm cần $q=96$, gấp ba mức cho phép. Đây chính là lỗi «so khác $q$» đã sửa ở lec02-s08-01, nay quay lại ở trang này.
- Với $q\le32$, nhóm phải có $g\mid12$ và $288/g\le32$, tức $g=12$, tức là theo ô với $H=3456$. Như vậy hai công việc chỉ gửi $1296/3456=0{,}375$ so với một công việc *làm được thật*. Trang chưa nêu ý này.

**lec02-s08-05.**
- Đáp án trơn, không có lý do.
- $s_2$ chưa được định nghĩa.
- «mỗi phần trọn khối» ở câu 1 khó hiểu.
- Trang còn hơn nửa chỗ trống.

**lec02-s08-06.**
- 02.9 (giá trị phân biệt, nội dung của mạch 3) vẫn xếp ở mục 7.
- «02.14 (trên lớp: b, c)» không có trang nào ở mạch 9.

**lec02-s08-07.** Ít nội dung, nên gộp với lec02-s08-06.

---

## Đề xuất (giữ trần 72 trang)

Mạch 1–8 hiện có $11+12+10+8+5+7+11+8=72$ trang, đúng trần. Các đề xuất dưới đây **không thêm trang**: gộp lec02-s08-06 với lec02-s08-07 (bớt 1), mọi bổ sung khác nằm trong chỗ trống của các trang có sẵn. Mạch 8 còn 7 trang, phần giảng còn 71/72.

| Mới | Từ trang | Thay đổi |
|---|---|---|
| 1 | lec02-s08-00 | Thêm nửa câu lý do |
| 2 | lec02-s08-01 | Ghi chi tiết phép tính vào ba khung, vẽ lại khung 3 |
| 3 | lec02-s08-02 | Bảng chuỗi cải tiến, số ở $N=4$, hiện theo nhóm |
| 4 | lec02-s08-03 | Thêm ví dụ cho bất biến, bất biến của $AB$, trực giác cận, thời gian/bộ nhớ |
| 5 | lec02-s08-05 (đưa lên trước) | Câu hỏi tự kiểm tra có lý do ngắn |
| 6 | lec02-s08-04 (thành trang bài tập cuối) | Cột «vừa $q\le32$?», dòng kết luận thứ hai |
| 7 | lec02-s08-06 + lec02-s08-07 (**gộp**) | Bài tập về nhà, tài liệu, Bài 03 |

### Trang 1 (lec02-s08-00)

Phụ đề: «Mỗi đầu ra là một tổng có số hạng rải khắp cụm 1 000 máy; chọn khóa gom đủ số hạng, gửi qua mạng ít nhất.»

### Trang 2 (lec02-s08-01): ba khung, mỗi khung có phép tính

- **Khung 1:** lượt bấm đầu cho máy 1 phát (mèo, 1), (chó, 1), (mèo, 1). Lượt sau chập hai cặp (mèo, 1) thành (mèo, 2). Nhãn dưới khung: «$H$: 5 → 4 cặp».
- **Khung 2:** giữ hàng 4 «1 + 2 + 0 + 8 → $y_4=11$». Thêm dưới lưới bốn hộp tác vụ $A_{11},A_{12},A_{21},A_{22}$, mỗi hộp kèm một thanh $v$ bốn ô.
  - Lượt a: mọi ô $v$ đều tô; nhãn «$I=16+4\cdot4=32$».
  - Lượt b: $A_{11},A_{21}$ chỉ tô $v_1,v_2$, còn $A_{12},A_{22}$ chỉ tô $v_3,v_4$; ô thừa gạch xám; nhãn «$I=16+4\cdot2=24$».
- **Khung 3** ($N=4$, $q=8$). Vẽ $A$ (4×4) bên trái, $B$ (4×4) phía trên, $AB$ ở giữa.
  - Lượt a (theo ô): ô (1, 3), hàng 1 của $A$ và cột 3 của $B$ tô màu. Nhãn «$q=4+4=8$; mỗi phần tử tới 4 ô: $H=32\cdot4=128$ = cận».
  - Lượt b (hai việc): khối (1, 2) của $AB$ có hai reducer.
    - Reducer $\hat\jmath=1$, màu đậm: $A$ hàng 1–2 × cột 1–2 và $B$ hàng 1–2 × cột 3–4; mỗi khối vẽ **vuông** 2×2 ngay trên ma trận của nó; nhãn «4 + 4 = 8».
    - Reducer $\hat\jmath=2$, màu nhạt: $A$ hàng 1–2 × cột 3–4 và $B$ hàng 3–4 × cột 3–4.
    - Trong ô (1, 3), vẽ hai thẻ $x_{1\hat1 3}$, $x_{1\hat2 3}$ có mũi tên «việc 2 cộng» về $(AB)_{13}$.
    - Nhãn: «$H=\underbrace{64}_{2\text{ bản sao}}+\underbrace{32}_{\text{tổng bộ phận}}=96<128$».
- Giữ câu chốt hiện có.

### Trang 3 (lec02-s08-02): chuỗi cải tiến, cùng $N=4$

Mỗi lượt bấm hiện một nhóm: đếm từ, rồi $Av$, rồi $AB$. Dòng cải tiến thụt vào, có mũi tên ↳.

| Thuật toán (khóa) | Điểm nghẽn → đổi gì | Ví dụ | Công thức | Vì sao đúng |
|---|---|---|---|---|
| đếm từ ($w$) | — | $H=5$ | $H=\sum\ell_i$ | mọi cặp của $w$ về một Reduce |
| ↳ Combine | gửi (mèo, 1) hai lần → gộp tại máy | $H=4$ | $\sum_p\lvert\mathcal K(Z_p)\rvert\le H$ | ⊕ kết hợp, giao hoán |
| ↳ trạng thái $(s,c)$ | trung bình cục bộ: $(3+9)/2=6\ne5$ → gửi (6, 2), (9, 1) | (15, 3) → 5 | $\phi(s,c)=s/c$ | chia ở cuối |
| $Av$ theo hàng ($i$) | — | $I=32$, $y_4=11$ | $I=n+mN$ | $a_{ij}$ chỉ góp vào $y_i$ |
| ↳ dải | $v$ 8 TB không vừa máy → cắt $\beta$ đoạn | $I=24$ | $I=n+mN/\beta$ | cột $j$ chỉ cần $v_j$ |
| $AB$ theo ô ($(i,k)$) | — | $H=128$, $q=8$ | $2N^3=2N^2\cdot N$ | mỗi phần tử tới $N$ ô |
| ↳ nhóm ($(\hat\imath,\hat k)$) | $2\cdot10^9$ cặp → reducer tính một khối | $H=64$, $q=16$ | $2N^2\cdot g=4N^4/q$ | $g$ bản sao thay $N$; bằng cận |
| ↳ hai việc ($(\hat\imath,\hat\jmath,\hat k)$) | cận một việc → tính tổng bộ phận | $H=64+32$, $q=8$ | $3gN^2$ | việc 2 cộng $g$ tổng mỗi ô |

### Trang 4 (lec02-s08-03): đánh giá đủ trục

- Viết lại bất biến: «Từ sau Map đến trước Reduce, với mỗi khóa $\kappa$: ⊕ mọi giá trị của $\kappa$ đang nằm trên các máy **bằng** ⊕ mọi số hạng của tổng ($c(w)$, $y_i$, $(s,c)$)».
- Thêm một cột ví dụ vào bảng bốn bước, mỗi ô một làn số:
  - mèo: $[1,1]\to[2]\to[2]\to2$;
  - $y_4$: $[1,2]\,|\,[0,8]\to[3]\,|\,[8]\to[3,8]\to11$.
- Thêm một dòng cho $AB$: «theo ô, nhóm: reducer nhận đủ hàng $i$, cột $k$; hai việc: $x_{i\hat\jmath k}$ đủ các $j$ của nhóm $\hat\jmath$, việc 2 cộng $g$ tổng».
- Thêm trực giác cho cận, ngay dưới dòng cận: «reducer cỡ $q$ giữ trọn $s$ hàng, $t$ cột: $s+t\le q/N$, phủ $\le q^2/4N^2$ ô. $N=4$: $q=8$ → 1 ô, cần 16 reducer × 8 = 128; $q=16$ → 4 ô, cần 4 × 16 = 64». Hai con số này khớp đúng với lec02-s08-01.
- Thêm dòng «Thời gian, bộ nhớ»:
  - $T_P=(\underbrace{n/P-1}_{\text{mỗi máy}}+\underbrace{P-1}_{\text{bước cuối}})\tau$, cần Combine;
  - $Av$: bộ nhớ $N\to N/\beta$; $AB$: $N^3$ phép nhân ở mọi cách, hai việc thêm $N^2(g-1)$ phép cộng.
- Ghi nhãn «tốt nhất» và «xấu nhất» vào hai đầu khoảng Combine, thêm một vế «lệch tải: pha Reduce $\ge(c(w^*)-1)\tau$».

### Trang 5 (lec02-s08-05, đưa lên trước bài tập)

Mỗi đáp án kèm nửa dòng lý do:

1. «$F_A+mF_v$: mỗi tác vụ đọc phần của mình và cả $v$».
2. «$s_2=\sum x^2$; ⊕ cộng từng thành phần nên kết hợp, giao hoán».
3. «$\beta\ge10^6/10^5=10$; $I=10^7+100\cdot10^5$».

### Trang 6 (lec02-s08-04, bài tập cuối mạch)

- Câu hỏi: «$N=12$, reducer giữ tối đa 32 giá trị. Tính $H$, $q$ của theo ô ($g=12$), nhóm ($g=3$), hai việc ($g=3$); so với cận một việc ở $q=32$».
- Thêm cột «vừa $q\le32$?»: ✓ / ✗ / ✓ / —. Ô ✗ của nhóm tô đỏ nhạt.
- Thêm lượt bấm 6: «một việc vừa $q\le32$: $288/g\le32$, $g\mid12$ ⇒ $g=12$, $H=3456$; hai việc 1296 ≈ 0,37 lần».

### Trang 7 (gộp lec02-s08-06 và lec02-s08-07)

- Bảng bài tập rút còn hai dòng «trên lớp / về nhà». Chuyển 02.9 về mục 3, kiểm lại 02.14.
- Ba tài liệu, mỗi tài liệu một dòng.
- Câu nối «Bài 03: PageRank lặp $y=Av$, dùng lại theo dải».

---

## Chấm điểm

Lần trước: 7 · 5 · 6 · 6 · 6,5 · 5,5 · 6,5. Mục Kể lại như sinh viên chưa làm được đầy đủ: thiếu trung bình, nhóm, $I$ của dải, cấu tạo của 96, và lý do của cận. Vì vậy không tiêu chí nào đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7 |
