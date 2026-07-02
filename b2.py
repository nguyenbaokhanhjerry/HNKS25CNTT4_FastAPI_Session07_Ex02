# test case
# Test case 1
# Dữ liệu gửi lên
# PUT /orders/999/status
# {
#     "status": "SHIPPING"
# }
# Kết quả hiện tại
# HTTP Status Code: 200 OK
# {
#     "statusCode": 200,
#     "message": "Cập nhật thành công",
#     "data": None
# }
# Kết quả đúng mong muốn
# HTTP Status Code: 404 Not Found
# {
#     "detail": "Order not found"
# }
# Lỗi phát hiện
# -> Khi không tìm thấy đơn hàng, chương trình chỉ dùng print() mà không dừng luồng xử lý bằng HTTPException
# Test case 2
# Dữ liệu gửi lên
# PUT /orders/1/status
# {
#     "status": "TRONG_SANG"
# }
# Kết quả hiện tại
# HTTP Status Code: 200 OK
# {
#     "error": "Trạng thái không hợp lệ"
# }
# Kết quả đúng mong muốn
# HTTP Status Code: 400 Bad Request
# {
#     "detail": "Invalid order status"
# }
# Lỗi phát hiện
# -> API dùng return để báo lỗi thay vì HTTPException
# -> Trạng thái hợp lệ đang được viết trực tiếp trong code (Magic Number/Magic String)

# code
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI()
orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]
VALID_STATUS = [
    "PENDING",
    "SHIPPING",
    "DELIVERED"
]
class StatusUpdate(BaseModel):
    status: str
@app.get("/orders/{order_id}")
def get_order(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return order
    raise HTTPException(
        status_code=404,
        detail="Order not found"
    )
@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = None
    for item in orders_db:
        if item["id"] == order_id:
            order = item
            break
    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )
    if data.status not in VALID_STATUS:
        raise HTTPException(
            status_code=400,
            detail="Invalid order status"
        )
    order["status"] = data.status
    return {
        "statusCode": 200,
        "message": "Cập nhật thành công",
        "data": order
    }