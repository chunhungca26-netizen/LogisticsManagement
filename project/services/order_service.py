import json
import os
import csv
from datetime import datetime
from models.order import Order


class OrderService:
    """Service quản lý đơn hàng — CRUD, giao dịch, thống kê, xuất CSV"""

    def __init__(self, driver_service, vehicle_service,
                 data_file="data/orders.json"):
        self.driver_service = driver_service
        self.vehicle_service = vehicle_service
        self.data_file = data_file
        self.orders: list[Order] = []
        self.load_from_json()

    # ----------------------------------------------------------------
    # TRANSACTION LOGIC — Tạo đơn + phân công tự động
    # ----------------------------------------------------------------
    def create_order(self, customer_name: str, distance: float,
                     package_type: str) -> Order | None:
        """Tạo đơn hàng, tự động phân công tài xế rảnh + xe phù hợp"""
        order = Order(customer_name, distance, package_type)

        available_drivers = self.driver_service.get_available_drivers()
        if not available_drivers:
            raise ValueError("Không có tài xế rảnh để nhận đơn!")

        available_vehicles = self.vehicle_service.get_available_vehicles(package_type)
        if not available_vehicles:
            raise ValueError(f"Không có xe phù hợp với loại hàng '{package_type}'!")

        driver = available_drivers[0]
        vehicle = available_vehicles[0]

        # ĐA HÌNH — gọi calculate_fee() tuỳ loại xe
        fee = vehicle.calculate_fee(distance, package_type)

        order.assigned_driver_id = driver.user_id
        order.assigned_vehicle_id = vehicle.vehicle_id
        order.total_fee = fee
        order.status = "Đang giao"

        driver.is_available = False
        driver.current_vehicle_id = vehicle.vehicle_id

        self.orders.append(order)
        self.save_to_json()
        self.driver_service.save_to_json()
        return order

    def complete_order(self, order_id: str) -> bool:
        """Hoàn thành đơn hàng, trả tài xế về trạng thái rảnh"""
        order = self.find_by_id(order_id)
        if not order:
            raise ValueError(f"Không tìm thấy đơn hàng #{order_id}!")
        if order.status != "Đang giao":
            raise ValueError(f"Đơn #{order_id} không ở trạng thái 'Đang giao'!")

        order.status = "Hoàn thành"
        driver = self.driver_service.find_by_id(order.assigned_driver_id)
        if driver:
            driver.is_available = True
            driver.current_vehicle_id = None
            self.driver_service.save_to_json()
        self.save_to_json()
        return True

    def cancel_order(self, order_id: str) -> bool:
        """Huỷ đơn hàng đang chờ xử lý hoặc đang giao"""
        order = self.find_by_id(order_id)
        if not order:
            raise ValueError(f"Không tìm thấy đơn hàng #{order_id}!")
        if order.status == "Hoàn thành":
            raise ValueError("Không thể huỷ đơn hàng đã hoàn thành!")

        if order.status == "Đang giao":
            driver = self.driver_service.find_by_id(order.assigned_driver_id)
            if driver:
                driver.is_available = True
                driver.current_vehicle_id = None
                self.driver_service.save_to_json()

        order.status = "Đã huỷ"
        self.save_to_json()
        return True

    def delete_order(self, order_id: str) -> bool:
        """Xoá đơn hàng đã hoàn thành hoặc đã huỷ khỏi hệ thống"""
        order = self.find_by_id(order_id)
        if not order:
            raise ValueError(f"Không tìm thấy đơn hàng #{order_id}!")
        if order.status in ["Đang giao", "Chờ xử lý"]:
            raise ValueError("Chỉ xoá được đơn đã hoàn thành hoặc đã huỷ!")
        self.orders.remove(order)
        self.save_to_json()
        return True

    # ----------------------------------------------------------------
    # ĐỌC / TÌM KIẾM / SẮP XẾP
    # ----------------------------------------------------------------
    def get_all_orders(self) -> list[Order]:
        return self.orders

    def find_by_id(self, order_id: str) -> Order | None:
        for o in self.orders:
            if o.order_id.upper() == order_id.upper():
                return o
        return None

    def find_by_customer(self, keyword: str) -> list[Order]:
        keyword = keyword.lower()
        return [o for o in self.orders if keyword in o.customer_name.lower()]

    def filter_by_status(self, status: str) -> list[Order]:
        return [o for o in self.orders if o.status == status]

    def sort_by_fee(self, reverse: bool = True) -> list[Order]:
        return sorted(self.orders, key=lambda o: o.total_fee, reverse=reverse)

    def sort_by_distance(self, reverse: bool = False) -> list[Order]:
        return sorted(self.orders, key=lambda o: o.distance, reverse=reverse)

    def sort_by_date(self, reverse: bool = True) -> list[Order]:
        return sorted(self.orders, key=lambda o: o.created_at, reverse=reverse)

    # ----------------------------------------------------------------
    # THỐNG KÊ & BÁO CÁO
    # ----------------------------------------------------------------
    def get_statistics(self) -> dict:
        """Thống kê tổng hợp hệ thống"""
        completed = [o for o in self.orders if o.status == "Hoàn thành"]
        total_revenue = sum(o.total_fee for o in completed)

        # Doanh thu theo loại hàng
        by_package = {}
        for o in completed:
            by_package[o.package_type] = by_package.get(o.package_type, 0) + o.total_fee

        # Top 3 tài xế theo số đơn hoàn thành
        driver_count = {}
        for o in completed:
            if o.assigned_driver_id:
                driver_count[o.assigned_driver_id] = driver_count.get(o.assigned_driver_id, 0) + 1
        top_drivers = sorted(driver_count.items(), key=lambda x: x[1], reverse=True)[:3]

        # Đơn theo trạng thái
        status_count = {}
        for o in self.orders:
            status_count[o.status] = status_count.get(o.status, 0) + 1

        return {
            "total_orders": len(self.orders),
            "completed_orders": len(completed),
            "total_revenue": total_revenue,
            "by_package": by_package,
            "top_drivers": top_drivers,
            "status_count": status_count,
            "avg_fee": total_revenue / len(completed) if completed else 0,
        }

    def export_to_csv(self, filepath: str = "data/orders_export.csv") -> str:
        """Xuất toàn bộ đơn hàng ra file CSV"""
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        fieldnames = ["Mã đơn", "Khách hàng", "Loại hàng", "Cự ly (km)",
                      "Cước phí (VNĐ)", "Tài xế", "Phương tiện",
                      "Trạng thái", "Ngày tạo"]
        with open(filepath, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for o in self.orders:
                writer.writerow({
                    "Mã đơn": o.order_id,
                    "Khách hàng": o.customer_name,
                    "Loại hàng": o.package_type,
                    "Cự ly (km)": o.distance,
                    "Cước phí (VNĐ)": f"{o.total_fee:,.0f}",
                    "Tài xế": o.assigned_driver_id or "—",
                    "Phương tiện": o.assigned_vehicle_id or "—",
                    "Trạng thái": o.status,
                    "Ngày tạo": o.created_at,
                })
        return filepath

    # ----------------------------------------------------------------
    # FILE I/O
    # ----------------------------------------------------------------
    def save_to_json(self):
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump([o.to_dict() for o in self.orders], f,
                      ensure_ascii=False, indent=4)

    def load_from_json(self):
        if not os.path.exists(self.data_file):
            return
        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                data_list = json.load(f)
            for item in data_list:
                # Truyền order_id vào để giữ nguyên mã đơn gốc
                o = Order(item["customer_name"], item["distance"],
                          item["package_type"], order_id=item["order_id"])
                o.status = item["status"]
                o.assigned_driver_id = item["assigned_driver_id"]
                o.assigned_vehicle_id = item["assigned_vehicle_id"]
                o.total_fee = item["total_fee"]
                o.created_at = item.get("created_at", "N/A")
                self.orders.append(o)
        except Exception:
            self.orders = []
