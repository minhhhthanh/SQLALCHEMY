

from sqlalchemy import create_engine,Column,Integer,Float,String
#declarative_base: để tạo bảng
from sqlalchemy.orm import declarative_base

# <dialect>+<driver>://<username>:<password>@<host>:<port>/<database_name>
url = "sqlite:///sqlite.db" # .db .sqlite .sqlite3
engine = create_engine(url,echo=True)
Base = declarative_base() #class


class Product(Base):
    __tablename__ ="products"
    id = Column(name="id",type_=Integer,primary_key=True)
    name = Column(name="product_name",type_=String(30))
    price = Column(name="product_price",type_=Float)

# thay vì in ra địa chỉ bộ nhớ, thì nó sẽ hiển thị rõ ra cho mình
    def __repr__(self):
        return f"Product({self.id},{self.name},{self.price})"

# metadata(các cột bên)
Base.metadata.create_all(engine)