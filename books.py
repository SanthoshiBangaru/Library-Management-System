# books.py
from supabase_client import sb

def get_all_books():
    return sb.table("books").select("*").execute().data

def get_book_by_id(book_id):
    return sb.table("books").select("*").eq("book_id", book_id).execute().data

def add_book(title, author, category=None, stock=1):
    return sb.table("books").insert({
        "title": title,
        "author": author,
        "category": category,
        "stock": stock
    }).execute().data

def update_book(book_id, title=None, author=None, category=None, stock=None):
    data = {}
    if title: data["title"] = title
    if author: data["author"] = author
    if category: data["category"] = category
    if stock is not None: data["stock"] = stock
    return sb.table("books").update(data).eq("book_id", book_id).execute().data

def delete_book(book_id):
    return sb.table("books").delete().eq("book_id", book_id).execute().data