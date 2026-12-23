# Khung viết abstract và introduction

Khung này dựa trên cấu trúc của EDWARD-NMT, có sửa hai điểm yếu: thêm số và bỏ từ khen.

**Hợp với:** bài đề xuất phương pháp giải *hai* vấn đề liên quan, và có phần thứ ba để hai phần kia phối hợp được.

**Không hợp với:** bài phát hiện hiện tượng, bài đo lại, hoặc bài chỉ có một ý chính. Khung cho các loại đó có ở [repo trước](https://tuandung222.github.io/paper-opening-anatomy/nghe-thuat/abstract/).

Phần ví dụ dùng một phương pháp giả định: *TIDE-Cache*, bộ nhớ đệm cho công cụ tìm kiếm. **Tên và số liệu chỉ để minh họa.**

## Bảng chuẩn bị

Bảng giúp kiểm tra mỗi vấn đề đã có lời giải tương ứng chưa.

| | Vấn đề | Cách đã có và hạn chế | Lời giải | Từ khóa dùng lại |
|---|---|---|---|---|
| **1** | Mọi mục có cùng hạn dùng | Luật viết tay: bỏ sót chủ đề mới | Hạn riêng cho từng mục | *expiry time* |
| **2** | Ngân sách làm mới cố định | Tăng ngân sách: lãng phí lúc ít truy cập | Làm mới theo lưu lượng | *budget, traffic* |
| **3** | Hệ quả: hai phần có thể làm mới trùng nhau | | Huấn luyện chung một mục tiêu | *refresh* |
| **Lợi ích chính** | | | | *learns once, serves any load* |

## Khung abstract { #khung-abstract }

=== "Khung"

    > <b class="so">1</b> [Approach] ==is a standard way to== [goal].
    >
    > <b class="so">2</b> ==However, two limits== [hurt what]==:== [limit 1], ==and== [limit 2].
    >
    > <b class="so">3</b> ==We introduce== [NAME] ([part 1] and [part 2]), ==a== [type of thing] ==that== [main benefit].
    >
    > <b class="so">4</b> [NAME] ==has three parts: (i)== [part 1], ==which== [fixes limit 1]; ==(ii)== [part 2], ==which== [fixes limit 2]; ==and (iii)== [part 3], ==which== [keeps 1 and 2 working together].
    >
    > <b class="so">5</b> ==On== [data], ==the full== [version] [result, number, baseline].
    >
    > <b class="so">6</b> [Small version] ==still== [result, number], ==with no== [extra step].

=== "Ví dụ"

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

Câu 5 và 6 chia theo bản đầy đủ và bản rút gọn, giống A6 và A7. Nếu bài của bạn không có nhiều cỡ, có thể chia theo kết quả chính và kết quả phụ.

## Khung introduction { #khung-introduction }

=== "Khung"

    > **Đoạn 1: bài toán**
    >
    > <b class="so">1</b> [Problem] is hard, ==because== [reason].
    >
    > <b class="so">2</b> [Approach] ==addresses this by== [mechanism], ==while keeping== [good property].

    > **Đoạn 2: hai hạn chế**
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

    > **Đoạn 3: cách giải**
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

=== "Ví dụ"

    > **Đoạn 1: bài toán**
    >
    > <b class="so">1</b> Answering every search query from scratch is hard, ==because== traffic peaks far above its average.
    >
    > <b class="so">2</b> Caching ==addresses this by== storing answers to repeated queries, ==while keeping== the load on the backend low.

    > **Đoạn 2: hai hạn chế**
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

    > **Đoạn 3: cách giải**
    >
    > <b class="so">1</b> ==To close this gap, we propose== TIDE-Cache, ==a== caching policy ==that== adapts in two ways.
    >
    > <b class="so">2</b> ==To== replace the single expiry time, ==we== predict one for each entry from its past changes.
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

Trong ví dụ, *expiry time* và *budget* ở đoạn 2 được nhắc lại ở đoạn 3, nên dễ thấy câu nào giải vấn đề nào.

## Tám mẫu câu

| Dùng khi | Mẫu | Trong bài |
|---|---|---|
| Nêu hai vấn đề trong một câu | However, [claim]: [limit 1], and [limit 2]. | A2 |
| Giới thiệu tên kèm các phần | We introduce [NAME] ([part 1], [part 2], and [part 3]), a [type] that [main benefit]. | A3 |
| Liệt kê ba phần trong một câu | It has three parts: (i) [X] to [do]; (ii) [Y] to [do]; and (iii) [Z] to [do]. | A4 |
| Ghi nhận cách đã có rồi nêu hạn chế | While [fix] [helps], it still [shortfall]. | I2.3 |
| Gộp hai vấn đề thành một khoảng trống nghiên cứu | Consequently, [who] lack [one thing] that [does both]. | I2.6 |
| Giới thiệu một kỹ thuật | To [goal], we [technique], allowing [effect]. | I3.2 |
| Giải thích công thức | When [case], this reduces to [familiar thing]. | Mục 3.4 |
| Nêu điểm chưa tốt | While [part] costs [loss] on [size], it [gain] elsewhere. | Mục 5.2 |

## Câu hỏi tự kiểm tra

- Mỗi vấn đề ở đoạn 2 có lời giải tương ứng ở đoạn 3 không? Nếu có thêm phần thứ ba, bài đã nói vì sao cần nó chưa?
- Thứ tự các phần có giống nhau ở tên, abstract, introduction và mục phương pháp không?
- Chỉ đọc từ đầu câu của đoạn 2, có thấy được lập luận không?
- Khi giới thiệu một thuật ngữ mới, bài đã nói nó dùng để làm gì chưa?
- Abstract có ít nhất một con số kèm mốc so sánh không?
- Có từ khen nào bỏ đi mà nghĩa không đổi không?
