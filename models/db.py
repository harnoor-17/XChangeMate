
import configparser
import mysql.connector
from mysql.connector import Error

cfg = configparser.ConfigParser()
cfg.read('config.ini')
_mysql = cfg['mysql'] if 'mysql' in cfg else None

def get_db_connection():
    if not _mysql:
        raise RuntimeError('Please create config.ini from config.ini.sample with MySQL settings.')
    try:
        conn = mysql.connector.connect(
            host=_mysql.get('host','localhost'),
            user=_mysql.get('user'),
            password=_mysql.get('password'),
            database=_mysql.get('database'),
            port=int(_mysql.get('port',3306))
        )
        return conn
    except Error as e:
        raise
