import os
from flask import Flask, jsonify, render_template
from .database import init_db
from .routes import api
def create_app(config=None):
 app=Flask(__name__); app.config["DATABASE"]=os.getenv("DATABASE_PATH",os.path.join(app.instance_path,"simba.db"))
 if config: app.config.update(config)
 os.makedirs(os.path.dirname(app.config["DATABASE"]),exist_ok=True); init_db(app.config["DATABASE"]); app.register_blueprint(api,url_prefix="/api")
 @app.get("/")
 def home(): return render_template("index.html")
 @app.get("/health")
 def health(): return jsonify({"status":"aktif","aplikasi":"SIMBA Inventaris"}),200
 return app
