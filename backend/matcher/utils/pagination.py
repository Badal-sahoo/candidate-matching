from typing import List, Tuple


def paginate(items: List, page: int, page_size: int) -> Tuple[List, int]:
    """
    Returns:
    - paginated_items
    - total_pages
    """

    total_items = len(items)

    if page_size <= 0:
        page_size = 10

    total_pages = (total_items + page_size - 1) // page_size

    if page < 1:
        page = 1
    if page > total_pages:
        page = total_pages

    start = (page - 1) * page_size
    end = start + page_size

    return items[start:end], total_pages
