from fastapi import FastAPI

app = FastAPI()

# Mảng dữ liệu gốc
students = ["An", "Binh", "Cuong"]

# SỬA LỖI: Đổi tên endpoint thành danh từ số nhiều theo chuẩn RESTful
@app.get("/students")
def get_students():
    # SỬA LỖI: Trả về trực tiếp biến students (List). 
    # FastAPI sẽ tự động biến nó thành JSON Array chuẩn cho Frontend.
    return students