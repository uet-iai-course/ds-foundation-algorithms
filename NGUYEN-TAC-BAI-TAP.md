# Nguyên tắc bài tập dùng chung (BT1–BT13)

> Bản gốc: `shared/docs/nguyen-tac-bai-tap.md` của workspace `lectures/`. Mỗi học phần giữ một bản chép giống hệt từng byte ở gốc repo, tên `NGUYEN-TAC-BAI-TAP.md`, do `tools/docs/sync_shared_docs.py` chép. Không sửa bản chép trong học phần: sửa bản gốc, chạy script, kiểm `--check`, rồi commit bản chép ở từng học phần.

## 0. Phạm vi và thứ tự ưu tiên

- **Áp dụng cho** bài tập cuối mục trong `materials/lec-NN/lecture-note.md`, tệp `materials/lec-NN/exercises.md` và lời giải của chúng, ở mọi học phần viết ghi chú bài giảng. **Không áp dụng** cho học phần chuyển nguyên văn từ nguồn (ai-foundations). Trang bài tập trên bộ trang chiếu theo NT15 và NT24 của `NGUYEN-TAC-TRANG-CHIEU.md`.
- **Nguồn gốc.** Tệp này tổng hợp (2026-11-18) phần chung của các quy định bài tập trong `AGENTS.md` của math-4-AI, rl-plan, ds-foundation-algorithms, mục "Lecture notes" của `statistical-learning-theory/CLAUDE.md` và các quyết định của người dùng đã ghi; bản đó không đặt quy định mới. Sửa 2026-12-19 cùng đợt sửa `NGUYEN-TAC-GHI-CHU.md` (GC1–GC30): BT2 (bài tương tự sau ví dụ giải đủ) và BT9 (bài trộn, bài dùng kết quả bài trước).
- **Thứ tự ưu tiên:** yêu cầu của người dùng; rồi `NGUYEN-TAC-HOC-PHAN.md` của học phần (nguồn bài tập được phép, các mức, bảng mở đầu, ngoại lệ); rồi tệp này, `NGUYEN-TAC-GHI-CHU.md` và `NGUYEN-TAC-VAN-PHONG.md`; rồi các quy định cũ trong `AGENTS.md`, `CLAUDE.md`, mẫu và tệp prompt của học phần.

## 1. Vị trí và cấu trúc

- **BT1. Hai nơi đặt bài tập.** Bài tập cuối mục nằm trong ghi chú, ngay sau tiểu mục nó kiểm tra. Bộ bài giao chính thức của buổi học nằm trong `exercises.md`, theo mẫu `materials/_templates/exercises.md` của học phần. Hai tệp không lặp đề bài; `exercises.md` không chép lại bài tập hay chứng minh của ghi chú. Ghi chú còn giữ mục "Bài tập củng cố" đầy đủ hay chỉ một câu kèm liên kết tới `exercises.md`: theo `NGUYEN-TAC-HOC-PHAN.md`.
- **BT2. Bài tập cuối mục:** một đến ba bài `exercise` kiểm tra đúng mục tiêu của tiểu mục, mỗi bài kèm `hint` và `solution`. Sau ví dụ giải đủ của một thủ tục mới, bài đầu tiên là bài tương tự (khác số liệu hoặc bối cảnh), đặt ngay sau ví dụ khi được. Mục đã có ví dụ rút dần (GC23) và câu hỏi tự kiểm tra (GC27) phủ đủ mục tiêu của tiểu mục thì không bắt buộc thêm bài cuối tiểu mục.
- **BT3. Mở đầu `exercises.md`.** Đúng một heading cấp một (`# Bài tập Bài NN — Tên bài` hoặc dạng mẫu của học phần); một đoạn nêu quan hệ với ghi chú và bộ trang chiếu (bài nào giữ số hiệu và lời giải của ghi chú, bài nào chỉ có ở tệp này, bài nào là bài trên lớp), có liên kết; một bảng ánh xạ bài tập tới mục tiêu học tập hoặc tới mạch của bộ trang chiếu, dạng bảng theo mẫu của học phần. Các mục chia theo mức hoặc theo nguồn như mẫu của học phần quy định.
- **BT4. Số hiệu.** `Bài tập NN.k` dùng chung một bộ đếm với ghi chú; bài trong `exercises.md` tiếp nối sau bài tập cuối cùng của ghi chú. Không đánh lại số đã công bố: bộ trang chiếu và bài khác dẫn tới chúng. Bài lấy từ sách mang số hiệu của học phần; số gốc của sách ghi ở tiêu đề hoặc dòng nguồn (ví dụ `### Bài tập NN.k (UML Bài tập X.Y)`), không trình bày số của sách như số của học phần.

## 2. Đề bài, gợi ý, lời giải

- **BT5. Gợi ý và lời giải.** Mỗi bài có ít nhất một khối `::: hint` (nhiều gợi ý thì mỗi gợi ý một khối, mạnh dần, khi học phần cho phép) và một khối `::: solution` đầy đủ; cả hai gập mặc định. Tên gọi là "Lời giải", không "Đáp án". Lời giải viết theo GC22–GC23: từng bước, mỗi bước nêu căn cứ; bài nhiều câu chia "**Câu (a).**", "**Câu (b).**"; kết bằng kết luận ngắn hoặc dòng kiểm tra lại khi bài có số.
- **BT6. Đề bài tự chứa.** Đề nêu lại đủ dữ kiện ngay trong khối (GC23): dữ liệu viết bằng công thức hoặc mỗi điểm một dòng (VP12), không "với dữ liệu của Ví dụ 04.2". Đề mở bằng yêu cầu học tập ("Tính", "Xác định", "Chứng minh", "So sánh"); không câu hỏi tu từ, không lời bình, không câu nguồn gốc dữ liệu (VP5, VP18).
- **BT7. Lời giải tự viết.** Lời giải bài sách được viết bằng lập luận của học phần, theo ký hiệu của ghi chú. Sách hướng dẫn giải chỉ dùng để đối chiếu sau khi đã tự giải, không chép và không diễn đạt sát.

## 3. Nguồn và độ phủ

- **BT8. Nguồn truy vết được.** Mỗi bài có nguồn theo quy định nguồn bài tập của học phần (`NGUYEN-TAC-HOC-PHAN.md`): bài của giáo trình chuẩn (sách, số bài, mục, trang, đã kiểm trong bản PDF), bài gốc trong đề cương của tác giả, hoặc nguồn bài trên lớp đã được duyệt. Học phần nào cấm bài tự dựng hay câu hỏi lấy từ trang chiếu thì ghi rõ trong tệp đó. Nguồn chi tiết và mọi chỗ chỉnh so với sách (dịch, tách câu, rút gọn, đổi ký hiệu) ghi trong `review-log.md`.
- **BT9. Độ phủ mục tiêu.** Mỗi mục tiêu học tập của ghi chú có ít nhất một bài tập, trong ghi chú hoặc trong `exercises.md`. Mục tiêu không có bài phù hợp từ nguồn được phép thì dựa vào bài tập cuối mục của ghi chú và ghi lý do trong `review-log.md`. Các mức (thường là nhận biết; tính toán hoặc chứng minh; vận dụng) và số bài tối thiểu theo `NGUYEN-TAC-HOC-PHAN.md`.
  - Bộ bài của chương (trong `exercises.md`, hoặc trong câu hỏi ôn cuối chương khi nguồn bài được phép của học phần không có bài phù hợp) có ít nhất một bài trộn các loại bài của chương, đề không nêu thuộc mục nào, và ít nhất một bài cần một kết quả của bài trước.
  - Mục tiêu mức áp dụng trở lên không chỉ được đối chiếu bằng câu hỏi nhớ.
- **BT10. Nhất quán với ghi chú.** Ký hiệu, giả thiết, tên và số hiệu kết quả trong đề và lời giải trùng với ghi chú cùng bài. Bài dẫn kết quả nào thì kết quả đó đã có trong ghi chú của bài hoặc bài trước, dẫn bằng số hiệu.

## 4. Liên hệ với trang chiếu và kiểm định

- **BT11. Bài trên trang chiếu.** Trang "Bài tập: …" của bộ trang chiếu chỉ lấy từ bài tập của bài, giữ dữ liệu, câu chữ đề, kết quả và số hiệu (NT24). Bài có trên trang chiếu được đánh dấu theo mẫu của học phần (ví dụ "(trên lớp)" trong bảng "Bài tập về nhà" của deck, dòng "Trùng trang chiếu" kèm liên kết trong `exercises.md`), và lời giải trong tệp cho cùng kết quả với lời giải trên trang. Khi deck đổi đề hay kết quả, rà lại tệp bài tập; khi tệp bài tập đổi, rà lại deck.
- **BT12. Kiểm định.** Tác tử rà toán tự giải lại từng bài một cách độc lập và tính lại mọi con số; người rà kiểm BT1–BT11, VP và GC liên quan (`no-ai-slop` Detect); kết quả và quyết định ghi trong `planning/lec-NN/review-log.md`.
- **BT13. Công bố.** Liên kết "Bài tập" trên `index.html` chỉ có sau khi tệp đạt kiểm định; trước đó hiển thị `Chưa có`. Trình xem mở `material-viewer.html?doc=materials/lec-NN/exercises.md` (kèm `&deck=` khi bài có deck). Sau mọi sửa đổi, chạy script đồng bộ học liệu cục bộ của học phần (nếu có) và kiểm hiển thị ở 1600×900 và 390×844.
