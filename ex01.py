""" 
Phân tích lỗi:
    1. Trace luồng xử lý
        - client gửi yêu cầu GET đến endpoint /getStudents
        - FastAPI nhận request và khớp với hàm get_students() 
        thông qua decorator @app.get("/getStudents")
        - Bên trong hàm, biểu thức "Danh sách sinh viên: " + str(students) 
        được thực hiện, tạo ra một chuỗi ký tự (string)
        - FastAPI trả về chuỗi này cho Client.

    2. Lý do không nên trả về String:
        - Mất khả năng tương tác: REST API tiêu chuẩn yêu cầu định dạng dữ liệu là JSON. 
        String không thể chứa cấu trúc (key-value hoặc array) để Frontend xử lý.
        - Khó mở rộng: Nếu cần trả thêm thông tin (ví dụ: tổng số sinh viên, status code, 
        thông báo lỗi), việc nối chuỗi sẽ cực kỳ phức tạp và dễ lỗi.
        - Thiếu tính nhất quán: Các công cụ tự động tạo tài liệu API (như Swagger/OpenAPI) 
        sẽ không thể hiểu được cấu trúc dữ liệu nếu chỉ nhận về một chuỗi ký tự.

    3. Lỗi trong thiết kế REST endpoint
        - RESTful API quy định endpoint nên là danh từ, không phải là hành động. 
        Việc đặt tên /getStudents là không đúng chuẩn vì GET là một HTTP Method mô tả lấy dữ liệu.
        -> endpoint đúng chuẩn RESTful API: /students
"""

from fastapi import FastAPI
app = FastAPI()
students = ["An", "Bình", "Cường"]
@app.get("/students")
def get_students():
    return students