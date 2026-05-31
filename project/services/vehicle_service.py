import json
import os
from models.vehicle import Vehicle, Motorbike, LightTruck, RefrigeratedTruck


class VehicleService:
    """Service quản lý danh sách phương tiện — CRUD, tìm kiếm, sắp xếp"""

    def __init__(self, data_file="data/vehicles.json"):
        self.data_file = data_file
        self.vehicles: list[Vehicle] = []
        self.load_from_json()

    # ----------------------------------------------------------------
    # CRUD
    # ----------------------------------------------------------------
    def add_vehicle(self, vehicle: Vehicle) -> bool:
        if self.find_by_id(vehicle.vehicle_id):
            raise ValueError(f"Mã xe '{vehicle.vehicle_id}' đã tồn tại!")
        self.vehicles.append(vehicle)
        self.save_to_json()
        return True

    def update_vehicle(self, vehicle_id: str, brand: str = None,
                       payload: float = None) -> bool:
        vehicle = self.find_by_id(vehicle_id)
        if not vehicle:
            raise ValueError(f"Không tìm thấy xe có mã '{vehicle_id}'!")
        if brand:
            vehicle.brand = brand
        if payload is not None:
            vehicle.payload = payload
        self.save_to_json()
        return True

    def delete_vehicle(self, vehicle_id: str) -> bool:
        vehicle = self.find_by_id(vehicle_id)
        if not vehicle:
            raise ValueError(f"Không tìm thấy xe có mã '{vehicle_id}'!")
        self.vehicles.remove(vehicle)
        self.save_to_json()
        return True

    def get_all_vehicles(self) -> list[Vehicle]:
        return self.vehicles

    def find_by_id(self, vehicle_id: str) -> Vehicle | None:
        for v in self.vehicles:
            if v.vehicle_id.lower() == vehicle_id.lower():
                return v
        return None

    def find_by_brand(self, keyword: str) -> list[Vehicle]:
        keyword = keyword.lower()
        return [v for v in self.vehicles if keyword in v.brand.lower()]

    def get_available_vehicles(self, package_type: str) -> list[Vehicle]:
        """Lọc xe phù hợp với loại hàng"""
        result = []
        pt = package_type.lower()
        for v in self.vehicles:
            if pt == "fragile" and isinstance(v, Motorbike):
                result.append(v)
            elif pt == "bulky" and isinstance(v, LightTruck):
                result.append(v)
            elif pt == "cold" and isinstance(v, RefrigeratedTruck):
                result.append(v)
            elif pt == "normal":
                result.append(v)
        return result

    # ----------------------------------------------------------------
    # SẮP XẾP
    # ----------------------------------------------------------------
    def sort_by_payload(self, reverse: bool = False) -> list[Vehicle]:
        return sorted(self.vehicles, key=lambda v: v.payload, reverse=reverse)

    def sort_by_type(self) -> list[Vehicle]:
        return sorted(self.vehicles, key=lambda v: type(v).__name__)

    # ----------------------------------------------------------------
    # FILE I/O
    # ----------------------------------------------------------------
    def save_to_json(self):
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump([v.to_dict() for v in self.vehicles], f,
                      ensure_ascii=False, indent=4)

    def load_from_json(self):
        if not os.path.exists(self.data_file):
            return
        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                data_list = json.load(f)
            for item in data_list:
                t = item["type"]
                if t == "Motorbike":
                    v = Motorbike(item["vehicle_id"], item["brand"], item["payload"])
                elif t == "LightTruck":
                    v = LightTruck(item["vehicle_id"], item["brand"], item["payload"])
                elif t == "RefrigeratedTruck":
                    v = RefrigeratedTruck(item["vehicle_id"], item["brand"],
                                         item["payload"], item["temperature"])
                else:
                    continue
                self.vehicles.append(v)
        except Exception:
            self.vehicles = []
