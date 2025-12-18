from flask import Flask
from models import db
 
# create the app
app = Flask(__name__)
# configure the SQLite database, relative to the app instance folder
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///quanlydaotao.db"
# initialize the app with the extension
db.init_app(app)
 
# tạo bảng trong csdl
with app.app_context():
  db.create_all()
 
# tạo view home
@app.route('/')
def home():
  return "Hello, World!"
 
#-- main --
if __name__ == '__main__':
  app.run(debug=True)
 