from models.driver import Driver
from models.vehicle import Motorbike, LightTruck, RefrigeratedTruck
from models.order import Order


# ============================================================
# HELPER — In bảng đẹp, phân cách, tiêu đề
# ============================================================
def print_header(title: str):
    print("\n" + "=" * 55)
    print(f"   {title}")
    print("=" * 55)


def print_sub(title: str):
    print(f"\n--- {title} ---")


def pause():
    input("\n  [Nhấn Enter để tiếp tục...]")


# ============================================================
# MAIN MENU
# ============================================================
class LogisticsMenu:
    def __init__(self, order_service):
        self.order_service = order_service
        self.driver_service = order_service.driver_service
        self.vehicle_service = order_service.vehicle_service

    def display_main_menu(self):
        while True:
            print_header("HỆ THỐNG QUẢN LÝ GIAO HÀNG / LOGISTICS")
            print("  1. Quản lý Tài xế")
            print("  2. Quản lý Phương tiện")
            print("  3. Quản lý Đơn hàng")
            print("  4. Thống kê & Báo cáo")
            print("  0. Lưu & Thoát")
            print("-" * 55)
            choice = input("  Chọn chức năng: ").strip()

            if choice == "1":
                self.driver_menu()
            elif choice == "2":
                self.vehicle_menu()
            elif choice == "3":
                self.order_menu()
            elif choice == "4":
                self.statistics_menu()
            elif choice == "0":
                print("\n  Dữ liệu đã được lưu. Tạm biệt!\n")
                break
            else:
                print("Lựa chọn không hợp lệ!")

    # ===========================================================
    # QUẢN LÝ TÀI XẾ
    # ===========================================================
    def driver_menu(self):
        while True:
            print_header("QUẢN LÝ TÀI XẾ")
            print("  1. Thêm tài xế mới")
            print("  2. Xem danh sách tài xế")
            print("  3. Tìm kiếm tài xế")
            print("  4. Cập nhật thông tin tài xế")
            print("  5. Xoá tài xế")
            print("  0. Quay lại")
            choice = input("  Chọn: ").strip()

            if choice == "1":
                self._add_driver()
            elif choice == "2":
                self._list_drivers()
            elif choice == "3":
                self._search_driver()
            elif choice == "4":
                self._update_driver()
            elif choice == "5":
                self._delete_driver()
            elif choice == "0":
                break
            else:
                print("Lựa chọn không hợp lệ!")

    def _add_driver(self):
        print_sub("Thêm Tài Xế Mới")
        try:
            user_id = input("  Mã tài xế      : ").strip()
            if not user_id:
                raise ValueError("Mã tài xế không được để trống!")
            name = input("  Họ tên         : ").strip()
            phone = input("  Số điện thoại  : ").strip()
            license_ = input("  Số bằng lái    : ").strip()
            driver = Driver(user_id, name, phone, license_)
            self.driver_service.add_driver(driver)
            print(f"Đã thêm tài xế: {name} [{user_id}]")
        except ValueError as e:
            print(f" Lỗi: {e}")
        pause()

    def _list_drivers(self):
        print_sub("Danh Sách Tài Xế")
        print("  Sắp xếp: 1. Theo tên (A-Z)  2. Theo trạng thái  3. Mặc định")
        sort_choice = input("  Chọn: ").strip()

        if sort_choice == "1":
            drivers = self.driver_service.sort_by_name()
        elif sort_choice == "2":
            drivers = self.driver_service.sort_by_status()
        else:
            drivers = self.driver_service.get_all_drivers()

        if not drivers:
            print("  (Chưa có tài xế nào)")
        else:
            print(f"\n  {'Mã':<10} {'Họ tên':<22} {'SĐT':<14} {'Bằng lái':<12} {'Trạng thái'}")
            print("  " + "-" * 72)
            for d in drivers:
                status = "🟢 Rảnh" if d.is_available else "🔴 Đang giao"
                print(f"  {d.user_id:<10} {d.name:<22} {d.phone:<14} {d.license_number:<12} {status}")
        pause()

    def _search_driver(self):
        print_sub("Tìm Kiếm Tài Xế")
        print("  1. Tìm theo Mã  2. Tìm theo Tên")
        choice = input("  Chọn: ").strip()
        keyword = input("  Nhập từ khoá: ").strip()
        if not keyword:
            print(" Vui lòng nhập từ khoá!")
            pause()
            return

        if choice == "1":
            result = self.driver_service.find_by_id(keyword)
            results = [result] if result else []
        else:
            results = self.driver_service.find_by_name(keyword)

        if not results:
            print("  Không tìm thấy tài xế phù hợp.")
        else:
            print(f"\n  Tìm thấy {len(results)} kết quả:")
            for d in results:
                print(f"    {d}")
        pause()

    def _update_driver(self):
        print_sub("Cập Nhật Thông Tin Tài Xế")
        try:
            user_id = input("  Mã tài xế cần sửa: ").strip()
            driver = self.driver_service.find_by_id(user_id)
            if not driver:
                raise ValueError(f"Không tìm thấy tài xế '{user_id}'!")
            print(f"  Thông tin hiện tại: {driver}")
            print("  (Nhấn Enter để giữ nguyên)")
            name = input(f"  Họ tên mới [{driver.name}]: ").strip() or None
            phone = input(f"  SĐT mới [{driver.phone}]: ").strip() or None
            license_ = input(f"  Bằng lái mới [{driver.license_number}]: ").strip() or None
            self.driver_service.update_driver(user_id, name, phone, license_)
            print("  ✅ Cập nhật thành công!")
        except ValueError as e:
            print(f" Lỗi: {e}")
        pause()

    def _delete_driver(self):
        print_sub("Xoá Tài Xế")
        try:
            user_id = input("  Mã tài xế cần xoá: ").strip()
            driver = self.driver_service.find_by_id(user_id)
            if not driver:
                raise ValueError(f"Không tìm thấy tài xế '{user_id}'!")
            confirm = input(f"  Xác nhận xoá '{driver.name}'? (y/n): ").strip().lower()
            if confirm == "y":
                self.driver_service.delete_driver(user_id)
                print("  ✅ Đã xoá tài xế!")
            else:
                print("  ↩  Đã huỷ.")
        except ValueError as e:
            print(f" Lỗi: {e}")
        pause()

    # ===========================================================
    # QUẢN LÝ PHƯƠNG TIỆN
    # ===========================================================
    def vehicle_menu(self):
        while True:
            print_header("QUẢN LÝ PHƯƠNG TIỆN")
            print("  1. Thêm xe mới")
            print("  2. Xem danh sách xe")
            print("  3. Tìm kiếm xe")
            print("  4. Cập nhật thông tin xe")
            print("  5. Xoá xe")
            print("  0. Quay lại")
            choice = input("  Chọn: ").strip()

            if choice == "1":
                self._add_vehicle()
            elif choice == "2":
                self._list_vehicles()
            elif choice == "3":
                self._search_vehicle()
            elif choice == "4":
                self._update_vehicle()
            elif choice == "5":
                self._delete_vehicle()
            elif choice == "0":
                break
            else:
                print(" Lựa chọn không hợp lệ!")

    def _add_vehicle(self):
        print_sub("Thêm Phương Tiện Mới")
        try:
            print("  Loại xe: 1. Xe máy   2. Xe tải nhẹ   3. Xe đông lạnh")
            v_type = input("  Chọn loại: ").strip()
            if v_type not in ["1", "2", "3"]:
                raise ValueError("Loại xe không hợp lệ!")
            v_id = input("  Mã xe       : ").strip()
            if not v_id:
                raise ValueError("Mã xe không được để trống!")
            brand = input("  Hãng xe     : ").strip()
            payload = float(input("  Tải trọng (kg): ").strip())
            if payload < 0:
                raise ValueError("Tải trọng không được âm!")

            if v_type == "1":
                vehicle = Motorbike(v_id, brand, payload)
            elif v_type == "2":
                vehicle = LightTruck(v_id, brand, payload)
            else:
                temp = float(input("  Nhiệt độ bảo quản (°C, tối đa 10°C): ").strip())
                vehicle = RefrigeratedTruck(v_id, brand, payload, temp)

            self.vehicle_service.add_vehicle(vehicle)
            print(f" Đã thêm xe: {brand} [{v_id}] — {vehicle.get_type_name()}")
        except ValueError as e:
            print(f" Lỗi: {e}")
        pause()

    def _list_vehicles(self):
        print_sub("Danh Sách Phương Tiện")
        print("  Sắp xếp: 1. Tải trọng tăng dần  2. Tải trọng giảm dần  3. Theo loại xe  4. Mặc định")
        sort_choice = input("  Chọn: ").strip()

        if sort_choice == "1":
            vehicles = self.vehicle_service.sort_by_payload(reverse=False)
        elif sort_choice == "2":
            vehicles = self.vehicle_service.sort_by_payload(reverse=True)
        elif sort_choice == "3":
            vehicles = self.vehicle_service.sort_by_type()
        else:
            vehicles = self.vehicle_service.get_all_vehicles()

        if not vehicles:
            print("  (Chưa có xe nào)")
        else:
            print(f"\n  {'Mã xe':<12} {'Hãng':<18} {'Loại xe':<18} {'Tải trọng':>10}")
            print("  " + "-" * 62)
            for v in vehicles:
                print(f"  {v.vehicle_id:<12} {v.brand:<18} {v.get_type_name():<18} {v.payload:>8.1f} kg")
        pause()

    def _search_vehicle(self):
        print_sub("Tìm Kiếm Phương Tiện")
        print("  1. Tìm theo Mã xe  2. Tìm theo Hãng")
        choice = input("  Chọn: ").strip()
        keyword = input("  Nhập từ khoá: ").strip()

        if choice == "1":
            result = self.vehicle_service.find_by_id(keyword)
            results = [result] if result else []
        else:
            results = self.vehicle_service.find_by_brand(keyword)

        if not results:
            print("  Không tìm thấy xe phù hợp.")
        else:
            for v in results:
                extra = f" | Nhiệt độ: {v.temperature}°C" if hasattr(v, "temperature") else ""
                print(f"  [{v.vehicle_id}] {v.brand} — {v.get_type_name()} — {v.payload} kg{extra}")
        pause()

    def _update_vehicle(self):
        print_sub("Cập Nhật Thông Tin Xe")
        try:
            v_id = input("  Mã xe cần sửa: ").strip()
            vehicle = self.vehicle_service.find_by_id(v_id)
            if not vehicle:
                raise ValueError(f"Không tìm thấy xe '{v_id}'!")
            print(f"  Hiện tại: {vehicle.brand} — {vehicle.get_type_name()} — {vehicle.payload} kg")
            print("  (Nhấn Enter để giữ nguyên)")
            brand_new = input(f"  Hãng mới [{vehicle.brand}]: ").strip() or None
            payload_str = input(f"  Tải trọng mới [{vehicle.payload}]: ").strip()
            payload_new = float(payload_str) if payload_str else None
            self.vehicle_service.update_vehicle(v_id, brand_new, payload_new)
            print(" Cập nhật thành công!")
        except ValueError as e:
            print(f" Lỗi: {e}")
        pause()

    def _delete_vehicle(self):
        print_sub("Xoá Phương Tiện")
        try:
            v_id = input("  Mã xe cần xoá: ").strip()
            vehicle = self.vehicle_service.find_by_id(v_id)
            if not vehicle:
                raise ValueError(f"Không tìm thấy xe '{v_id}'!")
            confirm = input(f"  Xác nhận xoá xe '{vehicle.brand}'? (y/n): ").strip().lower()
            if confirm == "y":
                self.vehicle_service.delete_vehicle(v_id)
                print( "Đã xoá xe!")
            else:
                print("  ↩  Đã huỷ.")
        except ValueError as e:
            print(f"  Lỗi: {e}")
        pause()

    # ===========================================================
    # QUẢN LÝ ĐƠN HÀNG
    # ===========================================================
    def order_menu(self):
        while True:
            print_header("QUẢN LÝ ĐƠN HÀNG")
            print("  1. Tạo đơn hàng mới")
            print("  2. Xem danh sách đơn hàng")
            print("  3. Tìm kiếm đơn hàng")
            print("  4. Hoàn thành đơn hàng")
            print("  5. Huỷ đơn hàng")
            print("  6. Xoá đơn hàng (đã hoàn thành/đã huỷ)")
            print("  0. Quay lại")
            choice = input("  Chọn: ").strip()

            if choice == "1":
                self._create_order()
            elif choice == "2":
                self._list_orders()
            elif choice == "3":
                self._search_order()
            elif choice == "4":
                self._complete_order()
            elif choice == "5":
                self._cancel_order()
            elif choice == "6":
                self._delete_order()
            elif choice == "0":
                break
            else:
                print(" Lựa chọn không hợp lệ!")

    def _create_order(self):
        print_sub("Tạo Đơn Hàng Mới")
        try:
            customer = input("  Tên khách hàng    : ").strip()
            if not customer:
                raise ValueError("Tên khách hàng không được để trống!")
            distance = float(input("  Khoảng cách (km)  : ").strip())
            if distance <= 0:
                raise ValueError("Khoảng cách phải lớn hơn 0!")
            print("  Loại hàng: normal (thường) | fragile (dễ vỡ) | bulky (cồng kềnh) | cold (đông lạnh)")
            pkg_type = input("  Loại hàng         : ").strip().lower()
            if pkg_type not in Order.VALID_PACKAGE_TYPES:
                raise ValueError(f"Loại hàng không hợp lệ! Chọn: {Order.VALID_PACKAGE_TYPES}")

            order = self.order_service.create_order(customer, distance, pkg_type)
            driver = self.driver_service.find_by_id(order.assigned_driver_id)
            vehicle = self.vehicle_service.find_by_id(order.assigned_vehicle_id)
            print(f"\n Tạo đơn thành công!")
            print(f"  Mã đơn     : #{order.order_id}")
            print(f"  Tài xế     : {driver.name} ({driver.phone})")
            print(f"  Phương tiện: {vehicle.brand} ({vehicle.get_type_name()})")
            print(f"  Cước phí   : {order.total_fee:,.0f} VNĐ")
        except ValueError as e:
            print(f"  Lỗi: {e}")
        pause()

    def _list_orders(self):
        print_sub("Danh Sách Đơn Hàng")
        print("  Lọc theo trạng thái: 1. Tất cả  2. Chờ xử lý  3. Đang giao  4. Hoàn thành  5. Đã huỷ")
        f_choice = input("  Lọc: ").strip()
        status_map = {"2": "Chờ xử lý", "3": "Đang giao", "4": "Hoàn thành", "5": "Đã huỷ"}

        orders = self.order_service.filter_by_status(status_map[f_choice]) \
            if f_choice in status_map else self.order_service.get_all_orders()

        print("  Sắp xếp: 1. Cước phí giảm dần  2. Cự ly tăng dần  3. Ngày mới nhất")
        s_choice = input("  Sắp xếp: ").strip()
        if s_choice == "1":
            orders = sorted(orders, key=lambda o: o.total_fee, reverse=True)
        elif s_choice == "2":
            orders = sorted(orders, key=lambda o: o.distance)
        elif s_choice == "3":
            orders = sorted(orders, key=lambda o: o.created_at, reverse=True)

        if not orders:
            print("  (Không có đơn hàng nào)")
        else:
            print(f"\n  {'Mã đơn':<10} {'Khách hàng':<20} {'Loại':<10} {'Cự ly':>7} {'Cước phí':>14} {'Trạng thái'}")
            print("  " + "-" * 76)
            for o in orders:
                print(f"  #{o.order_id:<9} {o.customer_name:<20} {o.package_type:<10} "
                      f"{o.distance:>5.1f}km {o.total_fee:>12,.0f}đ  {o.status}")
        pause()

    def _search_order(self):
        print_sub("Tìm Kiếm Đơn Hàng")
        print("  1. Tìm theo Mã đơn  2. Tìm theo Tên khách hàng")
        choice = input("  Chọn: ").strip()
        keyword = input("  Nhập từ khoá: ").strip()

        if choice == "1":
            result = self.order_service.find_by_id(keyword)
            results = [result] if result else []
        else:
            results = self.order_service.find_by_customer(keyword)

        if not results:
            print("  Không tìm thấy đơn hàng phù hợp.")
        else:
            for o in results:
                print(f"  {o}")
        pause()

    def _complete_order(self):
        print_sub("Hoàn Thành Đơn Hàng")
        try:
            order_id = input("  Nhập mã đơn: ").strip().upper()
            self.order_service.complete_order(order_id)
            print(f" Đơn #{order_id} đã hoàn thành!")
        except ValueError as e:
            print(f" Lỗi: {e}")
        pause()

    def _cancel_order(self):
        print_sub("Huỷ Đơn Hàng")
        try:
            order_id = input("  Nhập mã đơn: ").strip().upper()
            confirm = input(f"  Xác nhận huỷ đơn #{order_id}? (y/n): ").strip().lower()
            if confirm == "y":
                self.order_service.cancel_order(order_id)
                print(f" Đơn #{order_id} đã bị huỷ!")
            else:
                print("  ↩  Đã huỷ thao tác.")
        except ValueError as e:
            print(f"  Lỗi: {e}")
        pause()

    def _delete_order(self):
        print_sub("Xoá Đơn Hàng")
        try:
            order_id = input("  Nhập mã đơn: ").strip().upper()
            confirm = input(f"  Xác nhận xoá vĩnh viễn đơn #{order_id}? (y/n): ").strip().lower()
            if confirm == "y":
                self.order_service.delete_order(order_id)
                print(f"  Đã xoá đơn #{order_id}!")
            else:
                print("  ↩  Đã huỷ thao tác.")
        except ValueError as e:
            print(f"  Lỗi: {e}")
        pause()

    # ===========================================================
    # THỐNG KÊ & BÁO CÁO
    # ===========================================================
    def statistics_menu(self):
        while True:
            print_header("THỐNG KÊ & BÁO CÁO")
            print("  1. Thống kê tổng hợp")
            print("  2. Xuất báo cáo đơn hàng ra file CSV")
            print("  0. Quay lại")
            choice = input("  Chọn: ").strip()

            if choice == "1":
                self._show_statistics()
            elif choice == "2":
                self._export_csv()
            elif choice == "0":
                break

    def _show_statistics(self):
        print_sub("Thống Kê Tổng Hợp")
        stats = self.order_service.get_statistics()

        print(f"\n  Tổng số đơn hàng   : {stats['total_orders']}")
        print(f"  Đơn đã hoàn thành  : {stats['completed_orders']}")
        print(f"  Tổng doanh thu     : {stats['total_revenue']:,.0f} VNĐ")
        print(f"  Cước phí TB/đơn    : {stats['avg_fee']:,.0f} VNĐ")

        print(f"\n  Đơn theo trạng thái:")
        for status, count in stats['status_count'].items():
            print(f"    - {status:<15}: {count} đơn")

        print(f"\n  Doanh thu theo loại hàng:")
        for pkg, revenue in stats['by_package'].items():
            print(f"    - {pkg:<10}: {revenue:,.0f} VNĐ")

        print(f"\n  Top 3 tài xế nhiều đơn nhất:")
        if stats['top_drivers']:
            for i, (driver_id, count) in enumerate(stats['top_drivers'], 1):
                driver = self.driver_service.find_by_id(driver_id)
                name = driver.name if driver else driver_id
                print(f"    {i}. {name:<20} — {count} đơn")
        else:
            print("    (Chưa có dữ liệu)")
        pause()

    def _export_csv(self):
        print_sub("Xuất Báo Cáo CSV")
        try:
            filepath = self.order_service.export_to_csv()
            print(f"  Xuất thành công! File lưu tại: {filepath}")
        except Exception as e:
            print(f"  Lỗi khi xuất CSV: {e}")
        pause()
