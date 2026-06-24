class InventoryItem:
    def __init__(self, id, name, category, quantity, unit_price, storage_fee):
        self.id         = id
        self.name       = name
        self.category   = category
        self.quantity   = quantity
        self.unit_price = unit_price
        self.storage_fee = storage_fee
        self.total_inventory_value = 0
        self.inventory_type = "Chưa xác định"

        self.calculate_inventory_value()
        self.classify_inventory()

    def calculate_inventory_value(self):
        self.total_inventory_value = self.quantity * self.unit_price + self.storage_fee
        return self.total_inventory_value
    
    def classify_inventory(self):
        if self.total_inventory_value >= 50000000:
            self.inventory_type = "Rất cao"
        elif self.total_inventory_value >= 20000000:
            self.inventory_type = "Cao"
        elif self.total_inventory_value >= 5000000:
            self.inventory_type = "Trung bình"
        else:
            self.inventory_type = "Thấp"
    
class InventoryManager:
    def __init__(self):
        self.items = []
    
    def find_item_by_id(self, id):
        for item in self.items:
            if item.id == id:
                return item

    def input_data_validate(self, message):
        while True:
            value = input(message).strip()
            if value == "":
                print("[Lỗi] Dữ liệu không được trống!")
                continue
            return value
        
    def input_positive_data_validate(self, message):
        while True:
            try:
                value = input(message).strip()
                value = float(value)
                if value < 0:
                    print("[Lỗi] Giá trị phải lớn hơn hoặc bằng 0")
                    continue
                return value
            except ValueError:
                print("[Lỗi] Dữ liệu không phù hợp!")
                continue 

    
    def add_item(self):
        item_id = self.input_data_validate("Nhập mã hàng hóa: ").upper()
        duplicate_id = self.find_item_by_id(item_id)
        if duplicate_id:
            print("[Lỗi] Mã hàng hóa đã tồn tại!")
            return
        item_name = self.input_data_validate("Nhập tên hàng hóa: ").capitalize()
        item_category = self.input_data_validate("Nhập danh mục hàng hóa: ").capitalize()
        item_quantity = self.input_positive_data_validate("Nhập số lượng tồn kho: ")
        if not 0 <= item_quantity <= 100000:
            print("[Lỗi] Số lượng tồn kho từ 0 đến 100,000!")
            return
        item_unit_price = self.input_positive_data_validate("Nhập đơn giá của hàng hóa: ")
        item_storage_fee = self.input_positive_data_validate("Nhập chi phí lưu kho: ")

        new_item = InventoryItem(item_id, item_name, item_category, item_quantity, item_unit_price, item_storage_fee)
        self.items.append(new_item)
        print("[Thành công] Thêm thành hàng hóa thành công!")
    
    def show_all(self):
        if not self.items:
            print("Danh sách hàng hóa đang trống!")
            return
        
        print("-" * 120)
        print(
            f"{'Mã hàng hóa  ':<15}"
            f"{'Tên hàng hóa':<20}"
            f"{'Danh mục   ':<20}"
            f"{'Số lượng tồn Kho ':<15}"
            f"{'Đơn giá nhập ':<15}"
            f"{'Chi phí lưu kho ':<25}"
            f"{'Tổng giá trị tồn kho':<25}"
            f"{'Phân loại tồn kho  ':<20}"
        )
        print("-" * 120)
        for item in self.items:
            print(
                f"{item.id:<15}"
                f"{item.name:<20}"
                f"{item.category:<20}"
                f"{item.quantity:<15}"
                f"{item.unit_price:<15,.0f}"
                f"{item.storage_fee:<25}"
                f"{item.total_inventory_value:<25,.0f}"
                f"{item.inventory_type:<20}"
            )

    def update_item(self):
        update_item_id = self.input_data_validate("Nhập mã hàng hóa cần cập nhật: ").upper()
        item = self.find_item_by_id(update_item_id)
        if item:
            item.quantity = self.input_positive_data_validate("Cập nhật số lượng tồn kho: ")
            item.unit_price = self.input_positive_data_validate("Cập nhật đơn giá: ")
            item.storage_fee = self.input_positive_data_validate("Cập nhật chi phí lưu kho: ")

            print(f"Cập nhật thành công Hàng hóa [{update_item_id}]!")
        else: 
            print("Không tìm thấy hàng hóa cần cập nhật!")

    def delete_item(self):
        delete_item_id = self.input_data_validate("Nhập mã hàng hóa cần xóa: ").upper()
        item = self.find_item_by_id(delete_item_id)
        if item:
            choice_delete = input("Bạn có chắc muốn xóa hàng hóa này không? (Y/N)").lower()
            if choice_delete == "y":
                self.items.remove(item)
                print(f"Bạn đã xóa thành công hàng hóa [{delete_item_id}]!")
            elif choice_delete == "n":
                print("Hủy thao tác!")
                return
            else:
                print("Lựa chọn không hợp lệ!")
        else:
            print("Không tìm thấy hàng hóa cần xóa!") 

    def search_item(self):
        keyword = self.input_data_validate("Nhập từ khóa tìm kiếm: ").lower()
        result = []
        for item in self.items:
            if (keyword in item.name.lower() or keyword in item.category.lower()):
                result.append(item)
        
        if not result:
            print("Không tìm thấy hàng hóa phù hợp!")
            return
        print("---- Kết quả sau khi tìm kiếm ----")
        print("-" * 120)
        print(
            f"{'Mã hàng hóa  ':<15}"
            f"{'Tên hàng hóa':<20}"
            f"{'Danh mục   ':<20}"
            f"{'Số lượng tồn Kho ':<15}"
            f"{'Đơn giá nhập ':<15}"
            f"{'Chi phí lưu kho ':<25}"
            f"{'Tổng giá trị tồn kho':<25}"
            f"{'Phân loại tồn kho  ':<20}"
        )
        print("-" * 120)
        for item in result:
            print(
                f"{item.id:<15}"
                f"{item.name:<20}"
                f"{item.category:<20}"
                f"{item.quantity:<15}"
                f"{item.unit_price:<15,.0f}"
                f"{item.storage_fee:<25}"
                f"{item.total_inventory_value:<25,.0f}"
                f"{item.inventory_type:<20}"
            )

    

def menu():
    title = "MENU".center(50,"=")
    print(f"""
{title}
1. Hiển thị bảng danh sách hàng hóa.
2. Thêm hàng hóa mới.
3. Cập nhật hàng hóa.
4. Xóa hàng hóa.
5. Tìm kiếm hàng hóa.
6. Thoát
{"="*50}
""")

def main():
    manager_inventory = InventoryManager()
    while True:
        menu()
        user_choice = input("Nhập lựa chọn của bạn(1-6): ")
        match user_choice:
            case "1":
                manager_inventory.show_all()
            case "2":
                manager_inventory.add_item()
            case "3":
                manager_inventory.update_item()
            case "4":
                manager_inventory.delete_item()
            case "5":
                manager_inventory.search_item()
            case "6":
                print("Thoát chương trình!")
                break
            case _:
                print("Hệ thống không có chức năng này!")

if __name__ == "__main__":
    main()