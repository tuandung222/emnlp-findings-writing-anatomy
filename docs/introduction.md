# Introduction, từng câu

Bốn đoạn và ba gạch đầu dòng, 385 từ. Phần này được viết theo một khuôn rất chặt, và đó là lý do nó dễ theo.

| Đoạn | Việc | Câu hỏi người đọc mang sang đoạn sau |
|---|---|---|
| [1](#i1) | Bài toán có thật, và đã có hướng giải | Vậy còn thiếu gì? |
| [2](#i2) | Hướng đó có hai chỗ cứng | Sửa thế nào? |
| [3](#i3) | Làm mềm từng chỗ, rồi giữ chất lượng | Có chạy được không? |
| [4](#i4) | Có, ở cả cỡ lớn lẫn cỡ nhỏ | Tóm lại đóng góp gì? |
| [Đóng góp](#dong-gop) | Một kiến trúc, một hàm mất mát, một bằng chứng | |

## Nhịp câu

--8<-- "nhip-intro.html"

Không có cột nào ≥35 từ. Hai câu 10 từ đứng cạnh nhau ở đầu đoạn 2, đúng lúc vấn đề được nêu ra.

!!! note "Cách đọc trang này"
    Bấm **Mở bản gốc tại đây** để xem nguyên văn đoạn đó ngay cạnh phần phân tích. Phần dưới mỗi nút kể lại *việc* của từng câu bằng tiếng Việt, kèm vài từ khóa tiếng Anh.

## Đoạn 1: Bài toán và hướng giải đã có { #i1 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S1.p1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I1.1</b> <span>Dịch máy phải xử lý ngôn ngữ và lĩnh vực rất khác nhau, <em>vì</em> dữ liệu huấn luyện vốn trộn lẫn. (26 từ)</span></li>
<li><b>I1.2</b> <span>MoE giải quyết việc đó: chia token cho từng chuyên gia, tăng sức chứa mà mỗi token vẫn tính ít. (26 từ)</span></li>
</ul>

**Mở thấp hơn abstract một bậc.** Abstract mở ngay ở MoE. Introduction lùi lại một bước, mở ở *bài toán dịch máy*, rồi mới đưa MoE vào như một câu trả lời. Vẫn là một câu chuyện, chỉ thêm một bậc thang cho người chưa quen.

**Mỗi câu tự mang theo lý do.** I1.1 có một vế *as...* (vì) ngay trong câu. Người đọc không phải hỏi "sao lại khó?", và tác giả không cần thêm câu thứ ba.

**Cài sẵn từ sẽ dùng.** Cuối I1.2 nhắc tới *per-token computation* như một điểm mạnh của MoE. Sang đoạn 2, chính lượng tính toán cho mỗi token lại thành vấn đề thứ hai. Từ này đã quen nên người đọc không khựng.

Đoạn chỉ có hai câu. Bài không kể lịch sử, vì độc giả EMNLP không cần.

## Đoạn 2: Hai chỗ cứng { #i2 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S1.p2">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I2.1</b> <span><em>Despite...</em> Tuy mạnh, MoE khó triển khai trên máy yếu. (10 từ, câu chủ đề)</span></li>
<li><b>I2.2</b> <span><em>First,</em> phải giữ mọi chuyên gia trong bộ nhớ. (10 từ, vấn đề 1)</span></li>
<li><b>I2.3</b> <span><em>While...</em> adapter gọn nhẹ có giúp, nhưng <em>vẫn</em> ra mô hình cố định cho từng phần cứng. (13 từ, chặn lối thoát 1)</span></li>
<li><b>I2.4</b> <span><em>Second,</em> top-k cứng nhắc: token dễ hay khó đều tốn như nhau. (18 từ, vấn đề 2)</span></li>
<li><b>I2.5</b> <span><em>Although...</em> tìm kiếm kiến trúc tự động có thể tạo mạng con, nhưng cần nhiều bước ngoại tuyến phức tạp. (14 từ, chặn lối thoát 2)</span></li>
<li><b>I2.6</b> <span><em>Consequently,</em> chưa có khung nào chỉnh được cả bộ nhớ lẫn tính toán ngay lúc chạy. (17 từ, khoảng trống)</span></li>
</ul>

**Đây là đoạn viết hay nhất bài.** Che hết nội dung, chỉ để lại từ đầu câu, bạn vẫn thấy được lập luận:

> **Despite** ... **First** ... **While** ... **Second** ... **Although** ... **Consequently** ...

Đoạn có hình 1 + 2 + 2 + 1: một câu chủ đề, hai cặp, một câu gom lại.

| | Vấn đề | Cách có sẵn, và vì sao chưa đủ |
|---|---|---|
| **Bộ nhớ** | I2.2 | I2.3 |
| **Tính toán** | I2.4 | I2.5 |
| **Gom lại** | I2.6: thiếu một khung chung cho *cả hai* | |

**Hai câu ngắn đặt đúng chỗ.** I2.1 và I2.2 đều 10 từ. Đây là lúc vấn đề xuất hiện lần đầu, nên câu phải nhẹ. Chi tiết để dành cho câu sau.

**Khen đủ một vế, rồi chỉ ra chỗ thiếu.** I2.3 và I2.5 đều thừa nhận cách có sẵn làm được gì, trước khi nói nó thiếu gì. Tác giả các bài kia không thấy bị chê, còn người đọc thì thôi hỏi "sao không dùng adapter?". Hai câu cùng một hình nhưng đổi *While* thành *Although*, nên không bị lặp.

**Câu cuối mới là lý do bài tồn tại.** I2.2 và I2.4 riêng lẻ thì đã có người giải. I2.6 nói chưa ai giải *cả hai cùng lúc*. Từ *unified* gánh cả lập luận này. Bỏ I2.6 đi, bài sẽ trông như hai cải tiến rời ghép lại.

<span class="mau">Mẫu</span> Despite [strength], [approach] faces [difficulty]. First, [problem 1]. While [fix A] helps, it still [shortfall]. Second, [problem 2]. Although [fix B] can [benefit], it requires [cost]. Consequently, we lack [one thing that solves both].
{ .dongmau }

## Đoạn 3: Làm mềm từng chỗ { #i3 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S1.p3">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I3.1</b> <span><em>To address...</em> Giới thiệu EDWARD-NMT, báo trước có <em>hai</em> kiểu thích ứng. (30 từ)</span></li>
<li><b>I3.2</b> <span><em>To overcome...</em> bộ nhớ: dùng kiểu Matryoshka cho chiều của chuyên gia, nhờ đó cắt được mạng con. (24 từ)</span></li>
<li><b>I3.3</b> <span><em>To eliminate...</em> tính toán cứng: thay top-k bằng bộ định tuyến sigmoid, nhờ đó mỗi token tự chọn số chuyên gia. (28 từ)</span></li>
<li><b>I3.4</b> <span><em>Finally, to ensure...</em> mạng con bị cắt mạnh vẫn dịch tốt: thêm hàm mất mát nhất quán kép. (28 từ)</span></li>
</ul>

**Bốn câu, cùng một khuôn:**

> To [mục đích], we [động từ] [kỹ thuật], [tác dụng].

Đây là quyết định viết quan trọng nhất đoạn này. Khi gặp chữ *Matryoshka*, người đọc **đã biết nó dùng để làm gì**. Ai chưa từng nghe Matryoshka vẫn hiểu câu: đó là thứ giúp giảm bộ nhớ.

Thử đảo lại, đặt kỹ thuật lên trước:

> We use Matryoshka-style nested widths inside each expert in order to reduce memory.

Vẫn đúng, nhưng người đọc phải ôm một cái tên lạ cho tới cuối câu mới biết vì sao nó ở đó.

**Lặp lại từ của đoạn 2.** Đoạn 2 nói *bottlenecks*, I3.2 lại nói *bottlenecks*. Đoạn 2 nói *rigid*, I3.3 lại nói *rigid*. Tác giả không đổi từ cho văn vẻ. Nhờ vậy người đọc tự nối lời giải với đúng vấn đề của nó.

| Vấn đề ở đoạn 2 | Từ được lặp lại | Lời giải ở đoạn 3 |
|---|---|---|
| I2.2 bộ nhớ | *bottlenecks, memory* | I3.2 |
| I2.4 tính toán | *rigid, top-k* | I3.3 |
| (chưa nêu) | | I3.4 |

**I3.4 trả lời câu hỏi mà I3.2 vừa gây ra.** Đọc tới "cắt mạng", ai cũng nghĩ: cắt thì kém đi chứ? I3.4 nhận luôn điều đó bằng từ *aggressively truncated*, rồi đưa cách giữ chất lượng. Đây là lý do bài có *hai* vấn đề nhưng *ba* phần: phần ba đỡ cho phần một.

**Động từ nói đúng mức mới.** *Apply* cho thứ của người khác (có trích dẫn), *replace* cho thứ được thay, *introduce* cho thứ tự làm ra. Người đọc biết cái gì mượn, cái gì mới, mà không cần giải thích.

<span class="mau">Mẫu</span> To address this gap, we propose [NAME], which adapts in two ways. To overcome [problem 1], we apply [technique], allowing [effect]. To eliminate [problem 2], we replace [old] with [new]. Finally, to ensure [quality], we introduce [part 3].
{ .dongmau }

## Đoạn 4: Kết quả { #i4 }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S1.p4">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>I4.1</b> <span>Bốn bộ dữ liệu. (20 từ, gần như chép lại A5)</span></li>
<li><b>I4.2</b> <span>Cỡ lớn nhất hơn Transformer Big, các cỡ nhỏ vẫn tốt. (17 từ)</span></li>
<li><b>I4.3</b> <span><em>Our full model..., while our smallest variant...</em>: hai đầu của dải kích cỡ, đều cắt từ một checkpoint. (27 từ)</span></li>
<li><b>I4.4</b> <span>Dẫn vào danh sách đóng góp. (6 từ)</span></li>
</ul>

**Chỉ nêu hai đầu.** I4.3 nói cỡ lớn nhất và cỡ nhỏ nhất. Hai cỡ ở giữa để người đọc tự suy ra. Như vậy gọn hơn nhiều so với kể cả bốn cỡ.

**Mỗi cỡ có một đối thủ vừa tầm.** Cỡ lớn so với các MoE, cỡ nhỏ so với Transformer Base. So sánh công bằng thì câu mới có sức nặng.

**Đây cũng là đoạn yếu nhất.** I4.1 lặp lại abstract mà không thêm gì. *Highly capable* và *strong performance* không có số đi kèm. Đoạn kết quả mà không có con số nào thì người đọc chỉ có thể tin, không thể đánh giá. [Gợi ý sửa](cho-vuong.md#khong-co-so).

## Ba đóng góp { #dong-gop }

<button class="goc" type="button" data-src="https://arxiv.org/html/2610.32115v1#S1.I1">Mở bản gốc tại đây</button>

<ul class="mach">
<li><b>1</b> <span><em>We propose...</em> kiến trúc, gộp cả phần co giãn chuyên gia lẫn phần định tuyến. (19 từ)</span></li>
<li><b>2</b> <span><em>We formulate...</em> hàm mất mát nhất quán kép, làm ngay trong lúc huấn luyện. (22 từ)</span></li>
<li><b>3</b> <span><em>We demonstrate...</em> một lần huấn luyện cho ra cả họ mạng con dùng được. (30 từ)</span></li>
</ul>

**Ba động từ, ba loại đóng góp.** *Propose* một vật, *formulate* một công thức, *demonstrate* một sự thật. Chỉ đọc ba động từ đã biết bài có đủ thiết kế, phương pháp và bằng chứng.

**Không chép lại đoạn 3.** Đoạn 3 chia thành co giãn, định tuyến, nhất quán. Danh sách này gộp hai cái đầu làm một, để dành gạch thứ ba cho *kết quả*. Danh sách nhờ vậy có thêm góc nhìn, không phải bản tóm tắt thứ hai.

**Mỗi gạch đúng một câu.** Người chỉ lướt danh sách vẫn nắm được cả bài.

## Introduction khác abstract ở đâu

| | Abstract | Introduction |
|---|---|---|
| Điểm mở | MoE | Bài toán dịch máy, rồi mới tới MoE |
| Hai vấn đề | Gói trong một câu | Mỗi vấn đề một câu, kèm lý do cách cũ chưa đủ |
| Phần nhất quán kép | Có mặt, chưa rõ vì sao cần | Nói rõ: để mạng con bị cắt vẫn dịch tốt |
| Kết quả | Hai câu, không số | Ba câu, vẫn không số |

Introduction **không kể chuyện mới**. Nó mở rộng từng chỗ mà abstract phải nói tắt. Người đọc đi từ abstract sang đây luôn thấy đường quen.
