"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Sửa: chuẩn hóa trước để các cách viết khác nhau được tính là cùng khách.
    normalized = [buyer.strip().upper() for buyer in buyers]
    result = []
    for buyer in normalized:
        # Mã cũ sai: buyers.count(buyer) > min_orders
        if normalized.count(buyer) >= min_orders and buyer not in result:
            result.append(buyer)
    return sorted(result)


def loyal_customers_fast(buyers, min_orders):
    """Đếm các nhóm sau khi sắp xếp; nhanh hơn khi danh sách dài."""
    normalized = sorted(buyer.strip().upper() for buyer in buyers)
    result = []
    start = 0

    while start < len(normalized):
        end = start + 1
        while end < len(normalized) and normalized[end] == normalized[start]:
            end += 1
        if end - start >= min_orders:
            result.append(normalized[start])
        start = end

    return result


if __name__ == "__main__":
    # Sáu bộ dữ liệu dùng để tìm lỗi và kiểm chứng hai hàm sau khi sửa.
    test_cases = [
        ("Ngưỡng đúng", ["A", "A"], 2),
        ("Khác chữ hoa/thường", ["a", "A", "a"], 1),
        ("Thứ tự kết quả", ["KH09", "KH02", "KH09", "KH02"], 1),
        ("Không ai đủ ngưỡng", ["A", "B"], 2),
        ("Thừa khoảng trắng", ["KH03 ", "KH03", "KH03 "], 1),
        ("Chữ thường và khoảng trắng", [" kh01", "KH01", "KH01"], 2),
    ]

    for name, buyers, min_orders in test_cases:
        print(f"{name}: {buyers}, ngưỡng {min_orders}")
        print("  loyal_customers     :", loyal_customers(buyers, min_orders))
        print("  loyal_customers_fast:", loyal_customers_fast(buyers, min_orders))
