from flask import Blueprint, render_template

user_blp = Blueprint('user', __name__, url_prefix='/user')

#라우터 정의
@user_blp.route('/<username>')
def profile(username):
    return render_template('user.html', username=username)