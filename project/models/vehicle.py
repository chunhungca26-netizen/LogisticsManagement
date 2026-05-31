from abc import ABC, abstractmethod


# =====================================================================
# TÍNH TRỪU TƯỢNG (ABSTRACTION) — Lớp cha trừu tượng
# =====================================================================
class Vehicle(ABC):
    """Lớp trừu tượng đại diện cho phương tiện vận chuyển"""

    def __init__(self, vehicle_id: str, brand: str, payload: float):
        # TÍNH ĐÓNG GÓI (ENCAPSULATION) — Thuộc tính Private
        self.__vehicle_id = vehicle_id
        self.__brand = brand
        self.__payload = payload

    @property
    def vehicle_id(self):
        return self.__vehicle_id

    @property
    def brand(self):
        return self.__brand

    @brand.setter
    def brand(self, value: str):
        if not value or not value.strip():
            raise ValueError("Tên hãng xe không được để trống!")
        self.__brand = value.strip()

    @property
    def payload(self):
        return self.__payload

    @payload.setter
    def payload(self, value: float):
        if value < 0:
            raise ValueError("Tải trọng không được phép nhỏ hơn 0!")
        self.__payload = value

    @abstractmethod
    def calculate_fee(self, distance: float, package_type: str) -> float:
        """Tính cước phí vận chuyển — bắt buộc override ở lớp con"""
        pass

    @abstractmethod
    def get_type_name(self) -> str:
        """Trả về tên loại xe tiếng Việt"""
        pass

    def to_dict(self) -> dict:
        return {
            "type": type(self).__name__,
            "vehicle_id": self.__vehicle_id,
            "brand": self.__brand,
            "payload": self.__payload,
        }


# =====================================================================
# TÍNH KẾ THỪA (INHERITANCE) & ĐA HÌNH (POLYMORPHISM)
# =====================================================================

class Motorbike(Vehicle):
    """Xe máy: phù hợp hàng nhỏ, dễ vỡ — cước 5.000đ/km"""

    BASE_RATE = 5_000  # đồng/km

    def __init__(self, vehicle_id: str, brand: str, payload: float):
        super().__init__(vehicle_id, brand, payload)

    def get_type_name(self) -> str:
        return "Xe máy"

    def calculate_fee(self, distance: float, package_type: str) -> float:
        """Xe máy: +10.000đ nếu hàng dễ vỡ (fragile)"""
        base_fee = distance * self.BASE_RATE
        if package_type.lower() == "fragile":
            return base_fee + 10_000
        return base_fee


class LightTruck(Vehicle):
    """Xe tải nhẹ: phù hợp hàng cồng kềnh — cước 15.000đ/km"""

    BASE_RATE = 15_000  # đồng/km

    def __init__(self, vehicle_id: str, brand: str, payload: float):
        super().__init__(vehicle_id, brand, payload)

    def get_type_name(self) -> str:
        return "Xe tải nhẹ"

    def calculate_fee(self, distance: float, package_type: str) -> float:
        """Xe tải nhẹ: +50.000đ nếu hàng cồng kềnh (bulky)"""
        base_fee = distance * self.BASE_RATE
        if package_type.lower() == "bulky":
            return base_fee + 50_000
        return base_fee


class RefrigeratedTruck(Vehicle):
    """Xe đông lạnh: phù hợp hàng cần bảo quản nhiệt — cước 25.000đ/km + 100.000đ phụ thu"""

    BASE_RATE = 25_000   # đồng/km
    COLD_SURCHARGE = 100_000  # phụ thu bảo quản lạnh

    def __init__(self, vehicle_id: str, brand: str, payload: float, temperature: float):
        super().__init__(vehicle_id, brand, payload)
        self.__temperature = temperature

    @property
    def temperature(self):
        return self.__temperature

    @temperature.setter
    def temperature(self, value: float):
        if value > 10:
            raise ValueError("Xe đông lạnh phải có nhiệt độ ≤ 10°C!")
        self.__temperature = value

    def get_type_name(self) -> str:
        return "Xe đông lạnh"

    def calculate_fee(self, distance: float, package_type: str) -> float:
        """Xe đông lạnh: luôn cộng phụ thu bảo quản lạnh"""
        return distance * self.BASE_RATE + self.COLD_SURCHARGE

    def to_dict(self) -> dict:
        d = super().to_dict()
        d["temperature"] = self.__temperature
        return d
