from django.core.management.base import BaseCommand
from products.models import Product


DEFAULT_LINKS = [
    'https://s.shopee.vn/8fPuLsDkUm',
    'https://s.shopee.vn/3LOO052iH2',
    'https://s.shopee.vn/4qDBmqlBeZ',
    'https://s.shopee.vn/qh31VuRU7',
    'https://s.shopee.vn/40e4nLj9TE',
    'https://s.shopee.vn/4VaLOHRmz4',
    'https://s.shopee.vn/8pjKYFtDkn',
    'https://s.shopee.vn/3LOO09y0ow',
    'https://s.shopee.vn/AUrYXL9E7s',
    'https://s.shopee.vn/2g8hCxMDIp',
    'https://s.shopee.vn/60P9B5zHzm',
    'https://s.shopee.vn/5Aq2BZjq9S',
    'https://s.shopee.vn/9Uz2hHJAFU',
    'https://s.shopee.vn/1LdKyIwFJL',
    'https://s.shopee.vn/9zvJIGQzK5',
    'https://s.shopee.vn/9AMCIkTcRn',
    'https://s.shopee.vn/6AiajGB0zy',
    'https://s.shopee.vn/110UZmbdUp',
    'https://s.shopee.vn/9pbt627w3j',
    'https://s.shopee.vn/9zvJIM6xvY',
    'https://s.shopee.vn/BRNaJUShn',
    'https://s.shopee.vn/6pyHWa9hH2',
    'https://s.shopee.vn/6L20vg2BtO',
    'https://s.shopee.vn/2g8iYxOGnr',
    'https://s.shopee.vn/4qDD8x2lKI',
    'https://s.shopee.vn/2g8iYzEWdW',
    'https://s.shopee.vn/7Ab7vGtD1j',
    'https://s.shopee.vn/2VpIMhy7zH',
    'https://s.shopee.vn/9fISttM3ns',
    'https://s.shopee.vn/AKY9h82LRl',
    'https://s.shopee.vn/9AMCIzshYy',
    'https://s.shopee.vn/30lYxjaYp7',
    'https://s.shopee.vn/LknmqbAIf',
    'https://s.shopee.vn/60PAXI7uUO',
    'https://s.shopee.vn/9KfcVOuJn2',
]


class Command(BaseCommand):
    help = 'Thêm sẵn danh sách link Shopee vào database nếu chưa tồn tại.'

    def handle(self, *args, **options):
        created_count = 0
        for index, link in enumerate(DEFAULT_LINKS, start=1):
            product, created = Product.objects.get_or_create(
                shopee_link=link,
                defaults={
                    'name': f'Sản phẩm deal 1K #{index}',
                    'price_note': 'Deal 1K',
                    'order': index,
                    'is_active': True,
                }
            )
            if created:
                created_count += 1

        self.stdout.write(self.style.SUCCESS(f'Đã thêm {created_count} sản phẩm mới.'))
        self.stdout.write('Bạn có thể vào /admin/ để đổi tên sản phẩm, link, ảnh và thứ tự hiển thị.')
