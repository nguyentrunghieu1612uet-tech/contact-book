# 📒 Contact Book

Ứng dụng danh bạ chạy trên terminal, viết bằng Python.

## Tính năng
- Thêm liên hệ: chặn tên rỗng, trùng tên, trùng số; số điện thoại chỉ gồm chữ số
- Xoá liên hệ
- Tìm theo tên, không phân biệt hoa thường
- Hiển thị danh bạ sắp xếp theo tên
- Thoát an toàn bằng `0` hoặc `Ctrl + C`
- Tự động lưu danh bạ vào file `contact.json`, mở lại không mất dữ liệu

## Yêu cầu
Python 3.8 trở lên

## Cách chạy
```bash
python main.py
```

## Cấu trúc
```
contact-book/
├── contacts.py   # class ContactBook: thêm, xoá, tìm, xem, đọc/ghi JSON
└── main.py       # menu, chỉ chạy khi chạy trực tiếp file này
```

Lần chạy đầu tiên, file `contact.json` sẽ được tạo trong thư mục dự án ở lần thêm liên hệ đầu tiên.
File này chứa dữ liệu cá nhân nên đã được đưa vào `.gitignore` và không được đẩy lên GitHub.

## Dùng class `ContactBook`
```python
from contacts import ContactBook

work = ContactBook("work.json")
family = ContactBook("family.json")   # hai danh bạ độc lập

work.add("An", "0901")                # tự lưu vào work.json
print(len(work), len(family))         # 1 0 nếu hai file chưa có dữ liệu
```

| Method | Công dụng |
|---|---|
| `add(name, phone)` | Thêm liên hệ rồi tự lưu, trả về `True`/`False` |
| `delete(name)` | Xoá liên hệ rồi tự lưu, trả về `True`/`False` |
| `search(keyword)` | In các liên hệ có tên chứa từ khoá, trả về `True`/`False` |
| `show_all()` | In toàn bộ danh bạ theo tên |
| `load()` / `save()` | Đọc / ghi file JSON |
| `len(book)` | Số liên hệ trong danh bạ |

## Ví dụ
```
1-Thêm 2-Xoá 3-Tìm 4-Xem 0-Thoát
Chọn: 1
Nhập tên cần thêm: An
Nhập số: 0901
Đã thêm An
```

## Kiến thức đã dùng
- dict, list comprehension
- hàm với `return True/False`
- vòng lặp `while`, f-string
- xử lý lỗi `try/except` (`KeyboardInterrupt`, `FileNotFoundError`, `JSONDecodeError`)
- đọc/ghi file với `with open(...)`, module `json`
- `.gitignore` để không đưa dữ liệu cá nhân lên GitHub
- tách module với `from ... import ...` và `if __name__ == "__main__"`
- lập trình hướng đối tượng: class, `__init__`, `self`, method, `__len__`

## Kế hoạch
- [x] Kiểm tra dữ liệu nhập và thoát an toàn
- [x] Lưu danh bạ ra file JSON
- [x] Tách code thành module
- [x] Chuyển sang class `ContactBook`
- [ ] Thêm decorator `@timer`