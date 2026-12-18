from datetime import date
from typing import List
from sqlalchemy import ForeignKey, String, Float, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class Usuario(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    senha: Mapped[str] = mapped_column(String(255), nullable=False)
    categorias: Mapped[List["Categoria"]] = relationship(back_populates="usuario")
    lancamentos: Mapped[List["Lancamento"]] = relationship(back_populates="usuario")


class Categoria(Base):
    __tablename__ = "categorias"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    tipo_padrao: Mapped[str] = mapped_column(String(20), nullable=False)  # receita | despesa
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    usuario: Mapped["Usuario"] = relationship(back_populates="categorias")
    lancamentos: Mapped[List["Lancamento"]] = relationship(back_populates="categoria")


class Lancamento(Base):
    __tablename__ = "lancamentos"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    descricao: Mapped[str] = mapped_column(String(120), nullable=False)
    valor: Mapped[float] = mapped_column(Float, nullable=False)
    tipo: Mapped[str] = mapped_column(String(20), nullable=False)  # receita | despesa
    data: Mapped[date] = mapped_column(Date, nullable=False)
    categoria_id: Mapped[int] = mapped_column(ForeignKey("categorias.id"), nullable=False)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    categoria: Mapped["Categoria"] = relationship(back_populates="lancamentos")
    usuario: Mapped["Usuario"] = relationship(back_populates="lancamentos")
