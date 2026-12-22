# BÀI TẬP
1. Vẽ phương trình y = ax + b (cho phép gán giá trị khác nhau của a, b).
2. Đọc và vẽ biểu đồ dữ liệu chứng khoán.
3. Hãy:
    1. Vẽ biểu đồ dữ liệu chứng khoán với nhiều mã khác nhau.
    2. Tương tự bài 1, nhưng cho phương trình y = ax² + bx + c (-5 <= x <= 5).

# CÁCH CHẠY
Cần Python 3.9 trở lên.

```bash
pip install -r requirements.txt
jupyter notebook
```

Mở từng file `DA08_BaiTap*_An.ipynb` rồi chọn **Restart & Run All**. Bài 1 sẽ hỏi giá trị của a và b.

# DỮ LIỆU
Thư mục `data-stock` chứa giá theo ngày của ACB, DXG, FLC, FPT, VJC và VNM, đến ngày 06/08/2021.

- `<Close>`: giá đóng cửa gốc, rơi mạnh vào ngày chia tách, thưởng cổ phiếu hoặc trả cổ tức.
- `<CloseFixed>`: giá đóng cửa đã điều chỉnh. Các biểu đồ dùng cột này.
