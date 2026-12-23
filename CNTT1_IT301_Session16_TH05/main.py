"""Chương trình menu dòng lệnh xếp sản phẩm Điện Máy Xanh. Chạy: python main.py"""
from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS

SIZE = (500,1000,2000)

def show_through_price(product):
    try:
        algorithm = int(input("""1. Selection
2.Bubble
3.Insertion
Lua chon thuat toan: """))
        match algorithm:
            case 1:
                try:
                    lst,times = sort_products(product,"selection")
                    for i in lst:
                        print(f"{i[0]} | {i[1]} | {i[2]} nghìn")
                    print(f"Số phép so sánh: {times}")
                except ValueError as a:
                    print(f"Lỗi: {a}")
            case 2:
                try:
                    lst,times = sort_products(product,"bubble")
                    for i in lst:
                        print(f"{i[0]} | {i[1]} | {i[2]} nghìn")
                    print(f"Số phép so sánh: {times}")
                except ValueError as a:
                    print(f"Lỗi: {a}")
            case 3:
                try:
                    lst,times = sort_products(product,"insertion")
                    for i in lst:
                        print(f"{i[0]} | {i[1]} | {i[2]} nghìn")
                    print(f"Số phép so sánh: {times}")
                except ValueError as a:
                    print(f"Lỗi: {a}")
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")

def add_prod(product):
    code = input("Nhap vao ma san pham").strip().upper()
    name = input("Nhap vao ten sanr pham").strip()
    price = input("Nhap vao gia tien: ").strip()
    try:
        data = add_product(product,code,name,price)
        print(f"Đã thêm {data}")
    except ValueError as a:
        print(f"Lỗi: {a}")
        
def show_benchmark():
    data = bench(SIZE)
    print("n | selection (ms) | bubble (ms) | insertion (ms)")
    for i in data:
        print(f"{i[0]} | {i[1]} | {i[2]} | {i[3]}")

def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ chọn thuật toán; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    product = make_products()
    while True:
        show_menu()
        try:
            choice = int(input("Choice: "))
            match choice:
                case 1:
                    show_through_price(product)
                case 2:
                    add_prod(product)
                case 3:
                    show_benchmark()
                case 4:
                    print("Tạm biệt!")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")

if __name__ == "__main__":
    main()
