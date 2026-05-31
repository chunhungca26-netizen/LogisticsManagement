# 🚚 Hệ Thống Quản Lý Giao Hàng / Logistics Management System

> **Môn học:** Phương pháp lập trình 1  
> **Đề tài:** Chủ đề 8 — Delivery / Logistics Management System  
> **Ngôn ngữ:** Python 3.10+  
> **Giao diện:** CLI (Command Line Interface)

---

## 📁 Cấu Trúc Dự Án

```
project/
├── main.py                        # Điểm khởi chạy chính
├── models/                        # Tầng Model (dữ liệu & OOP)
│   ├── vehicle.py                 # Vehicle (ABC) → Motorbike, LightTruck, RefrigeratedTruck
│   ├── driver.py                  # User (base) → Driver
│   └── order.py                   # Order
├── services/                      # Tầng Service (nghiệp vụ)
│   ├── driver_service.py          # CRUD, tìm kiếm, sắp xếp tài xế
│   ├── vehicle_service.py         # CRUD, tìm kiếm, sắp xếp xe
│   └── order_service.py           # CRUD, giao dịch, thống kê, xuất CSV
├── views/                         # Tầng View (giao diện CLI)
│   └── menu.py                    # Menu tương tác toàn bộ hệ thống
└── data/                          # Lưu trữ dữ liệu JSON (tự tạo khi chạy)
    ├── drivers.json
    ├── vehicles.json
    └── orders.json
```

---

## 🚀 Hướng Dẫn Chạy

### Yêu cầu
- Python **3.10** trở lên (dùng type hints `X | None`)
- Không cần cài thêm thư viện ngoài

### Chạy chương trình

```bash
cd project
python main.py
```

---

## 🎯 Các Tính Năng

### Quản lý Tài xế
- ✅ Thêm tài xế mới (kiểm tra trùng mã)
- ✅ Xem danh sách — sắp xếp theo tên / trạng thái
- ✅ Tìm kiếm theo mã hoặc tên
- ✅ Cập nhật thông tin (tên, SĐT, bằng lái)
- ✅ Xoá tài xế (không cho xoá khi đang giao hàng)

### Quản lý Phương tiện
- ✅ Thêm xe: Xe máy / Xe tải nhẹ / Xe đông lạnh
- ✅ Xem danh sách — sắp xếp theo tải trọng / loại xe
- ✅ Tìm kiếm theo mã hoặc hãng xe
- ✅ Cập nhật hãng xe, tải trọng
- ✅ Xoá xe

### Quản lý Đơn hàng
- ✅ Tạo đơn — tự động phân công tài xế rảnh + xe phù hợp loại hàng
- ✅ Xem danh sách — lọc theo trạng thái, sắp xếp theo cước phí / cự ly / ngày
- ✅ Tìm kiếm theo mã đơn hoặc tên khách hàng
- ✅ Hoàn thành đơn hàng (trả tài xế về trạng thái rảnh)
- ✅ Huỷ đơn hàng
- ✅ Xoá đơn hàng đã hoàn thành hoặc đã huỷ

### Thống kê & Báo cáo
- ✅ Tổng số đơn, tổng doanh thu, cước phí trung bình
- ✅ Thống kê đơn theo từng trạng thái
- ✅ Doanh thu theo loại hàng (normal / fragile / bulky / cold)
- ✅ Top 3 tài xế nhiều đơn hoàn thành nhất
- ✅ Xuất toàn bộ đơn hàng ra file **CSV** (`data/orders_export.csv`)

---

## 🏗️ Thiết Kế OOP

### 4 Tính Chất OOP

| Tính chất | Áp dụng |
|-----------|---------|
| **Encapsulation** | Toàn bộ thuộc tính nhạy cảm là `__private`, giao tiếp qua `@property` + setter có validation |
| **Inheritance** | `User → Driver`, `Vehicle → Motorbike / LightTruck / RefrigeratedTruck` |
| **Polymorphism** | `calculate_fee()` được override khác nhau ở từng loại xe |
| **Abstraction** | `Vehicle` là Abstract Base Class với `@abstractmethod calculate_fee()` và `get_type_name()` |

### Kiến trúc phân tầng (Layered Architecture)

```
views/   ──► (gọi)  ──► services/   ──► (dùng)  ──► models/
(Menu CLI)           (Business Logic)             (Data Classes)
```

### Bảng cước phí

| Loại xe | Cước cơ bản | Phụ thu |
|---------|-------------|---------|
| Xe máy (`Motorbike`) | 5.000đ/km | +10.000đ nếu hàng dễ vỡ (fragile) |
| Xe tải nhẹ (`LightTruck`) | 15.000đ/km | +50.000đ nếu hàng cồng kềnh (bulky) |
| Xe đông lạnh (`RefrigeratedTruck`) | 25.000đ/km | +100.000đ phụ thu bảo quản lạnh |

### Phân công xe theo loại hàng

| Loại hàng | Xe phù hợp |
|-----------|-----------|
| `normal` | Tất cả loại xe |
| `fragile` (dễ vỡ) | Xe máy |
| `bulky` (cồng kềnh) | Xe tải nhẹ |
| `cold` (đông lạnh) | Xe đông lạnh |

---

## 💾 Lưu Trữ Dữ Liệu

Dữ liệu được tự động lưu vào thư mục `data/` dưới dạng JSON sau mỗi thao tác thêm/sửa/xoá. Khi khởi động lại, hệ thống tự động nạp lại toàn bộ dữ liệu.
