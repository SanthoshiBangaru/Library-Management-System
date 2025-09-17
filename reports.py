# reports.py
from borrow import get_borrowed_books
from books import get_all_books
from members import get_all_members

def overdue_books():
    borrowed = get_borrowed_books()
    overdue = [b for b in borrowed if b["returned_at"] is None]
    return overdue

def most_borrowed_books():
    borrowed = get_borrowed_books()
    count_map = {}
    for b in borrowed:
        count_map[b["book_id"]] = count_map.get(b["book_id"], 0) + 1
    # Sort descending by count
    return sorted(count_map.items(), key=lambda x: x[1], reverse=True)