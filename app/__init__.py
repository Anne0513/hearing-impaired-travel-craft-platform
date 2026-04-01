# -*- encoding: utf-8 -*-
"""
Copyright (c) 2019 - present AppSeed.us
"""

# Import core packages
import os

# Import Flask 
from flask import Flask,render_template, request, redirect, session, flash
from werkzeug.security import check_password_hash
import pymysql

# Inject Flask magic
app = Flask(__name__, template_folder='templates')


app.secret_key="87t6ygjhi9876rtfghvbjji"

dbConn = pymysql.connect(
    host="116.62.160.40",
    port=3306,
    user="misy350s25group01",
    password="7p@A2fZ4udD@b*",
    database="misy350s25group01", 
    cursorclass=pymysql.cursors.DictCursor
)

cursor = dbConn.cursor()



# Import routing to render the pages
from app import views
