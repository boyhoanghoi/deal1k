from django.contrib import admin
from django.utils.html import format_html
from .models import Product


admin.site.site_header = 'Deal 1K Admin'
admin.site.site_title = 'Deal 1K Admin'
admin.site.index_title = 'Quản lý sản phẩm Deal 1K'


@admin.action(description='Bật hiển thị các sản phẩm đã chọn')
def make_active(modeladmin, request, queryset):
    queryset.update(is_active=True)


@admin.action(description='Ẩn các sản phẩm đã chọn')
def make_inactive(modeladmin, request, queryset):
    queryset.update(is_active=False)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'thumbnail_preview',
        'name',
        'price_note',
        'order',
        'is_active',
        'open_shopee',
        'updated_at',
    )
    list_display_links = ('thumbnail_preview', 'name')
    list_editable = ('price_note', 'order', 'is_active')
    search_fields = ('name', 'shopee_link', 'price_note')
    list_filter = ('is_active', 'price_note')
    ordering = ('order', 'id')
    list_per_page = 30
    save_on_top = True
    actions = (make_active, make_inactive)

    fieldsets = (
        ('Thông tin sản phẩm', {
            'fields': ('name', 'price_note', 'shopee_link', 'image_url')
        }),
        ('Cài đặt hiển thị', {
            'fields': ('order', 'is_active'),
            'description': 'Số thứ tự càng nhỏ thì sản phẩm càng nằm trên đầu trang.'
        }),
    )

    @admin.display(description='Ảnh')
    def thumbnail_preview(self, obj):
        if obj.image_url:
            return format_html(
                '<img class="deal-admin-thumb" src="{}" alt="{}">',
                obj.image_url,
                obj.name,
            )
        return format_html('<div class="deal-admin-thumb deal-admin-thumb--empty">1K</div>')

    @admin.display(description='Shopee')
    def open_shopee(self, obj):
        return format_html(
            '<a class="deal-admin-open" href="{}" target="_blank" rel="noopener">Mở link</a>',
            obj.shopee_link,
        )
