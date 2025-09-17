# members.py
from supabase_client import sb

def get_all_members():
    return sb.table("members").select("*").execute().data

def get_member_by_id(member_id):
    return sb.table("members").select("*").eq("member_id", member_id).execute().data

def add_member(name, email):
    return sb.table("members").insert({"name": name, "email": email}).execute().data

def update_member(member_id, name=None, email=None):
    data = {}
    if name: data["name"] = name
    if email: data["email"] = email
    return sb.table("members").update(data).eq("member_id", member_id).execute().data

def delete_member(member_id):
    return sb.table("members").delete().eq("member_id", member_id).execute().data