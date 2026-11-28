from flask import Blueprint, render_template

# 'auth' is the blueprint's name used by url_for()
auth_bp = Blueprint(
    'auth',
    __name__,
    template_folder='templates',
    static_folder='static',
    url_prefix='/auth'
)


@auth_bp.route('/login')
def login():
    return render_template('index.html')


@auth_bp.route('/logout')
def logout():
    return "Logout Page"

