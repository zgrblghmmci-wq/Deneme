import streamlit as st
import random
import time

# Sayfa ayarları
st.set_page_config(page_title="Tarot Falım", page_icon="🔮", layout="centered")

# Mobil uyumlu görünüm için özel CSS dokunuşları
st.markdown("""
    <style>
    .stButton>button {
        height: 3.2em;
        font-size: 18px;
        font-weight: bold;
        border-radius: 12px;
    }
    </style>
    """, unsafe_allow_html=True)

tarot_destesi = [
    {"isim": "0 - Deli", "sembol": "🃏", "duz": "Yeni başlangıçlar, macera, saflık ve spontane kararlar.", "ters": "Düşüncesizlik, pervasızlık, risk almaktan korkma."},
    {"isim": "I - Büyücü", "sembol": "🪄", "duz": "Yaratıcılık, beceri, irade gücü, potansiyeli gerçeğe dönüştürme.", "ters": "Manipülasyon, yeteneklerin körelmesi, odak kaybı."},
    {"isim": "II - Azize", "sembol": "🌙", "duz": "Sezgiler, gizem, içsel bilgelik ve bilinçaltının sesi.", "ters": "Gizli gündemler, sezgileri görmezden gelme, yüzeysellik."},
    {"isim": "III - İmparatoriçe", "sembol": "👑", "duz": "Bereket, şefkat, doğa ve yaratıcı enerji.", "ters": "Bağımlılık, yaratıcı tıkanıklık, aşırı korumacılık."},
    {"isim": "IV - İmparator", "sembol": "🏛️", "duz": "Otorite, düzen, disiplin, istikrar ve liderlik.", "ters": "Zorbalık, katılık, kontrol kaybı ve inatçılık."},
    {"isim": "V - Aziz", "sembol": "📜", "duz": "Gelenekler, manevi rehberlik, öğrenme ve uyum.", "ters": "Kör bağlılık, dogmatizm, kurallara baş kaldırma."},
    {"isim": "VI - Aşıklar", "sembol": "💞", "duz": "Aşk, uyum, önemli seçimler, değerlerin birleşmesi.", "ters": "Uyumsuzluk, yanlış seçimler, ilişkilerde dengesizlik."},
    {"isim": "VII - Savaş Arabası", "sembol": "🛡️", "duz": "Kararlılık, zafer, irade kontrolü ve hızla ilerleme.", "ters": "Kontrol kaybı, yönsüzlük, saldırganlık."},
    {"isim": "VIII - Güç", "sembol": "🦁", "duz": "İçsel güç, cesaret, sabır ve şefkatle kontrol.", "ters": "Öz güven eksikliği, zayıflık, öfke kontrolsüzlüğü."},
    {"isim": "IX - Ermiş", "sembol": "🏮", "duz": "İçe dönüş, yalnızlık arayışı, bilgelik ve rehberlik.", "ters": "İzolasyon, yalnızlık korkusu, dünyadan kopma."},
    {"isim": "X - Kader Çarkı", "sembol": "🎡", "duz": "Şans, dönüm noktası, kader, olumlu değişimler.", "ters": "Şanssızlık, direnç gösterme, beklenmedik aksilikler."},
    {"isim": "XI - Adalet", "sembol": "⚖️", "duz": "Denge, dürüstlük, sebep-sonuç ve adil kararlar.", "ters": "Haksızlık, sorumluluktan kaçma, dengesizlik."},
    {"isim": "XII - Asılan Adam", "sembol": "🙃", "duz": "Teslimiyet, olaylara farklı açıdan bakma, bekleme süreci.", "ters": "Gereksiz fedakarlık, direnç, sıkışmışlık hissi."},
    {"isim": "XIII - Ölüm", "sembol": "🦋", "duz": "Bitişler, köklü dönüşüm, eskiyi bırakıp yenilenme.", "ters": "Değişime direnç, geçmişe takılı kalma, durgunluk."},
    {"isim": "XIV - Denge", "sembol": "🏺", "duz": "Uyum, ölçülülük, sabır ve huzur bulma.", "ters": "Aşırılık, dengesizlik, sabırsızlık."},
    {"isim": "XV - Şeytan", "sembol": "⛓️", "duz": "Bağımlılıklar, maddiyat, gölge yönler ve kısıtlanma.", "ters": "Zincirleri kırma, özgürleşme, farkındalık."},
    {"isim": "XVI - Kule", "sembol": "⚡", "duz": "Ani yıkım, aydınlanma, sarsıcı gerçekler.", "ters": "Felaketten kıl payı kurtulma, değişim korkusu."},
    {"isim": "XVII - Yıldız", "sembol": "⭐", "duz": "Umut, ilham, huzur, şifa ve yenilenmiş inanç.", "ters": "Umutsuzluk, inanç kaybı, karamsarlık."},
    {"isim": "XVIII - Ay", "sembol": "🌕", "duz": "Bilinçaltı, yanılsamalar, korkular ve gizli duygular.", "ters": "Korkuların dağılması, gerçeğin ortaya çıkması."},
    {"isim": "XIX - Güneş", "sembol": "☀️", "duz": "Başarı, neşe, canlılık, netlik ve pozitif enerji.", "ters": "Geçici üzüntü, aşırı iyimserlik, başarının gecikmesi."},
    {"isim": "XX - Mahkeme", "sembol": "📯", "duz": "Uyanış, hesaplaşma, yenilenme ve çağrıya kulak verme.", "ters": "Kendinden şüphe etme, geçmişi affedememe."},
    {"isim": "XXI - Dünya", "sembol": "🌍", "duz": "Tamamlanma, bütünlük, başarıya ulaşma, döngünün sonu.", "ters": "Eksiklik hissi, yarım kalmışlık, gecikmeler."}
]

# Başlık ve Açıklama
st.title("🔮 Mistik Tarot")
st.write("Niyetini tut, sorunu yaz ve kartların mesajını gör.")

# Kullanıcı Girdisi
soru = st.text_input("Niyetin veya sorun:", placeholder="Örn: Önümdeki süreçte beni ne bekliyor?")

# Fal Bak Butonu
if st.button("Kartları Karıştır ve Seç ✨", type="primary", use_container_width=True):
    with st.spinner("Kartlar karıştırılıyor..."):
        time.sleep(1.2)
    
    st.divider()
    st.subheader(f"✨ {soru if soru else 'Genel Bakış'}")
    
    secilen_kartlar = random.sample(tarot_destesi, 3)
    pozisyonlar = ["1. GEÇMİŞ", "2. ŞİMDİ", "3. GELECEK"]
    
    sutunlar = st.columns(3)
    
    for i in range(3):
        kart = secilen_kartlar[i]
        ters_mi = random.choice([True, False])
        durum = "TERS 🔄" if ters_mi else "DÜZ ⬆️"
        anlam = kart["ters"] if ters_mi else kart["duz"]
        
        with sutunlar[i]:
            with st.container(border=True):
                st.caption(pozisyonlar[i])
                st.markdown(f"<h1 style='text-align: center; margin: 0;'>{kart['sembol']}</h1>", unsafe_allow_html=True)
                st.markdown(f"<h4 style='text-align: center;'>{kart['isim']}</h4>", unsafe_allow_html=True)
                
                if ters_mi:
                    st.error(durum)
                else:
                    st.success(durum)
                    
                st.write(anlam)
