from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
# 必须设置密钥，否则session报错
app.secret_key = "abc123456"

# 登录页面GET访问
@app.route("/login")
def login_page():
    msg = request.args.get("msg")
    return render_template("login.html", msg=msg)

# 登录提交POST接口
@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "").strip()

    # 1. 用户名为空
    if not username:
        return redirect(url_for("login_page", msg="用户名不能为空"))
    # 2. 密码为空
    if not password:
        return redirect(url_for("login_page", msg="密码不能为空"))
    # 3. 账号密码匹配
    if username == "admin" and password == "123456":
        session["current_user"] = {"username": username, "role": "管理员"}
        return redirect(url_for("user_list"))
    # 4. 账号密码不匹配
    else:
        return redirect(url_for("login_page", msg="账号或密码错误"))
# 用户管理页面
@app.route("/user/list")
def user_list():
    if "current_user" not in session:
        return redirect(url_for("login_page", msg="请先登录系统"))
    user = session["current_user"]
    return render_template("user_list.html", user=user)

if __name__ == '__main__':
    app.run(debug=True)