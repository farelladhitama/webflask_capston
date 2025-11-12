from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Ganti dengan secret key yang aman


# ==========================
#        LOGIN
# ==========================
@app.route('/', methods=['GET', 'POST'])
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        # TODO: Ganti dengan autentikasi database sesungguhnya
        if email and password:
            # Misal: session user
            session['user'] = email
            flash('Login berhasil!', 'success')
            return redirect(url_for('index_page'))
        else:
            flash('Email atau password salah!', 'error')
            return redirect(url_for('login'))

    return render_template('login.html')


# ==========================
#        REGISTER
# ==========================
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        if password != confirm_password:
            flash('Password tidak cocok!', 'error')
            return redirect(url_for('register'))

        # TODO: Simpan user baru ke database
        # hashed_password = generate_password_hash(password)
        flash('Registrasi berhasil! Silakan login.', 'success')
        return redirect(url_for('login'))

    return render_template('register.html')


# ==========================
#     LUPA PASSWORD
# ==========================
@app.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        email = request.form.get('email')

        # TODO: Kirim email reset password
        flash('Link reset password telah dikirim ke email Anda!', 'success')
        return redirect(url_for('forgot_password'))

    return render_template('forgot_password.html')


# ==========================
#       HALAMAN UTAMA
# ==========================
@app.route('/index')
def index_page():
    # Cek apakah user sudah login
    if 'user' not in session:
        flash('Silakan login terlebih dahulu.', 'warning')
        return redirect(url_for('login'))

    return render_template('index.html', user=session['user'])


# ==========================
#     HALAMAN PROCESSING
# ==========================
@app.route('/processing')
def processing():
    # Ini hanya contoh halaman pemrosesan (bisa diubah sesuai kebutuhan)
    return render_template('processing.html')


# ==========================
#         LOGOUT
# ==========================
@app.route('/logout')
def logout():
    session.clear()
    flash('Anda telah logout.', 'info')
    return redirect(url_for('login'))


# ==========================
#       MAIN PROGRAM
# ==========================
if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
