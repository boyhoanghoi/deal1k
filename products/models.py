from django.db import models


class Product(models.Model):
    name = models.CharField('Tên sản phẩm', max_length=255)
    shopee_link = models.URLField('Link Shopee', max_length=600)
    image_url = models.URLField('Link ảnh sản phẩm', max_length=600, blank=True)
    price_note = models.CharField('Ghi chú giá', max_length=80, default='Deal 1K')
    order = models.PositiveIntegerField('Thứ tự hiển thị', default=0)
    is_active = models.BooleanField('Đang hiển thị', default=True)
    created_at = models.DateTimeField('Ngày tạo', auto_now_add=True)
    updated_at = models.DateTimeField('Ngày cập nhật', auto_now=True)

    class Meta:
        verbose_name = 'Sản phẩm'
        verbose_name_plural = 'Sản phẩm'
        ordering = ['order', 'id']

    def __str__(self):
        return self.name
