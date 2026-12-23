# Khung rút ra

Khung này lấy từ cấu trúc của EDWARD-NMT, có sửa hai chỗ yếu: **thêm số** và **bỏ từ khen**.

**Hợp với:** bài đề xuất phương pháp, giải *hai* vấn đề liên quan, và có một phần thứ ba để hai phần kia chạy được cùng nhau.

**Không hợp với:** bài phát hiện hiện tượng, bài đo lại, hoặc bài chỉ có một ý chính. Ép một ý thành hai vấn đề sẽ rất gượng. Khung cho các loại đó có ở [repo trước](https://tuandung222.github.io/paper-opening-anatomy/nghe-thuat/abstract/).

Ví dụ điền thử nói về *TIDE-Cache*, một bộ nhớ đệm cho công cụ tìm kiếm. **Tên và mọi con số trong ví dụ đều là bịa.**

## Trước khi viết: điền bảng này

Đây là phần quan trọng nhất. Điền được bảng thì abstract và introduction gần như tự ra.

| | Vấn đề | Cách có sẵn, chỗ thiếu | Phần giải | Từ khóa dùng chung |
|---|---|---|---|---|
| **1** | Mọi mục có cùng hạn dùng | Luật viết tay: bỏ sót chủ đề lạ | Hạn riêng cho từng mục | *expiry time* |
| **2** | Ngân sách làm mới cố định | Tăng ngân sách: phí lúc vắng | Làm mới theo lưu lượng | *budget, traffic* |
| **3** | Hệ quả: hai phần giẫm chân nhau | | Một mục tiêu chung | *refresh* |
| **Lời hứa** | | | | *learn once, serve any load* |

## Khung abstract { #khung-abstract }

=== "Khung"

    > <b class="so">1</b> [Approach] ==is a standard way to== [goal].
    >
    > <b class="so">2</b> ==However, two limits== [hurt what]==:== [limit 1], ==and== [limit 2].
    >
    > <b class="so">3</b> ==We introduce== [NAME] ([part 1] and [part 2]), ==a== [type of thing] ==that== [promise].
    >
    > <b class="so">4</b> [NAME] ==has three parts: (i)== [part 1], ==which== [fixes limit 1]; ==(ii)== [part 2], ==which== [fixes limit 2]; ==and (iii)== [part 3], ==which== [keeps 1 and 2 working together].
    >
    > <b class="so">5</b> ==On== [data], ==the full== [version] [result, number, baseline].
    >
    > <b class="so">6</b> [Small version] ==still== [result, number], ==with no== [extra step].

=== "Điền thử"

    > <b class="so">1</b> Caching ==is a standard way to== keep search engines fast.
    >
    > <b class="so">2</b> ==However, two limits== make cached answers go stale==:== every entry gets the same expiry time, ==and== the refresh budget is fixed in advance.
    >
    > <b class="so">3</b> ==We introduce== TIDE-Cache (TIme-aware lifetimes and DEmand-driven refresh), ==a== caching policy ==that== learns once and serves any load.
    >
    > <b class="so">4</b> TIDE-Cache ==has three parts: (i)== time-aware lifetimes, ==which== let each entry expire at its own pace; ==(ii)== demand-driven refresh, ==which== follows the traffic; ==and (iii)== a joint objective, ==which== stops the first two from refreshing the same entry twice.
    >
    > <b class="so">5</b> ==On== three query logs, ==the full== policy cuts stale answers by 40% at the same hit rate as a fixed expiry time.
    >
    > <b class="so">6</b> With a quarter of the refresh budget, the same policy ==still== cuts them by 25%, ==with no== retraining.

Câu 5 và 6 chia theo **cỡ đầy đủ và cỡ rút gọn**, giống A6 và A7. Nếu bài của bạn không có nhiều cỡ, hãy chia theo *kết quả chính* và *kết quả bất ngờ nhất*.

## Khung introduction { #khung-introduction }

=== "Khung"

    > **Đoạn 1: bài toán, hướng có sẵn**
    >
    > <b class="so">1</b> [Problem] is hard, ==because== [reason].
    >
    > <b class="so">2</b> [Approach] ==addresses this by== [mechanism], ==while keeping== [good property].

    > **Đoạn 2: hai chỗ cứng**
    >
    > <b class="so">1</b> ==Despite== [strength], [approach] [difficulty].
    >
    > <b class="so">2</b> ==First,== [problem 1].
    >
    > <b class="so">3</b> ==While== [fix A] [helps], [shortfall].
    >
    > <b class="so">4</b> ==Second,== [problem 2].
    >
    > <b class="so">5</b> ==Although== [fix B] [helps], [cost].
    >
    > <b class="so">6</b> ==Consequently,== [who] cannot [do 1 and 2 together].

    > **Đoạn 3: làm mềm từng chỗ**
    >
    > <b class="so">1</b> ==To close this gap, we propose== [NAME], ==a== [type of thing] ==that== [adapts in two ways].
    >
    > <b class="so">2</b> ==To== [fix problem 1], ==we== [part 1].
    >
    > <b class="so">3</b> ==To== [fix problem 2], ==we== [part 2].
    >
    > <b class="so">4</b> ==Finally, to== [prevent the side effect], ==we== [part 3].

    > **Đoạn 4: kết quả, đóng góp**
    >
    > <b class="so">1</b> ==We test== [NAME] ==on== [data].
    >
    > <b class="so">2</b> ==The full== [version] [result, number, baseline].
    >
    > <b class="so">3</b> [Small version] ==still== [result, number].
    >
    > <b class="so">4</b> ==Our contributions are:== ==We propose== [thing]. ==We design== [method]. ==We show that== [finding].

=== "Điền thử"

    > **Đoạn 1: bài toán, hướng có sẵn**
    >
    > <b class="so">1</b> Answering every search query from scratch is hard, ==because== traffic peaks far above its average.
    >
    > <b class="so">2</b> Caching ==addresses this by== storing answers to repeated queries, ==while keeping== the load on the backend low.

    > **Đoạn 2: hai chỗ cứng**
    >
    > <b class="so">1</b> ==Despite== this speed, caches return wrong answers when the world changes.
    >
    > <b class="so">2</b> ==First,== every entry gets the same expiry time.
    >
    > <b class="so">3</b> ==While== hand-written rules shorten it for known topics, they miss topics that nobody listed.
    >
    > <b class="so">4</b> ==Second,== the refresh budget is fixed in advance, whatever the traffic.
    >
    > <b class="so">5</b> ==Although== a larger budget reduces stale answers, it wastes compute in quiet hours.
    >
    > <b class="so">6</b> ==Consequently,== operators cannot adjust expiry times and refresh budget together.

    > **Đoạn 3: làm mềm từng chỗ**
    >
    > <b class="so">1</b> ==To close this gap, we propose== TIDE-Cache, ==a== caching policy ==that== adapts in two ways.
    >
    > <b class="so">2</b> ==To== replace the single expiry time, ==we== predict a lifetime for each entry from its past changes.
    >
    > <b class="so">3</b> ==To== replace the fixed budget, ==we== let the refresh rate follow the traffic.
    >
    > <b class="so">4</b> ==Finally, to== stop the two parts from refreshing the same entry twice, ==we== train them with one joint objective.

    > **Đoạn 4: kết quả, đóng góp**
    >
    > <b class="so">1</b> ==We test== TIDE-Cache ==on== three query logs.
    >
    > <b class="so">2</b> ==The full== policy cuts stale answers by 40% at the same hit rate as a fixed expiry time.
    >
    > <b class="so">3</b> With a quarter of the refresh budget, the same policy ==still== cuts them by 25%.
    >
    > <b class="so">4</b> ==Our contributions are:== ==We propose== a policy that adjusts expiry times and refresh rate together. ==We design== a joint objective that prevents double refreshes. ==We show that== one trained policy works from the full budget down to a quarter of it.

Để ý trong ví dụ: *expiry time* và *budget* ở đoạn 2 được nhắc lại y nguyên ở đoạn 3. Đừng đổi thành *lifetime limit* hay *resources* cho đỡ lặp.

## Tám mẫu câu

| Dùng khi | Mẫu | Trong bài |
|---|---|---|
| Nêu hai vấn đề trong một câu | However, [claim]: [limit 1], and [limit 2]. | A2 |
| Đặt tên kèm bản tóm tắt | We introduce [NAME] ([part 1], [part 2], and [part 3]), a [type] that [promise]. | A3 |
| Kể ba phần không gây rối | It has three parts: (i) [X] to [do]; (ii) [Y] to [do]; and (iii) [Z] to [do]. | A4 |
| Khen rồi chỉ chỗ thiếu | While [fix] [helps], it still [shortfall]. | I2.3 |
| Gom hai vấn đề thành một khoảng trống | Consequently, [who] lack [one thing] that [does both]. | I2.6 |
| Đưa kỹ thuật lạ vào | To [goal], we [technique], allowing [effect]. | I3.2 |
| Giải thích công thức | When [case 1], this reduces to [familiar thing]. | Mục 3.4 |
| Nhận chỗ thua | While [part] costs [loss] on [size], it [gain] elsewhere. | Mục 5.2 |

## Tự kiểm tra

- Số vấn đề ở đoạn 2 có bằng số lời giải ở đoạn 3 không? Nếu thừa một, bạn đã giải thích nó từ đâu ra chưa?
- Thứ tự các phần có giống nhau ở tên, abstract, introduction và mục phương pháp không?
- Che nội dung, chỉ đọc từ đầu câu của đoạn 2: còn thấy lập luận không?
- Trong mỗi câu có thuật ngữ lạ, mục đích có đứng trước thuật ngữ không?
- Abstract có ít nhất một con số kèm mốc so sánh không?
- Xóa mọi từ khen: nghĩa có mất gì không?
