import uuid
from datetime import datetime


class Order:
    """Lớp đại diện cho một đơn hàng giao vận"""

    VALID_PACKAGE_TYPES = ["normal", "fragile", "bulky", "cold"]
    VALID_STATUSES = ["Chờ xử lý", "Đang giao", "Hoàn thành", "Đã huỷ"]

    def __init__(self, customer_name: str, distance: float,
                 package_type: str, order_id: str = None):
        # Cho phép truyền order_id vào để load từ JSON không bị mất mã
        self.__order_id = order_id if order_id else str(uuid.uuid4())[:8].upper()
        self.__customer_name = customer_name
        self.__distance = distance
        self.__package_type = package_type
        self.__status = "Chờ xử lý"
        self.__assigned_driver_id = None
        self.__assigned_vehicle_id = None
        self.__total_fee = 0.0
        self.__created_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    # --- GETTERS ---
    @property
    def order_id(self):
        return self.__order_id

    @property
    def customer_name(self):
        return self.__customer_name

    @customer_name.setter
    def customer_name(self, value: str):
        if not value or not value.strip():
            raise ValueError("Tên khách hàng không được để trống!")
        self.__customer_name = value.strip()

    @property
    def distance(self):
        return self.__distance

    @distance.setter
    def distance(self, value: float):
        if value <= 0:
            raise ValueError("Khoảng cách phải lớn hơn 0!")
        self.__distance = value

    @property
    def package_type(self):
        return self.__package_type

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, value: str):
        if value not in self.VALID_STATUSES:
            raise ValueError(f"Trạng thái không hợp lệ! Phải là: {self.VALID_STATUSES}")
        self.__status = value

    @property
    def assigned_driver_id(self):
        return self.__assigned_driver_id

    @assigned_driver_id.setter
    def assigned_driver_id(self, driver_id):
        self.__assigned_driver_id = driver_id

    @property
    def assigned_vehicle_id(self):
        return self.__assigned_vehicle_id

    @assigned_vehicle_id.setter
    def assigned_vehicle_id(self, vehicle_id):
        self.__assigned_vehicle_id = vehicle_id

    @property
    def total_fee(self):
        return self.__total_fee

    @total_fee.setter
    def total_fee(self, fee: float):
        if fee < 0:
            raise ValueError("Cước phí không được âm!")
        self.__total_fee = fee

    @property
    def created_at(self):
        return self.__created_at

    @created_at.setter
    def created_at(self, value: str):
        self.__created_at = value

    def to_dict(self) -> dict:
        return {
            "order_id": self.__order_id,
            "customer_name": self.__customer_name,
            "distance": self.__distance,
            "package_type": self.__package_type,
            "status": self.__status,
            "assigned_driver_id": self.__assigned_driver_id,
            "assigned_vehicle_id": self.__assigned_vehicle_id,
            "total_fee": self.__total_fee,
            "created_at": self.__created_at,
        }

    def __str__(self):
        return (f"[#{self.__order_id}] {self.__customer_name} | "
                f"Loại: {self.__package_type} | "
                f"Cự ly: {self.__distance} km | "
                f"Phí: {self.__total_fee:,.0f} VNĐ | "
                f"Trạng thái: {self.__status}")
