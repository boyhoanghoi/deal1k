# Deal 1K - Django + Render + Neon

Web Django hiển thị danh sách sản phẩm Deal 1K. Khách bấm vào sản phẩm sẽ mở link Shopee. Admin có thể thêm, sửa, xóa, ẩn/hiện, đổi tên, đổi link, ghi chú giá và thứ tự hiển thị.

## Công nghệ

- Python Django
- HTML/CSS thuần
- Render để deploy web
- Neon PostgreSQL để lưu database online
- WhiteNoise để phục vụ static files
- Gunicorn để chạy production

## Chạy local

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_products
python manage.py ensure_default_admin
python manage.py runserver
```

Trang khách:

```text
http://127.0.0.1:8000/
```

Trang admin:

```text
http://127.0.0.1:8000/admin/
```

## Deploy Render + Neon

Xem file:

```text
DEPLOY_RENDER_NEON.md
```

## Ghi chú

- Database online nằm trên Neon nên sản phẩm thêm/sửa/xóa trong admin sẽ được lưu online.
- Giao diện admin đã được custom tông xanh giống trang khách.
- Thông tin đăng nhập admin không hiển thị trên giao diện trang khách.
