from flask_restful import Resource, Api, request
from flask import request
from common.config import get_connection
import pandas as pd
import numpy as np
from flask import jsonify, json
import logging
import datetime
from datetime import datetime
from resource.utils import METHODS
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s", datefmt='%Y-%m-%d %H:%M:%S')

class call_method(Resource):
    def post(self):
        data = request.get_json()
        if not data or "method" not in data:
            return {"error": "Missing 'method' in payload"}, 400

        method_name = data["method"].upper()
        params = data.get("params", {})

        func = METHODS.get(method_name)
        if not func:
            return {"error": f"Method '{method_name}' not found"}, 404

        try:
            result = func(**params)

            if isinstance(result, pd.DataFrame):
                result = result.astype(object).where(pd.notnull(result), None).to_dict(orient="records")
            elif isinstance(result, np.ndarray):
                result = result.tolist()
            elif isinstance(result, (np.generic,)):
                result = result.item()

            return result, (500 if isinstance(result, dict) and "error" in result else 200)

        except TypeError as e:
            return {"error": f"Invalid parameters: {str(e)}"}, 400
        except Exception as e:
            return {"error": str(e)}, 500