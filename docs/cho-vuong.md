# Điểm cần cải thiện

Bài có bố cục tốt, nhưng vẫn có những chỗ không nên bắt chước. Các nhận xét dưới đây chỉ nói về cách viết. Câu gợi ý do trang này tự viết, số lấy từ các bảng của paper.

## 1. Thiếu số liệu trong abstract và introduction { #khong-co-so }

Trong 26 câu của hai phần này, không câu nào cho biết phương pháp hơn bao nhiêu. Các từ *strong*, *highly capable*, *improved* chỉ rõ nghĩa khi đọc tới mục 5.

Theo tôi, đây là điểm đáng sửa nhất, vì số đã có trong [Bảng 3](https://arxiv.org/html/2610.32115v1#S5.T3).

| Ý trong bài | Có thể viết |
|---|---|
| Bản đầy đủ đạt kết quả mạnh | With 161M active parameters instead of 210M, the full model gains 0.62 BLEU over Transformer Big on the multi-domain benchmark. |
| Bản nhỏ vẫn tốt | The smallest variant activates 57M parameters and still gains 0.49 BLEU over the 61M Transformer Base. |

Các số tham số trên là số được kích hoạt, chưa phải tổng số tham số phải lưu. Xem [lưu ý ở trang Abstract](abstract.md#goi-y).

## 2. Dùng nhiều từ khen { #tu-khen }

--8<-- "tu-khen.md"

Mật độ cao nhất là ở kết luận và abstract. Cả hai phần đều ngắn, nên bốn từ khen đã đủ làm tỉ lệ tăng cao. Tính theo số lượng thì phần kết quả nhiều nhất.

Trong cả bài, *highly* xuất hiện 15 lần, *robust* và các dạng của nó 12 lần, *seamless* và *seamlessly* 6 lần.

Có thể thử xóa từ khen xem nghĩa có đổi không. Bỏ *seamlessly* trong *seamlessly extracted* thì nghĩa không đổi. Bỏ *without any retraining* thì mất thông tin.

## 3. DASE không được giới thiệu từ đầu { #ba-hay-bon }

Abstract và phần phương pháp đều nói có *ba* phần mới. Bài còn một phần nữa là expert dùng chung theo hướng dịch (DASE). Phần này có một đoạn ở related work và một mục riêng ở phương pháp, nhưng không có trong tên bài, abstract hay introduction.

Có hai điều dễ gây thắc mắc:

- **DASE đóng góp đáng kể.** Theo [Bảng 7](https://arxiv.org/html/2610.32115v1#S5.T7), cỡ XL có DASE cao hơn khoảng 1,0 BLEU so với khi không có expert dùng chung.
- **Kết luận liệt kê khác.** Câu 2 của kết luận nêu ba thứ: expert co giãn, router và *DASE*. Dual-consistency được nói ở câu sau.

Một câu trong introduction có thể làm rõ:

> These three parts sit on top of a shared expert that is conditioned on the translation direction (Section 3.5).

## 4. Tên gọi chưa thống nhất { #nhieu-ten }

| Khái niệm | Các tên trong bài |
|---|---|
| Mạng con được cắt ra | *sub-network, variant, capacity view* |
| Bản lớn nhất | *full-capacity, full model, XL* |
| Bản nhỏ nhất | *smallest variant, most compact, S* |

Trong đoạn chọn loss, cụm *flagship capacity* dễ hiểu là bản lớn nhất, nhưng con số đi kèm là của cỡ **L**.

**Gợi ý:** chọn một tên cho mỗi khái niệm ở mục 4.2, nơi định nghĩa S, M, L, XL, rồi dùng tên đó tới hết bài.

## 5. Mức khẳng định chưa thống nhất { #muc-khang-dinh }

Khi so với các MoE khác, abstract và kết luận viết *matches or exceeds*, còn introduction viết *matches*. Trong các bảng kết quả, điểm trung bình của cỡ XL cao hơn các MoE được so.

**Gợi ý:** dùng cùng một mức khẳng định ở mọi phần, và nói rõ trên bộ dữ liệu nào.

## 6. Thông tin chưa khớp giữa các phần { #khung-lai }

Những chỗ dưới đây có thể chỉ do cách trình bày, hoặc do tôi hiểu chưa đúng ý tác giả. Người đọc kỹ sẽ cần thêm một câu giải thích.

| Vị trí 1 | Vị trí 2 | Câu hỏi |
|---|---|---|
| Mục 5.1: các mạng con đều hơn Transformer Big và mBART | Bảng 2: mBART cao hơn mọi bản ở chiều Việt-Anh. Bảng 3: bản S và M thấp hơn Transformer Big | Câu này đúng với những bản nào? |
| Mục 5.1 gọi OPUS-16 là *massively multilingual* | Phần Hạn chế xem việc mở rộng sang *massively multilingual* là hướng tương lai | Hai chỗ có cùng nghĩa không? |
| I4.2: hơn Transformer Big trên các benchmark | Bảng 3 không có số của Transformer Big ở OPUS-16 | Trên những benchmark nào? |
| Mục 4.2: mạng có 8 tầng | Số OPUS-16 ở Bảng 3 trùng với bản 6 tầng ở Bảng 12 | Bảng 3 dùng bản nào? |
| Phụ lục A.2: thay mọi tầng feed-forward | Phụ lục A.7: *every other*, tức cứ hai tầng thay một | Cách nào đúng? |
| Bảng 5: S dùng ít expert nhất trong bốn cỡ | Bảng 14 và Bảng 25: S dùng nhiều nhất | Thứ tự nào đúng? |
| Mục 5.1: bản S nhanh hơn XL 2,2 lần | Phụ lục B.1: bản S chậm hơn Transformer Base khi chạy từng câu trên CPU | Hai ý không mâu thuẫn, và mục 5.1 có dẫn tới Bảng 11. Có nên nói thẳng ở mục 5.1? |

**Gợi ý:** trước khi nộp, đặt cạnh nhau các con số và khẳng định xuất hiện từ hai lần trở lên để so.

## 7. Thiếu ví dụ cụ thể { #vi-du }

Bài vài lần nói tới độ khó của token nhưng không cho ví dụ token nào dễ, token nào khó. Có thể thêm một câu như:

> A comma and a rare medical term cost the same under top-k routing, although only one of them is hard to translate.

Đây là ví dụ minh họa của trang này. Paper không báo cáo router xử lý hai loại token đó ra sao.

## Nhận xét chung

Các điểm trên không làm thay đổi thứ tự trình bày: vấn đề, lời giải, kết quả. Theo tôi, đó là lý do bài vẫn dễ đọc. Khi sửa bản nháp, nên xem lại thứ tự ý trước, rồi mới tới số liệu và từ ngữ.
