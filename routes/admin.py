from flask import Blueprint, render_template

admin_blp = Blueprint('admin',__name__, url_prefix='/admin')

@admin_blp.route('/dashboard')
def dashboard():
    return render_template('admin.html')