# Ghid de Testare - Aplicație Inventory Management

## ✅ Setup Complet!

Baza de date a fost populată cu succes cu date de test. Serverul Django rulează la:
**http://127.0.0.1:8000/**

---

## 🔐 Date de Autentificare

### Superuser (Admin)
- **Username:** `admin`
- **Password:** `admin123`
- **Email:** admin@example.com

### Utilizatori Normali
- **Username:** `user1` / **Password:** `password123`
- **Username:** `user2` / **Password:** `password123`
- **Username:** `user3` / **Password:** `password123`

---

## 📊 Date Populate în Baza de Date

### Orașe și Clădiri
- **Bucuresti:** Clădirea Centrală, Depozit Nord, Birou Sud
- **Cluj-Napoca:** Cladirea Principală, Depozit Est
- **Timisoara:** Birou Central, Depozit Vest
- **Iasi:** Clădirea A, Clădirea B
- **Brasov:** Depozit Central

### Items (25 produse)
Produse variate în categorii:
- Electronics (Laptop, Monitor, Keyboard, Mouse, Printer, etc.)
- Furniture (Desk Chair, Standing Desk, Filing Cabinet)
- Office Supplies (Paper, Pens, Notebooks, Whiteboard)
- Hardware (Network Switch, UPS, Server Rack, Extension Cable)
- Tools (Drill Set, Screwdriver Set, Measuring Tape)
- Equipment (Coffee Machine, Microwave)

### Deliveries (10 livrări)
Diverse statusuri: in_progress, finished, cancelled

---

## 🧪 Pagini pentru Testare

### 1. **Homepage / Item List**
📍 **URL:** http://127.0.0.1:8000/
- Vezi lista tuturor produselor
- Filtrare după oraș și clădire
- Export CSV
- Notificări low stock

**Ce să testezi:**
- ✅ Verifică afișarea produselor
- ✅ Testează filtrele
- ✅ Exportă CSV-ul
- ✅ Click pe un produs pentru detalii

---

### 2. **Login Page**
📍 **URL:** http://127.0.0.1:8000/accounts/login/
- Autentificare în aplicație

**Ce să testezi:**
- ✅ Login cu `admin` / `admin123`
- ✅ Login cu `user1` / `password123`
- ✅ Verifică mesajele de eroare pentru credențiale incorecte

---

### 3. **Register Page**
📍 **URL:** http://127.0.0.1:8000/register/
- Înregistrare utilizatori noi

**Ce să testezi:**
- ✅ Creează un cont nou
- ✅ Verifică validările (username duplicat, parolă slabă, etc.)

---

### 4. **Item Detail**
📍 **URL:** http://127.0.0.1:8000/item/1/
(înlocuiește `1` cu ID-ul unui produs)

**Ce să testezi:**
- ✅ Vezi detaliile complete ale produsului
- ✅ Verifică locația pe hartă
- ✅ Istoric mutări
- ✅ Butoane de editare/ștergere (doar pentru owner)

---

### 5. **Create Item**
📍 **URL:** http://127.0.0.1:8000/item/create/
- Adaugă produs nou în inventar

**Ce să testezi:**
- ✅ Completează formularul
- ✅ Selectează oraș și clădire
- ✅ Verifică autocomplete pentru adrese
- ✅ Salvează și vezi produsul creat

---

### 6. **Update Item**
📍 **URL:** http://127.0.0.1:8000/item/1/update/
(trebuie să fii owner-ul produsului)

**Ce să testezi:**
- ✅ Modifică cantitatea
- ✅ Schimbă locația
- ✅ Actualizează informațiile
- ✅ Verifică validările

---

### 7. **Move Item**
📍 **URL:** http://127.0.0.1:8000/item/1/move/

**Ce să testezi:**
- ✅ Mută produsul în altă locație
- ✅ Verifică că se salvează în istoric
- ✅ Coordonatele se actualizează

---

### 8. **Item History**
📍 **URL:** http://127.0.0.1:8000/item/1/history/

**Ce să testezi:**
- ✅ Vezi toate mutările produsului
- ✅ Verifică from/to locații
- ✅ Data și utilizator care a mutat

---

### 9. **Map View** 🗺️
📍 **URL:** http://127.0.0.1:8000/map/
- Vizualizare produse pe hartă

**Ce să testezi:**
- ✅ Vezi harta cu toate locațiile
- ✅ Filtrare după oraș
- ✅ Markers pentru fiecare clădire
- ⚠️ **NOTĂ:** Trebuie Google Maps API key pentru funcționare completă

---

### 10. **Delivery List**
📍 **URL:** http://127.0.0.1:8000/delivery/

**Ce să testezi:**
- ✅ Vezi toate livrările
- ✅ Statusuri diferite (in_progress, finished, cancelled)
- ✅ Filtrare după status
- ✅ Click pentru detalii

---

### 11. **Create Delivery**
📍 **URL:** http://127.0.0.1:8000/delivery/create/

**Ce să testezi:**
- ✅ Creează o livrare nouă
- ✅ Selectează produs
- ✅ Introdu cantitate
- ✅ Adaugă locații from/to
- ✅ Verifică notificarea creată

---

### 12. **Delivery Detail**
📍 **URL:** http://127.0.0.1:8000/delivery/1/

**Ce să testezi:**
- ✅ Vezi detalii complete
- ✅ Status și tracking
- ✅ Butoane de update/cancel
- ✅ Informații despre produs

---

### 13. **Update Delivery**
📍 **URL:** http://127.0.0.1:8000/delivery/1/update/

**Ce să testezi:**
- ✅ Schimbă statusul
- ✅ Actualizează destinația
- ✅ Marchează ca finalizată
- ✅ Verifică că stocul se actualizează

---

### 14. **Admin Inventory**
📍 **URL:** http://127.0.0.1:8000/inventory/admin/
(doar pentru admin)

**Ce să testezi:**
- ✅ Vezi inventarul global
- ✅ Toate clădirile și produsele
- ✅ Agregare pe locații
- ✅ Statistici generale

---

### 15. **Building Items**
📍 **URL:** http://127.0.0.1:8000/building/1/items/

**Ce să testezi:**
- ✅ Vezi toate produsele dintr-o clădire
- ✅ Filtrare locală
- ✅ Management pe clădire

---

### 16. **Notifications List** 🔔
📍 **URL:** http://127.0.0.1:8000/notifications/

**Ce să testezi:**
- ✅ Vezi toate notificările
- ✅ Unread vs Read
- ✅ Mark as read/unread
- ✅ Delete notifications
- ✅ Mark all as read
- ✅ Clear all

---

### 17. **Notification Settings**
📍 **URL:** http://127.0.0.1:8000/notifications/settings/

**Ce să testezi:**
- ✅ Configurează praguri low stock
- ✅ Enable/disable tipuri de notificări
- ✅ Auto-mark as read
- ✅ Salvează preferințele

---

### 18. **Export CSV**
📍 **URL:** http://127.0.0.1:8000/export-csv/

**Ce să testezi:**
- ✅ Descarcă CSV cu toate produsele
- ✅ Verifică formatare
- ✅ Toate câmpurile sunt exportate

---

### 19. **Django Admin**
📍 **URL:** http://127.0.0.1:8000/admin/
- Login: `admin` / `admin123`

**Ce să testezi:**
- ✅ Acces complet la toate modelele
- ✅ CRUD operations
- ✅ User management
- ✅ Bulk operations

---

## 🎯 Scenarii de Testare Recomandate

### Scenariu 1: Gestionare Inventar Basic
1. Login ca `admin`
2. Vezi lista de produse
3. Creează un produs nou
4. Editează cantitatea
5. Șterge un produs
6. Export CSV

### Scenariu 2: Livrări
1. Login ca `user1`
2. Creează o livrare nouă
3. Vezi notificarea creată
4. Actualizează statusul livrării
5. Marchează ca finalizată
6. Verifică că stocul s-a actualizat

### Scenariu 3: Mutare Produse
1. Selectează un produs
2. Move item la altă locație
3. Vezi istoricul mutărilor
4. Verifică coordonatele pe hartă

### Scenariu 4: Notificări
1. Creează produse cu stoc mic
2. Vezi notificări low stock
3. Configurează praguri în settings
4. Mark as read/unread
5. Clear all notifications

### Scenariu 5: Multi-utilizator
1. Login ca `user1` - creează produse
2. Logout și login ca `user2`
3. Verifică că nu vezi produsele user1
4. Login ca `admin`
5. Vezi toate produsele în Admin Inventory

---

## ⚠️ Probleme Cunoscute

### Google Maps API Key
Harta nu va funcționa complet fără un API key valid.

**Soluție:**
1. Obține API key gratuit de la: https://console.cloud.google.com/
2. Editează fișierul `.env`:
   ```
   GOOGLE_MAPS_API_KEY=your_actual_api_key_here
   ```
3. Repornește serverul

Vezi fișierul `SETUP_GOOGLE_MAPS.md` pentru instrucțiuni detaliate.

---

## 🚀 Comenzi Utile

### Pornire Server
```bash
python manage.py runserver
```

### Creare Superuser Nou
```bash
python manage.py createsuperuser
```

### Repopulare Bază de Date
```bash
python manage.py populate_db
```

### Reset Bază de Date
```bash
del db.sqlite3
python manage.py migrate
python manage.py populate_db
```

### Creare Migrări
```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 📝 Note Importante

1. **Autentificare obligatorie** pentru majoritatea paginilor
2. **Ownership:** Utilizatorii văd doar propriile produse (exceptând admin)
3. **Permissions:** Doar owner-ul poate edita/șterge produsele sale
4. **Admin:** Are acces complet la toate produsele prin pagina Admin Inventory
5. **Notificări:** Generate automat pentru low stock și delivery updates
6. **Coordonate:** Salvate automat când selectezi o clădire

---

## 🎨 Features Principale

✅ **Inventory Management:** CRUD complet pentru produse
✅ **Multi-location:** Gestionare produse în multiple orașe și clădiri
✅ **Deliveries:** Tracking complet livrări cu statusuri
✅ **Move History:** Istoric complet mutări produse
✅ **Notifications:** Sistem notificări cu setări personalizabile
✅ **Map View:** Vizualizare produse pe hartă (cu API key)
✅ **Export CSV:** Export date inventar
✅ **User Management:** Multi-utilizator cu permissions
✅ **Admin Dashboard:** Vedere globală pentru administratori

---

## 🐛 Raportare Probleme

Dacă întâmpini probleme:
1. Verifică că serverul rulează
2. Verifică consola pentru erori
3. Verifică logs în terminal
4. Asigură-te că ești autentificat
5. Verifică că ai permissions pentru acțiunea respectivă

---

**Mult succes la testare! 🎉**

