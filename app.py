from flask import Flask, render_template, request, redirect
from database.db import (
    get_connection,
    get_products,
    get_product,
    add_product,
    update_product,
    delete_product,
    search_products
)
app = Flask(__name__)
# ======================================
# Trang chủ - Hiển thị danh sách sản phẩm
# ======================================
@app.route("/")
def index():
    keyword = request.args.get("keyword", "")
    if keyword:
        products = search_products(keyword)
    else:
        products = get_products()

    return render_template(
        "products.html",
        products=products,
        keyword=keyword
    )
# ======================================
# Kiểm tra kết nối CSDL
# ======================================
@app.route("/test-db")
def test_db():

    try:
        conn = get_connection()
        conn.close()
        return "<h3>Kết nối MySQL thành công!</h3>"

    except Exception as e:
        return f"<h3>Lỗi kết nối:</h3><p>{e}</p>"
# ======================================
# Thêm sản phẩm
# ======================================
@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        add_product(
            request.form["name"],
            request.form["category"],
            request.form["brand"],
            request.form["price"],
            request.form["warranty"],
            request.form["description"]
        )
        return redirect("/")
    return render_template("add_product.html")
# ======================================
# Sửa sản phẩm
# ======================================
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    if request.method == "POST":
        update_product(
            id,
            request.form["name"],
            request.form["category"],
            request.form["brand"],
            request.form["price"],
            request.form["warranty"],
            request.form["description"]
        )
        return redirect("/")
    product = get_product(id)
    return render_template(
        "edit_product.html",
        product=product
    )
# ======================================
# Xóa sản phẩm
# ======================================
@app.route("/delete/<int:id>")
def delete(id):
    delete_product(id)
    return redirect("/")
# ======================================
# Chạy chương trình
# ======================================
if __name__ == "__main__":
    app.run(debug=True)
