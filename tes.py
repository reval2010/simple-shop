import sqlite3
import requests
import json

DB_PATH = "/sdcard/FILE_DATABASE/DATABASE_PRODUCT_FASTAPI/databaseProductFastapi.sqlite"
BASE_URL = "http://127.0.0.1:8000"

def api(path):
    return "http://127.0.0.1:8000" + path



def tambah_produk():
    while True:
        try:
            name = input("Product Name : ")
            price = int(input("Product Price : "))
            stock = int(input("Product Stock : "))
        except ValueError:
            print("Input Hanya angka")
        else:
            data = {
                "name": name,
                "price": price,
                "stock": stock
            }
            try:
                res = requests.post(api("/product"), json=data, timeout=5)
            except Exception as e:
                print(e)
            else:
                data = res.json()
                print(f"STATUS CODE : {res.status_code}")
                print(f"NAME : {name}")
                print(f"PRICE : {price}")
                print(f"STOCK : {stock}")
                break


def cari_produk():
    while True:
        try:
            name = input("Name : ")
            limit = int(input("Limit : "))
        except ValueError:
            print("Input hanya angka")
        else:
            par = {
                "name": name,
                "limit": limit
            }
            try:
                res = requests.get(api("/product"), params=par, timeout=5)
            except Exception as e:
                print(e)
            else:
                data = res.json()
                print(f"STATUS CODE : {res.status_code}")
                print(f"RESPONSE : {json.dumps(data, indent=4)}")
                break


def update_product():
    while True:
        try:
            name_update = input("Name Update : ")
            price_update = int(input("Price Update : "))
            stock_update = int(input("Stock Update : "))
        except ValueError:
            print("Masukan input yang benar")
        else:
            data = {
                "name_up": name_update,
                "price_up": price_update,
                "stock_up": stock_update
            }
            try:
                res = requests.put(api("/product"), json=data, timeout=5)
            except Exception as e:
                print(e)
            else:
                data = res.json()
                print(f"STATUS CODE : {res.status_code}")
                print(f"RESPONSE : {json.dumps(data, indent=4)}")
                break


def delete_product():
    while True:
        try:
            id = int(input("Id Product : "))
        except ValueError:
            print("Input hanya angka")
        else:
            data = {
                "id": id
            }
            try:
                res = requests.delete(api("/product"), json=data, timeout=5)
            except Exception as e:
                print(e)
            else:
                dt = res.json()
                print(f"STATUS CODE : {res.status_code}")
                print(f"RESPONSE : {json.dumps(dt, indent=4)}")
                break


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
            elif inputan == 1:
                tambah_produk()
            elif inputan == 2:
                cari_produk()
            elif inputan == 3:
                update_product()
            elif inputan == 4:
                delete_product()
main()