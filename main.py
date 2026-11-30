from contacts import save_contacts, add_contact, delete_contact, search_contact, show_all

def main():
    try:
        while True:
            print("1-Thêm 2-Xoá 3-Tìm 4-Xem 0-Thoát")
            choice=input("Chọn: ").strip()
            if choice=='1':
                name=input("Nhập tên cần thêm: ")
                phone=input("Nhập số: ")
                if add_contact(name,phone):
                    save_contacts()
            elif choice=='2':
                name=input("Nhập tên cần xoá: ")
                if delete_contact(name):
                    save_contacts()
            elif choice=='3':
                keyword=input("Nhập: ")
                search_contact(keyword)
            elif choice=='4':
                show_all()
            elif choice=='0':
                print("Tạm biệt!")
                break
            else:
                print("Không hợp lệ")
    except (KeyboardInterrupt,EOFError):
        print("\nTạm biệt!")

if __name__=="__main__":
    main()