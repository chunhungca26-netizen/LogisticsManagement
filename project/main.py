from services.driver_service import DriverService
from services.vehicle_service import VehicleService
from services.order_service import OrderService
from views.menu import LogisticsMenu


def main():
    # 1. Khởi tạo các service (tự động nạp dữ liệu từ JSON nếu có)
    vehicle_service = VehicleService()
    driver_service = DriverService()
    order_service = OrderService(driver_service, vehicle_service)

    # 2. Khởi tạo giao diện menu
    menu = LogisticsMenu(order_service)

    # 3. Kích hoạt vòng lặp hệ thống
    menu.display_main_menu()


if __name__ == "__main__":
    main()
