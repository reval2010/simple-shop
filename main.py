from fastapi import FastAPI


app = FastAPI()

@app.post("/product") # API TAMBAH PRODUK
def tambah_produk(name: str, price: int, stock: int):
    return {
        "name": name,
        "price": price,
        "stock": stock
    }
    

@app.get("/product/search") # API SEARCHING PRODUK
def cari_produk(name: str, limit: int):
    return {
        "name": name,
        "limit": limit
    }