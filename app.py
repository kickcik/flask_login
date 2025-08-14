from datetime import datetime, date, time
from flask import Flask, make_response, request, url_for, jsonify, render_template, session
from flask.json.provider import DefaultJSONProvider
from routes.user import user_blp
from routes.admin import admin_blp

app = Flask(__name__)
app.url_map.strict_slashes = False
app.secret_key = 'd0a654fturyt68drsd521df6kyuj89dh4'
app.register_blueprint(user_blp)
app.register_blueprint(admin_blp)

class StrJson(DefaultJSONProvider):
    def dumps(self, obj, **kwargs):
        kwargs.setdefault('ensure_ascii', False)
        return super().dumps(obj, **kwargs)
    def default(self, obj):
        if isinstance(obj, (datetime, date, time)):
            return obj.isoformat()
    
app.json = StrJson(app)

@app.route('/')
def index():
    return render_template('index.html', name = '인찬')

@app.route('/set')
def set_cookie():
    res = make_response('쿠키 설정 완료')

    res.set_cookie('username', 'kang')
    return res

@app.route('/get')
def get_cookie():
    username = request.cookies.get('username')
    return f'지갑에서 꺼낸 쿠키: {username}'

# @app.route('/')
# def index():
#     return render_template('index.html', name = '인찬')

# @app.route('/inchan')
# def name():
#     name = '인찬'
#     return {'name':name}

# @app.route('/users')

# def users():
#     data = {
#         'title' : '사용자 목록',
#         'users' : [
#             {'name':'지수', 'age':30,'skills':['python','Flask']},
#             {'name':'민수', 'age':22,'skills':[]}
#         ]
#     }
#     return render_template('users.html', **data), 200

# @app.route('/login')
# def login():
#     session['username'] = 'hong'
#     return '로그인 완료 : 세션에 저장됨'

# @app.route('/logout')
# def logout():
#     session.pop('username', None)
#     return '로그아웃 완료 : 세션에서 제거됨'

# @app.route('/status')
# def status():
#     username = session.get('username')
#     return f'현재 사용자 : {username}'

# @app.route('/check')
# def check():
#     if 'username' in session:
#         return f'{session["username"]}님이 로그인 중입니다'
#     return '로그인 해주세요'

# @app.route('/error')
# def error():
#     error = {'error': '잘못된 요청입니다.'}
#     return jsonify(error), 400

# @app.route('/now')
# def now():
#     return jsonify({'time':datetime.now()})

# @app.route('/')
# def index():
#     return 'hello world'

# @app.route('/hello/<string:name>', endpoint='hello-oz-endpoint')
# def hello_oz(name: str):
#     return f'Hello, {name}'

# with app.test_request_context():
#     result = url_for('hello-oz-endpoint', name='inchan')

# @app.route('/search')
# def search():
#     keyword = request.args.get('query')
#     return f'검색어 : {keyword}'

# @app.route('/tags')
# def tags():
#     tags = request.args.getlist('tag')
#     return f'태그 목록 : {tags}'

# # http://localhost:5000/shop?keyword=커피머신&category=전자제품
# # 키워드 카테고리 출력
# @app.route('/shop')
# def shop():
#     keyword = request.args.get('keyword')
#     category = request.args.get('category')
#     return f'검색어 : {keyword}, 카테고리 : {category}'

# # http://localhost:5000/filter?filter=brand&filter=price&filter=rating
# @app.route('/filter')
# def filter():
#     filters = request.args.getlist('filter')
#     return f'필터 목록 : {filters}'

# @app.route('/user/<string:username>')
# def show_user_profile(username):
#     return f'안녕하세요, {username}님!'

# # http://localhost:5000/files/documents/python/lesson1.txt
# @app.route('/files/<path:filename>')
# def show_file(filename):
#     return f'파일 경로 : {filename}'

# @app.route('/square/<int:number>')
# def square(number : int) -> str:
#     return f'{number}의 제곱은 {number ** 2}'

# @app.route('/birthyear/<int:age>')
# def birthyear(age: int) -> str:
#     return f'나이는 {2025 - age}살'

# @app.route('/discount/<int:price>/<int:rate>')
# def discount(price: int, rate: int):
#     return f'최종가격 : {price*((100-rate)/100):,.0f}원'


# @app.route('/user')
# def get_user():
#     user = {'name': '인찬', 'age': 25}
#     return jsonify(user)

# @app.route('/users', methods=['POST'])
# def create_user():
#     data = {'id':1,'name':'인찬'}
#     res = jsonify(data)
#     res.status_code = 201
#     res.headers['location'] = f'/user/{data["id"]}'
#     return res

# @app.route('/dict')
# def dict_json():
#     return jsonify({'a':1})

# @app.route('/list')
# def list_json():
#     return jsonify([1,2,3])

# @app.route('/args')
# def args_json():
#     return jsonify(1,2,3)

# @app.route('/kwargs')
# def kwargs_json():
#     return jsonify(a=1,b=2)

if __name__ == '__main__':
    app.run(debug=True)