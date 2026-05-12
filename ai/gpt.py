import requests
from bs4 import BeautifulSoup
import json
import time
from typing import List, Dict
import re

class DidongVietCrawler:
    def __init__(self):
        self.base_url = "https://didongviet.vn"
        self.api_url = "https://ecomws.didongviet.vn/fe/v1/products"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7',
            'Referer': 'https://didongviet.vn/'
        }
        self.all_products = []

    def crawl_product_detail(self, product_slug: str) -> Dict:
        """Crawl chi tiết thông số kỹ thuật của một sản phẩm"""
        try:
            # Tạo URL từ slug
            product_url = f"{self.base_url}/dien-thoai/{product_slug}.html"
            
            print(f"  → Crawl: {product_url}")
            response = requests.get(product_url, headers=self.headers, timeout=15)
            
            if response.status_code != 200:
                print(f"  ✗ Không thể truy cập URL (Status: {response.status_code})")
                return {}
            
            soup = BeautifulSoup(response.text, 'html.parser')
            specs = {}
            
            # Tìm section "Thông số kỹ thuật" - phương pháp chính xác
            # Website sử dụng cấu trúc dt/dd (definition term/definition description)
            current_category = None
            
            # Tìm tất cả các cặp dt (tiêu đề) và dd (nội dung)
            dt_elements = soup.find_all('dt')
            
            for dt in dt_elements:
                dt_text = dt.get_text(strip=True)
                
                # Kiểm tra xem đây có phải là tiêu đề category không
                # Category thường ngắn và không chứa ký tự đặc biệt
                if dt_text and len(dt_text) < 50 and not any(char in dt_text for char in [':', 'MP', 'GB', 'mAh', 'Hz', 'mm', 'đ']):
                    # Đây là một category mới
                    if any(keyword in dt_text.lower() for keyword in ['màn hình', 'camera', 'cpu', 'bộ nhớ', 'kết nối', 'pin', 'thiết kế', 'tiện ích']):
                        current_category = dt_text
                        if current_category not in specs:
                            specs[current_category] = {}
                        continue
                
                # Nếu không phải category, đây là một thuộc tính
                # Tìm dd tương ứng
                dd = dt.find_next_sibling('dd')
                if dd and current_category:
                    label = dt_text
                    value = dd.get_text(strip=True)
                    
                    # Lọc các giá trị hợp lệ
                    if label and value and label != value and len(label) < 100:
                        specs[current_category][label] = value
            
            # Nếu không tìm thấy bằng phương pháp dt/dd, thử phương pháp khác
            if not specs:
                print(f"  ⚠ Không tìm thấy thông số bằng phương pháp dt/dd, thử phương pháp khác...")
                
                # Tìm tất cả table rows có chứa thông số
                tables = soup.find_all('table')
                for table in tables:
                    rows = table.find_all('tr')
                    current_category = "Thông tin chung"
                    
                    for row in rows:
                        cells = row.find_all(['th', 'td'])
                        if len(cells) >= 2:
                            label = cells[0].get_text(strip=True)
                            value = cells[1].get_text(strip=True)
                            
                            # Check nếu là category header
                            if len(cells) == 1 or (label and not value):
                                if len(label) < 50:
                                    current_category = label
                                    if current_category not in specs:
                                        specs[current_category] = {}
                            elif label and value:
                                if current_category not in specs:
                                    specs[current_category] = {}
                                specs[current_category][label] = value
            
            if specs:
                total_items = sum(len(v) for v in specs.values() if isinstance(v, dict))
                print(f"  ✓ Đã lấy {len(specs)} nhóm với {total_items} thông số")
            else:
                print(f"  ⚠ Không tìm thấy thông số kỹ thuật")
            
            return specs
            
        except Exception as e:
            print(f"  ✗ Lỗi: {str(e)}")
            return {}

    def crawl_api_page(self, page: int, limit: int = 20) -> List[Dict]:
        """Crawl dữ liệu từ API"""
        try:
            params = {
                'page': page,
                'limit': limit,
                'category_ids': 3,
                'sort_by_outstanding': 'true'
            }
            
            print(f"\n{'='*70}")
            print(f"📄 CRAWL API PAGE {page} (Sản phẩm {(page-1)*limit + 1} - {page*limit})")
            print(f"{'='*70}")
            
            response = requests.get(self.api_url, params=params, headers=self.headers, timeout=15)
            response.raise_for_status()
            
            data = response.json()
            products = []
            
            # Cấu trúc API: data.data.data[]
            if 'data' in data and 'data' in data['data']:
                product_list = data['data']['data']
                total = data['data'].get('paging', {}).get('total', 0)
                
                print(f"📊 Tổng sản phẩm trong hệ thống: {total}")
                print(f"📦 Số sản phẩm trong page này: {len(product_list)}\n")
                
                for idx, product in enumerate(product_list, 1):
                    product_name = product.get('product', 'N/A')
                    print(f"[{idx}/{len(product_list)}] {product_name}")
                    
                    # Thông tin cơ bản từ API
                    product_info = {
                        'product_id': product.get('product_id'),
                        'name': product.get('product'),
                        'slug': product.get('slug'),
                        'price': product.get('price'),
                        'list_price': product.get('list_price'),
                        'percentage_discount': product.get('percentage_discount'),
                        'url': f"{self.base_url}/dien-thoai/{product.get('slug')}.html" if product.get('slug') else None,
                        'thumbnail': product.get('thumbnail'),
                        'category': product.get('category'),
                        'barcode': product.get('barcode'),
                        'product_code': product.get('product_code'),
                        'amount': product.get('amount'),
                        'is_installment': product.get('is_installment'),
                        'is_preorder': product.get('is_preorder'),
                        'promotion_info': product.get('promotion_info'),
                        'position': product.get('position'),
                    }
                    
                    # Crawl thông số chi tiết từ trang sản phẩm
                    if product_info['slug']:
                        specs = self.crawl_product_detail(product_info['slug'])
                        product_info['specifications'] = specs
                        time.sleep(1)  # Delay để tránh bị block
                    else:
                        product_info['specifications'] = {}
                    
                    products.append(product_info)
                    print()
                
            return products
            
        except Exception as e:
            print(f"❌ LỖI khi crawl API page {page}: {str(e)}")
            return []

    def crawl_all(self, total_pages: int = 3, products_per_page: int = 20):
        """Crawl tất cả dữ liệu"""
        print(f"\n{'🚀 '*15}")
        print(f"BẮT ĐẦU CRAWL {total_pages} TRANG")
        print(f"Dự kiến: ~{total_pages * products_per_page} sản phẩm")
        print(f"{'🚀 '*15}\n")
        
        for page in range(1, total_pages + 1):
            products = self.crawl_api_page(page, products_per_page)
            self.all_products.extend(products)
            
            print(f"\n{'='*70}")
            print(f"✅ Hoàn thành page {page}/{total_pages}")
            print(f"📊 Tổng đã crawl: {len(self.all_products)} sản phẩm")
            print(f"{'='*70}")
            
            # Delay giữa các page
            if page < total_pages:
                wait_time = 2
                print(f"⏳ Đợi {wait_time}s trước khi crawl page tiếp theo...\n")
                time.sleep(wait_time)
        
        print(f"\n{'🎉 '*15}")
        print(f"HOÀN THÀNH TẤT CẢ!")
        print(f"Tổng cộng đã crawl: {len(self.all_products)} sản phẩm")
        print(f"{'🎉 '*15}\n")

    def save_to_json(self, filename: str = 'didongviet_phones.json'):
        """Lưu dữ liệu vào file JSON"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.all_products, f, ensure_ascii=False, indent=2)
            
            print(f"✅ Đã lưu {len(self.all_products)} sản phẩm vào file: {filename}")
            
            # Thống kê chi tiết
            print(f"\n{'='*70}")
            print(f"📊 THỐNG KÊ CHI TIẾT:")
            print(f"{'='*70}")
            print(f"- Tổng sản phẩm: {len(self.all_products)}")
            
            products_with_specs = sum(1 for p in self.all_products if p.get('specifications'))
            print(f"- Sản phẩm có thông số chi tiết: {products_with_specs}")
            
            total_spec_items = sum(
                sum(len(v) for v in p.get('specifications', {}).values() if isinstance(v, dict))
                for p in self.all_products
            )
            print(f"- Tổng số thông số đã crawl: {total_spec_items}")
            
            products_in_stock = sum(1 for p in self.all_products if p.get('amount', 0) > 0)
            print(f"- Sản phẩm còn hàng: {products_in_stock}")
            
            # Phân loại theo giá
            products_by_price = {
                'Dưới 10 triệu': sum(1 for p in self.all_products if p.get('price', 0) < 10000000),
                '10-20 triệu': sum(1 for p in self.all_products if 10000000 <= p.get('price', 0) < 20000000),
                '20-30 triệu': sum(1 for p in self.all_products if 20000000 <= p.get('price', 0) < 30000000),
                'Trên 30 triệu': sum(1 for p in self.all_products if p.get('price', 0) >= 30000000),
            }
            
            print(f"\n📈 Phân loại theo giá:")
            for price_range, count in products_by_price.items():
                print(f"  • {price_range}: {count} sản phẩm")
            
            # Hiển thị một sản phẩm mẫu có đầy đủ thông số
            print(f"\n{'='*70}")
            print(f"📱 MẪU DỮ LIỆU (Sản phẩm có thông số):")
            print(f"{'='*70}")
            
            sample_product = next((p for p in self.all_products if p.get('specifications')), None)
            if sample_product:
                sample = json.dumps(sample_product, ensure_ascii=False, indent=2)
                lines = sample.split('\n')
                print('\n'.join(lines[:150]))
                if len(lines) > 150:
                    print(f"\n... (còn {len(lines) - 150} dòng nữa)")
            
            print(f"\n✅ File đã được lưu: {filename}")
            
        except Exception as e:
            print(f"❌ Lỗi khi lưu file: {str(e)}")


def main():
    """Hàm chính để chạy crawler"""
    print("\n" + "="*70)
    print("🤖 DIDONGVIET PHONE CRAWLER V2 (IMPROVED)".center(70))
    print("="*70 + "\n")
    
    crawler = DidongVietCrawler()
    
    # Crawl 3 pages để test (có thể tăng lên 19 pages)
    # Thay đổi total_pages=19 để crawl tất cả
    crawler.crawl_all(total_pages=19, products_per_page=20)
    
    # Lưu vào file JSON
    crawler.save_to_json('didongviet_phones_v2.json')
    
    print("\n" + "="*70)
    print("✅ HOÀN TẤT!".center(70))
    print("="*70 + "\n")


if __name__ == "__main__":
    main()