# borrow.py
from supabase_client import sb

def borrow_book(member_id, book_id):
    return sb.table("borrow_records").insert({
        "member_id": member_id,
        "book_id": book_id
    }).execute().data

def return_book(record_id):
    return sb.table("borrow_records").update({
        "return_date": "now()"
    }).eq("record_id", record_id).execute().data

def get_borrowed_books(member_id=None):
    query = sb.table("borrow_records").select("*")
    if member_id:
        query = query.eq("member_id", member_id)
    return query.execute().data