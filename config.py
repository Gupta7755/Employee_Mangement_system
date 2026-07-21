#It contains 
# configuration things like : URL, API, secrectKey, database url

class Config:

    SECRET_KEY = "12341asdasd"

    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:Your123@localhost:3306/ems_db"
    SQLALCHEMY_TRACK_MODIFICATION = False

    APP_NAME = "Employee Management System"
    UPLOAD_FOLDER = "uploads"
    DEBUG = True