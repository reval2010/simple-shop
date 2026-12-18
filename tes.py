import sqlite3
import requests

DB_PATH = "/sdcard/FILE_DATABASE/DATABASE_PRODUCT_FASTAPI/databaseProductFastapi.sqlite"
API_URL = "http://127.0.0.1:8000/product/search"









def main():
    while True:
        print("1. Tambah Produk")
        print("2. Cari Produk")
        print("3. Update Produk")
        print("4. Hapus Produk")
        try:
            inputan = int(input("Input : "))
        except ValueError:
            print("Input hanya angka")
        else:
            if inputan > 4:
                print("Inputan tidak boleh lebih dari 4")
            