import os

import psycopg

def get_connection():
    connection_string = os.environ["DATABASE_URL"]
    return psycopg.connect(connection_string)