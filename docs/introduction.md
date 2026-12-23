# Phân tích introduction

Bốn đoạn và ba gạch đầu dòng, 374 từ.

| Đoạn | Nội dung |
|---|---|
| [1](#i1) | Bài toán, và vì sao MoE là hướng phù hợp |
| [2](#i2) | Hai hạn chế của MoE |
| [3](#i3) | Cách giải từng hạn chế |
| [4](#i4) | Kết quả |
| [Đóng góp](#dong-gop) | Kiến trúc, loss, kết quả thực nghiệm |

## Độ dài câu

--8<-- "nhip-intro.html"

Không có câu nào từ 35 từ trở lên. Đoạn 2 mở đầu bằng hai câu ngắn, 10 và 9 từ, để nêu vấn đề.

!!! note "Cách đọc trang này"
    Bấm **Mở bản gốc tại đây** để xem nguyên văn đoạn đó. Phần dưới mỗi nút tóm tắt từng câu bằng tiếng Việt, kèm vài từ khóa tiếng Anh.

## Đoạn 1: Bài toán { #i1 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S1.p1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I1.1</b> <span>Dịch máy phải xử lý ngôn ngữ và lĩnh vực rất khác nhau, <em>vì</em> dữ liệu huấn luyện vốn trộn lẫn. (24 từ)</span></li>
<li><b>I1.2</b> <span>MoE xử lý việc này bằng cách đưa mỗi token tới một số expert, nên mô hình lớn hơn mà lượng tính cho mỗi token vẫn vừa phải. (25 từ)</span></li>
</ul>

**Mở đầu rộng hơn abstract.** Abstract mở bằng MoE. Introduction mở bằng bài toán dịch máy, rồi mới giới thiệu MoE như một hướng giải.

**Nêu khó khăn kèm nguyên nhân.** I1.1 nêu khó khăn và giải thích nguyên nhân (*as...*) trong cùng một câu.

**Giới thiệu sớm một khái niệm quan trọng.** Cuối I1.2 nói tới *per-token computation* như một điểm mạnh của MoE. Ở đoạn 2, lượng tính cho mỗi token trở thành vấn đề thứ hai.

## Đoạn 2: Hai hạn chế { #i2 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S1.p2">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I2.1</b> <span><em>Despite...</em> MoE đạt kết quả tốt nhưng khó triển khai trên thiết bị yếu. (10 từ, câu chủ đề)</span></li>
<li><b>I2.2</b> <span><em>First,</em> phải giữ toàn bộ expert trong bộ nhớ. (9 từ, vấn đề 1)</span></li>
<li><b>I2.3</b> <span><em>While...</em> adapter gọn nhẹ có giảm được phần này, nhưng mô hình thu được <em>vẫn</em> cố định và gắn với từng phần cứng. (12 từ, cách đã có 1)</span></li>
<li><b>I2.4</b> <span><em>Second,</em> top-k dành cùng một lượng tính toán cho mọi token, dễ hay khó như nhau. (17 từ, vấn đề 2)</span></li>
<li><b>I2.5</b> <span><em>Although...</em> Neural Architecture Search tạo được các mạng con khác nhau, nhưng cần nhiều bước chuẩn bị phức tạp. (13 từ, cách đã có 2)</span></li>
<li><b>I2.6</b> <span><em>Consequently,</em> chưa có một khung chung để điều chỉnh cả bộ nhớ lẫn tính toán ngay lúc chạy. (17 từ, khoảng trống nghiên cứu)</span></li>
</ul>

Repo này đánh giá đây là đoạn đáng học nhất của bài. Chỉ đọc từ đầu câu đã thấy được lập luận:

> **Despite** ... **First** ... **While** ... **Second** ... **Although** ... **Consequently** ...

| | Vấn đề | Cách đã có và hạn chế |
|---|---|---|
| **Bộ nhớ** | I2.2 | I2.3 |
| **Tính toán** | I2.4 | I2.5 |
| **Kết luận chung** | I2.6 | |

**Vấn đề được nêu bằng câu ngắn.** I2.1 dài 10 từ, I2.2 dài 9 từ. Chi tiết nằm ở các câu sau.

**Ghi nhận ưu điểm của cách đã có, rồi mới nêu hạn chế.** I2.3 và I2.5 đều nói phương pháp trước làm được gì, rồi mới nói còn thiếu gì. Hai câu có cấu trúc giống nhau nhưng dùng hai từ nối khác nhau, *While* và *Although*.

**I2.6 nêu lý do cần bài này.** Từng vấn đề riêng lẻ đã được xử lý một phần. Điều còn thiếu là một cách xử lý *cả hai*, thể hiện qua từ *unified*. Không có câu này, bài dễ bị xem là ghép hai cải tiến không liên quan.

<span class="mau">Mẫu</span> Despite [strength], [approach] faces [difficulty]. First, [problem 1]. While [fix A] helps, it still [shortfall]. Second, [problem 2]. Although [fix B] can [benefit], it requires [cost]. Consequently, we lack [one thing that solves both].
{ .dongmau }

## Đoạn 3: Cách giải { #i3 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S1.p3">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I3.1</b> <span><em>To address...</em> Giới thiệu EDWARD-NMT và cho biết có <em>hai</em> kiểu thích ứng. (30 từ)</span></li>
<li><b>I3.2</b> <span><em>To overcome...</em> Về bộ nhớ: áp dụng ý tưởng Matryoshka cho kích thước của expert, để cắt được mạng con khi chạy. (24 từ)</span></li>
<li><b>I3.3</b> <span><em>To eliminate...</em> Về tính toán: thay top-k bằng router sigmoid, để mỗi token tự quyết định dùng bao nhiêu expert. (28 từ)</span></li>
<li><b>I3.4</b> <span><em>Finally, to ensure...</em> Để mạng con bị cắt nhiều vẫn dịch tốt: thêm loss dual-consistency. (28 từ)</span></li>
</ul>

**Bốn câu có cùng cấu trúc:** mục đích trước, kỹ thuật sau.

> To [mục đích], we [động từ] [kỹ thuật], [tác dụng].

Nhờ vậy, khi gặp từ *Matryoshka*, người đọc đã biết nó liên quan tới việc giảm bộ nhớ. So với cách viết ngược lại:

> We use Matryoshka-style nested widths inside each expert in order to reduce memory.

Câu này vẫn đúng, nhưng thuật ngữ lạ đến trước và lý do đến sau cùng.

**Dùng lại từ khóa của đoạn 2.** *Bottlenecks* có ở cả I2.1 và I3.2. *Rigid* có ở cả I2.4 và I3.3. Việc lặp từ giúp nối lời giải với vấn đề tương ứng.

| Vấn đề ở đoạn 2 | Từ được dùng lại | Lời giải ở đoạn 3 |
|---|---|---|
| I2.1-I2.2 bộ nhớ | *bottlenecks, memory* | I3.2 |
| I2.4 tính toán | *rigid, top-k* | I3.3 |
| (chưa nêu) | | I3.4 |

**I3.4 xử lý hệ quả của I3.2.** Cắt nhỏ mạng thì chất lượng có thể giảm. I3.4 thừa nhận điều này bằng cụm *aggressively truncated*, rồi nêu cách giữ chất lượng. Vì thế bài có hai vấn đề nhưng ba phần.

**Chọn động từ theo mức độ mới.** *Apply* dùng cho kỹ thuật đã có (kèm trích dẫn), *replace* cho phần được thay, *introduce* cho loss do bài đề xuất.

<span class="mau">Mẫu</span> To address this gap, we propose [NAME], which adapts in two ways. To overcome [problem 1], we apply [technique], allowing [effect]. To eliminate [problem 2], we replace [old] with [new]. Finally, to ensure [quality], we introduce [part 3].
{ .dongmau }

## Đoạn 4: Kết quả { #i4 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S1.p4">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I4.1</b> <span>Bốn bộ dữ liệu. (17 từ, giống A5 và có thêm trích dẫn)</span></li>
<li><b>I4.2</b> <span>Bản đầy đủ hơn Transformer Big, các bản nhỏ vẫn tốt. (17 từ)</span></li>
<li><b>I4.3</b> <span>Bản đầy đủ ngang với các MoE gọn nhẹ gần đây, bản nhỏ nhất hơn Transformer Base, tất cả lấy từ một checkpoint. (26 từ)</span></li>
<li><b>I4.4</b> <span>Dẫn vào danh sách đóng góp. (6 từ)</span></li>
</ul>

**Chỉ nêu bản lớn nhất và bản nhỏ nhất.** I4.3 không liệt kê cả bốn cỡ, nên câu gọn hơn.

**So sánh mỗi bản với một nhóm mô hình.** Bản lớn so với các MoE, bản nhỏ nhất so với Transformer Base.

**Điểm yếu:** đoạn này không có số. I4.1 lặp lại abstract, chỉ thêm trích dẫn. *Strong* và *highly capable* không cho biết tốt đến mức nào. Xem [gợi ý sửa](cho-vuong.md#khong-co-so).

## Danh sách đóng góp { #dong-gop }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S1.I1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b> <span><em>We propose...</em> kiến trúc, gồm cả phần expert co giãn và phần router. (19 từ)</span></li>
<li><b>2</b> <span><em>We formulate...</em> loss dual-consistency, dùng ngay trong lúc huấn luyện. (22 từ)</span></li>
<li><b>3</b> <span><em>We demonstrate...</em> một lần huấn luyện cho ra nhiều mạng con dùng được. (30 từ)</span></li>
</ul>

**Mỗi động từ ứng với một loại đóng góp:** *propose* cho kiến trúc, *formulate* cho loss, *demonstrate* cho kết quả thực nghiệm.

**Cách chia khác đoạn 3.** Đoạn 3 tách expert co giãn, router và loss thành ba câu. Danh sách này gộp hai phần đầu, để gạch thứ ba nói về kết quả.

## So sánh với abstract

| | Abstract | Introduction |
|---|---|---|
| Câu mở | Nói về MoE | Nói về bài toán dịch máy, rồi tới MoE |
| Hai vấn đề | Trong một câu | Mỗi vấn đề một câu, kèm một câu về cách đã có |
| Dual-consistency | Có nêu, chưa nói vì sao cần | Nói rõ: để mạng con bị cắt vẫn dịch tốt |
| Kết quả | Hai câu, không có số | Hai câu, không có số |

Nội dung chính giống nhau. Introduction giải thích thêm những chỗ abstract chỉ nói ngắn.
