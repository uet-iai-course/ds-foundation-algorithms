# Nhận xét của Claude CLI (thay Codex): mạch 5 "Kết nối dùng chỉ mục, trộn, băm và băm lai", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `911985b` cộng thay đổi chưa commit; 18 trang (lec13-s05-00, lec13-s05-01, lec13-s05-02, lec13-s05-03, lec13-s05-04, lec13-s05-05, lec13-s05-06, lec13-s05-07, lec13-s05-08, lec13-s05-09, lec13-s05-10, lec13-s05-11, lec13-s05-12, lec13-s05-13, lec13-s05-14, lec13-s05-15, lec13-s05-16, lec13-s05-17).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-22-vong5.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Kết nối dùng chỉ mục, trộn, băm và băm lai" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/5

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Phần giảng đang đúng trần 72 trang (NT-DSFA-15): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Cải tiến và thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1. Không `fragment` ngoài ví dụ chạy tay ngay sau listing.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 18 trang của phần này, đúng thứ tự trình chiếu (lec13-s05-00, lec13-s05-01, lec13-s05-02, lec13-s05-03, lec13-s05-04, lec13-s05-05, lec13-s05-06, lec13-s05-07, lec13-s05-08, lec13-s05-09, lec13-s05-10, lec13-s05-11, lec13-s05-12, lec13-s05-13, lec13-s05-14, lec13-s05-15, lec13-s05-16, lec13-s05-17), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa mạch 5: Kết nối dùng chỉ mục, trộn, băm và băm lai (lec13-s05-00 → lec13-s05-17)

## Tóm tắt

**Vòng này không có thay đổi nào thấy được trên mặt trang.** Tôi so từng trang (cả ảnh lẫn `mach.md`) với những gì `nhan-xet-truoc.md` ghi lại. Kết quả:
- Mọi câu chữ, công thức, bảng số và hình đều giữ nguyên.
- Mọi chỗ hổng mà nhận xét trước nêu vẫn còn, kể cả những chỗ dễ thấy: s05-00 vẫn có "quan hệ dựng" trong danh sách điều kiện; $n_h$ vẫn chưa được định nghĩa; dải giữa ở s05-15 vẫn không ghi nhãn $n_h=4$; vẫn có hai thủ tục trùng tên `PHÂN-HOẠCH-LAI` ở s05-16.
- Nhận xét trước cũng ghi "vòng này gần như không thay đổi". Như vậy đã **hai vòng liền** các đề xuất chưa lên trang.

Nên kiểm tra quy trình trước: bản sửa đã được ghi vào tệp nguồn của bài giảng chưa, đã dựng lại HTML chưa, ảnh có được chụp lại sau khi dựng không.

Lần đọc này có thêm bốn điểm mới, nêu ở mục "Điểm mới". Đáng chú ý nhất là một lỗi trong chính đề xuất trước: câu "băm lai lợi khi định vị rẻ (flash)" sai với số liệu của bài. Tính lại thì băm lai chỉ thắng lô 5 khi $t_S<0{,}31\,t_T$. Flash ($t_S=2t_T$) vẫn chọn lô 5.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 18 trang, cộng với những gì mạch 1–4 đã dạy.)*

### 1. Ý đồ của phần này

Mạch 4 dừng ở kết nối theo khối. Cách này dùng được với mọi θ, nhưng phải quét lại quan hệ trong nhiều lần: với $M=3$, bảng đăng ký học bị quét 100 lần, mất 4 810 ms. Mạch 5 đưa ra ba cách tìm cặp khớp mà không cần quét lại, mỗi cách đổi một điều kiện lấy tốc độ:
- **dùng chỉ mục:** có chỉ mục trả lời θ;
- **trộn:** hai bảng đã sắp;
- **băm:** θ là so bằng, nên chia được cả hai bảng bằng cùng một hàm băm.

Cuối mạch là băm lai: dùng phần bộ nhớ còn trống trong lúc phân hoạch để giữ hẳn một phân hoạch của quan hệ dựng.

Mạch này giúp trả lời "khi nào dùng cách nào" ở các mức khác nhau:
- **Chỉ mục:** trả lời được từ trang. Thắng quét khi $n_r\le3$ nếu nút trong đã ở bộ đệm, $n_r\le1$ nếu bộ đệm rỗng (s05-04).
- **Trộn:** trả lời được một nửa. Đã sắp thì tốn 2 050 ms, thắng theo khối (4 810 ms). Chưa sắp thì tốn 34 654 ms, thua theo khối, nhưng trang không viết câu so sánh này ra (lec13-s05-09).
- **Băm:** trả lời được (s05-14). Thua theo khối với bảng mẫu ($M=20$ và $M=3$); thắng 2,5 lần khi hai bảng gấp 100.
- **Băm lai:** **không rút ra được từ trang chiếu** (lec13-s05-17). Trên trang, băm lai thua lô 5 và thua cả theo khối. Dòng *Diễn giải* "lợi khi $M\gg\sqrt{b_sb_b}$" còn mâu thuẫn với chính ví dụ: $M=25$ đã gấp 2,5 lần $\sqrt{100}=10$ mà băm lai vẫn thua.

### 2. Từng phương pháp

**a) Kết nối dùng chỉ mục (s05-01 → s05-04)**
- *Ý tưởng:* mỗi $t_r$ đi theo chỉ mục trên $s$ xuống thẳng các $t_s$ khớp, thay cho quét cả $s$.
- *Từng bước:*
  1. Đọc $r$ theo khối.
  2. Với mỗi $t_r$, tra chỉ mục (TÌM, TÌM-KHOẢNG hay TRA-BĂM-TĨNH) để lấy tập $T$.
  3. Ghép $t_r$ với từng phần tử của $T$.
- *Vì sao giải được vấn đề:* 2 sinh viên chỉ tốn 6 lần đọc (24,6 ms), thay cho một lượt quét 400 khối (44 ms).
- *Khác theo khối:* chi phí tăng theo số bản ghi $n_r$ chứ không tăng theo kích thước $s$.
- *Không rút ra được từ trang chiếu:*
  - **"2 lượt đăng ký", tức số "+2" trong $c_s$, từ đâu ra** (lec13-s05-01, s05-04). Đó là trung bình 10 000/5 000. Hai lượt nằm ở hai khối rải rác vì chỉ mục không phân cụm, đúng chỉ mục đã gây 41 000 ms ở s01-07. Trang không nối lại với s01-07.
  - **Vì sao số hạng (1) tính một lần định vị cho mỗi khối của $r$** (lec13-s05-04).
  - **Chỉ mục nào trả lời θ nào** (lec13-s05-02). Dòng Đầu vào chỉ nói B+-Tree trả lời so bằng và so khoảng, nhưng mã giả còn gọi TRA-BĂM-TĨNH, loại chỉ trả lời so bằng.

**b) Kết nối trộn (s05-05 → s05-09)**
- *Ý tưởng:* hai bảng đã sắp theo A thì các bản ghi cùng giá trị nằm liền nhau. Chỉ cần đi một lượt song song, như TRỘN, và ghép theo từng nhóm.
- *Từng bước:*
  1. Lấy nhóm $G_s$: các bản ghi liền nhau của $s$ có cùng giá trị v.
  2. Dời $u_r$ qua các bản ghi có A nhỏ hơn v.
  3. Ghép mọi $t_r$ có A bằng v với cả nhóm.
  4. Lặp lại tới khi $s$ hết.
- Bảng chạy tay (s05-07) và bất biến (s05-08) đủ để kể lại.
- *Vì sao giải được vấn đề:* nếu đã sắp, mỗi khối chỉ đọc một lần, tổng 2 050 ms.
- *Khác chỉ mục:* dựa vào thứ tự thay cho chỉ mục; đọc tuần tự thay cho tra từng bản ghi.
- *Không rút ra được từ trang chiếu:*
  - **θ phải là so bằng** (lec13-s05-06). s06-02 và s06-04 lại ghi "so bằng" là điều kiện của trộn.
  - **Vì sao $G_s$ phải vừa bộ nhớ** (lec13-s05-06, s05-07). Mọi nhóm trong ví dụ chỉ có một bản ghi.
  - **Nguồn của 7 200/6 668 và 1 400/1 268, và việc đổi vai** (lec13-s05-09). Từ trang này $r$ là đăng ký học, nhưng trang không nói ra.

**c) Kết nối băm (s05-10 → s05-14)**
- *Ý tưởng:* chia hai bảng bằng cùng một hàm h. Bản ghi cùng A thì cùng h, nên chỉ cần ghép từng cặp $r_i$, $s_i$; các phần rời nhau nên không cặp nào bị xuất hai lần.
- *Từng bước:*
  1. PHÂN-HOẠCH $s$, rồi $r$: đọc theo lô, bỏ mỗi bản ghi vào lô ra $h(t.A)$, lô đầy thì ghi nối ra đĩa.
  2. Với mỗi i: DỰNG bảng băm $W_i$ từ $s_i$ theo một hàm $h'$ khác h.
  3. DÒ: đọc $r_i$ từng khối; mỗi $t_r$ tra thùng $h'$ của nó, so A, khớp thì xuất.
- Hình ở s05-12 cho thấy bộ nhớ giữ trọn $W_i$ và một khối đệm dò. Câu hỏi "phân hoạch nào phải vừa bộ nhớ" được trả lời ngay trên hình.
- *Vì sao giải được vấn đề:* không cần sắp. Mỗi khối chỉ đọc, ghi, rồi đọc lại.
- *Khác trộn:* thay "sắp" bằng "chia theo h"; chỉ ghép trong cùng một cặp.
- *Không rút ra được từ trang chiếu:*
  - **$n_h$ là gì** (lec13-s05-10, s05-11).
  - **Mỗi khối chứa mấy bản ghi** (lec13-s05-12). Đệm dò "1 khối" chứa d13, m5, tức 2 bản ghi. Ở mạch 2–3, sinh viên quen "mỗi khối một bản ghi".
  - **Hai số hạng $2n_h$ và kết luận "một lượt phân hoạch là đủ"** (lec13-s05-13).
  - **Cơ số 2 của q và kích thước của dòng "gấp 100"** (lec13-s05-14).
  - **Băm tốt nhất, trung bình, xấu nhất khi nào** (lec13-s05-13, s05-14).

**d) Phân hoạch đệ quy và tràn (s05-14)**
- *Ý tưởng:* $s_i$ quá lớn thì chia tiếp. Mỗi lượt chia mỗi phần thành $\lfloor M/b_b\rfloor-1$ phần.
- Sinh viên kể được định nghĩa và phép tính 6 500. Phần sau thì **không rút ra được từ trang chiếu** (lec13-s05-14):
  - q là số lượt phân hoạch;
  - cơ số $2=\lfloor3/1\rfloor-1$;
  - cách đếm này giống số lượt $p$ của sắp–trộn.
- Biến thể này không có mã giả.

**e) Kết nối băm lai (s05-15 → s05-17)**
- *Ý tưởng:* lúc phân hoạch, bộ nhớ còn trống 19 khối. Dùng chúng giữ $s_0$, để bản ghi thuộc phân hoạch 0 của $r$ dò ngay, không phải ghi ra đĩa rồi đọc lại.
- *Từng bước:*
  1. Phân hoạch $s$: bản ghi có h = 0 chèn vào $W_0$.
  2. Phân hoạch $r$: bản ghi có h = 0 tra $W_0$ và xuất ngay.
  3. Các cặp còn lại chạy như kết nối băm.
- *Khác kết nối băm:* bộ nhớ trống được dùng để chứa dữ liệu. Hình ba dải ở s05-15 cho thấy rõ: cùng 19 khối trống, đem làm lô lớn thì bớt định vị, đem giữ $s_0$ thì bớt truyền.
- *Không rút ra được từ trang chiếu:*
  - **Dải "lô 5" có $n_h=4$** (lec13-s05-15). Dòng đầu trang lại ghi $n_h=5$.
  - **Vì sao bộ nhớ còn lại là $M-n_hb_b$** (lec13-s05-16). Thật ra đó là 1 lô vào cộng $n_h-1$ lô ra.
  - **Khi nào băm lai đáng dùng** (lec13-s05-17).

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời từ mặt trang | Chỗ chưa kể được |
|---|---|---|
| $b_r(t_S+t_T)+n_rc_s$, $c_s=(h_i+2)(t_S+t_T)$ (s05-04) | (1) đọc từng khối của $r$. (2) mỗi $t_r$ tra một lần: đi qua $h_i$ nút cộng 2 khối dữ liệu, mỗi khối một lần định vị và một lần truyền. | Số "2" lấy từ đâu. Vì sao mỗi khối $r$ cần một lần định vị riêng. Ngưỡng $n_r\le3$ phải so $36{,}9\le44<49{,}2$, mà số 44 nằm ở s05-01. |
| $b_r+b_s$; $\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil$ (s05-09) | Mỗi khối đọc một lần; mỗi lô một lần định vị. | Bảng "chưa sắp" không có cách tính. |
| $r\bowtie s=\bigcup_i r_i\bowtie s_i$, kèm hai mệnh đề cùng h và rời nhau (s05-10) | Cặp khớp luôn cùng chỉ số (không sót); các phần rời nhau (không trùng). | Cận trên $n_h-1$: $n_h$ chưa được định nghĩa. |
| $(n_h+1)b_b\le M$ (s05-11) | Một lô vào cộng $n_h$ lô ra phải vừa bộ nhớ. | Đứng chung một dòng với "mỗi $s_i$ vừa bộ nhớ", giả thiết của pha khác. |
| $n_h\ge\lceil b_s/M\rceil$, …, $M\gtrsim\sqrt{b_sb_b}$ (s05-13) | Mỗi $s_i$ phải vừa M, nên cần ít nhất $b_s/M$ phần; mọi lô phải vừa M. | Thiếu câu kết luận "17,3 ≤ 20 nên một lượt là đủ". |
| $\le3(b_r+b_s)+4n_h$ và cột định vị (s05-13) | Mỗi khối được đọc, ghi, đọc lại. | Hai số hạng $2n_h$, dấu ≤, và vì sao pha dựng–dò chỉ tốn $2n_h$ lần định vị. |
| $q=\lceil\log_2(100/3)\rceil$; $2\cdot500\cdot6+500$ (s05-14) | Mỗi lượt đọc và ghi 500 khối; lượt cuối chỉ đọc. | Tên của q, cơ số 2, và các lần định vị của pha dựng–dò bị bỏ. |
| $M-n_hb_b$; $3(b_r+b_s)-2(b_{r_0}+b_{s_0})$ (s05-16) | Phần (1): phân hoạch 0 không bị ghi ra rồi đọc lại. | $M-n_hb_b$ = 1 lô vào + $(n_h-1)$ lô ra: trang không nói. |
| $908=(400+100)+(320+80)+2\cdot4$; $794\gg102$ (s05-17) | Đọc hai bảng; ghi 4 phần còn lại của mỗi bảng; dựng, dò 4 cặp. | Không có nhãn nối các phần với (1)(2)(3) ở s05-13. Không nói vì sao bớt 200 lần truyền mà chỉ bớt 102 lần định vị: đọc lại phân hoạch 0 vốn chỉ tốn 2 lần định vị. |

**Tóm lại:** sinh viên kể được ý tưởng và cách chạy của bốn thuật toán. Những chỗ "không rút ra được", xếp theo mức cần sửa:
1. Băm lai đáng dùng khi nào (s05-17).
2. Nguồn của $2n_h$, của dòng "gấp 100", của bảng "chưa sắp", và của $M-n_hb_b$ (s05-13, s05-14, s05-09, s05-16).
3. Định nghĩa $n_h$, cỡ khối trong ví dụ, và số "2 lượt đăng ký" (s05-10, s05-12, s05-01).
4. Trộn thiếu điều kiện so bằng và thiếu ví dụ cho nhóm nhiều bản ghi (s05-06).

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| # | Đề xuất trước (trang) | Hiện trạng |
|---|---|---|
| 1 | Tách dòng điều kiện và dòng từ khóa (s05-00) | Chưa làm |
| 2 | Mốc so với theo khối, viết phép tính ngưỡng (s05-04) | Vẫn như vòng trước: có "$n_r\le1$", thiếu "123 410 ms chậm 26 lần" |
| 3 | Viết lại *Mô hình*, *Trực quan*, thêm cột cách tính (s05-09) | Chưa làm |
| 4 | Câu chuyển tiếp nối 123 410 ms (s05-05) | Chưa làm |
| 5 | Nhãn nguồn "2 lượt đăng ký" (s05-01) | Chưa làm |
| 6 | θ: $r.A=s.A$; giải thích giả thiết $G_s$ (s05-06) | Chưa làm |
| 7 | Định nghĩa $n_h$ (s05-10) | Chưa làm |
| 8 | Tách giả thiết theo pha, thêm dòng Bảo đảm (s05-11) | Chưa làm |
| 9 | Vẽ thùng $h'$ trong $W_1$ (s05-12) | Chưa làm |
| 10 | Giải thích $2n_h$, câu "một lượt là đủ" (s05-13) | Chưa làm |
| 11 | Công thức tổng quát của q, cột $n_h=64$, kích thước "gấp 100" (s05-14) | Chưa làm |
| 12 | Nhãn $n_h=4$, lý do chọn $n_h=5$ (s05-15) | Chưa làm |
| 13 | Mã giả `KẾT-NỐI-BĂM-LAI` đầy đủ (s05-16) | Chưa làm |
| 14 | Thanh xếp chồng, Diễn giải, ngoặc nhãn 908 (s05-17) | Chưa làm |
| 15 | Trang cài đặt và tính đúng cho băm (bỏ s05-03); trang bài tập (bỏ s05-08) | Chưa làm |

**Đánh giá:** không đề xuất nào mới được thực hiện. Điểm giữ nguyên.

---

## Điểm mới phát hiện ở lần đọc này

1. **Sửa lại một đề xuất của lần trước (mục A1, s05-17).** Lần trước đề xuất ghi "băm lai lợi khi định vị rẻ (flash)". Tính lại với số liệu của trang:
   - băm lai: $1\,300\,t_T+908\,t_S$;
   - lô 5: $1\,516\,t_T+216\,t_S$.

   Băm lai nhanh hơn khi và chỉ khi $692\,t_S<216\,t_T$, tức **$t_S<0{,}31\,t_T$**:
   - đĩa từ ($t_S=40t_T$): lô 5 thắng;
   - flash ($t_S=2t_T$, theo s07-05): lô 5 vẫn thắng, 19,5 ms so với 31,2 ms.

   Vì vậy không nên đưa câu "flash" lên trang. Câu bài tập "flash: lô 5 hay giữ $s_0$" vẫn đáng giữ, nhưng đáp án là **lô 5**.
2. **Dòng *Diễn giải* ở s05-17 tự mâu thuẫn.** Ngay trên trang, "băm lai lợi khi $M\gg\sqrt{b_sb_b}$" thỏa với $M=25$, $\sqrt{100}=10$, nhưng băm lai vẫn thua. Thước đo đúng là tỉ lệ được giữ: $b_{s_0}/b_s=(M-n_hb_b)/b_s$, ở đây chỉ 20%. Băm lai đáng dùng khi tỉ lệ này lớn, tức M gần $b_s$, vì khi đó chi phí tiến về $b_r+b_s$.
3. **Cỡ khối trong ví dụ s05-12 chưa ghi.** Đệm dò 1 khối chứa 2 bản ghi. Cần ghi "mỗi khối 2 bản ghi, như s04-05".
4. **Chỉ mục nào trả lời θ nào (s05-02).** Dòng Đầu vào chỉ nêu B+-Tree, nhưng mã giả có TRA-BĂM-TĨNH. Nên viết: "B+-Tree: so bằng, so khoảng · băm tĩnh: chỉ so bằng".
5. **Bước kết thúc của bất biến trộn (s05-08)** chỉ xét trường hợp "$s$ hết". Còn thiếu trường hợp "$r$ hết: mọi $t_r$ đã xét". Đây là chi tiết nhỏ, nhưng sẽ hữu ích nếu dồn bất biến này thành một dòng Bảo đảm ở s05-06.
6. **Phân hoạch đệ quy cần công thức tổng quát (s05-14).** s07-09 dùng $q=\lceil\log_{M-1}(800/M)\rceil$. s05-14 chỉ có $\log_2$, nên sinh viên không nhận ra đây là cùng một công thức.

---

## Đối chiếu trình tự NT-DSFA-14

Phân vai: **băm là thuật toán chính**; chỉ mục và trộn là thuật toán phụ; băm lai là cải tiến; phân hoạch đệ quy là biến thể.

| Bước | Chỉ mục | Trộn | Băm | Băm lai |
|---|---|---|---|---|
| Bài toán, ví dụ | s01-09 ✓ | s01-09 ✓ | s01-09 ✓ | — |
| Ứng dụng (một lần, mạch 1) | s01-11 ✓ | ✓ | ✓ | ✓ |
| Tính chất (có chứng minh) | — | ngầm ở tiêu đề s05-05 | s05-10 ✓ (chưa gắn nhãn Mệnh đề) | — |
| Ý tưởng | s05-01 ✓ | s05-05 ✓ | s05-10 ✓ | s05-15 ✓ |
| Mã giả, hàm con có tên | s05-02 ✓ | s05-06 ✓ | s05-11 ✓ | s05-16 **chưa đủ** |
| Chạy tay ngay sau mã giả, hiện dần | s05-03 **thừa với vai phụ** | s05-07 (thừa, nhưng có ích cho $G_s$) | s05-12 ✓ | — (vai rút gọn) |
| Cài đặt | — | — | **thiếu** (rải ở s05-11, s05-14) | — |
| Bất biến và cách giữ | dòng Bảo đảm ✓ | s05-08 **thừa** | **thiếu** | — |
| Thời gian, bộ nhớ | s05-04 ✓ | s05-09 ✓ | s05-13 ✓ | s05-16, s05-17 ✓ |
| Tốt nhất, xấu nhất, trung bình | theo bộ đệm ✓ | đã sắp / chưa sắp ✓ | **chưa gọi tên** | — |
| Bài tập cuối mạch | — | — | **chỉ một dòng ở s05-17** | — |

**Các chỗ lệch trình tự:**
1. **Ngược vai chính và phụ.** Hai thuật toán phụ có chạy tay (s05-03, s05-07) và trang bất biến (s05-08). Thuật toán chính lại thiếu cài đặt và bất biến.
2. **Cài đặt của băm nằm sai chỗ:**
   - tràn và phân hoạch đệ quy ở đầu trang *So sánh* (s05-14);
   - $h'\ne h$ và "bảng nhỏ làm quan hệ dựng" trong mã giả (s05-11);
   - cách chọn $n_h$ và việc ghi mỗi phân hoạch thành vùng liền không ở trang nào.
3. **Biến thể đệ quy** có định nghĩa và chi phí, nhưng chưa có mã giả, dù chỉ một dòng.
4. **Tốt nhất, trung bình, xấu nhất của băm chưa được gọi tên:**
   - tốt nhất: $s$ vừa bộ nhớ, chi phí $b_r+b_s$;
   - trung bình: băm đều, $3(b_r+b_s)$;
   - xấu nhất: khóa lệch, dẫn tới tràn hoặc phải đệ quy (6 500 lần truyền).
5. **Mã giả cải tiến** (s05-16) chưa là một thủ tục có tên và đủ tham số: hai thủ tục trùng tên, $W_0$ không được truyền vào.
6. **Bài tập cuối mạch** chỉ là một dòng, trong khi mạch 2, 3, 4 đều có trang riêng.
7. **Những chỗ đúng quy tắc:**
   - fragment chỉ có ở ba trang chạy tay đứng ngay sau listing (s05-03, s05-07, s05-12);
   - ứng dụng không lặp lại trong mạch;
   - băm lai đi vòng rút gọn.

---

## Còn cần sửa (xếp theo ưu tiên)

Đã hai vòng không có thay đổi, nên tôi tách thành **gói A**: sửa chữ trên các trang có sẵn, 0 trang, làm được ngay. Nên làm gói này trước. **Gói B** là thay đổi cấu trúc, tổng 0 trang.

### Gói A. Sửa chữ trên trang có sẵn (0 trang)

1. **s05-17: trả lời "băm lai để làm gì".** Đây là chỗ quan trọng nhất.
   - Thay bảng bằng bốn thanh ngang xếp chồng, cùng tỉ lệ, cùng kiểu với s02-11 và s06-03. Phần định vị tô lam, phần truyền tô đỏ gạch:

     | Cách | Định vị | Truyền | Tổng |
     |---|---|---|---|
     | băm | 4 040 | 150 | 4 190 ms |
     | băm lai | 3 632 | 130 | 3 762 ms |
     | lô 5 | 864 | 151,6 | 1 015,6 ms |
     | theo khối | 40 | 210 | 250 ms |

   - Dưới phép tính 908, thêm ngoặc nhãn:
     - (1) đọc $r$, $s$: 400 + 100;
     - (2) ghi $r_{1..4}$, $s_{1..4}$: 320 + 80;
     - (3) dựng, dò: 2·4.
   - Thay *Diễn giải* bằng: "Cùng 19 khối trống: lô 5 bớt 794 lần định vị; giữ $s_0$ bớt 200 lần truyền nhưng chỉ 102 lần định vị, vì đọc lại phân hoạch 0 vốn chỉ tốn 2 lần định vị. Băm lai thắng lô 5 khi $692\,t_S<216\,t_T$, tức $t_S<0{,}31\,t_T$. Băm lai đáng dùng khi $b_{s_0}/b_s$ lớn, tức M gần $b_s$."
   - Bỏ cụm "$M\gg\sqrt{b_sb_b}$".
2. **s05-16.**
   - Dòng Giả thiết: "$M-n_hb_b$ = M trừ 1 lô vào và $n_h-1$ lô ra".
   - Viết lại mã giả: `KẾT-NỐI-BĂM-LAI(r, s)` gọi `PHÂN-HOẠCH-GIỮ(s)` để lấy $W_0, s_1, \dots$; gọi `PHÂN-HOẠCH-DÒ(r, W₀)`; rồi chạy vòng `DỰNG`/`DÒ` từ i = 1.
3. **s05-10.** Thêm vào Định nghĩa: "h lấy giá trị $0..n_h-1$; $n_h$: số phân hoạch (hình: $n_h=3$)".
4. **s05-11.** Tách giả thiết theo pha: "phân hoạch: $(n_h+1)b_b\le M$ · dựng: mỗi $s_i$ (cùng bảng băm) vừa bộ nhớ".
5. **s05-12.** Thêm "mỗi khối 2 bản ghi". Trong $W_1$, vẽ các thùng theo $h'$ và tô thùng a3 dò vào. Có thể thêm ô nhỏ "dùng h: cả ba rơi vào một thùng".
6. **s05-13.**
   - Dòng cuối: "$\sqrt{300}\approx17{,}3\le20$: một lượt phân hoạch là đủ".
   - Dòng *Trực quan* thêm: "$2n_h$ ở (2): mỗi phân hoạch tối đa một lô ghi dở; ở (3): mỗi phân hoạch nằm liền, đọc lại với một lần định vị".
7. **s05-14.**
   - Viết công thức tổng quát $q=\lceil\log_{\lfloor M/b_b\rfloor-1}(b_s/M)\rceil$; ghi "số lượt phân hoạch; $M=3$: cơ số 2, như $p$ ở s02-03; dùng lại ở s07-09".
   - Cột $n_h$ của dòng đệ quy ghi $2^6=64$.
   - Dưới bảng ghi: "gấp 100: $b_r=40\,000$, $b_s=10\,000$".
   - *Diễn giải* thêm: "$M=3$: đệ quy, thua theo khối 5 lần".
8. **s05-15.**
   - Ghi "$n_h=4$" cạnh nhãn "lô 5".
   - Dòng đầu: "$M=25$, $n_h=5$ (để $s_0$ = 20 khối vừa $25-5$): băm 150 + 4 040 = 4 190 ms, trống 19 khối".
9. **s05-06.**
   - Đầu vào thêm "θ: $r.A=s.A$".
   - Giả thiết thêm "($G_s$ duyệt lại cho mỗi $t_r$ cùng giá trị)".
10. **s05-09.**
    - *Mô hình:* "từ đây $r$: đăng ký học, $s$: sinh viên; ID là khóa của $s$, nên mỗi $G_s$ có một bản ghi".
    - Thêm cột cách tính: "6 800 (s02-11) + 400"; "$D=34$, $p=6$: $100\cdot13+100$".
    - *Trực quan:* "đã sắp 2 050 < theo khối 4 810 < chưa sắp 34 654 ms".
11. **s05-01, s05-02, s05-04.**
    - s05-01: thêm nhãn cạnh "2 lượt đăng ký": "trung bình 10 000/5 000; chỉ mục không phân cụm (s01-07): khối rải rác".
    - s05-02: Đầu vào ghi "B+-Tree: so bằng, so khoảng · băm tĩnh: so bằng".
    - s05-04: *Trực quan* ghi "$3\cdot12{,}3=36{,}9\le44<4\cdot12{,}3$ … 5 000 sinh viên: chậm 26 lần so với theo khối".
12. **s05-00.** Tách thành hai dòng:
    - điều kiện: "chỉ mục trả lời θ · so bằng, đã sắp · so bằng, chia bằng hàm băm";
    - từ khóa: "quan hệ dựng, dò · giữ phân hoạch 0".

### Gói B. Cấu trúc (thêm hai trang, bỏ hai trang)

13. **Thêm trang "Cài đặt và tính đúng: kết nối băm"**, đặt sau s05-12, trước s05-13. **Bỏ s05-03**, gộp một dòng vào s05-04: "Ví dụ nhỏ: 7 lần tra (f7, q6 tra trả rỗng); cL không được đọc."
    - *Cài đặt:*
      - lấy bảng nhỏ làm quan hệ dựng;
      - $h'\ne h$;
      - $n_h=\lceil b_s/M\rceil$ cộng dự trù cho khóa lệch;
      - ghi mỗi phân hoạch thành vùng liền, đây là nguồn của $2n_h$;
      - tràn và phân hoạch đệ quy chuyển từ s05-14 sang, kèm một dòng mã giả "$s_i$ quá M: KẾT-NỐI-BĂM($r_i$, $s_i$) với hàm băm khác".
    - *Tính đúng:* "sau cặp i đã xuất $\bigcup_{j\le i}r_j\bowtie s_j$", với khởi tạo, duy trì, kết thúc dựa trên phân rã ở s05-10.
    - *Hình:* lưới 7 × 5 như s04-02, hàng và cột xếp theo h; ba khối chéo có 1, 12, 2 cặp; chú thích "xét 15 thay cho 35 cặp".
    - *Trường hợp:* tốt nhất $b_r+b_s$ · trung bình $3(b_r+b_s)$ · xấu nhất: lệch, phải đệ quy, 6 500.
14. **Thêm trang "Bài tập: kết nối băm và băm lai"** ở cuối mạch. **Bỏ s05-08**; rút bất biến thành dòng "Bảo đảm" đặt ở chỗ trống dưới listing trái của s05-06, có cả "r hết: mọi $t_r$ đã xét". Nội dung trang bài tập:
    - Bài tập 13.5, chuyển từ s05-17 sang.
    - "$M=20$, $b_b=1$: lấy bảng nào làm quan hệ dựng để một lượt là đủ?"
    - "$M=25$: chọn $n_h=4$ thì $s_0$ có vừa không?" Câu này để sinh viên tự tìm ra lý do của $n_h=5$.
    - "Flash, $t_S=2t_T$: 19 khối trống nên làm lô 5 hay giữ $s_0$?" Đáp án: lô 5, vì $2>0{,}31$.

### Ngân sách trang

| Thay đổi | Trang |
|---|---|
| Thêm trang cài đặt và tính đúng cho băm | +1 |
| Bỏ s05-03, gộp một dòng vào s05-04 | −1 |
| Thêm trang bài tập cuối mạch | +1 |
| Bỏ s05-08, rút thành dòng Bảo đảm ở s05-06 | −1 |
| Gói A: sửa trên trang có sẵn | 0 |
| **Tổng** | **0** (mạch vẫn 18 trang, bài vẫn 72 trang) |

---

## Chấm điểm

Mặt trang không đổi so với vòng trước, nên điểm giữ nguyên.
- "Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9 vì mục Kể lại còn chỗ không rút ra được: băm lai đáng dùng khi nào, $n_h$, $M-n_hb_b$.
- "Liên kết ví dụ–toán" dưới 9 vì ý 3 còn thiếu nguồn của $2n_h$, của dòng "gấp 100" và của bảng "chưa sắp".

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
