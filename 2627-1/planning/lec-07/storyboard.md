# Storyboard Bài 07 — Chỉ mục hàng xóm gần đúng (dựng lại theo NT-DSFA-14, NT-DSFA-16)

Tệp này thay toàn bộ storyboard cũ của Bài 07 (bản 2026-11-13 với mã trang P00…, H00…, Q00…, I00…, C00…, R00…, còn trong lịch sử git). Deck dựng lại toàn bộ, `data-slide-id` mới dạng `lec07-sKK-mm` (NT-DSFA-16 g); deck cũ và storyboard cũ chỉ được tham khảo về hình và ý.

- **Deck:** `2627-1/lecture-07-chi-muc-hang-xom-gan-dung.html` (giữ tên tệp; dựng lại toàn bộ nội dung).
- **Nguồn nội dung (P1):** `materials/lec-07/lecture-note.md` (bản công bố 2d13b51); `materials/lec-07/exercises.md` (8954d7a, Bài tập 07.12–07.19); gói thực hành `materials/lec-07/code/` (`check_practice.py` báo "Mọi phép kiểm của Bài 07 đều đạt."). Nguồn của ghi chú: Malkov và Yashunin 2020 (HNSW), Jégou, Douze và Schmid 2011 (PQ, IVF), Princeton COS 597A bài 8 và sổ thực hành (Liberty và Douze 2023), bài 9 (Simhadri 2023), Stanford BIODS 271 bài 12 tr.17, CLRS ấn bản 4 §2.1, §6.5; tài liệu Faiss, hnswlib, pgvector, Milvus (truy cập 2026-12-23). Khi dàn ý khác ghi chú, dùng ghi chú (mục 12).
- **Quy tắc áp dụng:** `NGUYEN-TAC-HOC-PHAN.md` NT-DSFA-6 … NT-DSFA-16 (đặc biệt NT-DSFA-14: trình tự mười bước, bố cục mạch, listing chia thủ tục con, chạy tay bằng `fragment`, "Mật độ trang listing"; NT-DSFA-16: trần 72 + 14, trang tính đúng trần 50, fragment ở mạch mở đầu và Tổng kết), VP-DSFA-1, -3, -4, -6, -8, -9, -10, GC-DSFA-9; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; P1–P11 trong `AGENTS.md`; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25.
- **Kế hoạch gốc:** `planning/lec-07/outline.md` §0, §2–§4, §5, §6, §11.3, §13. Chỗ storyboard lệch dàn ý ghi ở mục 12.
- **Vai lập tệp:** tác tử viết storyboard (Opus 5.5, `high`), `no-ai-slop` chế độ Edit cho mọi dòng mặt trang và tóm tắt ghi chú diễn giả. Mọi số đã tính lại (mục 9).
- **Trạng thái:** chốt sau 3 vòng rà storyboard (2026-12-23); phản hồi vòng 3 ở mục 21, đề xuất chờ tác giả ở mục 22.

## 0. Tóm tắt quyết định

1. **Bảy mạch theo bố cục NT-DSFA-14** (hai bài toán): 1 Mở đầu (khung NT11 và bước 1–3 của hai bài toán, cùng thuật toán phụ QUÉT-ĐẦY-ĐỦ; ghi chú §1); 2 Bài toán ít phép đo: tìm kiếm chùm trên đồ thị lân cận; 3 Cải tiến: đồ thị thế giới nhỏ phân tầng (HNSW); 4 Bài toán ít byte: lượng tử hóa tích và bảng tra khoảng cách; 5 Cải tiến: tệp đảo trên phần dư (IVF-PQ); 6 Tổng kết; 7 Bài tập trên lớp. Tên mạch 2–5 trùng tên mục `##` 2–5 của ghi chú (NT2, NT10); tên mạch 1 trên trang "Nội dung" là "Mở đầu: hai bài toán hàng xóm gần đúng", tên mục 1 của ghi chú. Mục 6 của ghi chú (chọn chỉ mục) vào mạch Tổng kết như dàn ý §4.3.
2. **Số trang: 72 + 14** (đúng trần 72 + 14 của NT-DSFA-16 a). Mạch 1: 13; mạch 2: 14; mạch 3: 13; mạch 4: 13; mạch 5: 10; mạch 6: 9; recitation 14 (bảng bài tập về nhà gộp vào "Tài liệu tham khảo" `s06-08` của mạch Tổng kết, như Bài 13 v6b; NT-DSFA-10). Dàn ý §4.3 dự kiến 10, 14, 14, 14, 11, 8 (71) và 11 trang recitation; chỗ lệch và lý do ở mục 12.
3. **Bài toán, thuật toán chính, cải tiến (NT-DSFA-16 d):**
   - khung chung: tìm gần đúng $K$ hàng xóm và độ thu hồi (Định nghĩa 07.1); thuật toán phụ QUÉT-ĐẦY-ĐỦ với thủ tục con GIỮ-K-NHỎ-NHẤT (Thuật toán 07.2), vòng rút gọn có listing, chạy tay, chi phí (Mệnh đề 07.3); GIỮ-K-NHỎ-NHẤT được bốn thuật toán sau gọi lại;
   - bài toán 1, ít phép đo: tính chất Mệnh đề 07.4 (độ thu hồi bằng phần đúng trong tập đã đo), đồ thị lân cận và đi tham lam (Định nghĩa 07.5, 07.6, Mệnh đề 07.7); thuật toán chính TÌM-TRÊN-TẦNG (Thuật toán 07.8), vòng đầy đủ, tính đúng Mệnh đề 07.9, Hệ quả 07.10; cải tiến TÌM-HNSW (Thuật toán 07.13) và CHÈN-HNSW với RÚT-TẦNG, CHỌN-LÁNG-GIỀNG, CẮT-BẬC (Thuật toán 07.16), vòng rút gọn có listing, chạy tay, Hệ quả 07.14, Mệnh đề 07.15, 07.18;
   - bài toán 2, ít byte: tính chất Mệnh đề 07.20 (cận sai lệch, khe $2\varepsilon$); thuật toán chính QUÉT-MÃ-PQ với LẬP-BẢNG-TRA, CHẤM-MÃ, MÃ-HÓA-PQ (Thuật toán 07.27), vòng đầy đủ, tính đúng và chi phí Mệnh đề 07.28; cải tiến TÌM-IVF-PQ với CHỌN-DANH-SÁCH (Thuật toán 07.32), vòng rút gọn có listing, chạy tay, Mệnh đề 07.31, 07.33.
4. **Listing (NT-DSFA-14 bước 6):** sáu trang listing (`s01-07`, `s02-05`, `s03-03`, `s03-06`, `s04-08`, `s05-05`), mỗi khối thuật toán của ghi chú một trang, tên thủ tục viết hoa trùng ghi chú và trùng tên hàm Python của gói (mục 4.1). Listing đặt trong `<pre class="ex-code"><code class="language-plaintext" data-trim>`, cỡ chữ của khung, không thu nhỏ; chú thích `▷ …` cuối dòng mang đúng nhãn bước in nghiêng của ghi chú (GC29), để fragment của trang chạy tay gọi cùng tên.
5. **Ví dụ chạy tay (▶), mỗi trang ngay sau listing của nó:** `s01-08` (năm điểm, heap ba phần tử), `s02-06` và `s02-07` (Ví dụ 07.6, hai trang cùng tiêu đề), `s03-04` (Ví dụ 07.9), `s03-07` (Ví dụ 07.11), `s04-09` (Ví dụ 07.17), `s05-06` (Ví dụ 07.21). Dữ liệu chỉ lấy từ ghi chú. Các trang này mang `data-handrun=true`; ngoài chúng, fragment chỉ ở mạch 1 (`s01-10`) và mạch 6 (`s06-01`, `s06-06`) theo NT-DSFA-16 c.
6. **Cài đặt (bước 7):** hai trang "điểm cần lưu ý" (`s02-08`, `s04-10`) cho hai thuật toán chính; điểm cài đặt của hai cải tiến ở ghi chú diễn giả của `s03-10` và `s05-08` (vòng 1: hai trang cài đặt cũ nhường chỗ cho trang chi phí `s03-10` và trang ý tưởng `s05-03`), lấy từ đoạn "Cài đặt" của ghi chú và mã gói; không mã Python trên mặt trang (NT-DSFA-16 e). Điểm cài đặt của QUÉT-ĐẦY-ĐỦ (`heapq` chỉ có heap nhỏ nhất, lưu $(-\delta,-i)$) ở ghi chú diễn giả của `s01-07`.
7. **Ứng dụng (bước 3):** hai bảng, mỗi bài toán một bảng ngay sau ví dụ của nó (`s01-11`, `s01-13`), mỗi hàng một hệ thống mà ghi chú dẫn: Faiss `IndexHNSWFlat`, hnswlib, pgvector (bài toán 1); Faiss `IndexPQ`, Faiss `IndexIVFPQ`, Milvus `IVF_PQ` (bài toán 2). Dòng đầu mỗi trang nêu thuật toán của bài toán đó và lý do (bài học rà Bài 03, 08, 09: mạch mở đầu nói bài toán nào dẫn tới thuật toán nào). Nguồn ở ghi chú diễn giả và trang "Tài liệu tham khảo"; không số hiệu năng; tham số mặc định chỉ ghi khi ghi chú trích đúng tài liệu (pgvector).
8. **Câu hỏi của mạch (NT33):** mạch 1 `s01-10` (trắc nghiệm, lời giải ở fragment); mạch 2 `s02-11` (kết quả cụ thể, lời giải trên mặt trang); mạch 3 `s03-09` (trắc nghiệm); mạch 4 `s04-07` (trắc nghiệm); mạch 5 `s05-06` ▶ (kết quả cụ thể, lời giải ở fragment); mạch 6 `s06-06` (bài tập tổng hợp, lời giải hiện dần) và `s06-07` (tự kiểm tra, lời giải ở ghi chú diễn giả); recitation mỗi bài một "Câu hỏi (Bài tập 07.k; nguồn):".
9. **Bài tập cuối mạch (bước 10):** 07.3 (`s02-13`), 07.5 (`s03-12`), 07.8 (`s04-12`), 07.10 (`s05-09`), mỗi bài có "Lời giải:" trên mặt trang; bài tổng hợp của Tổng kết 07.11 (`s06-06`); bảng bài tập về nhà theo mục tiêu ở trang "Tài liệu tham khảo" (`s06-08`, trang cuối của Tổng kết), xếp đủ 07.1–07.19, bài recitation ghi "(trên lớp)" (NT-DSFA-10, BT-DSFA-11); recitation 07.12–07.16, chỉ các câu tính được (dàn ý §11.3, `exercises.md` đoạn mở).
10. **VP-DSFA-10:** tên tiếng Việt đứng trước, kể cả tiêu đề; tiếng Anh trong ngoặc ở lần đầu trên mặt trang (mục 3). Giữ nguyên: chữ viết tắt **HNSW**, **PQ**, **IVF-PQ** sau lần đầu có tên tiếng Việt; tên thư viện, lớp và tham số (`IndexHNSWFlat`, `IndexPQ`, `IndexIVFPQ`, `IVF_PQ`, `efSearch`, `ef_search`, `nlist`, `nprobe`, `M`, `nbits`). "Cấu trúc heap", không "đống" (VP-DSFA-9); "véc-tơ"; "phân phối".
11. **Hình:** 33 hình mới `*-slide.svg` trong `2627-1/img/lec-07/` (mục 5, mã S1–S32 cùng S5b, S16b; S4 bỏ), trong đó bảy hình chồng lớp với 36 tệp lớp (sáu hình cho trang ▶ và S21 của `s06-01`); chưa vẽ ở bước này. Mỗi mạch nội dung có ít nhất ba hình (NT29), mỗi thuật toán có một hình chạy tay đổi trạng thái. Hình của ghi chú giữ nguyên cho ghi chú (NT25); bản `-slide.svg` vẽ lại cùng dữ liệu, **mọi nhãn ≤ 5 âm tiết** (nhãn dài hơn 5 âm tiết bị `deck_lint.py` cộng đủ vào mật độ).
12. **Mật độ (bộ đếm mô phỏng quy tắc `deck_lint.py`, mục 10):** mọi trang ≤ trần của công cụ (30 trang có hình, 40 trang chữ, 50 "Tính đúng:" và "Ý tưởng chứng minh:" không hình, 60 tiêu đề khớp `CAP60_TITLE` hay trang "Bài tập …" không có "Lời giải:"), trung vị phần giảng ≤ 30.
13. **Màu (NT32):** bốn đại lượng giữ màu cố định cả deck: `\tA` tập đã đo $V$ và $n_c=\lvert V\rvert$; `\tB` tỷ lệ tầng $\rho$; `\tC` số đoạn $m$; `\tD` số danh sách mở $\mathit{nprobe}$. Chỉ tô khi trang có biểu diễn thứ hai của cùng đại lượng (hình, bảng, dòng thay số); không dùng màu thay chữ.
14. **Cận và giá trị:** mọi số trên mặt trang nói rõ là cận hay giá trị và cho tham số nào (bài học rà Bài 03, 08, 09). Bộ nhớ đồ thị phân tầng là cận trên của kỳ vọng ("tối đa khoảng $125{,}5$ TB"); thời gian $3{,}63$ ms của tệp đảo là số đếm của mô hình dưới giả thiết danh sách cân bằng; không kết luận "nhanh hơn" từ hai cận trên. Ví dụ ba tầng trên mười hai điểm cho 12 phép đo, nhiều hơn 9 của một tầng: mặt trang nói đúng điều này, không trình bày đồ thị phân tầng như nhanh hơn trên ví dụ nhỏ.
15. **Rà soát:** storyboard qua cổng NT của Claude, rồi vòng rà storyboard toàn bài và từng mạch bằng `codex_review.py` (Claude CLI khi Codex hết lượt), bảy tiêu chí và điều kiện dừng; `--ask` thêm yêu cầu kiểm trình tự NT-DSFA-14.
16. **Trang tiêu đề mạch (NT-DSFA-17):** sáu trang `s02-00`…`s07-00` chỉ có số, tên mạch và dòng từ khóa (≤ 5 cụm, kiến thức sinh viên nắm được sau mạch, theo thuật ngữ ghi chú); không dòng dẫn; ý cốt lõi, kết quả kế thừa và đầu ra ở ghi chú diễn giả.

## 1. Bảng mạch

| Mạch | Tên trên trang tiêu đề | Loại | Chức năng | Đầu vào | Đầu ra | Đóng góp vào câu hỏi trung tâm | Mục ghi chú, `note-topic-id` | Trang tiêu đề | Số trang | Phút | Câu hỏi của mạch / trang trả lời |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mở đầu (trang "Nội dung": "Mở đầu: hai bài toán hàng xóm gần đúng") | giới thiệu | bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm; tìm gần đúng và độ thu hồi trên năm điểm; QUÉT-ĐẦY-ĐỦ (listing, chạy tay, chi phí); bài toán 1, ngân sách 10 ms, ứng dụng; bài toán 2, ngân sách 6 TB, ứng dụng | Bài 01 (Định nghĩa 01.2, 01.17, Mệnh đề 01.16, Ví dụ 01.2); Bài 06 (băm nhạy cảm cục bộ giữ nguyên $12\,288$ byte mỗi véc-tơ); cấu trúc heap | hai bài toán có đầu vào, đầu ra, giới hạn; $n_c\le3{,}26\cdot10^6$; $600$ byte mỗi véc-tơ; GIỮ-K-NHỎ-NHẤT | đặt câu hỏi: đo véc-tơ nào, lưu bao nhiêu byte | mở đầu, Mục tiêu, Tiên quyết, Ký hiệu, §1.1–§1.3; `topic-01` | — (bìa `s01-01`) | 13 | 16 | 10 ms đo được tối đa bao nhiêu véc-tơ 3072 chiều (`s01-10`) / fragment của `s01-10` |
| 2 | Bài toán ít phép đo: tìm kiếm chùm trên đồ thị lân cận | thuật toán | Mệnh đề 07.4; đồ thị bảy đỉnh; đi tham lam, cực tiểu cục bộ; listing TÌM-TRÊN-TẦNG, chạy tay $ef=3$ (hai trang), cài đặt; tính đúng và ý tưởng chứng minh; $ef=2$ và $ef=1$; chi phí; Bài tập 07.3 | $n_c\le3{,}26\cdot10^6$; GIỮ-K-NHỎ-NHẤT | $\operatorname{recall@}K(q)=\lvert V\cap\mathcal N_K(q)\rvert/K$; $W$ là $\min(ef,\lvert V\rvert)$ đỉnh tốt nhất của $V$; số phép đo $=\lvert V\rvert$ | trả lời "đo véc-tơ nào" | §2.1–§2.4; `topic-02` | `s02-00` | 14 | 26 | với $ef=2$ từ $\mathrm e$, $W$ khi dừng và số phép đo (`s02-11`) / dòng "Lời giải:" của `s02-11` |
| 3 | Cải tiến: đồ thị thế giới nhỏ phân tầng (HNSW) | thuật toán (cải tiến) | cạnh dài (6 bước thành 3); Định nghĩa 07.12; listing TÌM-HNSW, chạy tay ba tầng; Hệ quả 07.14, Nhận xét 07.17; listing CHÈN-HNSW, chạy tay chèn $x=2{,}6$ với bất biến; Mệnh đề 07.15, kho mười tỷ véc-tơ; chi phí theo trường hợp (12 so với 9 phép đo, đường thẳng $N=2^n$); bộ nhớ (Mệnh đề 07.18, Ví dụ 07.12); Bài tập 07.5 | 6 bước trên mười hai điểm | tầng thưa với $\Pr[\ell\ge h]=\rho^h$; tối đa khoảng $125{,}5$ TB, véc-tơ gốc ít nhất $97{,}9\%$ | trả lời "đo ít véc-tơ trên đường đi ngắn" và mở bài toán 2 | §3.1–§3.4; `topic-03` | `s03-00` | 13 | 24 | số điểm kỳ vọng có tầng $\ge2$ trong kho $10^{10}$ (`s03-09`) / dòng "Lời giải:" của `s03-09` |
| 4 | Bài toán ít byte: lượng tử hóa tích và bảng tra khoảng cách | thuật toán | Mệnh đề 07.20; ba tâm; lượng tử hóa véc-tơ; giới hạn $2^{64}$ tâm; Định nghĩa 07.23; mã của véc-tơ bốn chiều; cỡ mã (Mệnh đề 07.24, Ví dụ 07.15); khoảng cách bất đối xứng (Mệnh đề 07.26); bảng tra bốn chiều; listing QUÉT-MÃ-PQ, chạy tay bốn mã, cài đặt; tính đúng và chi phí $5{,}12$ s (một trang, như Mệnh đề 07.28); Bài tập 07.8 | tối đa khoảng $125{,}5$ TB; $600$ byte mỗi véc-tơ | $512$ byte mỗi véc-tơ, kho mã $5{,}12$ TB; $\widetilde d^2=\sum_jT[j,i_j]$; sai lệch $\le d(y,\hat y)$; $mN$ lần tra | trả lời "lưu ít byte" | §4.1–§4.4; `topic-04` | `s04-00` | 13 | 25 | sai lệch của ước lượng $0{,}557$ so với $0{,}265$ bị chặn bởi đại lượng nào (`s04-07`) / dòng "Lời giải:" của `s04-07` |
| 5 | Cải tiến: tệp đảo trên phần dư (IVF-PQ) | thuật toán (cải tiến) | mười sáu điểm và bốn ô; Định nghĩa 07.30; ý tưởng: phần dư dùng chung bộ mã con; phần dư và truy vấn dư (Mệnh đề 07.31, Ví dụ 07.20); listing TÌM-IVF-PQ, chạy tay mở hai danh sách; tính đúng (Mệnh đề 07.33 (a)); chi phí và kho mười tỷ véc-tơ (Mệnh đề 07.33 (b), Ví dụ 07.22); Bài tập 07.10 | quét mã kho mười tỷ véc-tơ $5{,}12$ s | $k_cD+\mathit{nprobe}\cdot k^*D+m\,n_c$; khoảng $3{,}63$ ms và $5{,}2$ TB khi danh sách cân bằng; hai nguồn thiếu hàng xóm | trả lời "đo ít mã và lưu ít byte" | §5.1–§5.3; `topic-05` | `s05-00` | 10 | 18 | $\operatorname{recall@}3$ với $\mathit{nprobe}=1$ và $2$ (`s05-06` ▶) / fragment của `s05-06` |
| 6 | Tổng kết | tổng kết | câu hỏi trung tâm và ba bước chọn chỉ mục trên hình bộ nhớ–thời gian; hai bảng tổng kết (cách chạy; bảo đảm và giả thiết); bất biến và chi phí; giả thiết cân bằng trên dữ liệu thật (Tình huống 07.2); bài tập tổng hợp 07.11 có lời giải hiện dần; câu hỏi tự kiểm tra; tài liệu và bảng bài tập về nhà | đầu ra mạch 1–5 | chỉ tệp đảo trên phần dư vừa 6 TB và 10 ms, dưới giả thiết danh sách cân bằng; độ thu hồi phải đo | trả lời | §6, Tình huống 07.1, 07.2, Tóm tắt chương; `topic-06`, `-08`, `-09`, `-11` | `s06-00` | 9 | 11 | bài tập tổng hợp (`s06-06`) / fragment của `s06-06` |
| 7 | Bài tập trên lớp | thực hành | Bài tập 07.12–07.16 (câu tính được) | mạch 1–6 | lời giải khớp `exercises.md` | luyện | `exercises.md`; `topic-10` | `s07-00` | 14 | 60 | mỗi bài một "Câu hỏi (Bài tập 07.k; …):" / trang lời giải kế tiếp |

Phần giảng 13 + 14 + 13 + 13 + 10 + 9 = 72 trang; 16 + 26 + 24 + 25 + 18 + 11 = 120 phút. Recitation 14 trang, 60 phút (trang tiêu đề 2; 07.12: 8; 07.14: 9; 07.15: 10; 07.13: 16; 07.16: 15), theo thứ tự mục của ghi chú.

Liên kết giữa các mạch (NT13), mỗi liên kết nêu kết quả kế thừa và giới hạn mở mạch sau:

- **1 → 2.** Quét đầy đủ trả đúng $\mathcal N_K(q)$ nhưng cần $30{,}72$ s; ngân sách 10 ms chỉ đủ đo $n_c\le3{,}26\cdot10^6$ véc-tơ, $0{,}033\%$ kho (Ví dụ 07.3). Mạch 2 hỏi: đo những véc-tơ nào, và độ thu hồi phụ thuộc tập đã đo ra sao.
- **2 → 3.** TÌM-TRÊN-TẦNG trả đúng các đỉnh tốt nhất trong tập đã đo, nhưng tập này chỉ lớn dần theo cạnh: trên mười hai điểm của một đường thẳng, đi tham lam từ $s$ tới hàng xóm gần nhất của $q=6{,}4$ cần 6 bước (câu cuối §2).
- **3 → 4.** Đồ thị phân tầng giữ nguyên véc-tơ gốc: kho mười tỷ véc-tơ cần tối đa khoảng $125{,}5$ TB, véc-tơ gốc chiếm ít nhất $97{,}9\%$, riêng chúng đã gấp $20{,}48$ lần 6 TB (câu cuối §3).
- **4 → 5.** Quét mã PQ đưa kho về $5{,}12$ TB nhưng vẫn chấm mọi mã: $5{,}12\cdot10^{12}$ lần tra, $5{,}12$ s, gấp 512 lần 10 ms (câu cuối §4).
- **5 → 6.** Tệp đảo trên phần dư cho khoảng $3{,}63$ ms và $5{,}2$ TB khi danh sách cân bằng; giả thiết cân bằng và độ thu hồi phải đo (câu cuối §5).
- **6 → 7.** Recitation luyện cỡ mã PQ, số tâm thô tối ưu, tái dựng bằng ghép tâm con, ba cấu hình cùng 6 byte và số danh sách mở trên dữ liệu của sổ thực hành Princeton.

Câu hỏi trọng tâm của mạch (NT13) và trang trả lời trên mặt trang (bước 10 của NT-DSFA-14 đặt bài tập cuối mạch, nên câu trả lời nằm ở các trang trước đó):

- **Mạch 2.** Đo những véc-tơ nào để trả gần đủ $\mathcal N_K(q)$ với ít phép đo? Trả lời ở `s02-01` (chỉ điểm đã đo mới được trả), `s02-09` (tìm kiếm chùm trả đúng các đỉnh tốt nhất đã đo) và `s02-12` (số phép đo bằng $\lvert V\rvert$).
- **Mạch 3.** Rút đường đi trên đồ thị thế nào mà mỗi điểm vẫn chỉ có vài láng giềng? Trả lời ở `s03-01` (cạnh dài), `s03-05` (bảo đảm chỉ trên tầng 0), `s03-08` (phân phối tầng), `s03-10` (chi phí theo trường hợp) và `s03-11` (bộ nhớ, giới hạn).
- **Mạch 4.** Lưu mỗi véc-tơ bằng vài trăm byte mà vẫn xếp hạng được bằng khoảng cách thế nào? Trả lời ở `s04-01` (cận sai lệch), `s04-05` (cỡ mã), `s04-06` (bảng tra) và `s04-11` (tính đúng và chi phí).
- **Mạch 5.** Chấm mã của bao nhiêu véc-tơ để vừa 10 ms? Trả lời ở `s05-03` (phần dư dùng chung bộ mã con), `s05-04` (truy vấn dư riêng cho mỗi danh sách), `s05-07` (hai nguồn thiếu) và `s05-08` (chi phí theo $\mathit{nprobe}$).

## 2. Quy ước chung

- **Khung:** `lecture-template.html`, 1280 × 720, `<html lang="vi" data-lecture="07">`, lớp gốc `course-deck lecture-07`; không `<style>`. `data-slide-id` dạng `lec07-sKK-mm`; trang tiêu đề mạch `lec07-sKK-00` với `id="mach-K"`, mạch $K$ mở ở `#/K`; mặt trang chỉ có `h2` (số và tên mạch) và `p.strand-keys` (≤ 5 cụm danh từ: kiến thức sinh viên nắm được sau mạch, theo thuật ngữ ghi chú), không `p.strand-lead`; ý cốt lõi, kết quả kế thừa và đầu ra ở ghi chú diễn giả (NT-DSFA-17, 2026-12-23). Chân trang: "Giải thuật nền tảng của Khoa học dữ liệu · Học kỳ 1, 2026–2027 · Bài 07".
- **Fragment (trang ▶, `data-handrun=true`):**
  - mỗi fragment là một bước, gọi theo tên thủ tục hay nhãn bước in nghiêng của ghi chú (*đo*, *giữ*, *chèn*, *thay gốc*, *sắp kết quả*; *khởi tạo*, *lấy ứng viên*, *kiểm dừng*, *mở rộng*, *trả kết quả*; *xuống tầng*, *tìm ở tầng 0*; *rút tầng*, *đi xuống*, *nối cạnh*, *đổi điểm vào*; *lập bảng*, *chấm mã*; *chọn danh sách*, *dời truy vấn*);
  - phần đổi ở bước đó được tô bằng viền đậm hay nền nhạt kèm nhãn chữ, không chỉ màu;
  - fragment chỉ thêm, không ẩn hay thay phần đã hiện (không `fade-out`, không `current-visible`); khi hiện hết, trang chứa đủ mọi bước (NT23), nên ảnh chụp `Reveal.slide(h, v, 99)` là bản đầy đủ;
  - hàng bảng dùng `<tr class="fragment">`; hình chồng lớp dùng `figure.handrun-stack` (lớp CSS có sẵn từ Bài 12) với `<img>` lớp 0 (`role="img"`, `alt` mô tả trạng thái cuối) và các lớp `-run-k.svg` có lớp `fragment`, `alt=""`, `aria-hidden="true"`, cùng `viewBox`. Khi trạng thái có phần tử rời đi (đỉnh bị đẩy khỏi $W$, gốc heap bị thay), lớp `-run-k.svg` có nền đặc và vẽ lại toàn bộ trạng thái sau bước $k$, phần vừa đổi viền đậm kèm nhãn; bảng vết bên cạnh giữ mọi bước;
  - hàng bảng và lớp hình của cùng một bước mang cùng `data-fragment-index`;
  - câu hỏi của mạch đặt trên trang ▶ (mạch 5) đứng sẵn trên mặt trang, dòng "**Lời giải:**" là fragment cuối (NT33).
- **Fragment ngoài trang ▶ (NT-DSFA-16 c):** `s01-10` (lời giải câu hỏi trắc nghiệm của mạch 1), `s06-01` (ba bước chọn chỉ mục và kết luận, cùng ba lớp của S21), `s06-06` (lời giải bài tập tổng hợp theo câu). Không trang nào khác dùng fragment.
- **Số đếm (NT17), theo `deck_lint.py`:** token có chữ hay số tách bằng khoảng trắng, ngoài KaTeX, cộng 1 cho mỗi `$…$`, cộng đủ âm tiết của nhãn SVG dài hơn 5 âm tiết; trong ô bảng chỉ tính từ có chữ cái; tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả không tính. Trần của công cụ: 40 (trang chữ), 30 (trang có hình), 60 (tiêu đề khớp `CAP60_TITLE`: "Mục tiêu học tập", "Nội dung", "Bảng tổng kết", "Bảng tổng kết (tiếp)", "Tổng kết…", "So sánh…", "Tài liệu tham khảo"; trang "Bài tập …" không có "Lời giải:"). Trang "Tính đúng: …" và "Ý tưởng chứng minh: …" không hình có trần 50 theo NT-DSFA-16 c (trang có ngoại lệ `SYLL40` ở mục 11 nếu vượt 40); trang "Chi phí: …" trần 40. Trang ▶ đếm khi mọi fragment đã hiện. Số trong mục 6 là số đo của bộ đếm (mục 10) trên chữ trong ngoặc kép của trường "Mặt trang" cộng chữ của bảng; người viết deck đo lại bằng `deck_lint.py`.
- **Nhãn hình:** mọi nhãn ≤ 5 âm tiết, đặt trên phần tử; khẳng định của hình (câu dài hơn) đặt trên mặt trang trong ngoặc kép, đã tính vào số đếm. Nhãn chỉ gồm ký hiệu hay số (`a4`, `e:9`, `0,31`) là một nhãn ngắn.
- **Quy ước ghi mặt trang trong tệp này:** chữ trên mặt trang đặt trong ngoặc kép thẳng `"…"`; ngoặc kép bên trong chữ sinh viên đọc viết `“…”`; bảng ghi `bảng \`Cột 1 | Cột 2\`: ô | ô; ô | ô` (mỗi hàng ngăn bằng `;`) hay dòng con `    - ô | ô`. Mô tả không thuộc mặt trang không đặt trong ngoặc kép thẳng.
- **Chỉ số ngoài KaTeX:** trong `<pre>`, chỉ số viết bằng ký tự chỉ số Unicode khi có (`yᵢ`, `v₀`, `G₀`, `Gₕ`, `C₁…Cₘ`, `iⱼ`, `μᵢ`, `Lᵢ`, `q̃ᵢ`, `q⁽ʲ⁾`); chỉ số khác viết bằng dấu gạch dưới như tên tham số (`ef_c`, `M_max`, `M_max0`, `m_L`, `k_c`, `H_μ`, `ma_t`); phần tử ma trận trong ngoặc vuông (`T[j, i]`, `c[j][i]`, `Gₕ[u]`).
- **Mật độ trang listing** (quy tắc tạm của NT-DSFA-14): chữ trong `<pre>` không tính vào NT17; mỗi thủ tục ≤ 20 dòng; mỗi trang tối đa hai cột (`div.ex-grid2`), mỗi cột ≤ 14 dòng; không thu cỡ chữ; chữ ngoài `<pre>` tính bình thường. Mọi listing của bài đạt (mục 4.1).
- **Ghi chú diễn giả (NT22):** 40–150 âm tiết, tới khoảng 250 cho tính đúng, ý tưởng chứng minh và lời giải; không "chúng ta", "ta thấy", "rõ ràng"; không ghi "Bước k"; kết bằng `<p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 07, §k (…); …</p>`. Mục 6 ghi tóm tắt ghi chú diễn giả; người viết deck viết đủ câu theo tóm tắt, không chép nguyên văn câu của ghi chú từ 8 từ (NOTECOPY) và không lặp câu của mặt trang (DUPNOTE). Ghi chú diễn giả không gửi cho người rà, nên ý cần cho câu hỏi của mạch, cho ý tưởng, các bước và lý do đúng của mỗi thuật toán nằm trên mặt trang. Không "Hướng dẫn chấm", không tiêu chí chấm (NT-DSFA-12), không thời lượng (NT27), không câu quy trình hay chỉ dẫn cho người giảng; ghi chú của trang tiêu đề mạch là câu thường, không nhãn "Kế thừa:", "Nhiệm vụ:" (NT12).
- **Văn phong mặt trang:** nhãn được phép theo `CLAUDE.md` của học phần (`Đầu vào:`, `Đầu ra:`, `Mô hình:`, `Giả thiết:`, `Kết luận:`, `Bảo đảm:`, `Bất biến:`, `Câu hỏi:`, `Lời giải:`, `Nhắc lại:`, `Ký hiệu:`, `Trường hợp biên:`, `Diễn giải:`, `Lưu ý:`, `Quy ước:`, `Trực quan.`, `Định nghĩa.`, `Mệnh đề.`, `Hệ quả.`, `Nhận xét.`, `Ví dụ.`, `Ý tưởng chứng minh.`, `Điều kiện dừng:`); giới hạn tài nguyên của bài toán viết dưới dòng "**Mô hình:**". Bước của chứng minh hay tính đúng là danh sách đánh số, tên bước in nghiêng (*Khởi tạo.*, *Duy trì.*, *Kết thúc.*), như ghi chú (NT6, GC29); không nhãn "Ý tưởng": bước ý tưởng là câu thường; dấu thập phân phẩy (`3{,}26` trong KaTeX, "3,26" trong chữ); không "→" nối hai cụm chữ (NT18); không mã nội bộ (VP8); ví dụ gọi bằng tên đối tượng (VP-DSFA-6): "năm điểm", "đồ thị bảy đỉnh", "mười hai điểm trên đường thẳng", "véc-tơ bốn chiều", "bốn mã", "mười sáu điểm", "kho mười tỷ véc-tơ".
- **Sáu dữ liệu xuyên suốt** (ghi chú, tính lại ở mục 9):
  - kho mười tỷ véc-tơ: $N=10^{10}$, $D=3072$, số thực 4 byte; giả định của học phần $10^{12}$ phép tính/s, 10 ms mỗi truy vấn, 6 TB bộ nhớ trong (BIODS tr.17 cho $N$, $D$; ba giả định không gán cho nguồn);
  - năm điểm: $d(q,y_1)=2{,}5$, $d(q,y_2)=1{,}2$, $d(q,y_3)=3{,}0$, $d(q,y_4)=0{,}8$, $d(q,y_5)=1{,}7$; $K=3$; $\mathcal N_3(q)=\{4,2,5\}$ (Ví dụ 07.1, 07.2);
  - đồ thị bảy đỉnh $\mathrm e{:}9$, $\mathrm a{:}7$, $\mathrm b{:}5$, $\mathrm s{:}8$, $\mathrm t{:}4$, $\mathrm u{:}2$, $\mathrm z{:}1$; cạnh $\mathrm e$–$\mathrm a$, $\mathrm a$–$\mathrm b$, $\mathrm e$–$\mathrm s$, $\mathrm s$–$\mathrm t$, $\mathrm t$–$\mathrm u$, $\mathrm u$–$\mathrm z$ (Ví dụ 07.5–07.7);
  - mười hai điểm trên đường thẳng $s=0$, $a_i=i$, $q=6{,}4$; ba tầng $Y_2=\{s,a_4,a_8\}$, $Y_1=\{s,a_2,a_4,a_6,a_8,a_{10}\}$ (Ví dụ 07.8, 07.9, 07.11);
  - véc-tơ bốn chiều: $\mathcal C_1=\{(0;2),(2;0)\}$, $\mathcal C_2=\{(0;0),(3;0)\}$, $x=(0{,}2;1{,}8\,|\,2{,}7;0{,}1)$, $q=(0{,}1;1{,}9\,|\,2{,}5;0{,}2)$, bốn mã $(0,1)$, $(1,0)$, $(0,0)$, $(1,1)$ (Ví dụ 07.14, 07.16, 07.17);
  - mười sáu điểm, bốn tâm thô $\mu_0=(2;2)$, $\mu_1=(8;2)$, $\mu_2=(2;8)$, $\mu_3=(8;8)$, $q=(6;3{,}5)$ (Ví dụ 07.19–07.21).

## 3. Thuật ngữ, ký hiệu và màu

Ký hiệu theo bảng ký hiệu của ghi chú 2d13b51 (không theo dàn ý cũ): điểm trên đường thẳng là $a_i$ (không $p_i$); phần dư là $e(y)$ (không $r$); bề rộng chùm khi chèn là $ef_c$; ứng viên đang mở là $g$; bậc tối đa $\Delta$; bậc khi cắt $M'$; đỉnh của đồ thị ví dụ viết chữ đứng ($\mathrm e,\mathrm a,\ldots$) kèm khoảng cách sau dấu hai chấm. Chỉ số véc-tơ của kho đếm từ 1, chỉ số tâm và mã đếm từ 0, đoạn đếm từ 1 (như ghi chú).

| Tiếng Việt | Tiếng Anh (lần đầu trên mặt trang) | Trang đầu tiên | Ký hiệu | Màu |
|---|---|---|---|---|
| hàng xóm gần nhất; độ thu hồi tại $K$ | recall@K | `s01-02` (Nhắc lại $\mathcal N_K$), `s01-06` (recall@K) | $\mathcal N_K(q)$, $\operatorname{recall@}K$ | — |
| cấu trúc heap; heap cực đại | — (từ gốc là heap) | `s01-02` (Nhắc lại) | $H$ | — |
| tìm gần đúng $K$ hàng xóm | approximate nearest neighbor search | `s01-06` (tiêu đề) | $\widehat{\mathcal N}_K(q)$ | — |
| chỉ mục hàng xóm | vector index | `s01-06` | — | — |
| độ thu hồi trung bình | mean recall | `s01-09` | $\overline{\operatorname{recall@}K}$ | — |
| đồ thị thế giới nhỏ phân tầng | hierarchical navigable small world, HNSW | `s01-11` (tiêu đề) | — | — |
| lượng tử hóa tích | product quantization, PQ | `s01-13` (tiêu đề) | — | — |
| tệp đảo | IVF ở `s01-13`; inverted file, IVF ở `s05-02` | `s01-13` | — | — |
| tập đã đo | — | `s02-01` | $V$, $n_c=\lvert V\rvert$ | `\tA` |
| đồ thị lân cận; láng giềng | proximity graph; neighbor | `s02-02` | $G$, $G[v]$, $\Delta$ | — |
| tập điểm vào; điểm vào | entry points; entry point | `s02-02` | $ep$ | — |
| đi tham lam | greedy search | `s02-03` | — | — |
| cực tiểu cục bộ | local minimum | `s02-03` | $\prec$ (trên mặt trang từ `s02-05`) | — |
| tìm kiếm chùm; bề rộng chùm | beam search (tiêu đề `s02-04`); beam width (ghi chú diễn giả) | `s02-04` | $ef$; $C$, $g$, $W$, $f$ | — |
| tầng; tầng cao nhất; hệ số tầng | layer | `s03-02` | $\ell$, $L$, $Y_h$, $G_h$, $v_0$; $m_L$ | — |
| tỷ lệ tầng | — | `s03-08` | $\rho=e^{-1/m_L}$ | `\tB` |
| bề rộng chùm khi chèn; bậc tối đa | — | `s03-06` | $ef_c$; $M$, $M_{\max}$, $M_{\max0}$, $M'$ | — |
| mã định danh | — | `s02-12` (chú giải: $s_{id}$ byte mỗi mã), `s03-11` | $s_{id}$, $B$ | — |
| điểm tái dựng | reconstruction | `s04-01` | $\hat y$, $\varepsilon$ | — |
| bộ mã; tâm; lượng tử hóa véc-tơ | codebook; centroid; vector quantization, VQ | `s04-02` | $\mathcal C$, $c_i$, $k$ | — |
| đoạn; bộ mã con | — | `s04-03` | $m$, $y^{(j)}$, $\mathcal C_j$, $c_{j,i}$, $k^*$ | $m$: `\tC` |
| khoảng cách bất đối xứng | asymmetric distance computation, ADC | `s04-06` | $\widetilde d(q,y)$ | — |
| bảng tra | lookup table | `s04-06` | $T[j,i]$ | — |
| tâm thô; danh sách đảo | coarse centroid | `s05-01` | $\mu_i$, $k_c$, $L_i$ | — |
| số danh sách mở | nprobe | `s05-02` | $\mathit{nprobe}$ | `\tD` |
| phần dư; truy vấn dư | residual | `s05-04` | $e(y)$, $\tilde q_i$ | — |
| danh sách cân bằng | — | `s05-08` | $\lvert L_i\rvert=N/k_c$ | — |
| xếp lại | re-ranking | `s04-10` | — | — |

## 4. Listing, công thức trung tâm, kết quả chính

### 4.1 Listing

| Trang | Thủ tục (tên trên listing và trong ghi chú) | Khối ghi chú | Hàm Python của gói | Số dòng | Bố cục |
|---|---|---|---|---|---|
| `s01-07` | QUÉT-ĐẦY-ĐỦ; GIỮ-K-NHỎ-NHẤT | Thuật toán 07.2 | `quet_day_du`, `giu_k_nho_nhat` | 7; 10 | hai cột |
| `s02-05` | TÌM-TRÊN-TẦNG | Thuật toán 07.8 | `tim_tren_tang` | 12 | một cột |
| `s03-03` | TÌM-HNSW | Thuật toán 07.13 | `tim_hnsw` | 6 | một cột |
| `s03-06` | CHÈN-HNSW; RÚT-TẦNG, CHỌN-LÁNG-GIỀNG, CẮT-BẬC | Thuật toán 07.16 | `chen_hnsw`, `rut_tang`, `chon_lang_gieng`, `cat_bac` | 14 + 6; 2 + 2 + 3 + 1 | hai cột (cột trái 14 dòng; cột phải: sáu dòng cuối của CHÈN-HNSW, ba thủ tục con, một dòng chú thích $M'$) |
| `s04-08` | QUÉT-MÃ-PQ, LẬP-BẢNG-TRA; CHẤM-MÃ, MÃ-HÓA-PQ | Thuật toán 07.27 | `quet_ma_pq`, `lap_bang_tra`, `cham_ma`, `ma_hoa_pq` | 9; 4 + 2 + 4 | hai cột |
| `s05-05` | TÌM-IVF-PQ; CHỌN-DANH-SÁCH | Thuật toán 07.32 | `tim_ivf_pq`, `chon_danh_sach` | 14; 6 | hai cột |

Người viết deck chép listing từ khối thuật toán của ghi chú, giữ tên thủ tục, tên biến và chú thích bước `▷ …`; tên hàm Python kiểm lại trong `materials/lec-07/code/practice-README.md` (gói có 16 hàm trùng các khối gập của ghi chú). Số dòng ở bảng là số dòng của listing trong mục 6 (dòng tiêu đề thủ tục và dòng nhãn `▷` đứng riêng đều tính); mọi listing ≤ 14 dòng mỗi cột; listing hai cột có mọi dòng ≤ 34 ký tự (vòng 3; nửa khung 1280 ở cỡ chữ 24 px của `pre.ex-code`, `pre-wrap`, còn lề); dòng dài hơn thì nhãn `▷` đứng thành dòng riêng hay lời gọi xuống dòng, listing một cột (`s02-05`, `s03-03`) ≤ 61 ký tự. Trong mục 6, mỗi cột là một khối mã riêng.

### 4.2 Công thức trung tâm (NT31)

| Công thức | Trang | Chú giải (`\underbrace` và `.formula-legend`) | Dòng thay số | Trực quan |
|---|---|---|---|---|
| $\operatorname{recall@}K(q)=\dfrac{\lvert\tA{V}\cap\mathcal N_K(q)\rvert}{K}$ | `s02-01` | (1) hàng xóm đã đo; (2) số cần trả | công thức hiển thị $V=\{y_1,y_3,y_4,y_5\}$, $\mathcal N_3(q)=\{y_4,y_2,y_5\}$: $2/3$ | cần $V$ nhỏ chứa phần lớn $\mathcal N_K(q)$ |
| $\Pr[\ell\ge h]=\tB{\rho}^h$, $\mathbb E\lvert Y_h\rvert=N\tB{\rho}^h$, $\rho=e^{-1/m_L}$ | `s03-08` | (1) lên tầng $h$; (2) cỡ tầng; (3) tầng trên mỗi điểm ($\mathbb E[\ell]=\rho+\rho^2+\cdots=\rho/(1-\rho)$); lý do của (1) là công thức hiển thị $\ell\ge h\iff U\le e^{-h/m_L}=\rho^h$; hình S32 (trục $U$) | $m_L=1/\ln16$: $\rho=1/16$, $\mathbb E[\ell]=1/15$ (số tầng của kho ở `s03-09`) | rút độc lập: mỗi tầng giữ chừng $\rho$ tầng dưới |
| $N\,(\underbrace{4D}_{(1)}+\underbrace{s_{id}B}_{(2)})$, $B=M_{\max0}+M_{\max}\dfrac{\tB{\rho}}{1-\tB{\rho}}$ | `s03-11` | $S$: số byte; (1) véc-tơ gốc; (2) láng giềng; $B$: số mã láng giềng mỗi điểm, nhãn $\mathbb E[\ell]$ dưới $\rho/(1-\rho)$ | $10^{10}(12\,288+264{,}5)\approx125{,}5$ TB (Mô hình: số thực 4 byte, $s_{id}=8$) | véc-tơ gốc $122{,}88$ TB, ít nhất $97{,}9\%$, gấp $20{,}48$ lần 6 TB: phải nén |
| $\lvert d(q,y)-d(q,\hat y)\rvert\le d(y,\hat y)$ | `s04-01` | (1) đúng; (2) ước lượng; (3) sai số; $d_{(K)}$, "khe", "thứ K" là nhãn của S12 | ở câu hỏi của mạch `s04-07`: $0{,}5568-0{,}2646=0{,}2922$, lời giải $\sqrt{0{,}18}\approx0{,}4243$ (vòng 1: bỏ khỏi `s04-01`) | dòng (b) và hình S12: khe hơn $2\varepsilon$ giữ thứ tự |
| $\widetilde d(q,y)^2=\sum_{j=1}^{\tC{m}}T[j,i_j]$ | `s04-06` | (1) ô đoạn $j$; bình phương tách theo đoạn | $\widetilde d(q,x)^2=0{,}02+0{,}29=0{,}31$ (công thức hiển thị) | hình S16b: mã chọn hai ô của bảng của $q$ |
| $k^*D+\tC{m}N+O(N\log K)$ (chi phí QUÉT-MÃ-PQ) | `s04-11` | (1) bảng $\tC mk^*$ ô; (2) chấm mã; (3) heap; "mọi trường hợp" | công thức hiển thị $\tC mN=5{,}12\cdot10^{12}$: $5{,}12$ s $=30{,}72/6$ s $=512\cdot10$ ms | (dòng so với 10 ms; ghi chú diễn giả: chấm mã chiếm gần hết) |
| $\lVert q-\hat y\rVert=\lVert\tilde q_i-\hat e\rVert$ | `s05-04` | (1) truy vấn dư; (2) mã phần dư | $\tilde q_1=(-2;1{,}5)$, $e(y_8)=(-1{,}5;0{,}5)$: $1{,}25$; $\tilde q_0=(4;1{,}5)$: $31{,}25$; bảng $y_5$, $y_9$, $y_{13}$ cùng mã: $7{,}25$; $37{,}25$; $13{,}25$, cột "một bảng $\tilde q_1$": cả ba $7{,}25$ | một bảng chung: ba điểm cùng $7{,}25$ (khung "gốc chung" của S19) |
| $k_cD+\tD{\mathit{nprobe}}\cdot k^*D+\tC{m}\,\tA{n_c}+O(n_c\log K)$, $n_c=\mathit{nprobe}\cdot N/k_c$ | `s05-08` | (1) chọn danh sách; (2) lập bảng; (3) chấm mã | bảng hai cột IVF-PQ và quét mã PQ: $3{,}072\cdot10^8$; $5{,}03\cdot10^7$; $3{,}277\cdot10^9$; tổng $\approx3{,}63$ ms, so với $5{,}12$ s; $n_c=6{,}4\cdot10^6$; bộ nhớ $5{,}2$ TB $+1{,}23$ GB; dữ kiện $N$, $D$, tốc độ ở công thức hiển thị của dòng Mô hình | vừa 10 ms và 6 TB |
| $ND+O(N\log K)$ (chi phí QUÉT-ĐẦY-ĐỦ) | `s01-07` | (1) đo; (2) giữ; bộ nhớ phụ $O(K)$ | (kho mười tỷ ở `s01-05`, S1) | gốc heap là điểm xa nhất đang giữ |
| $d(q,u)\le d(q,v)+d(v,u)$ | `s02-02` | (1) $v$ gần $q$; (2) cạnh ngắn | danh sách kề của đồ thị bảy đỉnh (công thức hiển thị), $\Delta=2$ | láng giềng của điểm gần $q$ cũng gần $q$ |
| $\lvert V\rvert D+O(\lvert V\rvert\log\lvert V\rvert)$; $N(4D+s_{id}\Delta)$ byte | `s02-12` | (1) phép đo; (2) heap; (3) véc-tơ; $s_{id}$ byte mỗi mã | $\lvert V\rvert\cdot3072\le10^{10}\Rightarrow\lvert V\rvert\le3{,}26\cdot10^6$ | $V$ lớn dần theo cạnh: đường dài, đo nhiều |
| $\sum_i(\lvert L_i\rvert/N)\lvert L_i\rvert\ge N/k_c$ | `s06-05` | (1) xác suất truy vấn rơi vào $L_i$; (2) cỡ danh sách; (3) $N/k_c$, bằng khi mọi $L_i$ cùng cỡ | hình S24: $2{,}44$ so với $8{,}15$; $31{,}74$ so với 106 | danh sách lớn hứng nhiều truy vấn hơn |

### 4.3 Kết quả chính

| Kết quả | Trang | Giả thiết không được bỏ |
|---|---|---|
| Mệnh đề 07.3 (tính đúng, chi phí quét đầy đủ) | `s01-07`, `s01-08` | cặp so theo thứ tự từ điển; khoảng cách đúng |
| Mệnh đề 07.4 (độ thu hồi bằng phần đúng của tập đã đo) | `s02-01` | khoảng cách đúng trên $V$; trả $\min(K,\lvert V\rvert)$ điểm đầu của $V$ |
| Mệnh đề 07.7 (đi tham lam dừng ở cực tiểu cục bộ) | `s02-03` (ghi chú diễn giả; định nghĩa trên mặt trang) | $\prec$ là thứ tự toàn phần chặt |
| Mệnh đề 07.9, Hệ quả 07.10 (tìm kiếm chùm) | `s02-09`, `s02-10`, `s02-11` | $G$ hữu hạn; khoảng cách đúng |
| Hệ quả 07.14, Nhận xét 07.17 (bảo đảm của đồ thị phân tầng) | `s03-05`, `s03-10` | $v_0\in Y_L$; $ef\ge K$ |
| Mệnh đề 07.15 (phân phối tầng) | `s03-08`, `s03-09` | $U$ đều trên $(0,1]$, độc lập; $h$ nguyên |
| Mệnh đề 07.18 (bộ nhớ, cận trên của kỳ vọng) | `s03-11`, `s03-12` | bậc tối đa $M_{\max0}$, $M_{\max}$; phân phối tầng của 07.15 |
| Mệnh đề 07.20 (sai lệch, khe $2\varepsilon$) | `s04-01`, `s04-07`, `s04-11` (ghi chú diễn giả), `s06-02` | $d$ là độ đo khoảng cách; (b) mọi sai số $\le\varepsilon$ |
| Mệnh đề 07.24 (mã hóa theo đoạn, cỡ mã) | `s04-04`, `s04-05` | khoảng cách Euclid; $D$ chia hết cho $m$ |
| Mệnh đề 07.26 (khoảng cách bất đối xứng bằng tổng bảng tra) | `s04-06` | bình phương chuẩn Euclid là tổng theo đoạn |
| Mệnh đề 07.28 (quét mã PQ) | `s04-11` | như Thuật toán 07.27 |
| Mệnh đề 07.31 (phần dư, truy vấn dư) | `s05-04` | truy vấn dư tính theo tâm của chính danh sách |
| Mệnh đề 07.33 (tệp đảo: hai nguồn thiếu; chi phí) | `s05-07`, `s05-08`, `s06-05` (giả thiết cân bằng) | (b) danh sách cân bằng cho $n_c=\mathit{nprobe}\cdot N/k_c$ |

## 5. Kế hoạch hình (NT25, NT29, NT30)

Mọi hình mới là SVG `*-slide.svg` trong `2627-1/img/lec-07/`, `role="img"`, `<title>` và `alt`, **nhãn ≤ 5 âm tiết** đặt trên phần tử (đo bằng phông thật, bài học Bài 13), chữ ≥ 18 px ở kích thước hiển thị; bộ sinh ở `tools/courses/ds-foundation-algorithms/2627-1/img/lec-07/generate_svg.py`. Phần tô dùng viền đậm và nhãn chữ, không chỉ màu; màu đại lượng theo mục 3. Hình của ghi chú (`note-*.svg`) giữ nguyên cho ghi chú (NT25); bản `-slide.svg` vẽ lại cùng dữ liệu. Câu khẳng định của mỗi hình nằm trên mặt trang (cột cuối), không trong hình.

| Mã | Tệp | Trang | Loại NT30 | Nội dung và nhãn (mỗi nhãn ≤ 5 âm tiết) | Phần tô | Khẳng định (trên mặt trang) |
|---|---|---|---|---|---|---|
| S1 | `van-de-trung-tam-slide.svg` | `s01-05` | so sánh | dải quy trình "câu hỏi" → "mô hình nhúng" → "véc-tơ $q$" → "chỉ mục" → "$K$ đoạn văn"; hai cặp thanh, trục log: "quét đầy đủ" $30{,}72$ s bên "ngân sách" 10 ms ("gấp 3072", "$ND$ phép tính", "$10^{12}$/s"); "kho gốc" $122{,}88$ TB bên "bộ nhớ" 6 TB ("gấp 20,48", "$4ND$ byte", "4 byte mỗi số", "1 TB = 10¹² byte"); thẻ "bài toán 1", "bài toán 2" | hai thanh vượt ngân sách | (câu hỏi trung tâm) |
| S2 | `do-thu-hoi-slide.svg` | `s01-06` | cấu trúc | trục khoảng cách với $y_4$, $y_2$, $y_5$, $y_1$, $y_3$; ngoặc "tập đúng" trên ba điểm đầu; vạch "ranh giới $K=3$"; ô vuông "trả" trên $y_4$, $y_5$, $y_1$; $y_2$ nhãn "thiếu" | giao $y_4$, $y_5$ | độ thu hồi $2/3$ |
| S3 | `quet-heap-slide.svg` + `quet-heap-run-1..6.svg` | `s01-08` | trạng thái, chồng lớp | năm ô ghi khoảng cách, năm khung "lượt 1"…"lượt 5"; lớp $i$ (trong suốt, cộng dồn) điền khung lượt $i$: heap sau lượt, "gốc", "chèn", "thay gốc"; lớp 6 "lấy ra: $y_5,y_2,y_4$", "đảo", "$y_4,y_2,y_5$" | ô vừa đo; gốc | $H$ cuối là $\{y_2,y_4,y_5\}$ |
| S4 | (bỏ) | — | — | trang định nghĩa `s02-02` không có hình (cổng storyboard) | — | — |
| S5 | `tham-lam-slide.svg` | `s02-03` | quá trình | bảy đỉnh ghi khoảng cách ("e:9"…"z:1"), "điểm vào"; đường e, a, b đậm, số "1", "2"; "đã đo", "4 phép đo"; s "8 > 7", "bị bỏ"; b "cực tiểu cục bộ"; z "gần nhất" | đường đi, b | đi tham lam dừng ở $\mathrm b$, xa $\mathrm z$ |
| S5b | `chum-y-tuong-slide.svg` | `s02-04` | so sánh | hai khung sau lượt 1, cùng cách vẽ với S5, S6: "$ef=1$" (chỉ a, s "bị bỏ"); "$ef=3$" (a, s, e "trong $W$", a và s "chờ mở", a "mở tiếp", e "$f$, xa nhất", mũi tên "còn đường"); hộp "$W$: a7 s8 e9", "$C$: a7 s8" | s ở hai khung | $ef=3$ giữ $\mathrm s$ để mở sau |
| S6 | `tim-chum-slide.svg` + `tim-chum-run-1..7.svg` | `s02-06`, `s02-07` | trạng thái, chồng lớp | lớp $k$ (nền đặc) là trạng thái sau lượt $k$: "đã đo", "trong $W$", "chờ mở", "đang mở"; lớp 1 "chùm giữ s"; lớp 2 "rời $W$"; lớp 7 đường e, s, t, u, z đậm; `s02-07` lấy lớp 3 làm nền | đỉnh vừa đo, vừa đổi | (bảng vết trên trang) |
| S7 | `do-thi-ef2-slide.svg` | `s02-11` | trạng thái | khi dừng: e, a, s, b "đã đo"; b, a "trong $W$"; s "bị chặn", "rời $W$ lượt 2"; "$f=\mathrm a{:}7$", "$g=\mathrm s{:}8$", "a, b đã mở"; t, u, z "chưa đo" | s, ba đỉnh chưa đo | (lời giải câu hỏi trên trang) |
| S8 | `canh-dai-slide.svg` | `s03-01` | so sánh | hai hàng mười hai điểm, trục "$s=0$", "$a_i=i$"; hàng trên "6 bước", cung $a_4$–$a_8$ nét đứt "không dùng", "tới đây: 4 bước", "1,4 < 1,6"; hàng dưới ba cung dài, "3 bước"; $q$ giữa $a_6$, $a_7$ | hai đường đi | chỉ thêm $a_4$–$a_8$ vẫn 6 bước; ba cạnh dài rút còn 3 |
| S9 | `phan-tang-slide.svg` | `s03-02` | cấu trúc | ba dải "tầng 2" ($s,a_4,a_8$, "4 đơn vị", "cạnh dài"), "tầng 1" ("2 đơn vị"), "tầng 0"; nét đứt nối bản sao; "điểm vào"; "$ef=1$" bên hai tầng trên, "$ef\ge K$" bên tầng 0; "chọn đều để đếm"; "$a_{11}$: tầng 0" | cạnh mỗi tầng | $Y_2\subseteq Y_1\subseteq Y_0$ |
| S10 | `ba-tang-slide.svg` + `ba-tang-run-1..3.svg` | `s03-04` | trạng thái, chồng lớp | lớp 1–3 (trong suốt, cộng dồn) tô đường đi tầng 2, 1, 0; điểm vào mỗi tầng dấu "đo lại"; lớp 3 "kết quả" $a_6,a_7,a_5$; "K = ef = 3"; "2 bước" (tầng 2), "1 bước" (tầng 1); "gần $q$ nhất" tại $a_8$, "chỉ thêm $a_6$" | đường đi mỗi tầng | tổng 12 phép đo |
| S11 | `chen-slide.svg` + `chen-run-1..3.svg` | `s03-07` | trạng thái, chồng lớp | $x=2{,}6$ vòng rỗng; lớp 1 $s\to a_4$ ở tầng 2; lớp 2, 3 cạnh mới đậm ghi "0,6", "1,4" và "0,4", "0,6"; "bậc 3: không cắt", "$\ell=1<L$", "cả $W$", "dài hơn" | cạnh mới | (bảng vết trên trang, dòng bất biến) |
| S32 | `truc-U-slide.svg` | `s03-08` | không gian | trục $U$ từ 0 tới 1, vạch $1/16$; đoạn $[0,1/16]$ phóng to, vạch $1/256$; "$\ell=0$", "$\ell=1$", "$\ell\ge2$", "lại 1/16" | đoạn phóng to | mỗi tầng giữ tỷ lệ $\rho$ của tầng dưới |
| S12 | `sai-so-slide.svg` | `s04-01` | cấu trúc | trái: tam giác $q$, $y$, $\hat y$, "bất đẳng thức tam giác", "đúng", "ước lượng", "sai số"; phải hai khung: "khe > 2ε", "chọn đúng N_K", ngoặc "khe", "thứ K", "thứ K+1", "lệch ≤ ε"; "khe < 2ε", "có thể đổi" | khe | dòng (b): khe lớn hơn $2\varepsilon$ giữ đúng tập trả |
| S13 | `ba-tam-slide.svg` | `s04-02` | cấu trúc | ba ô quanh "$c_0$ (0; 0)", "$c_1$ (2; 0)", "$c_2$ (0; 2)", "tâm học từ dữ liệu"; $x$ tại $(1{,}7;0{,}4)$; ba đoạn ghi "3,05", "0,25", "5,45"; "mã 1" | đoạn $x$–$c_1$ | mã của $x$ là 1 |
| S14 | `tach-doan-slide.svg` | `s04-03` | quá trình | tám ô chia "đoạn 1"…"đoạn 4"; mỗi đoạn một ô "8 bit" và hộp "256 tâm con"; "mã 32 bit"; cặp đối "VQ: lưu 2³² tâm", "PQ: lưu 1024 tâm", "tái dựng 2³² điểm" | bốn chỉ số | cùng 32 bit, PQ lưu 1024 tâm con thay $2^{32}$ tâm |
| S15 | `pq-vi-du-slide.svg` | `s04-04` | so sánh | hai mặt phẳng con "đoạn 1", "đoạn 2", "tâm 0", "tâm 1", mũi tên tới tâm gần nhất; ô "4 cách ghép" với bốn sai số, $(0,1)$ "0,08+0,1=0,18" viền đậm | tâm được chọn | mã $(0,1)$ |
| S16 | `pq-adc-slide.svg` | `s04-07` | so sánh | như S15 thêm $q$; đoạn 2: đoạn $q$–"tâm 1" đậm, "sai lệch ở đây"; mỗi đoạn "ước lượng", "đúng": 0,02 và 0,02; 0,29 và 0,05 | đoạn 2 | (lời giải câu hỏi trên trang) |
| S16b | `bang-tra-slide.svg` | `s04-06` | cấu trúc | lưới $2\times2$ "bảng của $q$", "lập một lần", hàng "đoạn 1", "đoạn 2", cột "tâm 0", "tâm 1"; mã $(0,1)$ viền đậm hai ô, mũi tên "cộng" tới "0,31" | hai ô của mã | mỗi đoạn một lần tra |
| S17 | `quet-ma-slide.svg` + `quet-ma-run-1..9.svg` | `s04-09` | trạng thái, chồng lớp | lớp 1 bảng tra; lớp 2–9 (nền đặc, hai lớp mỗi lượt): lớp chẵn tô hai ô mã $t$ đọc, ghi tổng; lớp lẻ cập nhật heap hai phần tử, "gốc", "thay gốc", "không giữ" | hai ô đang đọc; gốc | trả $y_1$, $y_3$ sau 8 lần tra |
| S18 | `bon-o-slide.svg` | `s05-01` | cấu trúc | mặt phẳng $10\times10$, bốn ô "$L_0$"…"$L_3$", "biên ô"; $q$; $L_1$ "được chấm"; $d^2$ tới bốn tâm "6,25", "18,25", "24,25", "36,25"; $d^2$ "1,25", "2,34", "6,5", "7,25"; $y_3$ "bị thiếu"; khung "đúng: $y_8,y_3,y_7$" | ô mở; $y_3$ | hàng xóm bên kia biên ô bị sót |
| S31 | `khong-gian-du-slide.svg` | `s05-03` | so sánh | trái: bốn ô thu nhỏ, mũi tên "trừ tâm" tới $y_1$, $y_5$, $y_9$, $y_{13}$, ba mũi tên song song "cùng mũi tên"; phải: "không gian dư", mười sáu phần dư, mỗi danh sách một dấu; $(-1;-1)$ "ba điểm, một mã"; $(1;-0{,}5)$ "hai điểm"; "$y_3$"; vùng "bộ mã chung" | điểm $(-1;-1)$ | bốn danh sách dùng chung một bộ mã con |
| S19 | `phan-du-slide.svg` | `s05-04` | cấu trúc | $\mu_0$, $\mu_1$, $y_8$, $q$; mũi tên "$e(y_8)$", "$\tilde q_1$" (đậm), "$\tilde q_0$" (nét đứt); khung "gốc chung": $e(y_8)$–$\tilde q_1$ "1,25", $e(y_8)$–$\tilde q_0$ "31,25", "nhầm danh sách" | $e(y_8)$, $\tilde q_1$ | mỗi danh sách mở một truy vấn dư riêng |
| S20 | `mo-hai-ds-slide.svg` + `mo-hai-ds-run-1..5.svg` | `s05-06` | trạng thái, chồng lớp | lớp 1 bốn đoạn tới bốn tâm: "6,25", "18,25" "chọn"; "24,25", "36,25" "bỏ"; lớp 2–5 (nền đặc, một lớp mỗi hàng bảng vết): $L_1$ "bảng mới", $y_8$ vào; $L_0$ "bảng mới", $y_1$, $y_2$, $y_4$ "không giữ", $y_3$ vào, $y_5$ "rời $H$"; "gốc" mỗi lớp; hai ô "không mở" | ô mở, $H$ | (bảng vết trên trang) |
| S21 | `chon-chi-muc-slide.svg` + `chon-chi-muc-run-1..3.svg` | `s06-01` | so sánh, chồng lớp | hai trục log "bộ nhớ (TB)", "thời gian"; đường "6 TB", "10 ms", ô "ngân sách"; năm phương pháp ghi số ("4ND byte", "512 byte mỗi mã", "6,4·10⁶ mã"); mũi tên "nén mã", "mở 64 danh sách", "thêm 8 byte", "đi theo cạnh"; "4 byte mỗi số"; băm ở mép trên "giữ véc-tơ gốc", "thêm 8 byte mỗi bảng"; lớp 1 "vượt 6 TB", "khỏi đo thời gian"; lớp 2 "vượt 10 ms"; lớp 3 viền IVF-PQ, "tăng nprobe" tới đường 10 ms ("tới 10 ms"), "chấm thêm mã", "đo độ thu hồi" | vùng loại; IVF-PQ | ba bước của danh sách `<ol>` trên mặt trang |
| S22 | `thuc-hanh-du-lieu-slide.svg` | `s07-01` | cấu trúc | "xt: $10^6$", "xb: $10^4$", "xq: 100", "64 chiều", "ô 2"; mũi tên "học", "mã hóa", "tìm"; khối "gt" "hàng xóm đúng", "ô 21" | xb | (dữ kiện của bài tập) |
| S23 | `chuoi-cai-tien-slide.svg` | `s06-02` | quá trình | hai hàng "ít phép đo · (1)", "ít byte · (2)"; một hộp QUÉT-ĐẦY-ĐỦ rẽ hai nhánh; hộp thủ tục VIẾT HOA nhãn vai trò gộp tên phương pháp ("mốc: quét đầy đủ", "chính: đồ thị lân cận", …), nhãn ý tưởng và "thiếu: …"; mũi tên "đo hết N", "đường đi dài", "12 288 byte", "chấm mọi mã"; hộp GIỮ-K-NHỎ-NHẤT "gọi lại", hộp LẬP-BẢNG-TRA · CHẤM-MÃ ("một lần", "từng danh sách"); "dựng: tầng ngẫu nhiên", "dựng: mã hóa", "dựng: gán danh sách"; mũi tên "125,5 TB" | hai hộp "cải tiến" | mỗi cải tiến sửa một giới hạn của thuật toán chính |
| S24 | `danh-sach-lech-slide.svg` | `s06-05` | so sánh | trái "cỡ danh sách": "trung bình" $2{,}44$ ("N/k_c"), "được mở" $8{,}15$ ("106/13"), "gấp 3,34"; mũi tên "×13"; phải: "dự đoán" $31{,}74$, "đo được" 106 (cột chồng và cột quét đầy đủ bỏ ở vòng 3, số ở ghi chú diễn giả) | "đo được", "được mở" | danh sách lớn hứng nhiều truy vấn hơn |
| S25 | `uoc-3072-slide.svg` | `s06-06` | cấu trúc | trục số các ước 192, 256, 384, 512 của 3072; vạch "cận 292"; 256 viền đậm "12 chiều", "256 tâm"; 384, 512 "vượt" | ô 256 | $m=256$ (fragment 1) |
| S26 | `pq-ba-mang-slide.svg` | `s07-02` | cấu trúc | véc-tơ 64 ô, "đoạn 1"…"đoạn 4", "256 byte"; bốn bảng "(4, 256, 16)", "bộ mã con"; lưới "(10 000, 4)", "4 byte"; mũi tên "chỉ số", "nén 64 lần" | một ô byte và hàng nó trỏ | lời giải (a), (b) |
| S29 | `pq-tai-dung-slide.svg` | `s07-05` | quá trình | bố cục S26; "hàng 123", "[123, 0]"; bốn ô $i_1$…$i_4$ trỏ bốn hàng; "[0]"…"[3]"; "ghép" thành "ŷ₁₂₃"; khối "0–15"…"48–63"; dải mờ "xb[123]", "khác ŷ₁₂₃" | hàng 123 | lời giải (a) |
| S27 | `F-kc-slide.svg` | `s07-09` | so sánh | trục log $k_c$ từ 32 tới $16\,384$; đường "so tâm thô", "quét danh sách", đường $F$ hình chữ U; vạch "hai phần bằng" tại $3\,966$; bốn chấm ghi số, 4096 "tốt nhất" | chấm 4096 | dòng "Dấu bằng khi …" |
| S28 | `vung-N-slide.svg` | `s07-10` | cấu trúc | trục log $N$; bốn vùng "64", "256", "1024", "4096", khoảng nguyên mỗi vùng; ranh giới "1 092", "17 476", "279 620", "opt 128", "opt 512", "opt 2048", "×16"; chấm "$2^{20}$", "câu (b)" | vùng 4096 | lời giải (c) |
| S30 | `nok-giam-slide.svg` | `s07-13` | so sánh | sơ đồ không số, bố cục ô như S18: "đã mở", "mở thêm", $y^*$ "vẫn được mở", $z$; hai trục "khoảng cách đúng" ("đo đúng: không giảm") và "ước lượng" ($z$ "lên hạng 1"); "nguồn 1: không tăng", "nguồn 2: tăng được" | $z$ | mở thêm không làm sót thêm hàng xóm; độ thu hồi đo được có thể giảm |

Ba mươi ba hình mới (S1–S32 cùng S5b, S16b; S4 bỏ): 33 tệp lớp 0 và 36 tệp lớp (S3: 6, S6: 7, S10: 3, S11: 3, S17: 9, S20: 5, S21: 3); S6 dùng chung cho hai trang ▶ (`s02-06` hiện lớp 1–3, `s02-07` lấy lớp 3 làm nền và hiện lớp 4–7). Mã S23–S31 thêm ở vòng 1, S32 ở vòng 2, theo thứ tự soạn, không theo thứ tự trang. Hình `do-thi-chum.svg`, `note-tim-tren-tang-trang-thai.svg`, `canh-dai-mot-chieu.svg`, `do-thi-nhieu-tang-gon.svg`, `chen-vi-du.svg`, `tep-dao*.svg`, `pq-vi-du*.svg`, `luong-tu-hoa-vec-to.svg`, `pq-tach-doan.svg`, `bon-chi-muc-kho-mo-dau.svg`, `thuc-hanh-du-lieu.svg` của deck cũ làm mẫu dữ liệu; bản `-slide.svg` vẽ lại theo ký hiệu ghi chú 2d13b51 ($a_i$, $e(y)$, TÌM-TRÊN-TẦNG) và nhãn ≤ 5 âm tiết.

## 6. Từng trang

Mỗi trang ghi: mạch và bước NT-DSFA-14; mục đích; việc của sinh viên; loại NT30; nguồn trong ghi chú; mặt trang (chữ trong ngoặc kép thẳng là chữ trên trang); hình hay fragment; tóm tắt ghi chú diễn giả; quyết định; số đếm (số đo của bộ đếm mục 10), `note-topic-id`, mục tiêu phục vụ.

### Mạch 1 — Mở đầu: hai bài toán hàng xóm gần đúng

#### `lec07-s01-01` — Bìa

- **Mạch / bước:** 1, khung NT11.
- **Mặt trang:**
  - tiêu đề `h1`: "Bài 07 — Chỉ mục hàng xóm gần đúng"
  - luận điểm (một dòng, 15 âm tiết, như dàn ý §1): "Chấp nhận thiếu vài hàng xóm để đo ít véc-tơ và lưu ít byte."
- **Ghi chú diễn giả:** mỗi chỉ mục của bài đổi một phần độ thu hồi lấy thời gian hay bộ nhớ: tìm kiếm chùm và đồ thị phân tầng chỉ đo các véc-tơ gặp trên đường đi; quét mã PQ lưu mỗi véc-tơ bằng vài trăm byte; tệp đảo trên phần dư làm cả hai. Quét đầy đủ là mốc đúng, dùng để đo độ thu hồi của các chỉ mục. Điều kiện của từng bảo đảm (khoảng cách đúng trên tập đã đo, cận sai số tái dựng, danh sách cân bằng) nêu ở mạch 2–5. Nguồn: ghi chú Bài 07, phần mở đầu và Mục 1.
- **Quyết định:** thêm. **Số đếm:** không tính (bìa). **Mục tiêu:** —.

#### `lec07-s01-02` — Tiên quyết và quy ước

- **Mạch / bước:** 1, khung NT11.
- **Mục đích:** nhắc kết quả Bài 01 dùng lại, cấu trúc heap; ký hiệu và đơn vị.
- **Việc của sinh viên:** nhớ lại định nghĩa $\mathcal N_K(q)$, độ thu hồi tại $K$ và chi phí thao tác heap.
- **Loại NT30:** chữ (danh sách nhắc lại).
- **Nguồn:** ghi chú, mục "Kiến thức tiên quyết", "Bảng ký hiệu".
- **Mặt trang:**
  - "**Nhắc lại:** $\mathcal N_K(q)$: $K$ chỉ số gần $q$ nhất."
  - "Heap cực đại: gốc lớn nhất, thay gốc $O(\log K)$."
  - "**Ký hiệu:** kho $Y$: $N$ véc-tơ $D$ chiều; truy vấn $q$."
- **Ghi chú diễn giả:** hai điểm cùng khoảng cách được phân biệt bằng chỉ số nhỏ hơn. $\mathcal N_K(q)$ là Định nghĩa 01.2 (sắp theo cặp khoảng cách, chỉ số; hòa xét theo chỉ số), độ thu hồi là Định nghĩa 01.17, tức $\lvert A\cap\mathcal N_K(q)\rvert/K$ với tập trả $A$; Bài 01 viết $n$, $k$, $\mathbf x_i$, $\mathbf y$, bài này viết $N$, $K$, $y_i$, $q$. Mệnh đề 01.16: xác minh chính xác trả đủ tập đúng khi và chỉ khi tập ứng viên chứa tập đúng; với $K$ hàng xóm cũng vậy. Heap cực đại giữ $K$ phần tử; theo CLRS §6.5: đọc gốc (phần tử lớn nhất) $O(1)$, chèn và thay gốc $O(\log K)$. Số thực 4 byte; 1 TB là $10^{12}$ byte. Băm nhạy cảm cục bộ của Bài 06 (Thuật toán 06.23, Mệnh đề 06.24) chỉ đo các ứng viên chung thùng nhưng giữ nguyên $12\,288$ byte mỗi véc-tơ. Câu ôn nhanh: véc-tơ 3072 chiều chiếm $12\,288$ byte. Nguồn: ghi chú Bài 07, "Kiến thức tiên quyết", "Bảng ký hiệu"; Bài 01, Định nghĩa 01.2, 01.17, Mệnh đề 01.16.
- **Quyết định:** thêm. **Số đếm:** 29 (trần 40). **note-topic-id:** `lec-07-topic-01`. **Mục tiêu:** —.

#### `lec07-s01-03` — Mục tiêu học tập

- **Mạch / bước:** 1, khung NT11, NT34.
- **Mặt trang:** danh sách đánh số (`<ol>`), mỗi dòng ≤ 12 âm tiết:
  - "Phát biểu bài toán, tính độ thu hồi"
  - "Chạy tay tìm kiếm chùm, nêu điều nó bảo đảm"
  - "Truy vấn và chèn trên đồ thị phân tầng"
  - "Mã hóa bằng lượng tử hóa tích, chấm mã bằng bảng tra"
  - "Truy vấn tệp đảo, ước lượng chi phí"
  - "Chọn chỉ mục theo ngân sách"
- **Ghi chú diễn giả:** mục tiêu 1 gồm hai bài toán hàng xóm gần đúng; mục tiêu 3 gồm phân phối tầng và bộ nhớ; mục tiêu 5 ước lượng chi phí theo số danh sách mở; mục tiêu 6 chọn chỉ mục cho một ngân sách thời gian và bộ nhớ. Mỗi mục tiêu có trang giảng và bài tập riêng; bài tập của ghi chú và `exercises.md` ghi mục tiêu chúng luyện. Nguồn: ghi chú Bài 07, "Mục tiêu học tập".
- **Quyết định:** thêm; sáu mục tiêu rút từ câu của ghi chú cho OBJ12 (mục 12). **Số đếm:** 53 (trần 60). **Mục tiêu:** 1–6.

#### `lec07-s01-04` — Nội dung

- **Mạch / bước:** 1, khung NT11.
- **Mặt trang:** danh sách đánh số (`<ol>`) khớp `#/N`:
  - "Mở đầu: hai bài toán hàng xóm gần đúng"
  - "Bài toán ít phép đo: tìm kiếm chùm trên đồ thị lân cận"
  - "Cải tiến: đồ thị thế giới nhỏ phân tầng (HNSW)"
  - "Bài toán ít byte: lượng tử hóa tích và bảng tra khoảng cách"
  - "Cải tiến: tệp đảo trên phần dư (IVF-PQ)"
  - "Tổng kết"
  - "Bài tập trên lớp"
- **Ghi chú diễn giả:** mạch 2–3 giải bài toán 1 (đo ít véc-tơ), mạch 4–5 giải bài toán 2 (lưu ít byte mỗi véc-tơ); mạch 3 kết thúc ở bộ nhớ của đồ thị phân tầng, chỗ bài toán 2 bắt đầu; tệp đảo của mạch 5 dùng lại bảng tra của mạch 4. Nguồn: ghi chú Bài 07, hình cấu trúc chương.
- **Quyết định:** thêm. **Số đếm:** 59 (trần 60). **Mục tiêu:** —.

#### `lec07-s01-05` — Vấn đề trung tâm

- **Mạch / bước:** 1, khung NT11 (câu hỏi trung tâm).
- **Mục đích:** đặt bài toán dữ liệu lớn với số.
- **Việc của sinh viên:** đọc hai khoảng cách tới ngân sách trên hình.
- **Loại NT30:** so sánh (S1).
- **Nguồn:** ghi chú, mở đầu chương và mở đầu Mục 1.
- **Mặt trang:**
  - "Mỗi đoạn văn thành một véc-tơ 3072 chiều."
  - hộp "**Câu hỏi:** tìm $K$ hàng xóm của $q$ trong $10^{10}$ véc-tơ bằng cách nào, với 10 ms và 6 TB?"
- **Hình:** `van-de-trung-tam-slide.svg` (S1): hai cặp thanh trên trục log, "quét đầy đủ" $30{,}72$ s bên "ngân sách" 10 ms ("gấp 3072"), dưới thanh ghi "$ND$ phép tính", "$10^{12}$/s"; "kho gốc" $122{,}88$ TB bên "bộ nhớ" 6 TB ("gấp 20,48"), dưới thanh ghi "$4ND$ byte", "4 byte mỗi số", "1 TB = 10¹² byte". Dải quy trình ngang phía trên: "câu hỏi" → "mô hình nhúng" → "véc-tơ $q$" → "chỉ mục" (viền đậm) → "$K$ đoạn văn". Bên phải cặp thời gian thẻ "bài toán 1", bên phải cặp bộ nhớ thẻ "bài toán 2".
- **Ghi chú diễn giả:** $K$ hàng xóm là $K$ véc-tơ gần $q$ nhất; mỗi véc-tơ 3072 chiều. Kho truy hồi ngữ nghĩa (semantic retrieval) gồm $10^{10}$ đoạn văn bản, mỗi đoạn được một mô hình nhúng biến thành véc-tơ 3072 chiều (BIODS 271, bài 12, tr.17, kho của Ví dụ 01.2). Tốc độ $10^{12}$ phép tính/s, 10 ms và 6 TB là giả định của học phần. Đo mọi véc-tơ cần $ND=3{,}072\cdot10^{13}$ phép nhân cộng; lưu kho cần $4ND$ byte. Băm nhạy cảm cục bộ của Bài 06 cần thêm $8b$ byte mỗi véc-tơ cho $b$ bảng, nên cũng không vừa. Mạch 2–3 trả lời phần "đo véc-tơ nào", mạch 4–5 phần "lưu bao nhiêu byte". Nguồn: ghi chú Bài 07, mở đầu, Mục 1.
- **Quyết định:** thêm; vòng 2: nhãn S1 cho 4 byte mỗi số, $1$ TB $=10^{12}$ byte (báo cáo rà mạch 1, vòng 2); vòng 2: dải quy trình trên S1 cho biết $q$ từ đâu và $K$ kết quả dùng để làm gì (báo cáo rà toàn bài, vòng 2). **Số đếm:** 28 (trần 30). **note-topic-id:** `lec-07-topic-01`. **Mục tiêu:** —.

#### `lec07-s01-06` — Tìm gần đúng (approximate nearest neighbor search) và độ thu hồi

- **Mạch / bước:** 1, khung chung của hai bài toán (bước 1: đầu ra và thước đo).
- **Mục đích:** định nghĩa tìm gần đúng, chỉ mục hàng xóm và độ thu hồi trên năm điểm.
- **Việc của sinh viên:** đọc tập đúng, tập trả trên hình và tính $2/3$.
- **Loại NT30:** cấu trúc (S2).
- **Nguồn:** Định nghĩa 07.1, Ví dụ 07.1, 07.2.
- **Mặt trang:**
  - "**Định nghĩa.** Trả tối đa $K$ chỉ số; độ thu hồi tại $K$ (recall@K):"
  - công thức hiển thị: $\operatorname{recall@}K(q)=\dfrac{\underbrace{\lvert\widehat{\mathcal N}_K(q)\cap\mathcal N_K(q)\rvert}_{(1)}}{\underbrace{K}_{(2)}},\qquad \dfrac{\lvert\{4,5\}\rvert}{3}=\dfrac23$
  - `.formula-legend`: "(1) trả đúng; (2) cần trả."
  - "Chỉ mục hàng xóm (vector index) chọn véc-tơ được đo."
- **Hình:** `do-thu-hoi-slide.svg` (S2): trục khoảng cách với $y_4$ ($0{,}8$), $y_2$ ($1{,}2$), $y_5$ ($1{,}7$), $y_1$ ($2{,}5$), $y_3$ ($3{,}0$); ngoặc "tập đúng" trên ba điểm đầu; vạch nét đứt ở $1{,}7$ nhãn "ranh giới $K=3$"; mỗi điểm được trả ($y_4$, $y_5$, $y_1$) đánh dấu riêng bằng ô vuông nhãn "trả", không dùng ngoặc; giao viền đậm; $y_2$ nhãn "thiếu".
- **Ghi chú diễn giả:** dòng thay số là năm điểm của Ví dụ 07.1; $\widehat{\mathcal N}_K(q)$ là tập trả. sắp năm điểm theo khoảng cách cho $\mathcal N_3(q)=\{4,2,5\}$; chỉ mục trả $\{4,5,1\}$, giao $\{4,5\}$; $y_1$ đứng vào chỗ của $y_2$. Mẫu số luôn là $K$, cả khi tập trả có ít hơn $K$ chỉ số; độ thu hồi bằng 1 khi và chỉ khi tập trả là tập đúng, bất kể thứ tự. Chỉ mục dựng một lần trên $Y$ trước khi có truy vấn; với mỗi $q$, nó chọn véc-tơ được đo, đo bằng khoảng cách nào, rồi trả kết quả. Trên tập truy vấn $Q$, chất lượng là độ thu hồi trung bình. Nguồn: ghi chú Bài 07, Định nghĩa 07.1, Ví dụ 07.1, 07.2.
- **Quyết định:** thêm. **Số đếm:** 30 (trần 30). **note-topic-id:** `lec-07-topic-01`. **Mục tiêu:** 1.

#### `lec07-s01-07` — Thuật toán: QUÉT-ĐẦY-ĐỦ

- **Mạch / bước:** 1, thuật toán phụ (vòng rút gọn: ý tưởng, listing, chi phí).
- **Mục đích:** mốc đúng và mốc chi phí; thủ tục con GIỮ-K-NHỎ-NHẤT dùng lại ở bốn thuật toán sau.
- **Việc của sinh viên:** chỉ ra bước nào chỉ so với gốc.
- **Loại NT30:** listing.
- **Nguồn:** Thuật toán 07.2, Mệnh đề 07.3.
- **Mặt trang:**
  - "Quét đầy đủ là mốc cho độ thu hồi."
  - "Gốc heap là điểm xa nhất đang giữ: chỉ so với gốc."
Cột trái (`<pre>` thứ nhất):

```
QUÉT-ĐẦY-ĐỦ(Y, q, K)
  H ← heap cực đại rỗng
  với i = 1, …, N:
    δ ← d(q, yᵢ)             ▷ đo
    GIỮ-K-NHỎ-NHẤT(H,i,δ,K)  ▷ giữ
  ▷ sắp kết quả
  lấy hết H, đảo, trả chỉ số
```

Cột phải (`<pre>` thứ hai):

```
GIỮ-K-NHỎ-NHẤT(H, i, δ, K)
  ▷ thuật toán sau gọi lại
  ▷ trả có: (δ, i) vào H
  nếu |H| < K:
    chèn (δ, i); trả có  ▷ chèn
  ▷ so cặp theo từ điển
  nếu (δ, i) đứng trước gốc:
    thay gốc bằng (δ, i)
    trả có    ▷ thay gốc, vun lại
  trả không
```

  - công thức hiển thị: $\underbrace{ND}_{(1)}+\underbrace{O(N\log K)}_{(2)}$
  - `.formula-legend`: "(1) đo; (2) giữ; bộ nhớ phụ $O(K)$."
- **Ghi chú diễn giả:** quét đầy đủ cho tập đúng $\mathcal N_K(q)$, dùng để tính độ thu hồi của mọi chỉ mục sau; đầu ra là $\mathcal N_K(q)$ sắp tăng dần. GIỮ-K-NHỎ-NHẤT trả *có* hoặc *không*, vì bốn thuật toán sau gọi lại nó. Các cặp $(\delta,i)$ so theo thứ tự từ điển, nên hai cặp không bao giờ bằng nhau và hòa khoảng cách được phân biệt bằng chỉ số. Gốc của heap cực đại là cặp xa nhất đang giữ: cặp mới đứng sau gốc thì đã có $K$ cặp tốt hơn. Chi phí đúng $N$ lượt trong mọi trường hợp, bộ nhớ phụ $O(K)$ (Mệnh đề 07.3 (b)). Cài đặt: `heapq` của Python chỉ có heap nhỏ nhất, nên hàm `giu_k_nho_nhat` lưu $(-\delta,-i)$; chỉ số trong mã đếm từ 0. Nguồn: ghi chú Bài 07, Thuật toán 07.2, Mệnh đề 07.3; gói `materials/lec-07/code/quet_day_du.py`.
- **Quyết định:** thêm; listing hai cột (`div.ex-grid2`, hai khối `<pre>`), 7 + 10 dòng, mỗi dòng ≤ 34 ký tự; vòng 2: ba chú thích trong cột phải: lý do hàm riêng, nghĩa của *có*, so cặp theo từ điển (chữ trong listing) (báo cáo rà mạch 1, vòng 2); vòng 3: dòng ≤ 34 ký tự, chú thích "vun lại" (báo cáo rà mạch 1, vòng 3). **Số đếm:** 29 (trần 40). **note-topic-id:** `lec-07-topic-01`. **Mục tiêu:** 1.

#### `lec07-s01-08` — Ví dụ: quét đầy đủ năm điểm ▶

- **Mạch / bước:** 1, chạy tay ngay sau listing của thuật toán phụ.
- **Mục đích:** chạy QUÉT-ĐẦY-ĐỦ từng lượt; thấy bất biến của heap.
- **Việc của sinh viên:** đoán thao tác của mỗi lượt trước khi lớp hình hiện.
- **Loại NT30:** trạng thái (S3, hình chồng lớp trong suốt, cộng dồn).
- **Nguồn:** bảng vết sau Thuật toán 07.2; chứng minh Mệnh đề 07.3.
- **Mặt trang:** `data-handrun=true`.
  - "$K=3$; mỗi lượt *đo* rồi *giữ*."
  - "*Sắp kết quả:* $y_4,y_2,y_5$ sau 5 phép đo."
  - "**Bất biến:** sau lượt $i$, $H$ giữ $\min(K,i)$ cặp nhỏ nhất đã đo."
- **Hình:** `quet-heap-slide.svg` (S3), `figure.handrun-stack`: lớp 0 là hàng năm ô $y_1$…$y_5$ ghi khoảng cách $2{,}5$; $1{,}2$; $3{,}0$; $0{,}8$; $1{,}7$ và năm khung trống "lượt 1"…"lượt 5"; lớp $i$ (`quet-heap-run-1..6.svg`, trong suốt, cộng dồn: lớp $i$ chỉ điền khung lượt $i$, năm khung đứng riêng) điền khung lượt $i$: ô $y_i$ viền đậm, heap sau lượt (lượt 1 một nút, lượt 2 hai nút, từ lượt 3 cây ba nút), mỗi nút ghi điểm và khoảng cách, gốc có nhãn "gốc", nhãn thao tác "chèn" (lượt 1–3), "thay gốc" (lượt 4: "0,8 < gốc 3,0", $y_3$ rời, $y_4$ vẽ mờ ở gốc với mũi tên nét đứt đi xuống lá nhãn "chìm xuống", $y_1$ ở gốc viền đậm nhãn "gốc mới"; lượt 5: "1,7 < gốc 2,5", $y_1$ rời, $y_5$ nhãn "ở lại gốc"); ở lượt 3, $y_3$ vẽ ở lá trước, mũi tên nét đứt đi lên gốc nhãn "nổi lên gốc"; góc hình chú thích "≥ gốc: bỏ". Trạng thái cuối: khung 5 là heap $\{y_2,y_4,y_5\}$ gốc $y_5$. Lớp 6 (cùng dòng *Sắp kết quả*): hàng nhỏ "lấy ra: $y_5,y_2,y_4$", mũi tên "đảo", rồi "$y_4,y_2,y_5$".
- **Fragment:** năm lớp hình, mỗi lớp một lượt; fragment thứ sáu là dòng "*Sắp kết quả:*" cùng lớp 6; dòng "**Bất biến:**" đứng sẵn.
- **Ghi chú diễn giả:** lượt 3 đổi gốc từ $y_1$ sang $y_3$ vì $3{,}0$ là khoảng cách lớn nhất đang giữ; lượt 4, $0{,}8$ đứng trước gốc $3{,}0$ nên thay gốc, gốc mới $y_1$; lượt 5, $1{,}7$ thay $y_1$. Bất biến đúng ở mọi lượt: khi $H$ chưa đủ $K$ cặp, *chèn* giữ cả $i$ cặp; khi đã đủ, cặp mới hoặc thay gốc (cặp lớn nhất của $K$ cặp tốt nhất), hoặc đứng sau $K$ cặp đã giữ. Sau lượt $N$, $H$ là $\mathcal N_K(q)$. Nguồn: ghi chú Bài 07, bảng vết sau Thuật toán 07.2; chứng minh Mệnh đề 07.3.
- **Quyết định:** thêm; vòng 2: lớp trong suốt, cộng dồn (khớp Loại NT30); lớp 6 vẽ bước đảo (báo cáo rà mạch 1, vòng 2); vòng 3: bước vun lại heap trên S3 ("nổi lên gốc", "chìm xuống", "gốc mới") (báo cáo rà mạch 1, vòng 3). **Số đếm:** 27 (trần 30). **note-topic-id:** `lec-07-topic-01`. **Mục tiêu:** 1.

#### `lec07-s01-09` — Bài toán 1: tìm gần đúng với ít phép đo

- **Mạch / bước:** 1, bài toán 1, bước 1 (bài toán).
- **Mục đích:** nêu đầu vào, đầu ra, giới hạn của bài toán ít phép đo.
- **Việc của sinh viên:** phân biệt "bộ nhớ không ràng buộc" và "thời gian ràng buộc".
- **Loại NT30:** chữ (đặc tả bài toán).
- **Nguồn:** §1.2, "Bài toán 1".
- **Mặt trang:**
  - "**Đầu vào:** kho $Y$ và chỉ mục dựng trước; $q$; $K$."
  - "**Đầu ra:** $K$ chỉ số; trung bình $\operatorname{recall@}K$ trên tập truy vấn (mean recall) cao."
  - "**Mô hình:** chỉ giới hạn 10 ms mỗi truy vấn: đo $n_c\ll N$ véc-tơ."
- **Ghi chú diễn giả:** kho và một chỉ mục dựng trước nằm trong bộ nhớ trong; khoảng cách Euclid đo chính xác cho mọi véc-tơ được đo. Độ thu hồi trung bình lấy trên một tập truy vấn: $\overline{\operatorname{recall@}K}=\frac1{\lvert Q\rvert}\sum_{q\in Q}\operatorname{recall@}K(q)$. Bài toán 1 không ràng buộc bộ nhớ ngoài kho và chỉ mục; giới hạn duy nhất là thời gian, tức số véc-tơ được đo $n_c$. Nguồn: ghi chú Bài 07, §1.2, Định nghĩa 07.1.
- **Quyết định:** thêm; vòng 2: Mô hình nói chỉ giới hạn thời gian (báo cáo rà mạch 1, vòng 2). **Số đếm:** 39 (trần 40). **note-topic-id:** `lec-07-topic-01`. **Mục tiêu:** 1.

#### `lec07-s01-10` — Ví dụ: ngân sách 10 ms

- **Mạch / bước:** 1, bài toán 1, bước 2 (ví dụ); câu hỏi của mạch 1 (NT33); ví dụ quy mô, một phép chia (ví dụ tính tay của mạch là năm điểm, `s01-08`).
- **Mục đích:** đổi ngân sách thời gian ra số véc-tơ đo được.
- **Việc của sinh viên:** chọn phương án và tính.
- **Loại NT30:** công thức (phép tính một dòng).
- **Nguồn:** Ví dụ 07.3.
- **Mặt trang:**
  - "$10^{12}$ phép tính/s; mỗi khoảng cách $D=3072$ phép nhân cộng."
  - "**Câu hỏi:** 10 ms đo bao nhiêu véc-tơ?"
  - "(A) $10^{10}$ · (B) $3{,}26\cdot10^6$ · (C) $3{,}26\cdot10^8$"
  - công thức hiển thị (fragment): $n_c\le\dfrac{10^{12}\cdot0{,}01}{3072}\approx3{,}26\cdot10^6$
  - "**Lời giải:** (B), $0{,}033\%$ kho." (fragment)
- **Fragment:** công thức hiển thị, rồi dòng "Lời giải:" (mạch mở đầu được dùng fragment, NT-DSFA-16 c).
- **Ghi chú diễn giả:** chỉ mục phải chọn vài triệu véc-tơ đáng đo trong mười tỷ. (A) là số phép tính trong 10 ms, quên chia cho $D$; (C) dùng cả một giây thay cho 10 ms. $3{,}26\cdot10^6$ là cận trên của số véc-tơ đo được, chưa kể thao tác chọn véc-tơ; chỉ mục phải chọn ra vài triệu véc-tơ đáng đo trong mười tỷ. Với máy $10^{13}$ phép tính/s (Bài tập 07.1), cận thành $3{,}26\cdot10^7$. Nguồn: ghi chú Bài 07, Ví dụ 07.3, Bài tập 07.1.
- **Quyết định:** thêm. **Số đếm:** 29 (trần 40). **note-topic-id:** `lec-07-topic-01`. **Mục tiêu:** 1.

#### `lec07-s01-11` — Ứng dụng của bài toán 1: đồ thị phân tầng (hierarchical navigable small world, HNSW)

- **Mạch / bước:** 1, bài toán 1, bước 3 (ứng dụng).
- **Mục đích:** nêu hệ thống thật giải bài toán 1 và vai trò của chỉ mục đồ thị trong đó.
- **Việc của sinh viên:** nhận ra tham số đổi độ thu hồi lấy thời gian.
- **Loại NT30:** so sánh (bảng).
- **Nguồn:** §1.2, bảng "Ứng dụng"; Nhận xét 07.11.
- **Mặt trang:**
  - "Véc-tơ nối sẵn vài véc-tơ gần; truy vấn theo cạnh, đo điểm gặp."
  - bảng `Hệ thống | Tham số | Vai trò`: Faiss `IndexHNSWFlat` | `efSearch` | véc-tơ gốc lưu nguyên; hnswlib | `ef` | lớn: chậm, thu hồi cao; pgvector | `hnsw.ef_search` | nhanh hơn tìm đúng
- **Ghi chú diễn giả:** pgvector là phần mở rộng của PostgreSQL. ba hệ thống đều dùng đồ thị phân tầng, một loại đồ thị lân cận; thuật toán chính của bài toán 1 là tìm kiếm chùm trên mỗi tầng. `ef` là bề rộng chùm; lớn thì đo nhiều hơn, chậm hơn, thu hồi cao hơn. `hnsw.ef_search` của pgvector mặc định 40. pgvector mặc định tìm đúng; chỉ mục HNSW đổi một phần độ thu hồi lấy tốc độ. đồ thị nối mỗi véc-tơ với vài véc-tơ gần nó; truy vấn đi trên đồ thị và chỉ tính khoảng cách tới các véc-tơ gặp trên đường đi, nên số phép đo nhỏ hơn nhiều $N$. Faiss `IndexHNSWFlat`: đồ thị phân tầng, véc-tơ gốc lưu nguyên; tham số `M` (số láng giềng), `efConstruction` và `efSearch` (độ sâu duyệt khi thêm và khi tìm) (Faiss wiki, "Faiss indexes"). hnswlib: đồ thị phân tầng viết bằng C++, có giao diện Python, chèn tăng dần; `ef` đổi thời gian lấy độ chính xác (README). pgvector: mặc định tìm đúng; chỉ mục HNSW với `m` mặc định 16, `ef_construction` 64, `hnsw.ef_search` 40, đổi một phần độ thu hồi lấy tốc độ (README). Truy cập 2026-12-23. Nguồn: ghi chú Bài 07, §1.2, Nhận xét 07.11.
- **Quyết định:** thêm; vòng 2: tiêu đề nêu đúng loại đồ thị; cột "Tham số" ghi `efSearch`, `ef_search`, `ef` (ghi chú diễn giả nói đó là cùng một bề rộng chùm); hai phía của đánh đổi (báo cáo rà mạch 1, vòng 2). **Số đếm:** 39 (trần 40). **note-topic-id:** `lec-07-topic-01`. **Mục tiêu:** 1.

#### `lec07-s01-12` — Bài toán 2: tìm gần đúng trong ngân sách bộ nhớ

- **Mạch / bước:** 1, bài toán 2, bước 1 (bài toán) và bước 2 (ví dụ).
- **Mục đích:** nêu đầu vào, đầu ra, giới hạn của bài toán ít byte; đổi 6 TB ra byte mỗi véc-tơ.
- **Việc của sinh viên:** chia ngân sách cho số véc-tơ, so với $4D$.
- **Loại NT30:** chữ (đặc tả bài toán và một phép chia).
- **Nguồn:** §1.3, "Bài toán 2"; Ví dụ 07.4.
- **Mặt trang:**
  - "**Đầu vào, đầu ra:** như bài toán 1, thêm $S$ byte."
  - "**Mô hình:** véc-tơ gốc ở bộ nhớ ngoài; vẫn 10 ms; khoảng cách từ mã."
  - "Nén ít nhất:"
  - công thức hiển thị: $\dfrac{6\cdot10^{12}\ \text{byte}}{10^{10}}=600\ \text{byte},\qquad \dfrac{4\ \text{byte}\cdot D}{600\ \text{byte}}=\dfrac{12\,288}{600}=20{,}48$
- **Ghi chú diễn giả:** ví dụ là kho mở đầu với 6 TB; véc-tơ gốc chiếm $4D=12\,288$ byte, nên phải nén ít nhất $20{,}48$ lần. $S$ nhỏ hơn nhiều $4ND$ byte; véc-tơ gốc, nếu giữ, chỉ nằm ở bộ nhớ ngoài. Giới hạn: $S/N$ byte mỗi véc-tơ và thời gian mỗi truy vấn. Phép tính: $6\cdot10^{12}/10^{10}=600$ byte, trong khi véc-tơ gốc chiếm $4D=12\,288$ byte, nên $12\,288/600=20{,}48$. Khoảng cách ước lượng từ mã nén có thể xếp sai thứ tự, nguồn thiếu thứ hai ngoài "chưa đo". Nguồn: ghi chú Bài 07, §1.3, Ví dụ 07.4.
- **Quyết định:** thêm; ví dụ 07.4 cùng trang với bài toán (mục 12); vòng 2: Mô hình nói vẫn 10 ms; đơn vị 4 byte trong công thức; 20,48 là hệ số nén ít nhất (báo cáo rà mạch 1, vòng 2). **Số đếm:** 29 (trần 40). **note-topic-id:** `lec-07-topic-01`. **Mục tiêu:** 1.

#### `lec07-s01-13` — Ứng dụng của bài toán 2: lượng tử hóa tích (product quantization, PQ)

- **Mạch / bước:** 1, bài toán 2, bước 3 (ứng dụng).
- **Mục đích:** nêu hệ thống thật giải bài toán 2 và vai trò của mã nén trong đó.
- **Việc của sinh viên:** đọc cỡ mã và tham số danh sách trong ba hệ thống.
- **Loại NT30:** so sánh (bảng).
- **Nguồn:** §1.3, bảng "Ứng dụng"; Nhận xét 07.29, 07.34.
- **Mặt trang:**
  - "Mỗi véc-tơ thành mã vài trăm byte; khoảng cách từ mã chỉ gần đúng."
  - bảng `Hệ thống | Vai trò và tham số`: Faiss `IndexPQ` | mã $m$ đoạn, mỗi đoạn $\mathit{nbits}$ bit; Faiss `IndexIVFPQ` | chấm mã vài cụm gần $q$; Milvus `IVF_PQ` | $m\cdot\mathit{nbits}$ bit thay $32D$ bit
  - công thức hiển thị (dòng thay số): $m=512,\ \mathit{nbits}=8:\quad 512\ \text{byte}\le600$
- **Ghi chú diễn giả:** khoảng cách từ mã có thể xếp sai thứ tự hàng xóm. Câu chuyển: quay lại bài toán 1, đo những véc-tơ nào. Faiss `IndexPQ`: mã $\lceil m\cdot\mathit{nbits}/8\rceil$ byte, `M` là số đoạn $m$, `nbits` số bit mỗi mã con, số chiều chia hết cho `M`, so sánh khoảng cách trên miền nén. `IndexIVFPQ`: tệp đảo `nlist` ô, mở `nprobe` danh sách; tên đầy đủ "tệp đảo (inverted file)" ở mạch 5; mỗi phần tử là mã nén kèm mã định danh; khoảng cách trả về là xấp xỉ. Milvus `IVF_PQ`: chia kho thành `nlist` cụm quanh các tâm học từ dữ liệu, mở `nprobe` cụm; mỗi véc-tơ còn $m\cdot\mathit{nbits}$ bit thay cho $32D$ bit (Faiss wiki, "Faiss indexes", "Lower memory footprint"; Milvus, "IVF_PQ"; truy cập 2026-12-23). Nguồn: ghi chú Bài 07, §1.3.
- **Quyết định:** thêm; vòng 2: tiêu đề tên phương pháp; ô bảng nói $m$, $\mathit{nbits}$ đo gì, bỏ `nprobe`, "danh sách" chưa học; dòng thay số nối 600 byte (báo cáo rà mạch 1, vòng 2). **Số đếm:** 40 (trần 40). **note-topic-id:** `lec-07-topic-01`. **Mục tiêu:** 1.

### Mạch 2 — Bài toán ít phép đo: tìm kiếm chùm trên đồ thị lân cận

#### `lec07-s02-00` — Bài toán ít phép đo: tìm kiếm chùm trên đồ thị lân cận

- **Vị trí:** điểm vào mạch 2, `section.strand-title`, `id="mach-2"`.
- **Mặt trang:**
  - số "2."; tên mạch
  - keys: "tập đã đo và độ thu hồi · đồ thị lân cận · đi tham lam và cực tiểu cục bộ · tìm kiếm chùm · bất biến của chùm"
- **Ghi chú diễn giả:** mạch 1 cho ngân sách 10 ms, tức đo được tối đa khoảng $3{,}26\cdot10^6$ trong $10^{10}$ véc-tơ, và thủ tục GIỮ-K-NHỎ-NHẤT. Ý cốt lõi: độ thu hồi chỉ phụ thuộc phần đúng của tập đã đo, nên đồ thị lân cận chọn véc-tơ đáng đo; tìm kiếm chùm mở rộng cách đi tham lam và có bất biến chứng minh được. Đầu ra: số phép đo bằng số đỉnh đã đo; trên đường thẳng mười hai điểm, đường đi có thể dài 6 bước. Nguồn: ghi chú Bài 07, §2.
- **Quyết định:** vòng 3: bỏ dòng dẫn, ý cốt lõi vào ghi chú diễn giả; từ khóa là kiến thức sinh viên nắm được sau mạch, theo thuật ngữ ghi chú, không số hay đối tượng của ví dụ (NT-DSFA-17). **Số đếm:** không tính (trang tiêu đề mạch). **note-topic-id:** `lec-07-topic-02`. **Mục tiêu:** 2.

#### `lec07-s02-01` — Tính chất: chỉ điểm đã đo mới được trả

- **Mạch / bước:** 2, bước 4 (tính chất của bài toán 1: Mệnh đề 07.4).
- **Mục đích:** nêu công thức trung tâm của bài toán 1: độ thu hồi bằng phần đúng của tập đã đo.
- **Việc của sinh viên:** thay $V=\{y_1,y_3,y_4,y_5\}$ của năm điểm vào công thức.
- **Loại NT30:** công thức có chú giải.
- **Nguồn:** Mệnh đề 07.4 và đoạn sau chứng minh.
- **Mặt trang:**
  - "**Mệnh đề.** Đo đúng trên $\tA{V}$, trả $\min(K,\lvert V\rvert)$ điểm đầu của $V$:"
  - công thức hiển thị: $\operatorname{recall@}K(q)=\dfrac{\underbrace{\lvert\tA{V}\cap\mathcal N_K(q)\rvert}_{(1)}}{\underbrace{K}_{(2)}}$
  - `.formula-legend`: "(1) hàng xóm đã đo; (2) số cần trả."
  - "Vì: điểm đúng có $\le K-1$ điểm đứng trước, kể cả trong $V$."
  - công thức hiển thị (dòng thay số): $V=\{y_1,y_3,y_4,y_5\},\ \mathcal N_3(q)=\{y_4,y_2,y_5\}:\ \lvert\{y_4,y_5\}\rvert/3=2/3$
  - "Cần $V$ nhỏ chứa phần lớn $\mathcal N_K(q)$."
- **Ghi chú diễn giả:** phần (a) của mệnh đề, $n_cD$ phép nhân cộng, nằm ở trang chi phí của mạch dưới dạng $\lvert V\rvert D$. chứng minh (b): tập trả nằm trong $V$; ngược lại, một điểm $y$ của $V\cap\mathcal N_K(q)$ có tối đa $K-1$ điểm của $Y$ đứng trước, nên cũng tối đa $K-1$ điểm của $V$, và $y$ nằm trong $\min(K,n_c)$ điểm đầu của $V$. Với năm điểm, $y_2$ không được đo nên thiếu, đúng như chỉ mục trả $\{4,5,1\}$ của mạch 1. Một chỉ mục cho bài toán 1 vì vậy cần chọn $V$ nhỏ mà chứa phần lớn $\mathcal N_K(q)$; mạch 2 và mạch 3 chọn $V$ bằng đồ thị. Nguồn: ghi chú Bài 07, Mệnh đề 07.4.
- **Quyết định:** thêm; vòng 2: $\lvert V\rvert$ thay $n_c$; lý do nêu "kể cả trong $V$"; dòng thay số cùng ký hiệu (báo cáo rà mạch 2, vòng 2). **Số đếm:** 40 (trần 40). **note-topic-id:** `lec-07-topic-02`. **Mục tiêu:** 1, 2.

#### `lec07-s02-02` — Định nghĩa: đồ thị lân cận

- **Mạch / bước:** 2, bước 5 (ý tưởng: đi dần về phía $q$ trên đồ thị dựng sẵn).
- **Mục đích:** nêu tính chất dùng để chọn cách giải và định nghĩa cấu trúc của chỉ mục.
- **Việc của sinh viên:** đọc danh sách kề của $\mathrm e$ trên đồ thị bảy đỉnh (hình ở trang sau).
- **Loại NT30:** công thức có chú giải.
- **Nguồn:** §2.2, đoạn mở và Định nghĩa 07.5.
- **Mặt trang:**
  - "Láng giềng của điểm gần $q$ cũng gần $q$:"
  - công thức hiển thị: $d(q,u)\le\underbrace{d(q,v)}_{(1)}+\underbrace{d(v,u)}_{(2)}$
  - `.formula-legend`: "(1) $v$ gần $q$; (2) cạnh ngắn."
  - "**Định nghĩa.** Đồ thị lân cận (proximity graph), dựng trước: $v$ có $\le\Delta$ láng giềng $G[v]$."
  - "Điểm vào (entry points) $ep$: nơi bắt đầu."
  - công thức hiển thị (đồ thị bảy đỉnh): $G[\mathrm e]=\{\mathrm a,\mathrm s\},\ G[\mathrm a]=\{\mathrm e,\mathrm b\},\ G[\mathrm b]=\{\mathrm a\},\ G[\mathrm s]=\{\mathrm e,\mathrm t\},\ G[\mathrm t]=\{\mathrm s,\mathrm u\},\ G[\mathrm u]=\{\mathrm t,\mathrm z\},\ G[\mathrm z]=\{\mathrm u\};\ \Delta=2$
- **Ghi chú diễn giả:** $d(q,u)\le d(q,v)+d(v,u)$, nên nếu mỗi véc-tơ nối sẵn với vài véc-tơ gần nó, truy vấn đi dần từ một điểm bất kỳ về phía $q$, mỗi bước chỉ đo các điểm nối với điểm đang đứng. Đồ thị dựng một lần trước khi có truy vấn; lưu véc-tơ gốc và danh sách kề tốn tối đa $N(4D+s_{id}\Delta)$ byte, với $s_{id}$ byte mỗi mã định danh. Đồ thị bảy đỉnh của các trang sau có cạnh $\mathrm e$–$\mathrm a$, $\mathrm a$–$\mathrm b$, $\mathrm e$–$\mathrm s$, $\mathrm s$–$\mathrm t$, $\mathrm t$–$\mathrm u$, $\mathrm u$–$\mathrm z$. Nguồn: ghi chú Bài 07, §2.2, Định nghĩa 07.5.
- **Quyết định:** thêm; vòng 2: danh sách kề của đồ thị bảy đỉnh trên mặt trang (ví dụ của định nghĩa); chú giải (1) là một khoảng cách (báo cáo rà mạch 2, vòng 2). **Số đếm:** 40 (trần 40). **note-topic-id:** `lec-07-topic-02`. **Mục tiêu:** 2.

#### `lec07-s02-03` — Ví dụ: đi tham lam dừng ở cực tiểu cục bộ

- **Mạch / bước:** 2, bước 5 (ý tưởng thứ nhất và giới hạn của nó) và bước 4 (Định nghĩa 07.6, Mệnh đề 07.7).
- **Mục đích:** chạy đi tham lam và thấy nó dừng sớm ở $\mathrm b$.
- **Việc của sinh viên:** đếm các đỉnh đã đo trên đường $\mathrm e$, $\mathrm a$, $\mathrm b$.
- **Loại NT30:** quá trình (S5).
- **Nguồn:** Ví dụ 07.5, hình `cuc-tieu-cuc-bo.svg`.
- **Mặt trang:**
  - "Đi tham lam (greedy search): đo láng giềng, tới đỉnh gần nhất."
  - "Dừng khi không láng giềng gần hơn: cực tiểu cục bộ (local minimum)."
  - "$\mathrm b{:}5$ dừng; $\mathrm z{:}1$ gần nhất."
- **Hình:** `tham-lam-slide.svg` (S5): bảy đỉnh với nhãn "e:9", "a:7", "b:5", "s:8", "t:4", "u:2", "z:1", "điểm vào" trên e; đường e, a, b viền đậm với số lần chuyển "1", "2"; bốn đỉnh e, a, s, b tô nền màu `\tA` kèm nhãn "đã đo", bộ đếm "4 phép đo"; $\mathrm s$ nhãn "8 > 7", "bị bỏ"; $\mathrm b$ nhãn "cực tiểu cục bộ"; nhánh t, u, z nét mờ; z nhãn "gần nhất".
- **Ghi chú diễn giả:** lần chuyển 1 đứng ở $\mathrm e{:}9$, đo $\mathrm a{:}7$ và $\mathrm s{:}8$, chuyển tới $\mathrm a$ (đã đo 3 đỉnh); lần chuyển 2 đo $\mathrm b{:}5$, chuyển tới $\mathrm b$ (4 đỉnh); láng giềng duy nhất của $\mathrm b$ là $\mathrm a{:}7$, xa hơn, nên dừng. $\mathrm s{:}8$ thua $\mathrm a{:}7$ ở lần chuyển 1 và bị bỏ, dù đường tới $\mathrm z$ đi qua $\mathrm s$. Thứ tự $u\prec v$ so cặp $(d(q,u),u)$ với $(d(q,v),v)$ theo thứ tự từ điển. Định nghĩa 07.6: $v$ là cực tiểu cục bộ nếu không $u\in G[v]$ nào có $u\prec v$. Mệnh đề 07.7: đi tham lam dừng tại một cực tiểu cục bộ sau nhiều nhất $N-1$ lần chuyển, vì mỗi lần chuyển tới một đỉnh đứng trước đỉnh cũ theo $\prec$, dãy đỉnh giảm ngặt nên không lặp, và có $N$ đỉnh. Hàng xóm gần nhất của $q$ luôn là cực tiểu cục bộ; $\mathrm b{:}5$ cũng là cực tiểu cục bộ mà không gần $q$ nhất. Nguồn: ghi chú Bài 07, Ví dụ 07.5, Định nghĩa 07.6, Mệnh đề 07.7.
- **Quyết định:** thêm; gộp phần cốt lõi của trang cực tiểu cục bộ cũ, Mệnh đề 07.7 vào ghi chú diễn giả (báo cáo rà mạch 2, vòng 1). **Số đếm:** 30 (trần 30). **note-topic-id:** `lec-07-topic-02`. **Mục tiêu:** 2.

#### `lec07-s02-04` — Ý tưởng: tìm kiếm chùm (beam search), bề rộng $ef$

- **Mạch / bước:** 2, bước 5 (ý tưởng cải tiến: giữ nhiều đỉnh thay cho một).
- **Mục đích:** kể ý tưởng tìm kiếm chùm, vai trò của $W$, $C$, $f$ và quy tắc dừng trước khi đọc mã giả.
- **Việc của sinh viên:** so hai khung sau lượt 1 và chỉ ra đỉnh mà chùm 3 giữ lại.
- **Loại NT30:** so sánh (S5b).
- **Nguồn:** đoạn trước và sau Thuật toán 07.8, Hệ quả 07.10.
- **Mặt trang:**
  - "$W$: $ef$ đỉnh tốt nhất; $C$: đỉnh vào $W$, chưa mở."
  - "Mở đỉnh đầu $C$; dừng khi nó xa hơn cả $W$."
  - "$ef=3$ giữ $\mathrm s$; $ef=1$: đi tham lam."
- **Hình:** `chum-y-tuong-slide.svg` (S5b), hai khung cùng đồ thị bảy đỉnh sau lượt 1. Cùng cách vẽ với S5, S6: $\mathrm e$, $\mathrm a$, $\mathrm s$ tô nền "đã đo" ở cả hai khung; $\mathrm t$, $\mathrm u$, $\mathrm z$ nét mờ "chưa đo". Trái, nhãn "$ef=1$": chỉ $\mathrm a$ viền đậm, vòng nét đứt "chờ mở" và mũi tên "mở tiếp" trên $\mathrm a$; $\mathrm s$ tô nền, nhãn "bị bỏ"; $\mathrm e$ nhãn "rời $W$"; cạnh khung hai hộp "$W$: a7", "$C$: a7". Phải, nhãn "$ef=3$": $\mathrm a$, $\mathrm s$, $\mathrm e$ viền đậm nhãn "trong $W$"; vòng nét đứt "chờ mở" trên cả $\mathrm a$ và $\mathrm s$; $\mathrm a$ mũi tên "mở tiếp"; $\mathrm e$ nhãn "$f$, xa nhất"; mũi tên mờ từ $\mathrm s$ tới $\mathrm t$ nhãn "còn đường"; cạnh khung hai hộp "$W$: a7 s8 e9", "$C$: a7 s8". Khẳng định của hình là dòng thứ ba: $ef=3$ giữ $\mathrm s$ để mở sau.
- **Ghi chú diễn giả:** dừng khi đỉnh đầu của $C$ xa hơn cả chùm: mọi ứng viên còn lại đều xa hơn mọi đỉnh của $W$, nên mở tiếp khó làm chùm tốt lên; đây là chỗ thuật toán chấp nhận gần đúng. đi tham lam giữ một đỉnh nên bỏ $\mathrm s$ ngay lần chuyển 1. Tìm kiếm chùm giữ $ef$ đỉnh tốt nhất đã đo trong $W$, một heap cực đại có gốc $f$ là đỉnh xa $q$ nhất trong $W$, và giữ các đỉnh vừa lọt vào $W$ mà chưa mở rộng trong $C$. Mỗi lượt lấy khỏi $C$ ứng viên gần nhất $g$ và đo các láng giềng chưa đo của nó. Thuật toán dừng khi $g$ đứng sau $f$, tức mọi ứng viên còn lại đều xa $q$ hơn mọi đỉnh của $W$; đỉnh chưa đo vẫn có thể gần $q$ hơn. Với $ef=1$ và một điểm vào, thuật toán đo đúng các đỉnh mà đi tham lam đo và trả đúng đỉnh dừng của nó (Hệ quả 07.10). Nguồn: ghi chú Bài 07, Mục 2.3, Hệ quả 07.10.
- **Quyết định:** thêm; thay trang "Cực tiểu cục bộ" của bản trước (định nghĩa sang `s02-03`, ký hiệu $\prec$ sang `s02-05`), theo báo cáo rà mạch 2, vòng 1; vòng 2: vai trò của $C$ và lý do dừng ("xa hơn cả $W$") trên mặt trang; S5b cùng tên $ef$ và cách vẽ với S5, S6 (báo cáo rà mạch 2, vòng 2); vòng 3: khung $ef=1$ vẽ cùng cách khung $ef=3$ (hộp $W$, $C$, "chờ mở", "mở tiếp") (báo cáo rà mạch 2, vòng 3). **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-07-topic-02`. **Mục tiêu:** 2.

#### `lec07-s02-05` — Thuật toán: TÌM-TRÊN-TẦNG

- **Mạch / bước:** 2, bước 5 (ý tưởng) và bước 6 (listing).
- **Mục đích:** nêu ý tưởng giữ chùm $ef$ đỉnh và mã giả đầy đủ.
- **Việc của sinh viên:** chỉ ra đỉnh nào vào $V$, đỉnh nào vào $C$ ở bước *mở rộng*.
- **Loại NT30:** listing.
- **Nguồn:** §2.3, Thuật toán 07.8.
- **Mặt trang:**
  - "**Ký hiệu:** $u\prec v$: $u$ gần $q$ hơn, hòa: chỉ số nhỏ."
  - "**Nhắc lại:** GIỮ-K-NHỎ-NHẤT trả *có* khi giữ."
  - "**Đầu vào:** $q$, $ep\ne\varnothing$, $ef\ge1$, $G$."
  - "**Đầu ra:** $W$ tăng theo $\prec$."
```
TÌM-TRÊN-TẦNG(q, ep, ef, G)
  ▷ C: heap nhỏ nhất theo ≺; W: heap cực đại, gốc f
  V ← ep; C ← ep; W ← ∅                   ▷ khởi tạo
  với mỗi v ∈ ep: GIỮ-K-NHỎ-NHẤT(W, v, d(q, v), ef)
  khi C ≠ ∅:
    g ← lấy khỏi C đỉnh đầu theo ≺       ▷ lấy ứng viên
    nếu f ≺ g: thoát vòng lặp             ▷ kiểm dừng
    với mỗi y ∈ G[g] chưa thuộc V:        ▷ mở rộng
      thêm y vào V; đo d(q, y)
      nếu GIỮ-K-NHỎ-NHẤT(W, y, d(q, y), ef) trả có:
        thêm y vào C
  trả W, sắp tăng theo ≺                  ▷ trả kết quả
```

- **Ghi chú diễn giả:** đầu ra là $W$ sắp tăng theo $\prec$, như dòng cuối của mã giả. $ef$ là bề rộng chùm (beam width); $ef=1$ chỉ nhớ một đỉnh như đi tham lam. Chùm $W$ giữ $ef$ đỉnh tốt nhất trong số đỉnh đã đo. Tập ứng viên $C$ gồm các điểm vào và các đỉnh đã vào $W$ mà chưa mở rộng. Bước *mở rộng* đưa mọi đỉnh mới vào $V$ nhưng chỉ đưa vào $C$ đỉnh lọt vào $W$; bước *kiểm dừng* dừng khi ứng viên tốt nhất $g$ đứng sau $f$, tức mọi ứng viên còn lại xa $q$ hơn mọi đỉnh của $W$; đỉnh chưa đo vẫn có thể gần $q$ hơn. GIỮ-K-NHỎ-NHẤT là thủ tục của quét đầy đủ, gọi với $ef$ thay cho $K$. Nguồn: ghi chú Bài 07, §2.3, Thuật toán 07.8.
- **Quyết định:** thêm; listing 12 dòng (dòng chú thích cấu trúc dữ liệu tính); vòng 2: dòng Đầu ra trước listing (báo cáo rà mạch 2, vòng 2). **Số đếm:** 30 (trần 40). **note-topic-id:** `lec-07-topic-02`. **Mục tiêu:** 2.

#### `lec07-s02-06` — Ví dụ: tìm kiếm chùm với $ef=3$ ▶

- **Mạch / bước:** 2, chạy tay ngay sau listing (lượt 1–3); ví dụ tính tay của mạch (NT23).
- **Mục đích:** chạy TÌM-TRÊN-TẦNG từng lượt, thấy $\mathrm s$ còn trong chùm.
- **Việc của sinh viên:** điền $g$, $f$, đỉnh đo thêm, $C$, $W$ của mỗi lượt.
- **Loại NT30:** trạng thái (bảng vết và S6, lớp 1–3).
- **Nguồn:** Ví dụ 07.6 (lượt 1–3), hình `note-tim-tren-tang-trang-thai.svg`.
- **Mặt trang:** `data-handrun=true`.
  - "$ep=\{\mathrm e\}$, $ef=3$; *khởi tạo:* $V$, $C$, $W$ đều là $\{\mathrm e\}$."
  - bảng `Lượt | $g$ | $f$ khi kiểm | Đo thêm | $C$ | $W$ | $\lvert V\rvert$` (mỗi hàng một fragment):
    - 1 | $\mathrm e{:}9$ | $\mathrm e{:}9$ | $\mathrm a{:}7$, $\mathrm s{:}8$ | $\mathrm a,\mathrm s$ | $\mathrm a,\mathrm s,\mathrm e$ | 3
    - 2 | $\mathrm a{:}7$ | $\mathrm e{:}9$ | $\mathrm b{:}5$ thay $\mathrm e$ | $\mathrm b,\mathrm s$ | $\mathrm b,\mathrm a,\mathrm s$ | 4
    - 3 | $\mathrm b{:}5$ | $\mathrm s{:}8$ | không có | $\mathrm s$ | $\mathrm b,\mathrm a,\mathrm s$ | 4
  - "Lượt 1: $g=f$, không dừng." (cùng hàng 1)
  - "Lượt 3: $\mathrm s$ vẫn trong $C$." (fragment cuối)
- **Hình:** `tim-chum-slide.svg` (S6), `figure.handrun-stack`, lớp 0 là trạng thái khởi tạo; lớp 1–3 (`tim-chum-run-1..3.svg`, nền đặc) là trạng thái sau lượt 1–3: đỉnh "đã đo" tô nền, đỉnh "trong $W$" viền đậm, đỉnh "chờ mở" vòng nét đứt, mũi tên "đang mở" trên $g$; lớp 1 có nhãn "chùm giữ s" trên $\mathrm s$; lớp 2 có nhãn "rời $W$" trên $\mathrm e$; mỗi lớp gắn nhãn "$f$" trên đỉnh xa nhất của $W$, như S5b.
- **Fragment:** ba bước *lấy ứng viên*, *kiểm dừng*, *mở rộng* của mỗi lượt gộp thành một fragment (hàng bảng và lớp hình cùng `data-fragment-index`); dòng "Lượt 1: …" cùng `data-fragment-index` với hàng 1; dòng "Lượt 3: …" là fragment cuối.
- **Ghi chú diễn giả:** lượt 1: $g=\mathrm e=f$, $f\prec g$ sai nên mở rộng $\mathrm e$; $\mathrm a{:}7$, $\mathrm s{:}8$ vào $W$ và $C$. Lượt 2: $\mathrm b{:}5$ đứng trước gốc $\mathrm e{:}9$, thay $\mathrm e$; $\mathrm e$ đã đo, không đo lại. Lượt 3: láng giềng duy nhất của $\mathrm b$ đã đo. Đi tham lam bỏ $\mathrm s$ ở lần chuyển 1; với $ef=3$, $\mathrm s$ còn trong $W$ và trong $C$. Nguồn: ghi chú Bài 07, Ví dụ 07.6.
- **Quyết định:** thêm; vòng 2: sửa lỗi số liệu ($\mathrm e$ rời $W$ ở lượt 2, không phải lượt 3); cột "$f$ khi kiểm" (báo cáo rà mạch 2, vòng 2); vòng 3: nhãn "$f$" mỗi lớp của S6 (báo cáo rà mạch 2, vòng 3). **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-07-topic-02`. **Mục tiêu:** 2.

#### `lec07-s02-07` — Ví dụ: tìm kiếm chùm với $ef=3$ ▶

- **Mạch / bước:** 2, chạy tay (lượt 4–7), cùng tiêu đề với trang trước.
- **Mục đích:** thấy nhánh $\mathrm s,\mathrm t,\mathrm u,\mathrm z$ được mở và thủ tục dừng khi $C$ rỗng.
- **Việc của sinh viên:** chỉ ra vì sao lượt 4 không dừng.
- **Loại NT30:** trạng thái (bảng vết và S6, lớp 4–7).
- **Nguồn:** Ví dụ 07.6 (lượt 4–7), hình `do-thi-chum.svg`.
- **Mặt trang:** `data-handrun=true`.
  - "Lượt 4: $g=f$, không dừng."
  - bảng `Lượt | $g$ | $f$ | Đo thêm | $C$ | $W$ | $\lvert V\rvert$` (mỗi hàng một fragment):
    - 4 | $\mathrm s{:}8$ | $\mathrm s{:}8$ | $\mathrm t{:}4$ thay $\mathrm s$ | $\mathrm t$ | $\mathrm t,\mathrm b,\mathrm a$ | 5
    - 5 | $\mathrm t{:}4$ | $\mathrm a{:}7$ | $\mathrm u{:}2$ thay $\mathrm a$ | $\mathrm u$ | $\mathrm u,\mathrm t,\mathrm b$ | 6
    - 6 | $\mathrm u{:}2$ | $\mathrm b{:}5$ | $\mathrm z{:}1$ thay $\mathrm b$ | $\mathrm z$ | $\mathrm z,\mathrm u,\mathrm t$ | 7
    - 7 | $\mathrm z{:}1$ | $\mathrm t{:}4$ | không có | rỗng | $\mathrm z,\mathrm u,\mathrm t$ | 7
  - "*Trả kết quả:* $W=\{\mathrm z,\mathrm u,\mathrm t\}$ sau 7 phép đo; đi tham lam: $\mathrm b$ sau 4."
- **Hình:** `tim-chum-run-3.svg` làm lớp 0 (trạng thái sau lượt 3), lớp 4–7 (`tim-chum-run-4..7.svg`, nền đặc) như trang trước; lớp 7 có đường $\mathrm e,\mathrm s,\mathrm t,\mathrm u,\mathrm z$ viền đậm.
- **Fragment:** bốn lượt, mỗi lượt một fragment (hàng bảng và lớp hình cùng chỉ số); dòng "Lượt 4: …" hiện ngay sau hàng 4, để sinh viên đoán trước; dòng "*Trả kết quả:*" là fragment cuối.
- **Ghi chú diễn giả:** ở lượt 4, $f\prec\mathrm s$ sai vì $\mathrm s$ chính là $f$, nên $\mathrm s$ được mở rộng; $\mathrm t{:}4$ thay $\mathrm s$. Mỗi lượt sau, đỉnh mới đứng trước gốc và thay gốc. Lượt 7, $\mathrm z$ không còn láng giềng chưa đo; $C$ rỗng nên vòng lặp kết thúc mà không qua *kiểm dừng*. Kết quả đúng ba đỉnh gần $q$ nhất của đồ thị. Nguồn: ghi chú Bài 07, Ví dụ 07.6.
- **Quyết định:** thêm; vòng 2: dòng kết so với đi tham lam (cái giá: thêm 3 phép đo được $\mathrm z$) (báo cáo rà mạch 2, vòng 2). **Số đếm:** 28 (trần 30). **note-topic-id:** `lec-07-topic-02`. **Mục tiêu:** 2.

#### `lec07-s02-08` — Cài đặt: điểm cần lưu ý

- **Mạch / bước:** 2, bước 7 (cài đặt).
- **Mục đích:** bốn điểm khi cài TÌM-TRÊN-TẦNG bằng Python, không mã.
- **Việc của sinh viên:** ghép mỗi điểm với một bước của listing.
- **Loại NT30:** bảng.
- **Nguồn:** đoạn "Cài đặt" sau Ví dụ 07.6; `materials/lec-07/code/do_thi.py` (`tim_tren_tang`, `tim_tren_tang_co_dem`).
- **Mặt trang:**
  - bảng `Bước | Cần lưu ý`: *khởi tạo* | $V$ là tập băm: tra $O(1)$; *giữ* | $W$ lưu $(-\delta,-v)$ trong `heapq`; *lấy ứng viên* | $C$ là `heapq` theo $(\delta,v)$; *mở rộng* | thêm $y$ vào $V$ khi đo
- **Ghi chú diễn giả:** đánh dấu $y$ vào $V$ ngay khi đo để không đo hai lần; đếm lời gọi `kc` để kiểm Mệnh đề 07.9 (c). Hàm `tim_tren_tang(q, ep, ef, G, kc)` dùng `giu_k_nho_nhat` của quét đầy đủ cho $W$; đỉnh là số nguyên, `kc(q, v)` trả khoảng cách. Đánh số $\mathrm e,\mathrm a,\mathrm b,\mathrm s,\mathrm t,\mathrm u,\mathrm z$ là $0,\ldots,6$, lời gọi trên đồ thị bảy đỉnh với $ef=3$ trả $[(1,6),(2,5),(4,4)]$, tức $\mathrm z$, $\mathrm u$, $\mathrm t$. Bản có bộ đếm đếm số lời gọi `kc`, bằng $\lvert V\rvert$. Nguồn: ghi chú Bài 07, §2.3, đoạn "Cài đặt"; gói `materials/lec-07/code/`.
- **Quyết định:** thêm. **Số đếm:** 26 (trần 40). **note-topic-id:** `lec-07-topic-02`. **Mục tiêu:** 2.

#### `lec07-s02-09` — Tính đúng: TÌM-TRÊN-TẦNG

- **Mạch / bước:** 2, bước 8 (đánh giá: bất biến, Mệnh đề 07.9, Hệ quả 07.10).
- **Mục đích:** phát biểu điều tìm kiếm chùm bảo đảm và nối với Mệnh đề 07.4.
- **Việc của sinh viên:** đối chiếu (a) với $W=\{\mathrm z,\mathrm u,\mathrm t\}$ của trang chạy tay.
- **Loại NT30:** chữ (mệnh đề).
- **Nguồn:** Mệnh đề 07.9, Hệ quả 07.10, câu sau chứng minh 07.9.
- **Mặt trang:**
  - "**Mệnh đề.** Khi dừng:"
  - "(a) $W$: $\min(ef,\lvert V\rvert)$ đỉnh đầu theo $\prec$ của $V$;"
  - "(b) mọi láng giềng của $W$ đã đo;"
  - "(c) số phép đo bằng $\lvert V\rvert$."
  - "**Hệ quả.** Đỉnh đầu của $W$ là cực tiểu cục bộ, vì (a), (b)."
  - "$K\le ef$: $\operatorname{recall@}K(q)=\lvert V\cap\mathcal N_K(q)\rvert/K$."
  - "Đỉnh chưa đo có thể gần hơn."
- **Ghi chú diễn giả:** giả thiết: $G$ hữu hạn, $ef\ge1$, khoảng cách đo chính xác. Hệ quả suy từ (a) và (b): đỉnh đầu của $W$ đứng đầu $V$ và mọi láng giềng của nó đã đo. Quy tắc dừng chỉ so các ứng viên đã đo, nên đỉnh chưa đo vẫn có thể gần $q$ hơn. (c): mỗi phép đo ứng với một đỉnh vừa vào $V$. Hệ quả 07.10: đỉnh đầu đứng đầu $V$ theo (a) và mọi láng giềng của nó thuộc $V$ theo (b), nên không láng giềng nào đứng trước nó; với $ef=1$, tìm kiếm chùm đo đúng các đỉnh mà đi tham lam đo. Dòng cuối là Mệnh đề 07.4 áp vào $V$. Với đồ thị bảy đỉnh và $ef=3$: $V$ gồm cả bảy đỉnh, $W=\{\mathrm z,\mathrm u,\mathrm t\}$ đúng ba đỉnh đầu. Bảo đảm chỉ nói về $V$; đỉnh không đi tới được từ $ep$ không bao giờ được đo. Nguồn: ghi chú Bài 07, Mệnh đề 07.9, Hệ quả 07.10.
- **Quyết định:** thêm; vòng 2: Hệ quả nêu lý do (a), (b) (báo cáo rà mạch 2, vòng 2). **Số đếm:** 50 (trần 50). **note-topic-id:** `lec-07-topic-02`. **Mục tiêu:** 2.

#### `lec07-s02-10` — Ý tưởng chứng minh: tính đúng của tìm kiếm chùm

- **Mạch / bước:** 2, bước 8 (bất biến: khởi tạo, duy trì, kết thúc).
- **Mục đích:** ba bước chứng minh Mệnh đề 07.9 (a), (b).
- **Việc của sinh viên:** chỉ ra chỗ dùng "đỉnh rời $W$ không quay lại".
- **Loại NT30:** danh sách đánh số các bước.
- **Nguồn:** chứng minh Mệnh đề 07.9 (nhãn *Khởi tạo*, *Duy trì*, *Kết thúc*).
- **Mặt trang:**
  - "**Bất biến:** $W$ gồm $\min(ef,\lvert V\rvert)$ đỉnh đầu của $V$."
  - danh sách đánh số, tên bước in nghiêng:
    - "*Khởi tạo.* Như QUÉT-ĐẦY-ĐỦ trên $V=ep$."
    - "*Duy trì.* Đỉnh mới qua GIỮ-K-NHỎ-NHẤT một lần, vào $C$ tối đa một lần: dừng."
    - "*Kết thúc.* Rời $W$ thì không quay lại, nên $w\in W$ đã vào $C$; chưa mở thì $g\preceq w\preceq f\prec g$, vô lý."
- **Ghi chú diễn giả:** bất biến: $W$ gồm $\min(ef,\lvert V\rvert)$ đỉnh đứng đầu của $V$ hiện tại. Duy trì: mỗi đỉnh vào $C$ nhiều nhất một lần (khi vừa vào $V$ hoặc thuộc $ep$), mỗi lượt lấy một đỉnh khỏi $C$, nên vòng lặp kết thúc. Kết thúc: một đỉnh chỉ vào $W$ ngay lúc được đo và đã rời $W$ thì không quay lại, nên $w\in W$ lúc dừng đã vào $C$ lúc được đo; nếu nó còn trong $C$ thì vòng lặp dừng ở *kiểm dừng* với $g$ đứng đầu $C$, và $g\preceq w\preceq f\prec g$ mâu thuẫn. $w$ cũng không phải $g$ của lượt dừng vì $f\prec g$ cho $g\notin W$. Vậy $w$ đã qua *mở rộng*. Nguồn: ghi chú Bài 07, chứng minh Mệnh đề 07.9.
- **Quyết định:** thêm; vòng 2: Khởi tạo nói ý (quét đầy đủ trên $ep$); Kết thúc nêu tiền đề "rời $W$ không quay lại" (báo cáo rà mạch 2, vòng 2). **Số đếm:** 49 (trần 50). **note-topic-id:** `lec-07-topic-02`. **Mục tiêu:** 2.

#### `lec07-s02-11` — Ví dụ: $ef=2$ dừng sớm

- **Mạch / bước:** 2, bước 8 (trường hợp biên); câu hỏi của mạch 2 (NT33).
- **Mục đích:** thấy bước *kiểm dừng* chặn $\mathrm s$ khi chùm hẹp.
- **Việc của sinh viên:** chạy tay bốn lượt với $ef=2$ và trả lời.
- **Loại NT30:** trạng thái (S7).
- **Nguồn:** Ví dụ 07.7, hình `note-do-thi-ef2.svg`.
- **Mặt trang:**
  - "**Câu hỏi:** với $ef=2$ từ $\mathrm e$, $W$ khi dừng và số phép đo?"
  - "**Lời giải:** $W=\{\mathrm b,\mathrm a\}$ sau 4 phép đo; lượt 4, $f=\mathrm a$ đứng trước $g=\mathrm s$."
- **Hình:** `do-thi-ef2-slide.svg` (S7): đồ thị bảy đỉnh khi dừng: e, a, s, b "đã đo"; b, a viền đậm "trong $W$"; s vòng nét đứt "bị chặn", "rời $W$ lượt 2"; nhãn "$f=\mathrm a{:}7$" trên a, "$g=\mathrm s{:}8$" trên s, "a, b đã mở"; t, u, z nét mờ "chưa đo".
- **Ghi chú diễn giả:** lượt 1: $g=\mathrm e=f$; đo $\mathrm a{:}7$, rồi $\mathrm s{:}8$ thay $\mathrm e$; $W=\{\mathrm a,\mathrm s\}$, $C=\{\mathrm a,\mathrm s\}$. Lượt 2: $g=\mathrm a$, $f=\mathrm s$; $\mathrm b{:}5$ thay $\mathrm s$; $W=\{\mathrm b,\mathrm a\}$, $C=\{\mathrm b,\mathrm s\}$. Lượt 3: $\mathrm b$ không thêm đỉnh. Lượt 4: $g=\mathrm s{:}8$, $f=\mathrm a{:}7\prec\mathrm s$, dừng. Đáp án sai thường gặp: $W=\{\mathrm z,\mathrm u\}$, khi nghĩ $\mathrm s$ còn trong $C$ thì vẫn được mở. $\mathrm s$ có trong $C$ nhưng bị chặn ở *kiểm dừng*, nên $\mathrm t,\mathrm u,\mathrm z$ không được đo. Nguồn: ghi chú Bài 07, Ví dụ 07.7.
- **Quyết định:** thêm. **Số đếm:** 26 (trần 30). **note-topic-id:** `lec-07-topic-02`. **Mục tiêu:** 2.

#### `lec07-s02-12` — Chi phí: TÌM-TRÊN-TẦNG

- **Mạch / bước:** 2, bước 8 (độ phức tạp theo trường hợp).
- **Mục đích:** đếm phép đo ở trường hợp ít nhất, xấu nhất và trên đồ thị bảy đỉnh.
- **Việc của sinh viên:** đọc bảng và so ba giá trị $ef$.
- **Loại NT30:** bảng và công thức có chú giải.
- **Nguồn:** khối "Chi phí" của Thuật toán 07.8; Hệ quả 07.10; câu sau Ví dụ 07.7.
- **Mặt trang:**
  - công thức hiển thị: $\underbrace{\lvert\tA{V}\rvert D}_{(1)}+\underbrace{O(\lvert V\rvert\log\lvert V\rvert)}_{(2)}\qquad \underbrace{N(4D+s_{id}\Delta)}_{(3)}\ \text{byte}$
  - `.formula-legend`: "(1) phép đo; (2) heap; (3) véc-tơ; $s_{id}$ byte mỗi mã."
  - công thức hiển thị (dòng thay số): $\lvert V\rvert\cdot3072\le10^{10}\ \Rightarrow\ \lvert V\rvert\le3{,}26\cdot10^6$
  - bảng `Trường hợp | Phép đo $\lvert V\rvert$`: ít nhất | $1+\lvert G[ep]\rvert$; xấu nhất | mọi đỉnh tới được; trung bình | đo trên dữ liệu; bảy đỉnh | $ef=1,2$: 4; $ef=3$: 7
  - "$V$ lớn dần theo cạnh: đường dài, đo nhiều."
- **Ghi chú diễn giả:** $4D$: véc-tơ gốc, 4 byte mỗi số; $s_{id}\Delta$: danh sách kề, mỗi đỉnh tối đa $\Delta$ mã đỉnh, mỗi mã $s_{id}$ byte. Đỉnh không đi tới được từ $ep$ thì không bao giờ được đo (trường hợp biên của Thuật toán 07.8). hàng "ít nhất": lượt 1 luôn mở điểm vào. Hàng "ít nhất" giả sử $ep$ một đỉnh; hàng "xấu nhất" đếm các đỉnh đi tới được từ $ep$. Với $ep$ một đỉnh, lượt đầu không dừng vì $g=f$, nên mọi láng giềng của điểm vào được đo. Trường hợp xấu nhất xảy ra khi $ef$ không nhỏ hơn số đỉnh đi tới được: mọi đỉnh này được đo. Hệ quả 07.10: với $ef=1$ và một điểm vào, thuật toán đo đúng các đỉnh mà đi tham lam đo và trả đúng đỉnh dừng của nó; trên đồ thị bảy đỉnh, $ef=1$ và $ef=2$ cùng 4 phép đo, $ef=3$ 7 phép đo và tìm được $\mathrm z$. hnswlib yêu cầu $ef\ge K$; pgvector đặt `hnsw.ef_search` mặc định 40 và ghi rằng giá trị lớn hơn cho độ thu hồi cao hơn, truy vấn chậm hơn (Nhận xét 07.11). Nguồn: ghi chú Bài 07, Thuật toán 07.8, Hệ quả 07.10, Nhận xét 07.11.
- **Quyết định:** thêm; vòng 2: nghĩa của $s_{id}$; dòng kết nói hệ quả (đường dài thì đo nhiều), cầu sang mạch 3 (báo cáo rà mạch 2, vòng 2). **Số đếm:** 40 (trần 40). **note-topic-id:** `lec-07-topic-02`. **Mục tiêu:** 2.

#### `lec07-s02-13` — Bài tập: đi tham lam từ $\mathrm s$

- **Mạch / bước:** 2, bước 10 (bài tập cuối mạch).
- **Mục đích:** luyện TÌM-TRÊN-TẦNG với $ef=1$ và điểm vào khác.
- **Việc của sinh viên:** chạy bốn lượt, ghi đỉnh tốt nhất.
- **Loại NT30:** bảng (lời giải).
- **Nguồn:** Bài tập 07.3 và lời giải.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 07.3):** $ep=\{\mathrm s\}$, $ef=1$; đỉnh trả về, số phép đo?"
  - "**Lời giải:**"
  - bảng `Lượt | $g$ | Đo thêm | Đỉnh tốt nhất`: 1 | $\mathrm s{:}8$ | $\mathrm e{:}9$, $\mathrm t{:}4$ | $\mathrm t$; 2 | $\mathrm t$ | $\mathrm u{:}2$ | $\mathrm u$; 3 | $\mathrm u$ | $\mathrm z{:}1$ | $\mathrm z$; 4 | $\mathrm z$ | không có | $\mathrm z$
  - "Trả $\mathrm z$ sau 5 phép đo; từ $\mathrm e$ chỉ được $\mathrm b$: điểm vào quyết định kết quả."
- **Ghi chú diễn giả:** lượt 1, $\mathrm e{:}9$ không được giữ vì đứng sau $\mathrm s{:}8$; chỉ đỉnh thay được đỉnh tốt nhất mới vào $C$. Năm phép đo: $\mathrm s,\mathrm e,\mathrm t,\mathrm u,\mathrm z$. $\mathrm z$ có khoảng cách nhỏ nhất trong bảy đỉnh, nên là cực tiểu cục bộ, đúng Hệ quả 07.10; từ $\mathrm e$ cùng thủ tục dừng ở $\mathrm b$, nên kết quả phụ thuộc điểm vào. Bài tập 07.4 (thứ tự duyệt láng giềng) làm ở nhà. Nguồn: ghi chú Bài 07, Bài tập 07.3.
- **Quyết định:** thêm. **Số đếm:** 40 (trần 40). **note-topic-id:** `lec-07-topic-02`. **Mục tiêu:** 2.

### Mạch 3 — Cải tiến: đồ thị thế giới nhỏ phân tầng (HNSW)

#### `lec07-s03-00` — Cải tiến: đồ thị thế giới nhỏ phân tầng (HNSW)

- **Vị trí:** điểm vào mạch 3, `section.strand-title`, `id="mach-3"`.
- **Mặt trang:**
  - số "3."; tên mạch
  - keys: "cạnh dài và tầng thưa · truy vấn qua các tầng · phép chèn · phân phối tầng · bộ nhớ của đồ thị phân tầng"
- **Ghi chú diễn giả:** mạch 2 cho TÌM-TRÊN-TẦNG và bảo đảm trên tập đã đo; trên đường thẳng, đường đi từ một đầu có thể dài $N-1$ bước. Ý cốt lõi: đường theo cạnh ngắn thì dài; các tầng thưa có cạnh dài đưa điểm vào tới gần $q$, mỗi điểm vẫn ít láng giềng. Đầu ra: kho mười tỷ véc-tơ cần tối đa khoảng $125{,}5$ TB, trong đó véc-tơ gốc ít nhất $97{,}9\%$, nên mạch 4 nén véc-tơ. Nguồn: ghi chú Bài 07, §3.
- **Quyết định:** vòng 3: bỏ dòng dẫn, ý cốt lõi vào ghi chú diễn giả; từ khóa là kiến thức sinh viên nắm được sau mạch, theo thuật ngữ ghi chú, không số hay đối tượng của ví dụ (NT-DSFA-17). **Số đếm:** không tính (trang tiêu đề mạch). **note-topic-id:** `lec-07-topic-03`. **Mục tiêu:** 3.

#### `lec07-s03-01` — Ví dụ: cạnh dài trên đường thẳng mười hai điểm

- **Mạch / bước:** 3, bước 9 (giới hạn của TÌM-TRÊN-TẦNG) và bước 5 (ý tưởng cải tiến).
- **Mục đích:** thấy cạnh dài rút số bước, và chỉ khi đường đi chạm đầu cạnh.
- **Việc của sinh viên:** đếm số lần chuyển trên hai đồ thị.
- **Loại NT30:** so sánh (S8).
- **Nguồn:** Ví dụ 07.8, hình `note-canh-dai-mot-chieu.svg`.
- **Mặt trang:**
  - "$q=6{,}4$; đi tham lam từ $s$."
  - "Ba cạnh dài: 3 bước thay 6."
  - "Chỉ thêm $a_4$–$a_8$: vẫn 6 bước."
  - "Mỗi bước đo láng giềng: đường dài, nhiều phép đo."
- **Hình:** `canh-dai-slide.svg` (S8): hai hàng mười hai điểm, trục ghi "$s=0$", "$a_i=i$". Hàng trên: đường $s,a_1,\ldots,a_6$ đậm, nhãn "6 bước". Hàng dưới: ba cung dài phía trên trục, đường $s,a_4,a_5,a_6$ đậm, nhãn "3 bước"; $q$ đánh dấu giữa $a_6$ và $a_7$ trên cả hai hàng; dưới $a_4,\ldots,a_8$ của cả hai hàng số nhỏ màu xám "2,4", "1,4", "0,4", "0,6", "1,6" (khoảng cách tới $q$); cung $s$–$a_4$ nhãn "có ích". Hàng trên thêm cung $a_4$–$a_8$ nét đứt mờ, nhãn "không dùng"; tại $a_4$ nhãn "tới đây: 4 bước"; giữa $a_5$ và $a_8$ nhãn "1,4 < 1,6". Khẳng định của hình là dòng hai và dòng ba.
- **Ghi chú diễn giả:** lần chuyển 1 từ $s$ ($6{,}4$): láng giềng $a_1$ ($5{,}4$), $a_4$ ($2{,}4$), chuyển tới $a_4$; lần chuyển 2 từ $a_4$: $a_3$ ($3{,}4$), $a_5$ ($1{,}4$), $a_8$ ($1{,}6$), chuyển tới $a_5$; lần chuyển 3 tới $a_6$ ($0{,}4$), rồi dừng vì $a_5$, $a_7$ xa hơn. Nếu chỉ có cạnh $a_4$–$a_8$, đường từ $s$ đi qua $a_1,a_2,a_3$ trước khi chạm $a_4$, rồi tới $a_5$, $a_6$: vẫn 6 bước. Trên mười hai điểm, số phép đo của hai đồ thị không khác nhau đáng kể; lợi ích của đường ngắn hiện ra trên kho lớn, khi đường đi dài hàng triệu bước. Cạnh dài cần đặt sao cho đường đi từ điểm vào chạm tới đầu của nó; đồ thị phân tầng đặt chúng vào các tầng thưa phía trên. Nguồn: ghi chú Bài 07, Ví dụ 07.8.
- **Quyết định:** thêm; vòng 2: bỏ "Ít bước, ít phép đo" (sai trên ví dụ nhỏ); S8 vẽ trường hợp chỉ có $a_4$–$a_8$ (báo cáo rà mạch 3, vòng 2); vòng 3: khoảng cách tới $q$ dưới $a_4,\ldots,a_8$, $q$ trên cả hai hàng, nhãn "có ích" (báo cáo rà mạch 3, vòng 3). **Số đếm:** 30 (trần 30). **note-topic-id:** `lec-07-topic-03`. **Mục tiêu:** 3.

#### `lec07-s03-02` — Định nghĩa: đồ thị thế giới nhỏ phân tầng

- **Mạch / bước:** 3, bước 5 (ý tưởng) và định nghĩa cấu trúc.
- **Mục đích:** nêu các tầng lồng nhau, mỗi tầng một đồ thị lân cận, một điểm vào trên cùng.
- **Việc của sinh viên:** đọc $Y_2\subseteq Y_1\subseteq Y_0$ trên hình.
- **Loại NT30:** cấu trúc (S9).
- **Nguồn:** đoạn sau Ví dụ 07.8, Định nghĩa 07.12, đoạn mở §3.2.
- **Mặt trang:**
  - "**Định nghĩa.** Điểm $y$ có tầng (layer) ngẫu nhiên $\ell(y)$; $G_h$ trên $Y_h$; điểm vào $v_0\in Y_L$."
  - công thức hiển thị: $Y_h=\{y:\ell(y)\ge h\},\qquad L=\max_y\ell(y),\qquad Y_L\subseteq\cdots\subseteq Y_1\subseteq Y_0$
  - "Tầng thưa: nối điểm kề đã là cạnh dài, dùng ngay từ đầu."
- **Hình:** `phan-tang-slide.svg` (S9): ba dải ngang "tầng 2", "tầng 1", "tầng 0" của đường thẳng mười hai điểm; tầng 2 gồm $s,a_4,a_8$ nối hai cạnh $s$–$a_4$, $a_4$–$a_8$, nhãn "4 đơn vị", "cạnh dài" (cùng nét với S8); tầng 1 gồm $s,a_2,\ldots,a_{10}$ nối các điểm kề, nhãn "2 đơn vị"; tầng 0 đủ mười hai điểm nối các điểm kề; nét đứt dọc nối bản sao của cùng một điểm; nhãn "điểm vào" trên $s$ ở tầng 2; nhãn "$ef=1$" bên hai tầng trên, "$ef\ge K$" bên tầng 0; nhãn "chọn đều để đếm" ở góc hình (tầng thật rút ngẫu nhiên khi chèn); nhãn "$a_{11}$: tầng 0" (vì sao tầng 2 không có cạnh $a_8$–$a_{11}$ của trang trước). Khẳng định của hình là dòng "Tầng thưa: …".
- **Ghi chú diễn giả:** tầng của mỗi điểm được rút ngẫu nhiên khi chèn (Mục 3.3). $Y=Y_0\supseteq Y_1\supseteq\cdots\supseteq Y_L\ne\varnothing$, với $L=\max_y\ell(y)$. Mỗi tầng trên chỉ cần trả một điểm gần $q$ để làm điểm vào cho tầng dưới, nên dùng $ef=1$; tầng 0 chứa mọi điểm và trả kết quả, nên dùng $ef\ge K$. Tầng 2 vượt bốn đơn vị mỗi bước, tầng 1 vượt hai đơn vị. Nguồn: ghi chú Bài 07, Định nghĩa 07.12, §3.2.
- **Quyết định:** thêm; vòng 2: $Y_h$ thành công thức hiển thị; câu nối đủ hai vế; nói rõ hình chọn tầng đều (báo cáo rà mạch 3, vòng 2). **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-07-topic-03`. **Mục tiêu:** 3.

#### `lec07-s03-03` — Thuật toán: TÌM-HNSW

- **Mạch / bước:** 3, bước 6 (listing).
- **Mục đích:** mã giả của truy vấn: $L$ lời gọi với $ef=1$, một lời gọi ở tầng 0.
- **Việc của sinh viên:** chỉ ra lời gọi TÌM-TRÊN-TẦNG nào dùng $ef$.
- **Loại NT30:** listing.
- **Nguồn:** Thuật toán 07.13.
- **Mặt trang:**
  - "Như TÌM-TRÊN-TẦNG, nhưng các tầng trên chọn điểm vào cho tầng 0."
  - "**Đầu vào:** $q$, $K$, $ef\ge K$, $G_0,\ldots,G_L$, $v_0$."
  - "**Đầu ra:** $K$ đỉnh đầu của $W$ ở tầng 0."

```
TÌM-HNSW(q, K, ef)
  ep ← {v₀}                                    ▷ khởi tạo
  với h = L, L−1, …, 1:                        ▷ xuống tầng
    ep ← {đỉnh đầu của TÌM-TRÊN-TẦNG(q, ep, 1, Gₕ)}
  W ← TÌM-TRÊN-TẦNG(q, ep, ef, G₀)             ▷ tìm ở tầng 0
  trả K đỉnh đầu của W                         ▷ trả kết quả
```

- **Ghi chú diễn giả:** mỗi lời gọi dừng theo Mệnh đề 07.9, nên thuật toán dừng sau $L+1$ lời gọi. Với $L=0$, thuật toán là TÌM-TRÊN-TẦNG trên $G_0$ từ $v_0$. Chi phí là tổng số phép đo của $L+1$ lời gọi; trường hợp xấu nhất, mỗi lời gọi đo mọi đỉnh đi tới được trong tầng của nó. Cài đặt: chỉ mục là từ điển `cm` với `cm['Y']`, `cm['G'][h]`, `cm['vao']`; hàm `tim_hnsw` gọi `tim_tren_tang` $L+1$ lần. Nguồn: ghi chú Bài 07, Thuật toán 07.13.
- **Quyết định:** thêm; listing 6 dòng. **Số đếm:** 29 (trần 40). **note-topic-id:** `lec-07-topic-03`. **Mục tiêu:** 3.

#### `lec07-s03-04` — Ví dụ: truy vấn ba tầng ▶

- **Mạch / bước:** 3, chạy tay ngay sau listing; ví dụ tính tay của mạch (NT23).
- **Mục đích:** chạy TÌM-HNSW trên ba tầng và đếm phép đo.
- **Việc của sinh viên:** điền đường đi và số phép đo của mỗi tầng.
- **Loại NT30:** trạng thái (bảng vết và S10).
- **Nguồn:** Ví dụ 07.9, hình `note-do-thi-nhieu-tang.svg`.
- **Mặt trang:** `data-handrun=true`.
  - "$q=6{,}4$, $ef=3$."
  - bảng `Bước | Tầng | Đã đo | Kết quả` (mỗi hàng một fragment):
    - *xuống tầng* | 2 | $s,a_4,a_8$ | $ep=\{a_8\}$
    - *xuống tầng* | 1 | $a_8,a_6,a_{10},a_4$ | $ep=\{a_6\}$
    - *tìm ở tầng 0* | 0 | $V_0=\{a_6,a_5,a_7,a_8,a_4\}$ | $W=\{a_6,a_7,a_5\}$
  - "*Trả kết quả:* $a_6,a_7,a_5$; 3 bước thay 6; 12 phép đo thay 9 (một tầng)."
- **Hình:** `ba-tang-slide.svg` (S10), `figure.handrun-stack`: lớp 0 là ba dải tầng như S9; lớp 1–3 (`ba-tang-run-1..3.svg`, trong suốt, cộng dồn) tô đường đi của tầng 2, tầng 1, tầng 0 và vòng nét đứt quanh điểm vào của tầng dưới; điểm vào của mỗi tầng mang dấu "đo lại"; lớp 3 viền đậm $a_6,a_7,a_5$, nhãn "kết quả"; nhãn "K = ef = 3" ở góc hình; nhãn số bước trên đường đi: "2 bước" ở tầng 2, "1 bước" ở tầng 1; nhãn "gần $q$ nhất" tại $a_8$ của tầng 2 (điểm vào tầng 1), "chỉ thêm $a_6$" giữa $a_4$ và $a_8$ ở tầng 1.
- **Fragment:** ba hàng bảng cùng ba lớp hình (cùng `data-fragment-index`); dòng "*Trả kết quả:*" là fragment cuối.
- **Ghi chú diễn giả:** $K=3$. 9 là số phép đo của TÌM-TRÊN-TẦNG trên tầng 0 từ $s$ với $ef=3$. Tầng 2: từ $s$ ($6{,}4$) tới $a_4$ ($2{,}4$), rồi $a_8$ ($1{,}6$); láng giềng duy nhất của $a_8$ là $a_4$; đo $s,a_4,a_8$. Tầng 1: từ $a_8$, $a_6$ ($0{,}4$) gần hơn $a_{10}$ ($3{,}6$); từ $a_6$, $a_4$ xa hơn; đo $a_8,a_6,a_{10},a_4$. Tầng 0: lượt 1 mở $a_6$, đo $a_5$, $a_7$; lượt 2 mở $a_7$, đo $a_8$ ($1{,}6$), không giữ; lượt 3 mở $a_5$, đo $a_4$, không giữ. Hai tầng trên đi 3 bước thay cho 6, nhưng mỗi lời gọi đo lại điểm vào của nó, nên 12 phép đo nhiều hơn 9 của TÌM-TRÊN-TẦNG từ $s$ trên tầng 0. Lợi ích của các tầng hiện ra khi kho lớn: tầng 1 chỉ thêm $a_6$ giữa hai điểm kề $a_4$, $a_8$ của tầng 2, nên đi đúng 1 bước. Nguồn: ghi chú Bài 07, Ví dụ 07.9.
- **Quyết định:** thêm; vòng 2: nhãn $V_0$; nguồn của số 9 (báo cáo rà mạch 3, vòng 2); vòng 3: $K=3$ thành nhãn trên S10 (mặt trang ở trần 30); nhãn số bước mỗi tầng và "chỉ thêm $a_6$" trên S10 (báo cáo rà mạch 3, toàn bài, vòng 3). **Số đếm:** 30 (trần 30). **note-topic-id:** `lec-07-topic-03`. **Mục tiêu:** 3.

#### `lec07-s03-05` — Tính đúng: TÌM-HNSW

- **Mạch / bước:** 3, bước 8 (đánh giá: tính đúng, giới hạn của bảo đảm).
- **Mục đích:** nêu bảo đảm trên tầng 0 và điều nó không nói.
- **Việc của sinh viên:** đối chiếu với $V_0$ của trang chạy tay.
- **Loại NT30:** bảng (bảo đảm và không bảo đảm).
- **Nguồn:** Hệ quả 07.14 và chứng minh; Nhận xét 07.17; đoạn về đường thẳng $N=2^n$.
- **Mặt trang:**
  - "**Hệ quả.** $ef\ge K$; $V_0$: tập đo ở tầng 0. TÌM-HNSW trả $\min(K,\lvert V_0\rvert)$ đỉnh đầu của $V_0$."
  - "Vì $Y_h\subseteq Y_{h-1}$, điểm vào mỗi tầng thuộc tầng đó; tầng 0 trả tốt nhất đã đo."
  - bảng `Bảo đảm | Không bảo đảm`:
    - thứ tự trên $V_0$ | $V_0$ chứa $\mathcal N_K(q)$
    - $\operatorname{recall@}K(q)=\lvert V_0\cap\mathcal N_K(q)\rvert/K$ | số phép đo nhỏ
  - "Ba tầng: $V_0\supseteq\{a_6,a_7,a_5\}$, $\operatorname{recall@}3=1$."
- **Ghi chú diễn giả:** chứng minh hệ quả: quy nạp theo $h$ từ $L$ xuống 1, nếu $ep\subseteq Y_h$ thì lời gọi ở tầng $h$ trả một đỉnh của $Y_h\subseteq Y_{h-1}$; bước đầu đúng vì $v_0\in Y_L$. Vậy lời gọi ở tầng 0 hợp lệ, và Mệnh đề 07.9 cho kết luận; độ thu hồi là Mệnh đề 07.4 với $V=V_0$. Trên đường thẳng $N=2^n$ với tầng $h$ gồm các bội của $2^h$, các tầng trên đo tối đa $4\log_2N$ điểm: điểm vào $p$ của tầng $h$ là điểm gần $q$ nhất của tầng $h+1$; giữa hai điểm kề nhau của tầng $h+1$, tầng $h$ có thêm một điểm, nên mỗi tầng trên đi tối đa một bước và đo không quá bốn điểm, trong khi đường trên tầng 0 từ điểm 0 có thể dài $N-1$ bước. Phép chèn là quy tắc dựa trên kinh nghiệm (heuristic); độ thu hồi của chỉ mục được đo trên tập truy vấn. Nguồn: ghi chú Bài 07, Hệ quả 07.14, Nhận xét 07.17, §3.2.
- **Quyết định:** thêm; trang tính đúng không có hình (trần 50); vòng 2: bảng hai hàng rõ cặp; bỏ "$\Theta(N)$" (sang `s03-10`); thay "Mệnh đề 07.9" bằng nội dung; kiểm độ thu hồi trên ví dụ (báo cáo rà mạch 3, vòng 2). **Số đếm:** 49 (trần 50). **note-topic-id:** `lec-07-topic-03`. **Mục tiêu:** 3.

#### `lec07-s03-06` — Thuật toán: CHÈN-HNSW

- **Mạch / bước:** 3, bước 5 (ý tưởng) và bước 6 (listing tách thủ tục con).
- **Mục đích:** mã giả của phép chèn: rút tầng, đi xuống, nối cạnh, đổi điểm vào.
- **Việc của sinh viên:** chỉ ra chỗ phép chèn gọi lại TÌM-TRÊN-TẦNG.
- **Loại NT30:** listing hai cột.
- **Nguồn:** Thuật toán 07.16, đoạn trước nó.
- **Mặt trang:**
  - "Trên tầng thưa, láng giềng gần nhất đã xa: cạnh dài tự sinh."
  - "CẮT-BẬC: ít phép đo mỗi bước, bộ nhớ bị chặn."
  - "**Đầu vào:** $x$, $m_L$, $M$, $ef_c\ge M$."
  - "**Chi phí:** truy vấn chùm $ef_c$, cộng $\le M$ CẮT-BẬC mỗi tầng."
Cột trái (`<pre>` thứ nhất):

```
CHÈN-HNSW(x)
  ℓ ← RÚT-TẦNG(m_L)   ▷ rút tầng
  nếu đồ thị rỗng:
    G₀…G_ℓ ← {x}; v₀ ← x; L ← ℓ
    dừng
  ep ← {v₀}           ▷ đi xuống
  với h = L, …, ℓ+1:
    W ← TÌM-TRÊN-TẦNG(x,ep,1,Gₕ)
    ep ← {đỉnh đầu của W}
  với h = min(L,ℓ),…,0: ▷ nối cạnh
    W ← TÌM-TRÊN-TẦNG(x, ep,
            ef_c, Gₕ)
    Gₕ[x] ← CHỌN-LÁNG-GIỀNG(W, M)
    với u ∈ Gₕ[x]:
```

Cột phải (`<pre>` thứ hai; sáu dòng đầu là phần cuối của CHÈN-HNSW, thụt lề như cột trái):

```
      thêm x vào Gₕ[u]
      CẮT-BẬC(Gₕ, u, M′ₕ)
    ep ← W
  nếu ℓ > L:        ▷ đổi điểm vào
    G_{L+1}…G_ℓ ← {x}
    v₀ ← x; L ← ℓ
RÚT-TẦNG(m_L) ▷ U đều trên (0,1]
  trả ⌊−ln U · m_L⌋
CHỌN-LÁNG-GIỀNG(W, M)
  trả M đỉnh đầu của W
CẮT-BẬC(Gₕ, u, M′)
  nếu |Gₕ[u]| > M′:
    giữ M′ đỉnh gần u nhất
▷ M′₀ = M_max0; M′ₕ = M_max
```

- **Ghi chú diễn giả:** "$\{$đỉnh đầu của $W\}$" là đỉnh đầu của $W$ theo $\prec$, như ở TÌM-HNSW; $ef_c\ge M$; $x$ là điểm mới; $M$ là số cạnh mới của $x$, $ef_c\ge M$ là bề rộng chùm khi dựng; bậc tối đa $M'_0=M_{\max0}$ ở tầng 0, $M'_h=M_{\max}$ khi $h\ge1$; "$G_0\ldots G_\ell\leftarrow\{x\}$" là tạo các tầng chỉ chứa $x$. $M\le M_{\max}\le M_{\max0}$. Danh sách kề có hướng; bước *nối cạnh* thêm cạnh theo cả hai chiều; mỗi lần RÚT-TẦNG rút một $U$ mới, độc lập. Dừng: hai vòng có tổng $L+1$ lượt, mỗi lời gọi TÌM-TRÊN-TẦNG dừng theo Mệnh đề 07.9. Trường hợp biên: điểm đầu tiên tạo đồ thị ở bước *rút tầng*; với $\ell\ge L$, vòng *đi xuống* không có lượt nào. Chi phí: một truy vấn với bề rộng $ef_c$ trên các tầng $\min(L,\ell),\ldots,0$, cộng tối đa $M$ lần CẮT-BẬC mỗi tầng, mỗi lần sắp tối đa $M_{\max0}+1$ đỉnh. Nguồn: ghi chú Bài 07, Thuật toán 07.16.
- **Quyết định:** thêm; listing hai cột (`div.ex-grid2`, hai khối `<pre>`): cột trái 14 dòng, cột phải 14 dòng (sáu dòng cuối của CHÈN-HNSW, ba thủ tục con, một dòng chú thích $M'$), mỗi dòng ≤ 34 ký tự; vòng 2: bậc tối đa và nghĩa của $M$, $ef_c$ vào cột phải; dòng chi phí phép chèn chuyển từ `s03-10` về đây (vòng rút gọn: ý tưởng, mã giả, độ phức tạp); ghi chú diễn giả nói "đầu …" cùng nghĩa với `s03-03` (báo cáo rà mạch 3, vòng 2); vòng 3: dòng ≤ 34 ký tự, lời gọi dài xuống dòng, `ep ← {đỉnh đầu của W}` như `s03-03`; câu cạnh dài một dấu hai chấm (báo cáo rà mạch 3, vòng 3). **Số đếm:** 40 (trần 40). **note-topic-id:** `lec-07-topic-03`. **Mục tiêu:** 3.

#### `lec07-s03-07` — Ví dụ: chèn $x=2{,}6$ ▶

- **Mạch / bước:** 3, chạy tay ngay sau listing của phép chèn.
- **Mục đích:** chạy CHÈN-HNSW trên đồ thị ba tầng.
- **Việc của sinh viên:** điền $ep$, $W$ và cạnh mới của mỗi tầng.
- **Loại NT30:** trạng thái (bảng và S11).
- **Nguồn:** Ví dụ 07.11, hình `note-chen-vi-du.svg`.
- **Mặt trang:** `data-handrun=true`.
  - "$\ell(x)=1$; $M=2$, $ef_c=3$, $M_{\max}=3$, $M_{\max0}=4$."
  - bảng `Bước | Tầng | $ep$ | $W$ | Cạnh mới` (mỗi hàng một fragment):
    - *đi xuống* | 2 | $\{s\}$ | $\{a_4\}$ | —
    - *nối cạnh* | 1 | $\{a_4\}$ | $\{a_2,a_4,s\}$ | $x$–$a_2$, $x$–$a_4$
    - *nối cạnh* | 0 | $\{a_2,a_4,s\}$ | $\{a_3,a_2,a_4\}$ | $x$–$a_3$, $x$–$a_2$
  - "**Bất biến:** $x\in Y_h$ khi $h\le\ell$ (*nối cạnh*); bậc $\le M'_h$ (CẮT-BẬC); $v_0\in Y_L$ (*đổi điểm vào*)."
- **Hình:** `chen-slide.svg` (S11), `figure.handrun-stack`: lớp 0 là ba dải tầng với $x$ tại $2{,}6$ (vòng rỗng) chỉ ở tầng 1 và tầng 0, cạnh cột nhãn "$\ell(x)=1$" (tầng 2 không có $x$); lớp 1–3 (`chen-run-1..3.svg`, trong suốt, cộng dồn): lớp 1 tô đường $s\to a_4$ ở tầng 2; lớp 2 thêm $x$ vào tầng 1, hai cạnh mới đậm ghi độ dài "0,6", "1,4"; lớp 3 như vậy ở tầng 0, ghi "0,4", "0,6". Nhãn của trường hợp ví dụ: "bậc 3: không cắt" trên $a_2$ ở tầng 1; "$\ell=1<L$" cạnh điểm vào $s$; "cả $W$" trên mũi tên $ep$ từ tầng 1 xuống tầng 0; "dài hơn" trên cạnh 1,4.
- **Fragment:** ba hàng bảng cùng ba lớp hình; dòng bất biến là fragment thứ tư.
- **Ghi chú diễn giả:** Ví dụ 07.11 cho sẵn $\ell(x)=1$ thay cho một lần rút. Tầng 0 nhận cả $W$ của tầng 1 làm điểm vào, nên chùm tầng 0 bắt đầu từ ba điểm gần $x$ thay cho một. Khoảng cách tới $x$: $a_3$ ($0{,}4$), $a_2$ ($0{,}6$), $a_4$ ($1{,}4$), $a_1$ ($1{,}6$), $a_5$ ($2{,}4$), $s$ ($2{,}6$), $a_6$ ($3{,}4$). Tầng 2: $a_8$ ($5{,}4$) xa hơn $a_4$. Tầng 1: TÌM-TRÊN-TẦNG từ $\{a_4\}$ với $ef_c=3$ mở $a_4$, $a_2$, $s$, đo $a_4,a_2,a_6,s$. Tầng 0: từ $\{a_2,a_4,s\}$ mở $a_2,a_3,a_4$, đo thêm $a_1,a_3,a_5$. Bậc của $a_2$, $a_4$ ở tầng 1 và $a_2$, $a_3$ ở tầng 0 là 3, không vượt $M_{\max}=3$, $M_{\max0}=4$. Đồ thị ba tầng của trang truy vấn, điểm vào $s$. Không cắt vì bậc lớn nhất là 3; điểm vào giữ nguyên vì $\ell=1<L=2$. Hàm `chen_hnsw` với `l=1` cho `cm['G'][1][12] == [2, 4]`, `cm['G'][0][12] == [3, 2]`. Nguồn: ghi chú Bài 07, Ví dụ 07.11.
- **Quyết định:** thêm; cột $ep$ và dòng bất biến (chuyển từ trang cài đặt cũ) theo báo cáo rà mạch 3, vòng 1; vòng 2: bất biến kèm bước giữ; trường hợp của ví dụ thành nhãn S11 (báo cáo rà mạch 3, vòng 2); vòng 3: S11 vẽ $x$ chỉ ở các tầng $h\le\ell$ (báo cáo rà mạch 3, vòng 3). **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-07-topic-03`. **Mục tiêu:** 3.

#### `lec07-s03-08` — Phân phối tầng

- **Mạch / bước:** 3, bước 4 (tính chất của phép rút tầng: Mệnh đề 07.15).
- **Mục đích:** nêu công thức trung tâm của các tầng: mỗi tầng giữ tỷ lệ $\rho$ của tầng dưới.
- **Việc của sinh viên:** thay $m_L=1/\ln16$ vào ba công thức.
- **Loại NT30:** không gian (S32) và công thức có chú giải.
- **Nguồn:** Mệnh đề 07.15 và chứng minh.
- **Mặt trang:**
  - công thức hiển thị: $\ell=\lfloor-\ln U\cdot m_L\rfloor,\qquad U\sim\mathcal U(0,1]$
  - công thức hiển thị: $\Pr[\ell\ge h]=\underbrace{\tB{\rho}^{\,h}}_{(1)},\qquad \mathbb E\lvert Y_h\rvert=\underbrace{N\tB{\rho}^{\,h}}_{(2)},\qquad \mathbb E[\ell]=\underbrace{\textstyle\sum_{h\ge1}\Pr[\ell\ge h]=\frac{\tB\rho}{1-\tB\rho}}_{(3)},\qquad \tB{\rho}=e^{-1/m_L}$
  - `.formula-legend`: "(1) lên tầng $h$; (2) cỡ tầng; (3) bản sao ở tầng trên."
  - công thức hiển thị (lý do của (1)): $\ell\ge h\iff U\le e^{-h/m_L}=\tB\rho^{\,h}$
  - "$m_L=1/\ln16$: $\tB\rho=1/16$, $\mathbb E[\ell]=1/15$."
  - "Rút độc lập với vị trí: mỗi tầng giữ chừng $\tB\rho$ tầng dưới."
- **Hình:** `truc-U-slide.svg` (S32): trục $U$ từ 0 tới 1, vạch tại $1/16$; đoạn $[0,1/16]$ phóng to bên dưới, trong đó có vạch tại $1/256$; nhãn đoạn "$\ell=0$" trên $(1/16,1]$, "$\ell=1$" trên $(1/256,1/16]$, "$\ell\ge2$" trên $(0,1/256]$; nhãn "lại 1/16" trên đoạn phóng to. Khẳng định của hình là dòng cuối: mỗi tầng giữ tỷ lệ $\rho$ của tầng dưới.
- **Ghi chú diễn giả:** $U$ đều trên $(0,1]$ nên $\Pr[U\le t]=t$. Chứng minh (a): vì $h$ nguyên, $\ell\ge h$ khi và chỉ khi $U\le\exp(-h/m_L)$, xác suất $\exp(-h/m_L)=\rho^h$. (b): $\lvert Y_h\rvert$ là tổng $N$ biến chỉ thị, tính tuyến tính của kỳ vọng cho $N\rho^h$. (c): một điểm có tầng $\ell$ có $\ell$ bản sao trên tầng 0, mỗi tầng $h\le\ell$ một bản, nên $\mathbb E[\ell]=\sum_{h\ge1}\Pr[\ell\ge h]=\rho/(1-\rho)$, bằng $1/15$ khi $\rho=1/16$. Hàm `rut_tang` lấy `U = 1 - rng.random()` để $U$ thuộc $(0,1]$, tránh $\ln0$. Nguồn: ghi chú Bài 07, Mệnh đề 07.15.
- **Quyết định:** thêm; vòng 2: hình trục $U$; lý do đủ bước "$=\rho^h$"; $\mathbb E[\ell]$ dạng tổng; chú giải (3) "tầng trên mỗi điểm"; dòng trực quan thành câu khẳng định của hình (báo cáo rà mạch 3, vòng 2); vòng 3: RÚT-TẦNG thành công thức hiển thị; (3) dạng tổng $\sum\Pr[\ell\ge h]$, chú giải "bản sao ở tầng trên"; giá trị $1/15$; dòng cuối nói tầng rút độc lập với vị trí điểm, nên không chia đều như hình (báo cáo rà mạch 3, vòng 3). **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-07-topic-03`. **Mục tiêu:** 3.

#### `lec07-s03-09` — Ví dụ: các tầng của kho mười tỷ véc-tơ

- **Mạch / bước:** 3, bước 2 (ví dụ của phân phối tầng); câu hỏi của mạch 3 (NT33).
- **Mục đích:** tính số điểm kỳ vọng mỗi tầng và số tầng của kho lớn.
- **Việc của sinh viên:** chọn kỳ vọng của $\lvert Y_2\rvert$.
- **Loại NT30:** bảng.
- **Nguồn:** Ví dụ 07.10.
- **Mặt trang:**
  - "$N=10^{10}$, $\tB\rho=1/16$."
  - "**Câu hỏi:** $\mathbb E\lvert Y_2\rvert$ bằng bao nhiêu?"
  - "(A) $6{,}25\cdot10^8$ · (B) $3{,}91\cdot10^7$ · (C) $2{,}44\cdot10^6$ · (D) $1{,}53\cdot10^5$"
  - "**Lời giải:** (B), $N\tB\rho^2$."
  - bảng `$h$ | 1 | 2 | 3 | 8 | 9`: $N\tB\rho^h$ | $6{,}25\cdot10^8$ | $3{,}91\cdot10^7$ | $2{,}44\cdot10^6$ | $2{,}33$ | $0{,}146$
  - "$h>8{,}3$: kỳ vọng dưới một điểm."
  - công thức hiển thị: $\Pr[L\ge9]=\Pr[\lvert Y_9\rvert\ge1]\le\mathbb E\lvert Y_9\rvert=0{,}146\ \ \big(\mathbf 1[\lvert Y_9\rvert\ge1]\le\lvert Y_9\rvert\big),\qquad \Pr[L\le8]\ge0{,}854$
  - "TÌM-HNSW: $L+1\le9$ lời gọi."
- **Ghi chú diễn giả:** (A) là $N\rho$, tầng 1; (C) là tầng 3; (D) là $N/16^2$ tính nhầm thành $N/256^2$. Tầng $h$ có kỳ vọng dưới một điểm khi $h>\log_{16}10^{10}\approx8{,}30$. $\Pr[L\ge9]=\Pr[Y_9\ne\varnothing]\le\mathbb E\lvert Y_9\rvert\approx0{,}146$ (bất đẳng thức Markov cho biến đếm). Mỗi điểm có trung bình $1/15$ tầng ngoài tầng 0. Với xác suất ít nhất $0{,}854$, kho có không quá 9 tầng, nên TÌM-HNSW gọi TÌM-TRÊN-TẦNG không quá 9 lần. Nguồn: ghi chú Bài 07, Ví dụ 07.10.
- **Quyết định:** thêm; vòng 2: số tầng nói bằng kỳ vọng dưới một điểm; bước $\Pr[Y_9\ne\varnothing]$ (báo cáo rà mạch 3, vòng 2); vòng 2: dấu "≤" có lý do trên công thức ($Y_9\ne\varnothing$ nghĩa là $\lvert Y_9\rvert\ge1$) (báo cáo rà toàn bài, vòng 2); vòng 3: lý do của "$\le$" ($\mathbf 1[\lvert Y_9\rvert\ge1]\le\lvert Y_9\rvert$) và $\Pr[L\le8]\ge0{,}854$ trong công thức hiển thị; dòng số lời gọi của TÌM-HNSW (khối "Dừng" của Thuật toán 07.13) (báo cáo rà mạch 3, vòng 3). **Số đếm:** 30 (trần 40). **note-topic-id:** `lec-07-topic-03`. **Mục tiêu:** 3.

#### `lec07-s03-10` — Chi phí: TÌM-HNSW

- **Mạch / bước:** 3, chi phí theo trường hợp của truy vấn (bước 8); chi phí phép chèn ở `s03-06`.
- **Mục đích:** thấy các tầng rút số bước, còn số phép đo phụ thuộc dữ liệu; nêu chi phí phép chèn.
- **Việc của sinh viên:** giải thích vì sao mỗi tầng trên của đường thẳng đi tối đa 1 bước; so $4\log_2N$ với $N$.
- **Loại NT30:** bảng (các trường hợp).
- **Nguồn:** Ví dụ 07.9 và đoạn sau nó (Mục 3.2); Nhận xét 07.17; khối "Chi phí" của Thuật toán 07.13, 07.16.
- **Mặt trang:**
  - công thức hiển thị: $N=2^n,\qquad Y_h=\{i:\ 2^h\mid i\},\qquad \lvert\tA{V_h}\rvert\le4\ \ (h\ge1)$
  - "Điểm vào gần $q$ nhất ở $Y_{h+1}$; giữa hai điểm kề, $Y_h$ thêm một điểm: tối đa 1 bước."
  - bảng `Trường hợp | Phép đo`:
    - đường thẳng | tầng trên $\le4\log_2N$; chỉ tầng 0: tới $N$
    - xấu nhất; trung bình | mọi đỉnh tới được; phải đo
- **Ghi chú diễn giả:** trên mười hai điểm, các tầng rút số bước mà không rút số phép đo; lợi ích hiện ra khi kho lớn. Trên đường thẳng $N=2^n$ điểm $0,\ldots,N-1$, tầng $h$ gồm các điểm chia hết cho $2^h$; điểm vào $p$ của tầng $h$ là điểm gần $q$ nhất của tầng $h+1$, và giữa hai điểm kề nhau của tầng $h+1$, tầng $h$ chỉ có thêm một điểm, nên điểm gần $q$ nhất của tầng $h$ là $p$ hoặc $p\pm2^h$: mỗi tầng trên đi nhiều nhất một bước, đo không quá bốn điểm. Đường đi trên một tầng từ điểm $0$ có thể dài $N-1$ bước, tức $\Theta(N)$ phép đo (Nhận xét 07.17). Mỗi lần CẮT-BẬC sắp tối đa $M_{\max0}+1$ đỉnh. Khi cài phép chèn: bất biến: $x$ được thêm vào mọi tầng $h\le\ell$, nên $Y_h\subseteq Y_{h-1}$ vẫn đúng; CẮT-BẬC giữ bậc trong giới hạn mà Mệnh đề 07.18 giả thiết; bước *đổi điểm vào* giữ $v_0\in Y_L$. Mỗi tầng lưu bằng danh sách kề có hướng, nên bước *nối cạnh* thêm $u$ vào $G_h[x]$ và $x$ vào $G_h[u]$. CẮT-BẬC có thể xóa $u\to x$ trong khi $x$ vẫn giữ $x\to u$, nên $x$ có thể còn ít đỉnh trỏ tới. Hàm `chen_hnsw` có tham số `l` để đặt sẵn tầng, dùng khi chạy lại ví dụ; khi `l` là `None`, hàm gọi `rut_tang`. Bài báo HNSW đề xuất $M_{\max0}=2M$, $m_L=1/\ln M$ và $M$ trong khoảng 6–48 (hnswlib, `hnswalg.h`; Malkov và Yashunin 2020, §4.1, §4.2.3). Nguồn: ghi chú Bài 07, Thuật toán 07.16, Nhận xét 07.19.
- **Quyết định:** thêm; thay trang "Cài đặt: điểm cần lưu ý" của bản trước (báo cáo rà mạch 3, vòng 1): điểm cài đặt chuyển vào ghi chú diễn giả, bất biến chuyển sang trang chạy tay phép chèn; vòng 2: chỉ TÌM-HNSW; lý do của cận neo vào tầng 1 của ví dụ ba tầng; thêm trường hợp xấu nhất; một đơn vị (phép đo) (báo cáo rà mạch 3, vòng 2); vòng 2: lý do của $4\log_2N$ (mỗi tầng tối đa 1 bước, 4 phép đo), cùng một đơn vị "phép đo" ở mọi ô (báo cáo rà toàn bài, vòng 2); vòng 3: sửa câu sai "mỗi tầng tối đa 1 bước" (tầng 2 của ví dụ đi 2 bước): cận chỉ cho đường thẳng $N=2^n$ với $Y_h$ là bội của $2^h$, có tiền đề điểm vào gần $q$ nhất của tầng trên; "chỉ tầng 0" thay "một tầng"; $\lvert V_h\rvert\le4$ ($V_h$: tập đo ở tầng $h$, như $V_0$ của `s03-05`) trong công thức hiển thị; S10 mang nhãn "1 bước" ở tầng 1 (báo cáo rà mạch 3, toàn bài, vòng 3). **Số đếm:** 40 (trần 40). **note-topic-id:** `lec-07-topic-03`. **Mục tiêu:** 3.

#### `lec07-s03-11` — Chi phí: bộ nhớ của đồ thị phân tầng

- **Mạch / bước:** 3, bước 8 (chi phí bộ nhớ) và bước 9 (giới hạn dẫn sang bài toán 2).
- **Mục đích:** nêu cận bộ nhớ và thấy véc-tơ gốc chiếm gần hết.
- **Việc của sinh viên:** thay số của kho mười tỷ véc-tơ.
- **Loại NT30:** công thức có chú giải.
- **Nguồn:** Mệnh đề 07.18, Ví dụ 07.12.
- **Mặt trang:**
  - "**Mô hình:** số thực 4 byte; $M_{\max0}=32$, $M_{\max}=16$, $\tB\rho=1/16$; $s_{id}=8$ vì $N>2^{32}$."
  - công thức hiển thị: $\mathbb E[S]\le N\big(\underbrace{4D}_{(1)}+\underbrace{s_{id}B}_{(2)}\big)=10^{10}(12\,288+264{,}5)\approx125{,}5\ \mathrm{TB},\qquad B=M_{\max0}+M_{\max}\underbrace{\dfrac{\tB\rho}{1-\tB\rho}}_{\mathbb E[\ell]}$
  - `.formula-legend`: "$S$: byte; (1) véc-tơ gốc; (2) láng giềng; $B$: số mã láng giềng tối đa."
  - "Véc-tơ gốc $122{,}88$ TB ($\ge97{,}9\%$), gấp $20{,}48$ lần 6 TB: phải nén."
- **Ghi chú diễn giả:** chứng minh: điểm $y$ có không quá $M_{\max0}+M_{\max}\ell(y)$ mã định danh; lấy kỳ vọng và dùng Mệnh đề 07.15 (c). $s_{id}=8$ vì $N=10^{10}>2^{32}\approx4{,}29\cdot10^9$. $B=32+16/15$; $8B\approx264{,}5$ byte. $125{,}5$ TB là cận trên của kỳ vọng, không phải giá trị đo. Phần cạnh tối đa $2{,}645$ TB, nên véc-tơ gốc chiếm ít nhất $122{,}88/125{,}5\approx97{,}9\%$. Riêng véc-tơ gốc đã là $122{,}88$ TB, gấp $20{,}48$ lần 6 TB: thu nhỏ cạnh không đủ, phải thay véc-tơ bằng mã ngắn. Với $\rho=1/M$ và $s_{id}=4$, liên kết mỗi điểm tối đa $52{,}8$ byte ở $M=6$ và $388{,}1$ byte ở $M=48$ (Nhận xét 07.19). Tham số của kho: $M_{\max0}=32$, $M_{\max}=16$, $\rho=1/16$, nên $B\approx33{,}07$. Nguồn: ghi chú Bài 07, Mệnh đề 07.18, Ví dụ 07.12.
- **Quyết định:** thêm; vòng 2: "số thực 4 byte"; dòng giới hạn mở mạch 4 thay dòng trực quan (báo cáo rà mạch 3, vòng 2). **Số đếm:** 39 (trần 40). **note-topic-id:** `lec-07-topic-03`. **Mục tiêu:** 3.

#### `lec07-s03-12` — Bài tập: đồ thị phân tầng trong 64 GB

- **Mạch / bước:** 3, bước 10 (bài tập cuối mạch).
- **Mục đích:** luyện Mệnh đề 07.18 và đọc đúng nghĩa của cận.
- **Việc của sinh viên:** tính hai cận và kết luận.
- **Loại NT30:** bảng (lời giải).
- **Nguồn:** Bài tập 07.5 và lời giải.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 07.5):** $N=10^8$, $D=128$, $M_{\max}=16$, $M_{\max0}=32$ rồi 24, $\tB\rho=1/16$, $s_{id}=4$: vừa 64 GB?"
  - "**Lời giải:** riêng véc-tơ $51{,}2$ GB; vượt cận chưa có nghĩa là không vừa, phải đo bậc thật."
  - bảng `$M_{\max0}$ | $B$ | Byte/điểm | GB | Bảo đảm`: 32 | $33{,}07$ | $644{,}3$ | $64{,}43$ | không; 24 | $25{,}07$ | $612{,}3$ | $61{,}23$ | có
- **Ghi chú diễn giả:** câu hỏi đầy đủ: tính cận bộ nhớ theo Mệnh đề 07.18 và cho biết mệnh đề có bảo đảm kỳ vọng bộ nhớ không vượt 64 GB không. $s_{id}=4$ đủ vì $10^8<2^{32}$. Câu (a): $512+4\cdot33{,}07\approx644{,}3$ byte; cận $64{,}43$ GB vượt 64 GB, nên Mệnh đề 07.18 không bảo đảm, nhưng chỉ mục vẫn có thể vừa: riêng véc-tơ chiếm $51{,}2$ GB, nên chỉ mục vừa khi các danh sách kề dùng trung bình không quá $(64-51{,}2)\cdot10^9/(4\cdot10^8)=32$ mã định danh mỗi điểm; cần đo bậc thật. Câu (b): $512+100{,}3=612{,}3$ byte. Kiểm tra: hiệu $10^8\cdot4\cdot8=3{,}2\cdot10^9$ byte, đúng $64{,}43-61{,}23$. Lỗi thường gặp: đọc cận vượt 64 GB thành "chắc chắn không vừa". Bài tập 07.6 ($m_L=1/\ln4$) làm ở nhà; câu tự kiểm tra 3 của §3 (TÌM-HNSW với $q=2{,}4$ trên đồ thị ba tầng) luyện chính thuật toán. Nguồn: ghi chú Bài 07, Bài tập 07.5.
- **Quyết định:** thêm; vòng 2: lời giải nêu $51{,}2$ GB và "phải đo bậc thật" (báo cáo rà mạch 3, vòng 2); vòng 3: $M_{\max0}=32$ rồi 24 trong đề (báo cáo rà mạch 3, vòng 3). **Số đếm:** 40 (trần 40). **note-topic-id:** `lec-07-topic-03`. **Mục tiêu:** 3.

### Mạch 4 — Bài toán ít byte: lượng tử hóa tích và bảng tra khoảng cách

#### `lec07-s04-00` — Bài toán ít byte: lượng tử hóa tích và bảng tra khoảng cách

- **Vị trí:** điểm vào mạch 4, `section.strand-title`, `id="mach-4"`.
- **Mặt trang:**
  - số "4."; tên mạch
  - keys: "điểm tái dựng · cận sai lệch khoảng cách · lượng tử hóa tích · bảng tra khoảng cách · quét mã"
- **Ghi chú diễn giả:** mạch 3 kết thúc ở $122{,}88$ TB véc-tơ gốc, gấp $20{,}48$ lần 6 TB; bài toán 2 cho tối đa 600 byte mỗi véc-tơ thay 12 288. Ý cốt lõi: lưu mã của một điểm tái dựng gần véc-tơ và tính khoảng cách bằng bảng tra; sai lệch khoảng cách bị chặn bởi sai số nén. Đầu ra: kho mã lượng tử hóa tích $5{,}12$ TB vừa 6 TB, nhưng chấm mọi mã tốn $5{,}12$ s, nên mạch 5 chỉ chấm vài danh sách. Nguồn: ghi chú Bài 07, §4.
- **Quyết định:** vòng 3: bỏ dòng dẫn, ý cốt lõi vào ghi chú diễn giả; từ khóa là kiến thức sinh viên nắm được sau mạch, theo thuật ngữ ghi chú, không số hay đối tượng của ví dụ (NT-DSFA-17). **Số đếm:** không tính (trang tiêu đề mạch). **note-topic-id:** `lec-07-topic-04`. **Mục tiêu:** 4.

#### `lec07-s04-01` — Tính chất: sai lệch khi thay điểm bằng điểm tái dựng

- **Mạch / bước:** 4, bước 4 (tính chất của bài toán 2: Mệnh đề 07.20).
- **Mục đích:** nêu công thức trung tâm của bài toán 2: sai lệch khoảng cách không vượt sai số tái dựng.
- **Việc của sinh viên:** đọc trên hình vì sao khe lớn hơn $2\varepsilon$ giữ thứ tự.
- **Loại NT30:** công thức có chú giải và hình (S12).
- **Nguồn:** đoạn mở §4, Mệnh đề 07.20 và chứng minh, hình `note-sai-so-tai-dung.svg`.
- **Mặt trang:**
  - "**Mô hình:** $\le600$ byte mỗi véc-tơ, lưu mã của $\hat y$."
  - "**Mệnh đề.**"
  - công thức hiển thị: $\text{(a)}\quad\big\lvert\underbrace{d(q,y)}_{(1)}-\underbrace{d(q,\hat y)}_{(2)}\big\rvert\le\underbrace{d(y,\hat y)}_{(3)}$
  - `.formula-legend`: "(1) đúng; (2) ước lượng; (3) sai số."
  - "(b) Sai số $\le\varepsilon$, khe $>2\varepsilon$: chọn đúng $\mathcal N_K(q)$."
- **Hình:** `sai-so-slide.svg` (S12): bên trái tam giác $q$, $y$, $\hat y$ nhãn "bất đẳng thức tam giác", cạnh $q$–$y$ nhãn "đúng", cạnh $q$–$\hat y$ nhãn "ước lượng", cạnh $y$–$\hat y$ nhãn "sai số"; bên phải hai khung trục khoảng cách với $d_{(K)}$, $d_{(K+1)}$, mỗi điểm một đoạn dài $\pm\varepsilon$: khung trên nhãn "khe > 2ε", hai nhóm rời nhau, nhãn "chọn đúng N_K", nhóm trái nhãn "$\mathcal N_K(q)$"; ngoặc nhãn "khe" giữa hai vạch; dưới vạch $d_{(K)}$ nhãn "thứ K", dưới vạch $d_{(K+1)}$ nhãn "thứ K+1"; trên một đoạn nhãn "lệch ≤ ε"; khung dưới nhãn "khe < 2ε", hai đoạn chồng nhau, nhãn "có thể đổi". Khẳng định của hình là dòng (b).
- **Ghi chú diễn giả:** điểm tái dựng (reconstruction) $\hat y$ thuộc một tập điểm cố định; chỉ mục chỉ lưu mã chỉ ra $\hat y$ và đo khoảng cách tới $\hat y$. Chứng minh (a): bất đẳng thức tam giác cho $d(q,y)\le d(q,\hat y)+d(\hat y,y)$ và $d(q,\hat y)\le d(q,y)+d(y,\hat y)$. (b): với $y\in\mathcal N_K(q)$, $d(q,\hat y)\le d_{(K)}+\varepsilon$; với $y$ ngoài, $d(q,\hat y)\ge d_{(K+1)}-\varepsilon>d_{(K)}+\varepsilon$. Khe phải lớn hơn $2\varepsilon$ vì một điểm trong bị đẩy lên $\varepsilon$ và một điểm ngoài bị kéo xuống $\varepsilon$. $d_{(K)}$ là khoảng cách thứ $K$ khi xếp tăng. Dòng thay số của mệnh đề nằm ở câu hỏi của mạch, khi đã có $q$ và $x$ của véc-tơ bốn chiều. (b) nói: thứ tự theo $\hat y$ giữ đúng $\mathcal N_K(q)$ khi mọi sai số không quá $\varepsilon$ và khe hơn $2\varepsilon$. Nguồn: ghi chú Bài 07, Mệnh đề 07.20.
- **Quyết định:** thêm; thêm dòng mô hình, bỏ dòng thay số "0,2922 ≤ 0,4243" vì dùng số của trang câu hỏi chưa có (báo cáo rà mạch 4, vòng 1; đảo mục 11 của phản hồi cổng); hình hai khung; vòng 2: ngân sách byte vào dòng Mô hình; "chọn đúng $\mathcal N_K(q)$"; nghĩa của $d_{(K)}$ và khe trên nhãn S12 (báo cáo rà mạch 4, vòng 2). **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-07-topic-04`. **Mục tiêu:** 4.

#### `lec07-s04-02` — Ví dụ: ba tâm trong mặt phẳng

- **Mạch / bước:** 4, bước 5 (ý tưởng lớp 1: lượng tử hóa véc-tơ, với ví dụ của ý tưởng).
- **Mục đích:** mã hóa một điểm bằng tâm gần nhất.
- **Việc của sinh viên:** tính ba bình phương khoảng cách, chọn mã.
- **Loại NT30:** không gian (S13).
- **Nguồn:** Ví dụ 07.13, Định nghĩa 07.21, phản ví dụ sau nó; hình `luong-tu-hoa-vec-to.svg`.
- **Mặt trang:**
  - "**Định nghĩa.** Lượng tử hóa véc-tơ (vector quantization, VQ): mã của $y$ là chỉ số tâm gần nhất trong bộ mã (codebook)."
  - "$x$: mã 1, 2 bit; $\hat x=c_1$, $\lVert x-\hat x\rVert^2=0{,}25$."
- **Hình:** `ba-tam-slide.svg` (S13): mặt phẳng chia ba ô quanh "$c_0$ (0; 0)", "$c_1$ (2; 0)", "$c_2$ (0; 2)"; điểm "$x$" tại $(1{,}7;0{,}4)$ trong ô của $c_1$; ba đoạn từ $x$ tới ba tâm ghi bình phương khoảng cách "3,05", "0,25", "5,45"; đoạn $x$–$c_1$ đậm, nhãn "mã 1"; cạnh ba tâm nhãn "tâm học từ dữ liệu".
- **Ghi chú diễn giả:** bộ mã được học từ tập huấn luyện bằng k-means, cực tiểu trung bình $\lVert x-\hat x\rVert^2$ (Nhận xét 07.22). Bình phương khoảng cách: $\lVert x-c_0\rVert^2=2{,}89+0{,}16=3{,}05$; $\lVert x-c_1\rVert^2=0{,}09+0{,}16=0{,}25$; $\lVert x-c_2\rVert^2=2{,}89+2{,}56=5{,}45$. Bộ mã $\{c_0,\ldots,c_{k-1}\}$; điểm tái dựng $\hat y=c_{i(y)}$; hòa chọn chỉ số nhỏ nhất. Mã chiếm $\lceil\log_2k\rceil$ bit, ở đây 2 bit. Phản ví dụ: gán $x$ cho $c_0$ cho mã hợp lệ về độ dài nhưng sai số bình phương $3{,}05$ thay cho $0{,}25$. Bộ mã được học bằng k-means trên tập huấn luyện: *gán* mỗi véc-tơ cho tâm gần nhất, *cập nhật* mỗi tâm bằng trung bình, tới khi phép gán không đổi (Nhận xét 07.22; hai điều kiện Lloyd). Nguồn: ghi chú Bài 07, Ví dụ 07.13, Định nghĩa 07.21, Nhận xét 07.22.
- **Quyết định:** thêm; vòng 2: $\hat x=c_1$ nối VQ với điểm tái dựng; nhãn nguồn của tâm (báo cáo rà mạch 4, vòng 2). **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-07-topic-04`. **Mục tiêu:** 4.

#### `lec07-s04-03` — Định nghĩa: lượng tử hóa tích

- **Mạch / bước:** 4, bước 9 (giới hạn của VQ) và bước 5 (ý tưởng: chia đoạn).
- **Mục đích:** thấy bộ mã VQ 64 bit không lưu được và định nghĩa PQ.
- **Việc của sinh viên:** đọc trên hình mã của véc-tơ tám chiều.
- **Loại NT30:** cấu trúc (S14).
- **Nguồn:** đoạn trước Định nghĩa 07.23, Định nghĩa 07.23, hình `pq-tach-doan.svg`.
- **Mặt trang:**
  - "Sai số nhỏ cần nhiều tâm: 64 bit, $D=128$: $2^{64}\cdot128\cdot4\approx9{,}4\cdot10^{21}$ byte, không lưu được."
  - "**Định nghĩa.** Lượng tử hóa tích (PQ): đoạn $y^{(j)}$ có bộ mã con $\mathcal C_j$, $k^*$ tâm."
  - công thức hiển thị: $y=(y^{(1)}\,|\,\cdots\,|\,y^{(\tC m)})\ \mapsto\ (i_1,\ldots,i_{\tC m}),\qquad \hat y=(c_{1,i_1}\,|\,\cdots\,|\,c_{\tC m,i_{\tC m}})$
- **Hình:** `tach-doan-slide.svg` (S14): véc-tơ tám ô chia bốn đoạn hai ô, nhãn "đoạn 1"…"đoạn 4"; mỗi đoạn mũi tên xuống một ô chỉ số, nhãn "8 bit"; dưới mỗi đoạn một hộp nhỏ "256 tâm con"; dưới cùng nhãn "mã 32 bit" và cặp đối trên cùng mã 32 bit: "VQ: lưu 2³² tâm" bên "PQ: lưu 1024 tâm", cạnh khối PQ nhãn "tái dựng 2³² điểm" và "256⁴ = 2³²". Khẳng định của hình: cùng 32 bit, PQ tái dựng $2^{32}$ điểm mà chỉ lưu $4\cdot256$ tâm con.
- **Ghi chú diễn giả:** mã VQ 64 bit có $2^{64}$ tâm; $2^{64}\cdot128\cdot4\approx9{,}4\cdot10^{21}$ byte cho riêng bộ mã. $D$ chia hết cho $\tC m$; đoạn $y^{(j)}\in\mathbb R^{D/m}$; mỗi đoạn lượng tử hóa bằng bộ mã con riêng của nó; $i_j$ là mã VQ của đoạn $j$. Mã là bộ chỉ số của các đoạn. Trên hình, mỗi đoạn hai chiều chỉ còn một chỉ số 8 bit. Nguồn: ghi chú Bài 07, §4.2, Định nghĩa 07.23.
- **Quyết định:** thêm; vòng 2: dòng giới hạn VQ có kết quả và "không lưu được"; cặp đối "lưu / tái dựng" trên S14 (báo cáo rà mạch 4, vòng 2); vòng 3: nhãn "256⁴ = 2³²" trên S14 (báo cáo rà mạch 4, vòng 3). **Số đếm:** 30 (trần 30). **note-topic-id:** `lec-07-topic-04`. **Mục tiêu:** 4.

#### `lec07-s04-04` — Ví dụ: mã PQ của véc-tơ bốn chiều

- **Mạch / bước:** 4, bước 5 (ví dụ của ý tưởng lớp 2; ví dụ tính tay của mạch, NT23: véc-tơ bốn chiều, tiếp ở `s04-07` và `s04-09`) và tính chất (Mệnh đề 07.24 (a)).
- **Mục đích:** mã hóa từng đoạn độc lập; thấy mã theo đoạn là điểm gần nhất của tập tích.
- **Việc của sinh viên:** tính bốn bình phương khoảng cách, ghép mã.
- **Loại NT30:** bảng và hình (S15).
- **Nguồn:** Ví dụ 07.14, Mệnh đề 07.24 (a) và chứng minh, hình `pq-vi-du.svg`.
- **Mặt trang:**
  - "$D=4$, $\tC m=2$, $k^*=2$; $x=(0{,}2;1{,}8\,|\,2{,}7;0{,}1)$."
  - bảng `Đoạn | $d^2$ tâm 0 | $d^2$ tâm 1 | Mã`: 1 | $0{,}08$ | $6{,}48$ | 0; 2 | $7{,}3$ | $0{,}1$ | 1
  - "Mã $(0,1)$; $\lVert x-\hat x\rVert^2=0{,}18$."
  - "**Mệnh đề.** Từng đoạn nhỏ nhất thì tổng nhỏ nhất: $\hat x$ gần $x$ nhất trong $(k^*)^{\tC m}$ cách ghép."
- **Hình:** `pq-vi-du-slide.svg` (S15): hai mặt phẳng con "đoạn 1", "đoạn 2"; đoạn 1 có tâm $(0;2)$, $(2;0)$ nhãn "tâm 0", "tâm 1" và điểm $(0{,}2;1{,}8)$ nối đậm với tâm 0; đoạn 2 có tâm $(0;0)$, $(3;0)$ và điểm $(2{,}7;0{,}1)$ nối đậm với tâm 1; ô nhỏ "4 cách ghép" liệt kê "(0,0) 0,08+7,3", "(0,1) 0,08+0,1=0,18" viền đậm, "(1,0) 6,48+7,3", "(1,1) 6,48+0,1".
- **Ghi chú diễn giả:** đoạn 1: $0{,}04+0{,}04=0{,}08$ và $3{,}24+3{,}24=6{,}48$; đoạn 2: $7{,}29+0{,}01=7{,}3$ và $0{,}09+0{,}01=0{,}1$. Bộ mã con $\mathcal C_1=\{(0;2),(2;0)\}$, $\mathcal C_2=\{(0;0),(3;0)\}$. $\hat x=(0;2\,|\,3;0)$; sai số bình phương $0{,}08+0{,}1$. Chứng minh Mệnh đề 07.24 (a): với $z$ thuộc tập tích, $\lVert y-z\rVert^2=\sum_j\lVert y^{(j)}-z^{(j)}\rVert^2$, mỗi số hạng chỉ phụ thuộc $z^{(j)}$, nên tổng nhỏ nhất khi từng số hạng nhỏ nhất. Mỗi đoạn chọn tâm con gần nhất của riêng nó. Nguồn: ghi chú Bài 07, Ví dụ 07.14, Mệnh đề 07.24.
- **Quyết định:** thêm; vòng 3: bốn cách ghép của S15 ghi dạng tổng (báo cáo rà mạch 4, vòng 3). **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-07-topic-04`. **Mục tiêu:** 4.

#### `lec07-s04-05` — Cỡ mã PQ cho kho mười tỷ véc-tơ

- **Mạch / bước:** 4, tính chất của phép mã hóa (Mệnh đề 07.24 (b)) và kết quả cho bài toán 2; lệch có chủ ý so với bước 8: đặt ở đây để khép nửa "ít byte" trước nửa "tính khoảng cách".
- **Mục đích:** thấy mã 512 byte đáp ứng ngân sách 600 byte.
- **Việc của sinh viên:** tính cỡ mã, cỡ kho mã, cỡ bộ mã con.
- **Loại NT30:** bảng.
- **Nguồn:** Mệnh đề 07.24 (b), Ví dụ 07.15.
- **Mặt trang:**
  - "**Mệnh đề.** Mã $\tC m\lceil\log_2k^*\rceil$ bit; bộ mã con $\tC m\cdot k^*\cdot D/\tC m=k^*D$ số."
  - "$D=3072$, $\tC m=512$ đoạn, $k^*=256$:"
  - bảng `Đại lượng | Giá trị`: mã | $512$ byte $\le600$; kho mã | $5{,}12$ TB $\le6$ TB, $1/24$ kho gốc; bộ mã con | $3{,}15$ MB; mã hóa một véc-tơ | $k^*D=786\,432$ phép
- **Ghi chú diễn giả:** mỗi đoạn $3072/512=6$ chiều; mã 512 byte, dưới ngân sách 600 byte. Chứng minh (b): mỗi đoạn lưu một chỉ số trong $k^*$ giá trị; có $m$ bộ mã con, mỗi bộ $k^*$ tâm $D/m$ chiều, tổng $k^*D$ số. Mã $512\cdot8$ bit là 512 byte; kho mã $512\cdot10^{10}$ byte là $5{,}12$ TB, nhỏ hơn $122{,}88$ TB đúng 24 lần; bộ mã con $256\cdot3072\cdot4\approx3{,}15$ MB. Mã của bài toán 2 có rồi; câu hỏi còn lại là tính khoảng cách từ mã mà không giải nén. Nguồn: ghi chú Bài 07, Mệnh đề 07.24 (b), Ví dụ 07.15.
- **Quyết định:** thêm; vòng 2: "≤ 6 TB"; lý do của $k^*D$; hàng chi phí MÃ-HÓA-PQ (độ phức tạp của thuật toán phụ) (báo cáo rà mạch 4, vòng 2). **Số đếm:** 35 (trần 40). **note-topic-id:** `lec-07-topic-04`. **Mục tiêu:** 4.

#### `lec07-s04-06` — Khoảng cách bất đối xứng bằng tổng bảng tra

- **Mạch / bước:** 4, bước 5 (ý tưởng: giữ nguyên $q$, tra bảng).
- **Mục đích:** nêu công thức trung tâm của quét mã: khoảng cách ước lượng là tổng $\tC m$ ô.
- **Việc của sinh viên:** cộng hai ô của mã $(0,1)$.
- **Loại NT30:** công thức có chú giải và hình (bảng của $q$).
- **Nguồn:** đoạn mở §4.3, Định nghĩa 07.25, Mệnh đề 07.26 và chứng minh.
- **Mặt trang:**
  - "**Định nghĩa.** Khoảng cách bất đối xứng (asymmetric distance computation, ADC): $\widetilde d(q,y)=\lVert q-\hat y\rVert$."
  - "Bảng tra (lookup table): $T[j,i]=\lVert q^{(j)}-c_{j,i}\rVert^2$."
  - công thức hiển thị: $\widetilde d(q,y)^2=\sum_{j=1}^{\tC m}\underbrace{T[j,i_j]}_{(1)}$
  - `.formula-legend`: "(1) ô đoạn $j$; bình phương tách theo đoạn."
  - "$q=(0{,}1;1{,}9\,|\,2{,}5;0{,}2)$ không nén:"
  - công thức hiển thị (dòng thay số): $\widetilde d(q,x)^2=T[1,0]+T[2,1]=0{,}02+0{,}29=0{,}31$
- **Hình:** `bang-tra-slide.svg` (S16b): lưới $2\times2$ nhãn "bảng của $q$", "lập một lần", hàng "đoạn 1", "đoạn 2", cột "tâm 0", "tâm 1", ô "0,02", "7,22", "6,29", "0,29"; mã $(0,1)$ viền đậm hai ô $T[1,0]$, $T[2,1]$, mũi tên "cộng" tới "0,31". Hình thay dòng "Trực quan" của bản trước.
- **Ghi chú diễn giả:** truy vấn chỉ có khi tìm kiếm và được giữ nguyên; chỉ véc-tơ của kho được thay bằng điểm tái dựng. Chứng minh: $\lVert q-\hat y\rVert^2=\sum_j\lVert q^{(j)}-c_{j,i_j}\rVert^2$ vì bình phương chuẩn Euclid là tổng theo tọa độ. Bảng có $\tC m k^*$ ô, chỉ phụ thuộc $q$ và các bộ mã con, nên lập một lần cho mỗi truy vấn. Khoảng cách đối xứng (symmetric distance computation, SDC) lượng tử hóa cả $q$. Mỗi lần tra thay cho $D/m$ phép nhân cộng. Nguồn: ghi chú Bài 07, Định nghĩa 07.25, Mệnh đề 07.26.
- **Quyết định:** thêm. **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-07-topic-04`. **Mục tiêu:** 4.

#### `lec07-s04-07` — Ví dụ: bảng tra cho truy vấn bốn chiều

- **Mạch / bước:** 4, ví dụ của công thức; câu hỏi của mạch 4 (NT33).
- **Mục đích:** lập bảng tra, so khoảng cách bất đối xứng với khoảng cách đúng, áp cận của Mệnh đề 07.20.
- **Việc của sinh viên:** chọn cận đúng.
- **Loại NT30:** không gian (S16).
- **Nguồn:** Ví dụ 07.16, hình `pq-vi-du-adc.svg`.
- **Mặt trang:**
  - công thức hiển thị: $\widetilde d(q,x)=\sqrt{0{,}31}\approx0{,}5568,\qquad d(q,x)=\sqrt{0{,}07}\approx0{,}2646$
  - "**Câu hỏi:** cận nào chặn sai lệch $0{,}2922$?"
  - "(A) $d(q,x)$ · (B) $\lVert x-\hat x\rVert\approx0{,}4243$ · (C) $\lVert x-\hat x\rVert^2=0{,}18$ · (D) không chặn được"
  - "**Lời giải:** (B): Mệnh đề (a) với $y=x$; (A), (C) quá nhỏ."
- **Hình:** `pq-adc-slide.svg` (S16): hai mặt phẳng con như S15, thêm $q$; đoạn 1: $q$, $x$, "tâm 0" gần nhau; đoạn 2: $q$ gần $x$, đoạn $q$–"tâm 1" đậm, nhãn "sai lệch ở đây"; mỗi mặt phẳng con hai nhãn số: đoạn 1 "d² ước lượng 0,02", "d² đúng 0,02"; đoạn 2 "d² ước lượng 0,29", "d² đúng 0,05".
- **Ghi chú diễn giả:** (A) và (C) nhỏ hơn $0{,}2922$; (C) là lỗi quên căn bậc hai. $T[1,0]=0{,}01+0{,}01$, $T[1,1]=3{,}61+3{,}61$, $T[2,0]=6{,}25+0{,}04$, $T[2,1]=0{,}25+0{,}04$. $\widetilde d^2=0{,}31$; $\lVert q-x\rVert^2=0{,}01+0{,}01+0{,}04+0{,}01=0{,}07$. Sai lệch $0{,}5568-0{,}2646=0{,}2922\le\sqrt{0{,}18}\approx0{,}4243$. (B) đúng theo Mệnh đề 07.20 (a). (A) sai vì khoảng cách bất đối xứng không lượng tử hóa $q$; (C) sai vì $d(q,x)$ không có trong Mệnh đề 07.20, dù ở đây $0{,}2646<0{,}2922$ không chặn được; (D) sai vì sai lệch luôn bị chặn bởi sai số tái dựng. Ở đoạn 1, $q$ cách $x$ và tâm 0 như nhau; toàn bộ sai lệch nằm ở đoạn 2. Nguồn: ghi chú Bài 07, Ví dụ 07.16.
- **Quyết định:** thêm; vòng 2: nguồn của $0{,}2646$; số lệch theo đoạn trên S16; lời giải nói vì sao (A), (C) sai (báo cáo rà mạch 4, vòng 2); vòng 3: nhãn S16 ghi "d²" (báo cáo rà mạch 4, vòng 3). **Số đếm:** 30 (trần 30). **note-topic-id:** `lec-07-topic-04`. **Mục tiêu:** 4.

#### `lec07-s04-08` — Thuật toán: QUÉT-MÃ-PQ

- **Mạch / bước:** 4, bước 5 (ý tưởng so với thuật toán đã biết) và bước 6 (listing tách thủ tục con).
- **Mục đích:** mã giả của quét mã với ba thủ tục con.
- **Việc của sinh viên:** chỉ ra dòng khác QUÉT-ĐẦY-ĐỦ.
- **Loại NT30:** listing hai cột.
- **Nguồn:** đoạn mở §4.4, Thuật toán 07.27.
- **Mặt trang:**
  - "Khác QUÉT-ĐẦY-ĐỦ: $\tC m$ lần tra thay $D$ phép nhân cộng."
  - "**Nhắc lại:** GIỮ-K-NHỎ-NHẤT thay gốc khi cặp mới nhỏ hơn."
  - "**Đầu vào:** $q$, các mã $\mathit{ma}_1,\ldots,\mathit{ma}_N$, $\mathcal C_1,\ldots,\mathcal C_{\tC m}$, $K$."
  - "**Đầu ra:** $K$ chỉ số có $\widetilde d$ nhỏ nhất."

Cột trái (`<pre>` thứ nhất):

```
QUÉT-MÃ-PQ(q, các_mã, C₁…Cₘ, K)
  ▷ lập bảng
  T ← LẬP-BẢNG-TRA(q, C₁…Cₘ)
  H ← heap cực đại rỗng
  với t = 1, …, N:
    δ ← CHẤM-MÃ(T, ma_t) ▷ chấm mã
    GIỮ-K-NHỎ-NHẤT(H,t,δ,K)  ▷ giữ
  ▷ sắp kết quả
  trả chỉ số của H, cặp tăng dần
```

Cột phải (`<pre>` thứ hai):

```
LẬP-BẢNG-TRA(q, C₁…Cₘ)
  với j = 1…m, i = 0…k*−1:
    T[j, i] ← ‖q⁽ʲ⁾ − c_{j,i}‖²
  trả T
CHẤM-MÃ(T, (i₁, …, iₘ))
  trả T[1, i₁] + … + T[m, iₘ]
MÃ-HÓA-PQ(y, C₁…Cₘ)   ▷ khi dựng
  với j = 1…m:
    iⱼ ← tâm con gần y⁽ʲ⁾ nhất
  trả (i₁, …, iₘ)
```

- **Ghi chú diễn giả:** đầu ra là $K$ chỉ số đầu theo cặp $(\widetilde d(q,y_t)^2,t)$. Mã của kho được tính một lần khi dựng chỉ mục bằng MÃ-HÓA-PQ (chỉ số nhỏ nhất khi hòa), tốn $k^*D$ phép nhân cộng mỗi véc-tơ. Vòng *chấm mã*, *giữ* chạy đúng $N$ lượt. Trường hợp biên: $m=1$ là quét mã VQ với bảng $k^*$ ô; $k^*=1$ cho mọi mã bằng nhau và kết quả là $K$ chỉ số nhỏ nhất; hai mã cùng giá trị phân biệt bằng chỉ số. Bộ nhớ khi quét: bảng $mk^*$ số và kho mã $N\,m\lceil\log_2k^*\rceil/8$ byte, không cần véc-tơ gốc. Nguồn: ghi chú Bài 07, Thuật toán 07.27.
- **Quyết định:** thêm; listing hai cột (`div.ex-grid2`, hai khối `<pre>`), 9 + 10 dòng, mỗi dòng ≤ 34 ký tự; vòng 2: dòng Đầu ra; dòng `δ ← CHẤM-MÃ(T, ma_t)` viền đậm (dòng khác QUÉT-ĐẦY-ĐỦ) (báo cáo rà mạch 4, vòng 2); vòng 3: Đầu vào ghi $\mathit{ma}_1,\ldots,\mathit{ma}_N$ (nguồn của $N$ trong vòng lặp) (báo cáo rà mạch 4, vòng 3). **Số đếm:** 37 (trần 40). **note-topic-id:** `lec-07-topic-04`. **Mục tiêu:** 4.

#### `lec07-s04-09` — Ví dụ: quét bốn mã ▶

- **Mạch / bước:** 4, chạy tay ngay sau listing.
- **Mục đích:** chạy QUÉT-MÃ-PQ: lập bảng một lần, chấm từng mã, giữ hai mã tốt nhất.
- **Việc của sinh viên:** cộng hai ô của mỗi mã, đoán thao tác heap.
- **Loại NT30:** trạng thái (bảng vết và S17).
- **Nguồn:** Ví dụ 07.17, hình `note-quet-bang-tra.svg`; bất biến của Mệnh đề 07.3.
- **Mặt trang:** `data-handrun=true`.
  - "*Lập bảng:* bảng của $q$; $K=2$."
  - bảng `$t$ | Mã | Hai lần tra | $\widetilde d^2$ | *Giữ* | $H$ sau lượt` (mỗi hàng hai fragment):
    - 1 | $(0,1)$ | $0{,}02+0{,}29$ | $0{,}31$ | chèn | $\{\underline{y_1}\}$
    - 2 | $(1,0)$ | $7{,}22+6{,}29$ | $13{,}51$ | chèn | $\{y_1,\underline{y_2}\}$
    - 3 | $(0,0)$ | $0{,}02+6{,}29$ | $6{,}31$ | thay gốc $y_2$ | $\{y_1,\underline{y_3}\}$
    - 4 | $(1,1)$ | $7{,}22+0{,}29$ | $7{,}51$ | không: $7{,}51>6{,}31$ | $\{y_1,\underline{y_3}\}$
  - "*Sắp kết quả:* $y_1$, $y_3$; 4 mã, 8 lần tra."
- **Hình:** `quet-ma-slide.svg` (S17), `figure.handrun-stack`: lớp 0 là bốn mã chưa chấm; lớp 1 (`quet-ma-run-1.svg`) hiện bảng tra $2\times2$; lớp 2–9 (`quet-ma-run-2..9.svg`, nền đặc, vẽ lại toàn bộ trạng thái, hai lớp mỗi lượt): lớp chẵn tô hai ô mã $t$ đọc (một ô mỗi hàng) và ghi tổng; lớp lẻ cập nhật heap hai phần tử bên phải, nhãn "gốc"; lớp 7 ghi "thay gốc", lớp 9 ghi "không giữ".
- **Fragment:** lớp 1 cùng dòng *Lập bảng*; mỗi hàng bảng hai fragment: *chấm mã* hiện ba cột Mã, Hai lần tra, $\widetilde d^2$ cùng lớp chẵn, rồi *giữ* hiện hai cột cuối cùng lớp lẻ (lớp 2–9); dòng *Sắp kết quả* là fragment cuối.
- **Ghi chú diễn giả:** kho có bốn mã $y_1\mapsto(0,1)$, $y_2\mapsto(1,0)$, $y_3\mapsto(0,0)$, $y_4\mapsto(1,1)$. Lượt 3: $6{,}31$ đứng trước gốc $13{,}51$, thay $y_2$; lượt 4: $7{,}51$ đứng sau gốc mới $6{,}31$, không giữ. Bất biến của quét đầy đủ giữ nguyên, với $\widetilde d^2$ thay cho khoảng cách đúng. Với $K=3$, kết quả thêm $y_4$ ($7{,}51$). Bảng không phụ thuộc mã được chấm, nên lập một lần cho cả bốn mã. Hàm `quet_ma_pq` trả $[(0{,}31\ldots,0),(6{,}31\ldots,2)]$, chỉ số đếm từ 0. Nguồn: ghi chú Bài 07, Ví dụ 07.17.
- **Quyết định:** thêm; vòng 2: mỗi lượt hai fragment theo tên bước, để sinh viên đoán thao tác heap; gốc gạch dưới trong cột $H$ (báo cáo rà mạch 4, vòng 2). **Số đếm:** 28 (trần 30). **note-topic-id:** `lec-07-topic-04`. **Mục tiêu:** 4.

#### `lec07-s04-10` — Cài đặt: điểm cần lưu ý

- **Mạch / bước:** 4, bước 7 (cài đặt).
- **Mục đích:** bốn điểm khi cài quét mã, không mã.
- **Việc của sinh viên:** ghép mỗi điểm với một thủ tục.
- **Loại NT30:** bảng.
- **Nguồn:** đoạn "Cài đặt" sau Ví dụ 07.17, Nhận xét 07.29.
- **Mặt trang:**
  - bảng `Bước | Cần lưu ý`: trước khi dựng | học $\mathcal C_j$ bằng k-means, mỗi đoạn riêng; LẬP-BẢNG-TRA | tọa độ $(j-1)D/\tC m+1$ tới $jD/\tC m$; CHẤM-MÃ | không lấy căn; MÃ-HÓA-PQ | hòa: chỉ số nhỏ nhất; sau quét | xếp lại: véc-tơ gốc ngoài 600 byte
- **Ghi chú diễn giả:** xếp lại (re-ranking): lấy vài lần $K$ ứng viên từ quét mã, tính khoảng cách đúng tới từng ứng viên rồi giữ $K$; lớp `IndexRefineFlat` của Faiss làm việc này và lưu véc-tơ đầy đủ, nên tốn thêm bộ nhớ ngoài ngân sách mã (Nhận xét 07.29). trong mã Python chỉ số đếm từ 0, đoạn $j$ là lát cắt `q[j*s:(j+1)*s]` với $s=D/m$. `bo_ma[j]` là danh sách $k^*$ tâm con của đoạn $j$; khoảng cách trong mã là bình phương, căn bậc hai tăng nên không đổi thứ tự. `ma_hoa_pq((0.2, 1.8, 2.7, 0.1), bo_ma)` trả `(0, 1)`. Faiss `IndexPQ` lưu mã $\lceil m\cdot\mathit{nbits}/8\rceil$ byte và trả khoảng cách xấp xỉ; `IndexRefineFlat` lấy `k_factor`$\cdot K$ ứng viên từ chỉ mục nén, tính khoảng cách đúng rồi giữ $K$ điểm, và lưu véc-tơ đầy đủ (Faiss wiki, "Lower memory footprint", "Pre- and post-processing"). Nguồn: ghi chú Bài 07, §4.4, Nhận xét 07.29.
- **Quyết định:** thêm; vòng 2: dòng xếp lại nói rõ cần véc-tơ gốc ngoài 600 byte; cột "Bước" (báo cáo rà mạch 4, vòng 2). **Số đếm:** 35 (trần 40). **note-topic-id:** `lec-07-topic-04`. **Mục tiêu:** 4.

#### `lec07-s04-11` — Tính đúng: QUÉT-MÃ-PQ

- **Mạch / bước:** 4, bước 8 (đánh giá: tính đúng và chi phí, Mệnh đề 07.28) và bước 9 (giới hạn dẫn sang mạch 5).
- **Mục đích:** nêu điều quét mã bảo đảm, chi phí theo trường hợp và số của kho lớn.
- **Việc của sinh viên:** thay số kho mười tỷ véc-tơ vào công thức chi phí.
- **Loại NT30:** công thức có chú giải.
- **Nguồn:** Mệnh đề 07.28 và chứng minh, Ví dụ 07.18.
- **Mặt trang:**
  - "**Mệnh đề.** (a) Trả $K$ chỉ số đầu theo $(\widetilde d^2,t)$."
  - "**Bất biến:** $H$ là $\min(K,t)$ cặp nhỏ nhất sau lượt $t$."
  - "*Khởi tạo:* $H$ rỗng; *duy trì:* CHẤM-MÃ, GIỮ-K-NHỎ-NHẤT như QUÉT-ĐẦY-ĐỦ; *kết thúc:* $t=N$."
  - "(b) Mọi trường hợp:"
  - công thức hiển thị: $\underbrace{k^*D}_{(1)}+\underbrace{\tC m N}_{(2)}+\underbrace{O(N\log K)}_{(3)}$
  - `.formula-legend`: "(1) bảng $\tC mk^*$ ô; (2) chấm mã; (3) heap."
  - "Kho mười tỷ:"
  - công thức hiển thị (dòng thay số): $\tC mN=5{,}12\cdot10^{12}:\qquad 5{,}12\ \mathrm s=\tfrac{30{,}72\ \mathrm s}{6}=512\cdot10\ \mathrm{ms}$
- **Ghi chú diễn giả:** khi khe giữa hạng $K$ và $K+1$ lớn hơn $2\varepsilon$, tập trả trùng $\mathcal N_K(q)$ (Mệnh đề 07.20 (b)). Quét mã nhanh gấp 6 lần quét đầy đủ ($30{,}72$ s) nhưng vẫn gấp 512 lần ngân sách 10 ms. Bảng có $mk^*$ ô, đó là bộ nhớ phụ khi quét, cộng heap $K$ phần tử. chi phí (b) đúng trong mọi trường hợp, vì số lượt không phụ thuộc dữ liệu. chứng minh (a): Mệnh đề 07.26 cho CHẤM-MÃ trả đúng $\widetilde d(q,y_t)^2$; bất biến của Mệnh đề 07.3 với $\delta_t=\widetilde d(q,y_t)^2$ cho $H$ gồm $K$ cặp nhỏ nhất; bình phương tăng trên số không âm nên giữ thứ tự. (b): bảng có $mk^*$ ô, mỗi ô $D/m$ phép nhân cộng; mỗi mã $m$ lần tra; số lượt không phụ thuộc dữ liệu, nên ít nhất và nhiều nhất trùng nhau. Kho mười tỷ: lập bảng $k^*D=786\,432$ phép nhân cộng, bảng $131\,072$ ô; chấm mã $mN=512\cdot10^{10}$ lần tra ở $10^{12}$ phép tính mỗi giây. $5{,}12$ s nhanh gấp 6 lần $30{,}72$ s của quét đầy đủ nhưng chậm gấp 512 lần ngân sách 10 ms; phần lập bảng chỉ là $786\,432$ trên $5{,}12\cdot10^{12}$. Bảo đảm chỉ nói về khoảng cách bất đối xứng; thứ tự theo khoảng cách đúng giữ khi khe lớn hơn $2\varepsilon$ (Mệnh đề 07.20). Nguồn: ghi chú Bài 07, Mệnh đề 07.28, Ví dụ 07.18.
- **Quyết định:** thêm; gộp tính đúng và chi phí như Mệnh đề 07.28 (mục 12); bất biến ghi kèm cách giữ, dòng "Trực quan" thay bằng so sánh với 10 ms (báo cáo rà mạch 4, vòng 1); vòng 2: bất biến ba bước; "mọi trường hợp"; $\tC mk^*$ ô (bộ nhớ khi quét, lý do của $k^*D$); so với quét đầy đủ (báo cáo rà mạch 4, vòng 2). **Số đếm:** 50 (trần 50). **note-topic-id:** `lec-07-topic-04`. **Mục tiêu:** 4.

#### `lec07-s04-12` — Bài tập: chấm mã trên bảng $3\times4$

- **Mạch / bước:** 4, bước 10 (bài tập cuối mạch).
- **Mục đích:** luyện CHẤM-MÃ và thấy mã tốt nhất chọn độc lập từng hàng.
- **Việc của sinh viên:** cộng ba ô; chọn ô nhỏ nhất mỗi hàng.
- **Loại NT30:** bảng.
- **Nguồn:** Bài tập 07.8 và lời giải.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 07.8):** (a) $\widetilde d^2$ của $(2,0,3)$?"
  - "(b) Mã có $\widetilde d^2$ nhỏ nhất?"
  - bảng `$T[j,i]$ | $i=0$ | $i=1$ | $i=2$ | $i=3$`: $j=1$ | 1 | 4 | $0{,}5$ | 2; $j=2$ | 3 | $0{,}2$ | 1 | 5; $j=3$ | $0{,}7$ | 2 | 3 | $0{,}1$
  - "**Lời giải:** (a) $0{,}5+3+0{,}1=3{,}6$."
  - "(b) $(2,1,3)$: ô nhỏ nhất mỗi hàng, $0{,}8$; mã của $q$."
- **Ghi chú diễn giả:** câu (b) chọn ô nhỏ nhất mỗi hàng, như mã của $x$ chọn tâm con gần nhất mỗi đoạn. Bảng tra của một truy vấn với $m=3$, $k^*=4$. Mã $(i_1,i_2,i_3)$ cho $T[1,i_1]+T[2,i_2]+T[3,i_3]$, mỗi hàng chọn độc lập. Câu (b): $i_1=2$ ($0{,}5$), $i_2=1$ ($0{,}2$), $i_3=3$ ($0{,}1$). Kiểm tra: $(2,1,3)$ là mã PQ của $q$, và $0{,}8=\lVert q-\hat q\rVert^2$ theo Mệnh đề 07.24 (a). Lỗi thường gặp: lấy cột có tổng nhỏ nhất thay cho từng hàng. Bài tập 07.7 làm ở nhà. Nguồn: ghi chú Bài 07, Bài tập 07.8.
- **Quyết định:** thêm. **Số đếm:** 30 (trần 40). **note-topic-id:** `lec-07-topic-04`. **Mục tiêu:** 4.

### Mạch 5 — Cải tiến: tệp đảo trên phần dư (IVF-PQ)

#### `lec07-s05-00` — Cải tiến: tệp đảo trên phần dư (IVF-PQ)

- **Vị trí:** điểm vào mạch 5, `section.strand-title`, `id="mach-5"`.
- **Mặt trang:**
  - số "5."; tên mạch
  - keys: "tâm thô và danh sách đảo · mã hóa phần dư · truy vấn dư · số danh sách mở · chi phí theo cỡ danh sách"
- **Ghi chú diễn giả:** mạch 4 cho mã 512 byte, bảng tra và QUÉT-MÃ-PQ với bất biến của quét đầy đủ; chấm mọi mã tốn $5{,}12$ s, gấp 512 lần 10 ms. Ý cốt lõi: tệp đảo chia kho thành danh sách quanh các tâm thô, mã hóa phần dư và chỉ chấm vài danh sách gần truy vấn. Đầu ra: khoảng $3{,}63$ ms và $5{,}2$ TB cho kho mười tỷ véc-tơ, với giả thiết danh sách cân bằng. Nguồn: ghi chú Bài 07, §5.
- **Quyết định:** vòng 3: bỏ dòng dẫn, ý cốt lõi vào ghi chú diễn giả; từ khóa là kiến thức sinh viên nắm được sau mạch, theo thuật ngữ ghi chú, không số hay đối tượng của ví dụ (NT-DSFA-17). **Số đếm:** không tính (trang tiêu đề mạch). **note-topic-id:** `lec-07-topic-05`. **Mục tiêu:** 5.

#### `lec07-s05-01` — Ví dụ: mười sáu điểm và bốn ô

- **Mạch / bước:** 5, bước 2 (ví dụ tính tay của mạch, NT23: mười sáu điểm, tiếp ở `s05-04` và `s05-06`) và bước 5 (ý tưởng).
- **Mục đích:** chấm một ô gần $q$ và thấy hàng xóm ở ô bên cạnh bị thiếu.
- **Việc của sinh viên:** chọn ô gần nhất, chấm bốn điểm, tính độ thu hồi.
- **Loại NT30:** không gian (S18).
- **Nguồn:** Ví dụ 07.19, hình `tep-dao.svg`.
- **Mặt trang:**
  - "Mỗi điểm vào danh sách của tâm thô (coarse centroid) gần nhất."
  - "Quét mã chấm 16 mã; một ô chỉ 4."
  - "$q=(6;3{,}5)$, $K=3$: chấm $L_1$, được $\{y_8,y_7,y_5\}$."
  - "$y_3\in L_0$: $\operatorname{recall@}3=2/3$."
- **Hình:** `bon-o-slide.svg` (S18): mặt phẳng $10\times10$ chia bốn ô quanh $\mu_0=(2;2)$, $\mu_1=(8;2)$, $\mu_2=(2;8)$, $\mu_3=(8;8)$, nhãn "$L_0$"…"$L_3$"; đường biên $L_0$–$L_1$ tại hoành độ 5 đậm, nhãn "biên ô"; mười sáu điểm; $q$ đánh dấu sao; ô $L_1$ tô nền, nhãn "được chấm"; bốn điểm gần $q$ ghi $d^2$: $y_8$ "1,25", $y_3$ "2,34", $y_7$ "6,5", $y_5$ "7,25"; $y_3$ viền đậm bên kia biên, nhãn "bị thiếu"; khung nhỏ "đúng: $y_8,y_3,y_7$"; cạnh bốn tâm ghi $d^2$ tới $q$: $\mu_1$ "6,25" (viền đậm), $\mu_0$ "18,25", $\mu_3$ "24,25", $\mu_2$ "36,25". Khẳng định của hình là dòng "$y_3\in L_0$…": hàng xóm ngay bên kia biên ô bị sót.
- **Ghi chú diễn giả:** tọa độ: $y_1=(1;1{,}5)$, $y_2=(2{,}5;1)$, $y_3=(4{,}5;3{,}8)$, $y_4=(1{,}5;3{,}2)$, $y_5=(7;1)$, $y_6=(9;1{,}5)$, $y_7=(8{,}5;3)$, $y_8=(6{,}5;2{,}5)$, bốn điểm còn lại mỗi ô phía trên. $\lVert y_3-\mu_0\rVert^2=9{,}49<\lVert y_3-\mu_1\rVert^2=15{,}49$, nên $y_3\in L_0$. Mọi số là bình phương khoảng cách. Chấm $L_1$: $y_8$ ($1{,}25$), $y_7$ ($6{,}5$), $y_5$ ($7{,}25$), $y_6$ ($13$). Ba điểm gần nhất của cả kho: $y_8$ ($1{,}25$), $y_3$ ($2{,}34$), $y_7$ ($6{,}5$). $q$ nằm gần biên ô, nên một hàng xóm rơi sang ô bên cạnh. Nguồn: ghi chú Bài 07, Ví dụ 07.19.
- **Quyết định:** thêm; vòng 2: ô gần nhất chọn bằng số đo trên S18 (báo cáo rà mạch 5, vòng 2). **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-07-topic-05`. **Mục tiêu:** 5.

#### `lec07-s05-02` — Định nghĩa: tệp đảo

- **Mạch / bước:** 5, định nghĩa cấu trúc (Định nghĩa 07.30) và phản ví dụ.
- **Mục đích:** nêu tệp đảo và tham số số danh sách mở.
- **Việc của sinh viên:** chỉ ra vì sao phản ví dụ không phải tệp đảo.
- **Loại NT30:** chữ (định nghĩa).
- **Nguồn:** Định nghĩa 07.30, phản ví dụ sau nó, đoạn mở §5.2.
- **Mặt trang:**
  - "**Định nghĩa.** Tệp đảo (inverted file, IVF): $k_c$ danh sách; $L_i$ gồm $y$ có tâm thô gần nhất $\mu_i$."
  - "Truy vấn mở $\tD{\mathit{nprobe}}$ danh sách gần $q$."
  - "Phản ví dụ: chia theo chỉ số, $t\bmod4$: $\{y_1,y_5,y_9,y_{13}\}$ trải bốn ô."
- **Ghi chú diễn giả:** phản ví dụ chia theo chỉ số: các phần cùng cỡ nhưng không gom các điểm gần một tâm. Mười sáu điểm được đánh số theo ô, nên chia thành khối liên tiếp lại trùng bốn danh sách; chia theo $t\bmod4$ lấy mỗi ô một điểm, nên "mở danh sách gần $q$" mất nghĩa. $k_c$ tâm thô $\mu_0,\ldots,\mu_{k_c-1}$ cho $k_c$ danh sách đảo $L_0,\ldots,L_{k_c-1}$. "Danh sách đảo" là mã lượng tử hóa véc-tơ theo bộ mã thô: $L_i$ chứa các $y$ có mã bằng $i$. Tâm thô học bằng k-means trên tập huấn luyện, như bộ mã của Nhận xét 07.22, nên mọi điểm của $L_i$ nằm quanh $\mu_i$. Phản ví dụ chia theo thứ tự chỉ số cho các danh sách cùng cỡ, nhưng một danh sách không còn gom các điểm gần một tâm, nên mở danh sách gần $q$ nhất không có nghĩa. Trong ví dụ mười sáu điểm, $k_c=4$ và $\mathit{nprobe}=1$. Nguồn: ghi chú Bài 07, Định nghĩa 07.30, §5.2.
- **Quyết định:** thêm; vòng 2: phản ví dụ dùng $t\bmod4$ trên mười sáu điểm (khối liên tiếp trùng tệp đảo vì dữ liệu đánh số theo ô) (báo cáo rà mạch 5, vòng 2). **Số đếm:** 39 (trần 40). **note-topic-id:** `lec-07-topic-05`. **Mục tiêu:** 5.

#### `lec07-s05-03` — Ý tưởng: phần dư dùng chung bộ mã con

- **Mạch / bước:** 5, bước 5 (ý tưởng: một lượng tử hóa tích chung cho mọi danh sách).
- **Mục đích:** thấy vì sao lưu phần dư: phần dư mọi ô dồn quanh gốc, nên một bộ mã con dùng được cho mọi danh sách.
- **Việc của sinh viên:** đọc trên hình ba điểm khác ô có cùng phần dư.
- **Loại NT30:** không gian (S31).
- **Nguồn:** đoạn mở §5.2; dữ kiện Ví dụ 07.19.
- **Mặt trang:**
  - "Tâm thô học bằng k-means: $L_i$ quanh $\mu_i$."
  - "Phần dư $y-\mu_i$ của mọi ô quanh gốc: một PQ dùng chung."
  - "$y_5$, $y_9$, $y_{13}$: ba ô, cùng phần dư, cùng mã."
- **Hình:** `khong-gian-du-slide.svg` (S31), hai khung. Trái: bốn ô thu nhỏ của S18, mỗi ô một mũi tên từ tâm tới một điểm ($y_1$, $y_5$, $y_9$, $y_{13}$), nhãn "trừ tâm"; ba mũi tên tới $y_5$, $y_9$, $y_{13}$ song song, cùng độ dài, nhãn "cùng mũi tên"; trục "0 tới 10". Phải: nhãn "không gian dư", gốc $O$, trục từ $-2$ tới $3$; đủ mười sáu phần dư, mỗi danh sách một dấu (○ $L_0$, □ $L_1$, △ $L_2$, ◇ $L_3$): $L_0$ $(-1;-0{,}5)$, $(0{,}5;-1)$, $(2{,}5;1{,}8)$, $(-0{,}5;1{,}2)$; $L_1$ $(-1;-1)$, $(1;-0{,}5)$, $(0{,}5;1)$, $(-1{,}5;0{,}5)$; $L_2$ $(-1;-1)$, $(1;-0{,}5)$, $(0;1)$, $(1{,}5;0{,}8)$; $L_3$ $(-1;-1)$, $(1;0{,}5)$, $(0;1{,}2)$, $(-1{,}5;0)$. Điểm $(-1;-1)$ viền đậm, nhãn "ba điểm, một mã"; điểm $(1;-0{,}5)$ ($y_6$, $y_{10}$) nhãn "hai điểm"; phần dư $(2{,}5;1{,}8)$ nhãn "$y_3$"; vùng nét đứt quanh gốc, nhãn "bộ mã chung".
- **Ghi chú diễn giả:** các tâm thô được học bằng k-means trên tập huấn luyện, như bộ mã của Nhận xét 07.22, nên mọi điểm của $L_i$ nằm quanh $\mu_i$. Lưu hiệu $y-\mu_i$ thay cho $y$ cho phép mọi danh sách dùng chung một lượng tử hóa tích, vì các hiệu này nằm quanh gốc tọa độ dù danh sách nằm ở đâu; các bộ mã con được học bằng k-means trên phần dư của tập huấn luyện (Jégou, Douze và Schmid 2011, §IV.A). Với dữ kiện mười sáu điểm: $y_5-\mu_1=(7;1)-(8;2)$, $y_9-\mu_2=(1;7)-(2;8)$, $y_{13}-\mu_3=(7;7)-(8;8)$ đều bằng $(-1;-1)$. Ba điểm cùng mã nhưng nằm ở ba ô khác nhau, nên khoảng cách từ $q$ tới chúng khác nhau; mỗi danh sách chấm bằng truy vấn dư riêng (Mệnh đề 07.31). Nguồn: ghi chú Bài 07, đoạn mở §5.2, Ví dụ 07.19.
- **Quyết định:** thêm; trang mới theo báo cáo rà mạch 5, vòng 1, thay trang cài đặt cũ; tọa độ phần dư tính từ dữ kiện Ví dụ 07.19 (ghi chú không liệt kê); vòng 2: S31 ghi điểm đích của mũi tên, "cùng mũi tên", chỗ trùng thứ hai, nhãn $y_3$ (báo cáo rà mạch 5, vòng 2). **Số đếm:** 30 (trần 30). **note-topic-id:** `lec-07-topic-05`. **Mục tiêu:** 5.

#### `lec07-s05-04` — Phần dư và truy vấn dư

- **Mạch / bước:** 5, bước 4 (tính chất: Mệnh đề 07.31).
- **Mục đích:** nêu công thức trung tâm của tệp đảo trên phần dư và lỗi dùng nhầm truy vấn dư.
- **Việc của sinh viên:** tính hai khoảng cách của $y_8$.
- **Loại NT30:** công thức có chú giải và hình (S19).
- **Nguồn:** đoạn mở §5.2, Mệnh đề 07.31 và chứng minh, Ví dụ 07.20, hình `note-tep-dao-du.svg`.
- **Mặt trang:**
  - "Phần dư (residual) $e(y)=y-\mu_i$; truy vấn dư $\tilde q_i=q-\mu_i$."
  - công thức hiển thị: $\hat y=\mu_i+\hat e\ \Rightarrow\ \lVert q-\hat y\rVert=\big\lVert\underbrace{\tilde q_i}_{(1)}-\underbrace{\hat e}_{(2)}\big\rVert,\qquad \lVert q-y\rVert=\lVert\tilde q_i-e(y)\rVert$
  - `.formula-legend`: "(1) truy vấn dư; (2) mã phần dư."
  - "$\tilde q_1=(-2;1{,}5)$, $e(y_8)=(-1{,}5;0{,}5)$: $1{,}25=\lVert q-y_8\rVert^2$; $\tilde q_0=(4;1{,}5)$: $31{,}25$."
  - bảng `$y$ | $\tilde q_i$ | $\lVert q-y\rVert^2$ | một bảng $\tilde q_1$`: $y_5$ | $(-2;1{,}5)$ | $7{,}25$ | $7{,}25$; $y_9$ | $(4;-4{,}5)$ | $37{,}25$ | $7{,}25$; $y_{13}$ | $(-2;-4{,}5)$ | $13{,}25$ | $7{,}25$
  - "Một bảng chung: ba điểm cùng $7{,}25$."
- **Hình:** `phan-du-slide.svg` (S19): ô $L_1$ và $L_0$; mũi tên "$e(y_8)$" từ $\mu_1$ tới $y_8$; mũi tên "$\tilde q_1$" từ $\mu_1$ tới $q$ (đậm), "$\tilde q_0$" từ $\mu_0$ tới $q$ (nét đứt); khung nhỏ "gốc chung": gốc $O$, ba điểm $e(y_8)$, $\tilde q_1$, $\tilde q_0$; đoạn $e(y_8)$–$\tilde q_1$ đậm nhãn "1,25"; đoạn $e(y_8)$–$\tilde q_0$ nét đứt nhãn "31,25", "nhầm danh sách".
- **Ghi chú diễn giả:** ba điểm cùng mã $(-1;-1)$; chấm cả ba bằng một bảng của $\tilde q_1$ cho cùng $7{,}25$, dù $y_9$ xa gấp năm lần $y_5$; mỗi danh sách cần bảng của truy vấn dư riêng. Cái sai là ghép $\tilde q_0$ với mã của $L_1$; $\tilde q_0$ đúng cho mã của $L_0$. bảng ba điểm: $y_5$, $y_9$, $y_{13}$ cùng phần dư $(-1;-1)$; $\lVert q-y_5\rVert^2=1+6{,}25$, $\lVert q-y_9\rVert^2=25+12{,}25$, $\lVert q-y_{13}\rVert^2=1+12{,}25$; giá trị $37{,}25$ tính từ dữ kiện, ghi chú không nêu. với $y\in L_i$ và $\hat y=\mu_i+\hat e$: $\lVert q-y\rVert=\lVert\tilde q_i-e(y)\rVert$, $\lVert q-\hat y\rVert=\lVert\tilde q_i-\hat e\rVert$, $\lVert y-\hat y\rVert=\lVert e(y)-\hat e\rVert$; chứng minh: $q-\hat y=(q-\mu_i)-\hat e$. Do đó khoảng cách bất đối xứng của mã phần dư, tính với $\tilde q_i$, bằng $\lVert q-\hat y\rVert$, và Mệnh đề 07.20 áp dụng với sai số $\lVert e(y)-\hat e\rVert$. Các phần dư nằm quanh gốc tọa độ dù danh sách ở đâu, nên mọi danh sách dùng chung bộ mã con, học bằng k-means trên phần dư (Jégou, Douze và Schmid 2011, §IV.A). Dòng thay số dùng phần dư đúng ($\hat e=e$), giá trị là bình phương khoảng cách. Số: $e(y_8)=(-1{,}5;0{,}5)$, $\tilde q_1=(-2;1{,}5)$, $\lVert\tilde q_1-e\rVert^2=0{,}25+1=1{,}25$, đúng $\lVert q-y_8\rVert^2$; $\tilde q_0=(4;1{,}5)$ cho $30{,}25+1=31{,}25$. Nguồn: ghi chú Bài 07, Mệnh đề 07.31, Ví dụ 07.20.
- **Quyết định:** thêm; vòng 2: cột đối chứng "một bảng $\tilde q_1$" biến "cùng mã, khác bảng" thành phép thử; tọa độ truy vấn dư; đẳng thức với $e$; bỏ nhãn "sai bảng", thêm khung "gốc chung" (báo cáo rà mạch 5, vòng 2). **Số đếm:** 30 (trần 30). **note-topic-id:** `lec-07-topic-05`. **Mục tiêu:** 5.

#### `lec07-s05-05` — Thuật toán: TÌM-IVF-PQ

- **Mạch / bước:** 5, bước 5 (ý tưởng so với thuật toán đã biết) và bước 6 (listing tách thủ tục con).
- **Mục đích:** mã giả của truy vấn tệp đảo trên phần dư.
- **Việc của sinh viên:** chỉ ra các dòng mới và dòng bị dời vào trong vòng lặp so với QUÉT-MÃ-PQ.
- **Loại NT30:** listing hai cột.
- **Nguồn:** Thuật toán 07.32.
- **Mặt trang:**
  - "Mới: chọn danh sách, dời truy vấn, lập bảng riêng."
  - "**Dựng:** $y$ vào $L_i$ của tâm gần nhất, lưu mã $e(y)$."
  - "**Đầu vào:** $q$, $K$, $\tD{\mathit{nprobe}}$; $\mu_i$, $L_i$, $\mathcal C_j$."
Cột trái (`<pre>` thứ nhất):

```
TÌM-IVF-PQ(q, K, nprobe)
  ▷ chọn danh sách
  P ← CHỌN-DANH-SÁCH(q, μ, nprobe)
  H ← heap cực đại rỗng
  với mỗi i ∈ P:
    q̃ᵢ ← q − μᵢ   ▷ dời truy vấn
    ▷ lập bảng
    T ← LẬP-BẢNG-TRA(q̃ᵢ, C₁…Cₘ)
    với mỗi (t, ma) ∈ Lᵢ:
      δ ← CHẤM-MÃ(T, ma) ▷ chấm mã
      ▷ giữ
      GIỮ-K-NHỎ-NHẤT(H,t,δ,K)
  ▷ sắp kết quả
  trả mã định danh của H, tăng dần
```

Cột phải (`<pre>` thứ hai):

```
CHỌN-DANH-SÁCH(q, μ, nprobe)
  H_μ ← heap cực đại rỗng
  với i = 0, …, k_c − 1:
    GIỮ-K-NHỎ-NHẤT(H_μ, i,
        ‖q − μᵢ‖², nprobe)
  trả chỉ số của H_μ, gần trước
```

- **Ghi chú diễn giả:** đầu ra là $K$ điểm chấm tốt nhất, như dòng cuối của mã giả; bộ mã con $\mathcal C_j$ dùng chung cho mọi danh sách. vòng theo $i\in P$ có $\mathit{nprobe}$ lượt, mỗi lượt duyệt một danh sách hữu hạn. Bộ mã con chung cho mọi danh sách; LẬP-BẢNG-TRA, CHẤM-MÃ như QUÉT-MÃ-PQ, GIỮ-K-NHỎ-NHẤT như QUÉT-ĐẦY-ĐỦ. CHỌN-DANH-SÁCH là quét đầy đủ trên $k_c$ tâm thô với $\mathit{nprobe}$ thay cho $K$. Danh sách $L_i$ gồm cặp (mã định danh, mã PQ của phần dư); kết quả là mã định danh; "tốt nhất" nghĩa là $\lVert q-\hat y_t\rVert$ nhỏ nhất. Nguồn: ghi chú Bài 07, Thuật toán 07.32.
- **Quyết định:** thêm; listing hai cột (`div.ex-grid2`, hai khối `<pre>`), 14 + 6 dòng, mỗi dòng ≤ 34 ký tự; vòng 2: nhãn `▷` đứng riêng khi dòng vượt 38 ký tự; vòng 3: trần 34 ký tự, nhãn `▷ giữ` đứng riêng (ngoại lệ của §4.1) (báo cáo rà mạch 5, vòng 2). **Số đếm:** 29 (trần 40). **note-topic-id:** `lec-07-topic-05`. **Mục tiêu:** 5.

#### `lec07-s05-06` — Ví dụ: mở hai danh sách ▶

- **Mạch / bước:** 5, chạy tay ngay sau listing; câu hỏi của mạch 5 (NT33).
- **Mục đích:** chạy TÌM-IVF-PQ với $\tD{\mathit{nprobe}}=2$ và thấy $y_3$ được tìm lại.
- **Việc của sinh viên:** chấm hai danh sách, cập nhật heap, so độ thu hồi với trang ví dụ đầu mạch.
- **Loại NT30:** trạng thái (bảng vết và S20).
- **Nguồn:** Ví dụ 07.21, hình `tep-dao.svg`.
- **Mặt trang:** `data-handrun=true`.
  - "*Chọn danh sách:* $P=(1,0)$; giả sử $\hat e=e$."
  - bảng `Danh sách | Chấm $d^2$ | $H$` (mỗi hàng một fragment):
    - $L_1$, $\tilde q_1=(-2;1{,}5)$ | $y_5$ $(-1;-1)$ $7{,}25$; $y_6$ $(1;-0{,}5)$ $13$; $y_7$ $(0{,}5;1)$ $6{,}5$ | $\{y_7,y_5,y_6\}$, gốc $y_6$
    - $L_1$ | $y_8$ $(-1{,}5;0{,}5)$ $1{,}25$ thay $y_6$ | $\{y_8,y_7,y_5\}$, gốc $y_5$
    - $L_0$, $\tilde q_0=(4;1{,}5)$ | $y_1$ $(-1;-0{,}5)$ $29$; $y_2$ $(0{,}5;-1)$ $18{,}5$ | $\{y_8,y_7,y_5\}$
    - $L_0$ | $y_3$ $(2{,}5;1{,}8)$ $2{,}34$ thay $y_5$; $y_4$ $(-0{,}5;1{,}2)$ $20{,}34$ | $\{y_8,y_3,y_7\}$
  - "**Câu hỏi:** recall@3 khi $\tD{\mathit{nprobe}}=1$, $2$?"
  - "**Lời giải:** $2/3$ rồi $1$: $y_8,y_3,y_7$; 8 mã thay 16." (fragment)
- **Hình:** `mo-hai-ds-slide.svg` (S20), `figure.handrun-stack`: lớp 0 là bốn ô như S18; lớp 1 (`mo-hai-ds-run-1.svg`) vẽ bốn đoạn từ $q$ tới bốn tâm: "6,25", "18,25" đậm, nhãn "chọn"; "24,25", "36,25" mảnh, nhãn "bỏ"; lớp 2–5 (`mo-hai-ds-run-2..5.svg`, nền đặc, vẽ lại toàn bộ trạng thái sau hàng): lớp 2 tô ô $L_1$, nhãn "bảng mới", viền ba điểm của $H$, gốc $y_6$; lớp 3 đưa $y_8$ vào, $y_6$ nét mờ; lớp 4 tô ô $L_0$, nhãn "bảng mới", $y_1$, $y_2$ nét mờ, nhãn "không giữ"; mỗi lớp ghi "gốc" trên gốc của $H$ ($y_6$, $y_5$, $y_5$, $y_7$); lớp 5 đưa $y_3$ vào $H$, $y_4$ nhãn "không giữ", $y_5$ nét mờ nhãn "rời $H$"; hai ô còn lại nét đứt "không mở".
- **Fragment:** lớp 1 cùng dòng *Chọn danh sách*; bốn hàng bảng cùng lớp 2–5 (cùng `data-fragment-index`); dòng "Lời giải:" là fragment cuối.
- **Ghi chú diễn giả:** $\hat e=e$ nghĩa là mã phần dư tái dựng đúng, nên mỗi giá trị chấm là bình phương khoảng cách đúng (Mệnh đề 07.31). $L_1$: $y_5$, $y_6$, $y_7$ vào heap; $y_8$ ($1{,}25$) đứng trước gốc $y_6$ ($13$), thay $y_6$. $L_0$ dùng $\tilde q_0=(4;1{,}5)$, bảng tra lập lại; $y_3$ ($2{,}34$) đứng trước gốc $y_5$ ($7{,}25$), thay $y_5$. Kết quả đúng $\mathcal N_3(q)$ sau 8 lần chấm. Đáp án sai thường gặp: recall@3 bằng 1 với $\mathit{nprobe}=1$, khi quên $y_3$ ở ô bên cạnh. Mỗi danh sách mở thêm tốn một bảng tra và $\lvert L_i\rvert$ lần chấm. Hàm `tim_ivf_pq` trả $y_8$ $1{,}25$; $y_3$ $2{,}34$; $y_7$ $6{,}5$. Nguồn: ghi chú Bài 07, Ví dụ 07.21.
- **Quyết định:** thêm; bảng vết tách theo bước, thêm gốc heap; S20 từ 3 lên 5 lớp (báo cáo rà mạch 5, vòng 1); vòng 2: S20 lớp 1 xếp hạng cả bốn tâm; gốc heap mỗi lớp; lời giải có bước sắp kết quả (báo cáo rà mạch 5, vòng 2); vòng 3: tọa độ phần dư $e(y)$ trong ô "Chấm $d^2$" (số của S31, đã tính lại cả tám giá trị) để sinh viên tự chấm; nhãn "không giữ" của $y_4$ thuộc lớp 5 (báo cáo rà mạch 5, vòng 3). **Số đếm:** 30 (trần 30). **note-topic-id:** `lec-07-topic-05`. **Mục tiêu:** 5.

#### `lec07-s05-07` — Tính đúng: TÌM-IVF-PQ

- **Mạch / bước:** 5, bước 8 (đánh giá: tính đúng, Mệnh đề 07.33 (a), trường hợp biên); ngoài vòng rút gọn của cải tiến, giữ vì hai nguồn thiếu là đầu vào của `s05-09`.
- **Mục đích:** nêu bảo đảm và hai nguồn thiếu hàng xóm.
- **Việc của sinh viên:** xếp $y_3$ của trang ví dụ đầu mạch vào một nguồn.
- **Loại NT30:** chữ (mệnh đề, danh sách hai nguyên nhân).
- **Nguồn:** Mệnh đề 07.33 (a) và chứng minh; khối "Trường hợp biên" của Thuật toán 07.32.
- **Mặt trang:**
  - "**Mệnh đề.** Trả $K$ điểm có $\lVert q-\hat y\rVert$ nhỏ nhất trong các danh sách mở."
  - "Bảng của $\tilde q_i$ cho $\lVert q-\hat y\rVert^2$; heap như QUÉT-ĐẦY-ĐỦ."
  - "Hàng xóm bị thiếu khi:"
  - danh sách: "danh sách chứa nó không mở;" · "ước lượng xếp nó sau $K$ điểm (hạng 14 khi $K=10$)."
  - "**Trường hợp biên:** $\tD{\mathit{nprobe}}=k_c$: QUÉT-MÃ-PQ."
- **Ghi chú diễn giả:** chứng minh: theo Mệnh đề 07.31, CHẤM-MÃ trên bảng của $\tilde q_i$ trả $\lVert q-\hat y_t\rVert^2$ cho mọi $t\in L_i$; bất biến của Mệnh đề 07.3 trên dãy các điểm của các danh sách mở cho $H$ gồm $K$ cặp nhỏ nhất. Điểm ngoài các danh sách mở không bao giờ được chấm. $y_3$ với $\mathit{nprobe}=1$ thuộc nguồn thứ nhất; nguồn thứ hai đến từ sai số tái dựng (Mệnh đề 07.20). Danh sách rỗng không thêm gì vào $H$; nếu các danh sách mở có ít hơn $K$ điểm, kết quả có ít hơn $K$ mã định danh. Xếp hạng lại bằng véc-tơ gốc sửa được nguồn thứ hai, không sửa được nguồn thứ nhất. Nguồn: ghi chú Bài 07, Mệnh đề 07.33 (a), Thuật toán 07.32.
- **Quyết định:** thêm; vòng 2: nguồn 2 có ví dụ (hạng 14); trường hợp biên gọi tên QUÉT-MÃ-PQ (báo cáo rà mạch 5, vòng 2). **Số đếm:** 49 (trần 50). **note-topic-id:** `lec-07-topic-05`. **Mục tiêu:** 5.

#### `lec07-s05-08` — Chi phí: TÌM-IVF-PQ

- **Mạch / bước:** 5, bước 8 (chi phí, Mệnh đề 07.33 (b)) và kết quả cho kho lớn.
- **Mục đích:** nêu công thức trung tâm của chi phí và thay số kho mười tỷ véc-tơ.
- **Việc của sinh viên:** tính ba số hạng và tổng.
- **Loại NT30:** công thức có chú giải và bảng.
- **Nguồn:** Mệnh đề 07.33 (b), Ví dụ 07.22.
- **Mặt trang:**
  - "**Mô hình:** danh sách cân bằng;"
  - công thức hiển thị: $N=10^{10},\ D=3072,\ \tC m=512,\ k^*=256,\ k_c=10^5,\ \tD{\mathit{nprobe}}=64,\ s_{id}=8,\ 10^{12}\ \mathrm s^{-1}$
  - công thức hiển thị: $\underbrace{k_cD}_{(1)}+\underbrace{\tD{\mathit{nprobe}}\,k^*D}_{(2)}+\underbrace{\tC m\,\tA{n_c}}_{(3)}+O(\tA{n_c}\log K),\qquad \tA{n_c}=\tD{\mathit{nprobe}}\,N/k_c$
  - `.formula-legend`: "(1) chọn danh sách; (2) lập bảng; (3) chấm mã."
  - bảng `Số hạng | IVF-PQ | Quét mã PQ`: (1) | $3{,}072\cdot10^8$ | —; (2) | $5{,}03\cdot10^7$ | $7{,}9\cdot10^5$; (3) | $3{,}277\cdot10^9$ | $5{,}12\cdot10^{12}$; tổng | $3{,}63$ ms | $5{,}12$ s; $\tA{n_c}$ | $6{,}4\cdot10^6$ | $10^{10}$; bộ nhớ | $(\tC m+s_{id})N=5{,}2$ TB; tâm thô $1{,}23$ GB | $5{,}12$ TB
  - "Vừa 10 ms và 6 TB."
- **Ghi chú diễn giả:** bộ nhớ: danh sách $(512+8)\cdot10^{10}=5{,}2$ TB (mã 512 byte, mã định danh 8 byte); tâm thô $10^5\cdot3072\cdot4\approx1{,}23$ GB; tổng dưới 6 TB. kho là kho mở đầu, $N=10^{10}$, $D=3072$, máy $10^{12}$ phép tính mỗi giây. Khi $k_c$ tăng, số hạng (1) tăng và số hạng (3) giảm; Bài tập 07.13 tìm điểm cân bằng. Số hạng heap $O(n_c\log K)$ như ở quét mã PQ. Phần tử danh sách gồm mã 512 byte và mã định danh 8 byte; `nlist` của Faiss `IndexIVFPQ` là $k_c$. (1): $10^5\cdot3072$; (2): $64\cdot256\cdot3072$; (3): $512\cdot6{,}4\cdot10^6$; tổng $\approx3{,}63\cdot10^9$ phép tính ở $10^{12}$ phép tính mỗi giây. Bộ nhớ: danh sách $(512+8)\cdot10^{10}=5{,}2$ TB; tâm thô $10^5\cdot3072\cdot4\approx1{,}23$ GB; tổng dưới 6 TB. $3{,}63$ ms dựa trên giả thiết danh sách cân bằng; danh sách lệch cỡ làm $n_c$ lớn hơn. $k_c/\mathit{nprobe}=1562{,}5$; so với quét mã PQ, số lần tra giảm đúng chừng ấy lần. Độ thu hồi chỉ biết được khi đo. Nguồn: ghi chú Bài 07, Mệnh đề 07.33 (b), Ví dụ 07.22.
- **Quyết định:** thêm; vòng 2: đủ dữ kiện để thay số ($N$, $D$, tốc độ); hàng $n_c$ và hàng bộ nhớ $5{,}2$ TB; dòng kết nói cả 10 ms và 6 TB (báo cáo rà mạch 5, vòng 2); vòng 3: phép tính bộ nhớ $(m+s_{id})N$ với $s_{id}=8$ byte mã định danh mỗi phần tử (báo cáo rà mạch 5, toàn bài, vòng 3). **Số đếm:** 38 (trần 40). **note-topic-id:** `lec-07-topic-05`. **Mục tiêu:** 5.

#### `lec07-s05-09` — Bài tập: chẩn đoán độ thu hồi thấp

- **Mạch / bước:** 5, bước 10 (bài tập cuối mạch).
- **Mục đích:** xếp hàng xóm bị thiếu theo hai nguyên nhân và chọn cách sửa.
- **Việc của sinh viên:** tính hai độ thu hồi, ghép mỗi nguyên nhân với một cách sửa.
- **Loại NT30:** bảng.
- **Nguồn:** Bài tập 07.10 và lời giải.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 07.10):** $K=10$; độ thu hồi trước, sau khi xếp lại 20 ứng viên đầu?"
  - bảng `Hàng xóm thật | Số | Cách sửa`: được trả | 6 | —; ở danh sách không mở | 3 | tăng $\tD{\mathit{nprobe}}$; hạng 14 | 1 | xếp lại
  - "**Lời giải:** $6/10$, rồi $7/10$."
- **Ghi chú diễn giả:** câu (d): xếp hạng lại không tìm được điểm chưa từng được chấm, nên ba điểm ở danh sách không mở chỉ về khi tăng $\mathit{nprobe}$. hai hàng dưới của bảng là hai nguyên nhân của Mệnh đề 07.33 (a): danh sách không mở, và khoảng cách ước lượng xếp sai. Chỉ mục trả 10 mã định danh; véc-tơ gốc nằm ở bộ nhớ ngoài; xếp lại (re-ranking) đọc véc-tơ gốc của 20 ứng viên đầu và dùng khoảng cách đúng. Câu (b): 3 điểm thiếu vì danh sách không mở, 1 điểm vì khoảng cách ước lượng. Câu (c): 20 ứng viên đầu chứa 7 hàng xóm thật (6 điểm đã trả và điểm hạng 14); Mệnh đề 07.4 (b) với $V$ là 20 ứng viên cho $7/10$. Câu (d): xếp lại không tìm được điểm chưa từng được chấm, nên phải tăng $\mathit{nprobe}$. Kiểm tra: xếp lại tốn thêm 20 khoảng cách đúng, $20D$ phép nhân cộng, cộng 20 lần đọc véc-tơ gốc; tăng $\mathit{nprobe}$ tăng $n_c$ theo Mệnh đề 07.33 (b). Bài tập 07.9 (ba giá trị $\mathit{nprobe}$ trên mười sáu điểm) làm ở nhà. Nguồn: ghi chú Bài 07, Bài tập 07.10.
- **Quyết định:** thêm. **Số đếm:** 40 (trần 40). **note-topic-id:** `lec-07-topic-05`. **Mục tiêu:** 5.

### Mạch 6 — Tổng kết

#### `lec07-s06-00` — Tổng kết

- **Vị trí:** điểm vào mạch 6, `section.strand-title`, `id="mach-6"`.
- **Mặt trang:**
  - số "6."; tên mạch
  - keys: "chọn chỉ mục theo ngân sách · bảo đảm và giả thiết · bất biến và chi phí · giả thiết danh sách cân bằng"
- **Ghi chú diễn giả:** mạch 2–5 cho năm thuật toán của hai bài toán; mạch 5 kết thúc ở $3{,}63$ ms và $5{,}2$ TB với danh sách cân bằng. Ý cốt lõi: chọn chỉ mục bằng cách loại theo bộ nhớ, loại theo thời gian, rồi đo độ thu hồi. Mạch này kể lại từng thuật toán theo bảo đảm, giả thiết, bất biến và chi phí, rồi kiểm giả thiết danh sách cân bằng trên dữ liệu tổng hợp của sổ thực hành. Không có khái niệm mới. Nguồn: ghi chú Bài 07, Mục 6, Tình huống 07.1, 07.2, Tóm tắt chương.
- **Quyết định:** vòng 3: bỏ dòng dẫn, ý cốt lõi vào ghi chú diễn giả; từ khóa là kiến thức sinh viên nắm được sau mạch, theo thuật ngữ ghi chú, không số hay đối tượng của ví dụ (NT-DSFA-17). **Số đếm:** không tính (trang tiêu đề mạch). **note-topic-id:** `lec-07-topic-06`. **Mục tiêu:** 6.

#### `lec07-s06-01` — So sánh: chỉ mục nào vừa 10 ms và 6 TB?

- **Mạch / bước:** 6, câu trả lời cho câu hỏi trung tâm: bài toán với số, rồi ba bước chọn chỉ mục chạy trên một hình (fragment ở Tổng kết, NT-DSFA-16 c); gộp bảng so sánh năm phương pháp của bản trước.
- **Mục đích:** đặt năm phương pháp lên một hình bộ nhớ – thời gian và loại dần theo ba bước của Mục 6.
- **Việc của sinh viên:** trước mỗi lượt bấm, đoán phương pháp nào bị loại.
- **Loại NT30:** so sánh (S21, ba lớp hiện dần).
- **Nguồn:** Mục 6 (bảng năm phương pháp, danh sách ba bước, đoạn kết), Tình huống 07.1.
- **Mặt trang:**
  - hộp "**Câu hỏi:** $N=10^{10}$, $D=3072$, $10^{12}$ phép tính/s; 10 ms và 6 TB: chỉ mục nào?"
  - danh sách đánh số (`<ol>`), mỗi mục một fragment:
    - fragment 1: "Loại vượt 6 TB: véc-tơ gốc $4ND=122{,}88$ TB."
    - fragment 2: "Loại vượt 10 ms: quét mã PQ $5{,}12$ s."
    - fragment 3: "Tăng $\tD{\mathit{nprobe}}$ tới khi $\overline{\operatorname{recall@}10}$ đo được đạt ngưỡng."
  - fragment 4: "**Kết luận:** tệp đảo trên phần dư, nếu danh sách cân bằng."
- **Hình:** `chon-chi-muc-slide.svg` (S21) và `chon-chi-muc-run-1..3.svg`, `figure.handrun-stack`: biểu đồ điểm hai trục log, trục ngang "bộ nhớ (TB)" từ 1 tới 200, trục dọc "thời gian" từ 1 ms tới 100 s; đường đứt dọc "6 TB", đường đứt ngang "10 ms"; ô góc dưới trái nền nhạt "ngân sách". Năm phương pháp: "quét đầy đủ" (chấm đặc) tại ($122{,}88$ TB; $30{,}72$ s); "quét mã PQ" tại ($5{,}12$ TB; $5{,}12$ s); "IVF-PQ" tại ($5{,}2$ TB; $3{,}63$ ms); "đồ thị phân tầng" là dải gạch chéo hẹp từ $122{,}88$ tới $125{,}5$ TB, chạy dọc từ 1 ms tới 100 s, nhãn đặt bên trái dải, nhãn "phải đo"; "băm (Bài 06)" là mũi tên gạch chéo ở mép trên vùng vẽ, đi sang phải từ $122{,}88$ TB (không đặt sát trục ngang, để khỏi đọc thành khoảng 1 ms), nhãn "giữ véc-tơ gốc", "thêm 8 byte mỗi bảng", "phải đo". Ba đối tượng gần hoành độ $122{,}88$ đặt so le để không đè nhau. Mũi tên nối điểm: "quét đầy đủ" tới "quét mã PQ" nhãn "nén mã"; "quét mã PQ" tới "IVF-PQ" hai nhãn "mở 64 danh sách", "thêm 8 byte"; "quét đầy đủ" tới "đồ thị phân tầng" nhãn "đi theo cạnh". Mỗi điểm ghi số bên cạnh: "122,88 TB", "4ND byte", "4 byte mỗi số", "30,72 s"; "5,12 TB", "512 byte mỗi mã", "5,12 s"; "5,2 TB", "3,63 ms", "6,4·10⁶ mã". Lớp 1 (fragment 1) tô xám vùng bên phải đường 6 TB, nhãn "vượt 6 TB", và nhãn "khỏi đo thời gian" trên hai dải "phải đo" (bộ nhớ xét trước nên hai phương pháp này không cần đo thời gian); lớp 2 (fragment 2) tô xám vùng trên đường 10 ms, nhãn "vượt 10 ms"; lớp 3 (fragment 3) viền đậm điểm IVF-PQ, mũi tên đi lên tới đường 10 ms, nhãn "tăng nprobe", "tới 10 ms", hai nhãn "chấm thêm mã", "đo độ thu hồi". Khẳng định của hình là dòng "**Kết luận:**".
- **Fragment:** bốn bước, mỗi bước một fragment: dòng bước 1 cùng lớp 1; dòng bước 2 cùng lớp 2; dòng bước 3 cùng lớp 3; dòng "**Kết luận:**" cuối (NT-DSFA-16 c cho phép fragment ở Tổng kết).
- **Ghi chú diễn giả:** băm nhạy cảm cục bộ của Bài 06 chỉ đo các ứng viên chung thùng nhưng giữ véc-tơ gốc và cần thêm $8b$ byte mỗi véc-tơ cho $b$ bảng băm, nên nằm bên phải $122{,}88$ TB. tham số lấy từ các ví dụ: $M_{\max0}=32$, $M_{\max}=16$ cho đồ thị phân tầng; $m=512$, $k^*=256$ cho lượng tử hóa tích; $k_c=10^5$, $\mathit{nprobe}=64$ cho tệp đảo; với băm nhạy cảm cục bộ, $b$ là số nhóm, mỗi nhóm một bảng băm lưu mã định danh 8 byte mỗi véc-tơ. Bước 1 dùng cận dưới $4D\cdot N=122{,}88$ TB của riêng véc-tơ gốc; cận trên kỳ vọng $125{,}5$ TB của đồ thị phân tầng không dùng để loại. Đồ thị phân tầng và băm nhạy cảm cục bộ có thời gian phụ thuộc dữ liệu; bước 1 loại chúng trước khi phải đo. Tệp đảo cần thêm $1{,}23$ GB tâm thô; thời gian $3{,}63$ ms dựa trên giả thiết danh sách cân bằng của Mệnh đề 07.33 (b). $\mathit{nprobe}$ chọn bằng cách đo $\overline{\operatorname{recall@}10}$ trên một tập truy vấn đại diện với vài giá trị, lấy giá trị nhỏ nhất đạt ngưỡng; với đồ thị phân tầng, tham số chỉnh ở bước 3 là $ef$. Đồ thị lân cận vẫn dùng được cho bài toán 2 khi đồ thị và véc-tơ gốc nằm trên SSD và bộ nhớ trong chỉ giữ mã nén khoảng 32 byte mỗi véc-tơ (Simhadri 2023, bài 9, tr.35). Nguồn: ghi chú Bài 07, Mục 6, Tình huống 07.1; Bài 06, Thuật toán 06.23.
- **Quyết định:** thêm; gộp `s06-01` và bảng so sánh `s06-05` của bản trước (báo cáo rà mạch 6, vòng 1); vòng 2: nguồn của ba cặp số ghi trên hình, nhãn "giữ véc-tơ gốc" thay "+8b byte" (báo cáo rà mạch 6, vòng 2); vòng 3: "đạt ngưỡng" như ghi chú Mục 6; S21: mũi tên "tăng nprobe" chạm đường 10 ms, nhãn băm "thêm 8 byte mỗi bảng" ở mép trên, nhãn "4 byte mỗi số" (báo cáo rà mạch 6, vòng 3). **Số đếm:** 53 (trần 60). **note-topic-id:** `lec-07-topic-06`. **Mục tiêu:** 6.

#### `lec07-s06-02` — Bảng tổng kết

- **Mạch / bước:** 6, bảng tổng kết thuật toán: hai tính chất của hai bài toán đứng đầu (bước 4), rồi mỗi hàng kể cách chạy của một thuật toán; hình cho giới hạn nào mở thuật toán sau, thủ tục con dùng chung và nguồn thiếu hàng xóm.
- **Mục đích:** kể lại năm thuật toán theo hai bài toán: cách chạy và giới hạn dẫn tới thuật toán kế tiếp.
- **Việc của sinh viên:** đọc mỗi mũi tên của hình thành một câu: giới hạn nào, thuật toán nào sửa.
- **Loại NT30:** công thức có chú giải, quá trình (S23) và bảng.
- **Nguồn:** Tóm tắt chương; câu cuối các Mục 1–5; Thuật toán 07.2, 07.8, 07.13, 07.27, 07.32.
- **Mặt trang:**
  - công thức hiển thị: $\underbrace{\operatorname{recall@}K(q)=\frac{\lvert\tA V\cap\mathcal N_K(q)\rvert}{K}}_{(1)}\qquad\underbrace{\lvert d(q,y)-d(q,\hat y)\rvert\le d(y,\hat y)}_{(2)}$
  - `.formula-legend`: "(1) chỉ trả điểm đã đo; (2) $d(y,\hat y)$: sai số nén."
  - bảng `Thuật toán | Cách chạy`:
    - QUÉT-ĐẦY-ĐỦ | đo $N$, giữ $K$ nhỏ nhất
    - TÌM-TRÊN-TẦNG | mở $g$ gần nhất: đo láng giềng; dừng khi $g$ xa hơn cả $W$
    - TÌM-HNSW | tầng trên: tham lam, điểm dừng xuống dưới; tầng 0: chùm $ef$
    - QUÉT-MÃ-PQ | $T[j,i]$: $d^2$ đoạn $j$ của $q$ tới tâm $i$; mã cộng $\tC m$ ô
    - TÌM-IVF-PQ | chấm $\tD{\mathit{nprobe}}$ danh sách gần $q$; bảng riêng của $\tilde q_i=q-\mu_i$
- **Hình:** `chuoi-cai-tien-slide.svg` (S23): hai hàng hộp, nhãn đầu hàng "ít phép đo · (1)" và "ít byte · (2)". Một hộp "QUÉT-ĐẦY-ĐỦ" bên trái, nhãn "mốc: quét đầy đủ", rẽ hai nhánh: lên hàng trên, mũi tên nhãn "đo hết N" tới "TÌM-TRÊN-TẦNG" (nhãn "chính: đồ thị lân cận"), mũi tên nhãn "đường đi dài" tới "TÌM-HNSW" (nhãn "cải tiến: phân tầng"); xuống hàng dưới, mũi tên nhãn "12 288 byte" tới "QUÉT-MÃ-PQ" (nhãn "chính: lượng tử hóa tích"), mũi tên nhãn "chấm mọi mã" tới "TÌM-IVF-PQ" (nhãn "cải tiến: tệp đảo"). Dưới mỗi hộp một nhãn ý tưởng ("giữ ef đỉnh, khỏi kẹt" ở TÌM-TRÊN-TẦNG, "tầng thưa, cạnh dài" ở TÌM-HNSW, "mỗi đoạn một tâm" ở QUÉT-MÃ-PQ, "mã lưu phần dư" ở TÌM-IVF-PQ) và một nhãn nguồn thiếu hàng xóm ("thiếu: không" ở QUÉT-ĐẦY-ĐỦ, "thiếu: chưa đo" ở hai hộp đồ thị, "thiếu: ước lượng" ở QUÉT-MÃ-PQ, "thiếu: ô không mở" và "thiếu: ước lượng" ở TÌM-IVF-PQ). Hộp nhỏ "GIỮ-K-NHỎ-NHẤT" giữa hai hàng, nét đứt nhãn "gọi lại" tới QUÉT-ĐẦY-ĐỦ, TÌM-TRÊN-TẦNG (nhãn "với ef"), QUÉT-MÃ-PQ, TÌM-IVF-PQ; hộp nhỏ "LẬP-BẢNG-TRA · CHẤM-MÃ" dưới hàng "ít byte", nét đứt tới QUÉT-MÃ-PQ (nhãn "một lần") và TÌM-IVF-PQ (nhãn "từng danh sách"); TÌM-HNSW nối tới TÌM-TRÊN-TẦNG, nhãn "gọi mỗi tầng". Dưới TÌM-HNSW nhãn "dựng: tầng ngẫu nhiên"; dưới QUÉT-MÃ-PQ nhãn "dựng: mã hóa"; dưới TÌM-IVF-PQ nhãn "dựng: gán danh sách". Mũi tên đứt từ TÌM-HNSW xuống hàng "ít byte", nhãn "125,5 TB". Người viết deck dựng thử ở 1280 × 720; nếu hình không vừa, chuyển các nhãn "thiếu: …" sang cạnh các điểm của S21. Khẳng định của hình: mỗi mũi tên là giới hạn của hộp trước, hộp sau sửa giới hạn đó (ghi chú diễn giả đọc thành câu; dòng chú giải (1), (2) nói hai tính chất mà các hộp dựa vào).
- **Ghi chú diễn giả:** (1) là Mệnh đề 07.4, tính chất của bài toán ít phép đo: chỉ điểm đã đo mới được trả. (2) là Mệnh đề 07.20, tính chất của bài toán ít byte: thay điểm bằng điểm tái dựng làm sai khoảng cách không quá sai số nén. Mỗi mũi tên của hình là một giới hạn, đọc thành câu: giới hạn của hộp trước, hộp sau sửa nó. $W$ là chùm $ef$ đỉnh tốt nhất đã đo; "mở" một đỉnh là đo các láng giềng của nó; một danh sách gồm các điểm có cùng tâm thô gần nhất, mã của nó lưu phần dư, nên mỗi danh sách cần bảng của truy vấn dư $\tilde q_i=q-\mu_i$. Quét đầy đủ trả đúng tập hàng xóm nhưng đo cả $N$ véc-tơ, $30{,}72$ s. Tìm kiếm chùm chỉ đo đỉnh gặp trên đồ thị lân cận và giữ $ef$ đỉnh tốt nhất đã đo, nhưng tập đã đo chỉ lớn dần theo cạnh: mười hai điểm trên đường thẳng cần 6 bước. Đồ thị phân tầng đặt cạnh dài vào các tầng thưa, nhưng giữ véc-tơ gốc, tối đa khoảng $125{,}5$ TB. Quét mã PQ thay mỗi véc-tơ bằng mã 512 byte, nhưng vẫn chấm mọi mã, $5{,}12$ s. Tệp đảo trên phần dư chỉ chấm $\mathit{nprobe}$ danh sách, khoảng $3{,}63$ ms với danh sách cân bằng. Thuật toán chính đi đủ vòng, cải tiến đi vòng rút gọn. Nguồn: ghi chú Bài 07, câu cuối Mục 1–5, Tóm tắt chương.
- **Quyết định:** thêm; tên phương pháp thống nhất "đồ thị phân tầng (HNSW)" và "tệp đảo trên phần dư (IVF-PQ)" trên mọi trang của mạch; vòng 2: hai tính chất từ `s06-03` lên đầu trang (bước 4 trước cách chạy), câu dẫn bỏ, ô "Cách chạy" giải nghĩa $W$, "mở", danh sách; S23 thêm tên phương pháp, nguồn thiếu, GIỮ-K-NHỎ-NHẤT, thủ tục dựng (báo cáo rà mạch 6, vòng 2); vòng 3: S23 một hộp QUÉT-ĐẦY-ĐỦ rẽ hai nhánh, nhãn hàng "· (1)", "· (2)", nhãn vai trò gộp tên phương pháp, nhãn ý tưởng mỗi hộp, hộp LẬP-BẢNG-TRA · CHẤM-MÃ, "dựng: tầng ngẫu nhiên", "dựng: gán danh sách" (báo cáo rà mạch 6, vòng 3). **Số đếm:** 59 (trần 60). **note-topic-id:** `lec-07-topic-09`. **Mục tiêu:** 2–5.

#### `lec07-s06-03` — Bảng tổng kết (tiếp)

- **Mạch / bước:** 6, bảng tổng kết bảo đảm (bước 8): bảo đảm và giả thiết của từng thuật toán.
- **Mục đích:** nối bảo đảm của mỗi thuật toán với tính chất của bài toán nó giải và với giả thiết không được bỏ.
- **Việc của sinh viên:** chỉ ra giả thiết nào phải kiểm khi đo (danh sách cân bằng).
- **Loại NT30:** bảng.
- **Nguồn:** Mệnh đề 07.3, 07.4, 07.9, 07.20, 07.28, 07.31, 07.33, Hệ quả 07.14.
- **Mặt trang:**
  - bảng `Thuật toán | Bảo đảm | Giả thiết không được bỏ`:
    - QUÉT-ĐẦY-ĐỦ | trả đúng $\mathcal N_K(q)$ | khoảng cách đúng
    - TÌM-TRÊN-TẦNG | tốt nhất trong tập đã đo | $G$ hữu hạn
    - TÌM-HNSW | tốt nhất trong tập đo ở tầng 0 | $v_0\in Y_L$, $ef\ge K$
    - QUÉT-MÃ-PQ | sai lệch ≤ sai số nén | bình phương tách theo đoạn
    - TÌM-IVF-PQ | như QUÉT-MÃ-PQ, trên danh sách mở | truy vấn dư riêng; chi phí: danh sách cân bằng
- **Ghi chú diễn giả:** $v_0$ là điểm vào, ở tầng cao nhất $L$. hai cột dựa trên hai tính chất ở trang trước: bài toán ít phép đo là chọn tập đo nhỏ mà chứa phần lớn hàng xóm; bài toán ít byte là chọn tập điểm tái dựng nhỏ mà sai số nhỏ. Hai thuật toán đồ thị trả tốt nhất trong tập đã đo (Mệnh đề 07.9, Hệ quả 07.14), không bảo đảm tập đó chứa hàng xóm đúng. Đồ thị phân tầng bảo đảm theo Hệ quả 07.14; quét mã PQ trả đúng theo khoảng cách ước lượng, và trùng $\mathcal N_K(q)$ khi khe giữa hạng $K$ và $K+1$ lớn hơn $2\varepsilon$. Bảng tra đúng vì bình phương chuẩn Euclid là tổng theo đoạn; với độ đo khác, công thức không còn đúng. Tệp đảo dùng truy vấn dư của chính danh sách được mở (Mệnh đề 07.31). Giả thiết danh sách cân bằng của chi phí tệp đảo được kiểm ở Tình huống 07.2. Nguồn: ghi chú Bài 07, các mệnh đề nêu trên.
- **Quyết định:** thêm; vòng 2: hai công thức lên `s06-02`; ô bảo đảm "tốt nhất trong tập đã đo"; giả thiết chi phí "danh sách cân bằng" của TÌM-IVF-PQ dẫn sang `s06-05` (báo cáo rà mạch 6, vòng 2); vòng 3: nghĩa của $v_0$ ở ghi chú diễn giả (trang ở trần 60) (báo cáo rà mạch 6, vòng 3). **Số đếm:** 60 (trần 60). **note-topic-id:** `lec-07-topic-09`. **Mục tiêu:** 1–5.

#### `lec07-s06-04` — Tổng kết: bất biến và chi phí

- **Mạch / bước:** 6, bất biến, cách giữ và chi phí theo trường hợp của năm thuật toán.
- **Mục đích:** thấy các thuật toán quét dùng chung bất biến của heap $K$ phần tử, và chi phí nào phụ thuộc dữ liệu.
- **Việc của sinh viên:** chỉ ra thuật toán có chi phí như nhau ở mọi trường hợp.
- **Loại NT30:** bảng.
- **Nguồn:** Mệnh đề 07.3, 07.9, Hệ quả 07.14, Mệnh đề 07.28, 07.33; khối "Chi phí" của các thuật toán.
- **Mặt trang:**
  - bảng `Thuật toán | Bất biến | Chi phí theo trường hợp`:
    - QUÉT-ĐẦY-ĐỦ, QUÉT-MÃ-PQ | $H$: $K$ cặp nhỏ nhất trong số đã đo; chèn khi chưa đủ, thay gốc khi nhỏ hơn | $ND$; $k^*D+\tC mN$: mọi $q$
    - TÌM-IVF-PQ | như trên, trên danh sách mở | $k_cD+\tD{\mathit{nprobe}}\,k^*D+\tC m\,\tA{n_c}$; cân bằng: $\tA{n_c}=\tD{\mathit{nprobe}}N/k_c$, nhỏ nhất
    - TÌM-TRÊN-TẦNG | $W$: $ef$ đỉnh tốt nhất của $\tA V$ | $1+\lvert G[ep]\rvert$ … $\lvert Y\rvert$; trung bình phải đo
    - TÌM-HNSW | điểm vào tầng $h$ thuộc tầng $h$ | $L+1$ lời gọi; đường thẳng: tầng trên $\le4\log_2N$
- **Ghi chú diễn giả:** $W$ được giữ như $H$, bằng GIỮ-K-NHỎ-NHẤT. cột giữa là lý do thuật toán trả đúng; $L$ là tầng cao nhất, $ef$ là bề rộng chùm. Bộ nhớ của năm phương pháp ở hình bộ nhớ – thời gian của trang chọn chỉ mục. Cột "cân bằng" của TÌM-IVF-PQ là trường hợp tốt nhất của $n_c$; dữ liệu thật ở trang kế. QUÉT-ĐẦY-ĐỦ, QUÉT-MÃ-PQ, TÌM-IVF-PQ và CHỌN-DANH-SÁCH gọi GIỮ-K-NHỎ-NHẤT, nên cùng bất biến: sau mỗi lượt, heap giữ các cặp nhỏ nhất đã gặp; TÌM-TRÊN-TẦNG gọi cùng thủ tục với $ef$ thay cho $K$, và đỉnh rời $W$ không quay lại. Chi phí của hai thuật toán quét không phụ thuộc dữ liệu: $ND$ phép nhân cộng, hay $k^*D+mN$ lần tra, cộng tối đa $O(N\log K)$ thao tác heap. Với TÌM-IVF-PQ, chi phí là $k_cD+\mathit{nprobe}\cdot k^*D+m\,n_c$ với $n_c=\sum_{i\in P}\lvert L_i\rvert$; danh sách cân bằng cho $n_c=\mathit{nprobe}\cdot N/k_c$, danh sách lệch cho $n_c$ lớn hơn. Hai thuật toán đồ thị có chi phí phụ thuộc đồ thị: trên đường thẳng một tầng, có truy vấn cần $\Theta(N)$ phép đo; trên mười hai điểm, ba tầng đo $3+4+5=12$ lần, nhiều hơn 9 của một tầng; trường hợp trung bình phải đo trên tập truy vấn. Nguồn: ghi chú Bài 07, Mệnh đề 07.3, 07.9, Hệ quả 07.14, Nhận xét 07.17, Mệnh đề 07.28, 07.33.
- **Quyết định:** thêm; vòng 2: cột chi phí theo trường hợp; TÌM-IVF-PQ đủ ba số hạng; $W$ "giữ như $H$"; "12, hơn 9 của một tầng" (báo cáo rà mạch 6, vòng 2); vòng 2: hàng TÌM-HNSW nêu cận $4\log_2N$ thay số của mười hai điểm (báo cáo rà toàn bài, vòng 2); vòng 3: bất biến $H$ "trong số đã đo"; chi phí cân bằng là nhỏ nhất (Cauchy–Schwarz ở `s06-05`); "giữ như $H$" vào ghi chú diễn giả (báo cáo rà mạch 6, vòng 3). **Số đếm:** 60 (trần 60). **note-topic-id:** `lec-07-topic-09`. **Mục tiêu:** 2–5.

#### `lec07-s06-05` — Tổng kết: giả thiết cân bằng khi đo

- **Mạch / bước:** 6, trường hợp trung bình của chi phí tệp đảo: kiểm giả thiết danh sách cân bằng trên dữ liệu tổng hợp (Tình huống 07.2).
- **Mục đích:** thấy công thức cân bằng dự đoán thiếu khi danh sách lệch, và vì sao danh sách lớn được mở thường hơn.
- **Việc của sinh viên:** đọc trên hình dự đoán và số đo, rồi nói phần nào của Mệnh đề 07.33 còn dùng được.
- **Loại NT30:** so sánh (S24) và công thức có chú giải.
- **Nguồn:** Tình huống 07.2.
- **Mặt trang:**
  - "**Mô hình:** sổ thực hành, $N=10^4$, $k_c=4096$, $\tD{\mathit{nprobe}}=13$; truy vấn cùng phân phối kho."
  - công thức hiển thị: $\sum_i\underbrace{\frac{\lvert L_i\rvert}{N}}_{(1)}\,\underbrace{\lvert L_i\rvert}_{(2)}\ \ge\ \underbrace{\frac{N}{k_c}}_{(3)}$
  - `.formula-legend`: "(1) xác suất truy vấn rơi vào $L_i$; (2) cỡ danh sách; (3) bằng khi mọi $L_i$ cùng cỡ (Cauchy–Schwarz)."
  - "Danh sách lớn bị mở thường hơn."
  - "**Kết luận:** tính đúng vẫn giữ; chi phí cần cỡ danh sách đo được."
- **Hình:** `danh-sach-lech-slide.svg` (S24), hai khung cột, trục dọc log. Khung trái, nhãn "cỡ danh sách": cột "trung bình" $2{,}44$ và cột "được mở" $8{,}15$, nhãn "gấp 3,34". Khung phải, nhãn "khoảng cách mỗi truy vấn": cột "dự đoán" $31{,}74$, cột "đo được" $106$; mũi tên "×13" từ khung trái sang khung phải, đi từ $2{,}44$ tới $31{,}74$ và từ $8{,}15$ tới 106; dưới cột $2{,}44$ nhãn "N/k_c", dưới cột $8{,}15$ nhãn "106/13"; Cột "đo được" và "được mở" viền đậm.
- **Ghi chú diễn giả:** Tâm thô học trên tập khác kho, nên các danh sách lệch. Mỗi truy vấn tốn 4096 khoảng cách chọn danh sách cộng 106 khoảng cách chấm mã, tổng 4 202, chỉ ít hơn $10\,000$ của quét đầy đủ 2,38 lần, chủ yếu vì $k_c=4096$ gần cỡ $N$. số đo là trung bình 106 khoảng cách tới véc-tơ kho mỗi truy vấn (Liberty và Douze 2023, sổ thực hành, ô 2, 6–7, 35–38). Công thức cân bằng cho $13\cdot10^4/4096\approx31{,}74$; mỗi danh sách được mở chứa trung bình $106/13\approx8{,}15$ véc-tơ, gấp khoảng $3{,}34$ lần $N/k_c\approx2{,}44$. Nếu truy vấn rơi vào $L_i$ với xác suất $\lvert L_i\rvert/N$, kỳ vọng cỡ danh sách chứa truy vấn là $\sum_i\lvert L_i\rvert^2/N$, không nhỏ hơn $N/k_c$ theo bất đẳng thức Cauchy–Schwarz, bằng nhau khi và chỉ khi mọi danh sách cùng cỡ. Cộng 4096 khoảng cách chọn danh sách, mỗi truy vấn tốn $4\,202$ khoảng cách, ít hơn quét đầy đủ chỉ $2{,}38$ lần. Đây là trường hợp trung bình của chi phí tệp đảo trên trang trước. Nguồn: ghi chú Bài 07, Tình huống 07.2.
- **Quyết định:** thêm; thay bảng so sánh năm phương pháp của bản trước (đã gộp vào `s06-01`); Tình huống 07.2 rời câu tự kiểm tra 1 của `s06-07` (báo cáo rà mạch 6, vòng 1); vòng 2: (3) với điều kiện dấu bằng, mũi tên "×13" nối hai khung, kết luận không dẫn số hiệu mục (báo cáo rà mạch 6, vòng 2); vòng 3: tiêu đề bỏ "dữ liệu thật" (dữ liệu tổng hợp); Mô hình nêu giả thiết của (1) "truy vấn cùng phân phối kho", "tâm thô học trên tập khác kho" vào ghi chú diễn giả; S24 bỏ cột chồng và cột quét đầy đủ (hai nguyên nhân khác nhau), số vào ghi chú diễn giả (báo cáo rà mạch 6, toàn bài, vòng 3). **Số đếm:** 55 (trần 60). **note-topic-id:** `lec-07-topic-08`. **Mục tiêu:** 5, 6.

#### `lec07-s06-06` — Tổng kết: bài tập tổng hợp

- **Mạch / bước:** 6, bài tập tổng hợp có fragment (NT-DSFA-16 c cho phép ở Tổng kết).
- **Mục đích:** chọn số đoạn cho ngân sách bộ nhớ nhỏ hơn và tính lại thời gian bằng công thức chi phí của mạch 5.
- **Việc của sinh viên:** giải bất phương trình, chọn ước lớn nhất không vượt cận, thay số vào ba số hạng.
- **Loại NT30:** công thức (các dòng tính).
- **Nguồn:** Bài tập 07.11 và lời giải.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 07.11):** $N=10^{10}$, $D=3072$, $k^*=256$, $k_c=10^5$, $\tD{\mathit{nprobe}}=64$, mã định danh 8 byte."
  - "(a) $\tC m$ lớn nhất, ước của $D$, vừa 3 TB?"
  - "(b) Dung lượng, thời gian?"
  - fragment 1: "$(\tC m+8)\cdot10^{10}\le3\cdot10^{12}$: $\tC m\le292$, chọn $\tC m=256$."
  - fragment 2: "Dung lượng $(256+8)\cdot10^{10}=2{,}64$ TB."
  - fragment 3: công thức hiển thị $\underbrace{10^5\cdot3072}_{(1)\ k_cD}+\underbrace{64\cdot256\cdot3072}_{(2)\ \tD{\mathit{nprobe}}\,k^*D}+\underbrace{256\cdot\underbrace{64\cdot10^{10}/10^5}_{\tA{n_c}}}_{(3)\ \tC m\,\tA{n_c}}\approx2{,}0\cdot10^9$
  - fragment 3: `.formula-legend` "(1) chọn danh sách; (2) lập bảng; (3) chấm mã."
  - fragment 4: "$2{,}0\cdot10^9/10^{12}\ \mathrm s\approx2{,}0$ ms khi cân bằng; độ thu hồi phải đo lại."
- **Hình:** `uoc-3072-slide.svg` (S25), hiện cùng fragment 1: trục số với các ước 192, 256, 384, 512 của 3072; vạch nét đứt tại 292, nhãn "cận 292"; ô 256 viền đậm, nhãn "12 chiều", "256 tâm"; ô 384, 512 nét mờ, nhãn "vượt".
- **Fragment:** bốn dòng lời giải theo thứ tự; hình S25 hiện cùng fragment 1; công thức và chú giải cùng fragment 3.
- **Ghi chú diễn giả:** $m$ phải là ước của $D$ vì $m$ đoạn có cùng số chiều $D/m$. Mỗi phần tử danh sách chiếm $m+8$ byte; ước của $3072=2^{10}\cdot3$ có dạng $2^a$ hoặc $3\cdot2^a$, quanh 292 là 256 và 384, nên $m=256$, mỗi đoạn 12 chiều. Số hạng (1) và (2) không phụ thuộc $m$: $3{,}072\cdot10^8$ và $5{,}03\cdot10^7$; số hạng (3) là $256\cdot6{,}4\cdot10^6\approx1{,}638\cdot10^9$, bằng một nửa của kho mạch 5 vì $m$ giảm một nửa. Với $10^{12}$ phép tính mỗi giây, $2{,}0\cdot10^9$ phép tính là khoảng $2{,}0$ ms. Mỗi đoạn 12 chiều chỉ có 256 tâm, nên sai số tái dựng lớn hơn và độ thu hồi phải đo lại. Nguồn: ghi chú Bài 07, Bài tập 07.11.
- **Quyết định:** thêm; bài tổng hợp là Bài tập 07.11 (mục 12); câu (a) ghi "ước lớn nhất không vượt 292", ba số hạng có chú giải (báo cáo rà mạch 6, vòng 1); vòng 2: đề nêu $N$, $D$; $\tA{n_c}$ lồng trong số hạng (3), chú giải ghi ký hiệu để phân biệt hai số 256; dòng chia $10^{12}$ (báo cáo rà mạch 6, vòng 2); vòng 3: ký hiệu của ba số hạng vào chỉ số dưới của `\underbrace`; fragment 4 nêu "khi cân bằng" (báo cáo rà mạch 6, vòng 3). **Số đếm:** 59 (trần 60). **note-topic-id:** `lec-07-topic-06`. **Mục tiêu:** 6.

#### `lec07-s06-07` — Câu hỏi tự kiểm tra

- **Mạch / bước:** 6, câu hỏi tự kiểm tra (lời giải trong ghi chú diễn giả).
- **Mục đích:** ba câu ngắn nối các kết quả của bài với một tình huống thật.
- **Việc của sinh viên:** trả lời và nêu kết quả đã dùng.
- **Loại NT30:** chữ (danh sách câu hỏi).
- **Nguồn:** câu hỏi tự kiểm tra Mục 6; câu hỏi ôn cuối chương 2.
- **Mặt trang:**
  - "**Câu hỏi:**"
  - danh sách đánh số:
    - "Hai cấu hình cùng $3{,}63$ ms đếm được: vì sao độ thu hồi có thể khác?"
    - "200 TB, 10 ms: phương pháp nào vừa bộ nhớ?"
    - "Đồ thị bảy đỉnh, từ $\mathrm e$: vì sao $ef=2$ không tới $\mathrm z$?"
- **Ghi chú diễn giả:** lời giải. Câu 1: mô hình chỉ đếm phép tính; nguồn thiếu hàng xóm ở hình chuỗi cải tiến là "ô không mở" và "ước lượng"; độ thu hồi phụ thuộc hàng xóm thật nằm trong danh sách nào và sai số tái dựng trên dữ liệu cụ thể (Mệnh đề 07.33 (a)). Câu 2: cả năm phương pháp vừa 200 TB (băm nhạy cảm cục bộ khi $b\le964$); quét đầy đủ ($30{,}72$ s) và quét mã PQ ($5{,}12$ s) vượt 10 ms; với băm nhạy cảm cục bộ, đồ thị phân tầng và tệp đảo, cần đo độ thu hồi và thời gian thực trên cùng tập truy vấn (trên hình bộ nhớ – thời gian, đường 6 TB dời sang 200 TB); với đồ thị phân tầng, tham số chỉnh là $ef$. Câu 3: với $ef=2$, lượt 2 đẩy $\mathrm s$ khỏi $W$; lượt 4 có $f=\mathrm a{:}7\prec g=\mathrm s{:}8$ nên dừng ở *kiểm dừng*; với $ef=3$, $\mathrm s=f$ được mở rộng và dẫn tới $\mathrm t,\mathrm u,\mathrm z$ (Mệnh đề 07.9). Nguồn: ghi chú Bài 07, Mục 6, Câu hỏi ôn cuối chương.
- **Quyết định:** thêm. **Số đếm:** 40 (trần 40). **note-topic-id:** `lec-07-topic-08`. **Mục tiêu:** 2, 5, 6.

#### `lec07-s06-08` — Tài liệu tham khảo

- **Mạch / bước:** 6, nguồn, ghi công MMDS, bảng bài tập về nhà (NT-DSFA-10, BT-DSFA-11; gộp như Bài 13 v6b), liên kết ghi chú và bài sau; trang cuối của mạch Tổng kết.
- **Mặt trang:**
  - danh sách:
    - "Malkov, Yashunin 2020 (HNSW); Jégou, Douze, Schmid 2011 (PQ)."
    - "Princeton COS 597A (2023); CLRS ấn bản 4; MMDS, mmds.org."
  - bảng `Mục tiêu | Bài tập` (bài về nhà trước, bài trên lớp sau):
    - 1 | 07.1, 07.2, 07.19; 07.16 (trên lớp)
    - 2 | 07.4; 07.3 (trên lớp)
    - 3 | 07.6; 07.5 (trên lớp)
    - 4 | 07.7, 07.18; 07.8, 07.12, 07.14, 07.15 (trên lớp)
    - 5 | 07.9, 07.17, 07.19; 07.10, 07.13, 07.16 (trên lớp)
    - 6 | 07.17; 07.11, 07.13, 07.15, 07.16 (trên lớp)
  - hai liên kết: "Ghi chú bài giảng · Bài tập" (`material-viewer.html?doc=materials/lec-07/lecture-note.md&deck=lecture-07-chi-muc-hang-xom-gan-dung.html` và `material-viewer.html?doc=materials/lec-07/exercises.md&deck=lecture-07-chi-muc-hang-xom-gan-dung.html`)
  - "Bài 08: Dòng dữ liệu: mô hình, lấy mẫu và lọc."
- **Ghi chú diễn giả:** tên đầy đủ: Malkov và Yashunin, *Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs*, IEEE TPAMI 42(4), 2020; Jégou, Douze và Schmid, *Product Quantization for Nearest Neighbor Search*, IEEE TPAMI 33(1), 2011; Princeton COS 597A *Vector Search*, bài 8 *Quantization* và sổ thực hành, bài 9 *Graph indexes*. Đường dẫn đầy đủ của tài liệu hệ thống nằm trong mục tài liệu tham khảo của ghi chú. Stanford BIODS 271/CS 277, bài 12, tr.17 là nguồn của kho mười tỷ véc-tơ. Tài liệu hệ thống: Faiss wiki, hnswlib, pgvector, Milvus, truy cập 2026-12-23. Bài tập 07.1–07.11 nằm ở cuối các mục của ghi chú, 07.12–07.19 trong tệp bài tập; mục tiêu theo bảng "Mục tiêu và bài tập" của tệp bài tập. Trên lớp chỉ giải các câu tính được của 07.12–07.16; 07.12 (c), 07.14 (c), 07.15 (c), 07.16 (d) chạy sổ thực hành ở nhà; 07.17–07.19 chạy gói mã `materials/lec-07/code/` (Python 3.10 trở lên, chỉ thư viện chuẩn; `python3 check_practice.py` kiểm mọi con số của ghi chú). Bài 08 theo thứ tự trong `sources/source.md`. Nguồn: ghi chú Bài 07, "Hướng dẫn đọc thêm và tài liệu tham khảo".
- **Quyết định:** thêm. **Số đếm:** 52 (trần 60). **note-topic-id:** `lec-07-topic-11`. **Mục tiêu:** 1–6 (bảng bài tập).

### Mạch 7 — Bài tập trên lớp

Phần dọc 60 phút sau Tổng kết. Mỗi bài có trang đề (cùng tiêu đề) và trang lời giải; trang đề ghi số bài và ô hoặc trang nguồn; câu "(làm ở nhà)" chỉ nêu ở ghi chú diễn giả của trang đề và của `s06-08` (bảng bài tập về nhà). Quy ước sổ thực hành (ô đánh số từ 0; `xt`, `xb`, `xq`; `nok/100`) nằm trên trang đề của bài đầu tiên dùng nó.

#### `lec07-s07-00` — Bài tập trên lớp

- **Vị trí:** điểm vào mạch 7, `section.strand-title`, `id="mach-7"`.
- **Mặt trang:**
  - số "7."; tên mạch
  - keys: "cỡ mã lượng tử hóa tích · tái dựng từ mã · số đoạn và sai số nén · số tâm thô tối ưu · số danh sách mở và độ thu hồi"
- **Ghi chú diễn giả:** năm bài trên dữ liệu tổng hợp 64 chiều của sổ thực hành `class-08-runbook-for-students.ipynb` (Princeton COS 597A *Vector Search*, bài 8 *Quantization*, Liberty và Douze 2023) dùng Mệnh đề 07.24, 07.31, 07.33 và Định nghĩa 07.23. Ý cốt lõi: dự đoán số bằng công thức của mạch 4, 5; câu cần chạy sổ làm ở nhà. Thứ tự theo mục của ghi chú: 07.12, 07.14, 07.15 về lượng tử hóa tích, rồi 07.13, 07.16 về tệp đảo. Mục tiêu 2 và 3 được luyện bằng Bài tập 07.3, 07.5 trên trang và 07.4, 07.6 ở nhà. Nguồn: `exercises.md`, Bài tập 07.12–07.16.
- **Quyết định:** vòng 3: bỏ dòng dẫn, ý cốt lõi vào ghi chú diễn giả; từ khóa là kiến thức sinh viên nắm được sau mạch, theo thuật ngữ ghi chú, không số hay đối tượng của ví dụ (NT-DSFA-17). **Số đếm:** không tính (trang tiêu đề mạch). **note-topic-id:** `lec-07-topic-10`. **Mục tiêu:** 1, 4, 5, 6.

#### `lec07-s07-01` — Bài tập: cỡ mã PQ trên dữ liệu tổng hợp

- **Mạch / bước:** 7, đề Bài tập 07.12 (a)(b).
- **Mục đích:** dự đoán cỡ mã và cỡ bộ mã từ tham số; so PQ với VQ.
- **Việc của sinh viên:** áp Mệnh đề 07.24 (b) và Định nghĩa 07.21.
- **Loại NT30:** cấu trúc (S22).
- **Nguồn:** `exercises.md`, Bài tập 07.12; sổ, ô 2, 82–95, ô 6–9.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 07.12; sổ thực hành, ô 82–95):** `ProductQuantizer(d, 4, 8)`: $\tC m=4$, 8 bit, $k^*=256$; mỗi đoạn lưu chỉ số tâm con gần nhất."
  - "(a) Dự đoán `pq.code_size`, `pq_centroids.shape`, `xb_codes.shape`."
  - "(b) So với VQ 4096 tâm (ô 6–9): độ dài mã, số điểm tái dựng, cỡ bộ mã."
  - "**Quy ước:** ô đếm từ 0; `d` $=64$."
- **Hình:** `thuc-hanh-du-lieu-slide.svg` (S22): ba khối "xt: $10^6$", "xb: $10^4$", "xq: 100", nhãn chung "64 chiều", "ô 2"; mũi tên "học" từ `xt` tới khối "bộ mã", mũi tên "mã hóa" từ `xb`, mũi tên "tìm" từ `xq`; khối "gt" nhãn "hàng xóm đúng", "ô 21".
- **Ghi chú diễn giả:** ô 2 tạo dữ liệu tổng hợp: `xt` $10^6$ véc-tơ huấn luyện, kho `xb` $N=10^4$, `xq` 100 truy vấn, cùng phân phối; ô 21 tính `gt`, chỉ số 10 hàng xóm đúng. Ô 85 học, ô 86 tính mã, ô 87 giải mã, ô 88 in MSE; ô 92 lấy bộ mã con với bố cục (số đoạn, số tâm mỗi đoạn, số chiều mỗi đoạn) theo ô 94. Câu (c) chạy sổ ở nhà. Nguồn: `exercises.md`, Bài tập 07.12.
- **Quyết định:** thêm; vòng 3: `d` trên mặt trang (báo cáo rà mạch 7, vòng 3). **Số đếm:** 58 (trần 60). **note-topic-id:** `lec-07-topic-10`. **Mục tiêu:** 4.

#### `lec07-s07-02` — Bài tập: cỡ mã PQ trên dữ liệu tổng hợp

- **Mạch / bước:** 7, lời giải Bài tập 07.12 (a).
- **Loại NT30:** cấu trúc (S26) và bảng.
- **Nguồn:** lời giải Bài tập 07.12 (a).
- **Mặt trang:**
  - "**Lời giải:** (a)"
  - bảng `Thuộc tính | Giá trị | Cách tính`: `code_size` | 4 byte | $4\cdot8/8$; `pq_centroids.shape` | $(4,256,16)$ | $(\tC m,k^*,D/\tC m)$; `xb_codes.shape` | $(10\,000,4)$ | $N$ hàng, `code_size` cột
  - "Mỗi véc-tơ bốn byte, mỗi byte chọn một tâm con 16 chiều."
- **Hình:** `pq-ba-mang-slide.svg` (S26): trái, véc-tơ 64 ô chia bốn khối 16 ô, nhãn "đoạn 1"…"đoạn 4"; giữa, bốn bảng chồng nhau, mỗi bảng 256 hàng × 16 cột, nhãn "(4, 256, 16)", "bộ mã con"; phải, lưới $10\,000\times4$ ô byte, nhãn "(10 000, 4)", "4 byte"; mũi tên từ một ô byte của lưới tới một hàng của bảng cùng đoạn, nhãn "chỉ số"; dưới véc-tơ 64 ô nhãn "256 byte", trên mũi tên từ véc-tơ tới lưới nhãn "nén 64 lần".
- **Ghi chú diễn giả:** `code_size` $=4\cdot8/8=4$ byte; `pq_centroids.shape` $=(m,k^*,D/m)$; phần tử `xb_codes[i, j]` là chỉ số tâm con của đoạn thứ $j+1$ của véc-tơ $i$, nên `xb_codes.shape` $=(N,\texttt{code\_size})$. Kiểm tra: kho mã chiếm $10^4\cdot4=40\,000$ byte, bằng `code_size` nhân $N$ (khối Chi phí của Thuật toán 07.27). Nguồn: `exercises.md`, lời giải Bài tập 07.12 (a).
- **Quyết định:** thêm; vòng 2: nhãn "256 byte", "nén 64 lần" trên S26 (báo cáo rà mạch 7, vòng 2); tách lời giải 07.12 thành hai trang, dùng trang recitation thứ 14 (báo cáo rà mạch 7, vòng 1). **Số đếm:** 28 (trần 30). **note-topic-id:** `lec-07-topic-10`. **Mục tiêu:** 4.

#### `lec07-s07-03` — Bài tập: cỡ mã PQ trên dữ liệu tổng hợp

- **Mạch / bước:** 7, lời giải Bài tập 07.12 (b).
- **Loại NT30:** bảng.
- **Nguồn:** lời giải Bài tập 07.12 (b).
- **Mặt trang:**
  - "**Lời giải:** (b)"
  - bảng `Cách | Mã | Điểm tái dựng | Số thực bộ mã`: PQ $4\times8$ | $4\cdot8=32$ bit | $256^4=2^{32}$ | $256\cdot64=16\,384$; VQ 4096 tâm | $\log_24096=12$ bit | $4096$ | $4096\cdot64=262\,144$
  - "PQ: gấp $2^{20}$ điểm tái dựng, bộ mã nhỏ hơn 16 lần."
  - "Mã dài khác nhau: chưa so được ở cùng số bit."
- **Ghi chú diễn giả:** PQ có $256^4=2^{32}$ điểm tái dựng theo Mệnh đề 07.24 (a) và bộ mã con $k^*D=256\cdot64$ số theo Mệnh đề 07.24 (b); VQ 4096 tâm có mã $\log_24096=12$ bit và bộ mã $4096\cdot64$ số (Định nghĩa 07.21). PQ dùng mã dài gần gấp ba. Kiểm tra: $2^{32}/2^{12}=2^{20}$ và $16\,384\cdot16=262\,144$. Câu (c) chạy ô 83–95 ở nhà, đối chiếu MSE của ô 88 và ô 9 với nhận định của ô 89. Nguồn: `exercises.md`, lời giải Bài tập 07.12 (b).
- **Quyết định:** thêm. **Số đếm:** 40 (trần 40). **note-topic-id:** `lec-07-topic-10`. **Mục tiêu:** 4.

#### `lec07-s07-04` — Bài tập: tái dựng `xb[123]` (đếm từ 0)

- **Mạch / bước:** 7, đề Bài tập 07.14 (a)(b).
- **Mục đích:** nêu phép tái dựng PQ bằng ghép tâm con.
- **Việc của sinh viên:** nêu đoạn $j$ lấy hàng nào của bộ mã con và ghép theo thứ tự nào; giải thích phép so chính xác.
- **Loại NT30:** chữ (đề); tên định danh của sổ viết trong dòng, không có khối mã.
- **Nguồn:** `exercises.md`, Bài tập 07.14; sổ, ô 83–97.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 07.14; sổ thực hành, ô 96–97):** PQ của Bài tập 07.12."
  - "`pq_centroids[j-1, i]`: tâm con $c_{j,i}$; `xb_codes[123, j-1]`: chỉ số tâm con của đoạn $j$."
  - "(a) `xb123_recons` (ô 96), không gọi `decode`: đoạn $j$ lấy tâm con nào, ghép thế nào?"
  - "(b) Ô 97 so chính xác `xb123_recons` với kết quả `decode`: vì sao in `True`?"
- **Ghi chú diễn giả:** ô 97 so `pq_reconstruction[123]` với `xb123_recons` bằng `==`. ô 96 là `xb123_recons = …`, vế phải để trống; ô 97 là `np.all(pq_reconstruction[123] == xb123_recons)`. Ô 87 giải mã `pq_reconstruction = pq.decode(xb_codes)`; biến `j` của mã đếm từ 0. Câu (c) chạy ô 83–97 ở nhà. Nguồn: `exercises.md`, Bài tập 07.14.
- **Quyết định:** thêm; vòng 2: đoạn đếm từ 1 thống nhất với `s07-05`; hàng 123 đếm từ 0; loại NT30 "chữ" (báo cáo rà mạch 7, vòng 2); vòng 3: "đếm từ 0" vào tiêu đề; câu (b) nói ô 97 so gì, theo `exercises.md` (báo cáo rà mạch 7, vòng 3). **Số đếm:** 60 (trần 60). **note-topic-id:** `lec-07-topic-10`. **Mục tiêu:** 4.

#### `lec07-s07-05` — Bài tập: tái dựng `xb[123]` (đếm từ 0)

- **Mạch / bước:** 7, lời giải Bài tập 07.14 (a)(b).
- **Loại NT30:** quá trình (S29).
- **Nguồn:** lời giải Bài tập 07.14.
- **Mặt trang:**
  - "**Lời giải:** (a)"
  - công thức hiển thị: $\hat y_{123}=\big(c_{1,i_1}\,|\,c_{2,i_2}\,|\,c_{3,i_3}\,|\,c_{4,i_4}\big),\qquad c_{j,i}=\texttt{pq\_centroids[j-1, i]},\qquad i_j=\texttt{xb\_codes[123, j-1]}$
  - "Bốn chỉ số chọn bốn hàng, ghép thành 64 tọa độ."
  - "(b) `decode` chép nguyên tâm con, không phép tính nào: hai mảng trùng mọi tọa độ."
- **Hình:** `pq-tai-dung-slide.svg` (S29), cùng bố cục S26: hàng 123 của lưới mã viền đậm, nhãn "hàng 123"; bốn ô $i_1$…$i_4$ có mũi tên tới một hàng của mỗi bộ mã con; bốn hàng được chọn ghép thành dải 64 ô, nhãn "ŷ₁₂₃", "ghép"; dưới dải, bốn khối nhãn "0–15", "16–31", "32–47", "48–63"; mỗi bộ mã con ghi chỉ số trục đầu "[0]", "[1]", "[2]", "[3]" cạnh nhãn "đoạn 1"…"đoạn 4"; ô byte đầu của hàng 123 ghi "[123, 0]"; dưới dải "ŷ₁₂₃" một dải mờ cùng cỡ nhãn "xb[123]", nối bằng ngoặc nét đứt nhãn "khác ŷ₁₂₃".
- **Ghi chú diễn giả:** $c_{j,i}$ là `pq_centroids[j-1, i]`. Một dòng NumPy viết vế phải: `np.hstack([pq_centroids[j, xb_codes[123, j]] for j in range(pq.M)])`. Biểu thức lấy, với mỗi `j`, tâm con có chỉ số `xb_codes[123, j]` trong bộ mã con của đoạn thứ $j+1$, rồi ghép theo thứ tự đoạn, đúng $\hat y=(c_{1,i_1}\,|\,\cdots\,|\,c_{4,i_4})$; `np.concatenate` cho cùng kết quả. Không có phép tính số thực nào, nên không có sai số làm tròn. Khi ô in `False`, `np.abs(pq_reconstruction[123] - xb123_recons).max()` chỉ ra lỗi: ghép sai thứ tự hay sai chỉ số làm lệch một khối 16 tọa độ. Kiểm tra: $4\cdot16=64$ tọa độ; cùng biểu thức cho mã $(0,1)$ của véc-tơ bốn chiều ở mạch 4 trả $(0;2\,|\,3;0)$. Nguồn: `exercises.md`, lời giải Bài tập 07.14.
- **Quyết định:** thêm; vòng 2: hai chỉ số vào công thức hiển thị; lý do của (b) "không phép tính nào"; chỉ số trục trên S29 (báo cáo rà mạch 7, vòng 2); vòng 3: S29 thêm dải "xb[123]", nhãn "khác ŷ₁₂₃" (`True` không có nghĩa là tái dựng không sai số) (báo cáo rà mạch 7, vòng 3). **Số đếm:** 30 (trần 30). **note-topic-id:** `lec-07-topic-10`. **Mục tiêu:** 4.

#### `lec07-s07-06` — Bài tập: ba cấu hình cùng 6 byte

- **Mạch / bước:** 7, đề Bài tập 07.15 (a)(b).
- **Mục đích:** đổi số đoạn ở cùng độ dài mã; dự đoán thời gian mã hóa và sai số.
- **Việc của sinh viên:** tính bốn tham số mỗi cấu hình và chi phí MÃ-HÓA-PQ.
- **Loại NT30:** chữ (đề).
- **Nguồn:** `exercises.md`, Bài tập 07.15; sổ, ô 98–99; P8, tr.32–33.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 07.15; sổ, ô 99):** 48 bit mỗi véc-tơ, $D=64$, $\tC m\in\{4,8,16\}$, `nbits` $=48/\tC m$."
  - "Bài tập 07.12 dùng 32 bit; bài này giữ 48 bit, đổi số đoạn."
  - "(a) `dsub` (chiều mỗi đoạn), `ksub` (tâm mỗi đoạn), `code_size`?"
  - "(b) Thứ hạng thời gian mã hóa theo MÃ-HÓA-PQ; thứ hạng MSE theo bài giảng: $\tC m$ nhỏ chính xác hơn."
- **Ghi chú diễn giả:** Nhận định về MSE lấy từ Princeton COS 597A, bài giảng 8 *Quantization*, tr.32–33. nhận định của P8 so các cấu hình cùng độ dài mã. Ô 99 học bộ mã trên `xt`, đo thời gian mã hóa cộng giải mã `xb`, rồi in MSE. P8 (tr.33) ghi rằng $k^*$ lớn hơn và $m$ nhỏ hơn cho độ chính xác cao hơn nhưng bảng tâm lớn hơn và chậm hơn, với đầu mút $m=1$ là k-means trên cả véc-tơ. Gợi ý: khối Chi phí của Thuật toán 07.27. Câu (c) chạy ô 99 ở nhà. Nguồn: `exercises.md`, Bài tập 07.15.
- **Quyết định:** thêm; vòng 2: bỏ viết tắt "P8" khỏi mặt trang (VP8); dòng nối với 07.12 (báo cáo rà mạch 7, vòng 2); vòng 3: trích dẫn bài giảng 8 vào ghi chú diễn giả; dòng nối 32 bit của 07.12 với 48 bit (báo cáo rà mạch 7, vòng 3). **Số đếm:** 60 (trần 60). **note-topic-id:** `lec-07-topic-10`. **Mục tiêu:** 4, 6.

#### `lec07-s07-07` — Bài tập: ba cấu hình cùng 6 byte

- **Mạch / bước:** 7, lời giải Bài tập 07.15 (a)(b).
- **Loại NT30:** công thức có chú giải và bảng.
- **Nguồn:** lời giải Bài tập 07.15.
- **Mặt trang:**
  - "**Lời giải:** (a), (b)"
  - công thức hiển thị: $\underbrace{\tC m}_{(1)}\cdot\underbrace{k^*}_{(2)}\cdot\underbrace{D/\tC m}_{(3)}=k^*D$
  - `.formula-legend`: "MÃ-HÓA-PQ: (1) đoạn; (2) tâm con; (3) phép mỗi tâm."
  - bảng `$\tC m$ | nbits | dsub | ksub | code_size | Mã hóa $k^*D$`: 4 | 12 | 16 | 4096 | 6 | $262\,144$; 8 | 6 | 8 | 64 | 6 | $4\,096$; 16 | 3 | 4 | 8 | 6 | $512$
  - "Thời gian dự đoán giảm theo $\tC m$; MSE theo bài giảng tăng theo $\tC m$."
- **Ghi chú diễn giả:** MÃ-HÓA-PQ tốn $k^*D$ phép nhân cộng mỗi véc-tơ, vì mỗi đoạn đo $k^*$ tâm con, mỗi lần $D/m$ phép nhân cộng; P8 (tr.32) ghi cùng chi phí $k\cdot d$. Giải mã chép $m$ tâm con, tổng $D$ số, như nhau cho cả ba. Kiểm tra: $4\cdot12=8\cdot6=16\cdot3=48$ bit; tỷ lệ chi phí giữa hai dòng liền nhau $4096/64=64$ và $64/8=8$. Khi đo ở nhà, thứ hạng lệch dự đoán thì ghi phiên bản Faiss và phần cứng. Nguồn: `exercises.md`, lời giải Bài tập 07.15.
- **Quyết định:** thêm; tên cột `nbits`, `dsub`, `ksub`, `code_size` đặt trong `<code>`; vòng 2: dòng nhắc lại thành công thức có chú giải; bỏ "P8" (báo cáo rà mạch 7, vòng 2); vòng 3: dòng cuối bỏ "đo ở nhà (câu (c))" (báo cáo rà mạch 7, vòng 3). **Số đếm:** 34 (trần 40). **note-topic-id:** `lec-07-topic-10`. **Mục tiêu:** 4, 6.

#### `lec07-s07-08` — Bài tập: số tâm thô tối ưu

- **Mạch / bước:** 7, đề Bài tập 07.13.
- **Mục đích:** tối ưu số tâm thô trong mô hình đếm khoảng cách.
- **Việc của sinh viên:** cực tiểu một hàm hai số hạng; so bốn giá trị.
- **Loại NT30:** công thức.
- **Nguồn:** `exercises.md`, Bài tập 07.13; P8, tr.22; sổ, ô 49–50.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 07.13):** PQ chấm mọi mã; tệp đảo chỉ quét vài danh sách."
  - công thức hiển thị: $F(k_c)=\underbrace{k_c}_{(1)}+\underbrace{\dfrac{\tD{\mathit{nprobe}}\cdot N}{k_c}}_{(2)}$
  - `.formula-legend`: "(1) so tâm thô; (2) quét danh sách."
  - "**Mô hình:** đếm khoảng cách; danh sách cân bằng; bỏ lập bảng."
  - "(a) $k_c^{\mathrm{opt}}$, $F(k_c^{\mathrm{opt}})$, $k_c$ thực dương."
  - "(b) $\tD{\mathit{nprobe}}=15$, $N=2^{20}$, $k_c\in\{64,256,1024,4096\}$: tốt nhất?"
  - "(c) Mỗi giá trị tốt nhất với $N$ nào?"
- **Ghi chú diễn giả:** nguồn: bài giảng 8, tr.22. Câu (b) tính $F$ tại bốn giá trị; câu (c) tìm khoảng số nguyên $N$ của mỗi giá trị. mô hình đếm mỗi điểm được quét là một khoảng cách và bỏ chi phí lập bảng của Mệnh đề 07.33 (b); P8 viết $k$, $n$ cho $k_c$, $N$. Ô 50 vẽ $F$ với $\mathit{nprobe}=15$ và $N=2^{10},\ldots,2^{24}$. Gợi ý: đặt $\lambda=\mathit{nprobe}\cdot N$ và dùng bất đẳng thức trung bình cộng – trung bình nhân. Nguồn: `exercises.md`, Bài tập 07.13.
- **Quyết định:** thêm; vòng 2: câu nối từ PQ sang tệp đảo (báo cáo rà mạch 7, vòng 2); vòng 3: trích dẫn bài giảng 8 ở ghi chú diễn giả; câu nối đủ động từ (báo cáo rà mạch 7, vòng 3). **Số đếm:** 57 (trần 60). **note-topic-id:** `lec-07-topic-10`. **Mục tiêu:** 5, 6.

#### `lec07-s07-09` — Bài tập: số tâm thô tối ưu

- **Mạch / bước:** 7, lời giải Bài tập 07.13 (a)(b).
- **Loại NT30:** công thức và hình (S27).
- **Nguồn:** lời giải Bài tập 07.13.
- **Mặt trang:**
  - "**Lời giải:** (a) Đặt $\lambda=\tD{\mathit{nprobe}}\,N$:"
  - công thức hiển thị: $k_c+\lambda/k_c-2\sqrt\lambda=\big(\sqrt{k_c}-\sqrt{\lambda/k_c}\big)^2\ge0$
  - công thức hiển thị: $k_c^{\mathrm{opt}}=\sqrt{\tD{\mathit{nprobe}}\,N},\qquad F(k_c^{\mathrm{opt}})=2\sqrt{\tD{\mathit{nprobe}}\,N}$
  - "Dấu bằng khi $k_c=\lambda/k_c$: hai phần chi phí bằng nhau."
  - "(b) $k_c^{\mathrm{opt}}\approx3\,965{,}9$; $F\approx7\,931{,}9$; tốt nhất $k_c=4096$, gần $k_c^{\mathrm{opt}}$ nhất theo tỷ số."
- **Hình:** `F-kc-slide.svg` (S27): trục ngang $k_c$ thang log từ 32 tới $16\,384$, trục dọc $F$ thang log; đường thẳng tăng nhãn "so tâm thô", đường thẳng giảm nhãn "quét danh sách"; đường $F$ hình chữ U nét đậm; vạch đứng nét đứt tại $3\,966$ nhãn "hai phần bằng"; bốn chấm tại 64, 256, 1024, 4096 ghi "245 824", "61 696", "16 384", "7 936"; chấm 4096 viền đậm, nhãn "tốt nhất". Khẳng định của hình là dòng "Dấu bằng khi …".
- **Ghi chú diễn giả:** "theo tỷ số" vì $F(k)=F(\lambda/k)$: hai giá trị cách $k_c^{\mathrm{opt}}$ cùng một tỷ số có cùng chi phí, như trên trục log của hình. $k_c^{\mathrm{opt}}=\sqrt{15\cdot2^{20}}=1024\sqrt{15}$. Dấu bằng khi $k_c=\lambda/k_c$; tại $k_c^{\mathrm{opt}}$, chi phí lượng tử hóa thô bằng chi phí quét. Cột (2) của bảng: $15\cdot2^{20}/k_c=245\,760$; $61\,440$; $15\,360$; $3\,840$. Với dữ kiện Tình huống 07.2 ($N=10^4$, $\mathit{nprobe}=13$), $k_c^{\mathrm{opt}}\approx361$, nhỏ hơn nhiều 4096 của sổ. Nguồn: `exercises.md`, lời giải Bài tập 07.13.
- **Quyết định:** thêm. **Số đếm:** 27 (trần 30). **note-topic-id:** `lec-07-topic-10`. **Mục tiêu:** 5, 6.

#### `lec07-s07-10` — Bài tập: số tâm thô tối ưu

- **Mạch / bước:** 7, lời giải Bài tập 07.13 (c).
- **Loại NT30:** hình (S28).
- **Nguồn:** lời giải Bài tập 07.13 (c).
- **Mặt trang:**
  - "**Lời giải:** (c) $\lambda=15N$; $F(4k_c)-F(k_c)=3k_c-3\lambda/(4k_c)$, âm khi và chỉ khi $N>4k_c^2/15$."
  - "Ranh giới tăng dần: $N$ giữa hai ranh giới chọn giá trị nằm giữa chúng."
- **Hình:** `vung-N-slide.svg` (S28): trục $N$ thang log từ $10^2$ tới $10^7$, bốn vùng nền nhạt nhãn "64", "256", "1024", "4096"; ba ranh giới nét đứt ghi "1 092", "17 476", "279 620"; dưới mỗi vùng khoảng nguyên "N ≤ 1 092", "1 093–17 476", "17 477–279 620", "N ≥ 279 621"; chấm "$2^{20}$" trong vùng 4096, nhãn "câu (b)"; dưới ba ranh giới nhãn "$k_c^{\mathrm{opt}}$=128", "=512", "=2048" ($k_c^{\mathrm{opt}}=2k_c$ tại ranh giới); giữa hai ranh giới liền nhau mũi tên cong "×16". Khẳng định của hình là dòng hai.
- **Ghi chú diễn giả:** $\lambda=15N$, nên $F(4k_c)<F(k_c)$ khi $15N>4k_c^2$. Ba ranh giới $1\,092{,}3$; $17\,476{,}3$; $279\,620{,}3$ tăng dần, nên với mỗi $N$, giá trị tốt nhất là giá trị mà $N$ đã vượt mọi ranh giới phía dưới và chưa tới ranh giới phía trên. Kiểm tra tại $N=1\,092$: $F(64)\approx319{,}94$ và $F(256)\approx319{,}98$; $N=2^{20}\ge279\,621$, khớp câu (b). Bài tập 07.17 chạy lưới cỡ kho này bằng gói mã, làm ở nhà. Nguồn: `exercises.md`, lời giải Bài tập 07.13.
- **Quyết định:** thêm; vòng 2: $\lambda=15N$ trên mặt trang; nhãn $k_c^{\mathrm{opt}}$ và "×16" trên S28; tiêu đề cùng trang đề (báo cáo rà mạch 7, vòng 2). **Số đếm:** 26 (trần 30). **note-topic-id:** `lec-07-topic-10`. **Mục tiêu:** 5, 6.

#### `lec07-s07-11` — Bài tập: chỉ mục IVF-PQ và số danh sách mở

- **Mạch / bước:** 7, đề Bài tập 07.16 (a)–(c).
- **Mục đích:** đọc chuỗi cấu hình Faiss, tính chi phí theo số danh sách mở, giải thích độ thu hồi không đơn điệu.
- **Việc của sinh viên:** áp Định nghĩa 07.30, Mệnh đề 07.31, 07.33.
- **Loại NT30:** chữ (đề); chuỗi cấu hình viết trong dòng, không có khối mã.
- **Nguồn:** `exercises.md`, Bài tập 07.16; sổ, ô 148–155.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 07.16; sổ thực hành, ô 148–155):** $N=10^4$, $D=64$; $\tD{\mathit{nprobe}}\in\{2,5,10,20,50\}$."
  - "`IVF200,PQ16x8np`; `np`: bỏ một bước huấn luyện phụ, khác $\tD{\mathit{nprobe}}$."
  - "`nok/100`: $\overline{\operatorname{recall@}1}$ trên 100 truy vấn."
  - "(a) $k_c$, $\tC m$, số bit, byte mã, cỡ danh sách trung bình."
  - "(b) Số mã chấm, phép tính mỗi truy vấn."
  - "(c) Vì sao `nok/100` có thể giảm khi $\tD{\mathit{nprobe}}$ tăng?"
- **Ghi chú diễn giả:** bước phụ mà `np` tắt là huấn luyện mã đa nghĩa (polysemous codes) của Faiss; nó không đổi mã PQ và không đổi chi phí của câu (b). ô 149 gọi `faiss.index_factory(d, …)` với chuỗi cấu hình; ô 150, 151 học trên `xt` và thêm `xb`: gọi `index.train(xt)` và `index.add(xb)`. `nok` đếm số truy vấn có kết quả đầu là hàng xóm gần nhất thật (`I[:, 0] == gt[:, 0]`); vòng trong của ô 155 chạy 50 lượt, mỗi lượt 100 truy vấn. Ô 155 in `nok` cho mỗi giá trị. Câu (b) giả thiết danh sách cân bằng. Hậu tố `np` của chuỗi cấu hình tắt bước huấn luyện mã đa nghĩa (polysemous codes), một bước huấn luyện thêm của Faiss; `np` không phải giá trị $\mathit{nprobe}$. Câu (d) chạy ô 149–155 ở nhà. Nguồn: `exercises.md`, Bài tập 07.16.
- **Quyết định:** thêm; vòng 2: chú giải `np` không dùng thuật ngữ chưa học; loại NT30 "chữ" (báo cáo rà mạch 7, vòng 2); vòng 3: "cỡ danh sách trung bình" như `exercises.md` (báo cáo rà mạch 7, vòng 3). **Số đếm:** 60 (trần 60). **note-topic-id:** `lec-07-topic-10`. **Mục tiêu:** 1, 5, 6.

#### `lec07-s07-12` — Bài tập: chỉ mục IVF-PQ và số danh sách mở

- **Mạch / bước:** 7, lời giải Bài tập 07.16 (a)(b).
- **Loại NT30:** công thức có chú giải và bảng.
- **Nguồn:** lời giải Bài tập 07.16.
- **Mặt trang:**
  - "**Lời giải:** (a) $k_c=200$, $\tC m=16$, 8 bit; 16 byte mã, 8 byte định danh."
  - công thức hiển thị (b): $\tA{n_c}=\underbrace{10^4/200}_{N/k_c}\cdot\tD{\mathit{nprobe}}=50\,\tD{\mathit{nprobe}},\qquad \underbrace{200\cdot64}_{(1)\ k_cD}+\tD{\mathit{nprobe}}\,\big(\underbrace{16\,384}_{(2)\ k^*D}+\underbrace{800}_{(3)\ \tC m\cdot50}\big)$
  - `.formula-legend`: "(1) chọn danh sách; (2) lập bảng; (3) chấm mã."
  - bảng `$\tD{\mathit{nprobe}}$ | 2 | 5 | 10 | 20 | 50`: mã chấm | 100 | 250 | 500 | $1\,000$ | $2\,500$; phép tính | $47\,168$ | $98\,720$ | $184\,640$ | $356\,480$ | $872\,000$
- **Ghi chú diễn giả:** cân bằng: $10\,000/200=50$ mã mỗi danh sách, nên $n_c=50\,nprobe$. $16+8=24$ byte gồm mã và mã định danh; 50 phần tử mỗi danh sách là trung bình khi danh sách cân bằng. mỗi phần tử danh sách gồm mã 16 byte và mã định danh 8 byte. Ô 150 học 200 tâm thô và lượng tử hóa tích của phần dư trên `xt`; ô 151 gán mỗi véc-tơ vào danh sách của tâm thô gần nhất và lưu mã PQ của phần dư. Ba số hạng: $k_cD=12\,800$; $\mathit{nprobe}\cdot k^*D=16\,384\,\mathit{nprobe}$; $m\,n_c=800\,\mathit{nprobe}$. Kiểm tra: với $\mathit{nprobe}=50$, mở 25% số danh sách và chấm 25% số mã. Cột số mã chỉ đúng khi danh sách cân bằng; Tình huống 07.2 trên cùng dữ liệu cho danh sách mở lớn gấp khoảng $3{,}34$ lần. Tỷ số thời gian đo ở nhà giữa $\mathit{nprobe}=50$ và 2 được so với $872\,000/47\,168\approx18{,}5$. Nguồn: `exercises.md`, lời giải Bài tập 07.16.
- **Quyết định:** thêm; vòng 2: "16 byte mã, 8 byte định danh" (Nhận xét 07.34); dạng ký hiệu dưới ngoặc nối với Mệnh đề 07.33 (b) (báo cáo rà mạch 7, vòng 2); vòng 3: $n_c=N/k_c\cdot nprobe$ trong công thức hiển thị (báo cáo rà mạch 7, vòng 3). **Số đếm:** 28 (trần 40). **note-topic-id:** `lec-07-topic-10`. **Mục tiêu:** 1, 5, 6.

#### `lec07-s07-13` — Bài tập: chỉ mục IVF-PQ và số danh sách mở

- **Mạch / bước:** 7, lời giải Bài tập 07.16 (c).
- **Loại NT30:** so sánh (S30).
- **Nguồn:** lời giải Bài tập 07.16 (c).
- **Mặt trang:**
  - "**Lời giải:** (c) Mở thêm không làm sót thêm hàng xóm."
  - "Mã mới chấm có thể có $\widetilde d$ nhỏ hơn $\widetilde d$ của hàng xóm gần nhất: `nok/100` giảm được."
- **Hình:** `nok-giam-slide.svg` (S30), sơ đồ không số. Trên: bố cục ô như S18; các ô đã mở viền liền, nhãn "đã mở"; ô mở thêm viền đậm, nhãn "mở thêm", "nguồn 1: không tăng"; $y^*$ trong ô đã mở, nhãn "vẫn được mở"; $z$ trong ô mở thêm. Dưới: hai trục ngang xếp chồng "khoảng cách đúng" ($y^*$ đứng trước $z$, nhãn "đo đúng: không giảm") và "ước lượng" ($z$ đứng trước $y^*$, mũi tên "lên hạng 1", nhãn "nguồn 2: tăng được"). Khẳng định của hình là dòng hai.
- **Ghi chú diễn giả:** nếu chấm bằng khoảng cách đúng, tập chấm lớn thêm thì độ thu hồi không giảm (Mệnh đề 07.4); `nok/100` giảm được chỉ vì khoảng cách ước lượng. hai nguồn thiếu là hai điều kiện của Mệnh đề 07.33 (a): danh sách không mở và khoảng cách ước lượng. Mã của danh sách mới mở có $\widetilde d$ nhỏ hơn thì chiếm vị trí đầu. CHỌN-DANH-SÁCH mở $\mathit{nprobe}$ tâm gần $q$ nhất, nên tập $P$ của $\mathit{nprobe}$ lớn hơn chứa tập của $\mathit{nprobe}$ nhỏ hơn; hàng xóm gần nhất đã nằm trong danh sách mở vẫn nằm trong danh sách mở. Nguồn thứ hai đến từ sai số tái dựng: một điểm khác có $\widetilde d$ nhỏ hơn, nên `nok/100` không nhất thiết tăng. Nguồn: `exercises.md`, lời giải Bài tập 07.16 (c).
- **Quyết định:** thêm; vòng 2: câu một dễ đọc; S30 dùng bố cục ô của S18, nhãn "đo đúng: không giảm"; tiêu đề cùng trang đề (báo cáo rà mạch 7, vòng 2); vòng 3: S30 nhãn hai nguồn thiếu của Mệnh đề 07.33 (a); so $\widetilde d$ với $\widetilde d$ (báo cáo rà mạch 7, vòng 3). **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-07-topic-10`. **Mục tiêu:** 1, 5, 6.

## 7. Bản đồ mục tiêu (NT34)

Mục tiêu theo `s01-03` (dạng ngắn của dàn ý §6.1, mỗi dòng ≤ 12 âm tiết). Bài tập theo bảng "Mục tiêu và bài tập" của `exercises.md`; cột "Về nhà" là bài trong bảng bài tập về nhà của `s06-08`.

| Mục tiêu | Trang (mặt trang) | Bài tập trên lớp | Bài tập về nhà |
|---|---|---|---|
| 1. Phát biểu bài toán, tính độ thu hồi | `s01-05`–`s01-13`, `s02-01`, `s06-02`, `s07-11`–`s07-13` | 07.16 (`s07-11`–`s07-13`, $\overline{\operatorname{recall@}1}$) | 07.1, 07.2, 07.19 |
| 2. Chạy tay tìm kiếm chùm | `s02-01`–`s02-13`, `s06-02`–`s06-04`, `s06-07` | 07.3 (`s02-13`) | 07.4 |
| 3. Truy vấn, chèn trên đồ thị phân tầng | `s03-01`–`s03-12`, `s06-02`–`s06-04` | 07.5 (`s03-12`) | 07.6 |
| 4. Mã hóa PQ, chấm mã bằng bảng tra | `s04-01`–`s04-12`, `s06-02`–`s06-04`, `s07-01`–`s07-07` | 07.8 (`s04-12`); 07.12 (`s07-01`–`s07-03`); 07.14 (`s07-04`, `s07-05`); 07.15 (`s07-06`, `s07-07`) | 07.7, 07.18 |
| 5. Truy vấn IVF-PQ, ước lượng chi phí | `s05-01`–`s05-09`, `s06-02`–`s06-05`, `s06-07`, `s07-08`–`s07-10`, `s07-11`–`s07-13` | 07.10 (`s05-09`); 07.13 (`s07-08`–`s07-10`); 07.16 (`s07-11`–`s07-13`) | 07.9, 07.17, 07.19 |
| 6. Chọn chỉ mục theo ngân sách | `s06-01`, `s06-05`, `s06-06`, `s06-07`, `s07-06`–`s07-13` | 07.11 (`s06-06`); 07.13 (`s07-08`–`s07-10`); 07.15 (`s07-06`, `s07-07`); 07.16 (`s07-11`–`s07-13`) | 07.17 |

Không ô trống. Mục tiêu 2 và 3 chỉ có bài trong ghi chú (07.3–07.6), vì sổ thực hành Princeton không có bài về đồ thị lân cận (dàn ý §6.1). Trang tiêu đề mạch, bìa, "Tiên quyết và quy ước", "Nội dung" và `s06-08` phục vụ cả sáu mục tiêu qua khung NT11 và NT15; không trang nội dung nào nằm ngoài bản đồ. Mục tiêu ghi ở trường "**Mục tiêu:**" của các trang recitation khớp bảng này.

## 8. Câu hỏi của mạch (NT33) và ví dụ của mạch (NT23)

| Mạch | Trang câu hỏi | Dạng | Câu hỏi | Trả lời trên mặt trang | Nhầm lẫn mà phương án sai nhắm tới | Ví dụ của mạch (NT23, tính lại được từng bước) |
|---|---|---|---|---|---|---|
| 1 | `s01-10` | trắc nghiệm, lời giải là fragment | 10 ms ở $10^{12}$ phép/s đo bao nhiêu véc-tơ 3072 chiều: (A) $10^{10}$; (B) $3{,}26\cdot10^6$; (C) $3{,}26\cdot10^8$ | (B): $10^{10}/3072\approx3{,}26\cdot10^6$, tức $0{,}033\%$ kho | (A) quên chia cho $D$; (C) dùng cả một giây thay cho 10 ms | năm điểm: quét đầy đủ với heap ba phần tử (`s01-08`; `s01-06` dùng cùng năm điểm) |
| 2 | `s02-11` | kết quả cụ thể | $ef=2$ từ $\mathrm e$: $W$ khi dừng và số phép đo | $W=\{\mathrm b,\mathrm a\}$, 4 phép đo; $f=\mathrm a$ đứng trước $g=\mathrm s$ | nghĩ tìm kiếm chùm luôn tới $\mathrm z$ | đồ thị bảy đỉnh: đi tham lam (`s02-03`), tìm kiếm chùm $ef=3$ bảy lượt (`s02-06`, `s02-07`), $ef=2$ (`s02-11`) |
| 3 | `s03-09` | trắc nghiệm | $\mathbb E\lvert Y_2\rvert$ với $m_L=1/\ln16$, $N=10^{10}$: $6{,}25\cdot10^8$; $3{,}91\cdot10^7$; $2{,}44\cdot10^6$; $1{,}53\cdot10^5$ | $N\rho^2=10^{10}/256\approx3{,}91\cdot10^7$ | (A) là tầng 1, (C) là tầng 3, (D) tính $N/256^2$ | mười hai điểm trên đường thẳng: cạnh dài (`s03-01`), truy vấn ba tầng (`s03-04`), chèn $x=2{,}6$ (`s03-07`) |
| 4 | `s04-07` | trắc nghiệm | sai lệch $0{,}5568-0{,}2646$ bị chặn bởi đại lượng nào | $d(x,\hat x)=\sqrt{0{,}18}\approx0{,}4243$ (Mệnh đề 07.20 (a)) | (A) nghĩ $q$ cũng bị lượng tử hóa; (C), (D) bỏ qua bất đẳng thức tam giác | véc-tơ bốn chiều: mã (`s04-04`), bảng tra (`s04-07`), quét bốn mã (`s04-09`); ba tâm `s04-02` chỉ để một dòng kết quả |
| 5 | `s05-06` | kết quả cụ thể, lời giải là fragment cuối | $\operatorname{recall@}3$ với $\mathit{nprobe}=1$ và $2$ | $2/3$ (thiếu $y_3$ ở $L_0$), rồi $1$ sau 8 lần chấm | nghĩ ô của tâm gần nhất chứa mọi hàng xóm | mười sáu điểm: bốn ô (`s05-01`), truy vấn dư (`s05-04`), mở hai danh sách (`s05-06`) |
| 6 | `s06-06`; `s06-07` | bài tập tổng hợp hiện dần (fragment, NT-DSFA-16 c); ba câu tự kiểm tra, lời giải ở ghi chú diễn giả | Bài tập 07.11: $m$ lớn nhất, dung lượng, thời gian; tự kiểm tra: $3{,}63$ ms và độ thu hồi, kho 200 TB, $ef=2$ | $m=256$; $2{,}64$ TB; khoảng $2{,}0$ ms | chọn $m=292$ (không là ước của 3072); quên 8 byte mã định danh | kho mười tỷ véc-tơ (`s06-01`, `s06-06`); Tình huống 07.2 (`s06-05`) chỉ để số đo của sổ thực hành, không tính lại |
| 7 | mỗi bài một "**Câu hỏi (Bài tập 07.k; …):**" | kết quả cụ thể | 07.12–07.16, câu tính được | trang lời giải kế tiếp | — | — (recitation) |

Mỗi mạch nội dung có đúng một bộ dữ liệu ví dụ, tính lại được từng bước; mọi trang chạy tay của mạch dùng bộ dữ liệu đó. Ví dụ quy mô (kho mười tỷ véc-tơ: `s01-10`, `s01-12`, `s03-09`, `s03-11`, `s04-05`, `s04-11`, `s05-08`) chỉ để một dòng kết quả hay một bảng thay số; ba tâm (`s04-02`) chỉ để dòng kết quả, phép tính ở ghi chú diễn giả.

## 9. Số đã tính lại

Mọi số trên mặt trang và trong ghi chú diễn giả tính lại bằng Python (scratchpad, 2026-12-23) và khớp ghi chú 2d13b51, `exercises.md` 8954d7a; `check_practice.py` của gói báo "Mọi phép kiểm của Bài 07 đều đạt."

| Trang | Đại lượng | Phép tính | Kết quả |
|---|---|---|---|
| `s01-05`, `s01-07` | quét đầy đủ kho mười tỷ véc-tơ | $10^{10}\cdot3072/10^{12}$; $4\cdot3072\cdot10^{10}$ | $30{,}72$ s; $122{,}88$ TB |
| `s01-10` | số véc-tơ đo được trong 10 ms | $10^{10}/3072$ | $3{,}26\cdot10^6$, $0{,}033\%$ kho |
| `s01-12` | byte mỗi véc-tơ trong 6 TB | $6\cdot10^{12}/10^{10}$; $4\cdot3072/600$ | 600 byte; nén ít nhất $20{,}48$ lần |
| `s01-13` | mã PQ của kho mở đầu | $512\cdot8/8$ | 512 byte $\le600$ |
| `s01-08` | năm điểm, $K=3$ | heap sau lượt 1–5 | $\{y_2,y_4,y_5\}$ |
| `s02-01` | độ thu hồi với $V=\{y_1,y_3,y_4,y_5\}$ | $\lvert\{4,5\}\rvert/3$ | $2/3$ |
| `s02-03` | đi tham lam từ $\mathrm e$ | e, a, b | dừng ở $\mathrm b{:}5$ sau 4 phép đo |
| `s02-06`, `s02-07` | tìm kiếm chùm $ef=3$ | bảy lượt | $W=\{\mathrm z,\mathrm u,\mathrm t\}$, đo cả bảy đỉnh |
| `s02-11` | $ef=2$ | bốn lượt | $W=\{\mathrm b,\mathrm a\}$, 4 phép đo |
| `s03-01`, `s03-04` | mười hai điểm, $q=6{,}4$ | một tầng; ba tầng $3+4+5$ | 6 bước, 9 phép đo; 12 phép đo |
| `s03-10` | đường thẳng $N=2^n$ | mỗi tầng trên tối đa 1 bước, 4 phép đo; $\log_2N$ tầng | tầng trên $\le4\log_2N$ phép đo |
| `s03-08`, `s03-09` | phân phối tầng, $\rho=1/16$ | $N\rho^h$, $h=1,2,3,8,9$ | $6{,}25\cdot10^8$; $3{,}91\cdot10^7$; $2{,}44\cdot10^6$; $2{,}33$; $0{,}146$; $\log_{16}10^{10}\approx8{,}30$; $\mathbb E[\ell]=1/15$ |
| `s03-07` | chèn $x=2{,}6$, $\ell=1$ | đi xuống tầng 2, nối tầng 1 và 0 | $G_1[x]=\{a_2,a_4\}$; $G_0[x]=\{a_3,a_2\}$ |
| `s03-11` | bộ nhớ kho mười tỷ | $B=32+16/15$; $12\,288+8B$; $\cdot10^{10}$ | $33{,}07$; $12\,552{,}5$ byte; $\le125{,}5$ TB; véc-tơ gốc $\ge97{,}9\%$ |
| `s03-12` | Bài tập 07.5 | $512+4B$, $B=33{,}07$ hay $25{,}07$ | $644{,}3$ byte, $64{,}43$ GB; $612{,}3$ byte, $61{,}23$ GB |
| `s04-02` | ba tâm, $x=(1{,}7;0{,}4)$ | $d^2$ tới $c_0$, $c_1$, $c_2$ | $3{,}05$; $0{,}25$; $5{,}45$; mã 1 |
| `s04-04` | mã của $x$, bốn cách ghép | $0{,}08$ hay $6{,}48$ (đoạn 1) cộng $7{,}30$ hay $0{,}10$ (đoạn 2) | $(0,0)$ $7{,}38$; $(0,1)$ $0{,}18$; $(1,0)$ $13{,}78$; $(1,1)$ $6{,}58$ |
| `s04-03` | bộ mã VQ 64 bit, $D=128$ | $2^{64}\cdot128\cdot4$ | $\approx9{,}4\cdot10^{21}$ byte |
| `s04-05` | cỡ mã kho mười tỷ | $m=512$, $k^*=256$; $k^*D$ | 512 byte; $5{,}12$ TB $\le6$ TB; mã hóa một véc-tơ $786\,432$ phép |
| `s04-06`, `s04-07` | bảng tra và sai lệch | $T[1,\cdot]=(0{,}02;7{,}22)$, $T[2,\cdot]=(6{,}29;0{,}29)$ | $\widetilde d^2=0{,}31$; $\lVert q-x\rVert^2=0{,}01+0{,}01+0{,}04+0{,}01=0{,}07$; $\sqrt{0{,}31}-\sqrt{0{,}07}=0{,}5568-0{,}2646=0{,}2922\le\sqrt{0{,}18}\approx0{,}4243$ |
| `s04-09` | quét bốn mã, $K=2$ | $0{,}31$; $13{,}51$; $6{,}31$ thay $y_2$; $7{,}51$ | trả $y_1$, $y_3$ sau 8 lần tra |
| `s04-11` | chi phí kho mười tỷ | $k^*D$; $mN$; $5{,}12/0{,}01$ | $786\,432$; $5{,}12\cdot10^{12}$ lần tra, $5{,}12$ s $=30{,}72/6$ s, gấp 512 lần 10 ms |
| `s02-12` | phép đo trong 10 ms | $10^{10}/3072$ | $\lvert V\rvert\le3{,}26\cdot10^6$ |
| `s04-12` | Bài tập 07.8 | tổng ba ô | (a) $3{,}6$; (b) $(2,1,3)$, $0{,}8$, chính là mã PQ của $q$ |
| `s05-01`, `s05-06` | bốn tâm thô, $q=(6;3{,}5)$ | bình phương khoảng cách tới tâm | $18{,}25$; $6{,}25$; $36{,}25$; $24{,}25$; $\mathit{nprobe}=1$: $2/3$; $\mathit{nprobe}=2$: $\{y_8,y_3,y_7\}$ sau 8 lần chấm |
| `s05-03`, `s05-04` | phần dư, truy vấn dư | $y_5-\mu_1$, $y_9-\mu_2$, $y_{13}-\mu_3$; $\tilde q_i=q-\mu_i$ | cùng $(-1;-1)$; $\tilde q_0=(4;1{,}5)$, $\tilde q_1=(-2;1{,}5)$, $\tilde q_2=(4;-4{,}5)$, $\tilde q_3=(-2;-4{,}5)$; $y_8$: $1{,}25$ (với $\tilde q_1$), $31{,}25$ (với $\tilde q_0$); $y_5$, $y_9$, $y_{13}$: $7{,}25$; $37{,}25$; $13{,}25$; một bảng $\tilde q_1$: cả ba $7{,}25$ |
| `s05-08` | chi phí kho mười tỷ, $k_c=10^5$, $\mathit{nprobe}=64$ | $3{,}072\cdot10^8+5{,}03\cdot10^7+3{,}277\cdot10^9$ | $\approx3{,}63$ ms; $n_c=6{,}4\cdot10^6$; $(512+8)\cdot10^{10}=5{,}2$ TB; tâm thô $10^5\cdot3072\cdot4\approx1{,}23$ GB |
| `s06-06` | Bài tập 07.11 | $(m+8)10^{10}\le3\cdot10^{12}$ | $m\le292$, $m=256$; $2{,}64$ TB; $\approx2{,}0$ ms |
| `s06-05` | Tình huống 07.2 | $N/k_c=10^4/4096$; $13\cdot2{,}44$; $106/13$; $4096+106$; $10^4/4\,202$ | $2{,}44$; $31{,}74$ so với 106 đo được; $8{,}15$, gấp $3{,}34$; $4\,202$; $2{,}38$ |
| `s07-02` | Bài tập 07.12 | `code_size` $=4\cdot8/8$; $256^4$; $4\cdot256\cdot16$; $4096\cdot64$ | 4 byte; $2^{32}$ điểm tái dựng; $16\,384$ và $262\,144$ số thực |
| `s07-09`, `s07-10` | Bài tập 07.13 | $k_c^{\mathrm{opt}}=\sqrt{15\cdot2^{20}}$; $F=2\sqrt\lambda$ | $3\,965{,}9$; $7\,931{,}9$; $245\,824$, $61\,696$, $16\,384$, $7\,936$; biên $1\,092{,}3$, $17\,476{,}3$, $279\,620{,}3$ |
| `s07-12`, `s07-13` | Bài tập 07.16 | số phép tính theo $\mathit{nprobe}$ | $n_c=10^4/200\cdot\mathit{nprobe}=50\,\mathit{nprobe}$; $47\,168$; $98\,720$; $184\,640$; $356\,480$; $872\,000$ |

## 10. Mật độ (đo)

Bộ đếm `chk-sb-dem-07.py` (scratchpad của phiên, mô phỏng quy tắc đếm của `deck_lint.py`: token có chữ hay số ngoài KaTeX, cộng 1 mỗi `$…$`, ô bảng chỉ tính từ có chữ cái; tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả không tính) chạy trên chữ trong ngoặc kép của trường "Mặt trang" và chữ của bảng. Bộ đếm không đọc nhãn SVG: mọi nhãn trong mục 5 và mục 6 ≤ 5 âm tiết, nên không cộng gì; người vẽ hình đo lại nhãn bằng phông thật. Bộ kiểm dòng `chk-sb-dong-07.py` (LINE20, PARA2, INLINEREL, TITLE16, CELL6, LIST4, LINES8) không báo lỗi nào ở lần chạy cuối.

| Mạch | Trang và số đếm (trần) | Số trang | Trung vị | Vượt trần |
|---|---|---|---|---|
| 1 | `s01-02` 29 (40); `s01-03` 53 (60); `s01-04` 59 (60); `s01-05` 28 (30); `s01-06` 30 (30); `s01-07` 29 (40); `s01-08` 27 (30); `s01-09` 39 (40); `s01-10` 29 (40); `s01-11` 39 (40); `s01-12` 29 (40); `s01-13` 40 (40) | 12 đếm | 29.5 | 0 |
| 2 | `s02-01` 40 (40); `s02-02` 40 (40); `s02-03` 30 (30); `s02-04` 29 (30); `s02-05` 30 (40); `s02-06` 29 (30); `s02-07` 28 (30); `s02-08` 26 (40); `s02-09` 50 (50); `s02-10` 49 (50); `s02-11` 26 (30); `s02-12` 40 (40); `s02-13` 40 (40) | 13 đếm | 30 | 0 |
| 3 | `s03-01` 30 (30); `s03-02` 29 (30); `s03-03` 29 (40); `s03-04` 30 (30); `s03-05` 49 (50); `s03-06` 40 (40); `s03-07` 29 (30); `s03-08` 29 (30); `s03-09` 30 (40); `s03-10` 40 (40); `s03-11` 39 (40); `s03-12` 40 (40) | 12 đếm | 30 | 0 |
| 4 | `s04-01` 29 (30); `s04-02` 29 (30); `s04-03` 30 (30); `s04-04` 29 (30); `s04-05` 35 (40); `s04-06` 29 (30); `s04-07` 30 (30); `s04-08` 37 (40); `s04-09` 28 (30); `s04-10` 35 (40); `s04-11` 50 (50); `s04-12` 30 (40) | 12 đếm | 30 | 0 |
| 5 | `s05-01` 29 (30); `s05-02` 39 (40); `s05-03` 30 (30); `s05-04` 30 (30); `s05-05` 29 (40); `s05-06` 30 (30); `s05-07` 49 (50); `s05-08` 38 (40); `s05-09` 40 (40) | 9 đếm | 30 | 0 |
| 6 | `s06-01` 53 (60); `s06-02` 59 (60); `s06-03` 60 (60); `s06-04` 60 (60); `s06-05` 55 (60); `s06-06` 59 (60); `s06-07` 40 (40); `s06-08` 52 (60) | 8 đếm | 57 | 0 |
| 7 | `s07-01` 58 (60); `s07-02` 28 (30); `s07-03` 40 (40); `s07-04` 60 (60); `s07-05` 30 (30); `s07-06` 60 (60); `s07-07` 34 (40); `s07-08` 57 (60); `s07-09` 27 (30); `s07-10` 26 (30); `s07-11` 60 (60); `s07-12` 28 (40); `s07-13` 29 (30) | 13 đếm | 34 | 0 |

Trang không đếm: bìa `s01-01` và sáu trang tiêu đề mạch. Trung vị phần giảng (mạch 1–6, 66 trang đếm): **30** (≤ 30); trung vị cả deck: 30; số trang vượt trần của công cụ: **0**. Năm trang "Tính đúng:"/"Ý tưởng chứng minh:" trên 40 nằm dưới trần 50 của NT-DSFA-16 c (mục 11).

Dòng tổng của bộ đếm ở lần chạy cuối:

```
trung vị mô phỏng (giảng / cả deck): 30.0 30
số trang vượt trần lint (mô phỏng): 0 ; trong đó > 1,5x: 0
```

## 11. Ngoại lệ `deck_lint.py` dự kiến

| Mã | Trang | Lý do | Căn cứ |
|---|---|---|---|
| `SYLL40` | `s02-09` (50), `s02-10` (49), `s03-05` (49), `s04-11` (50), `s05-07` (49) | trang "Tính đúng:" và "Ý tưởng chứng minh:" không hình có trần 50; công cụ dùng trần 40; điều phối viên đã chấp nhận (mục 14) | NT-DSFA-16 c |
| `STRUCT` | `s07-13` | trang cuối của deck là lời giải cuối của recitation, không phải "Tài liệu tham khảo" (`s06-08` là trang cuối của mạch Tổng kết, NT-DSFA-10) | NT-DSFA-16 a, khung recitation của học phần |
| `STRUCT` | deck | mạch ngoài cùng cuối là "Bài tập trên lớp", không phải "Tổng kết" | như trên |
| `STRUCT` | `s01-01` | mã bìa `lec07-s01-01` không có dạng `LNN-1-01` | NT-DSFA-16 g (mã trang mới `lecNN-sKK-mm`) |
| `STRUCT` | `s01-10`, `s06-01`, `s06-06` | fragment ngoài trang `data-handrun` (cấu hình `fragments: handrun-only`): lời giải câu hỏi mạch mở đầu; ba bước chọn chỉ mục và bài tập tổng hợp của Tổng kết | NT-DSFA-16 c |
| `NOTECOPY` | `s01-04` | bốn mục của "Nội dung" trùng nguyên văn tiêu đề `##` của ghi chú (≥ 8 từ) | NT2, NT10 (tên mạch trùng tên mục) |
| `NOTECOPY` | có thể ở trang định nghĩa (`s02-02`, `s03-02`, `s04-03`, `s05-02`) | phát biểu định nghĩa giữ thuật ngữ của ghi chú; người viết deck viết lại để không trùng 8 từ liên tiếp, chỉ ghi ngoại lệ khi tên đối tượng dài bắt buộc trùng | NT4, NT3 |

Bộ kiểm `chk-sb-dong-07.py` không còn báo `INLINEREL`: mọi công thức trong dòng có hai quan hệ đã tách thành hai công thức, chuyển một quan hệ vào chữ hay vào công thức hiển thị. Không trang nào cần `STRANDFIG`: mỗi mạch nội dung có ít nhất ba hình, mạch 6 có S21, S23–S25; recitation có S22, S26–S30.

## 12. Chỗ lệch dàn ý

| Dàn ý | Storyboard | Lý do |
|---|---|---|
| 71 trang giảng (10, 14, 14, 14, 11, 8) và 11 trang recitation (§4.3, §11.3) | 72 (13, 14, 13, 13, 10, 9) và 14 | mạch 1 thêm trang listing và trang chạy tay của QUÉT-ĐẦY-ĐỦ (NT-DSFA-14 bước 6, mỗi thuật toán có chạy tay đổi trạng thái) và tách ứng dụng thành hai trang theo bài toán; mạch 3 gộp `CHÈN-HNSW` vào một trang listing hai cột (14 + 12 dòng); mạch 4 gộp tính đúng và chi phí vào `s04-11` (Mệnh đề 07.28 phát biểu cả hai); mạch 6 thêm "Tổng kết: bất biến và chi phí" (bài học rà Bài 12) và gộp bảng bài tập về nhà vào "Tài liệu tham khảo" (cổng storyboard, như Bài 13 v6b); recitation: mỗi bài một trang đề và một hay hai trang lời giải có bảng hay hình, theo bài học rà trước; vòng 1: mạch 3 thay trang cài đặt bằng trang chi phí `s03-10`, mạch 5 thay trang cài đặt bằng trang ý tưởng `s05-03`, recitation dùng trang thứ 14 cho lời giải 07.12 |
| Thứ tự bài recitation 07.12–07.16 | 07.12, 07.14, 07.15, 07.13, 07.16 | theo thứ tự mục của ghi chú (lượng tử hóa tích trước tệp đảo), báo cáo rà mạch 7 vòng 1 |
| Câu hỏi mạch 1: bốn phương án ($10^4$; $3{,}26\cdot10^6$; $10^{10}$; $3{,}26\cdot10^9$) | ba phương án $10^{10}$, $3{,}26\cdot10^6$, $3{,}26\cdot10^8$ | mỗi phương án sai ứng với một nhầm lẫn có thật (quên chia $D$; dùng một giây); $10^4$ không ứng với nhầm lẫn nào |
| Câu hỏi mạch 3: phương án (D) $1{,}6\cdot10^5$ | $1{,}53\cdot10^5$ | $10^{10}/256^2\approx1{,}53\cdot10^5$, đúng nhầm lẫn "bình phương hai lần" |
| Mạch 6: câu hỏi tự kiểm tra có fragment; tình huống danh sách lệch ở trang riêng | Tình huống 07.2 ở trang riêng `s06-05` (như dàn ý); không fragment ở `s06-07` | lời giải câu tự kiểm tra ở ghi chú diễn giả (khung học phần); trang `s06-05` lấy chỗ bảng so sánh cũ, nay gộp vào hình S21 của `s06-01` |
| Bài tổng hợp của Tổng kết: 07.17 hoặc 07.19 (§11.3) | 07.11 (ghi chú, Mục 6) | 07.17, 07.19 là bài lập trình của `exercises.md` và không giải được trên mặt trang; 07.11 dùng cả quét mã PQ, tệp đảo và ngân sách bộ nhớ, thời gian (mục tiêu 5, 6); 07.17–07.19 ở trang bài tập về nhà |
| Recitation: trang quy ước NB8 riêng | quy ước sổ thực hành nằm trong trang đề 07.12 (`s07-01`, hình S22) và ghi chú diễn giả | giữ trần 14, dữ kiện đứng cạnh bài dùng nó |
| Bài 07.4, 07.6, 07.7, 07.9 | chỉ ở bảng bài tập về nhà (`s06-08`) | mỗi mạch một bài trên lớp (bước 10); trần 72 |
| Ký hiệu của dàn ý cũ ($p_i$, $r$, $nprobe$ không nghiêng) | ký hiệu của ghi chú 2d13b51 ($a_i$, $e(y)$, $\mathit{nprobe}$, $ef_c$, $k^*$, $k_c$) | P1: ghi chú là nguồn nội dung |
| Mạch 1: bài tập cuối mạch (bước 10) | câu hỏi trắc nghiệm `s01-10` thay bài tập cuối mạch; Bài tập 07.1, 07.2 ở bảng bài tập về nhà `s06-08` | mạch mở đầu theo khung NT11, trần 72 (báo cáo rà mạch 1, vòng 2) |
| `s04-05` (đánh giá bộ nhớ của phép mã hóa) đứng giữa phần ý tưởng | giữ sau `s04-04` | khép nửa "ít byte" (512 byte $\le600$) trước nửa "tính khoảng cách"; `s04-11` nhắc lại bộ nhớ khi quét ($\tC mk^*$ ô) (báo cáo rà mạch 4, vòng 2, L2) |
| `CHÈN-HNSW` tách hai trang (§4.3) | một trang hai cột | cột trái 14 dòng, cột phải 14 dòng (sáu dòng cuối của CHÈN-HNSW, ba thủ tục con, một dòng chú thích), mọi dòng ≤ 34 ký tự |

## 13. Đề xuất sửa ghi chú

Không có. Mọi số và phát biểu dùng trên mặt trang khớp ghi chú 2d13b51 và `exercises.md` 8954d7a (mục 9).

## 14. Điểm chờ điều phối viên

Đã quyết (điều phối viên, 2026-12-23, sau cổng storyboard):

1. Giữ các trang "Tính đúng:" và "Ý tưởng chứng minh:" trần 50 (`s02-09` 48, `s02-10` 44, `s03-05` 47, `s04-11` 48, `s05-07` 48), tiêu đề bắt đầu bằng "Tính đúng:" hay "Ý tưởng chứng minh:".
2. Giữ `s04-11` gộp tính đúng và chi phí của QUÉT-MÃ-PQ.
3. Không trang quy ước NB8 riêng.
4. Bỏ hình S4.
5. Vòng 1: dùng trang recitation thứ 14 (72 + 14, đúng trần NT-DSFA-16 a); phần giảng giữ 72.

Thay đổi so với cổng: mục 11 của cổng (dòng thay số $0{,}2922\le0{,}4243$ ở `s04-01`) bị bỏ ở vòng 1, vì dòng đó dẫn số của `s04-07` trước khi ví dụ bốn chiều xuất hiện và lộ lời giải câu hỏi mạch 4 (báo cáo rà mạch 4, T3; báo cáo toàn bài, mục 3.3); `s04-01` giữ dòng (b) và hình S12. Điều phối viên xác nhận khi duyệt vòng 2.

Không còn điểm chờ khác.

## 15. Nhật ký

| Ngày | Vai | Việc |
|---|---|---|
| 2026-12-23 | tác tử viết storyboard (Opus 5.5, `high`, `no-ai-slop` Edit) | viết lại toàn bộ storyboard theo NT-DSFA-14, NT-DSFA-16, NT1–NT34, từ ghi chú 2d13b51 và `exercises.md` 8954d7a; mã trang mới `lec07-sKK-mm`; đo mật độ bằng `chk-sb-dem-07.py`, kiểm dòng bằng `chk-sb-dong-07.py`; tính lại mọi số (mục 9) |
| 2026-12-23 | tác tử viết storyboard (như trên) | sửa theo cổng storyboard (`cong-storyboard.md`, 0/3/10/10) và quyết định của điều phối viên; mục 16 |
| 2026-12-23 | tác tử viết storyboard (như trên) | sửa theo tám báo cáo rà vòng 1 (`nhan-xet-claude-storyboard-*-2026-12-23-vong1.md`) và phân loại của điều phối viên; 72 + 14 trang, 0 vượt trần, trung vị 30/30; mục 17, 18; bản trước lưu ở scratchpad (`lec07/v1/storyboard-truoc-v1.md`) |
| 2026-12-23 | tác tử viết storyboard (như trên) | sửa theo tám báo cáo rà vòng 2 (`nhan-xet-claude-storyboard-*-2026-12-23-vong2.md`) và `phan-loai-sb-v2.md`, theo thứ tự ưu tiên mạch 6, 3, 7, 4 rồi mọi chỗ "không rút ra được"; 72 + 14 trang, 0 vượt trần, trung vị 30/30; hình S32; mục 19, 20; bản trước lưu ở scratchpad (`lec07/v2/storyboard-truoc-v2.md`) |
| 2026-12-23 | tác tử viết storyboard (như trên) | lượt sửa cuối theo tám báo cáo rà vòng 3 (`nhan-xet-claude-storyboard-*-2026-12-23-vong3.md`), ưu tiên mạch 6, 7, 3; chỉ mục nhỏ; NT-DSFA-17 cho sáu trang tiêu đề mạch; listing hai cột ≤ 34 ký tự; 72 + 14 trang, 0 vượt trần, trung vị 30/30; mục 21, 22; trạng thái chốt sau 3 vòng; bản trước lưu ở scratchpad (`lec07/v2/storyboard-truoc-v3.md`) |

## 16. Phản hồi cổng

Báo cáo cổng: `cong-storyboard.md` (scratchpad của phiên), 0 chặn bàn giao, 3 nghiêm trọng, 10 trung bình, 10 nhẹ. Bản trước khi sửa lưu ở scratchpad (`lec07/cong/storyboard-truoc-cong.md`).

| # | Mức độ | Xử lý | Chỗ sửa |
|---|---|---|---|
| 1 | nghiêm trọng | sửa: bỏ `s07-13`; bảng `Mục tiêu \| Bài tập` xếp đủ 07.1–07.19 theo bảng mục tiêu của `exercises.md`, bài recitation và bài cuối mạch ghi "(trên lớp)", gộp vào `s06-08` (trang cuối của Tổng kết); tài liệu hệ thống, câu "làm ở nhà" và gói mã xuống ghi chú diễn giả; 07.18 thuộc mục tiêu 4, 07.19 thuộc 1 và 5; recitation 13 trang | `s06-08`; mục 0.2, 0.9, 1, 7, 11, 12 |
| 2 | nghiêm trọng | sửa: loại theo bộ nhớ dùng cận dưới $4D=12\,288$ byte, $122{,}88$ TB; cận trên kỳ vọng chỉ ở ghi chú diễn giả | S21 (`s06-01`, mục 5), `s06-05` |
| 3 | nghiêm trọng | sửa: bốn listing hai cột viết lại, mỗi cột một khối mã; mọi dòng ≤ 38 ký tự, ≤ 14 dòng mỗi cột; nhãn `▷` dài đứng thành dòng riêng; `CẮT-BẬC(Gₕ, u, M′ₕ)` với $M'_0=M_{\max0}$, $M'_h=M_{\max}$ trên mặt trang; ba dòng cuối của CHÈN-HNSW đầu cột phải | `s01-07`, `s03-08`, `s04-08`, `s05-04`; mục 4.1 |
| 4 | trung bình | sửa: cột "Vì sao đúng (bất biến)"; QUÉT-MÃ-PQ, TÌM-IVF-PQ xếp ngay dưới QUÉT-ĐẦY-ĐỦ và ghi "như QUÉT-ĐẦY-ĐỦ"; TÌM-HNSW "tổng theo tầng" (phép đo), chi tiết ở ghi chú diễn giả. Dạng P4 `Thuật toán \| Đầu vào \| Bảo đảm \| Chi phí` không thêm bảng: `s06-02` (cột "Bài toán", "Bảo đảm") và `s06-04` (chi phí) cùng mang nội dung các cột đó; thêm trang sẽ vượt trần 72 | `s06-04` |
| 5 | trung bình | sửa: mỗi trang "Tính đúng:" có một dòng lý do trên mặt trang; dòng đường thẳng $N=2^n$ và phép so "gấp 6 lần" xuống ghi chú diễn giả | `s03-05`, `s04-11`, `s05-07` |
| 6 | trung bình | sửa: (a), (b), (c) như Mệnh đề 07.9; dòng "**Hệ quả.**" riêng; bỏ "(Mệnh đề 07.4)" trên mặt trang | `s02-09` |
| 7 | trung bình | sửa: dòng "**Bất biến:**" ở `s03-10`; dòng Đầu vào của `s03-08` nêu nghĩa $M$, $ef_c$ và dòng bậc tối đa $M'_h$ | `s03-08`, `s03-10` |
| 8 | trung bình | sửa: $k^*$ ở `s04-03`; $k_c$ ở `s05-02`; `s01-13` không dùng $m$; $L=\max\ell$ ở `s03-02`; $m_L$ là hệ số tầng ở `s03-06`; $d_{(K)}$ ở chú giải `s04-01`; `s01-02` dùng "tập trả"; `s05-04` ghi $\mu_i$, $\mathcal C_j$ trong Đầu vào | các trang nêu |
| 9 | trung bình | sửa: xóa ba câu "Chấm điểm" | `s06-06`, `s07-00`, `s07-12` |
| 10 | trung bình | sửa theo phương án đề xuất: `s07-06` nêu nhiệm vụ bằng chữ cùng tên biến, ô 96–97 ở ghi chú diễn giả; `s07-07` trình bày lời giải (a) bằng công thức ghép tâm con và bảng đoạn–tọa độ, dòng NumPy ở ghi chú diễn giả; `s07-10` chỉ giữ chuỗi cấu hình `IVF200,PQ16x8np`; `s04-10` ghi đoạn $j$ bằng tọa độ | `s04-10`, `s07-06`, `s07-07`, `s07-10` |
| 11 | trung bình | sửa: dòng "Trực quan." thay bằng dòng thay số "Véc-tơ bốn chiều: $0{,}2922\le0{,}4243$"; câu trực quan còn ở dòng (b) và hình S12 | `s04-01`; mục 4.2 |
| 12 | trung bình | sửa: lùi mật độ ở các trang sát trần (`s04-01` 28, `s04-03` 27, `s05-03` 27, `s02-13` 37, `s03-11` 38); trung vị phần giảng 29, cả deck 29 (trước 30), 0 trang vượt trần | mục 10 |
| 13 | trung bình | sửa: ghi bình phương khoảng cách ở `s05-01` (nhãn "$d^2$" trên hình S18), `s05-03` (dòng thay số $\lVert\tilde q_1-e(y_8)\rVert^2$), `s05-05` (cột "Chấm ($d^2$)") | các trang nêu; mục 4.2, 5 |
| 14 | nhẹ | giữ 07.11 làm bài tổng hợp (lý do ở mục 12); chờ điều phối viên ghi ngoại lệ vào `review-log.md` | — |
| 15 | nhẹ | sửa: (a) "$3{,}63$ ms (cân bằng)"; (b) cột "Cận byte/điểm", "Cận (GB)"; (c) câu hỏi "tính cận bộ nhớ, so với 64 GB" | `s06-05`, `s03-12` |
| 16 | nhẹ | sửa: số dòng listing thống nhất giữa mục 4.1 và trường "Quyết định" của từng trang | mục 4.1 |
| 17 | nhẹ | sửa: nhãn S16, S18, S22 ở mục 5 theo mục 6 | mục 5 |
| 18 | nhẹ | sửa: thêm `NOTECOPY` cho `s01-04` | mục 11 |
| 19 | nhẹ | sửa: cột "Vai trò và tham số", mỗi ô một vai trò và tham số chính | `s01-11`, `s01-13` |
| 20 | nhẹ | sửa: "Bài 08: Dòng dữ liệu: mô hình, lấy mẫu và lọc." | `s06-08` |
| 21 | nhẹ | sửa: mỗi mạch một bộ dữ liệu ví dụ, ghi ở trường "Mạch / bước" của `s01-10`, `s04-04`, `s05-01` và mục 8; `s04-02` chỉ giữ dòng kết quả | các trang nêu; mục 8 |
| 22 | nhẹ | sửa: "**Mô hình:** … 10 ms mỗi truy vấn"; Đầu vào và Đầu ra gộp một dòng | `s01-12` |
| 23 | nhẹ | sửa: xóa "bản đồ ở storyboard" (`s01-03`), "(trang sau)" (`s03-04`), câu tự chỉ (`s02-02`); chỉ dẫn dựng deck chuyển sang trường "Quyết định" | `s01-03`, `s02-02`, `s03-04`, `s01-07`, `s03-08`, `s04-08`, `s05-04`, `s07-09` |

## 17. Phản hồi vòng 1

Tám báo cáo rà vòng 1: `nhan-xet-claude-storyboard-{toan-bai,mach1..7}-2026-12-23-vong1.md` (điểm: toàn bài 7–8,5; mạch 1: 7–8; mạch 2: 7–7,5; mạch 3: 6–7; mạch 4: 6–7,5; mạch 5: 6,5–7,5; mạch 6: 4,5–7; mạch 7: 4,5–6,5). Phân loại theo `phan-loai-sb-v1.md` của điều phối viên. Mọi chỗ "không rút ra được" trong phần kể lại của tám báo cáo được sửa trên mặt trang; đề xuất không làm ở mục 18.

Đổi mã trang (mã mới dùng trong toàn bộ storyboard; mục 15, 16 giữ mã cũ):

| Mạch | Cũ → mới |
|---|---|
| 2 | `s02-04` (định nghĩa cực tiểu cục bộ) gộp vào `s02-03`; `s02-04` mới là "Ý tưởng: tìm kiếm chùm giữ $ef$ đỉnh" |
| 3 | `s03-06` ↔ `s03-08`, `s03-07` ↔ `s03-09` (CHÈN-HNSW ngay sau tính đúng, phân phối tầng ngay trước chi phí); `s03-10` cài đặt thay bằng "Chi phí: TÌM-HNSW và CHÈN-HNSW" |
| 5 | `s05-03` → `s05-04`, `s05-04` → `s05-05`, `s05-05` → `s05-06`; `s05-06` cài đặt bỏ; `s05-03` mới là "Ý tưởng: phần dư dùng chung bộ mã con" |
| 6 | `s06-05` (so sánh) gộp vào `s06-01`; `s06-05` mới là "Tổng kết: giả thiết cân bằng trên dữ liệu thật" |
| 7 | 03 → 08, 04 → 09, 05 → 10, 06 → 04, 07 → 05, 08 → 06, 09 → 07, 10 → 11, 11 → 12, 12 → 13; `s07-03` mới (lời giải 07.12, phần hai) |

| Báo cáo | Xử lý | Chỗ sửa chính |
|---|---|---|
| mạch 6 (ưu tiên 1) | chấp nhận A1–A8 trong 9 trang: câu hỏi trung tâm và ba bước loại trên hình S21 (hiện dần) trước bảng; `s06-02` kể cách chạy từng thuật toán với hình chuỗi cải tiến S23; `s06-03` bảo đảm và giả thiết, hai công thức có chú giải; `s06-04` bất biến và chi phí, sửa hàng TÌM-IVF-PQ; Tình huống 07.2 thành trang `s06-05` với S24 và công thức danh sách lệch; `s06-06` hình ước S25, lời câu hỏi "ước của 3072"; `s06-07` ba câu mới, không câu nào đưa kiến thức mới | `s06-00`–`s06-07` |
| mạch 7 (ưu tiên 2) | chấp nhận: thứ tự bài theo mục; mỗi lời giải có hình hay bảng có nhãn (S26–S30); cách tính và lý do trên mặt trang (K3, K5, K6, K8, K9); mô hình của $F$ và giả thiết cân bằng (T2, T7); đề và lời giải 07.14 cùng dạng (T4); lead `s07-00`. H6 làm thành sơ đồ không số S30 (số minh họa không có trong ghi chú). Bác bỏ H5, H4, H7, hàng VQ 32 bit (mục 18) | `s07-00`–`s07-13` |
| mạch 3 (ưu tiên 3) | chấp nhận: lead; kết luận trên `s03-01`; câu nối cạnh dài sang tầng ở `s03-02`; tập đã đo và tổng 12 ở `s03-04`; bảo đảm và không bảo đảm tách hai cột ở `s03-05`; trang chi phí mới thay cài đặt (Đ1); ý tưởng và lý do của phép chèn, bất biến ở trang chạy tay; lý do phân phối tầng; $B$ tách nghĩa, giới hạn $125{,}5$ TB ở `s03-11`; lời giải `s03-12` nói đúng nghĩa cận; thứ tự Đ12. Giữ câu hỏi mạch ở `s03-09` (mục 18) | `s03-00`–`s03-12` |
| mạch 4 (ưu tiên 4) | chấp nhận T1–T4, T6–T9, T13: mô hình 600 byte ở `s04-01`, bỏ tham chiếu tới trước; nguồn bộ mã (k-means) ở ghi chú diễn giả `s04-02`, `s04-10`; lý do VQ không đủ ở `s04-03` (hình S14); "4 cách ghép" ở S15; hình bảng tra S16b; câu hỏi mới A–D; bất biến trên bảng vết; tính đúng theo $\widetilde d$. T5, T10–T15 (tách `s04-11`, bỏ `s04-05`) không làm (mục 18) | `s04-00`–`s04-12` |
| mạch 5 | chấp nhận: lead nêu lý do; vì sao sót ở `s05-01`; nguồn tâm thô ở `s05-02`; trang ý tưởng mới với hình S31; $\hat y=\mu_i+\hat e$ và bảng ba điểm cùng mã ở `s05-04`; dòng "Mới:" trên listing; chạy tay bốn hàng; bỏ trang cài đặt; mô hình và cột so sánh quét mã PQ ở `s05-08`; câu hỏi bài tập nêu 20 ứng viên | `s05-00`–`s05-09` |
| mạch 2 | chấp nhận: lead có số; dòng lý do của Mệnh đề 07.4; bất đẳng thức tam giác có chú giải; định nghĩa cực tiểu cục bộ trên trang ví dụ; trang ý tưởng chùm với hình S5b; ký hiệu $\prec$ và "Nhắc lại:" ở listing; cột $\lvert V\rvert$ ở bảng vết; dòng bất biến; bộ nhớ và trường hợp trung bình ở `s02-12` (Đ9) | `s02-00`–`s02-13` |
| mạch 1 | chấp nhận: dòng heap ở `s01-02`; vai trò trong hệ thống thật ở `s01-05` (Đ14); công thức độ thu hồi có chú giải, sửa ngoặc S2; ý tưởng và chi phí QUÉT-ĐẦY-ĐỦ có chú giải; nhãn S3; tiêu đề hai trang ứng dụng nêu bài toán; cột vai trò đổi gì lấy gì (Đ15); mô hình ở `s01-12` | `s01-02`–`s01-13` |
| toàn bài | chấp nhận Đ1–Đ3, Đ5–Đ9, Đ12, Đ14–Đ16 và lead trang tiêu đề có số kế thừa (Đ10, viết thành câu khẳng định hay câu hỏi có số); Đ4, Đ11, Đ13 không làm (mục 18) | như các dòng trên |

## 18. Đề xuất vòng 1 chưa làm

Các đề xuất dưới đây chờ tác giả hay đã có quyết định ngược lại; không đưa lại vào vòng sau trừ khi tác giả yêu cầu.

| Báo cáo | Đề xuất | Lý do không làm |
|---|---|---|
| toàn bài Đ4 | thêm trang "Ý tưởng: ghép tâm con thành tập tích" ở mạch 4, lấy chỗ của trang cài đặt mạch 5 | chuyển trang giữa hai mạch là thay đổi cấu trúc; chỗ trống ở mạch 5 dùng cho trang ý tưởng phần dư (báo cáo mạch 5); ý tập tích nằm ở `s04-03` (hình S14) và S15 ("4 cách ghép") |
| toàn bài Đ11 | bỏ trắc nghiệm ở `s03-09`, đặt câu hỏi mạch ở trang chi phí | trang chi phí `s03-10` đã ở trần 40; câu hỏi `s03-09` có ba phương án sai ứng với ba nhầm lẫn thật (NT33) |
| toàn bài Đ13 | `s02-11` thành trang chạy tay ▶ | trang là câu hỏi của mạch, lời giải trên mặt trang; vết bốn lượt ở ghi chú diễn giả; hình chồng lớp thêm bốn tệp cho một lần chạy mà `s02-06`, `s02-07` đã chạy tay cùng thủ tục |
| mạch 4 T5, T10–T15 | tách `s04-11` thành hai trang, gộp `s04-05` vào trang thứ hai | đã quyết ở cổng (mục 14, điểm 2); thêm trang vượt trần 72 |
| mạch 1 | bài tập cuối mạch mở đầu | mạch mở đầu theo khung NT11; bước 10 chỉ áp dụng cho mạch thuật toán (NT-DSFA-14); trần 72 |
| mạch 1 | nhãn "cả LSH" trên S1 | băm nhạy cảm cục bộ chỉ xuất hiện ở mạch 6; nhãn đưa tên chưa định nghĩa vào mạch mở đầu |
| mạch 1 | hình lưới ở `s01-10` | trang câu hỏi trắc nghiệm, lời giải là một số; có hình thì trần 30 buộc bỏ phương án hay dòng lời giải |
| mạch 1 | nêu tên DiskANN | ghi chú 2d13b51 không dẫn hệ thống này (P1) |
| mạch 1, toàn bài | thẻ "bài toán 1 · mạch 2–3" trên S1 | số mạch trên hình là chỉ dẫn điều hướng (VP8, VP22); giữ "bài toán 1", "bài toán 2" |
| mạch 2 | "bộ nhớ tạm không giới hạn" ở `s02-12` | ghi chú không có phát biểu này (P1) |
| mạch 2 | hình nhỏ ở `s02-10` | trang "Tính đúng:" ở trần 50 không hình; thêm hình thì trần 30 |
| mạch 2 | tách thêm fragment trong `s02-06`, `s02-07` | mỗi trang đã có một fragment mỗi lượt (3 và 4 lượt); tách nữa thì một lượt thành hai bước không có trong ghi chú |
| mạch 5 | "nguồn 2: xem bài tập cuối mạch" ở `s05-07` | chỉ dẫn tới trang sau (VP22); nguồn thiếu thứ hai nêu trực tiếp trên `s05-07` |
| mạch 7 H4 | biểu đồ thanh "mã hóa $k^*D$" ở lời giải 07.15 | lời giải đã có bảng ba cấu hình; hình thứ hai trên cùng trang làm trần 30 |
| mạch 7 H5 | hình `tich-va-tu-do-slide.svg` | ví dụ do người rà dựng, không có trong ghi chú (P1, NT23: một ví dụ mỗi mạch) |
| mạch 7 H7 | hình thay hàng "phép tính" ở `s07-11` | trang đề bài; bảng số phép tính là dữ kiện tính được, hình không thêm thông tin |
| mạch 7, mục 3 | hàng VQ 32 bit ($2^{32}\cdot64$ số thực) ở lời giải 07.12 | `exercises.md` 8954d7a không có so sánh này (BT-DSFA-11: lời giải khớp `exercises.md`) |
| mạch 7 | so với mốc quét toàn kho trong lời giải 07.16 | `exercises.md` không có mốc này; dòng mô hình nêu $N=10^4$ và giả thiết cân bằng |
| mạch 7 | số đo của sổ thực hành ngoài ô đã dẫn (K10) | chỉ dùng số mà ghi chú và `exercises.md` dẫn; số khác cần kiểm nguồn, chờ tác giả |

## 19. Phản hồi vòng 2

Tám báo cáo rà vòng 2: `nhan-xet-claude-storyboard-{toan-bai,mach1..7}-2026-12-23-vong2.md` (điểm: toàn bài 8–9; mạch 1, 2, 5: 8–8,5; mạch 3: 7–7,5; mạch 4: 7–8,5; mạch 6: 6–8; mạch 7: 7–7,5). Phân loại theo `phan-loai-sb-v2.md` của điều phối viên; thứ tự sửa: mạch 6, mạch 3, mạch 7, mạch 4, rồi mọi chỗ "không rút ra được" của mạch 1, 2, 5 và toàn bài. Không đổi mã trang, không thêm hay bỏ trang (72 + 14). Tiêu đề đổi: `s01-11` "Ứng dụng của bài toán 1: đồ thị phân tầng (hierarchical navigable small world, HNSW)", `s01-13` "Ứng dụng của bài toán 2: lượng tử hóa tích (product quantization, PQ)", `s02-04` "Ý tưởng: tìm kiếm chùm (beam search), bề rộng $ef$", `s03-10` "Chi phí: TÌM-HNSW", `s07-10` và `s07-13` bỏ ", câu (c)". Hình mới S32 (`truc-U-slide.svg`, `s03-08`). Mỗi trang sửa ghi lý do ở trường "Quyết định" (cụm "vòng 2", kèm báo cáo).

| Báo cáo | Xử lý | Chỗ sửa chính |
|---|---|---|
| mạch 6 (ưu tiên 1) | chấp nhận: kể lại được từng thuật toán, bảo đảm và lý do đúng; liên kết ví dụ–toán | `s06-01` (nhãn S21 đủ số, ba bước loại có số); `s06-02` (hai tính chất chung thành công thức có chú giải; cột "Cách chạy" kể từng thuật toán bằng thao tác; S23 thêm tên phương pháp, nguồn thiếu, GIỮ-K-NHỎ-NHẤT gọi lại, bước dựng, mũi tên 125,5 TB); `s06-03` (bảo đảm: "tốt nhất trong tập đã đo"; PQ: "sai lệch ≤ sai số nén"; IVF: truy vấn dư riêng); `s06-04` (bất biến từng thuật toán, chi phí theo trường hợp, IVF đủ ba số hạng, HNSW nêu cận $4\log_2N$); `s06-05` (số hạng (3) $N/k_c$, dấu bằng, "×13" trên S24); `s06-06` (chú giải ba số hạng theo $n_c$, dòng thay số $2{,}0$ ms); `s06-07` câu 1 |
| mạch 3 (ưu tiên 2) | chấp nhận | `s03-01` (cung $a_4$–$a_8$ "không dùng": thêm một cạnh dài vẫn 6 bước); `s03-02` (định nghĩa tầng ngẫu nhiên, công thức $Y_h$, nhãn "chọn đều để đếm", "cạnh dài"); `s03-04` ($V_0$ trong bảng, "3 bước thay 6; 12 phép đo thay 9"); `s03-05` (bảo đảm và không bảo đảm hai hàng); `s03-06` (ý tưởng chèn, chi phí CHÈN-HNSW, chú thích listing); `s03-07` (bất biến gắn với bước); `s03-08` (hình S32 trục $U$, $\mathbb E[\ell]=\rho+\rho^2+\cdots$); `s03-09` (lý do dấu "≤"); `s03-10` (chỉ TÌM-HNSW; lý do của $4\log_2N$: mỗi tầng tối đa 1 bước, 4 phép đo; một đơn vị); `s03-11` (Mô hình số thực 4 byte, dòng giới hạn); `s03-12` |
| mạch 7 (ưu tiên 3) | chấp nhận: mỗi lời giải có hình hay bảng có nhãn; chỉ số mảng và phép ghép trên mặt trang; câu chữ bám `exercises.md` | lead `s07-00`; S26, S28, S29, S30 thêm nhãn; `s07-04`, `s07-05` (ánh xạ chỉ số vào công thức hiển thị); `s07-06`, `s07-07` (MSE "theo bài giảng", chú giải MÃ-HÓA-PQ); `s07-08`–`s07-10` (ranh giới tăng dần, "opt", "×16"); `s07-11` (`np` không phải nprobe); `s07-12` (16 + 8 byte, chú giải ba số hạng); `s07-13` (S30 bố cục ô như S18, "đo đúng: không giảm") |
| mạch 4 (ưu tiên 4, cân bằng trực giác–chứng minh) | chấp nhận: ngân sách vào Mô hình; nghĩa của $d_{(K)}$ và khe trên S12; $\hat x=c_1$; giới hạn VQ có kết quả "không lưu được"; cặp đối "lưu / tái dựng" trên S14; tổng theo đoạn ở S15; lý do của $k^*D$ và chi phí MÃ-HÓA-PQ (`s04-05`); nguồn của $0{,}2646$ và số lệch theo đoạn (`s04-07`); Đầu ra (`s04-08`); hai fragment mỗi lượt *chấm mã*, *giữ* (`s04-09`); dòng xếp lại (`s04-10`); bất biến ba bước, "mọi trường hợp", $\tC mk^*$ ô, so với quét đầy đủ (`s04-11`); khép vòng mã PQ của $q$ (`s04-12`); nhãn bước siêu dữ liệu | `s04-00`–`s04-12` |
| mạch 1 | chấp nhận các chỗ "không rút ra được": 4 byte và 1 TB trên S1; nghĩa của *có*, so cặp theo từ điển, lý do hàm riêng (chú thích trong cột phải listing `s01-07`); S3 trong suốt, cộng dồn, lớp 6 cho bước đảo; Mô hình `s01-09` chỉ giới hạn thời gian; `s01-11` một cột tham số chung (`efSearch`, `ef`, `hnsw.ef_search`), hai phía của đánh đổi; `s01-13` $m$, $\mathit{nbits}$ đo gì, bỏ `nprobe`; `s01-12` vẫn 10 ms, đơn vị 4 byte, "nén ít nhất"; mục 12 ghi chỗ lệch bước 10 | `s01-05`, `s01-07`, `s01-08`, `s01-09`, `s01-11`–`s01-13` |
| mạch 2 | chấp nhận: lỗi lượt 3 ở `s02-06`; vai trò của $C$ và lý do dừng (`s02-04`, S5b cùng cách vẽ, nhãn $ef=1$, $ef=3$); Hệ quả "vì (a), (b)" (`s02-09`); tiền đề "rời $W$ không quay lại" và Khởi tạo bằng QUÉT-ĐẦY-ĐỦ (`s02-10`); $s_{id}$ và hệ quả "đường dài, đo nhiều" (`s02-12`); $\lvert V\rvert$ thay $n_c$ (`s02-01`); danh sách kề trên `s02-02`; Đầu ra (`s02-05`); dòng so với đi tham lam (`s02-07`); nhãn S7; lead `s02-00` thành câu khẳng định | `s02-00`–`s02-12` |
| mạch 5 | chấp nhận: lead so với 10 ms; $d^2$ tới bốn tâm trên S18 và lớp 1 của S20; phản ví dụ $t\bmod4$ trên mười sáu điểm; nhãn S31; cột đối chứng "một bảng $\tilde q_1$", tọa độ truy vấn dư, đẳng thức với $e$, khung "gốc chung" thay nhãn "sai bảng" (`s05-04`); gốc heap trên các lớp và bước sắp kết quả (`s05-06`); ví dụ của nguồn 2 và QUÉT-MÃ-PQ ở trường hợp biên (`s05-07`); dữ kiện thay số, hàng $n_c$ và bộ nhớ $5{,}2$ TB (`s05-08`) | `s05-00`–`s05-09` |
| toàn bài | chấp nhận A2, A3, A5 (theo cách của báo cáo mạch 1), B2 (lead `s03-00`), các ý nhóm C ở `s02-01`, `s02-12`, `s03-02`, `s03-09`, `s04-03`, `s06-04`, `s06-05`, dải quy trình trên S1; A4 làm trên S21 (nhãn "băm (Bài 06)", ghi chú diễn giả), không trên S1 (mục 18); A1, B1, B3, B4 và hai ý nhóm C không làm (mục 20) | như các dòng trên |

Sau sửa: 72 + 14 trang; bộ đếm `chk-sb-dem-07.py` báo 0 trang vượt trần, trung vị phần giảng 30, cả deck 30; `chk-sb-dong-07.py` không báo; mọi dòng listing hai cột ≤ 38 ký tự (`cong/chk-cot.py`).

## 20. Đề xuất vòng 2 chưa làm

Các đề xuất dưới đây chờ tác giả hay trái một quy tắc; không đưa lại vào vòng sau trừ khi tác giả yêu cầu. Đề xuất đã ghi ở mục 18 không xét lại (nhãn "cả LSH" và thẻ "mạch 2–3" trên S1; `s02-11` thành trang ▶; tách fragment `s02-06`, `s02-07`; hàng VQ 32 bit của 07.12; mốc quét toàn kho của 07.16; H7).

| Báo cáo | Đề xuất | Lý do không làm |
|---|---|---|
| mạch 6, mạch 4 | chữ tiếng Việt trong chỉ số dưới của `\underbrace` thay `.formula-legend` | không có chữ tiếng Việt trong `\text{}` (NT32); chú giải giữ dạng (k) và `.formula-legend` |
| mạch 6 | dòng "Bộ nhớ: hình trang 6.1" | chỉ dẫn điều hướng (VP8, VP22) |
| mạch 6 | số độ thu hồi của mười sáu điểm ở bước 3 của S21 | ví dụ thứ hai trong mạch Tổng kết (NT23); độ thu hồi của kho lớn chỉ biết khi đo, có thể giảm khi mở thêm (Bài tập 07.16 (c)) |
| mạch 6 | câu tự kiểm tra 10,9 ms | ghi chú không có số này (P1) |
| mạch 7 | chứng minh hai dòng "MSE tăng theo $m$" ở lời giải 07.15 | `exercises.md` chỉ nêu nhận định của bài giảng 8 (BT-DSFA-11) |
| mạch 7 | số đo của sổ thực hành ở ô 99, ô 151–155 trên mặt trang | là câu (c), (d) làm ở nhà; lead `s07-00` nói chạy sổ ở nhà để kiểm |
| mạch 7 | hàng tỷ lệ lập bảng (%) ở lời giải 07.16 | `exercises.md` không có số này (BT-DSFA-11) |
| mạch 7 | số minh họa trên S30 | không có trong ghi chú và `exercises.md`; S30 giữ sơ đồ không số |
| mạch 3 | đồng bộ `storyboard-chung.md` | không thuộc phạm vi ghi của người viết storyboard; điều phối viên đồng bộ |
| mạch 3 | dùng lại hình ở `s03-10` | trang có hình thì trần 30, trang đang 40 |
| mạch 3 | "cạnh hai chiều; CẮT-BẬC có thể để lại cạnh một chiều" | ghi chú không có phát biểu này (P1) |
| mạch 4 | bỏ `.formula-legend` ở `s04-01` để bù số đếm | chú giải là thành phần bắt buộc của công thức trung tâm (NT31); số đếm bù bằng nhãn S12 |
| mạch 4 | tên "bảng của $x$" ở `s04-04` | trang có hình ở 29/30; tên này thêm 3 đơn vị |
| mạch 4 | nhãn "≈137 GB", "8 KB" trên S14 | hai số không có trong ghi chú (P1); cần bổ sung chú thích hình của ghi chú trước |
| mạch 4 | tách tốt nhất, xấu nhất cho phần heap ở `s04-11` | ghi chú chỉ nói "trong mọi trường hợp" (P1); mặt trang ghi đúng cụm này |
| mạch 4 | chuyển `s04-05` ra sau `s04-11` | đổi thứ tự cụm trong mạch không cần cho việc kể lại; giữ vị trí, ghi lệch có chủ ý ở mục 12 |
| mạch 1 | dòng "số thực 4 byte" và "hòa thì chỉ số nhỏ trước" trên `s01-02` | giữ trung vị phần giảng ≤ 30; hai ý nằm ở nhãn S1 ("4 byte mỗi số") và chú thích listing `s01-07` ("so cặp theo từ điển") |
| mạch 1 | câu "Chỉ mục phải chọn vài triệu véc-tơ đáng đo." trên `s01-10` | giữ trung vị phần giảng ≤ 30; câu nằm ở ghi chú diễn giả |
| mạch 2 | mở rộng "Nhắc lại:" ở `s02-05` | giữ trung vị phần giảng ≤ 30; chỉ thêm dòng Đầu ra |
| mạch 2 | thêm lý do vào từng hàng bảng cài đặt `s02-08` | giữ trung vị phần giảng ≤ 30; lý do ở ghi chú diễn giả |
| mạch 2 | hàng "bảy đỉnh" ghi "$ef=1$ (đi tham lam)" ở `s02-12` | trang ở trần 40 |
| mạch 5 | câu hỏi mạch mới "mở thêm $L_3$" ở `s05-06` | trang có hình ở 30/30; thêm câu hỏi và lời giải mới vượt trần |
| mạch 5 | lý do "vì sao không mã hóa $y$ trực tiếp" trên mặt trang `s05-03` | ghi chú không nêu lý do (P1); hình S31 ghi trục "0 tới 10" và "$-2$ tới 3" |
| mạch 5 | chuyển cột "Cách sửa" của `s05-09` vào lời giải | trang ở trần 40; ý "xếp lại không cứu được điểm chưa chấm" ở ghi chú diễn giả |
| toàn bài A1 | trang chạy tay "mười sáu điểm, bốn tầng" và gộp `s03-08`, `s03-09` | dữ liệu không có trong ghi chú (P1), ví dụ thứ hai của mạch 3 (NT23), gộp và thêm trang là đổi cấu trúc; lý do của $4\log_2N$ đặt trên `s03-10` |
| toàn bài B3 | lead `s04-00` nêu $12\,552{,}5$ byte | lead giữ "tối đa 600 byte thay 12 288" theo báo cáo mạch 4 |
| toàn bài B4 | sửa bảng mạch của `storyboard-chung.md` | không thuộc phạm vi ghi; mục 5 của storyboard này đã khớp S21 và có S32 |
| toàn bài C | ví dụ số một chiều trên tam giác S12 ($q=0$, $y=1$, $\hat y=1{,}3$) | ví dụ không có trong ghi chú (P1), ví dụ thứ hai của mạch 4 (NT23) |
| toàn bài C | bất biến `s04-11` dạng "như QUÉT-ĐẦY-ĐỦ" | làm theo báo cáo mạch 4 (ba bước Khởi tạo, Duy trì, Kết thúc) |


## 21. Phản hồi vòng 3

Lượt sửa cuối theo tám báo cáo `nhan-xet-claude-storyboard-*-2026-12-23-vong3.md`, ưu tiên mạch 6, mạch 7, mạch 3. Chỉ sửa mục nhỏ: chỗ "không rút ra được", nhãn, câu khẳng định của hình, giả thiết thiếu, số. Đề xuất cấu trúc ở mục 22. Đề xuất đã bác ở mục 18 và 20 không xét lại.

| Báo cáo | Chấp nhận (chỗ sửa) | Bác bỏ hay hoãn, lý do |
|---|---|---|
| mạch 6 (ưu tiên 1) | `s06-01`: "đạt ngưỡng" như ghi chú Mục 6; S21: "tăng nprobe" chạm đường 10 ms ("tới 10 ms"), băm ở mép trên có nhãn "thêm 8 byte mỗi bảng", nhãn "4 byte mỗi số", mô tả hình bỏ lần lặp "quét đầy đủ". `s06-02`: S23 nhãn hàng "· (1)", "· (2)", một hộp QUÉT-ĐẦY-ĐỦ rẽ hai nhánh, nhãn vai trò gộp tên phương pháp, nhãn ý tưởng mỗi hộp, hộp LẬP-BẢNG-TRA · CHẤM-MÃ, "dựng: tầng ngẫu nhiên", "dựng: gán danh sách". `s06-03`: nghĩa của $v_0$ ở ghi chú diễn giả. `s06-04`: bất biến $H$ "trong số đã đo", chi phí cân bằng "nhỏ nhất". `s06-05`: tiêu đề "giả thiết cân bằng khi đo", Mô hình "truy vấn cùng phân phối kho", S24 bỏ cột chồng và cột quét đầy đủ (số vào ghi chú diễn giả). `s06-06`: ký hiệu ba số hạng vào chỉ số dưới của `\underbrace`, fragment 4 "khi cân bằng" | chữ tiếng Việt dưới `\underbrace` (công thức bộ nhớ dưới bảng `s06-04`, công thức (1) của `s06-02`, vế trái ở `s06-05`, fragment 1 của `s06-06`): NT32; ô "mười sáu điểm" trên S21: đã bác ở mục 20; "điểm vào ở tầng cao nhất" trên mặt `s06-03` và hàng HNSW "tầng 0 tới $N-1$" ở `s06-04`: hai trang ở trần 60, cận đã có ở `s03-10`; "$10^{12}$ phép tính/s" và "so với $m=512$" ở `s06-06`: trang ở 58/60, mỗi ý thêm 4–6 đơn vị; câu 1 của `s06-07` viết lại: thêm 1 đơn vị, vượt trần 40; đổi chỗ `s06-03` ↔ `s06-04`: mục 22 |
| mạch 7 (ưu tiên 2) | `s07-00` theo NT-DSFA-17; `s07-01` "ô đếm từ 0; `d` $=64$"; tiêu đề `s07-04`, `s07-05` "tái dựng `xb[123]` (đếm từ 0)", câu (b) nêu ô 97 so gì; S29 dải "xb[123]", "khác ŷ₁₂₃"; `s07-06` trích dẫn bài giảng 8 vào ghi chú diễn giả, dòng nối 32 bit của 07.12 với 48 bit; `s07-07` bỏ "đo ở nhà (câu (c))"; `s07-08` câu nối đủ động từ, trích dẫn vào ghi chú diễn giả; S28 nhãn "$k_c^{\mathrm{opt}}$=128"; `s07-11` "cỡ danh sách trung bình", dòng `np`; `s07-12` $n_c=N/k_c\cdot\mathit{nprobe}$ trong công thức hiển thị; S30 nhãn "nguồn 1: không tăng", "nguồn 2: tăng được"; `s07-13` so $\widetilde d$ với $\widetilde d$ | hàng VQ 32 bit ở `s07-03`, chứng minh MSE ở `s07-07`, mốc quét toàn kho và tỷ lệ lập bảng ở `s07-12`: đã xét ở mục 18, 20 (BT-DSFA-11); "dãy $F$ giảm rồi tăng" ở `s07-10`: lời giải của `exercises.md` lập luận bằng ranh giới tăng dần (BT-DSFA-11); "(so ở 07.16)" ở `s07-08`: chỉ dẫn tới trang sau (VP22); câu (b) mới của `s07-06` "vì sao $m$ nhỏ cho MSE không lớn hơn": `exercises.md` chỉ hỏi thứ hạng theo nhận định của bài giảng |
| mạch 3 (ưu tiên 3) | `s03-10`: sửa câu sai "mỗi tầng tối đa 1 bước" (tầng 2 của ví dụ đi 2 bước): cận chỉ cho đường thẳng $N=2^n$, $Y_h$ là bội của $2^h$, tiền đề "điểm vào gần $q$ nhất ở $Y_{h+1}$", $\lvert V_h\rvert\le4$ trong công thức hiển thị, "chỉ tầng 0: tới $N$", Việc của sinh viên khớp mặt trang. S10: "K = ef = 3", "2 bước", "1 bước", "gần $q$ nhất", "chỉ thêm $a_6$". S8: khoảng cách tới $q$, $q$ trên hai hàng, "có ích". `s03-06`: câu cạnh dài một dấu hai chấm, `ep ← {đỉnh đầu của W}` như `s03-03`. S11: $x$ chỉ ở tầng $h\le\ell$. `s03-08`: RÚT-TẦNG thành công thức hiển thị, (3) dạng $\sum_{h\ge1}\Pr[\ell\ge h]$, chú giải "bản sao ở tầng trên", $\mathbb E[\ell]=1/15$, dòng "Rút độc lập với vị trí". `s03-09`: lý do của "$\le$" ($\mathbf 1[\lvert Y_9\rvert\ge1]\le\lvert Y_9\rvert$), $\Pr[L\le8]\ge0{,}854$, "TÌM-HNSW: $L+1\le9$ lời gọi". `s03-12`: $M_{\max0}=32$ rồi 24 trong đề | $K$ trên dòng dữ kiện `s03-04`: trang có hình ở trần 30, $K$ thành nhãn S10; "ngân sách" ở `s03-11`: vượt trần 40; ba chỗ sửa ở `s03-05`: trang ở 49/50; gộp bốn tham số của `s03-07` vào một khối KaTeX: một khối có bốn quan hệ (`chk-sb-dong-07.py`, INLINEREL); "vừa khi trung bình $\le32$ mã" ở `s03-12`: trang ở trần 40; đổi chỗ trang chi phí: mục 22 |
| mạch 1 | S3: bước vun lại heap ("nổi lên gốc", "chìm xuống", "gốc mới", "ở lại gốc"); listing `s01-07` chú thích "thay gốc, vun lại", dòng ≤ 34 ký tự; mục Quyết định của `s01-11` khớp mặt trang; số dòng `s01-07` "7; 10" ở mục 4.1 | nhãn "LSH: vẫn vượt" và thẻ "mạch 2, 3" trên S1: đã bác ở mục 18; dòng ý tưởng, chú giải `s01-07` và dòng Nhắc lại `s01-02` dài thêm: giữ trung vị phần giảng ≤ 30; `s01-11` viết lại hai dòng: vượt trần 40; `s01-13`, `s01-12` thêm chữ: hai trang ở trần 40 hay sát trần; `s01-10` câu lời giải dài hơn: đã bác ở mục 20; phương án A, B cho bài tập cuối mạch 1: mục 22 |
| mạch 2 | S5b khung $ef=1$ vẽ cùng cách khung $ef=3$ (hộp $W$, $C$, "chờ mở", "mở tiếp", "rời $W$"); S6 nhãn "$f$" mỗi lớp | dòng chữ mới ở `s02-04`, `s02-03`, `s02-05`, `s02-10`, `s02-01`, `s02-12`, `s02-08`: các trang ở trần (30, 40, 50) hay giữ trung vị; tách hàng 4 của `s02-07` thành hai lượt bấm: đổi cách chạy tay đã chốt ở §2 (mỗi lượt một fragment); "$\operatorname{recall@}2=0$" ở `s02-11`: số không có trong ghi chú (P1); `s02-11` thành trang ▶: mục 22 |
| mạch 4 | S15 bốn cách ghép dạng tổng; S16 nhãn "d² ước lượng", "d² đúng"; S14 nhãn "256⁴ = 2³²"; Đầu vào `s04-08` ghi $\mathit{ma}_1,\ldots,\mathit{ma}_N$; listing `s04-08` ≤ 34 ký tự | chữ tiếng Việt dưới `\underbrace` ở `s04-11`, `s04-03`, `s04-01`: NT32; bỏ `.formula-legend` ở `s04-01`, `s04-11`: đã bác ở mục 20 (NT31); dòng bộ nhớ thêm ở `s04-11`: trang ở 50/50; tên trục S12 "khoảng cách đúng", tiêu đề mới `s04-07`, hàng "xếp lại" và "không lấy căn" ở `s04-10`: hoãn, không ảnh hưởng kể lại; nhãn số một chiều trên S12: đã bác ở mục 20 |
| mạch 5 | `s05-06`: tọa độ phần dư $e(y)$ trong ô "Chấm $d^2$" (số của S31; đã tính lại cả tám giá trị, ví dụ $\tilde q_1-e(y_7)=(-2{,}5;0{,}5)$ cho $6{,}5$); nhãn "không giữ" của $y_4$ thuộc lớp 5; `s05-08`: $s_{id}=8$ trong dòng Mô hình, ô bộ nhớ "$(\tC m+s_{id})N=5{,}2$ TB; tâm thô $1{,}23$ GB"; listing `s05-05` ≤ 34 ký tự, nhãn `▷ giữ` đứng riêng | câu hỏi "mở thêm $L_3$" ở `s05-06`: đã bác ở mục 20; dòng kết mới ở `s05-04`, `s05-07`, `s05-02`: các trang ở trần; cột "Cách sửa" ở `s05-09`: đã bác ở mục 20; lý do "dùng chung" ở `s05-03`: ghi chú chưa có câu này (P1), mục 22 |
| toàn bài | 1.4 (1) `s03-10` như báo cáo mạch 3; (2) `s05-08` như báo cáo mạch 5; (3) `s01-11` mục Quyết định; C: `s06-05` chú giải (1) có giả thiết qua dòng Mô hình | A1 (trang mười sáu điểm), A4 (`s02-11` thành trang ▶): mục 22; A3 tiêu đề cột "Bề rộng chùm $ef$" ở `s01-11`: trang ở 39/40; "vài danh sách" ở `s01-13`: "danh sách" chưa học ở mạch 1 (quyết định vòng 2 của trang này); C `s02-12`, `s02-01`, `s04-03`: các trang ở trần; B: `storyboard-chung.md` ngoài phạm vi ghi (mục 22) |

Sáu trang tiêu đề mạch sửa theo NT-DSFA-17: bỏ dòng dẫn; dòng từ khóa liệt kê kiến thức sinh viên nắm được sau mạch, theo thuật ngữ ghi chú, không số hay đối tượng của ví dụ; ghi chú diễn giả nêu kết quả kế thừa, ý cốt lõi (nội dung của dòng dẫn cũ) và đầu ra.

Sau sửa: 72 + 14 trang; `chk-sb-dem-07.py` báo 0 trang vượt trần, trung vị phần giảng 30, cả deck 30; `chk-sb-dong-07.py` không báo; mọi dòng listing hai cột ≤ 34 ký tự, ≤ 14 dòng mỗi cột (`v2/chk-cot34.py`).

## 22. Đề xuất cho tác giả

Storyboard chốt sau 3 vòng. Các đề xuất dưới đây đổi cấu trúc, cần thêm nội dung vào ghi chú hay ngoài phạm vi của storyboard; chờ tác giả quyết.

| Nguồn | Đề xuất | Lý do đề xuất | Lý do chưa làm |
|---|---|---|---|
| mạch 3, toàn bài 4.3 | đưa trang chi phí TÌM-HNSW (`s03-10`) lên ngay sau `s03-05`; thứ tự mới: mã giả, chạy tay, tính đúng, chi phí truy vấn, hai trang CHÈN-HNSW, phân phối tầng, kho mười tỷ, bộ nhớ, bài tập | TÌM-HNSW đi trọn một vòng; trang chi phí đứng ngay sau ví dụ ba tầng | đổi thứ tự cụm và đánh số lại mã trang |
| toàn bài A1 | thay `s03-09` bằng trang chạy tay "đường thẳng mười sáu điểm, bốn tầng" ($q=13{,}4$, $K=ef=1$; bảng vết bốn tầng, 12 phép đo so với 15 của một tầng); câu hỏi mạch 3 chuyển sang trang này | sinh viên thấy được lập luận "mỗi tầng trên tối đa 1 bước" thay vì đọc nó | dữ liệu không có trong ghi chú (P1); ví dụ thứ hai của mạch 3 (NT23); cần thêm ví dụ vào ghi chú §3.2 trước |
| mạch 6 | đổi chỗ `s06-03` ↔ `s06-04` (bất biến và chi phí trước, bảo đảm và giả thiết sau) | giả thiết cân bằng của trang bảo đảm dẫn thẳng sang `s06-05` | đổi thứ tự trang của mạch Tổng kết |
| toàn bài A4, mạch 2 | `s02-11` thành trang chạy tay ▶ (bảng vết bốn lượt với $ef=2$, S7 bốn lớp, lời giải là fragment cuối) | câu hỏi của mạch 2 có lượt bấm, sinh viên đoán trước khi xem | đổi loại trang và quy ước fragment (§0 mục 5, §2); nêu lần thứ hai |
| mạch 1 | bài tập cuối mạch 1: (A) ghi ngoại lệ "câu hỏi `s01-10` thay bài tập cuối mạch, Bài tập 07.1, 07.2 ở bảng bài tập về nhà"; (B) gộp `s01-09`, `s01-10`, trang được giải phóng dùng cho Bài tập 07.2 | bước 10 của NT-DSFA-14 cho mạch mở đầu | (A) thuộc `storyboard-chung.md`; (B) đổi cấu trúc mạch 1 |
| mạch 5 | câu "mỗi danh sách một bộ mã con thì phải học và lưu $k_c$ bộ; phần dư cho phép một bộ" trên `s05-03` | lý do "dùng chung" của mã hóa phần dư | ghi chú chưa có câu này (P1); cần sửa ghi chú trước |
| mạch 2 | "$\operatorname{recall@}2=0$" ở lời giải `s02-11` | áp dụng công thức trung tâm của mạch trên đồ thị bảy đỉnh | số không có trong ghi chú (P1) |
| mạch 7 | "Hiệu tăng theo $k_c$ nên dãy $F$ giảm rồi tăng: chỉ cần so cặp kề." ở `s07-10` | nêu lý do của cách chọn theo ranh giới | lời giải `exercises.md` không có câu này (BT-DSFA-11) |
| mạch 3, mạch 7, toàn bài B | đồng bộ `storyboard-chung.md`: mô tả `s03-10` bỏ "12 so với 9"; trang đầu tiên của $m_L$ là `s03-06`; nhãn bước của `s03-08`, `s03-09`; hàng mạch 3 cột "Đầu ra" thêm cận $4\log_2N$ và "$L+1\le9$ lời gọi"; liên kết 6 → 7 theo thứ tự bài mới; ngoại lệ §0.4 sửa thành 34 ký tự | khớp storyboard này | ngoài phạm vi ghi của người viết storyboard; điều phối viên đồng bộ |
