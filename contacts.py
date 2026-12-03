import json

class ContactBook:
    def __init__(self, filename):
        self.filename=filename
        self.contacts=self.load()

    def save(self):
        with open(self.filename,"w",encoding="utf8") as f:
            json.dump(self.contacts,f, ensure_ascii=False, indent=2)

    def load(self):
        try:
            with open(self.filename,encoding="utf8") as f:
                return json.load(f)
        except (FileNotFoundError,json.JSONDecodeError):
            return {}

    def add(self,name, phone):
        name=name.strip()
        phone=phone.strip()
        if not name:
            print("Không thể để tên trống")
            return False
        if not phone.isdigit():
            print("Số không hợp lệ")
            return False
        if name in self.contacts: 
            print("Tên trùng lặp")
            return False
        if phone in self.contacts.values(): 
            print("Số trùng lặp")
            return False
        self.contacts[name]=phone
        print(f"Đã thêm {name}")
        self.save()
        return True

    def delete(self,name):
        name=name.strip()
        if name not in self.contacts:
            print("Tên không tồn tại.")
            return False
        phone=self.contacts.pop(name)
        print(f"Đã xoá {name}: {phone}")
        self.save()
        return True

    def search(self,keyword):
        keyword=keyword.strip()
        result=[x for x in self.contacts if keyword.lower() in x.lower()]
        if len(result)==0:
            print("Tên không tồn tại")
            return False
        for name in result:
            print(f"{name:<15}{self.contacts[name]}")
        return True

    def show_all(self):
        if len(self.contacts)==0:
            print("Danh bạ trống")
        else:
            for name,phone in sorted(self.contacts.items()):
                print(f"{name:<15}{phone}")

    def __len__(self):
        return len(self.contacts)
