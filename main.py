from fastapi import FastAPI, Body


app = FastAPI()

@app.post("/product") # API TAMBAH PRODUK
def tambah_produk(name: str = Body(), price: int = Body(), stock: int = Body()):
    return {
        "name": name,
        "price": price,
        "stock": stock
    }
    
    
@app.get("/product") # API SEARCHING PRODUK
def cari_produk(name: str, limit: int):
    return {
        "name": name,
        "limit": limit
    }
    

@app.put("/product") # API UPDATE PRODUK
def update_produk(name_up: str = Body(), price_up: int = Body(), stock_up: int = Body()):
    return {
        "name": name_up,
        "price": price_up,
        "stock": stock_up
    }
    

@app.delete("/product") # API DELETE PRODUCT
def delete_produk(id: int = Body(embed=True)):
    return {
        "messege": f"Data id {id} Berhasil di hapus",
        "id": id
    }