from module import engine,Product
from sqlalchemy.orm import Session

# in_: dùng để kiểm tra xem giá trị có thuộc một danh sách các giá tri k

# not_in: dùng lấy giá trị k có mặt trong danh sách

# is_: dùng để so sánh giá trị với null hoặc với các giá trị đặc biệt như: True, False, None

# like: So sánh chuỗi, phân biệt chữ hoa thường

# ilike: so sánh chuỗi k phân biệt chữ hoa chữ thường
# Pattern:
'''
# % : đại diện cho bất kì chuỗi nào, bao gồm chuỗi rỗng
ví dụ : %da% => kết quả là : áo khoác da
=> tức là đằng trước d có thể là k có kí tự nào cả( co thể kí tự khoảng trắng hoặc nhiều kí tự) đứng đằng tước chữ da, tương tự sau chữ a cũng vậy
# _ đại diện cho một ký tự bất kì
'''
session = Session(bind=engine)

# query = session.query(Product).filter(Product.price.not_in([1,123,789,245,1234]))

# query = session.query(Product).filter(Product.price.is_not(245))

# query = session.query(Product).filter(Product.name.like("áo%"))

# query = session.query(Product).filter(Product.name.like("%_a%"))

query = session.query(Product).filter(Product.name.not_ilike("áo khoác Da"))
# Product(232,áo khoác da,111.5),Product(237,giày thể thao,333.0)
print(query.all())



session.close()


