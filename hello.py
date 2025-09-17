# ==============================================================================
# === 1. KÜTÜPHANELERİ İÇE AKTARMA (IMPORT) =====================================
# ==============================================================================

# Flask kütüphanesinden, projemizde kullanacağımız temel araçları çağırıyoruz.
from flask import Flask, render_template, request, session, redirect, url_for
# Flask: Web uygulamamızın kendisini oluşturmak için gereken ana sınıf.
# render_template: HTML şablon dosyalarımızı ('templates' klasöründekileri) kullanıcıya göstermek için.
# request: Kullanıcının tarayıcısından gelen istekleri (form verileri, URL bilgileri vb.) yönetmek için.
# session: Kullanıcıya özel bilgileri (giriş yapmış mı gibi) bir istekten diğerine taşımak için.
# redirect: Kullanıcıyı bir sayfadan başka bir sayfaya yönlendirmek için.
# url_for: Yönlendirme yapacağımız URL'leri manuel yazmak yerine fonksiyon isimlerinden oluşturmak için.


# ==============================================================================
# === 2. UYGULAMA KURULUMU VE AYARLAR ==========================================
# ==============================================================================

# Flask sınıfını kullanarak web uygulamamızı ('app' isminde) oluşturuyoruz.
app = Flask(__name__)

# Session (oturum) verilerinin güvenli bir şekilde şifrelenmesi için zorunlu olan gizli anahtarı belirliyoruz.
# Bu anahtar olmadan session kullanamayız. Gerçek projelerde bu çok daha karmaşık ve rastgele olmalıdır.
app.secret_key = 'bu-kisim-cok-onemli-ve-gizli-kalmali-12345'


# ==============================================================================
# === 3. SAYFA YOLLARI (ROUTES) VE FONKSİYONLARI ================================
# ==============================================================================

# --- ANA SAYFA ---
# Web sitesinin ana adresine ("/") bir istek geldiğinde bu fonksiyon çalışacak.
@app.route("/")
def hello_world():
    # Kullanıcının session'ında (hafızasında) 'kullanici_adi' diye bir bilgi var mı diye kontrol ediyoruz.
    if 'kullanici_adi' in session:
        # Eğer varsa, bu bilgiyi 'kullanici' değişkenine atıyoruz.
        kullanici = session['kullanici_adi']
        # Giriş yapmış kullanıcıyı ismiyle karşılıyoruz ve ona bir 'Çıkış Yap' linki gösteriyoruz.
        return f"<h1>Hoş geldin, {kullanici}!</h1>" \
               f"<a href='/logout'>Çıkış Yap</a>"
    else:
        # Eğer session'da böyle bir bilgi yoksa, demek ki kullanıcı misafir.
        # Ona genel bir karşılama mesajı ve 'Giriş Yap' linki gösteriyoruz.
        return "<h1>Hoş geldiniz!</h1>" \
               "<p>Giriş yapmak için <a href='/login'>tıklayın</a>.</p>"


# --- KULLANICI PROFİL SAYFASI (DİNAMİK) ---
# "/kullanici/" adresinden sonra gelen herhangi bir metni 'username' adında bir değişken olarak kabul et.
@app.route("/kullanici/<username>")
def show_user_profile(username):
    # 'templates' klasöründeki 'profil.html' şablonunu kullanıcıya göster.
    # Ayrıca, Python'daki 'username' değişkeninin değerini, HTML dosyasının içinde kullanılabilecek 'kisi'
    # adında bir değişkene atayarak şablona gönder.
    return render_template('profil.html', kisi=username)


# --- BLOG GÖNDERİ SAYFASI (SAYI TİPİNDE DİNAMİK) ---
# "/post/" adresinden sonra gelen ifadenin bir tam sayı (integer) olmasını zorunlu kıl.
# Eğer sayı dışında bir şey yazılırsa (örn: /post/abc), Flask otomatik 404 "Not Found" hatası verir.
@app.route("/post/<int:post_id>")
def show_post(post_id):
     # Gelen 'post_id' sayısını kullanarak bir cevap oluştur ve kullanıcıya göster.
     return f"Burası {post_id} numaralı gönderinin sayfası."


# --- GİRİŞ SAYFASI ---
# "/login" adresinin hem sayfayı görüntüleme (GET) hem de form gönderme (POST) isteklerini kabul etmesini sağla.
@app.route('/login', methods=['GET', 'POST'])
def login():
    # Eğer tarayıcıdan gelen isteğin metodu 'POST' ise (yani kullanıcı formdaki butona basmışsa)...
    if request.method == 'POST':
        # Formun içindeki 'kullanici_adi' isimli input'tan gelen veriyi al.
        kullanici_adi_formdan = request.form.get('kullanici_adi')
        # Aldığın bu veriyi, kullanıcının session'ına 'kullanici_adi' anahtarıyla kaydet.
        session['kullanici_adi'] = kullanici_adi_formdan
        # Kullanıcıyı, 'hello_world' fonksiyonunun yönettiği URL'ye (yani ana sayfaya) yönlendir.
        return redirect(url_for('hello_world'))
    
    # Eğer istek 'POST' değilse (yani 'GET' ise), kullanıcı sadece sayfayı ziyaret etmiştir.
    # Ona 'login.html' şablonunu (giriş formunu) göster.
    return render_template('login.html')


# --- ÇIKIŞ İŞLEMİ ---
# "/logout" adresine bir istek geldiğinde bu fonksiyon çalışacak.
@app.route('/logout')
def logout():
    # session sözlüğünden 'kullanici_adi' anahtarını ve ona ait değeri kaldır.
    # 'None' parametresi, eğer böyle bir anahtar yoksa programın hata vermesini engeller.
    session.pop('kullanici_adi', None)
    # Kullanıcıyı tekrar 'hello_world' fonksiyonunun yönettiği URL'ye (ana sayfaya) yönlendir.
    return redirect(url_for('hello_world'))


# ==============================================================================
# === BU PROJEYİ TERMİNALDEN ÇALIŞTIRMA NOTLARI ================================
# ==============================================================================
#
# Projeyi çalıştırmak için terminalde, bu dosyanın olduğu klasörün içindeyken
# aşağıdaki komutlardan birini kullan.
#
# --- 1. Normal Çalıştırma ---
# > python -m flask --app hello run
#
# Parçaların Anlamları:
# python -m flask -> Python'a, kurulu 'flask' modülünü çalıştırmasını söyler.
# --app hello   -> Flask'a, uygulamanın 'hello.py' dosyasında olduğunu belirtir.
# run           -> Geliştirme sunucusunu başlatma emridir.
#
# --- 2. Debug Modunda Çalıştırma (Geliştirme için Tavsiye Edilen) ---
# > python -m flask --app hello run --debug
#
# Ek Parçanın Anlamı:
# --debug         -> Kodu her kaydettiğinde sunucuyu otomatik yeniden başlatır
#                   ve hata olduğunda tarayıcıda detaylı bilgi verir.
#
# --- Sunucuyu Durdurma ---
# Sunucuyu durdurmak için terminalde CTRL + C tuşlarına bas.
#
# ==============================================================================