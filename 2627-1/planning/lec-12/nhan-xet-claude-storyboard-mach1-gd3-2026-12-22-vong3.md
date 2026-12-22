# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach1-gd3-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc xong storyboard mạch 1, nhận xét lần trước, phần chung và §1 cùng Tình huống 12.1 của ghi chú. Báo cáo đầy đủ ở dưới.

# Rà storyboard mạch 1 "Mở đầu", Bài 12, bản v3

**Tóm tắt.** Bản v3 làm được phần lớn ưu tiên 1 của lần rà trước:
- Ở `s01-04b`, số 9 nay có nguồn ngay trong dòng hiển thị. Trang có bốn làn, trong đó có làn B+-Tree đệm rỗng 20,5 ms, và có định nghĩa bộ đệm.
- Ở `s01-07`, mô tả hình nay liệt kê mã của từng khối.
- Ở `s01-09`, trang nói rõ "mỗi điều kiện một chỉ mục", có tên dưới ô và hai nhãn số khối.
- Ở `s01-08`, số 3 có nguồn.

Còn năm chỗ sinh viên chưa kể lại được, xếp theo mức nặng:
1. **`s01-04b`:** trang không nói vì sao B+-Tree đọc **5** khối, và vì sao giữ **3 mức** trong bộ đệm thì chỉ còn **2** khối. Định nghĩa bộ đệm thiếu đúng vế cần dùng: khối đã có trong bộ đệm thì đọc lại không tốn I/O.
2. **`s01-06`:** quy tắc "khối rời thì mỗi khối một lần định vị" bị mất khi gộp chú giải vào dòng "Trực quan.". Đây là bước lùi so với v2. Hai dòng thay số 5 ms và 41 ms cũng không ghi chữ "liền", "rời".
3. **Truy vấn khoảng** vẫn không có ví dụ trên mặt trang (`s01-06`, `s01-05`). Các ký hiệu $A$, $v$, $lb$, $ub$ cũng chưa được giải nghĩa.
4. **`s01-09`:** không chữ nào nói "80 000" là lương.
5. **`s01-10`:** $k$ và $q$ chưa được định nghĩa. Ô "thông dụng nhất" không nêu vai trò nào.

Ngoài ra có một vấn đề dẫn dắt mới: `s01-04b` cho thấy B+-Tree có bộ đệm đạt 8,2 ms trước khi đặt câu hỏi trung tâm ở `s01-05`, nên một nửa câu hỏi đã có đáp án.

---

## Kể lại như sinh viên

*(Chỉ dựa trên mục "Mặt trang" và hình dự kiến.)*

### 1. Ý đồ của phần này

Bảng dữ liệu nằm trên đĩa, chia thành khối. Truyền một khối mất 0,1 ms. Mỗi lần đầu đọc nhảy tới chỗ mới mất 4 ms, bằng 40 lần truyền. Các khối liền nhau chỉ cần một lần định vị (`s01-02`, `s01-06`).

Hệ đăng ký môn học nhận 100 truy vấn mỗi giây, tức 10 ms cho mỗi truy vấn. Quét bảng `takes` 400 khối mất 44 ms, tìm nhị phân mất 36,9 ms, B+-Tree với bộ đệm rỗng mất 20,5 ms; cả ba đều vượt 10 ms. Chỉ B+-Tree giữ ba mức trên trong bộ đệm là đạt, 8,2 ms (`s01-04b`). Bài toán thứ hai là chọn theo nhiều điều kiện: giao các tập định danh trước, rồi chỉ đọc khối chứa phần giao (`s01-09`).

Phần này đi theo thứ tự: mô hình chi phí → ví dụ ngược trực giác trên 4 khối → ngân sách 10 ms trên `takes` → bài toán 2 → các cấu trúc này dùng ở đâu trong hệ thật → câu hỏi trung tâm.

→ Kể lại gần đủ. Ba chỗ **không rút ra được từ trang chiếu**:
- **`s01-04b`:** 5 khối của B+-Tree gồm những gì; "3 mức" là ba mức của cái gì; vì sao khối nằm trong bộ đệm thì không tốn thời gian. Định nghĩa trên trang chỉ nói bộ đệm "giữ các khối vừa đọc", không nói hệ quả.
- **`s01-05`, `s01-06`:** "khoảng" trông như thế nào. Trang chỉ có ký hiệu $lb\le A\le ub$, không có ví dụ và không giải nghĩa $A$, $lb$, $ub$.
- **`s01-05`:** sinh viên vừa thấy ở `s01-04b` rằng "B+-Tree, đệm 3 mức" đạt 8,2 ms, nên với một khóa, câu "cấu trúc nào…?" đã có đáp án. Trang không nói câu hỏi còn lại là gì (vì sao B+-Tree làm được, giá bao nhiêu khi bộ đệm rỗng, và khoảng, nhiều điều kiện thì sao).

### 2. Các phương pháp xuất hiện

**Quét tuyến tính** (`s01-07`, `s01-08`)
- *Ý tưởng:* đọc lần lượt các khối từ đầu cho tới khi gặp bản ghi.
- *Từng bước:* định vị một lần ở khối 1, đọc liền khối 1, 2, 3, 4; mã 76766 là mã đầu của khối 4.
- *Vì sao rẻ:* bốn khối liền nhau nên chỉ định vị một lần. **Rút ra được.**

**Tìm nhị phân trên khối** (`s01-07`, `s01-08`, `s01-04b`)
- *Ý tưởng:* mỗi lần đọc khối giữa đoạn còn lại, so khóa cần tìm với các mã trong khối, rồi bỏ một nửa.
- *Từng bước:* đọc khối 2, mã lớn nhất là 33456, nhỏ hơn 76766, nên sang phải. Đọc khối 3, mã lớn nhất 76543 vẫn nhỏ hơn, sang phải. Đọc khối 4 thì thấy. Mỗi bước có một dấu "định vị". **Nay rút ra được**, vì mô tả hình đã ghi mã từng khối.
- *Khác quét ở đâu:* đọc ít khối hơn (3 so với 4), nhưng phải so xong mới biết khối kế, nên mỗi khối một lần định vị: 12 ms so với 4 ms. **Rút ra được.**
- *Trên `takes`:* $\lfloor\log_2400\rfloor+1=9$ lần đọc rời. **Nay rút ra được**, nối với công thức của `s01-02`.

**B+-Tree, xem trước** (`s01-04b`)
- Sinh viên kể được: "B+-Tree đọc 5 khối, 20,5 ms, vẫn vượt; giữ 3 mức trong bộ đệm thì còn 2 khối, 8,2 ms, đạt".
- **Không rút ra được từ trang chiếu (`s01-04b`):**
  - vì sao là 5 (4 mức cây cộng 1 khối bản ghi);
  - "3 mức" là ba mức nào của cây mấy mức;
  - vì sao khối trong bộ đệm có chi phí 0;
  - vì sao ba mức trên luôn có sẵn trong bộ đệm (mọi truy vấn đều đi qua chúng).
- **Câu hỏi sinh viên sẽ đặt:** "sao không giữ cả bảng trong bộ đệm?" Ý "Giới hạn" của Tình huống 12.1 (cả bảng chỉ khoảng 1,6 MB) không có trên trang. Để ở ghi chú diễn giả thì chấp nhận được.

**Giao các tập định danh** (`s01-09`)
- *Ý tưởng:* mỗi điều kiện có một chỉ mục trả về một tập số thứ tự bản ghi. Giao các tập trước, rồi chỉ đọc khối chứa phần giao.
- *Từng bước:* hàng "Finance" tô ô 2 (Wu) và ô 9 (Singh); hàng "80 000" tô ô 9 (Singh) và ô 12 (Kim). Giao là ô 9, thuộc khối 3. Nếu đọc riêng theo điều kiện Finance thì phải đọc khối 1 và 3; giao trước thì chỉ khối 3. **Nay rút ra được.**
- **Không rút ra được từ trang chiếu (`s01-09`):** "80 000" là thuộc tính gì. Không chỗ nào trên trang có chữ "lương". Sinh viên cũng không tự kiểm được Wu, Singh thuộc Finance, vì hình chỉ có tên. Chỗ này nhẹ: hàng tô đóng vai đầu ra của chỉ mục, nên có thể chấp nhận.
- *Khác bài toán 1 ở đâu:* nhiều điều kiện thay vì một khóa; chi phí đếm theo số khối đọc. **Rút ra được.**

**Băm, trộn con trỏ, bitmap, chỉ mục đảo** (`s01-10`)
- Đây là bản xem trước, sinh viên chỉ biết tên và một vai trò ngắn. Chấp nhận được.
- **Không rút ra được từ trang chiếu (`s01-10`):**
  - "ít nhất $k$ trong $q$": $k$, $q$ chưa định nghĩa;
  - "B+-Tree: thông dụng nhất": đây không phải vai trò, sinh viên không biết nó dùng cho việc gì;
  - "băm: ít dùng trên đĩa": không có lý do.

### 3. Các công thức chính

| Công thức (trang) | Kể lại từ trang | Chỗ hổng |
|---|---|---|
| $b\,t_T+S\,t_S$ (`s01-06`) | (1) số khối truyền nhân 0,1 ms; (2) số lần định vị nhân 4 ms. Khối liền chung một lần định vị; một lần định vị bằng 40 lần truyền. | Trang không nói khi nào $S=b$: vế "khối rời, mỗi khối một lần" của v2 đã mất. |
| 44; 5; 41 ms (`s01-06`) | Cùng 10 khối, $S=1$ cho 5 ms, $S=10$ cho 41 ms. | Không ghi "400 khối liền", "10 khối liền", "10 khối rời". Sinh viên phải tự đoán $S=10$ ứng với trường hợp nào. |
| $0{,}4+4=4{,}4<12{,}3=0{,}3+12$, $3=\lfloor\log_24\rfloor+1$ (`s01-08`) | Phần định vị quyết định kết quả; số 3 lấy từ công thức tìm nhị phân. | Đủ. |
| $10$; $44$; $9\cdot4{,}1$; $5\cdot4{,}1$; $2\cdot4{,}1$ (`s01-04b`) | Ngân sách 10 ms; mỗi lần đọc rời 4,1 ms; số 9 có nguồn. | **Không rút ra được:** nguồn của 5 và 2. Các dòng `aligned` không có nhãn tên cách làm, sinh viên phải dò theo thứ tự làn. |
| $\{2,9\}\cap\{9,12\}=\{9\}$ (`s01-09`) | Giao hai tập; ô 9 ở khối 3; đọc 1 khối thay vì 2. | "80 000" không có tên thuộc tính. |

Ý 3 chưa làm được đầy đủ: còn hổng ở `s01-04b` (5 và 2) và ở hai dòng không nhãn của `s01-06`.

---

## Đề xuất của lần trước đã được thực hiện đến đâu

| Đề xuất trước | Trang | Đã làm | Đánh giá |
|---|---|---|---|
| A1: nguồn của số 9 | `s01-04b` | Có: $(\lfloor\log_2400\rfloor+1)(\ldots)=9\cdot4{,}1$ | **Tốt.** |
| A1: câu 8,2 ms giải thích "cây 4 mức, ba mức trên trong bộ đệm, chỉ đọc lá và bản ghi" | `s01-04b` | Một phần: có định nghĩa bộ đệm, không có "4 mức", "lá", "bản ghi" | **Chưa đạt.** Số 5 và 2 vẫn không có nguồn; định nghĩa bộ đệm thiếu vế "đọc lại không tốn I/O". |
| A2: bốn làn, có làn B+-Tree đệm rỗng 20,5 ms | `s01-04b` | Có | **Tốt.** So sánh nay ngang nhau và cho thấy "cấu trúc thôi chưa đủ". |
| A3: dòng `takes` 44 ms và câu tự kiểm tra 5/41 ms | `s01-06` | Có, gộp trong `aligned` | Tốt về số. **Bước lùi:** nhãn "liền", "rời" không có; quy tắc khối rời mất khỏi mặt trang khi gộp "Mô hình:" với "Trực quan.". |
| A4: mã hay `Kmin`–`Kmax` trên khối, dấu định vị, không ms | `s01-07` | Có: mã từng khối, dấu định vị; không ms | **Tốt.** Chưa thấy "ô 76766 viền đậm" (nhẹ). |
| A5: "mỗi điều kiện có một chỉ mục" | `s01-09` | Có | Tốt. |
| A5: tên dưới ô; "lương 80 000"; chú thích số khối | `s01-09` | Tên có; chú thích có (thành nhãn hình); "lương" **không** | Đạt phần lớn. |
| B1: ví dụ truy vấn khoảng | `s01-06` | Không (chuyển xuống ghi chú diễn giả vì chạm trần) | **Chưa đạt.** Người rà không thấy ghi chú diễn giả, và sinh viên cũng không đọc nó trên trang. |
| B1: vế "nhận thêm bản ghi" | `s01-06` | Có | Tốt; nối được với hàng "kiểm trùng khóa khi chèn" của `s01-10`. |
| B2: ô khóa chính "kiểm trùng khóa khi chèn" | `s01-10` | Có, thành hàng riêng | Tốt. |
| B2: ô băm có lý do "vì khoảng" | `s01-10` | Không: mặt trang "ít dùng trên đĩa" | Chưa đạt; mục "Quyết định" còn ghi "trên đĩa ít dùng vì khoảng", **lệch với mặt trang**. |
| B2: bỏ $k$, $q$ khỏi ô máy tìm kiếm | `s01-10` | Không | Chưa đạt. |
| B2: cột "Mạch" | `s01-10` | Bị bác | Chấp nhận quyết định; khi đó B3 càng nên làm. |
| B3: gắn mạch hay ví dụ vào từng loại truy vấn ở câu hỏi trung tâm | `s01-05` | Không | Chưa đạt; trang còn khoảng 10 từ dư (trần 40). |
| B4: $3=\lfloor\log_24\rfloor+1$ | `s01-08` | Có | Tốt. |
| Ưu tiên 3: chú giải $b\le b_r$; ghi thứ tự trang | `s01-06`, đầu mạch | Có | Tốt; đoạn "Thứ tự:" ở đầu mạch rõ ràng cho người dựng. |

---

## Vấn đề còn lại và đề xuất

### Ưu tiên 1: chỗ sinh viên chưa kể lại được

**P1. `s01-04b`: nguồn của 5 và 2; tách mỗi làn thành các lần đọc.** Đề xuất vẽ lại hình `takes-lookup-lanes-slide.svg` để mỗi làn được chia thành từng lần đọc, cùng cách chia hai màu của `s01-08`:
- **Làn "quét", 44 ms:** một đoạn định vị `term-b` dài 4 ms, nhãn "định vị", nối với một đoạn truyền `term-a` dài 40 ms, nhãn "400 khối liền".
- **Làn "tìm nhị phân", 36,9 ms:** 9 ô nhỏ bằng nhau, mỗi ô 4,1 ms, nhãn chung "9 lần đọc rời".
- **Làn "B+-Tree, đệm rỗng", 20,5 ms:** 5 ô 4,1 ms, dưới từng ô ghi "gốc", "mức 2", "mức 3", "lá", "bản ghi".
- **Làn "B+-Tree, đệm 3 mức", 8,2 ms:** 5 ô giống làn trên, nhưng ba ô đầu vẽ viền đứt, rỗng, độ dài 0, nhãn "trong đệm: 0 ms"; chỉ hai ô "lá", "bản ghi" đặc.
- Giữ vạch đứt "10 ms" và giữ việc chỉ làn cuối nằm trái vạch.

Mọi nhãn ≤ 5 âm tiết nên không tính vào trần. Hình này trả lời cả "5 là gì", "3 mức là gì" và "vì sao còn 2", không thêm chữ nào lên trang.

Kèm hai sửa nhỏ:
- **Định nghĩa bộ đệm:** "**Bộ đệm** (buffer): bộ nhớ giữ khối vừa đọc; đọc lại không tốn định vị, truyền." Thêm khoảng 5 từ, trang từ khoảng 22 lên khoảng 27, vẫn dưới trần 30.
- **Nhãn trong `aligned`:** mỗi dòng mở bằng một nhãn `\text{}` (công thức hiển thị không tính vào trần), ví dụ "quét:", "tìm nhị phân:", "B+-Tree, 4 mức + bản ghi: $5(\ldots)$", "đệm 3 mức: $2(\ldots)$".

**P2. `s01-06`: lấy lại quy tắc khối rời; ghi nhãn cho dòng thay số.**
- Trong khối `aligned`, ghi nhãn: "`takes`, 400 khối liền", "10 khối liền", "10 khối rời". Phần này không tính vào trần.
- Sửa dòng "Trực quan." thành: "Khối liền chung một lần định vị; khối rời, mỗi khối một lần. Một lần định vị bằng 40 lần truyền."
- Để bù khoảng 6 từ (trang đang ở trần 40), bỏ "**Đầu ra:** bản ghi thỏa". Cách khác: đưa "(1) truyền", "(2) định vị" vào chính `\underbrace` và bỏ dòng chú giải; chú giải $b\le b_r$ khi đó chuyển vào nhãn underbrace.

Quy tắc này là chìa khóa của câu hỏi `s01-07` và của số 9, 5, 2 ở `s01-04b`. Không thể để nó chỉ nằm ngầm trong số $S=10$.

**P3. Truy vấn khoảng: đưa ví dụ lên `s01-05`, giải nghĩa ký hiệu ở `s01-06`.**
- **`s01-05`** đang khoảng 30 từ, trần 40. Viết lại câu hai: "Cấu trúc nào chỉ ra khối cần đọc cho một khóa (ID = 76766), một khoảng (El Said ≤ tên ≤ Kim) hay nhiều điều kiện (Finance và lương 80 000)?" Ba ví dụ lấy từ hình cấu trúc chương của ghi chú. Hai trong ba đã có trên trang trước, nên câu hỏi trung tâm nối với ví dụ của mạch và mở trước mạch 2.
- **`s01-06`:** chú nghĩa ký hiệu ngay trong công thức nội dòng, ví dụ $\underbrace{A=v}_{\text{một khóa}}$ hay $\underbrace{lb\le A\le ub}_{\text{một khoảng}}$. Mỗi cặp `$…$` chỉ tính 1, nên gần như không tốn chữ.

**P4. `s01-05`: câu hỏi trung tâm đã bị `s01-04b` trả lời một nửa.** Đề xuất viết câu hỏi thành câu "làm thế nào" và nối thẳng với số của `s01-04b`:

"**Câu hỏi:** bảng 400 khối nhận 100 truy vấn mỗi giây, 10 ms mỗi truy vấn; B+-Tree có bộ đệm đạt 8,2 ms. Cấu trúc nào chỉ ra khối cần đọc, và giá bao nhiêu, cho một khóa, một khoảng hay nhiều điều kiện?"

Câu này dài hơn 20 từ, nên tách hai câu hay gộp với P3 cho vừa trần 40. Cách khác: đổi nhãn hai làn B+-Tree ở `s01-04b` thành "B+-Tree (mạch 2)". Như vậy làn đó là một lời hứa, không phải đáp án.

**P5. `s01-09`:** đổi nhãn hàng thứ hai của hình và nhãn underbrace thành "lương 80 000", nhãn hàng đầu thành "khoa Finance". Mỗi nhãn ≤ 5 âm tiết. Tùy chọn: dưới tên mỗi ô đã tô, ghi giá trị ("Wu · 90 000"…) để sinh viên tự kiểm được tập.

**P6. `s01-10`:**
- Ô B+-Tree: "thông dụng nhất" thành "tra khóa, khoảng; giữ khi chèn" (≤ 6 từ). Vai trò lúc đó nói về bài toán 1, đúng yêu cầu của bước 3.
- Ô băm: "tra khóa; trên đĩa ít dùng vì khoảng". Như vậy khớp với mục "Quyết định" của chính trang này.
- Ô máy tìm kiếm: "VÀ, HOẶC; chứa đủ vài từ khóa". $k$, $q$ để lại cho `s05-05`.

### Ưu tiên 2: nhỏ

- **`s01-07`:** dấu "định vị" trên hình câu hỏi (1 so với 3) cùng quy tắc ở `s01-06` gần như cho sẵn đáp án, nên hiểu nhầm "ít khối hơn thì nhanh hơn" khó lộ ra. Nếu muốn giữ tính dự đoán, đưa dấu định vị sang hình lời giải `s01-08`, nơi thanh thời gian đã tách màu, còn hình `s01-07` chỉ giữ hai đường đi. Nếu giữ như hiện nay, câu hỏi thành bài tính có lý do; cách này cũng chấp nhận được.
- **`s01-04b`:** dòng tìm nhị phân trên `takes` ngầm giả thiết tệp xếp theo khóa chính. Thêm "xếp theo khóa" vào câu "`takes`: 400 khối liền nhau, …" (khoảng 3 từ).
- **Nhất quán với phần chung:** `storyboard-chung.md` §0 mục 7 ghi `s01-10` có "năm hàng", còn storyboard mạch ghi sáu hàng. Cần sửa bên phần chung.
- **Bài tập tại chỗ:** câu tự kiểm tra 2 của §1 (Comp. Sci. và lương từ 80 000, kết quả $\{11\}$) có thể thành dòng "**Câu hỏi:**" cuối `s01-09` nếu còn chỗ. Nếu không, giữ ở ghi chú diễn giả.

---

## Kiểm trình tự NT-DSFA-14

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| 1 | Bước 2 của bài toán 1 chỉ có ví dụ truy vấn điểm. Bài toán nêu cả truy vấn khoảng nhưng mạch 1 không có ví dụ khoảng nào trên mặt trang. | `s01-06`–`s01-08` | vừa (P3) |
| 2 | Bước 3 (ứng dụng) của bài toán 1 dùng kết quả của bước đánh giá ở mạch 2 (B+-Tree 5 khối, bộ đệm 3 mức) trước bước ý tưởng, và không ghi nguồn của 5 và 2. | `s01-04b` | vừa (P1) |
| 3 | Câu hỏi trung tâm (khung NT11) đứng sau trang ứng dụng đã cho đáp án một khóa. Trình tự "bài toán → ví dụ → ứng dụng" giữ được, nhưng vai trò mở đầu của câu hỏi yếu đi. | `s01-04b` → `s01-05` | vừa (P4) |
| 4 | Ứng dụng của bài toán 1 tách đôi (`s01-04b` có số, hàng B+-Tree và băm ở `s01-10` có lời), bài toán 2 chen giữa. Bài toán 2 gộp bước 1 và 2 vào một trang, còn bước 3 của nó chỉ có lời, không có số tương ứng với Tình huống 12.1. | `s01-04b`, `s01-09`, `s01-10` | nhẹ; theo NT-DSFA-13(b) chấp nhận được |
| 5 | Bảng `s01-10` nêu vai trò của bốn cấu trúc chưa có bước ý tưởng; hai ô không nói vai trò (P6). | `s01-10` | nhẹ |
| 6 | Bước 4 (tính chất) không có, đúng thiết kế (mạch 2 và 4). Tuy vậy dòng "Trực quan." ở `s01-06` đã nêu trước tính chất "định vị đắt" mà `s02-01` mở lại; hai trang dùng số khác nhau (5/41 và 44/1 640), nên chấp nhận được. | `s01-06`, `s02-01` | không lệch |
| 7 | Bước 5–9 không có ở mạch 1, đúng thiết kế: QUÉT và TÌM-NHỊ-PHÂN-KHỐI chỉ xuất hiện trong ví dụ của bài toán, đi đủ vòng ở `s02-02`, `s02-03`. | — | không lệch |
| 8 | Bước 10 (bài tập cuối mạch) không có. Hai câu tự kiểm tra của §1 chỉ ở ghi chú diễn giả; dòng 5/41 ms của `s01-06` là câu 1 dưới dạng thay số, không phải bài để sinh viên làm. | sau `s01-10` | nhẹ; mạch mở đầu có thể miễn, hay đưa câu 2 lên `s01-09` |

---

## Điểm

Mục Kể lại làm được phần lớn, nhưng còn chỗ "không rút ra được" ở:
- `s01-04b`: số 5 và 2, chi phí 0 của bộ đệm;
- `s01-06` và `s01-05`: truy vấn khoảng, nhãn liền/rời;
- `s01-09`: "lương";
- `s01-10`: $k$, $q$.

Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa được 9. Ý 3 còn hổng ở `s01-04b` và `s01-06`, nên "Liên kết ví dụ–toán" cũng chưa được 9. So với lần trước:
- **Hiểu trực quan thuật toán** và **Trực quan hóa** tăng: hình bốn khối có mã, hình 12 ô có tên, bốn làn so ngang nhau.
- **Cân bằng trực giác–chứng minh** tăng: số 3 và 9 nay có nguồn công thức.
- **Ý đồ của mạch** giữ 8,5: đã có bốn làn nhưng câu hỏi trung tâm bị trả lời trước.
- **Mạch dẫn dắt** giữ 8,5.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8 |
