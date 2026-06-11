from discount import calculate_discount 
def test_vip_customer():
# hàm này tương tự assertEqual trong JAVA là kỳ vọng hàm calculate_discount(60000000) phải trả về 0.1
    assert calculate_discount(60000000) == 0.1
# Kỳ vọng hàm calculate_discount(30000000) phải trả về 0 assert calculate_discount(30000000) == 0
def test_vip_customer():
    assert calculate_discount(30000000) == 0