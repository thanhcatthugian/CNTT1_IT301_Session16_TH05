"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    code = code.strip().upper()
    name= name.strip()
    if name == "":
        raise ValueError("Tên sản phẩm không được để trống")
    if not(code.startswith("DMX")) or len(code)!=6:
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")
    lst = code[3:]
    if not(lst.isdigit()):
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")
    for i in products:
        if i[0]==code:
            raise ValueError(f"Mã đã có: {code}")
    try:
        price_text= int(price_text)
        if not(10<=price_text<=100000):
            raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    products.append([code,name,price_text])
    return code
    

def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")
    elif algorithm == "selection":
        prod = products.copy()
        compares = 0
        for i in range(len(prod)-1):
            idx = i
            for j in range(i+1,len(prod)):
                compares +=1
                if prod[idx][2]>prod[j][2]:
                    idx = j
            prod[i],prod[idx] = prod[idx],prod[i]
                    
        return prod,compares
    elif algorithm == "bubble":
        prod = products.copy()
        compares = 0
        for i in range(len(prod)-1):
            swapped = False
            for j in range(len(prod)-1-i):
                compares+=1
                if prod[j][2]>prod[j+1][2]:
                    swapped = True  
                    tmp=prod[j]
                    prod[j] = prod[j+1]
                    prod[j+1] = tmp
            if not swapped:
                break
        return prod,compares
    elif algorithm == "insertion":
        prod = products.copy()
        compares = 0
        for i in range(1,len(prod)):
            key = prod[i]
            j = i-1
            while j>=0:
                compares +=1
                if prod[j][2]>key[2]:
                    prod[j+1] = prod[j]
                    j-=1
                else:
                    break
            prod[j+1] = key
        return prod,compares



def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    rows = []
    for i in sizes:
        rng = random.Random(5)
        data = [["DMX"+f"{j:03d}","SP",rng.randint(10,100000)] for j in range(i)]
        secs_slc = timeit.timeit(
            lambda: sort_products(data,"selection"),
            number= 1
        )
        secs_bb = timeit.timeit(
            lambda: sort_products(data,"bubble"),
            number= 1
        )
        secs_ins = timeit.timeit(
            lambda: sort_products(data,"insertion"),
            number=1
        )
        ms_slc = round(secs_slc*1000,1)
        ms_bb = round(secs_bb*1000,1)
        ms_ins = round(secs_ins*1000,1)
        rows.append((i,ms_slc,ms_bb,ms_ins))
    return rows


