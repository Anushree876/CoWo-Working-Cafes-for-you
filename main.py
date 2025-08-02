from flask import Flask, render_template, abort, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Float
import csv
import requests
from dotenv import load_dotenv
import os
load_dotenv()
app=(Flask(__name__))
app.config["SECRET_KEY"]=os.getenv("FLASK_KEY")


class Base(DeclarativeBase):
    pass
app.config["SQLALCHEMY_DATABASE_URI"]=os.getenv("DB_URI")
db=SQLAlchemy(model_class=Base)
db.init_app(app)
class Cafe(db.Model):
    id:Mapped[int]= mapped_column(Integer, primary_key=True)
    cafe_name:Mapped[str]=mapped_column(String(250), nullable=False)
    description:Mapped[str]=mapped_column(String(250),nullable=False)
    wifi:Mapped[int]=mapped_column(Integer,nullable=False)
    coffee:Mapped[int]=mapped_column(Integer,nullable=False)
    location:Mapped[str]=mapped_column(String, nullable=False)
    image:Mapped[str]=mapped_column(String, nullable=False)
    open_time:Mapped[str]=mapped_column(String(250), nullable=False)
    close_time:Mapped[str]=mapped_column(String(250), nullable=False)



with app.app_context():
    db.create_all()


# To Add the cafe fill details in this 

# with app.app_context():
#     new_cafe=Cafe(
#         cafe_name="Velvet Espresso",wifi=3,coffee=4,location="https://maps.app.goo.gl/BZLcV3bbmEt92tQ2A",
#                   image="https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8NDB8fGNhZmV8ZW58MHx8MHx8fDA%3D",
#                   description="Step inside and feel right at home. This warm and welcoming café offers handcrafted coffee, fresh pastries, and a calm space to relax, catch up, or get some work done. Every visit is a chance to slow down and enjoy the moment."
#                   ,open_time="10:00 am", close_time="8:00 pm")
#     db.session.add(new_cafe)
#     db.session.commit()



@app.route("/",)
def home_page():
    result=db.session.execute(db.select(Cafe).order_by(Cafe.cafe_name))
    cafes=result.scalars().all()
    
    return render_template("index.html",cafes=cafes)

@app.route("/cafes/<int:cafe_id>",methods=["GET","POST"])
def show_cafe(cafe_id):
    result=db.session.execute(db.select(Cafe).order_by(Cafe.cafe_name))
    cafes=result.scalars().all()
    for cafe in cafes:
        
        requested_cafe=db.session.execute(db.select(Cafe).where(Cafe.id == cafe_id)).scalar()
        
    return render_template("cafe.html",cafe=requested_cafe)



if __name__=="__main__":
    app.run(debug=False)