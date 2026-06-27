from fastapi import FastAPI

# Khởi tạo ứng dụng FastAPI
app = FastAPI(title="Quản lý Sinh viên - Rikkei Education")

# Danh sách dữ liệu sinh viên có sẵn (Mock data)
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_active_students():
    """
    API lấy danh sách các sinh viên hiện đang học (status == 'active')
    """
    # Lọc danh sách sinh viên có trạng thái "active"
    active_students = [student for student in students if student["status"] == "active"]
    
    # Xử lý trường hợp bẫy dữ liệu (Không có sinh viên nào đang học)
    if not active_students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
        
    # Trả về kết quả khi tìm thấy sinh viên đang học
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }