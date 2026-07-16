from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "test123456"

# 模拟管理员账号
admin_user = {"username": "admin", "password": "123456"}

# 内存模拟数据库
book_list = [
    {"id": 1, "name": "Python入门", "author": "张三", "status": "可借阅"},
    {"id": 2, "name": "软件测试实战", "author": "李四", "status": "已借出"}
]
next_id = 3


# 登录页面
@app.route('/', methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        if not username:
            return render_template("login.html", msg="用户名不能为空")
        if not password:
            return render_template("login.html", msg="密码不能为空")
        if username == admin_user["username"] and password == admin_user["password"]:
            session["login"] = True
            return redirect(url_for("book_manage"))
        else:
            return render_template("login.html", msg="账号或密码错误")
    return render_template("login.html")


# 图书管理首页（鉴权）
@app.route("/book")
def book_manage():
    if not session.get("login"):
        return redirect(url_for("login"))
    return render_template("book.html", books=book_list)


# 新增图书接口 POST /book/add
@app.route("/book/add", methods=["POST"])
def add_book():
    global next_id
    if not session.get("login"):
        return redirect(url_for("login"))
    name = request.form.get("book_name", "").strip()
    author = request.form.get("author", "").strip()
    status = request.form.get("status", "可借阅")

    # 参数校验
    if not name:
        return render_template("book.html", books=book_list, tip="图书名称不能为空")
    if not author:
        return render_template("book.html", books=book_list, tip="作者不能为空")
    # 重复书名校验
    for b in book_list:
        if b["name"] == name:
            return render_template("book.html", books=book_list, tip="该图书已存在，不可重复添加")

    new_book = {
        "id": next_id,
        "name": name,
        "author": author,
        "status": status
    }
    book_list.append(new_book)
    next_id += 1
    return redirect(url_for("book_manage"))


# 删除图书接口 POST /book/del（已修复global前置报错）
@app.route("/book/del", methods=["POST"])
def del_book():
    global book_list
    if not session.get("login"):
        return redirect(url_for("login"))
    del_id = request.form.get("id", "")
    if not del_id:
        return render_template("book.html", books=book_list, tip="未传入图书ID")
    del_id = int(del_id)
    flag = False
    for item in book_list:
        if item["id"] == del_id:
            book_list.remove(item)
            flag = True
            break
    if flag:
        return render_template("book.html", books=book_list, tip="删除成功")
    else:
        return render_template("book.html", books=book_list, tip="不存在该ID的图书，删除失败")


# 退出登录
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)