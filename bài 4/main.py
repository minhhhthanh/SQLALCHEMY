from module import engine,Product
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_, not_
#  có các dấu or_,... để phân biệt với or trong python, còn or_ là function
import random


session = Session(bind=engine)


product_list = ["quần đùi","áo khoác da","giày thể thao","áo choàng","áo len"]
price_list = [132,245,12,453,333,111.5,435332]

for _ in range(50):
    product = Product(name= random.choice(product_list),price=random.choice(price_list))
    session.add(product)

# giống where trong sql
#  .all(): lấy về chương trình của mình
# dùng filter-by: bị hạn chế
'''
products = session.query(Product).filter_by(price = 453).all()

print(products)
session.close()
'''

# filter: có thể sư dụng toán tử điều kiện ==, > 
'''
products = session.query(Product).filter(Product.id >= 10, Product.price > 1234).all()
print(f"Product: {len(products)}")
'''

# Where: giống filter
# mặc định dùng and để kết hợp, nếu muốn dùng or ta phải import vào

# products = session.query(Product).where(or_(Product.name =='quần đùi',Product.id <=20)).all()
# products = session.query(Product).where(and_(Product.name =='quần đùi',Product.id <=20)).all()
# products = session.query(Product).where((Product.name =='quần đùi')&(Product.id <=20)).all()
products = session.query(Product).where(not_(Product.name =='quần đùi')).all()
print(f"Product: {len(products)}")


# kết hợp nhiều biến and_, or_, not_
for product in products:
    print(product)