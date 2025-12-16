#ORM(Oject-Relational Mapping) là một kỹ thuật giúp thao tác với CSDL dễ dàng hơn bằng cách ánh xạ các bản trong database thành các đối tượng trong code. Thay vì viết SQL thủ công, ta dùng các phương thức của ORM để truy vấn thêm, sửa, xóa
# Tên SQLAlchemy là sự kết hợp giữa SQL(Structured Query Language) và Alchemy(thuật giả kim, một nghành học cổ điển liên quan đến việc chuyển đổi kim loại bình thường thành vàng và tìm kiếm" chìa khóa" của sự sống bất tử)
# trong bối cảnh của thư viện, tên SQLAlchemy mang ý nghĩa công cụ mạnh mẽ để" chuyển đổi" và làm việc với cơ sở dữ liệu(giống như cách thuật giả kim tìm cách chuyển hóa vật chất). Thư viện này giúp lập trình viên" chuyển đổi " các đối tượng trong mã nguồn thành các câu lệnh SQL, đồng thời tối giản và tối ưu hóa quá trình tương tác với cơ sở dữ liệu
# với SQLAlchemy, bạn có thể dễ dàng biến đối trong python thành các bảng cơ sở dữ liệu và thực hiện các thao tác CRUD(create, read, update, delete) mà k cần phải viết SQL thủ công. tóm lại, SQLAlchemy giúp bạn"hóa vàng" công việc tương tác với cơ sở dữ liệu, làm cho nó dễ dàng và hiệu quả hơn

# SQLAlchemy là một thư viện mạnh mẽ của python giúp bạn tương tác với " cơ sở dữ liệu quan hệ" bằng cách sử dụng mô hình lập trình hướng đối tượng(oop). nó cung cấp hai cách để làm việc với cơ sở dữ liệu: SQLAlchemy ORM và SQLAlchemy Co

# cài đặt thư viện "sqlalchemy"
# from sqlalchemy import create_engine

# engine = create_engine()
# <dialect>+<driver>://<username>:<password>@<host>:<port>/<database_name>

#dialect: loại cơ sở dữ liệu( ví dụ: sqlite, mysql,postgresql,mssql)
# driver: để kết nối(ví dụ: pymysql,psycopg2,pyodbc)
# username,password,host,port,database_name:  thông tin kết nối thực tế của sơ sở dữ liệu của bạn

# các chuỗi kết nối phổ biến
# SQLite
# MySQL
# PostgreSQL
# SQL Server
# Oracle

# số lượng dấu / quyết định kiểu kết nối:
# sqlite://: kết nối đến csdl trong bọ nhớ(in-memory)
# sqlite:///: kết nối đến csdl lưu trong tệp với đường dẫn tương đối
# sqlite:////: kết nối tới csdl lưu trong tệp với đường dẫn tuyệt đối

from sqlalchemy import create_engine,Column,Integer,Float,String
#declarative_base: để tạo bảng
from sqlalchemy.orm import declarative_base

# <dialect>+<driver>://<username>:<password>@<host>:<port>/<database_name>
url = "sqlite:///sqlite.db" # .db .sqlite .sqlite3
engine = create_engine(url)
Base = declarative_base() #class
# hàm declarative_base() trả về một class cơ sở(base class). các lớp (model) của bạn  sẽ kế thừa class này
# class cơ bản giúp SQLAlchemy hiểu rằng các lớp con của nó là những mô hình cần ánh xạ với cùng bảng trong csdl
# các lớp (models) bạn định nghĩa sẽ là cá bảng trong csdl
# mỗi lớp con của Base sẽ được SQLAlchemy coi là một bảng csdl
# các thuộc tính (attributes) của lớp(class) sẽ trở thành các cột trong bảng.
#Quản lí metadata:

#Base: cũng quản lý thông tin về cơ sở dữ liệu như metadata, tức là thông tin mô tả về các bảng, các cột và kiểu dữ liệu
# tạo bảng products
"""
- product
+ id =>  int primary key(k trùng lặp)
+ name => str
+ price => float

"""
class Product(Base):
    __tablename__ ="products"
    id = Column(name="id",type_=Integer,primary_key=True)
    name = Column(name="product_name",type_=String(30))
    price = Column(name="product_price",type_=Float)

# metadata(các cột bên)
Base.metadata.create_all(engine)