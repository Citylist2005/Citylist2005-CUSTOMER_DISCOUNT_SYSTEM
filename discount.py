def calculate_discount(total_spent_before, current_order_amount):
    """
    Hàm tính toán số tiền giảm giá dựa trên tổng chi tiêu trước đó.
    Gây ra lỗi khi đơn hàng hiện tại giúp khách hàng cán mốc 50 triệu.
    """
    # BUG: Lập trình viên chỉ check tổng cũ
    if total_spent_before >= 50000000:
        discount_rate = 0.10
    else:
        discount_rate = 0.0

    discount_amount = current_order_amount * discount_rate
    final_amount = current_order_amount - discount_amount
    
    return discount_amount, final_amount