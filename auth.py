import jwt
import datetime

# import bcrypt
from flask import request, redirect, url_for, abort
from functools import wraps

SECRET_KEY = "library-secret-key"


def create_jwt(username, role):
    payload = {
        "username": username,
        "role": role,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=30),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")


def decode_jwt(token):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    except:
        return None


def role_required(role):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            token = request.cookies.get("access_token")
            if not token:
                return redirect(url_for("login"))

            decoded = decode_jwt(token)
            if not decoded or decoded["role"] != role:
                abort(403)

            return fn(decoded, *args, **kwargs)

        return wrapper

    return decorator
