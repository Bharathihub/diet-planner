from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import hashlib
import pickle
import pandas as pd
from datetime import datetime, timedelta
import random
import json
import os

app = Flask(__name__)
CORS(app)

# Import all your routes from app.py
# Copy all your @app.route functions here

# Vercel serverless handler
def handler(request):
    with app.app_context():
        return app(request.environ, lambda *args: None)
