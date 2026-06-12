# Deploy Deal 1K lên Render + Neon PostgreSQL

Bản này dùng Render để chạy web Django và Neon để lưu database online.

## 1. Tạo database Neon

1. Vào Neon và tạo project mới.
2. Copy connection string PostgreSQL.
3. Ưu tiên dùng connection string có `sslmode=require`.

Ví dụ dạng chuỗi:

```text
postgresql://USER:PASSWORD@HOST.neon.tech/DBNAME?sslmode=require
```

## 2. Đẩy project lên GitHub

Tại thư mục có file `manage.py`, chạy:

```bash
git init
git add .
git commit -m "Deploy Deal 1K Render Neon"
git branch -M main
git remote add origin LINK_REPO_GITHUB_CUA_BAN
git push -u origin main
```

## 3. Tạo Web Service trên Render

1. Render → New → Web Service.
2. Chọn repo GitHub vừa push.
3. Điền cấu hình:

```text
Runtime: Python
Build Command: ./build.sh
Start Command: gunicorn deal1k_project.wsgi:application
```

## 4. Thêm biến môi trường trên Render

Trong phần Environment, thêm:

```text
DATABASE_URL = connection string Neon của bạn
SECRET_KEY = bấm Generate hoặc nhập chuỗi bất kỳ thật dài
RESET_DEFAULT_ADMIN_PASSWORD = true
```

Ghi chú: tài khoản admin mặc định được tạo tự động khi deploy. Tài khoản này không hiển thị ở giao diện trang khách.

## 5. Deploy

Bấm Deploy. Build script sẽ tự chạy:

```bash
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
python manage.py ensure_default_admin
```

## 6. Nạp 35 sản phẩm Shopee lần đầu

Sau khi web chạy xong, vào Render → Service → Shell và chạy:

```bash
python manage.py seed_products
```

Chỉ nên chạy lệnh này lần đầu. Nếu sau này bạn xóa sản phẩm trong admin mà chạy lại lệnh này, các link mặc định có thể được thêm lại.

## 7. Truy cập web

Trang khách:

```text
https://ten-web-cua-ban.onrender.com/
```

Trang admin:

```text
https://ten-web-cua-ban.onrender.com/admin/
```

Vào admin để thêm, sửa, xóa, ẩn/hiện và đổi thứ tự sản phẩm.
