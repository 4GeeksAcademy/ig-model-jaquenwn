from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Column, Integer, String, Boolean, Text, DateTime, ForeignKey, Float, Table
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.orm import declarative_base, relationship

db = SQLAlchemy()


class Usuario(db.Model):
    __tablename__ = 'usuarios'
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    email: Mapped[str] = mapped_column(String(120), nullable=False, unique=True)
    password: Mapped[str] = mapped_column(String(120), nullable=False)
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    last_login = mapped_column(DateTime)
    perfil = relationship('Perfil', uselist=False)
    publicaciones= relationship( 'Publicacion', back_populates="usuario")

class Perfil(db.Model):
    __tablename__ = 'perfiles'
    id: Mapped[int] = mapped_column( primary_key=True)
    threads: Mapped[str] = mapped_column( String(120), nullable=True)
    facebook: Mapped[str] = mapped_column( String(120), nullable=True)
    whatsapp: Mapped[str] = mapped_column( String(120), nullable=True)
    usuarios_id: Mapped[int] = mapped_column(ForeignKey('usuarios.id'), nullable=False)
    
class Publicacion(db.Model):
    __tablename__ = 'publicaciones'
    id: Mapped[int] = mapped_column( primary_key=True)
    usuarios_id: Mapped[int] = mapped_column( ForeignKey('usuarios.id'), nullable=False)
    usuario: Mapped['Usuario'] = relationship(back_populates='publicaciones')

class Comentario(db.Model):
    __tablename__ = 'comentarios'
    id: Mapped[int] = mapped_column( primary_key=True)
    comment: Mapped[str] = mapped_column( String(1000), nullable=False)
    usuarios_id: Mapped[int] = mapped_column( ForeignKey('usuarios.id'), nullable=False)
    publicaciones_id: Mapped[int] = mapped_column( ForeignKey('publicaciones.id'), nullable=False)
    publicacion: Mapped['Publicacion'] = relationship ( back_populates='comentarios')
    usuario: Mapped['Usuario'] = relationship ( back_populates='comentarios')

class Historia(db.Model):
    __tablename__ = 'historias'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    threads: Mapped[str] = mapped_column( String(120), nullable=False)
    usuarios_id: Mapped[int] = mapped_column(Integer, ForeignKey('usuarios.id'), nullable=False)
    usuario: Mapped['Usuario'] = relationship ( back_populates='historias')

class Destacado(db.Model):
    __tablename__ = 'destacados'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    historias_id: Mapped[int] = mapped_column(Integer, ForeignKey('historias.id'), nullable=False)
    usuarios_id: Mapped[int] = mapped_column(Integer, ForeignKey('usuarios.id'), nullable=False)
    usuario: Mapped['Usuario'] = relationship ( back_populates='destacados')
