from flask_restful import Resource, Api, request
from flask import request
from common.config import get_connection
import pandas as pd
import numpy as np
from flask import jsonify, json
import logging
import datetime
from datetime import datetime

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s", datefmt='%Y-%m-%d %H:%M:%S')

class logout(Resource):
    def post(self):
        data = request.get_json()
        conn = get_connection("BACKEND")
        cursor = conn.cursor()
        query = "select user_name, user_password from user_authentication;"
        user_name = data.get("USER_NAME")
        password = data.get("PASSWORD")
        df = pd.read_sql(query, conn)
        logging.info(df)
        user_found = False
        password_correct = False
        for index, row in df.iterrows():
            if row["user_name"] == user_name:
                logging.info("USER EXISTS")
                user_found = True
                if row["user_password"] == password:
                    logging.info("USER LOGINED")
                    query_2 = f"select user_id from user_authentication where user_name = %s "
                    df2 = pd.read_sql(query_2,conn, params=[user_name])
                    user_id = df2.iloc[0]["user_id"]
                    user_id = int(user_id)
                    logging.info(user_id)
                    password_correct = True
                    logout_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    status = "Inactive"
                    query_update = """
                                UPDATE login_transaction_table
                                SET logout_time = %s, status = %s
                                WHERE user_id = %s AND status = 'Active';
                            """
                    cursor.execute(query_update, (logout_time, status, user_id))
                    conn.commit()
                    return f"{user_name} logout sucessfull"

                else:
                    logging.info("USER NOT EXISTS")
                
        if user_found and not password_correct:
                return jsonify({"message": f"User {user_name} exists but login failed (wrong password)"}), 401
        elif not user_found:
                return jsonify({"message": "User or password not found"}), 404
