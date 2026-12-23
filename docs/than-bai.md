# Phần thân bài

Abstract và introduction hứa một khung. Trang này xem phần còn lại giữ lời hứa đó ra sao.

## Tên bài

*EDWARD-NMT: Elastic Dimensions With Adaptive Routing and Dual-consistency for Neural Machine Translation*

Tên có hai nửa. Nửa trước để **nhớ**, nửa sau để **hiểu**. Nửa sau liệt kê ba phần rồi tới bài toán, nên chỉ đọc tên đã biết bài làm gì. Đổi lại, tên khá dài và không nói lợi ích. Lợi ích để dành cho khẩu hiệu ở A3.

## Related work: bốn đoạn, bốn thành phần

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S2.SS0.SSS0.Px1">Mở bản gốc tại đây</button>

| Tiêu đề nhỏ (dịch ý) | Ứng với phần nào của bài |
|---|---|
| MoE cố định và MoE co giãn | Chiều co giãn |
| Định tuyến động, tính toán thích ứng | Bộ định tuyến sigmoid |
| Tự chưng cất và nhất quán | Nhất quán kép |
| Chuyên gia dùng chung | DASE |

- **Chia theo thành phần của mình, không chia theo năm hay theo nhóm tác giả.** Người đọc thấy ngay công trình cũ nào liên quan tới phần nào.
- **Đoạn nào cũng kết ở phần của bài này.** Người đọc không phải tự hỏi "vậy bài này khác gì?".
- **Gọi tên công trình làm cùng lúc** và nói rõ khác ở điểm nào. Nói trước như vậy đáng tin hơn là để người phản biện tìm ra.

## Phương pháp

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S3.p1">Mở bản gốc tại đây</button>

**Mở bằng bản đồ.** Đoạn đầu mục 3 nhắc lại ba phần bằng (i), (ii), (iii), rồi chỉ sang Hình 1. Đây là lần thứ ba người đọc gặp danh sách này.

**Nền trước, mới sau.** Mục 3.1 trình bày MoE thường và kết bằng hai hạn chế, lần này viết bằng ký hiệu vừa định nghĩa. Vấn đề ở introduction giờ đã thành công thức. Các mục sau chỉ việc sửa công thức đó.

**Mỗi mục mở bằng lý do:**

| Mục | Câu mở làm gì |
|---|---|
| 3.2 Chuyên gia co giãn | Nói lấy cảm hứng từ đâu |
| 3.3 Định tuyến sigmoid | Mục đích: thoát khỏi top-k cứng |
| 3.4 Nhất quán kép | Nêu một khó khăn, câu sau giải |
| 3.5 DASE | Nêu một khó khăn, câu sau giải |

**Giải thích công thức bằng trường hợp.** Đây là chỗ hay nhất phần này. Sau hàm mất mát ở [mục 3.4](https://arxiv.org/html/2610.32115v1#S3.SS4.p2), bài xét hai trường hợp:

- Hai cỡ **khác nhau**: thành tự chưng cất, cỡ lớn dạy cỡ nhỏ.
- Hai cỡ **bằng nhau**: thành R-Drop, thứ người đọc đã biết.

Một công thức lạ được đưa về hai thứ quen. Người đọc hiểu công thức mà không phải biến đổi gì.

<span class="mau">Mẫu</span> When [condition 1], this reduces to [familiar thing 1]. When [condition 2], it becomes [familiar thing 2].
{ .dongmau }

**Câu ngắn quanh công thức.** Trung bình 16 từ mỗi câu, 37% số câu từ 12 từ trở xuống. Cùng với phần thiết lập, đây là mục có câu văn gọn nhất bài.

## Hình 1

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S2.F1">Mở bản gốc tại đây</button>

- **Đọc từ to tới nhỏ, trái sang phải:** cả mạng, rồi một lớp, rồi ruột từng loại chuyên gia.
- **Màu có nghĩa.** Chuyên gia Matryoshka màu cam, chuyên gia dùng chung màu hồng, ở hình lớn lẫn hình phóng to. Mắt tự nối hai chỗ.
- **Chú thích dẫn mắt.** Mỗi câu mở bằng một vị trí (trái, giữa, trên phải, dưới phải), rồi nói ở đó có gì và để làm gì.
- **Vẽ lồng nhau.** Bốn khối chồng lên nhau, to dần, là hình ảnh của "búp bê Matryoshka". Người đọc thấy được ý mà chữ phải tả dài.

Chỗ tiếc: hình dùng chữ *W* cho bề rộng, còn trong bài là *M* và *D*. Người đọc phải tự đổi.

## Kết quả

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S5.SS1.SSS0.Px2">Mở bản gốc tại đây</button>

**Hai đoạn đầu cùng một trình tự:** bảng nào → cỡ lớn nhất ra sao → các cỡ nhỏ ra sao. Đọc xong đoạn PhoMT và WMT-14 là biết cách đọc đoạn đa lĩnh vực. Trình tự này cũng chính là A6 rồi A7. Hai đoạn sau (OPUS-16, COMET) lại đi từ cỡ nhỏ lên cỡ lớn, nên người đọc phải chỉnh lại một nhịp.

**Số luôn đi cặp.** Khi nói tốn ít hơn, bài đặt hai con số cạnh nhau trong ngoặc, dạng *161M vs. 210M*. Người đọc không phải lật bảng để tìm mốc so sánh.

**Nói ra chỗ chưa thắng.** Có vài lần bài tự nhận chỗ yếu:

| Chỗ | Bài nhận điều gì |
|---|---|
| Mục 5.1, PhoMT | Chiều Việt-Anh chưa vượt mBART |
| Mục 5.2, thành phần | Bản đầy đủ làm cỡ XL giảm nhẹ so với bản chỉ có Matryoshka |
| Mục 5.2, độ co giãn | Cắt xuống dưới cỡ nhỏ nhất đã huấn luyện thì hỏng hẳn |
| Phụ lục A.6 | Mỗi bước huấn luyện tốn thời gian hơn MoE thường |
| Phụ lục B.1 | Bản S chậm hơn Transformer Base khi chạy từng câu trên CPU |

Hình thường gặp là *While [chỗ thua], [chỗ được]*. Người đọc thấy tác giả tự nói ra thì dễ tin các con số thắng hơn.

## Ablation: mỗi tiêu đề một câu hỏi

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S5.SS2.SSS0.Px1">Mở bản gốc tại đây</button>

Năm đoạn, năm câu hỏi: từng phần đóng góp gì, chuyên gia dùng chung nên định tuyến ra sao, chọn hàm mất mát nào, cắt ở cỡ chưa huấn luyện được không, bỏ hệ số bù thì sao.

Ba trong năm đoạn kết bằng *This confirms that...* hoặc *confirming that...*, nối con số với một kết luận. Nhờ đó người đọc biết bảng này dùng để *chứng minh điều gì*. Nhưng *confirm* là từ mạnh. Một ablation trên một benchmark thường chỉ đủ cho *suggest* hoặc *is consistent with*.

## Kết luận

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S6">Mở bản gốc tại đây</button>

Sáu câu, theo đúng thứ tự của abstract: tên và lời hứa, các phần, nhất quán kép, phạm vi, kết quả, ý nghĩa rộng hơn.

- **Có thêm một góc nhìn.** Câu 2 nói bài *tách* bộ nhớ tĩnh khỏi tính toán động. Abstract chỉ kể hai việc riêng. Kết luận cho thấy chúng là một ý.
- **Còn lặp.** Bốn bộ dữ liệu đã được kể ở A5, I4.1 và mục 4.1. Tới kết luận thì người đọc đã biết rồi.

## Hạn chế

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#Sx1">Mở bản gốc tại đây</button>

Ba hạn chế, mỗi cái một tiêu đề đậm: phạm vi kiến trúc, chiều co giãn, nén quá mức. Đoạn nào cũng đi theo ba bước: **đã làm tới đâu → chưa làm gì → hướng tiếp theo**.

Hạn chế thứ ba nhắc lại đúng thất bại đã thấy ở phần kết quả, nên người đọc thấy nó thật, không phải viết cho đủ mục.

## Phụ lục

- **Hướng dẫn làm lại từng bước.** [Phụ lục A.7](https://arxiv.org/html/2610.32115v1#A1.SS7) có bảy bước, mỗi bước một tên in đậm. Đây là kiểu phụ lục viết cho người *dùng*, không chỉ cho người phản biện.
- **Câu văn lỏng tay hơn.** Phụ lục B trung bình 22 từ mỗi câu, có câu hơn 70 từ. Những từ mạnh nhất như *exceptional, impressive, dramatically* chỉ xuất hiện ở đây.
