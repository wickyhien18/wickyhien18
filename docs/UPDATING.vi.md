# Hướng dẫn cập nhật profile (dùng lâu dài)

Profile này gồm: `README.md` (nội dung chữ), `assets/*.svg` (hình), `build/generate_assets.py` (sinh ra toàn bộ SVG) và `build/sprites.py` (các icon pixel). **Đừng sửa tay file SVG.** Hãy sửa dữ liệu trong script rồi chạy lại, vì chữ trong SVG đã được ngắt dòng và căn chỉnh tự động.

## Cài đặt (một lần)

```bash
pip install -r build/requirements.txt
```

## Quy trình cập nhật

1. Mở `build/generate_assets.py`, chỉ sửa phần giữa `DATA` và `END DATA`.
2. Chạy: `python build/generate_assets.py`
3. Mở `README.md` nếu có đổi nội dung chữ.
4. Commit cả `README.md` và thư mục `assets/`.

Nếu một dòng quá dài, script sẽ dừng và báo rõ thẻ nào, dòng nào (ví dụ `description too long`). Hãy rút ngắn câu đó thay vì cố ép.

## Việc cần làm theo từng tình huống

| Tình huống | Sửa ở đâu |
| --- | --- |
| Thêm dự án mới | Thêm một mục vào `PROJECTS` hoặc thay mục cũ (lưới 2x2 cố định 4 thẻ). Thêm khối `<details>` trong README. Nếu đổi `slug`, đổi tên file ảnh trong README. |
| Học xong một mục lộ trình | Đổi `state` trong `MAP_NODES` (`done`, `current`, `ahead`, `option`, `boss`). Chặng viết theo thứ tự, không ghi năm. Sửa cả `alt` của ảnh `map.svg` trong README. |
| Chọn hướng DevOps hoặc MLOps sâu hơn | Nút `devops` đang là `option` (tùy chọn). Khi quyết định, đổi `state` của nó thành `ahead` và thêm số chặng `n`, hoặc xóa nút và hai cạnh của nó trong `MAP_EDGES`. |
| Thêm kỹ năng mới | Vẽ icon mới trong `build/sprites.py` (lưới tối đa 12x12, màu gốc là chữ `a`), rồi thêm `("Tên", "khóa-icon")` vào hàng tương ứng trong `TOOLKIT` (tối đa 7 ô mỗi hàng). Chưa vẽ kịp thì tên vẫn hiện với ô chữ viết tắt, không làm hỏng ảnh. |
| Thêm hoặc đổi game | Sửa `GAMES` (tên, icon, một cụm mô tả thể loại). Mỗi game cần màu và icon khác nhau để dễ phân biệt. |
| Đổi tên, tagline, 3 chip, 3 lá bài ở đầu trang | `HERO` (lá bài: `(chất, vai trò)`, chất là `spade`, `heart`, `diamond` hoặc `club`) |
| Đổi câu cuối trang | `FOOTER` |

## Những chỗ sẽ lỗi thời (đã đánh dấu `<!-- UPDATE -->` trong README)

- **Dòng "Open to ... internships and junior roles"**: xuất hiện ở README và mục `Open to`. Cập nhật khi bạn đổi trạng thái tìm việc.
- **"Education ... 2023-2027"**: đổi sau khi tốt nghiệp.
- **"Work in progress"** ở thẻ AI Agent Secretary (`tag` trong `PROJECTS`, `alt` và đoạn mô tả trong README).
- **Mốc ngày "Nov 2026"** ở dự án OCR: đây là mốc lịch sử nên có thể giữ nguyên.
- **Con số trong khung KEY RESULT**: nếu chạy lại thí nghiệm hoặc thay số liệu, sửa cả thẻ lẫn phần `Project details`.
- **Link repo**: nằm trên chính các tấm ảnh dự án (bấm vào ảnh là tới repo). Link demo đặt trong README của từng repo, không đặt ở profile.
- **Mô tả chặng "Ship and monitor"** trên bản đồ (Docker, CI/CD, deploy, logs): đang ghi là chặng còn phía trước, trong khi Docker và GitHub Actions đã có trong Toolkit. Khi bạn đã triển khai và giám sát thật, hãy đổi `state` hoặc sửa nhãn cho khớp.

## Nguyên tắc để profile dùng được 5 năm

- Mỗi 6 tháng: mở từng link repo, rồi chạy lại script để chắc rằng nó vẫn chạy.
- Giữ các con số kèm cách đo (ví dụ "82 kết quả đã đo"). Nhà tuyển dụng tin con số có nguồn hơn tính từ chung chung.
- Dự án cũ không còn đại diện cho trình độ hiện tại thì chuyển vào khối `<details>`, đừng xóa im lặng.
- Hình dùng bảng màu trong `build/generate_assets.py` (mục `theme`). Muốn đổi giao diện, sửa các hằng `BG`, `GOLD`, `RED`... rồi chạy lại.
- Phong cách: pixel art gốc lấy cảm hứng từ các game roguelike và deckbuilder (lá bài kiểu Balatro, thẻ dự án và bản đồ tầng kiểu Slay the Spire, ô kỹ năng kiểu "relic"). Không sao chép đồ họa hay nhân vật của game nào. Icon mới cũng nên là hình đơn giản do bạn tự vẽ.

## Lưu ý kỹ thuật

- SVG dùng font hệ thống (Segoe UI, Helvetica, Arial). GitHub chặn font ngoài trong ảnh SVG.
- Script đo chữ bằng Pillow và tìm font Arial hoặc Liberation trên máy. Nếu không thấy, nó dùng ước lượng thô và có thể ngắt dòng kém chính xác.
- Hiệu ứng động (lá bài nhấp nhô, nút "in progress" nhấp nháy) tự tắt với người dùng bật "reduce motion".
- Tên ở hero được vẽ thành chữ pixel từ font Arial hoặc Liberation trên máy bạn lúc chạy script. Nếu không có font, script quay về chữ thường.
- Script cần Pillow (`pip install -r build/requirements.txt`) và chạy từ thư mục gốc của repo.
- Các ảnh tự có nền riêng nên hiển thị đúng ở cả giao diện sáng và tối của GitHub.
