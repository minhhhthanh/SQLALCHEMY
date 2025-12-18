from module import engine,Product
from sqlalchemy.orm import Session
from sqlalchemy import func
import random
# trong SQLALCHEMY, các câu lệnh truy vấn( như session.query(...).filter(...)) không thực sự thực thi cho đến khi bạn gọi  phương thức như .all(), .first(), .one(), hoặc bất kỳ phương thức nào cần kết quả. điều này được gọi là lazy loading(tải lười)

# group by: được sử dụng để nhóm kết quả truy vấn theo một hoặc nhiều trường, tương tự như cú pháp group by trong sql

# Chaining: trong SQLalchemy đơn giản là kết nối các phương thức với nhau để xây dựng truy vấn SQL một cách linh hoạt và dễ dàng
session = Session(bind=engine)

product_list = ["quần đùi","áo khoác da","giày thể thao","áo choàng","áo len"]
price_list = [132,245,12,453,333,111.5,435332]

for _ in range(50):
    product = Product(name= random.choice(product_list),price=random.choice(price_list))
    session.add(product)


session.commit()
#  count: đếm xem có bao nhiêu
# hiểu sql cơ bản( bắt buộc)
'''
products = session.query(Product.price, func.count(Product.id)).group_by(Product.price)
print(products.all())
'''
query = session.query(Product).filter(Product.price > 500).order_by(Product.name.desc()).filter(Product.price<1500)

print(query.all())

'''
FROM products
WHERE products.product_price > ? AND products.product_price < ? ORDER BY products.product_name DESC       '''
#  ta có thể kết hợp nhiều loại toán tử kết hợp, những dấu ? ở đây la để tránh sql injection, sau đó những dấu hỏi chấm sẽ được thay vào bằng tương ứng mình đã chi định bên trênn
# đang chuẩn bị lệnh sql chứ chưa thực thi
'''
query = session.query(Product)
print(query.all())
'''


session.close()


