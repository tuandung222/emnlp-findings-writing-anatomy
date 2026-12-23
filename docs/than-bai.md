# Các phần khác của paper

Trang này xem các phần sau introduction được viết ra sao, theo thứ tự trong paper.

## Tên bài

*EDWARD-NMT: Elastic Dimensions With Adaptive Routing and Dual-consistency for Neural Machine Translation*

Phần trước dấu hai chấm là tên để gọi. Phần sau liệt kê ba kỹ thuật và bài toán. Tên khá dài và không nói lợi ích. Lợi ích được nói ở A3.

## Related work

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S2.SS0.SSS0.Px1">Mở bản gốc tại đây</button>

| Chủ đề của từng đoạn | Phần tương ứng trong bài |
|---|---|
| MoE cố định và MoE co giãn | Kích thước co giãn |
| Định tuyến động, lượng tính thích ứng | Router sigmoid |
| Self-distillation và consistency | Loss dual-consistency |
| Expert dùng chung | DASE |

- **Mỗi đoạn ứng với một thành phần của phương pháp**, nên dễ thấy công trình nào liên quan tới phần nào.
- **Cả bốn đoạn đều kết thúc ở phần của bài này**, nói rõ điểm khác hoặc điểm mở rộng.
- **Có nêu tên công trình làm cùng thời gian** (MoSE) và điểm khác biệt.

## Phương pháp

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S3.p1">Mở bản gốc tại đây</button>

**Mở đầu bằng tổng quan.** Đoạn đầu mục 3 nhắc lại ba phần bằng (i), (ii), (iii), rồi dẫn tới Hình 1.

**Mô tả MoE thường trước khi thay đổi.** Mục 3.1 mô tả MoE thường và kết thúc bằng hai hạn chế, lần này có ký hiệu. Các mục sau thay đổi từng phần của công thức đó.

**Câu mở của mỗi mục:**

| Mục | Câu mở |
|---|---|
| 3.2 Expert co giãn | Nói ý tưởng lấy từ đâu |
| 3.3 Router sigmoid | Nêu mục đích: bỏ giới hạn của top-k |
| 3.4 Dual-consistency | Nêu một khó khăn, câu sau nêu cách giải |
| 3.5 DASE | Nêu một khó khăn, câu sau nêu cách giải |

**Giải thích công thức qua hai trường hợp.** Sau công thức loss ở [mục 3.4](https://arxiv.org/html/2610.32115v1#S3.SS4.p2), bài xét hai trường hợp:

- hai cỡ được chọn **khác nhau**: loss hoạt động như self-distillation. Bản lớn hướng dẫn bản nhỏ, còn bản nhỏ giúp điều chuẩn bản lớn;
- hai cỡ được chọn **bằng nhau**: loss trở về dạng tương tự R-Drop, một phương pháp đã có.

Cách này nối công thức mới với hai khái niệm đã biết. Theo tôi, đây là chỗ đáng học nhất của phần phương pháp.

<span class="mau">Mẫu</span> When [condition 1], this acts as [familiar thing 1]. When [condition 2], it reduces to [familiar thing 2].
{ .dongmau }

## Hình 1

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S2.F1">Mở bản gốc tại đây</button>

- **Bố cục đi từ tổng thể tới chi tiết:** bên trái là cách xếp các tầng, giữa là một lớp MoE, bên phải là từng loại expert.
- **Màu nhất quán:** expert Matryoshka màu cam, DASE màu hồng, ở cả phần giữa và phần bên phải.
- **Chú thích theo vị trí:** trái, giữa, trên phải, dưới phải.
- **Các khối xếp chồng, to dần** cho thấy các cỡ nhỏ nằm trong cỡ lớn.

Một điểm chưa khớp: hình dùng *W* cho kích thước của expert, còn phần chữ dùng *M* và *D*.

## Kết quả

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S5.SS1.SSS0.Px2">Mở bản gốc tại đây</button>

**Hai đoạn đầu có cùng trình tự:** bảng nào, bản lớn nhất ra sao, các bản nhỏ ra sao. Trình tự này giống A6 và A7. Hai đoạn sau (OPUS-16 và COMET) đi từ bản nhỏ tới bản lớn.

**Có chỗ đặt hai con số cạnh nhau,** ví dụ *161M vs. 210M*. Nhiều chỗ khác chỉ nói ít tham số hơn mà không kèm đủ hai số.

**Bài nêu cả những kết quả chưa tốt:**

| Vị trí | Điểm chưa tốt |
|---|---|
| Mục 5.1, PhoMT | Chiều Việt-Anh thấp hơn mBART. Phần chữ chỉ viết *highly competitive*, phải xem Bảng 2 mới biết là thấp hơn |
| Mục 5.2, các thành phần | Bản đầy đủ có điểm ở cỡ XL thấp hơn một chút so với bản chỉ thêm Matryoshka |
| Mục 5.2, độ co giãn | Chất lượng giảm mạnh khi cắt nhỏ hơn cỡ nhỏ nhất đã huấn luyện |
| Phụ lục A.6 | Mỗi bước huấn luyện lâu hơn MoE thường |
| Phụ lục B.1 | Bản S chậm hơn Transformer Base khi chạy từng câu trên CPU |

Các điểm này thường được đặt cạnh một điểm tốt, trong cùng câu hoặc ở câu kế bên.

## Ablation

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S5.SS2.SSS0.Px1">Mở bản gốc tại đây</button>

Có năm đoạn, mỗi đoạn kiểm tra một điều: đóng góp của từng thành phần, cách dùng expert chung, lựa chọn loss, khả năng cắt ở cỡ chưa huấn luyện, và hệ số bù độ lớn.

Ba trong năm đoạn kết thúc bằng *This confirms that...* hoặc *confirming that...*. Cách này cho biết bảng số dùng để ủng hộ kết luận nào. Tuy vậy, *confirm* là từ mạnh. Hai trong ba đoạn đó (expert dùng chung và hệ số bù độ lớn) chỉ dựa trên một benchmark, nên *suggest* sẽ an toàn hơn.

## Kết luận

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S6">Mở bản gốc tại đây</button>

Sáu câu, thứ tự gần giống abstract: tên và lợi ích, các phần, dual-consistency, dữ liệu, kết quả, ý nghĩa rộng hơn.

- **Có một cách nói chưa có trong abstract.** Câu 2 nói phương pháp *tách* bộ nhớ khỏi lượng tính toán. Ý này đã xuất hiện ở cuối mục 3.6.
- **Có phần lặp lại.** Bốn bộ dữ liệu đã được kể ở A5, I4.1 và mục 4.1.

## Hạn chế

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#Sx1">Mở bản gốc tại đây</button>

Ba hạn chế, mỗi hạn chế có tiêu đề riêng: phạm vi kiến trúc, chiều co giãn, nén quá mức. Mỗi đoạn nói đã làm tới đâu và hướng tiếp theo là gì. Hạn chế thứ ba nhắc lại đúng kết quả xấu đã nêu ở phần ablation.

## Phụ lục

- [Phụ lục A.7](https://arxiv.org/html/2610.32115v1#A1.SS7) hướng dẫn làm lại thí nghiệm theo bảy bước, mỗi bước có tên in đậm.
- Phụ lục B có câu dài hơn thân bài: trung bình 22 từ, câu dài nhất 70 từ. Các từ mạnh như *exceptional, impressive, dramatically* chỉ xuất hiện ở đây.
