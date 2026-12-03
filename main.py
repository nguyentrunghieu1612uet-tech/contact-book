from contacts import ContactBook

def main():    
    try:
        book=ContactBook("contact.json")
        while True:
            print("1-Thêm 2-Xoá 3-Tìm 4-Xem 0-Thoát")
            choice=input("Chọn: ").strip()
            if choice=='1':
                name=input("Nhập tên cần thêm: ")
                phone=input("Nhập số: ")
                book.add(name,phone)
            elif choice=='2':
                name=input("Nhập tên cần xoá: ")
                book.delete(name)
            elif choice=='3':
                keyword=input("Nhập: ")
                book.search(keyword)
            elif choice=='4':
                book.show_all()
            elif choice=='0':
                print("Tạm biệt!")
                break
            else:
                print("Không hợp lệ")
    except (KeyboardInterrupt,EOFError):
        print("\nTạm biệt!")

if __name__=="__main__":
    main()