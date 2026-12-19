# Nguyên tắc ghi chú bài giảng dùng chung (GC1–GC26)

> Bản gốc: `shared/docs/nguyen-tac-ghi-chu.md` của workspace `lectures/`. Mỗi học phần giữ một bản chép giống hệt từng byte ở gốc repo, tên `NGUYEN-TAC-GHI-CHU.md`, do `tools/docs/sync_shared_docs.py` chép. Không sửa bản chép trong học phần: sửa bản gốc, chạy script, kiểm `--check`, rồi commit bản chép ở từng học phần.

## 0. Phạm vi và thứ tự ưu tiên

- **Áp dụng cho** `materials/lec-NN/lecture-note.md` của mọi học phần viết ghi chú bài giảng. **Không áp dụng** cho học phần chuyển nguyên văn từ nguồn (ai-foundations).
- **Nguồn gốc.** Tệp này tổng hợp (2026-11-18) phần chung của "Tiêu chuẩn giáo trình cho ghi chú bài giảng" trong `AGENTS.md` của math-4-AI, rl-plan, ds-foundation-algorithms, mục "Lecture notes" của `statistical-learning-theory/CLAUDE.md` và các quyết định của người dùng đã ghi (ngày ghi trong từng mục). Tệp không đặt quy định mới.
- **Thứ tự ưu tiên:** yêu cầu của người dùng; rồi `NGUYEN-TAC-HOC-PHAN.md` của học phần (mẫu chương, độ dài, giáo trình chuẩn, nhãn, ngoại lệ đã khai báo); rồi tệp này và `NGUYEN-TAC-VAN-PHONG.md`; rồi các quy định cũ trong `AGENTS.md`, `CLAUDE.md`, mẫu và tệp prompt của học phần. Khi một câu trong tiêu chuẩn cũ trái với giọng tác giả (VP11–VP24), giọng tác giả thắng.
- **Ghi chú đã công bố** chưa đạt tệp này được sửa trong đợt rà soát có ghi nhật ký theo yêu cầu người dùng; không sửa hàng loạt chỉ vì tệp này ra đời.
- Văn phong theo `NGUYEN-TAC-VAN-PHONG.md` (VP1–VP25); bài tập theo `NGUYEN-TAC-BAI-TAP.md` (BT1–BT13); bộ trang chiếu dựng từ ghi chú theo `NGUYEN-TAC-TRANG-CHIEU.md` (NT1–NT28).

## 1. Bản chất của ghi chú

- **GC1. Chương giáo trình tự chứa.** Sinh viên có đủ kiến thức tiên quyết, đọc tệp từ đầu đến cuối, không mở trang chiếu, không nghe giảng, không tra cứu ngoài và không dùng công cụ hỗ trợ, phải hiểu được từng câu tại chỗ câu đó xuất hiện. Mọi quy tắc dưới đây phục vụ phép thử này.
- **GC2. Ghi chú là bản đầy đủ.** Bộ trang chiếu là bản làm rõ của ghi chú, không phải ngược lại; khi hai bên mâu thuẫn, ghi chú là chuẩn. Khi đang làm deck, lỗi của ghi chú chỉ được ghi thành đề xuất trong `review-log.md`, và ghi chú chỉ đổi khi tác giả đồng ý (NT3). Không chép ghi chú diễn giả thành ghi chú bài giảng; không viết "như trên trang chiếu", "đã nói trong bài", "xem bài giảng".
- **GC3. Tự chứa.** Mọi ký hiệu, giả thiết, đối tượng và kết quả được dùng đều được định nghĩa hoặc phát biểu trong cùng tệp, hoặc dẫn tới số hiệu cụ thể trong ghi chú của bài trước (`Định lý 03.2`) kèm phát biểu lại trong một câu đủ để dùng ngay. Không dẫn tới khối hay mục đứng sau để lấy nội dung (VP20); quy định chặt hơn về định nghĩa trước khi dùng, nếu có, nằm trong `NGUYEN-TAC-HOC-PHAN.md`.
- **GC4. Đầy đủ, không cắt cụt.** Mỗi lập luận viết hết các bước; mỗi ví dụ tính đến kết quả số và kiểm tra lại; mỗi bài tập có lời giải.

## 2. Trình bày theo ngữ cảnh

- **GC5. Vấn đề đi trước công cụ.** Mỗi mục `##` mở bằng bài toán cụ thể (dữ kiện, số liệu khi có) mà công cụ hiện có chưa giải được và nêu điều mục này làm rõ. Không mở mục bằng định nghĩa, công thức hay danh sách. Không mở một khái niệm trọng tâm bằng định nghĩa khi chưa có vấn đề và trực quan.
- **GC6. Công thức được bao bởi lời.** Trước công thức có câu nói công thức tính gì và vì sao cần; sau công thức có câu đọc công thức, nêu nghĩa từng thành phần và đại lượng thu được dùng vào đâu. Không để hai công thức đứng liền nhau mà không có câu nối. Công thức đứng tại chỗ được gọi tên (VP13).
- **GC7. Ký hiệu được gọi tên khi xuất hiện.** Lần đầu một ký hiệu xuất hiện, câu chứa nó nêu tên gọi, kiểu và miền ("chính sách $\pi(a\mid s)$ là phân phối trên $\mathcal A$ với mỗi trạng thái $s$"). Bảng ký hiệu đầu chương là chỗ tra lại, không thay cho câu giới thiệu tại chỗ. Khi ký hiệu của học phần khác ký hiệu của giáo trình chính, bảng ký hiệu nêu tương ứng một lần.
- **GC8. Mỗi bước suy diễn nêu lý do.** Mỗi dấu bằng hoặc bất đẳng thức đi kèm căn cứ: định nghĩa, giả thiết, kết quả số hiệu hay phép biến đổi nào. Không có "dễ thấy", "suy ra ngay" hay dấu ba chấm thay cho bước.
- **GC9. Phát biểu toán học có bản đọc bằng lời.** Sau mỗi định nghĩa và định lý có đoạn nói lại nội dung bằng tiếng Việt thường, nêu vai trò từng giả thiết và điều xảy ra khi bỏ một giả thiết, kèm ít nhất một ví dụ và một phản ví dụ hoặc trường hợp giới hạn. Dạng mẫu: câu mở "Hai giả thiết của định lý có vai trò riêng, và mỗi giả thiết bị bỏ đều có phản ví dụ", danh sách "Bỏ <giả thiết>: <phản ví dụ cụ thể>", rồi một câu chỉ ra bước nào của chứng minh dùng giả thiết nào. Ý nghĩa của một bảo đảm nêu ở dạng tích cực, vận hành (VP22).
- **GC10. Ví dụ cụ thể trước phát biểu tổng quát.** Mỗi khái niệm trọng tâm có một ví dụ số tính tay đứng trước định nghĩa hoặc định lý tổng quát, rồi được nhắc lại sau phát biểu để chỉ ra phát biểu bao hàm ví dụ ở chỗ nào. Ưu tiên ví dụ kinh điển của giáo trình chuẩn và một hai ví dụ xuyên suốt của chương.
- **GC11. Nhầm lẫn thường gặp được nói thẳng.** Ở mỗi khái niệm, nêu cách hiểu sai phổ biến và lý do nó sai, bằng phản ví dụ hoặc giả thiết bị vi phạm; có thể nêu bằng một "**Câu hỏi.**" theo VP17.
- **GC12. Hình được đọc trong văn bản.** Mỗi hình có đoạn trước hoặc sau nói cần nhìn điều gì và điều đó ứng với công thức hay kết quả nào; `alt` mô tả đủ nội dung toán học. Hình là SVG trong `<học kỳ>/img/lec-NN/`, vẽ lại với số liệu của chương, không chép hình (VP10).
- **GC13. Câu đủ thành phần, đoạn có luận điểm.** Không chép câu mảnh kiểu trang chiếu vào ghi chú. Mỗi đoạn có một luận điểm, tối đa khoảng bốn câu; không nối hai ý bằng dấu chấm phẩy hay "và" để tiết kiệm dòng; không quá một ngoặc đơn trong một câu. Danh sách dùng cho ý song song (VP11): các bước thuật toán, các giả thiết, các trường hợp, các kết luận (a), (b), (c). Định nghĩa hay kết quả có từ ba thành phần hoặc giả thiết trở lên: một câu dẫn ngắn và danh sách có nhãn đậm.

## 3. Móc nối

- **GC14. Đoạn móc nối có tên quan hệ và số hiệu**, viết thành văn xuôi có luận điểm, không thành dòng "Liên hệ: …":
  - khái niệm với khái niệm: ngay sau định nghĩa mới, nêu nó là trường hợp riêng, tổng quát hóa hay bổ sung cho gì, khác gì với khái niệm dễ nhầm; phát biểu bằng toán học khi được;
  - kết quả với kết quả: trước định lý, nêu kết quả cần trước đó; sau định lý, nêu nó mạnh hơn, yếu hơn hay mở rộng kết quả nào, đổi giả thiết nào và trả giá bằng gì; trường hợp riêng viết thành `corollary` và chỉ bước suy ra;
  - thuật toán với thuật toán: khi giới thiệu biến thể, nêu giới hạn cần khắc phục, thành phần thay đổi và hệ quả đối với chi phí, độ chính xác hoặc giả thiết; giữ ký hiệu chung để so sánh;
  - kết quả với thực hành: sau mỗi định lý hoặc thuật toán chính, một đoạn "Trong thực hành" nêu đối tượng của kết quả ứng với gì khi cài đặt, giả thiết được bảo đảm hay vi phạm ra sao, kết luận cho phép làm gì; không viết câu chung chung kiểu "kết quả này rất quan trọng trong thực tế";
  - tình huống áp dụng dẫn ngược số hiệu các định nghĩa, định lý, thuật toán nó dùng và nêu bước nào ứng với giả thiết nào.
- **GC15. Kết mục và chuyển mục bằng kết quả.** Cuối mỗi mục, một hoặc hai đoạn văn xuôi nêu kết quả đã có (dẫn số hiệu), điều còn thiếu hoặc giả thiết còn hạn chế, và vì sao cần bước tiếp theo. Không dùng nhãn "Kết mục", "Đích của mục", "Chuỗi suy luận"; không câu dẫn rỗng ("tiếp theo ta xét"); không dẫn số mục hay bài phía sau (VP20). Ở mỗi ranh giới mục, câu nối chỉ đặt ở một phía. Mở chương nêu kết quả cụ thể của bài trước mà chương xây tiếp (số hiệu, phát biểu lại một câu); điều chương sau xử lý tiếp chỉ nêu ở phần cầu nối cuối chương, và chỉ dẫn tới bài đã có trong kho.

## 4. Cấu trúc chương

- **GC16. Mẫu chương của học phần.** Mỗi học phần khai báo mẫu chương (thứ tự và tên các mục) trong `NGUYEN-TAC-HOC-PHAN.md` và `materials/_templates/lecture-note.md`. Thành phần chung của mọi mẫu:
  - tiêu đề cấp một `# Bài NN — Tên bài`, mỗi tệp đúng một heading cấp một; phần giới thiệu chương tối đa một đoạn ngắn hoặc bỏ;
  - **Mục tiêu học tập**: danh sách kết quả quan sát được, bằng lời, không ký hiệu mới, không số hiệu khối;
  - **Kiến thức tiên quyết**: mỗi mục một gạch đầu dòng mở bằng tên nhóm kiến thức in đậm kèm số hiệu trong ngoặc, rồi phát biểu lại kết quả trong một đến hai câu đủ để dùng ngay; câu đầu mục quy ước cách đọc số hiệu ("Số hiệu `03.k` chỉ ghi chú Bài 03");
  - **bảng ký hiệu** ba cột `Ký hiệu | Ý nghĩa | Miền hoặc kiểu`, chỉ gồm ký hiệu dùng xuyên suốt chương, với quy tắc "mỗi chữ giữ một nghĩa trong cả chương" và các quy ước đọc (chỉ số, dấu thập phân);
  - các mục nội dung đánh số `## 1.`, `## 2.`, …, mỗi mục ứng với một mạch của bộ trang chiếu;
  - tình huống áp dụng hoặc ý nghĩa, tác động và giới hạn; tóm tắt hoặc câu hỏi cuối buổi và cầu nối; bài tập (BT1); tài liệu đọc và tài liệu tham khảo (tác giả, năm, tên, chương hoặc mục, trang; mục nào của chương dựa trên nguồn nào).
- **GC17. Không có trong ghi chú:**
  - mục "Bản đồ chủ đề" hay bảng phân loại bốn nhóm `cốt lõi`, `cầu nối`, `bổ sung`, `đọc thêm` (người dùng 2026-11-04 và 2026-11-08 ở rl-plan, 2026-11-11 ở ds-foundation-algorithms): phân loại nằm trong `planning/lec-NN/outline.md`; ghi chú chỉ giữ chú thích `<!-- note-topic-id: … -->` khi học phần dùng chúng;
  - câu nguồn gốc số liệu và câu rào đón (VP18), kể cả câu quy ước sau bảng ký hiệu;
  - thời lượng giảng, mã trang, mã nội bộ, nhãn quy trình (VP8);
  - câu nói về trạng thái của chính văn bản (VP19).
- **GC18. Mẫu trình bày một khái niệm trọng tâm**, theo thứ tự, trong một hoặc nhiều tiểu mục `###`; các bước có thể gộp nhưng không đổi thứ tự, không bỏ:
  1. vấn đề: quyết định, giới hạn hoặc bài toán chưa giải được bằng công cụ trước, nêu bằng ví dụ cụ thể có số liệu khi có thể;
  2. trực quan: mở bằng "Một cách trực quan" hoặc "Về mặt ý tưởng", rồi nói thẳng bước tiếp theo ("Để làm rõ khái niệm này, xem ví dụ sau."), không câu "chưa phải định nghĩa" (VP19);
  3. định nghĩa (`definition`): đủ miền, kiểu, chiều của mọi đối tượng, chỉ số, quy ước kỳ vọng, giả thiết; ngay sau là đoạn diễn giải từng thành phần và một hai ví dụ hoặc phản ví dụ;
  4. kết quả (`theorem`, `proposition`, `lemma`, `corollary`) hoặc thuật toán (`algorithm`, có ví dụ chạy tay một bước hoặc một lượt đứng trước);
  5. chứng minh (`proof`);
  6. ví dụ có lời giải (`example`);
  7. nhận xét (`remark`): giới hạn áp dụng, nhầm lẫn thường gặp, điều thay đổi khi bỏ một giả thiết;
  8. một đến ba bài tập cuối mục (`exercise` kèm `hint` và `solution`), theo BT2.

## 5. Môi trường, phát biểu, chứng minh, ví dụ

- **GC19. Môi trường và đánh số.** Kiến thức trình bày bằng khối có nhãn và số hiệu; không trộn định nghĩa vào đoạn giải thích, không phát biểu kết quả bằng lời rồi bỏ dạng toán học. Một bộ đếm mỗi bài cho Định nghĩa, Định lý, Mệnh đề, Bổ đề, Hệ quả, Nhận xét, Thuật toán (`Định nghĩa 05.1`, `Định lý 05.2`); bộ đếm riêng cho Ví dụ và cho Bài tập. Số tăng theo thứ tự đọc. Nhãn và số hiệu đặt ở tiêu đề khối, tên quen thuộc trong ngoặc: `::: theorem Định lý 04.2 (Toán tử Bellman là ánh xạ co)`. Tham chiếu chéo dùng số hiệu, không "định lý ở trên". Vai trò: Bổ đề là công cụ chứng minh, Mệnh đề là sự kiện hẹp, Định lý là kết quả chính, Hệ quả là hệ quả trực tiếp.
- **GC20. Khối của trình xem.** Cú pháp `::: <loại> Tiêu đề tùy chọn` … `:::`, không lồng nhau, với các loại `definition`, `theorem`, `proposition`, `lemma`, `corollary`, `remark`, `algorithm`, `example`, `application`, `derivation`, `proof`, `exercise`, `hint`, `solution` (danh sách và nhãn tiếng Việt ở `DIRECTIVE_LABELS` trong `material-viewer.js` của học phần); `proof`, `hint`, `solution` gập mặc định. Thứ tự xử lý của trình xem: bảo toàn công thức → Marked → DOMPurify → khôi phục công thức → KaTeX. Loại khối hay vùng bổ sung của riêng học phần ghi trong `NGUYEN-TAC-HOC-PHAN.md`.
- **GC21. Phát biểu kết quả.** Mỗi phát biểu hình thức nêu tách riêng giả thiết và kết luận cùng loại bảo đảm (đẳng thức, xấp xỉ, kỳ vọng, xác suất cao, hội tụ; phụ thuộc vào tham số nào), và điều kiện áp dụng, phạm vi khi có; phân biệt $=$, $\approx$, $\propto$, hội tụ và tương đương. Không có tuyên bố hội tụ, tối ưu, không chệch hay ổn định thiếu giả thiết quyết định. Tên và số nhãn phần (ví dụ "Giả thiết." / "Kết luận." / "Bảo đảm." / "Điều kiện áp dụng." / "Phạm vi.") theo `NGUYEN-TAC-HOC-PHAN.md`.
- **GC22. Chứng minh.** Khối `proof` đứng ngay sau kết quả nó chứng minh và kết thúc bằng $\square$. Chứng minh dài hơn ba câu chia bước có nhãn đậm trên dòng riêng, nhãn gọi theo điều bước đó thiết lập (VP15); câu đầu bước nêu điều cần thiết lập, câu cuối nêu căn cứ. Chuỗi biến đổi nhiều hơn hai quan hệ đặt trong `$$\begin{aligned}…\end{aligned}$$`, mỗi quan hệ một dòng, căn cứ ở cột phải hoặc ở câu ngay sau. Phân chia trường hợp thành danh sách. Chứng minh dài hơn một trang tách bổ đề; chứng minh kỹ thuật dài có thể đặt ở phụ lục theo mẫu chương. Khi chứng minh vượt phạm vi học phần: ghi "Chứng minh nằm ngoài phạm vi học phần" kèm nguồn có số trang và một đoạn nêu ý tưởng chính; không phát biểu như thể đã chứng minh.
- **GC23. Ví dụ.** Khối `example`, `application`, `exercise` tự chứa tại chỗ (người dùng 2026-10-10): nêu lại đủ dữ kiện ngay trong khối (tham số, giá trị khởi tạo, dữ liệu, kết quả của bước trước mà khối dùng); không viết "với dữ liệu của Ví dụ 04.2" để người đọc tua lại; ví dụ nối tiếp mở bằng đoạn "Dữ kiện" chép lại giá trị cần dùng kèm số hiệu nguồn trong ngoặc. Ví dụ đi từng bước (người dùng 2026-10-30): mỗi bước một đoạn ngắn hoặc một dòng (tính gì, công thức hay kết quả số hiệu nào, thế số, kết quả, một câu về ý nghĩa của con số); không bỏ bước trung gian; không dồn thiết lập, nhiều phép tính và kết luận vào một đoạn. Kết quả số và một dòng kiểm tra lại ở cuối; với quy tắc cập nhật, ghi mục tiêu, sai lệch và giá trị mới trên ba dòng. Ít nhất một ví dụ tính tay được cho mỗi kết quả chính; khi bài có bài thực hành, thêm một ví dụ nối với môi trường của bài thực hành.
- **GC24. Tình huống áp dụng** (`application`): một bài toán cụ thể của lĩnh vực được giải trọn bằng công cụ của chương: nêu bài toán, mô hình hóa thành đối tượng của chương, kiểm các giả thiết, áp dụng kết quả hoặc thuật toán, diễn giải kết luận về bài toán ban đầu, nêu giới hạn bằng nguyên nhân (VP18). Số tình huống tối thiểu theo `NGUYEN-TAC-HOC-PHAN.md`.

## 6. Nguồn, thuật ngữ và kiểm định

- **GC25. Tham khảo giáo trình chuẩn.** Khi soạn hoặc sửa một mục, người soạn đối chiếu cách các giáo trình chuẩn của học phần (danh sách trong `NGUYEN-TAC-HOC-PHAN.md`) trình bày cùng chủ đề: thứ tự dẫn dắt, cách đọc định nghĩa và định lý, ví dụ kinh điển, hình chuẩn, nhận xét và cảnh báo, mức chặt chẽ. Ghi vào `review-log.md` giáo trình nào, mục nào đã tham khảo cho từng mục; khi đổi thứ tự so với giáo trình, ghi lý do. Tham khảo cách diễn giải, không dịch hay chép đoạn văn; trích dẫn theo tác giả, năm, mục, trang ở mục tài liệu tham khảo và tại chỗ khi lập luận, ví dụ hay hình lấy ý từ giáo trình. Sách hướng dẫn giải chỉ dùng để đối chiếu sau khi đã tự giải. Mô hình văn phong của tác giả (`../MAT1101/`, giáo trình *Học máy thống kê* `../SML-textbook-main.zip`) chỉ là mẫu giọng và thuật ngữ, không phải nguồn nội dung.
- **GC26. Kiểm định trước khi công bố.** Người rà lập bảng đối chiếu, ghi vào `planning/lec-NN/review-log.md`:
  - mỗi mục tiêu học tập có ít nhất một kết quả hoặc ví dụ và một bài tập tương ứng;
  - mỗi khái niệm trọng tâm đi đủ các bước của GC18; mỗi thuật toán có bước tính tay trước giả mã và hai bản cho kết quả nhất quán;
  - mỗi ký hiệu có trong bảng ký hiệu hoặc được gọi tên tại lần đầu; không dẫn tới khối phía sau (GC3);
  - mỗi kết quả có đủ các phần của GC21 và có chứng minh hoặc nguồn có số trang;
  - mỗi ví dụ có kết quả số và dòng kiểm tra; mọi con số được tác tử rà toán tính lại độc lập;
  - mỗi bài tập có `hint` và `solution` đầy đủ (BT5);
  - không có tham chiếu "xem trang chiếu", câu mảnh, bước suy diễn bị bỏ; chứng minh chia bước, chuỗi biến đổi trong `aligned`, trường hợp thành danh sách, đoạn diễn giải một ý một đoạn;
  - đoạn móc nối và "Trong thực hành" đúng GC14; kết mục đúng GC15;
  - không vi phạm VP18–VP23 (người rà dùng `no-ai-slop` Detect);
  - giáo trình đã tham khảo được ghi cho từng mục, không có đoạn dịch hay chép;
  - số hiệu liên tục, tham chiếu chéo trỏ đúng, khối không lồng nhau, render đúng ở 1600×900 và 390×844, cả khi in;
  - ký hiệu, giả thiết, ví dụ nhất quán với bộ trang chiếu, bài tập và bài thực hành cùng bài; khi trang chiếu đổi ký hiệu, giả thiết, ví dụ, kết luận hay thứ tự khái niệm thì rà lại ghi chú, bài tập và bài thực hành của bài đó.

  Ghi chú chỉ được liên kết từ `index.html` sau khi đạt kiểm định; trước đó hiển thị `Chưa có`. Sau mọi sửa đổi tệp Markdown, chạy script đồng bộ học liệu cục bộ của học phần (nếu có) và commit tệp sinh ra cùng Markdown. Quy trình đa tác tử, ghi nhật ký tác tử và kiểm tra trực quan theo `lectures/CLAUDE.md` mục "Sub-agents" và "Visual verification".
