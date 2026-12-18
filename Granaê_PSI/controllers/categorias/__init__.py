from flask import Blueprint

categorias_bp = Blueprint("categorias", __name__, template_folder="templates")
from controllers.categorias import routes
