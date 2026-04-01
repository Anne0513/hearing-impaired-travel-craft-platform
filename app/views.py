# -*- encoding: utf-8 -*-
"""
Copyright (c) 2019 - present AppSeed.us
"""

# Flask modules
from flask   import render_template, request, redirect, url_for, flash
from jinja2  import TemplateNotFound
from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask import jsonify
import logging






# App modules
from app import app,dbConn,cursor
# from app.models import Profiles

#宋欣雨的部分

# 登录路由
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # 获取表单数据
        username = request.form.get('username')
        userpassword = request.form.get('userpassword')
        verificationCode = request.form.get('verificationCode')
        
        # 验证必填字段
        if not username or not userpassword:
            flash('Username and password are required')
            return redirect(url_for('login'))
        
        try:
            # 查询用户
            cursor.execute("SELECT * FROM UserProfile WHERE UserName = %s", (username,))
            user = cursor.fetchone()
            
            if not user:
                flash('Invalid username')
                return redirect(url_for('login'))
            
            # 验证密码 - 当前是明文比较，不安全
            if user['UserPassword'] != userpassword:
                flash('Invalid password')
                return redirect(url_for('login'))
            
            # 如果是管理员，验证2FA代码
            if username.startswith('admin_'):
                if not verificationCode or verificationCode != '123456':  # 假设验证码是123456
                    flash('Invalid verification code')
                    return redirect(url_for('login'))
            
            # 登录成功，设置session
            session['userid'] = user['UserID']
            session['username'] = user['UserName']
            session.permanent = True
            
            # 根据用户类型重定向
            if username.startswith('admin_'):
                return redirect(url_for('homepage'))
            else:
                return redirect(url_for('home'))
                
        except Exception as e:
            dbConn.rollback()
            app.logger.error(f"Login error: {str(e)}")
            flash('An error occurred during login')
            return redirect(url_for('login'))
    
    # GET请求显示登录页面
    return render_template('login.html')

# 注册路由
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # 直接从表单获取数据
        userid = request.form.get('userid')
        username = request.form.get('username')
        phone = request.form.get('phone')
        useremail = request.form.get('useremail')
        userpassword = request.form.get('userpassword')
        confirm_password = request.form.get('confirmPassword')

        # 简单验证密码是否匹配
        if userpassword != confirm_password:
            flash('Passwords do not match')
            return redirect(url_for('register'))

        # 检查UserID是否重复
        cursor.execute("SELECT UserID FROM UserProfile WHERE UserID = %s", (userid,))
        if cursor.fetchone():
            flash('UserID already exists')
            return redirect(url_for('register'))

        # 插入新用户
        try:
            cursor.execute(
                "INSERT INTO UserProfile (UserID, UserName, Phone, UserEmail, UserPassword) "
                "VALUES (%s, %s, %s, %s, %s)",
                (userid, username, phone, useremail, userpassword)
            )
            dbConn.commit()
            flash('Registration successful! Please login.')
            return redirect(url_for('login'))  # 注册成功后跳转到登录页
        except Exception as e:
            dbConn.rollback()
            flash('Registration failed. Please try again.')
            print(f"Error: {str(e)}")

    # GET请求直接渲染注册页面
    return render_template('register.html')

# 个人中心路由
@app.route('/personal', methods=['GET', 'POST'])
def personal():
    if request.method == 'POST':
        # 获取表单数据
        userid = request.form.get('userid')
        username = request.form.get('username')
        phone = request.form.get('phone')
        useremail = request.form.get('useremail')
        age = request.form.get('age')
        gender = request.form.get('gender')
        occupation = request.form.get('occupation')
        
        try:
            # 更新用户信息
            cursor.execute(
                """UPDATE UserProfile 
                SET UserName=%s, Phone=%s, UserEmail=%s, 
                    Age=%s, Gender=%s, Occupation=%s 
                WHERE UserID=%s""",
                (username, phone, useremail, age, gender, occupation, userid)
            )
            dbConn.commit()
            return "Profile updated successfully"
        except Exception as e:
            dbConn.rollback()
            return f"Error updating profile: {str(e)}"
    
    # GET 请求：直接渲染页面（不检查登录状态，不查询数据库）
    return render_template('personal.html')

# 用户管理路由（管理员）
@app.route('/user', methods=['GET', 'POST'])
def user():
    if 'userid' not in session or not session['username'].startswith('admin_'):
        flash('You do not have permission to access this page')
        return redirect(url_for('home'))
    
    try:
        # 处理表单提交
        if request.method == 'POST':
            # 编辑用户
            if 'edit_user' in request.form:
                userid = request.form['userid']
                username = request.form['username']
                useremail = request.form['useremail']
                phone = request.form['phone']
                userpassword = request.form.get('userpassword')  # 密码字段可选
                
                if userpassword:  # 如果有密码输入则更新密码
                    cursor.execute("""
                        UPDATE UserProfile 
                        SET UserName=%s, UserEmail=%s, Phone=%s, UserPassword=%s
                        WHERE UserID=%s
                    """, (username, useremail, phone, userpassword, userid))
                else:  # 不更新密码
                    cursor.execute("""
                        UPDATE UserProfile 
                        SET UserName=%s, UserEmail=%s, Phone=%s
                        WHERE UserID=%s
                    """, (username, useremail, phone, userid))
                
                dbConn.commit()
                flash('User updated successfully!')
            
            # 删除用户
            elif 'delete_user' in request.form:
                userid = request.form['user_id']
                cursor.execute("DELETE FROM UserProfile WHERE UserID=%s", (userid,))
                dbConn.commit()
                flash('User deleted successfully!')
            
            return redirect(url_for('user'))
        
        # 获取所有用户数据
        cursor.execute("SELECT * FROM UserProfile")
        users = cursor.fetchall()
        
        return render_template('user.html', users=users)
    
    except Exception as e:
        dbConn.rollback()
        flash(f'Error: {str(e)}')
        return redirect(url_for('user'))
    
@app.route('/edit_user', methods=['POST'])
def edit_user():
    if 'userid' not in session or not session['username'].startswith('admin_'):
        return jsonify({'error': 'Unauthorized'}), 401
    
    try:
        userid = request.form.get('userid')
        username = request.form.get('username')
        useremail = request.form.get('useremail')
        phone = request.form.get('phone')
        password = request.form.get('userpassword')  # 注意这里是 userpassword
        
        if password:
            cursor.execute("""
                UPDATE UserProfile 
                SET UserName=%s, UserEmail=%s, Phone=%s, UserPassword=%s
                WHERE UserID=%s
            """, (username, useremail, phone, password, userid))
        else:
            cursor.execute("""
                UPDATE UserProfile 
                SET UserName=%s, UserEmail=%s, Phone=%s
                WHERE UserID=%s
            """, (username, useremail, phone, userid))
            
        dbConn.commit()
        return jsonify({'success': True, 'message': 'User updated successfully'})
        
    except Exception as e:
        dbConn.rollback()
        return jsonify({'error': str(e)}), 500

@app.route('/delete_user', methods=['POST'])
def delete_user():
    if 'userid' not in session or not session['username'].startswith('admin_'):
        return jsonify({'error': 'Unauthorized'}), 401
    
    try:
        userid = request.form.get('userid')
        if not userid:
            return jsonify({'error': 'User ID is required'}), 400
            
        cursor.execute("DELETE FROM UserProfile WHERE UserID=%s", (userid,))
        dbConn.commit()
        
        # 返回成功响应
        return jsonify({'success': True, 'message': 'User deleted successfully'})
        
    except Exception as e:
        dbConn.rollback()
        return jsonify({'error': str(e)}), 500






@app.route('/home')
def home():
    return render_template('Home.html')


























#许星晨
@app.route('/touring')
def touring():
    return render_template('web1tourguide.html')

@app.route('/xian')
def xian():
    try:
        cursor = dbConn.cursor()
        cursor.execute("SELECT Date FROM TourismProject WHERE ProjectID IN (1001,1002,1003,1004)")
        rows = cursor.fetchall()
        # 打印调试
        print(rows)
        date_options = []
        for row in rows:
            # 兼容 DictCursor 和普通 cursor
            date_val = row['Date'] if isinstance(row, dict) and 'Date' in row else row[0]
            if date_val:
                date_options.append(date_val.strip())
        date_options = sorted(list(set(date_options)))
        return render_template('web2xian.html', date_options=date_options)
    except Exception as e:
        return f"Error: {e}"


@app.route('/xiansubmit', methods=['POST'])

@app.route('/xiansubmit', methods=['POST'])
def xiansubmit():
    try:
        selected_date = request.form.get('date')
        quantity = int(request.form.get('quantity', 1))
        # 日期与ProjectID映射
        date_projectid_map = {
            '2025-07-01': 1001,
            '2025-07-15': 1002,
            '2025-08-01': 1003,
            '2025-08-15': 1004
        }
        project_id = date_projectid_map.get(selected_date)
        cursor = dbConn.cursor()
        cursor.execute("SELECT DISTINCT Date FROM TourismProject WHERE ProjectID IN (1001,1002,1003,1004)")
        date_options = [row['Date'] for row in cursor.fetchall()]
        if not project_id:
            return render_template('web2xian.html', msg='Invalid Date!', capacity=0, date_options=date_options)
        # 查询该日期对应项目的容量
        cursor.execute("SELECT Capacity FROM TourismProject WHERE ProjectID=%s AND Date=%s", (project_id, selected_date))
        result = cursor.fetchone()
        if not result:
            return render_template('web2xian.html', msg='The date does not exist!', capacity=0, date_options=date_options)
        capacity = result['Capacity']
        if quantity > capacity:
            return render_template('web2xian.html', msg='No capacity!', capacity=capacity, date_options=date_options)
        # 扣减报名人数
        cursor.execute("UPDATE TourismProject SET Capacity = Capacity - %s WHERE ProjectID=%s AND Date=%s", (quantity, project_id, selected_date))
        dbConn.commit()
        cursor.execute("SELECT Capacity FROM TourismProject WHERE ProjectID=%s AND Date=%s", (project_id, selected_date))
        new_capacity = cursor.fetchone()['Capacity']
        return render_template('web2xian.html', msg='Success!', capacity=new_capacity, date_options=date_options)
    except Exception as e:
        dbConn.rollback()
        return render_template('web2xian.html', msg='Failed!' + str(e), capacity=0, date_options=[])

   
@app.route('/products')
def products():
    return render_template('web3product.html')


@app.route('/productsubmit', methods=['POST'])
def productsubmit():
    try:
        quantity = int(request.form.get('quantity', 1))
        cursor = dbConn.cursor()
        # 先插入商品（如果已存在则忽略）
        cursor.execute("""
            INSERT IGNORE INTO ProductInventory (ProductID, ProductName, Stock, Sold, Price, UserID)
            VALUES (2002, 'Handicraft Porcelain Vase: \"Silent Bloom\" Series', 15, 0, 388, 1)
        """)
        dbConn.commit()
        # 查询当前库存
        cursor.execute("SELECT Stock, Sold FROM ProductInventory WHERE ProductID=2002")
        result = cursor.fetchone()
        if not result:
            return render_template('web3product.html', msg='The item does not exist!', stock=0)
        stock = result['Stock']
        sold = result['Sold']
        if quantity > stock:
            return render_template('web3product.html', msg='Out of stock', stock=stock)
        # 更新库存和销量
        cursor.execute("""
            UPDATE ProductInventory
            SET Stock = Stock - %s, Sold = Sold + %s
            WHERE ProductID=2002
        """, (quantity, quantity))
        dbConn.commit()
        # 查询最新库存
        cursor.execute("SELECT Stock, Sold FROM ProductInventory WHERE ProductID=2002")
        new_result = cursor.fetchone()
        return render_template('web3product.html', msg='Success!', stock=new_result['Stock'], sold=new_result['Sold'])
    except Exception as e:
        dbConn.rollback()
        return render_template('web3product.html', msg='Failed!' + str(e), stock=0)
    


@app.route('/visual')
def visual():
    try:
        cursor = dbConn.cursor()
        # 查询每个项目的剩余名额
        cursor.execute("SELECT ProjectName, ProjectID, Capacity FROM TourismProject WHERE ProjectID IN (1001,1002,1003,1004)")
        data = cursor.fetchall()
        # 拼接项目名称和ID
        chart_data = [{"label": f"{row['ProjectName']}({row['ProjectID']})", "value": row["Capacity"]} for row in data]
        return render_template('web4visual.html', chart_data=chart_data)
    except Exception as e:
        return f"Error in /visual: {e}"


@app.route('/add_project', methods=['POST'])
def add_project():
    try:
        project_id = int(request.form.get('project_id'))
        project_name = request.form.get('project_name')
        date = request.form.get('date')
        capacity = int(request.form.get('capacity'))
        user_id = int(request.form.get('user_id'))
        cursor = dbConn.cursor()
        cursor.execute(
            "INSERT INTO TourismProject (ProjectID, ProjectName, Date, Capacity, UserID) VALUES (%s, %s, %s, %s, %s)",
            (project_id, project_name, date, capacity, user_id)
        )
        dbConn.commit()
        flash('Project added successfully!')
    except Exception as e:
        dbConn.rollback()
        flash('Failed to add project: ' + str(e))
    return redirect(url_for('visual'))

@app.route('/add_product', methods=['POST'])
def add_product():
    try:
        product_id = int(request.form.get('product_id'))
        product_name = request.form.get('product_name')
        stock = int(request.form.get('stock'))
        sold = int(request.form.get('sold'))
        price = int(request.form.get('price'))
        user_id = int(request.form.get('user_id'))
        cursor = dbConn.cursor()
        cursor.execute(
            "INSERT INTO ProductInventory (ProductID, ProductName, Stock, Sold, Price, UserID) VALUES (%s, %s, %s, %s, %s, %s)",
            (product_id, product_name, stock, sold, price, user_id)
        )
        dbConn.commit()
        flash('Product added successfully!')
    except Exception as e:
        dbConn.rollback()
        flash('Failed to add product: ' + str(e))
    return redirect(url_for('visual'))


















































#刘天琦
@app.route('/inventory')
def inventory():
    try:
        with dbConn.cursor() as cursor:
            # 查询当前库存（ProductID, ProductName, Stock），以及每个产品Sold总和TotalSold和最近的Date
            sql_inventory = """
            SELECT 
                ProductID, 
                ProductName, 
                Stock, 
                IFNULL(SUM(Sold), 0) AS TotalSold, 
                MAX(Date) AS LatestDate
            FROM ProductInventoryRecord
            GROUP BY ProductID, ProductName, Stock
            ORDER BY ProductID
            """
            cursor.execute(sql_inventory)
            inventory_data = cursor.fetchall()

            # 查询变动记录表，字段为 ProductID, ProductName, Sold, Date
            sql_records = """
            SELECT ProductID, ProductName, Sold, UserID,Date
            FROM ProductInventoryRecord
            ORDER BY Date DESC
            """
            cursor.execute(sql_records)
            record_data = cursor.fetchall()

    except Exception as e:
        print("数据库查询错误:", e)
        inventory_data = []
        record_data = []

    return render_template('inventory.html', inventory_data=inventory_data, record_data=record_data)

@app.route('/travel_projects')
def travel_projects():
   
    query = """
        SELECT 
            ProjectID,
            ProjectName,
            Date,
            Capacity,
            ProjectID,  
            COUNT(UserID) AS Registered
        FROM TourismProject
        GROUP BY ProjectID, ProjectName, Date, Capacity
        ORDER BY ProjectID
    """
    cursor.execute(query)
    rows = cursor.fetchall()



    projects = []
    for r in rows:
        projects.append({
            'ProjectID': r['ProjectID'],
            'ProjectName': r['ProjectName'],
            'Date': r['Date'],
            'Capacity': r['Capacity'],
            'ProjectID': r['ProjectID'],
            'Registered': r['Registered']
    })

    return render_template('travel_projects.html', projects=projects)



@app.route('/edit_travel_project', methods=['POST'])
def edit_travel_project():
    data = request.get_json()
    project_id = data.get('ProjectID')
    project_name = data.get('ProjectName')
    date = data.get('Date')
    capacity = data.get('Capacity')

    if not all([project_id, project_name, date, capacity]):
        return jsonify({'success': False, 'message': 'Missing fields'}), 400

    try:
        update_query = """
            UPDATE TourismProject
            SET ProjectName = %s, Date = %s, Capacity = %s
            WHERE ProjectID = %s
        """
        cursor.execute(update_query, (project_name, date, capacity, project_id))
        dbConn.commit()
        return jsonify({'success': True, 'message': 'Project updated successfully'})
    except Exception as e:
        dbConn.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/add_travel_project', methods=['POST'])
def add_travel_project():
    data = request.get_json()
    project_name = data.get('ProjectName')
    date = data.get('Date')
    capacity = data.get('Capacity')

    if not all([project_name, date, capacity]):
        return jsonify({'success': False, 'message': '缺少字段'}), 400

    try:

        cursor.execute("SELECT MAX(ProjectID) FROM TourismProject")
        row = cursor.fetchone()
        max_id = row['MAX(ProjectID)'] if row else None
        if max_id is None:
            max_id = 0
        new_id = max_id + 1

# 插入新纪录，包含新ProjectID
        sql = "INSERT INTO TourismProject (ProjectID, ProjectName, Date, Capacity) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (int(new_id), project_name, date, int(capacity)))
        dbConn.commit()


        return jsonify({'success': True, 'message': '新增成功'})
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/delete_travel_project', methods=['POST'])
def delete_project():
    try:
        data = request.get_json()
        project_id = data.get('ProjectID')

        if not project_id:
            return jsonify({'success': False, 'message': '缺少ProjectID'}), 400

        cursor.execute("DELETE FROM TourismProject WHERE ProjectID = %s", (int(project_id),))
        dbConn.commit()

        return jsonify({'success': True, 'message': '删除成功'})
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/travel_projects', methods=['GET'])
def get_travel_projects():
    try:
        cursor.execute("SELECT ProjectID, ProjectName, Date, Capacity, Registered FROM TourismProject")
        results = cursor.fetchall()

        # 获取列名
        column_names = [desc[0] for desc in cursor.description]

        # 转为字典列表
        projects = [dict(zip(column_names, row)) for row in results]

        return jsonify(projects)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'message': str(e)}), 500





@app.route('/survey', methods=['GET'])
def survey():
    # 读取所有产品ID和Name，用于下拉和自动填充
    with dbConn.cursor() as cursor:
        cursor.execute("SELECT DISTINCT ProductID, ProductName FROM ProductInventoryRecord ORDER BY ProductID")
        products = cursor.fetchall()

    # 构建字典：ProductID -> ProductName
    product_dict = {str(row['ProductID']): row['ProductName'] for row in products}

    return render_template('survey.html', products=products, products_dict=product_dict)


@app.route('/submit_inventory', methods=['POST'])
def submit_inventory():
    try:
        product_id = request.form.get('product_id')
        product_name = request.form.get('product_name').strip()
        sold = int(request.form.get('sold'))
        user_id = request.form.get('user_id').strip()
        date = request.form.get('date')

        # 校验必填
        if not product_id or not product_name or not sold or not user_id or not date:
            flash("请填写完整信息！")
            return redirect(url_for('survey'))

        # 前端限制只能选择已有ID，product_id 必须存在
        with dbConn.cursor() as cursor:
            cursor.execute("SELECT Stock, Price FROM ProductInventory WHERE ProductID = %s", (product_id,))
            result = cursor.fetchone()
            if not result:
                flash("无效的产品ID！")
                return redirect(url_for('survey'))

            stock = result['Stock']
            price = result['Price']

            # 插入时带上 stock 和 price 字段
            sql = """
            INSERT INTO ProductInventoryRecord (ProductID, ProductName, Sold, UserID, Date, Stock, Price)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(sql, (product_id, product_name, sold, user_id, date, stock, price))
            dbConn.commit()

        flash("记录添加成功！")
        return redirect(url_for('inventory'))

    except Exception as e:
        logging.exception("数据库插入出错")
        flash(f"添加失败: {str(e)}")
        return redirect(url_for('survey'))





# 其余的类似设置


@app.route('/homepage')
def homepage():
    return render_template('homepage.html')  # 你要跳转的页面





# App main route + generic routing
@app.route('/')
def index():
    return render_template('login.html')
#把后端准备的数据 + HTML 模板文件组合成一个完整的网页返回给浏览器





































#刘馨雯
@app.route('/payment_artwork')
def payment_artwork():
    cursor.execute("""
        SELECT user_email, product_name, payment_time, amount, payment_method, image_url 
        FROM ArtProductPaymentRecords
    """)
    records = cursor.fetchall()  # 如果 cursor 是 DictCursor，就能直接用
    print("DEBUG: records from DB:", records)
    return render_template('payment_artwork.html', records=records)





@app.route('/submit_artwork', methods=['POST'])
def submit_artwork():
    user_email = request.form.get('user_email')
    product_name = request.form.get('product_name')
    payment_time = request.form.get('payment_time')
    amount = request.form.get('amount')
    payment_method = request.form.get('payment_method')
    image_url = request.form.get('image_url')

    print("💡 SUBMIT DATA:", user_email, product_name, payment_time, amount, payment_method, image_url)

    sql = """
        INSERT INTO ArtProductPaymentRecords (user_email, product_name, payment_time, amount, payment_method, image_url)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(sql, [user_email, product_name, payment_time, amount, payment_method, image_url])
    dbConn.commit()

    return redirect(url_for('payment_artwork'))




@app.route('/payment_donation')
def payment_donation():
    cursor.execute("""
        SELECT donor_name, project, donation_date, amount, payment_method 
        FROM DonationAndFundraisingRecords
    """)
    records = cursor.fetchall()
    print("DEBUG: donation records:", records)
    return render_template('payment_donation.html', records=records)


@app.route('/submit_donation', methods=['POST'])
def submit_donation():
    donor_name = request.form.get('donor_name')
    project = request.form.get('project')
    donation_date = request.form.get('donation_date')
    amount = request.form.get('amount')
    payment_method = request.form.get('payment_method')

    # 简单字段校验
    error = False
    if not donor_name or not project or not amount:
        error = True
        flash("Please complete all required fields.")

    if error:
        return render_template('payment_donation.html', donor_name=donor_name, project=project,
                               donation_date=donation_date, amount=amount, payment_method=payment_method)

    # 写入数据库
    sql = """
        INSERT INTO DonationAndFundraisingRecords (donor_name, project, donation_date, amount, payment_method)
        VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(sql, [donor_name, project, donation_date, amount, payment_method])
    dbConn.commit()

    return redirect(url_for('payment_donation'))



@app.route('/order_records')
def order_records():
    return render_template('order_records.html')

@app.route('/submit_order', methods=['POST'])
def submit_order():
    order_id = request.form.get('order_id')
    user_email = request.form.get('user_email')
    product_name = request.form.get('product_name')
    order_date = request.form.get('order_date')
    quantity = request.form.get('quantity')
    status = request.form.get('order_status')
    notes = request.form.get('order_notes')

    error = False
    if not order_id or not user_email or not product_name:
        error = True
        flash("Please complete all required fields.")

    if error:
        return render_template(
    'order_records.html',
    order_id=order_id,
    user_email=user_email,
    product_name=product_name,
    order_date=order_date,
    quantity=quantity,
    status=status,
    notes=notes
)

    sql = """
    INSERT INTO OrderRecords (user_email, product_name, order_date, quantity, order_status,order_notes)
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(sql, [user_email, product_name, order_date, quantity, status, notes])

    dbConn.commit()

    return redirect(url_for('order_records'))



@app.route('/sales_statistics')
def sales_statistics():
    return render_template('sales_statistics.html')

@app.route('/submit_statistics', methods=['POST'])
def submit_statistics():
    statistic_id = request.form.get('statistic_id')  # 修改字段名
    product_name = request.form.get('product_name')
    total_sales = request.form.get('total_sales')
    total_revenue = request.form.get('total_revenue')
    statistic_date = request.form.get('statistic_date')  # 修改字段名
    comments = request.form.get('comments')

    # 可选：添加校验
    if not product_name:
        flash("Product name is required.")
        return render_template('sales_statistics.html')

    sql = """
        INSERT INTO SalesStatistics (statistic_id, product_name, total_sales, total_revenue, statistic_date, comments)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(sql, [statistic_id, product_name, total_sales, total_revenue, statistic_date, comments])
    dbConn.commit()

    return redirect(url_for('sales_statistics'))
