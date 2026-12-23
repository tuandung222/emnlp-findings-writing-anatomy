# Chỗ còn vướng

Bài dễ theo nhờ **cấu trúc**. Ở mức **câu và từ**, bài vẫn có những chỗ không nên bắt chước. Các nhận xét dưới đây là về cách viết. Câu gợi ý do trang này tự viết, số lấy từ các bảng của paper.

## 1. Abstract và introduction không có số kết quả { #khong-co-so }

Trong 26 câu của hai phần này, không câu nào nói phương pháp hơn bao nhiêu. Người đọc gặp *strong*, *highly capable*, *improved*, nhưng phải đến mục 5 mới biết các từ đó nghĩa là gì.

Đây là điểm đáng sửa nhất, vì số đã có sẵn trong [Bảng 3](https://arxiv.org/html/2610.32115v1#S5.T3).

| Thay vì nói | Có thể viết |
|---|---|
| Cỡ lớn đạt kết quả mạnh | With 161M active parameters instead of 210M, the full model gains 0.62 BLEU over Transformer Big on the multi-domain benchmark. |
| Cỡ nhỏ vẫn rất tốt | The smallest variant activates 57M parameters and still gains 0.49 BLEU over the 61M Transformer Base. |

## 2. Từ khen nhiều nhất ở chỗ ít bằng chứng nhất { #tu-khen }

Số từ khen trên mỗi 1.000 từ:

| Kết luận | Abstract | Introduction | Kết quả | Phương pháp |
|--:|--:|--:|--:|--:|
| 34 | 22 | 18 | 17 | 6 |

Phần phương pháp khen ít hơn hẳn, và đó cũng là một trong hai phần có câu gọn nhất. Cả bài có *highly* 15 lần, *robust* 12 lần, *seamless/seamlessly* 6 lần.

Phép thử nhanh: xóa từ khen đi, nghĩa có đổi không? Với *seamlessly extracted* thì không. Với *without any retraining* thì có. Giữ cụm sau, bỏ cụm trước.

## 3. Ba hay bốn phần mới? { #ba-hay-bon }

Abstract và phần phương pháp đều đếm *ba* phần mới. Nhưng bài còn phần thứ tư, chuyên gia dùng chung theo hướng dịch (DASE), được giới thiệu ở mục 3 bằng chữ *Additionally*.

Người đọc vướng vì hai lẽ:

- **Nó có vẻ quan trọng.** Theo [Bảng 7](https://arxiv.org/html/2610.32115v1#S5.T7), có DASE thì cỡ XL tăng khoảng 1,0 BLEU so với không có chuyên gia dùng chung. Đó là mức tăng lớn nhất cho một thành phần trong các bảng ablation trên benchmark này.
- **Danh sách ba phần bị đổi thành viên.** Câu 2 của kết luận kể ba thứ: chuyên gia co giãn, bộ định tuyến và *DASE*. Nhất quán kép sang câu sau.

Có thể gỡ bằng một câu trong introduction:

> These three parts sit on top of a shared expert that is conditioned on the translation direction (Section 3.5).

## 4. Một thứ, nhiều tên { #nhieu-ten }

| Thứ được nói tới | Các tên trong bài |
|---|---|
| Mạng cắt ra | *sub-network, variant, capacity view, nested width* |
| Cỡ lớn nhất | *full-capacity, full model, XL, flagship* |
| Cỡ nhỏ nhất | *smallest variant, most compact, highly compressed, S* |

Mỗi tên đều hiểu được, nhưng người đọc phải tự xác nhận chúng là một. Chỗ dễ nhầm nhất là *flagship capacity* trong đoạn chọn hàm mất mát: con số kèm theo lại là của cỡ **L**, không phải XL.

**Cách gỡ:** chốt một tên cho mỗi thứ ở mục 4.2 (nơi định nghĩa S, M, L, XL) rồi dùng đúng tên đó tới hết bài.

## 5. Mức khẳng định thay đổi giữa các phần { #muc-khang-dinh }

So với các MoE khác, abstract và kết luận nói *matches or exceeds*, còn introduction nói *matches*. Các bảng kết quả thì cho thấy điểm trung bình của cỡ XL cao hơn các MoE được so. Người đọc kỹ sẽ hỏi: ngang hay hơn?

**Cách gỡ:** chọn một mức, dùng ở mọi nơi, và nói rõ trên bộ dữ liệu nào.

## 6. Chỗ người đọc kỹ sẽ khựng lại { #khung-lai }

Những chỗ dưới đây có thể chỉ do cách trình bày. Nhưng ai đọc chéo giữa các phần sẽ phải dừng để tự giải thích.

| Chỗ thứ nhất | Chỗ thứ hai | Người đọc sẽ hỏi |
|---|---|---|
| Mục 5.1 gọi OPUS-16 là *massively multilingual* | Phần Hạn chế để việc mở rộng sang *massively multilingual* cho tương lai | Đã làm hay chưa? |
| I4.2: hơn Transformer Big trên các benchmark | Bảng 3 để trống ô của Transformer Big ở OPUS-16 | Trên mấy benchmark? |
| Mục 4.2: mạng có 8 tầng | Số OPUS-16 ở Bảng 3 trùng với dòng 6 tầng ở Bảng 12 | Bảng 3 dùng bản nào? |
| Phụ lục A.2: thay *mọi* tầng feed-forward | Phụ lục A.7: *every other*, tức cách một tầng thay một | Làm lại theo cách nào? |
| Bảng 5: cỡ S kích hoạt ít chuyên gia nhất | Bảng 14 và 25: cỡ S kích hoạt nhiều nhất | Cột nào đúng thứ tự? |
| Mục 5.1 nói bản S nhanh hơn XL 2,2 lần | Phụ lục B.1: bản S chậm hơn Transformer Base khi chạy từng câu trên CPU | Sao không nói ở thân bài? |

**Cách gỡ:** trước khi nộp, dành một buổi chỉ để đọc chéo. Mỗi con số và mỗi khẳng định xuất hiện hai lần thì đặt cạnh nhau mà so.

## 7. Không có ví dụ nào { #vi-du }

Bài vài lần nói tới độ khó của token, nhưng không cho xem token nào dễ, token nào khó. Một ví dụ sẽ giúp nhiều hơn một tính từ:

> A comma and a rare medical term cost the same under top-k routing, although only one of them is hard to translate.

Ví dụ trên do trang này nghĩ ra để minh họa cách viết. Paper không báo cáo bộ định tuyến xử lý hai loại token đó ra sao.

## Vậy sao bài vẫn dễ đọc?

Vì các lỗi trên nằm ở **từ và câu**, còn thứ giữ người đọc là **thứ tự ý**. Từ khen thừa làm người đọc chậm lại một chút. Đặt sai thứ tự vấn đề và lời giải thì người đọc lạc hẳn.

Nếu chỉ có thời gian sửa một thứ trong bản nháp, hãy sửa thứ tự trước, từ ngữ sau.
