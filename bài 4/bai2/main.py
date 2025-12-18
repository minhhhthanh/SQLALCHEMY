from module import engine,Product
from sqlalchemy.orm import Session
import random
# engine: dùng để kết nối cơ sở dữ liệu
# base: dùng để tạo cơ sở dữ liệu và bảng( thưởng để tạo bảng, nhưng với sql nó sẽ tạo csdl)
# session: dùng để quản lí và thao tác dữ liệu trong các bảng đó
# cái thằng session này là giúp mình thao tác với dữ liệu, giúp mình tạo ra các câu lệnh sql thay vì phải ghi các câu lệnh sql trực tiếp ra, thì mk sẽ làm việc với các đối tượng, các method thì sẽ dễ dàng hơn nhiều. Sử dụng như thế sẽ chuyên nghiệp hơn, dễ dàng hơn

# bind: là để kết nối đến csdl

session = Session(bind=engine)

# thêm dữ liệu - CREATE

product = Product(name="Quần jean",price=500)
product1 = Product(name="áo ba lỗ",price=789)
product2 = Product(name="giày jotdan",price=2000)
product3 = Product(name="khăn quàng cổ",price=12345)


# các thằng này đều được tạo từ class Product nên nó sẽ biết vào bảng nào để nhập dữ liệu này cho nó chuẩn
#  thêm dữ liệu sử dụng add

# session.add_all([product,product1,product2,product3])


# xác nhận csdl, thực sự muốn thay đổi( ngoại trừ đọc thì k cần commit)

# session.commit()


# cách để lọc
'''
products = session.query(Product).filter_by(name="Quần jean").all()
print(products)
'''
# lấy dữ liệu ra - READ
# dùng query: lấy dữ liệu
# lấy ra tất cả
'''
products = session.query(Product).all()
'''
#chỉ lấy một dữ liệu duy nhất, nh dữ liệu báo lỗi
'''
 products = session.query(Product).one_or_none()
'''
# print(products)

# bởi vì là list nên mk có thê truy cập từng phần tử: products[0]
#  muốn lấy ra 1 tên cụ thể: products[0].name
'''
for product in products:
    print(product.name)
    print(product.price)
    print()
'''

# láy ra hàng đầu tiên
'''
products = session.query(Product).first()
'''

# print(products)


# cập nhật dữ liệu - UPDATE
# products.name = "quần bò"
# session.commit()

# xóa dữ liệu
'''
session.delete(products)
session.commit()
'''

# order by là một phương thức được sử dụng để sắp xếp kết quả truy vấn theo một  hoặc nhiều cột. mặc định asc(tăng dần: từ giá trị nhỏ nhất đến lớn nhất) và desc giảm dần

product_list = ["quần đùi","áo khoác da","giày thể thao","áo choàng","áo len"]
price_list = [132,245,12,453,333,111.5,435332]

for _ in range(50):
    product = Product(name= random.choice(product_list),price=random.choice(price_list))
    session.add(product)

session.commit()

# đóng kết nối: để đảm bảo tài nguyên trên mt của bạn
session.close()

# order-by
# .all() lấy tất cả hàng đây về vào trong ctrinh của mình, cụ thể vào trong products
products= session.query(Product).order_by(Product.price.asc(),Product.name.desc()).all()

for pro in products:
    print(pro)
session.commit()