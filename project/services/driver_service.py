import json
import os
from models.driver import Driver


class DriverService:
    """Service quản lý danh sách tài xế — CRUD, tìm kiếm, sắp xếp"""

    def __init__(self, data_file="data/drivers.json"):
        self.data_file = data_file
        self.drivers: list[Driver] = []
        self.load_from_json()

    # ----------------------------------------------------------------
    # CRUD
    # ----------------------------------------------------------------
    def add_driver(self, driver: Driver) -> bool:
        """Thêm tài xế mới — kiểm tra trùng ID"""
        if self.find_by_id(driver.user_id):
            raise ValueError(f"Mã tài xế '{driver.user_id}' đã tồn tại!")
        self.drivers.append(driver)
        self.save_to_json()
        return True

    def update_driver(self, user_id: str, name: str = None,
                      phone: str = None, license_number: str = None) -> bool:
        """Cập nhật thông tin tài xế theo ID"""
        driver = self.find_by_id(user_id)
        if not driver:
            raise ValueError(f"Không tìm thấy tài xế có mã '{user_id}'!")
        if name:
            driver.name = name
        if phone:
            driver.phone = phone
        if license_number:
            driver.license_number = license_number
        self.save_to_json()
        return True

    def delete_driver(self, user_id: str) -> bool:
        """Xoá tài xế — không cho xoá nếu đang giao hàng"""
        driver = self.find_by_id(user_id)
        if not driver:
            raise ValueError(f"Không tìm thấy tài xế có mã '{user_id}'!")
        if not driver.is_available:
            raise ValueError("Không thể xoá tài xế đang trong chuyến giao hàng!")
        self.drivers.remove(driver)
        self.save_to_json()
        return True

    def get_all_drivers(self) -> list[Driver]:
        return self.drivers

    def find_by_id(self, user_id: str) -> Driver | None:
        for d in self.drivers:
            if d.user_id.lower() == user_id.lower():
                return d
        return None

    def find_by_name(self, keyword: str) -> list[Driver]:
        """Tìm kiếm tài xế theo tên (không phân biệt hoa thường)"""
        keyword = keyword.lower()
        return [d for d in self.drivers if keyword in d.name.lower()]

    def get_available_drivers(self) -> list[Driver]:
        return [d for d in self.drivers if d.is_available]

    # ----------------------------------------------------------------
    # SẮP XẾP
    # ----------------------------------------------------------------
    def sort_by_name(self, reverse: bool = False) -> list[Driver]:
        return sorted(self.drivers, key=lambda d: d.name, reverse=reverse)

    def sort_by_status(self) -> list[Driver]:
        """Tài xế rảnh lên trước"""
        return sorted(self.drivers, key=lambda d: not d.is_available)

    # ----------------------------------------------------------------
    # FILE I/O
    # ----------------------------------------------------------------
    def save_to_json(self):
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump([d.to_dict() for d in self.drivers], f,
                      ensure_ascii=False, indent=4)

    def load_from_json(self):
        if not os.path.exists(self.data_file):
            return
        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                data_list = json.load(f)
            for item in data_list:
                d = Driver(item["user_id"], item["name"],
                           item["phone"], item["license_number"])
                d.is_available = item["is_available"]
                d.current_vehicle_id = item["current_vehicle_id"]
                self.drivers.append(d)
        except Exception:
            self.drivers = []
