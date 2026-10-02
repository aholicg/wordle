# Trò chơi Hangman

## Các tính năng

- **Chọn chủ đề**: Các từ vựng được phân loại vào các chủ đề "động vật" (animals), "nghề nghiệp" (professions), "công nghệ" (technology), và "quốc gia" (countries).
- **Chọn độ khó**: Có các mức độ Dễ (tối đa 8 lượt đoán, không giới hạn độ dài từ), Trung bình (6 lượt đoán, độ dài từ tối thiểu là 5), và Khó (4 lượt đoán, độ dài từ tối thiểu là 7).
- **Gợi ý**: Nhập `?` thay vì một chữ cái để mở một ký tự ngẫu nhiên chưa được đoán, đổi lại sẽ mất 1 lượt đoán sai. Có thể dùng 1 lần mỗi ván chơi.
- **Xử lý đầu vào**: Xử lý các trường hợp chuỗi rỗng, nhiều ký tự, số, và không phân biệt chữ hoa/thường mà không làm chương trình bị lỗi hoặc phạt người chơi.

## Các quyết định thiết kế

- **Tách biệt các thành phần**: Quyết định kiến trúc quan trọng nhất là tách ứng dụng thành `game_logic.py` và `cli.py`.
  - `HangmanGame` (trong `src/game_logic.py`) bao đóng toàn bộ trạng thái, luật chơi, kiểm tra hợp lệ, và logic. Lớp này hoàn toàn không phụ thuộc vào `print()` hay `input()`.
  - `cli.py` xử lý tương tác người dùng, chỉ lấy đầu vào từ người dùng, đưa vào `HangmanGame`, và in ra trạng thái đã cập nhật.
- **Lưu trữ từ vựng**: Các từ vựng được lưu trữ trong file `words.json` tiêu chuẩn, cho phép dễ dàng sửa đổi kho từ mà không cần động vào mã nguồn.

## Cách cài đặt và chạy

Yêu cầu cài đặt Python 3.

1. Clone repository này hoặc tải xuống mã nguồn.
2. Mở terminal hoặc command prompt.
3. Di chuyển đến thư mục gốc của dự án.
4. Chạy trò chơi bằng lệnh:

```bash
python3 src/cli.py
```

## Cách chạy test

Các bài test (Unit tests) được viết bằng framework tiêu chuẩn `unittest` để xác minh tất cả các trường hợp logic (đoán đúng, đoán sai, đoán trùng lặp, thắng, thua, dùng gợi ý).

Chạy các bài test từ thư mục gốc với lệnh:

```bash
python3 -m unittest discover -s tests
```

## Các cải tiến nếu có thêm thời gian

Nếu có nhiều thời gian hơn, sẽ cân nhắc triển khai:

- **A4 - Điểm số & Bảng xếp hạng**: Theo dõi số trận thắng, số lượt đoán còn lại, và tính điểm để lưu vào file `leaderboard.json`.
- **A5 - Hỗ trợ tiếng Việt có dấu**: mô tả trong README cách xử lý (so khớp có dấu hay bỏ dấu, xử lý đ, nguyên âm ghép...).
- **A6 - Giao diện đồ họa**: (web hoặc desktop) thay cho console.
- **Thêm danh sách từ**: Mở rộng file `data/words.json` hoặc lấy từ vựng từ một API từ điển miễn phí bên ngoài.
