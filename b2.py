# (1) Phân tích và thiết kế giải pháp
# 1. Phân tích Input / Output
# Input (Dữ liệu đầu vào)
# Dữ liệu	Kiểu dữ liệu	Ý nghĩa
# choice	string	Lựa chọn menu
# shop_name	string	Tên shop
# product_name	string	Tên sản phẩm
# description	string	Mô tả sản phẩm
# category	string	Danh mục sản phẩm
# keywords	string	Danh sách từ khóa
# discount_code	string	Mã giảm giá
# find_keyword	string	Từ khóa cần tìm
# replace_keyword	string	Từ khóa thay thế
# Output (Dữ liệu đầu ra)
# Chức năng	Kết quả
# Thống kê sản phẩm	Thông tin sản phẩm đã chuẩn hóa
# Chuẩn hóa tên shop	Tên shop đúng định dạng
# Kiểm tra mã giảm giá	Hợp lệ / không hợp lệ
# Thay thế từ khóa	Mô tả mới + số lần xuất hiện
# Thoát	Dừng chương trình
# 2. Đề xuất giải pháp
# Chức năng 1 — Phân tích dữ liệu sản phẩm
# Sử dụng:
# strip() → xóa khoảng trắng
# title() → viết hoa chữ cái đầu
# lower() → chuyển chữ thường
# upper() → chuyển chữ hoa
# split(",") → tách từ khóa
# len() → đếm ký tự / số lượng
# Các bước:
# Nhập dữ liệu
# Kiểm tra dữ liệu rỗng
# Chuẩn hóa dữ liệu
# Đếm số từ khóa
# Hiển thị báo cáo
# Chức năng 2 — Chuẩn hóa tên shop
# Sử dụng:
# strip()
# lower()
# replace(" ", "-")
# startswith()
# Ví dụ:
# Rikkei Education Mall
# → shop-rikkei-education-mall
# Chức năng 3 — Kiểm tra mã giảm giá
# Điều kiện hợp lệ:
# Không rỗng
# Không chứa khoảng trắng
# Độ dài từ 6–12 ký tự
# Viết hoa toàn bộ
# Chỉ chứa chữ và số
# Bắt đầu bằng SALE
# Sử dụng:
# isalnum()
# isupper()
# startswith()
# len()
# Chức năng 4 — Tìm kiếm và thay thế từ khóa
# Sử dụng:
# in
# count()
# replace()
# Các bước:
# Nhập từ khóa cần tìm
# Kiểm tra tồn tại trong mô tả
# Nếu có:
# thay thế
# đếm số lần xuất hiện
# Nếu không:
# thông báo không tìm thấy
# 3. Thiết kế thuật toán (Pseudocode)
# Bắt đầu chương trình

# Khai báo:
#     choice = rỗng
#     discount_code_list = []

# Lặp khi choice khác "5"

#     Hiển thị menu

#     Nhập choice

#     Nếu choice không thuộc 1-5
#         Thông báo lỗi
#         Tiếp tục vòng lặp

#     Nếu choice = "1"

#         Nhập:
#             shop_name
#             product_name
#             description
#             category
#             keywords

#         Nếu shop_name rỗng
#             Thông báo lỗi

#         Nếu description rỗng
#             Thông báo lỗi

#         Chuẩn hóa dữ liệu:
#             shop_name
#             product_name
#             description
#             category
#             keywords

#         Đếm:
#             độ dài mô tả
#             số lượng từ khóa

#         Hiển thị báo cáo

#     Nếu choice = "2"

#         Chuẩn hóa tên shop:
#             xóa khoảng trắng
#             chuyển chữ thường
#             thay khoảng trắng bằng "-"
#             thêm "shop-" nếu chưa có

#         Hiển thị kết quả

#     Nếu choice = "3"

#         Nhập discount_code

#         Kiểm tra:
#             không rỗng
#             không chứa khoảng trắng
#             độ dài hợp lệ
#             viết hoa
#             chỉ chứa chữ và số
#             bắt đầu bằng SALE

#         Nếu hợp lệ
#             thêm vào danh sách
#             hiển thị danh sách

#         Ngược lại
#             hiển thị lý do lỗi

#     Nếu choice = "4"

#         Nhập:
#             find_keyword
#             replace_keyword

#         Nếu từ khóa tồn tại trong mô tả

#             Đếm số lần xuất hiện

#             Thay thế từ khóa

#             Hiển thị mô tả mới

#         Ngược lại

#             Thông báo không tìm thấy

#     Nếu choice = "5"

#         Hiển thị:
#             "Thoát chương trình"

# Kết thúc chương trình

# code 
# ==============================
# HỆ THỐNG QUẢN LÝ SẢN PHẨM
# ==============================

discount_code_list = []

shop_name = ""
product_name = ""
description = ""
category = ""
keywords = ""

choice = ""

while choice != "5":

    print("""
========= HỆ THỐNG QUẢN LÝ SẢN PHẨM =========

1. Nhập dữ liệu sản phẩm và xem báo cáo
2. Chuẩn hóa tên shop
3. Kiểm tra mã giảm giá hợp lệ
4. Tìm kiếm và thay thế từ khóa
5. Thoát chương trình
""")

    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()

    match choice:
        case "1":

            shop_name = input("Nhập tên shop: ")
            product_name = input("Nhập tên sản phẩm: ")
            description = input("Nhập mô tả sản phẩm: ")
            category = input("Nhập danh mục sản phẩm: ")
            keywords = input("Nhập từ khóa (cách nhau bằng dấu phẩy): ")


            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
                continue

            if description.strip() == "":
                print("Mô tả sản phẩm không được rỗng")
                continue

            shop_name_clean = shop_name.strip()

            product_name_clean = product_name.strip().title()

            description_clean = description.strip()

            category_clean = category.strip().lower()

            keyword_list = [kw.strip() for kw in keywords.split(",")]

            description_length = len(description_clean)

            keyword_count = len(keyword_list)

            print("\n===== BÁO CÁO SẢN PHẨM =====")

            print("Tên shop:", shop_name_clean)

            print("Tên sản phẩm:", product_name_clean)

            print("Mô tả:", description_clean)

            print("Độ dài mô tả:", description_length)

            print("Danh mục:", category_clean)

            print("Danh sách từ khóa:", keyword_list)

            print("Số lượng từ khóa:", keyword_count)

            print("Mô tả chữ thường:", description_clean.lower())

            print("Mô tả chữ hoa:", description_clean.upper())
        case "2":

            if shop_name.strip() == "":

                print("Vui lòng nhập dữ liệu sản phẩm trước")
                continue

            normalized_shop = shop_name.strip().lower()

            normalized_shop = normalized_shop.replace(" ", "-")

            if not normalized_shop.startswith("shop-"):

                normalized_shop = "shop-" + normalized_shop

            print("Tên shop ban đầu:", shop_name)

            print("Tên shop chuẩn hóa:", normalized_shop)

        case "3":

            discount_code = input("Nhập mã giảm giá: ").strip()

            if discount_code == "":

                print("Mã giảm giá không được rỗng")

            elif " " in discount_code:

                print("Mã giảm giá không được chứa khoảng trắng")

            elif len(discount_code) < 6 or len(discount_code) > 12:

                print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")

            elif not discount_code.isupper():

                print("Mã giảm giá phải viết hoa toàn bộ")

            elif not discount_code.isalnum():

                print("Mã giảm giá chỉ được chứa chữ và số")

            elif not discount_code.startswith("SALE"):

                print("Mã giảm giá phải bắt đầu bằng SALE")

            else:

                print("Mã giảm giá hợp lệ")

                discount_code_list.append(discount_code)

                print("Danh sách mã giảm giá:", discount_code_list)
        case "4":

            if description.strip() == "":

                print("Vui lòng nhập dữ liệu sản phẩm trước")
                continue

            find_keyword = input("Nhập từ khóa cần tìm: ").strip()

            replace_keyword = input("Nhập từ khóa thay thế: ").strip()

            if find_keyword in description:

                count_keyword = description.count(find_keyword)

                new_description = description.replace(
                    find_keyword,
                    replace_keyword
                )

                print("Số lần xuất hiện:", count_keyword)

                print("Mô tả sau khi thay thế:")

                print(new_description)

            else:

                print("Không tìm thấy từ khóa trong mô tả")
        case "5":

            print("Thoát chương trình")
            break
        case _:
            print('lỗi hãy nhập lại')