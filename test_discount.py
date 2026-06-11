import pytest
from discount import calculate_discount

# TC01: Đã là KHTT từ trước (60M > 50M) -> Được giảm 10% -> CODE ĐÚNG -> PASS
def test_tc01():
    discount, final = calculate_discount(60000000, 2000000)
    assert discount == 200000      # Giảm 10% của 2 triệu
    assert final == 1800000

# TC02: Chưa đạt ngưỡng và đơn mới không đủ gánh (30M + 2M < 50M) -> Không giảm -> CODE ĐÚNG -> PASS
def test_tc02():
    discount, final = calculate_discount(30000000, 2000000)
    assert discount == 0           # Không giảm giá
    assert final == 2000000

# TC03: Biên tích lũy (49M + 2M = 51M >= 50M) -> Nghiệp vụ yêu cầu ĐƯỢC GIẢM nhưng code tính bằng 0 -> FAIL
def test_tc03():
    discount, final = calculate_discount(49000000, 2000000)
    # Mong đợi (Expected) theo nghiệp vụ: Đạt 51M nên phải được giảm 10%
    assert discount == 200000  
    assert final == 1800000

# TC04: Khách hàng mới tinh (0đ), đơn hàng 2M -> Không được giảm -> CODE ĐÚNG -> PASS
def test_tc04():
    discount, final = calculate_discount(0, 2000000)
    assert discount == 0
    assert final == 2000000

# TC05: Khách hàng vừa tròn chạm ngưỡng KHTT từ trước (50M) -> Được giảm 10% -> CODE ĐÚNG -> PASS
def test_tc05():
    discount, final = calculate_discount(50000000, 2000000)
    assert discount == 200000
    assert final == 1800000