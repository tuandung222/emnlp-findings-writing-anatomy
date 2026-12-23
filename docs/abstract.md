# Abstract, từng câu

Bảy câu, 179 từ. Đọc một mạch trước, rồi xem từng câu.

??? quote "Đọc cả abstract một mạch"
    Sparse Mixture-of-Experts (MoE) is a powerful paradigm for scaling Neural Machine Translation (NMT) and managing language heterogeneity. However, practical limitations hinder its deployment on resource-constrained devices: the entire expert pool must remain in memory, and the per-token compute budget is statically fixed during training by rigid top-k routing. We introduce EDWARD-NMT (Elastic Dimensions With Adaptive Routing and Dual-consistency for NMT), a novel MoE encoder-decoder architecture designed for a “train once, deploy anywhere” paradigm that exposes a family of deployable sub-networks at inference time. EDWARD-NMT integrates three key innovations: (i) Matryoshka-style elastic dimensions to flexibly reduce the memory footprint; (ii) an adaptive sigmoid router with a learned, task-conditioned threshold, allowing each token to dynamically determine its active expert count; and (iii) a dual-consistency objective to maximize the performance of the extracted sub-networks. Extensive experiments on PhoMT (En↔Vi), WMT-14 (En↔De), multilingual OPUS-16, and a multi-domain De↔En benchmark validate our approach. The full-capacity architecture matches or exceeds strong MoE baselines with improved parameter efficiency. Furthermore, the sub-networks seamlessly extracted from a single checkpoint consistently outperform comparably sized dense Transformers without any retraining.

## Nhịp câu

--8<-- "nhip-abstract.html"

Câu dài dần đến A4 rồi tụt hẳn. Phần **giải thích** được dùng câu dài, phần **kết quả** được dùng câu ngắn. Người đọc gắng sức ở giữa, rồi được nghỉ ở cuối.

## Từng câu

<div class="cau" markdown>

**A1** Khen thứ sắp bị chỉ ra lỗi <small>17 từ</small>
{ .nhan #a1 }

> Sparse Mixture-of-Experts (MoE) ==is a powerful paradigm for== scaling Neural Machine Translation (NMT) and managing language heterogeneity.

Một câu làm ba việc: giới thiệu nhân vật chính (MoE), nói nó dùng để làm gì, và cài hai chữ viết tắt sẽ dùng suốt bài. Lời khen *powerful* có ích: nếu MoE không đáng dùng thì chẳng ai cần đọc cách sửa nó.

Câu mở ngay ở MoE, không vòng qua lịch sử dịch máy. Độc giả của bài đã biết phần đó.

<span class="mau">Mẫu</span> [Approach] is a powerful paradigm for [goal 1] and [goal 2].
{ .dongmau }

</div>

<div class="cau" markdown>

**A2** Hai vấn đề, đặt sau dấu hai chấm <small>31 từ</small>
{ .nhan #a2 }

> ==However, practical limitations hinder== its deployment on resource-constrained devices==:== the ==entire== expert pool must remain in memory, and the per-token compute budget is ==statically fixed== during training by ==rigid== top-k routing.

**Câu quan trọng nhất abstract.** Mọi thứ phía sau đều trả lời câu này.

- Trước dấu hai chấm là nhận định. Sau dấu hai chấm là hai bằng chứng. Người đọc biết trước mình sắp được xem *cái gì*, nên 31 từ vẫn nhẹ.
- Mỗi vấn đề là một mệnh đề có chủ ngữ riêng: *the expert pool* (bộ nhớ) và *the compute budget* (tính toán). Đếm được ngay: có hai.
- Ba từ *entire*, *statically*, *rigid* cùng vẽ một hình: thứ này bị cứng. Lời giải ở A4 sẽ dùng đúng các từ trái nghĩa.

<span class="mau">Mẫu</span> However, practical limitations hinder [use]: [limit 1], and [limit 2].
{ .dongmau }

</div>

<div class="cau" markdown>

**A3** Tên, loại, lời hứa <small>35 từ</small>
{ .nhan #a3 }

> ==We introduce== EDWARD-NMT (==E==lastic ==D==imensions ==W==ith ==A==daptive ==R==outing and ==D==ual-consistency for NMT), a novel MoE encoder-decoder architecture designed for a ==“train once, deploy anywhere”== paradigm that exposes a family of deployable sub-networks at inference time.

Câu này trả lời ba câu hỏi theo đúng thứ tự người đọc sẽ hỏi: *tên gì, là loại gì, làm được gì*.

- **Cái tên là bản tóm tắt.** Ba cụm trong ngoặc chính là ba đóng góp, đúng thứ tự sẽ xuất hiện ở A4 và trong mục 3 của bài. Ở introduction, bài còn in đậm từng chữ cái đầu để người đọc thấy tên ghép từ đâu. *Edward* lại là tên người, cũng là tên tác giả đầu, nên dễ nhớ và dễ đọc thành tiếng.
- **Khẩu hiệu bốn chữ.** *Train once, deploy anywhere* nói lợi ích bằng lời thường. Ai quên hết chi tiết vẫn nhớ câu này. Nó cũng gợi câu quen của giới phần mềm: *write once, run anywhere*.

Điểm trừ: *novel* không cho thêm thông tin. *We introduce* đã nói là mới.

<span class="mau">Mẫu</span> We introduce [NAME] ([part 1], [part 2], and [part 3]), a [type of thing] designed for [promise in four words].
{ .dongmau }

</div>

<div class="cau" markdown>

**A4** Ba phần, mỗi phần một việc <small>48 từ</small>
{ .nhan #a4 }

> EDWARD-NMT ==integrates three key innovations: (i)== Matryoshka-style ==elastic== dimensions ==to== flexibly reduce the memory footprint; ==(ii)== an ==adaptive== sigmoid router with a learned, task-conditioned threshold, ==allowing== each token to ==dynamically== determine its active expert count; and ==(iii)== a dual-consistency objective ==to== maximize the performance of the extracted sub-networks.

Câu dài nhất abstract, nhưng vẫn dễ theo. Có ba lý do:

1. **Báo trước số lượng.** *Three* cho người đọc ba ô trống để điền.
2. **Cắt bằng số và dấu chấm phẩy.** Ba mảnh dài 10, 20 và 13 từ. Mắt đọc ba câu ngắn, không phải một câu 48 từ.
3. **Mảnh nào cũng cùng hình.** Tên kỹ thuật, rồi *to* hoặc *allowing*, rồi tác dụng.

Đặt cạnh A2 thì thấy phép soi gương:

| A2: bị cứng | A4: được làm mềm |
|---|---|
| *entire* expert pool, in **memory** | (i) *elastic* dimensions, reduce the **memory** footprint |
| **compute** *statically fixed*, *rigid* routing | (ii) *adaptive* router, *dynamically* determine the expert count |
| (không nhắc) | (iii) dual-consistency, giữ chất lượng cho mạng con |

Phần (iii) không ứng với vấn đề nào ở A2. Nó sửa **hệ quả của chính (i)**: cắt nhỏ mạng thì dễ kém đi. Abstract không nói rõ điều này. Introduction thì có, ở [I3.4](introduction.md#i3).

<span class="mau">Mẫu</span> [NAME] integrates three [parts]: (i) [part 1] to [fix limit 1]; (ii) [part 2], allowing [fix limit 2]; and (iii) [part 3] to [protect quality].
{ .dongmau }

</div>

<div class="cau" markdown>

**A5** Phạm vi thí nghiệm <small>17 từ</small>
{ .nhan #a5 }

> ==Extensive experiments on== PhoMT (En↔Vi), WMT-14 (En↔De), multilingual OPUS-16, and a multi-domain De↔En benchmark ==validate our approach==.

Phần có ích là bốn cái tên: người trong ngành biết ngay thí nghiệm rộng đến đâu (một cặp Anh-Việt, một cặp Anh-Đức, một bộ đa ngôn ngữ, một bộ đa lĩnh vực).

Phần yếu là khung câu. *Extensive experiments validate our approach* bài nào cũng viết được, và không nói **kết quả là gì**.

</div>

<div class="cau" markdown>

**A6** Kết quả ở cỡ lớn nhất <small>13 từ</small>
{ .nhan #a6 }

> ==The full-capacity architecture== matches or exceeds strong MoE baselines with improved parameter efficiency.

Câu ngắn nhất abstract, đặt đúng chỗ kết quả. Chủ ngữ *the full-capacity architecture* báo rằng sẽ còn một câu nữa cho các cỡ nhỏ.

*Matches or exceeds* là cách nói thận trọng: có chỗ ngang, có chỗ hơn. Nhưng *improved* thì thiếu số. Hơn bao nhiêu?

</div>

<div class="cau" markdown>

**A7** Kết quả ở cỡ nhỏ, và quay về lời hứa <small>18 từ</small>
{ .nhan #a7 }

> Furthermore, ==the sub-networks== seamlessly extracted from ==a single checkpoint== consistently outperform ==comparably sized== dense Transformers ==without any retraining==.

Câu kết khép vòng với A3. *A single checkpoint* là *train once* nói bằng từ kỹ thuật. *Without any retraining* là chỗ dừng cuối cùng, và là lý do để dùng phương pháp này.

*Comparably sized* đáng học: hai từ chặn luôn câu hỏi "so với mô hình cỡ nào?".

A6 và A7 chia kết quả theo **cỡ lớn và cỡ nhỏ**, không theo từng bộ dữ liệu. Đó là cách chia khớp với câu chuyện, vì điểm bán hàng của bài là nhiều cỡ từ một lần huấn luyện.

<span class="mau">Mẫu</span> [Small versions] from a single [model] outperform comparably sized [baseline] without any [extra step].
{ .dongmau }

</div>

## Nhìn cả abstract

| Câu | Việc | Người đọc lúc đó đang hỏi |
|---|---|---|
| A1 | Khen nhân vật chính | Bài về cái gì? |
| A2 | Hai vấn đề | Có gì chưa ổn? |
| A3 | Tên và lời hứa | Các bạn làm gì? |
| A4 | Ba phần | Bằng cách nào? |
| A5 | Phạm vi | Thử ở đâu? |
| A6 | Kết quả cỡ lớn | Có tốt không? |
| A7 | Kết quả cỡ nhỏ | Còn lời hứa ở A3 thì sao? |

Mỗi câu trả lời câu hỏi mà câu trước vừa gợi ra. Thử đưa A4 lên trước A2: ba kỹ thuật hiện ra khi người đọc chưa biết chúng dùng để sửa cái gì.

## Có thể tốt hơn ở đâu

**Cả abstract không có một con số kết quả nào**, dù trong bài có sẵn số đẹp. Đây là bản viết lại hai câu cuối, do trang này viết, dùng số ở [Bảng 3](https://arxiv.org/html/2610.32115v1#S5.T3) của paper:

> <b class="so">A5-6</b> On a five-domain German-English benchmark, the full model beats Transformer Big by 0.62 BLEU while activating 161M parameters instead of 210M.
>
> <b class="so">A7</b> The smallest sub-network, cut from the same checkpoint, activates 57M parameters and still beats Transformer Base (61M) by 0.49 BLEU, with no retraining.

Bản này dài hơn một chút nhưng người đọc biết **hơn bao nhiêu, so với ai, tốn bao nhiêu**. Các điểm khác nằm ở [Chỗ còn vướng](cho-vuong.md).
