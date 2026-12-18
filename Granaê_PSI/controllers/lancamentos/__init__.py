from flask import Blueprint

lancamentos_bp = Blueprint("lancamentos", __name__, template_folder="templates")
from controllers.lancamentos import routes
