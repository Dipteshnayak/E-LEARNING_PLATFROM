"""
elearning/__init__.py
Install PyMySQL as the MySQLdb driver so Django's MySQL backend works
without needing the C extension (mysqlclient).
"""
import pymysql
pymysql.install_as_MySQLdb()

