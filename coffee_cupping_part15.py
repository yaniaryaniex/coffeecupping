# === Stage 15: Постраничный вывод ===
# Project: CoffeeCupping
import math


def default_page_size() -> int:
    return 20


def page_size_from_size(size: int, default: int = default_page_size()) -> int:
    if size is None:
        return default
    try:
        value = int(size)
    except (TypeError, ValueError):
        return default
    return max(1, value)


def total_pages(count: int, page_size: int) -> int:
    if page_size <= 0:
        return 0
    return math.ceil(count / page_size)


class CoffeeBatchPage:
    def __init__(self, page, page_size, total_pages, total_count, items):
        self.page = page
        self.page_size = page_size
        self.total_pages = total_pages
        self.total_count = total_count
        self.items = items

    @property
    def has_previous(self):
        return self.page > 1

    @property
    def has_next(self):
        return self.page < self.total_pages

    @property
    def start_index(self):
        return (self.page - 1) * self.page_size

    @property
    def end_index(self):
        return self.start_index + len(self.items)

    def to_dict(self):
        return {
            'page': self.page,
            'page_size': self.page_size,
            'total_pages': self.total_pages,
            'total_count': self.total_count,
            'start_index': self.start_index,
            'end_index': self.end_index,
            'items': self.items,
        }


def parse_page_query(query_params, default_size=default_page_size()):
    page_raw = query_params.get('page')
    size_raw = query_params.get('page_size')

    page = 1
    if page_raw is not None and str(page_raw).strip() != '':
        try:
            page = int(page_raw)
        except (TypeError, ValueError):
            page = 1
    if page < 1:
        page = 1

    size = page_size_from_size(size_raw, default=default_size)

    return page, size


def build_page(items, page=1, page_size=default_page_size()):
    if page < 1:
        page = 1
    if page_size <= 0:
        page_size = default_page_size()

    total_count = len(items)
    total_pages = total_pages(total_count, page_size)
    if page > total_pages:
        page = max(1, total_pages)

    start = (page - 1) * page_size
    end = start + page_size
    page_items = items[start:end]

    return CoffeeBatchPage(page, page_size, total_pages, total_count, page_items)
