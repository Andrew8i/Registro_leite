from db import db
from flask_login import UserMixin
from datetime import datetime

class Usuario(UserMixin, db.Model):
    __tablename__ = "Usuario"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    senha = db.Column(db.String(200), nullable=False)

class Registro_leite(db.Model,UserMixin):
    __tablename__ = 'Registro_leite'
    id = db.Column(db.Integer,primary_key=True, autoincrement=True)
    usuario_id = db.Column(db.Integer,db.ForeignKey('Usuario.id'))
    data = db.Column(db.Date, nullable=False)
    leite_manha = db.Column(db.Integer,default=0)
    leite_tarde = db.Column(db.Integer,default=0)
    leite_total = db.Column(db.Integer,default=0)
    leite_entregue = db.Column(db.Integer,default=0)
    
    leite = db.relationship('Usuario', backref='leite')