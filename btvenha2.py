import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def display_product_labels():
    """
    Hiển thị tem nhãn sản phẩm.
    """
    print("\n--- DANH SÁCH TEM NHÃN ---")

    template = "Mã: {id} | Tên: {name:<20} | Giá: {price} VND | Rating: {rating}*"

    for item in product_list:
        try:
            data = item.split("-")

            product_id = data[0]
            product_name = data[1]
            product_price = int(data[2])
            product_rating = data[3]

            product_info = {
                "id": f"{product_id:<10}",
                "name": product_name,
                "price": f"{product_price:,}",
                "rating": product_rating
            }

            print(template.format_map(product_info))

        except IndexError:
            print(f"Bỏ qua sản phẩm {data[0]} do sai cấu trúc dữ liệu")

        except ValueError:
            print(f"Bỏ qua sản phẩm {data[0]} do dữ liệu không hợp lệ")


def sort_products():
    """
    Sắp xếp sản phẩm theo rating giảm dần,
    nếu bằng nhau thì giá tăng dần.
    """

    def sort_key(item):
        data = item.split("-")

        if len(data) < 4:
            return (999999, 999999)

        if not data[2].isdigit():
            return (999999, 999999)

        return (-float(data[3]), int(data[2]))

    product_list.sort(key=sort_key)

    print("\n--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    for index, item in enumerate(product_list, start=1):
        print(f"{index}. {item}")


def calculate_total_inventory():
    """
    Tính tổng giá trị kho hàng bằng reduce.
    """
    valid_prices = []

    for item in product_list:
        try:
            data = item.split("-")

            if len(data) < 4:
                print(f"Bỏ qua sản phẩm {data[0]} do sai cấu trúc dữ liệu")
                continue

            if not data[2].isdigit():
                print(f"Bỏ qua sản phẩm {data[0]} do dữ liệu không hợp lệ")
                continue

            valid_prices.append(int(data[2]))

        except IndexError:
            continue

    total_value = functools.reduce(
        lambda acc, item: acc + item,
        valid_prices,
        0
    )

    print("\n--- TỔNG GIÁ TRỊ KHO ---")
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total_value:,} VND")


while True:
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
    print("2. Sắp xếp sản phẩm thông minh (sort key)")
    print("3. Tính tổng giá trị kho hàng (reduce)")
    print("4. Đóng hệ thống")
    print("================================================")

    choice = input("Chọn chức năng (1-4): ")

    if choice not in ["1", "2", "3", "4"]:
        print("Vui lòng nhập lại!")
        continue

    match choice:
        case "1":
            display_product_labels()

        case "2":
            sort_products()

        case "3":
            calculate_total_inventory()

        case "4":
            print("Đóng hệ thống thành công.")
            break