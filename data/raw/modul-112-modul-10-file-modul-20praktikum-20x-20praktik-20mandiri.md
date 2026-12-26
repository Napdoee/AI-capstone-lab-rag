---
source: moodle-prac.labsi.web.id/course-112/modul-10-file-Modul_20Praktikum_20X_20Praktik_20Mandiri.pdf
type: modul
course_id: 112
title: modul-10-file-Modul_20Praktikum_20X_20Praktik_20Mandiri
pages: 19
---

# modul-10-file-Modul_20Praktikum_20X_20Praktik_20Mandiri

<!-- page 1 -->
148 | H a l a m a n 
MODUL 10 
MODEL DEPLOYMENT DENGAN STREAMLIT 
 
10.1 Deskripsi Praktikum 
Praktikum ini membahas tahap akhir dalam siklus data mining, yaitu deployment dimana model 
yang telah dilatih diintegrasikan ke dalam aplikasi web interaktif sehingga dapat digunakan oleh 
pengguna tanpa perlu menjalankan notebook. Mahasiswa akan menyimpan model menggunakan 
serialisasi (joblib), membangun aplikasi menggunakan Streamlit yang memuat model dan 
melakukan inferensi dari input pengguna, menambahkan validasi input, penanganan error, dan 
visualisasi, kemudian mengunggah proyek ke GitHub dan men-deploy-nya ke Streamlit 
Community Cloud sehingga dapat diakses melalui sebuah URL. Praktikum menggunakan model 
regresi linear berganda untuk memprediksi IPK akhir mahasiswa berdasarkan IP semester 1 
sampai 3 yang telah dibangun pada praktikum V tentang regresi. 
10.2 Syarat Kompetensi 
1. Kemampuan dasar pemrograman Python, termasuk fungsi, percabangan (if-else), 
penanganan error (try-except), dan penggunaan import. 
2. Kemampuan membangun, melatih, dan menggunakan model dengan Scikit-learn (fit dan 
predict) serta mengevaluasi model. 
3. Kemampuan membuat DataFrame pandas dari dictionary dengan nama kolom yang sesuai. 
4. Pemahaman preprocessing (scaling) dan data leakage, termasuk bahwa scaler dilatih 
hanya pada data latih. 
5. Memiliki akun GitHub dan memahami konsep dasar repository, commit, dan push; serta 
mampu menggunakan Google Colab. 
10.3 Tujuan Praktikum 
1. Mahasiswa mampu menjelaskan konsep deployment model dan perbedaan tahap pelatihan 
(training) dan inferensi. 
2. Mahasiswa mampu menyimpan (serialisasi) dan memuat kembali model menggunakan 
joblib atau pickle. 
3. Mahasiswa mampu membangun aplikasi Streamlit yang memuat model, menerima input 
pengguna, dan menampilkan hasil prediksi. 
4. Mahasiswa mampu menambahkan validasi input, penanganan error, caching model, dan 
visualisasi pada aplikasi. 
5. Mahasiswa mampu menyusun repository GitHub yang berisi aplikasi, model, dan 
requirements.txt. 
6. Mahasiswa mampu men-deploy aplikasi ke Streamlit Community Cloud serta menguji dan 
memperbaruinya.

<!-- page 2 -->
149 | H a l a m a n 
10.4 Dasar Teori 
a. Deployment Model 
Deployment adalah tahap menempatkan model data mining ke dalam operasional sesungguhnya 
setelah melalui tahap pengembangan (development) agar hasilnya dapat dimanfaatkan oleh 
pengguna. Tahap ini merupakan tahap terakhir dalam CRISP-DM. Model yang hanya berada di 
dalam notebook tidak dapat digunakan oleh pengguna non-teknis. Praktikum ini dibagi menjadi 
dua tahap: (1) pelatihan (training), yaitu membangun dan mengevaluasi model dari data historis 
(dataset) yang dilakukan sekali atau berkala, dan (2) inferensi (inference), yaitu penggunaan 
model yang telah dilatih untuk memprediksi data baru yang dilakukan setiap kali pengguna 
meminta prediksi. Pada praktikum ini tahap pelatihan dilakukan di Google Colab, sedangkan 
inferensi dilakukan melalui aplikasi web. 
b. Serialisasi Model: joblib dan pickle 
Serialisasi (serialization) adalah proses mengubah objek Python, misalnya model hasil pelatihan, 
menjadi file yang dapat disimpan dan dimuat kembali tanpa melatih ulang model. Dua pustaka 
yang umum digunakan adalah sebagai berikut. 
Aspek 
pickle 
joblib 
Asal 
Pustaka standar Python. 
Pustaka tambahan; digunakan dan 
direkomendasikan pada 
dokumentasi Scikit-learn. 
Fungsi 
pickle.dump(objek, file) dan 
pickle.load(file). 
joblib.dump(objek, 'nama.pkl') dan 
joblib.load('nama.pkl'). 
Kelebihan 
Tersedia tanpa instalasi dan dapat 
menyimpan hampir semua objek 
Python. 
Lebih efisien untuk objek yang 
memuat array NumPy berukuran 
besar, seperti model Scikit-learn. 
Ekstensi umum 
.pkl atau .pickle 
.pkl atau .joblib 
 
Terdapat tiga hal penting yang perlu diperhatikan. Pertama, pasangan penyimpan dan pemuat 
harus sesuai: file yang dibuat dengan joblib.dump harus dimuat dengan joblib.load, dan file yang 
dibuat dengan pickle.dump harus dimuat dengan pickle.load; file joblib yang dimuat dengan 
pickle.load menghasilkan error (UnpicklingError). Kedua, versi library harus sama: model yang 
disimpan menggunakan suatu versi Scikit-learn sebaiknya dimuat menggunakan versi yang sama 
karena struktur internal kelas dapat berubah antarversi. Ketiga, aspek keamanan: file pickle atau 
joblib dapat mengeksekusi kode saat dimuat sehingga jangan memuat file dari sumber yang tidak 
dipercaya. 
c. Pipeline Preprocessing dan Inferensi 
Data yang diberikan kepada model saat inferensi harus melalui praproses yang sama dengan 
data latih, serta memiliki kolom, urutan kolom, dan tipe data yang sama. Perbedaan proses antara 
pelatihan dan inferensi disebut training-serving skew dan menyebabkan prediksi yang salah tanpa 
pesan error. Cara yang aman adalah menggabungkan preprocessing dan model dalam satu

<!-- page 3 -->
150 | H a l a m a n 
objek pipeline (sklearn.pipeline.Pipeline atau make_pipeline), kemudian menyimpan pipeline 
tersebut sebagai satu file. Dengan demikian aplikasi cukup memanggil predict() pada data 
mentah dan praproses (misalnya scaling) dijalankan secara otomatis menggunakan parameter 
yang dipelajari saat pelatihan. Pada Scikit-learn, data input sebaiknya berupa DataFrame dengan 
nama kolom yang sama dengan data latih. 
d. Streamlit 
Streamlit adalah framework open source berbasis Python untuk membuat aplikasi web berbasis 
data tanpa perlu menulis HTML, CSS, atau JavaScript. Aplikasi ditulis sebagai skrip Python dan 
dijalankan dengan perintah streamlit run nama_file.py. Konsep penting pada Streamlit adalah 
setiap interaksi pengguna (misalnya mengubah nilai input atau menekan tombol) menyebabkan 
seluruh skrip dijalankan ulang dari atas (rerun). Beberapa elemen yang digunakan pada 
praktikum ini adalah sebagai berikut. 
Elemen 
Fungsi 
st.set_page_config() 
Mengatur judul tab, ikon, dan layout halaman; 
harus menjadi perintah Streamlit pertama pada 
skrip. 
st.title(), st.subheader(), st.write(), 
st.caption() 
Menampilkan judul, subjudul, teks, dan 
keterangan. 
st.number_input(label, min_value, 
max_value, value, step) 
Widget input angka dengan batas minimum dan 
maksimum. 
st.button(label) 
Tombol yang bernilai True pada rerun setelah 
tombol ditekan. 
st.success(), st.warning(), st.error() 
Menampilkan pesan berhasil, peringatan, dan 
kesalahan. 
st.metric(label, value) 
Menampilkan nilai utama (misalnya hasil prediksi) 
secara menonjol. 
st.bar_chart(data) 
Menampilkan grafik batang dari DataFrame. 
st.cache_resource 
Dekorator untuk menyimpan objek sumber daya 
seperti model agar hanya dimuat sekali dan 
digunakan bersama pada seluruh rerun dan sesi. 
st.stop() 
Menghentikan eksekusi skrip pada titik tersebut, 
misalnya ketika model gagal dimuat. 
 
Elemen lain yang tersedia di streamlit dapat diakses melalui halaman dokumentasi streamlit. 
e. Validasi Input dan Penanganan Error 
Aplikasi yang digunakan oleh pihak lain harus mampu menangani input yang tidak wajar. Validasi 
input dilakukan pada beberapa lapisan, yaitu: (1) pembatasan pada widget, misalnya min_value 
dan max_value pada number_input; (2) aturan validasi tambahan, misalnya menolak seluruh nilai 
nol; (3) peringatan ketika input berada di luar rentang data latih karena model regresi dapat

<!-- page 4 -->
151 | H a l a m a n 
memberikan prediksi yang tidak reliable di luar rentang tersebut (ekstrapolasi); dan (4) pasca-
proses hasil, misalnya membatasi IPK pada rentang 0 sampai 4. Penanganan error menggunakan 
try-except bertujuan agar kegagalan, seperti file model tidak ditemukan atau prediksi gagal, 
ditampilkan sebagai pesan yang jelas kepada pengguna (st.error) dan bukan sebagai halaman 
error teknis. 
f. Struktur Repository dan Dependensi 
Streamlit Community Cloud menjalankan aplikasi langsung dari repository GitHub sehingga 
seluruh file yang dibutuhkan aplikasi harus berada di repository. Struktur minimal proyek pada 
praktikum ini adalah sebagai berikut. 
File 
Fungsi 
ipk_app.py 
Kode aplikasi Streamlit. 
model_ipk_pipeline.pkl 
Model hasil serialisasi yang dimuat oleh aplikasi. 
requirements.txt 
Daftar library Python yang harus ter-install pada server 
beserta versinya. Tanpa file ini, lingkungan aplikasi hanya 
berisi Streamlit dan dependensinya. 
README.md (opsional) 
Deskripsi proyek, cara menjalankan, dan keterangan 
model. 
 
Nama paket pada requirements.txt adalah nama paket pip, bukan nama import (misalnya scikit-
learn untuk import sklearn). Library bawaan Python tidak perlu dituliskan. Versi paket yang 
digunakan saat pelatihan, terutama scikit-learn, sebaiknya ditentukan secara eksplisit (misalnya 
scikit-learn==1.6.1) agar sama dengan versi saat model disimpan. Server Community Cloud 
berbasis Linux sehingga nama file bersifat case-sensitive. 
g. Git dan GitHub 
Git adalah sistem kontrol versi, sedangkan GitHub adalah layanan hosting repository Git. Alur 
kerja dasarnya adalah membuat repository, menambahkan file (git add), menyimpan perubahan 
sebagai commit (git commit), dan mengirimkannya ke GitHub (git push). File dapat juga diunggah 
langsung melalui antarmuka web GitHub (Add file, kemudian Upload files). Batas ukuran file pada 
GitHub adalah 25 MB untuk unggahan melalui browser dan 100 MB untuk push melalui Git, 
sehingga model berukuran besar memerlukan penyimpanan lain. 
h. Streamlit Community Cloud 
Streamlit Community Cloud (share.streamlit.io) adalah layanan gratis dari Streamlit untuk men-
deploy aplikasi Streamlit langsung dari repository GitHub. Pengguna masuk menggunakan akun 
GitHub, memilih repository, branch, dan file utama aplikasi, kemudian layanan meng-install 
dependensi dan menjalankan aplikasi pada sebuah URL publik berakhiran streamlit.app. Setiap 
perubahan yang di-push ke branch yang di-deploy akan diikuti dengan perubahan pada aplikasi 
secara otomatis. Perubahan pada requirements.txt memicu pemasangan ulang dependensi. 
Aplikasi yang tidak diakses dalam waktu tertentu (menurut dokumentasi saat ini sekitar 12 jam)

<!-- page 5 -->
152 | H a l a m a n 
akan masuk ke mode tidur dan dapat dibangunkan kembali oleh pengunjung dengan menekan 
tombol yang tersedia. 
10.5 Tahapan Praktikum 
Kasus: Aplikasi Prediksi IPK Akhir Mahasiswa 
Pada praktikum ini model regresi linear berganda yang memprediksi IPK akhir (IPK_Akhir) 
berdasarkan IP semester 1 sampai 3 (IPS1, IPS2, dan IPS3) dijadikan aplikasi web. Dataset yang 
digunakan adalah dataset_alumni_2.csv, yaitu dataset yang sama dengan praktikum regresi. Alur 
kerja yang dilakukan ditunjukkan pada gambar berikut. 
 
Gambar 10.1 Alur Deployment Model Menjadi Aplikasi Web 
Struktur proyek yang akan dibangun adalah sebagai berikut. 
File 
Dibuat pada 
Tahap 
Keterangan 
model_ipk.pkl 
A 
Model regresi linear hasil serialisasi. 
model_ipk_pipeline.pkl 
C 
Pipeline (StandardScaler dan LinearRegression) 
hasil serialisasi. 
ipk_app.py 
B dan C 
Kode aplikasi Streamlit. 
requirements.txt 
D 
Daftar dependensi untuk deployment. 
 
A. Serialisasi Model di Google Colab 
1. Mengunggah Dataset 
Buat notebook baru pada Google Colab, kemudian unggah dataset_alumni_2.csv menggunakan 
files.upload(). 
import pandas as pd 
from google.colab import files 
  
uploaded = files.upload() 
 
Latih, evaluasi, 
dan simpan model 
dengan google 
colab
File model 
(model_ipk_pi
peline.pkl) 
dibuat
Membuat 
Repository 
GitHub : 
ipk_app.py, 
requirements.
txt, file model.
Deploy 
repository ke 
Streamlit 
Community 
Cloud
Pengguna 
mengakses 
aplikasi 
melalui 
Browser

<!-- page 6 -->
153 | H a l a m a n 
2. Melatih, Mengevaluasi, dan Menyimpan Model 
Latih model regresi linear berganda, evaluasi pada data uji, lalu simpan model ke file 
model_ipk.pkl menggunakan joblib.dump(). Hasil evaluasi sama dengan hasil pada praktikum 
regresi. 
import pandas as pd 
import joblib 
  
from sklearn.model_selection import train_test_split 
from sklearn.linear_model import LinearRegression 
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score 
  
# 1. Membaca data 
df = pd.read_csv("dataset_alumni_2.csv") 
  
# 2. Menentukan fitur dan target 
fitur = ["IPS1", "IPS2", "IPS3"] 
X = df[fitur] 
y = df["IPK_Akhir"] 
  
# 3. Membagi data latih dan data uji 
X_train, X_test, y_train, y_test = train_test_split( 
    X, y, test_size=0.2, random_state=42 
) 
  
# 4. Membuat dan melatih model 
model = LinearRegression() 
model.fit(X_train, y_train) 
  
# 5. Evaluasi pada data uji 
prediksi_test = model.predict(X_test) 
mae = mean_absolute_error(y_test, prediksi_test) 
mse = mean_squared_error(y_test, prediksi_test) 
rmse = mse ** 0.5 
r2 = r2_score(y_test, prediksi_test) 
  
print("MAE :", round(mae, 4)) 
print("RMSE:", round(rmse, 4)) 
print("R2  :", round(r2, 4)) 
  
# 6. Simpan model untuk digunakan aplikasi 
joblib.dump(model, "model_ipk.pkl") 
print("Model berhasil disimpan sebagai model_ipk.pkl")

<!-- page 7 -->
154 | H a l a m a n 
Contoh hasil: 
 
3. Memeriksa Model yang Tersimpan (Tambahan) 
Sebelum digunakan pada aplikasi, pastikan file model dapat dimuat kembali dan menghasilkan 
prediksi. File model dimuat menggunakan joblib.load() karena file dibuat dengan joblib.dump(). 
# Memuat kembali model 
model_muat = joblib.load("model_ipk.pkl") 
  
data_baru = pd.DataFrame({"IPS1": [3.0], "IPS2": [3.0], "IPS3": [3.0]}) 
print("Prediksi contoh:", model_muat.predict(data_baru)) 
 
Contoh hasil: 
 
4. Mengunduh File Model dan Mencatat Versi Library (Tambahan) 
File yang tersimpan di Colab bersifat sementara. Unduh file model ke komputer anda, lalu catat 
versi library yang digunakan karena versi tersebut akan dituliskan pada requirements.txt. 
import sklearn, joblib 
from google.colab import files 
  
files.download("model_ipk.pkl") 
  
print("scikit-learn:", sklearn.__version__) 
print("pandas      :", pd.__version__) 
print("joblib      :", joblib.__version__) 
 
Contoh hasil (versi pada Colab anda dapat berbeda):

<!-- page 8 -->
155 | H a l a m a n 
B. Membangun Aplikasi Streamlit Dasar 
1. Menyiapkan Folder Proyek 
Buat folder proyek di komputer (misalnya prediksi-ipk), salin file model_ipk.pkl hasil unduhan ke 
dalam folder tersebut, lalu install library yang dibutuhkan melalui terminal atau command prompt.  
pip install streamlit pandas scikit-learn joblib 
Library yang anda install menyesuaikan dengan library yang belum ter-install di perangkat anda.  
2. Menulis Kode Aplikasi 
Buat file ipk_app.py menggunakan editor kode (vscode, jupyter notebook, dst) dan tuliskan kode 
berikut. Aplikasi memuat model, menerima tiga input IP semester, dan menampilkan hasil prediksi 
ketika tombol ditekan. Nama file model dan fungsi untuk memuat model (joblib.load) harus sesuai 
dengan library yang digunakan pada saat menyimpan model. 
import streamlit as st 
import pandas as pd 
import joblib 
  
# Memuat model 
model = joblib.load('model_ipk.pkl') 
  
# Konfigurasi halaman 
st.set_page_config( 
    page_title="Prediksi IPK Kelulusan", 
    page_icon=" ", 
    layout="centered" 
) 
  
st.title("  Prediksi IPK Kelulusan") 
st.write( 
    "Masukkan informasi akademik mahasiswa " 
    "untuk memperoleh hasil prediksi." 
) 
  
# Input pengguna 
ipk1 = st.number_input("IPK Semester 1", 0.0, 4.0, 3.0) 
ipk2 = st.number_input("IPK Semester 2", 0.0, 4.0, 3.0) 
ipk3 = st.number_input("IPK Semester 3", 0.0, 4.0, 3.0) 
  
# Tombol prediksi 
if st.button("Prediksi Kelulusan"): 
  
    data = pd.DataFrame([{ 
        "IPS1": ipk1, 
        "IPS2": ipk2, 
        "IPS3": ipk3, 
    }]) 
  
    hasil = model.predict(data) 
    st.subheader("Hasil Prediksi") 
  
    st.success(f"Prediksi: {round(hasil[0],2)}")

<!-- page 9 -->
156 | H a l a m a n 
3. Penjelasan Kode 
Bagian Kode 
Penjelasan 
joblib.load('model_ipk.pkl') 
Memuat model dari file hasil serialisasi. Pada setiap 
rerun, perintah ini dijalankan kembali. 
st.set_page_config(...) 
Mengatur judul tab (page_title), ikon (page_icon), dan 
layout halaman. 
st.title(), st.write() 
Menampilkan judul dan petunjuk penggunaan. 
st.number_input(label, 0.0, 4.0, 3.0) Membuat input angka dengan nilai minimum 0,0, 
maksimum 4,0, dan nilai awal (default) 3,0. 
if st.button(...) 
Blok di dalamnya hanya dijalankan pada rerun setelah 
tombol ditekan. 
pd.DataFrame([{...}]) 
Membentuk DataFrame satu baris dengan nama kolom 
IPS1, IPS2, dan IPS3 yang sama dengan data latih. 
model.predict(data) 
Inferensi: menghasilkan array prediksi; hasil[0] adalah 
prediksi untuk baris pertama. 
st.success(...) 
Menampilkan hasil prediksi yang dibulatkan dua angka 
di belakang koma. 
 
4. Menjalankan dan Menguji Aplikasi Secara Lokal 
Jalankan aplikasi dari terminal atau command prompt pada folder proyek. Streamlit akan 
membuka aplikasi pada browser (biasanya di alamat http://localhost:8501). Hentikan aplikasi 
dengan menekan Ctrl+C pada terminal. 
 
Contoh hasil :

<!-- page 10 -->
157 | H a l a m a n 
 
Uji aplikasi dengan beberapa kombinasi input, kemudian tekan tombol Prediksi Kelulusan. Hasil 
pengujian aplikasi dasar adalah sebagai berikut. 
IPS1 
IPS2 
IPS3 
Hasil yang Ditampilkan 
Keterangan 
3,0 
3,0 
3,0 
Prediksi: 2.89 
Nilai awal; hasil lebih rendah dari 
3,0. 
3,5 
3,4 
3,6 
Prediksi: 3.6 
Masih dalam rentang data latih. 
2,0 
2,0 
2,0 
Prediksi: 1.78 
Di luar rentang data latih (2,4 
sampai 3,8). 
4,0 
3,0 
4,0 
Prediksi: 4.1 
Hasil prediksi melebih batas nilai 
IPK maksimum 4.0. 
0,0 
0,0 
0,0 
Prediksi: -0.44 
IPK negatif: tidak wajar. 
 
Aplikasi dasar sudah berfungsi, tetapi hasilnya memperlihatkan beberapa kekurangan, yaitu: (1) 
prediksi untuk input di luar rentang data latih tidak reliable, bahkan dapat berupa IPK negatif atau 
lebih dari 4,0; (2) tidak ada penanganan apabila file model tidak ditemukan atau prediksi gagal 
sehingga pengguna melihat halaman error teknis; (3) model dimuat ulang pada setiap interaksi; 
dan (4) tidak ada visualisasi. Kelemahan-kelemahan tersebut diperbaiki pada tahap berikut.

<!-- page 11 -->
158 | H a l a m a n 
C. Pengembangan Aplikasi: Pipeline, Validasi, Error Handling, dan Visualisasi 
1. Menyimpan Model sebagai Pipeline (Google Colab) 
Kembali ke notebook Colab, lalu gabungkan scaling dan model regresi dalam satu pipeline 
sehingga preprocessing ikut tersimpan bersama model. Pada kasus ini scaling tidak mengubah 
hasil regresi linear (nilai evaluasi sama dengan sebelumnya), tetapi pendekatan ini penting karena 
Ketika menggunakan pemodelan lain (misalnya kNN atau SVM) scaling memengaruhi hasil dan 
harus identik pada saat inferensi. 
from sklearn.pipeline import make_pipeline 
from sklearn.preprocessing import StandardScaler 
from google.colab import files 
  
# Pipeline: scaling + regresi linear (scaler dilatih hanya pada data 
latih) 
pipeline = make_pipeline(StandardScaler(), LinearRegression()) 
pipeline.fit(X_train, y_train) 
  
# Evaluasi pada data uji 
prediksi_pipe = pipeline.predict(X_test) 
print("MAE :", round(mean_absolute_error(y_test, prediksi_pipe), 4)) 
print("RMSE:", round(mean_squared_error(y_test, prediksi_pipe) ** 0.5, 
4)) 
print("R2  :", round(r2_score(y_test, prediksi_pipe), 4)) 
  
# Simpan dan unduh pipeline 
joblib.dump(pipeline, "model_ipk_pipeline.pkl") 
files.download("model_ipk_pipeline.pkl") 
 
Contoh hasil: 
 
Simpan file model_ipk_pipeline.pkl pada folder proyek di komputer anda. 
 
2. Kode Aplikasi Lengkap 
Ganti isi ipk_app.py dengan kode berikut. 
import joblib 
import pandas as pd 
import streamlit as st 
  
# Konfigurasi halaman (harus menjadi perintah Streamlit pertama) 
st.set_page_config(

<!-- page 12 -->
159 | H a l a m a n 
    page_title="Prediksi IPK Kelulusan", 
    page_icon=" ", 
    layout="centered" 
) 
  
# Konstanta aplikasi 
MODEL_PATH = "model_ipk_pipeline.pkl" 
FITUR = ["IPS1", "IPS2", "IPS3"] 
RENTANG_LATIH = { 
    "IPS1": (2.40, 3.80), 
    "IPS2": (2.60, 3.70), 
    "IPS3": (2.70, 3.75), 
} 
  
@st.cache_resource 
def muat_model(path): 
    """Memuat model sekali saja dan menyimpannya di cache.""" 
    return joblib.load(path) 
  
def predikat_ipk(ipk): 
    """Mengelompokkan IPK ke dalam predikat kelulusan.""" 
    if ipk <= 2.25: 
        return "Kurang" 
    elif ipk <= 2.75: 
        return "Cukup" 
    elif ipk <= 3.00: 
        return "Memuaskan" 
    elif ipk <= 3.50: 
        return "Sangat Memuaskan" 
    return "Pujian" 
  
  
# Memuat model dengan penanganan error 
try: 
    model = muat_model(MODEL_PATH) 
except FileNotFoundError: 
    st.error( 
        f"File model '{MODEL_PATH}' tidak ditemukan. " 
        "Pastikan file berada satu folder dengan aplikasi." 
    ) 
    st.stop() 
except Exception as e: 
    st.error(f"Model gagal dimuat: {e}") 
    st.stop() 
  
# Tampilan utama 
st.title("  Prediksi IPK Kelulusan") 
st.write( 
    "Masukkan IP semester 1 sampai 3 mahasiswa " 
    "untuk memperoleh prediksi IPK akhir." 
)

<!-- page 13 -->
160 | H a l a m a n 
  
# Input pengguna 
ipk1 = st.number_input("IP Semester 1", 0.0, 4.0, 3.0, step=0.01) 
ipk2 = st.number_input("IP Semester 2", 0.0, 4.0, 3.0, step=0.01) 
ipk3 = st.number_input("IP Semester 3", 0.0, 4.0, 3.0, step=0.01) 
  
# Tombol prediksi 
if st.button("Prediksi IPK Akhir"): 
  
    nilai = {"IPS1": ipk1, "IPS2": ipk2, "IPS3": ipk3} 
  
    # Validasi input 
    if all(v == 0 for v in nilai.values()): 
        st.error("Seluruh IP bernilai 0. Isi IP semester dengan nilai 
yang sebenarnya.") 
    else: 
        luar = [ 
            f for f, (bawah, atas) in RENTANG_LATIH.items() 
            if not bawah <= nilai[f] <= atas 
        ] 
        if luar: 
            st.warning( 
                "Nilai " + ", ".join(luar) + " berada di luar rentang 
data latih " 
                "(IPS1: 2,40-3,80; IPS2: 2,60-3,70; IPS3: 2,70-3,75). " 
                "Prediksi kurang reliable." 
            ) 
  
        # Inferensi 
        try: 
            data = pd.DataFrame([nilai], columns=FITUR) 
            hasil = float(model.predict(data)[0]) 
        except Exception as e: 
            st.error(f"Prediksi gagal dilakukan: {e}") 
        else: 
            hasil = min(max(hasil, 0.0), 4.0)  # Membuat IPK prediksi 
berada pada rentang 0-4 
  
            st.subheader("Hasil Prediksi") 
            st.metric("Prediksi IPK Akhir", f"{hasil:.2f}") 
            st.success(f"Predikat kelulusan: {predikat_ipk(hasil)}") 
  
            # Visualisasi 
            grafik = pd.DataFrame( 
                {"Nilai": [ipk1, ipk2, ipk3, hasil]}, 
                index=["IP Sem 1", "IP Sem 2", "IP Sem 3", "Prediksi 
IPK"], 
            ) 
            st.bar_chart(grafik) 
st.caption( 
    "Hasil merupakan estimasi model berdasarkan pola pada data latih, "

<!-- page 14 -->
161 | H a l a m a n 
    "bukan jaminan menjadi IPK akhir mahasiswa." 
) 
 
Jalankan kembali (rerun) aplikasi ipk_app.py melalui browser. 
 
3. Penjelasan Kode 
Bagian Kode 
Tujuan 
Konsep 
@st.cache_resource pada 
muat_model() 
Model dimuat sekali dan digunakan 
bersama pada seluruh rerun. 
Caching 
try-except 
FileNotFoundError, st.stop() 
Menampilkan pesan yang jelas apabila file 
model tidak ada atau gagal dimuat, lalu 
menghentikan aplikasi. 
Error handling 
number_input(..., 0.0, 4.0, 
3.0, step=0.01) 
Membatasi input pada rentang 0 sampai 4 
dengan kenaikan 0,01. 
Validasi pada 
widget 
all(v == 0 ...) dan st.error() 
Menolak input ketika seluruh IP bernilai 0. 
Validasi aturan 
RENTANG_LATIH dan 
st.warning() 
Memberi peringatan apabila input di luar 
rentang data latih karena prediksi kurang 
andal. 
Validasi 
ekstrapolasi 
pd.DataFrame([nilai], 
columns=FITUR) 
Memastikan nama dan urutan kolom sama 
dengan data latih. 
Preprocessing/ 
inferensi 
try-except-else di sekitar 
model.predict() 
Menangkap kegagalan prediksi dan 
menampilkan pesan; hasil hanya diproses 
jika berhasil. 
Error handling 
min(max(hasil, 0.0), 4.0) 
Membatasi hasil prediksi pada rentang IPK 
yang mungkin (0 sampai 4). 
Penanganan 
hasil prediksi 
predikat_ipk() 
Mengelompokkan IPK ke dalam predikat 
kelulusan (sama dengan diskritisasi pada 
praktikum transformasi data). 
Interpretasi 
hasil 
st.metric(), st.success(), 
st.bar_chart() 
Menampilkan prediksi, predikat, dan grafik 
batang IP semester beserta prediksi IPK. 
Visualisasi

<!-- page 15 -->
162 | H a l a m a n 
Contoh hasil :

<!-- page 16 -->
163 | H a l a m a n 
4. Menguji Aplikasi Lengkap 
Jalankan kembali aplikasi dengan streamlit run ipk_app.py, lalu uji skenario berikut dan 
bandingkan dengan hasil yang diharapkan. 
Skenario 
Input (IPS1, IPS2, IPS3) Hasil yang Diharapkan 
Normal 
3,0; 3,0; 3,0 
Prediksi IPK Akhir 2.89, predikat Memuaskan, 
grafik batang tampil, tanpa peringatan. 
Normal 
3,5; 3,4; 3,6 
Prediksi IPK Akhir 3.60, predikat Pujian. 
Di luar rentang 
latih 
2,0; 2,0; 2,0 
Peringatan untuk IPS1, IPS2, dan IPS3; 
prediksi 1.78 dengan predikat Kurang. 
Di luar rentang 
latih 
4,0; 3,0; 4,0 
Peringatan; nilai prediksi dibatasi pada batas 
nilai IP maksimal 4.00 (nilai prediksi asli 4,10) 
dengan predikat Pujian. 
Tidak valid 
0,0; 0,0; 0,0 
Pesan error bahwa seluruh IP bernilai 0; tidak 
ada prediksi. 
Model tidak 
ditemukan 
Ganti nama file model 
sementara 
Pesan error bahwa file model tidak ditemukan; 
aplikasi berhenti tanpa halaman error teknis. 
 
D. Mengunggah Proyek ke GitHub 
1. Menyiapkan requirements.txt 
Buat file requirements.txt pada folder proyek yang berisi library yang dibutuhkan aplikasi. 
Samakan versi scikit-learn dengan versi yang tercatat pada Colab (langkah A.4); angka versi 
pada contoh di bawah hanyalah ilustrasi. 
streamlit 
pandas 
scikit-learn==1.6.1 
joblib 
 
Sesuaikan versi scikit-learn pada Colab atau notebook anda. Library bawaan Python tidak perlu 
dituliskan, dan numpy akan terpasang otomatis sebagai dependensi pandas dan scikit-learn. 
Struktur folder akhir proyek adalah sebagai berikut. 
prediksi-ipk/ 
├── ipk_app.py 
├── model_ipk_pipeline.pkl 
├── requirements.txt 
└── README.md   (opsional) 
2. Membuat Repository di GitHub 
• Masuk ke github.com, klik tombol New repository (atau tanda + di pojok kanan atas, lalu 
New repository).

<!-- page 17 -->
164 | H a l a m a n 
• Isi Repository name (misalnya prediksi-ipk) dan pilih Public agar mudah dihubungkan ke 
Streamlit Community Cloud. 
• Centang Add a README file (opsional), lalu klik Create repository. 
3. Mengunggah File ke Repository 
Terdapat dua cara untuk mengunggah file ke repository. Cara pertama (melalui web) lebih mudah 
untuk pemula. 
Cara 1 (melalui web): buka repository, klik Add file, lalu Upload files; drag file ipk_app.py, 
model_ipk_pipeline.pkl, dan requirements.txt ke halaman tersebut, tuliskan pesan commit 
(misalnya "Tambah aplikasi prediksi IPK"), kemudian klik Commit changes. 
Cara 2 (melalui Git): jalankan perintah berikut pada terminal di dalam folder proyek. Ganti nama 
pengguna dan nama repository sesuai akun anda. 
git init 
git add ipk_app.py model_ipk_pipeline.pkl requirements.txt 
git commit -m "Tambah aplikasi prediksi IPK" 
git branch -M main 
git remote add origin https://github.com/<nama-pengguna>/prediksi-
ipk.git 
git push -u origin main 
Setelah berhasil, muat ulang halaman repository dan pastikan ketiga file tampil pada branch main. 
Contoh hasil repository di halaman github:

<!-- page 18 -->
165 | H a l a m a n 
E. Deploy ke Streamlit Community Cloud 
Lakukan langkah-langkah berikut (tampilan antarmuka dapat berubah sewaktu-waktu sehingga 
dokumentasi resmi Streamlit tetap menjadi rujukan utama). 
1. Buka share.streamlit.io, kemudian masuk menggunakan akun GitHub dan berikan izin 
akses yang diminta. 
2. Pada workspace, klik Create app di pojok kanan atas kemudian pilih opsi Deploy a public 
app from GitHub. 
3. Isi Repository (misalnya nama-pengguna/prediksi-ipk), Branch (main), dan Main file path 
(ipk_app.py). 
4. Opsional: pada kolom App URL, tentukan subdomain yang mudah diingat sehingga alamat 
aplikasi menjadi https://<subdomain>.streamlit.app. 
5. Klik Advanced settings, lalu pilih versi Python yang sama dengan yang anda gunakan saat 
pengembangan (Colab atau lingkungan lokal), kemudian klik Save. 
Catatan : anda bisa mengecek versi python google colab dengan menjalankan perintah 
!python --version 
6. Klik Deploy. Tunggu proses instalasi dependensi dan aplikasi berhasil di-deploy. Log proses 
ditampilkan pada sisi kanan halaman dan dapat dibaca oleh pemilik repository. 
7. Setelah aplikasi tampil, salin URL aplikasi (berakhiran streamlit.app) untuk dikumpulkan.

<!-- page 19 -->
Contoh hasil aplikasi web yang berhasil di-deploy ke Streamlit Community Cloud
