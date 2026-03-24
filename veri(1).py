import sqlite3#sqlite3 modülünü içe aktarıyorsunuz. Bu modül, SQLite veritabanı işlemlerini yapabilmenizi sağlar.

# Veritabanına bağlantı oluşturma


baglanti = sqlite3.connect('kayit_sistemi.db')
tablo = baglanti.cursor()# cursor nesnesi (tablo olarak adlandırıldı) SQL komutlarını çalıştırmamı sağlar.#sql satırlarına yorum satırı eklenmez."""""

# 'ogrenciler' tablosunun oluşturulması
tablo.execute('''
CREATE TABLE IF NOT EXISTS "ogrenciler" (
    "numara" INTEGER NOT NULL PRIMARY KEY ,
    "soyad" TEXT NOT NULL,
    "isim" TEXT NOT NULL,
    "grade" INTEGER,
    "sinif" TEXT NOT NULL,
    "bolum_id" INTEGER,
    FOREIGN KEY (bolum_id) REFERENCES bolumler(bolum_id)
)
''')

# 'bolumler' tablosunun oluşturulması
tablo.execute('''
CREATE TABLE IF NOT EXISTS "bolumler" (
    "numara" INTEGER NOT NULL PRIMARY KEY ,
    "bolum_ismi" TEXT NOT NULL,
    "sinif" INTEGER NOT NULL
)
''')

# 'dersler' tablosunun oluşturulması
tablo.execute('''
CREATE TABLE IF NOT EXISTS "dersler" (
     "numara" INTEGER NOT NULL ,
    "ders_ismi" TEXT NOT NULL UNIQUE
    
)
''')

# 'notlar' tablosunun oluşturulması
tablo.execute('''
CREATE TABLE IF NOT EXISTS "notlar" (
    "not_id" INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    "numara" INTEGER NOT NULL,
    "ders_ismi" INTEGER NOT NULL,
    "grade" INTEGER NOT NULL,
    FOREIGN KEY("numara") REFERENCES ogrenciler("numara"),
    FOREIGN KEY("ders_ismi") REFERENCES dersler("ders_ismi")
)
''')

baglanti.commit()
baglanti.close()



def ogrenci_ekle(soyad, isim, not_, sinif, bolum_id):
    baglanti = sqlite3.connect('kayit_sistemi.db')
    tablo = baglanti.cursor()
    tablo.execute('''
        INSERT INTO ogrenciler (soyad, isim, not, sinif, bolum_id)
        VALUES (?, ?, ?, ?, ?)
    ''', (soyad, isim, not_, sinif, bolum_id))
    baglanti.commit()
    baglanti.close()

def ogrenci_bolum_ekle(bolum_ismi, sinif,numara):
    baglanti = sqlite3.connect('kayit_sistemi.db')
    tablo = baglanti.cursor()
    tablo.execute('''
        INSERT INTO bolumler (bolum_ismi, sinif,numara)
        VALUES (?, ?,?)
    ''', (bolum_ismi, sinif,numara))
    baglanti.commit()
    baglanti.close()

def ogrenci_sil(numara):
    baglanti = sqlite3.connect('kayit_sistemi.db')
    tablo = baglanti.cursor()
    tablo.execute('''
        DELETE FROM ogrenciler WHERE numara = ?
    ''', (numara,))
    baglanti.commit()
    baglanti.close()

def ogrenci_not_guncelle(numara, ders_ismi, grade):
    baglanti = sqlite3.connect('kayit_sistemi.db')
    tablo = baglanti.cursor()
    tablo.execute('''
        UPDATE notlar
        SET grade = ?
        WHERE numara = ? AND ders_ismi = ?
    ''', (grade, numara, ders_ismi))
    baglanti.commit()
    baglanti.close()





def ogrenci_notlarini_goster():
    # Kullanıcıdan öğrenci numarasını al
    numara = input("Lütfen öğrenci numarasını giriniz: ")

    try:
        # Veritabanına bağlantı oluştur
        baglanti = sqlite3.connect('kayit_sistemi.db')
        tablo = baglanti.cursor()

        # Girilen numaraya ait ders ve not bilgilerini çek
        tablo.execute('''
            SELECT dersler.ders_ismi, notlar.alinan_not
            FROM notlar
            JOIN dersler ON notlar.ders_ismi = dersler.ders_ismi
            WHERE notlar.numara = ?
        ''', (numara,))
        notlar = tablo.fetchall()

        if not notlar:
            print("Bu numarayla kayıtlı öğrenci veya not bilgisi bulunamadı.")
        else:
            print(f"{numara} numaralı öğrencinin notları:")
            for ders, notu in notlar:
                print(f"{ders}: {notu}")

    except sqlite3.Error as e:
        print(f"Veritabanı hatası: {e}")

    finally:
        # Bağlantıyı kapat
        if baglanti:
            baglanti.close()





def ders_ekle_ogrenciye(numara, ders_ismi):
    try:
        # Veritabanına bağlantı oluştur
        baglanti = sqlite3.connect('kayit_sistemi.db')
        tablo = baglanti.cursor()

        # Öncelikle girilen ders veritabanında var mı kontrol et, yoksa ekle
        tablo.execute("SELECT ders_ismi FROM dersler WHERE ders_ismi = ?", (ders_ismi,))
        ders = tablo.fetchone()

        if ders is None:
            # Ders yoksa ekle
            tablo.execute("INSERT INTO dersler (ders_ismi) VALUES (?)", (ders_ismi,))
            baglanti.commit()

            ders_ismi = tablo.lastrowid
        else:
            ders_ismi= ders[0]

        # Öğrenci var mı kontrol et
        tablo.execute("SELECT numara FROM ogrenciler WHERE numara = ?", (numara,))
        ogrenci = tablo.fetchone()

        if ogrenci is None:
            print("Böyle bir öğrenci bulunamadı.")
        else:
            # Ders ve öğrenci ilişkisini 'notlar' tablosuna ekle
            tablo.execute("INSERT INTO notlar (numara, ders_ismi, alinan_not) VALUES (?, ?, ?)", (numara, ders_ismi, 0))
            baglanti.commit()
            print(f"{numara} numaralı öğrenciye {ders_ismi} dersi başarıyla eklendi.")

    except sqlite3.Error as e:
        print(f"Veritabanı hatası: {e}")

    finally:
        # Bağlantıyı kapat
        if baglanti:
            baglanti.close()





def ogrenci_dersleri_goster(numara):
    baglanti = sqlite3.connect('kayit_sistemi.db')
    tablo = baglanti.cursor()
    tablo.execute('''
        SELECT dersler.ders_ismi
        FROM notlar
        JOIN dersler ON notlar.ders_ismi = dersler.ders_ismi
        WHERE notlar.numara = ?
    ''', (numara,))
    dersler = [ders[0] for ders in tablo.fetchall()]
    baglanti.close()
    if dersler:
        return dersler
    else:
        return f"Öğrenci numarası {numara} için kayıtlı ders bulunamadı."




