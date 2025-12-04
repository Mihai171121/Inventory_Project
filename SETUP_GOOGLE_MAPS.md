# Configurare Google Maps API Key

## Problema
Aplicația afișează mesajul: **"GOOGLE_MAPS_API_KEY is missing in configuration"** pe pagina hartă.

## Soluție

Pentru a folosi funcționalitatea de hartă în aplicația de inventar, trebuie să obții un API key gratuit de la Google Maps Platform.

### Pași pentru a obține Google Maps API Key:

#### 1. Accesează Google Cloud Console
- Mergi la: https://console.cloud.google.com/

#### 2. Creează un proiect nou (sau selectează unul existent)
- Click pe "Select a project" în partea de sus
- Click pe "NEW PROJECT"
- Introdu un nume pentru proiect (ex: "Inventory App")
- Click "CREATE"

#### 3. Activează API-urile necesare
- În meniul din stânga, mergi la: **APIs & Services > Library**
- Caută și activează următoarele API-uri:
  - **Maps JavaScript API** - pentru afișarea hărții
  - **Geocoding API** - pentru conversia adreselor în coordonate

#### 4. Creează un API Key
- Mergi la: **APIs & Services > Credentials**
- Click pe **"+ CREATE CREDENTIALS"**
- Selectează **"API key"**
- Va fi generat un API key - copiază-l!

#### 5. (Opțional) Restricționează API Key-ul
Pentru securitate, poți restricționa API key-ul:
- Click pe API key-ul creat
- În secțiunea "API restrictions", selectează "Restrict key"
- Bifează doar:
  - Maps JavaScript API
  - Geocoding API
- Click "SAVE"

#### 6. Configurează aplicația
- Deschide fișierul `.env` din directorul proiectului
- Înlocuiește linia:
  ```
  GOOGLE_MAPS_API_KEY=
  ```
  cu:
  ```
  GOOGLE_MAPS_API_KEY=your_actual_api_key_here
  ```
- Înlocuiește `your_actual_api_key_here` cu API key-ul obținut

#### 7. Repornește serverul Django
- Oprește serverul (CTRL+C)
- Repornește-l cu:
  ```
  python manage.py runserver
  ```

#### 8. Testează
- Accesează pagina de hartă din aplicație
- Mesajul de eroare ar trebui să dispară
- Harta ar trebui să se afișeze corect

## Note importante:

### Costuri
- Google oferă **$200 credit lunar gratuit**
- Pentru aplicații de testare/dezvoltare, acest credit este de obicei suficient
- Poți seta alarme și limite de buget în Google Cloud Console

### Securitate
- **NU partaja API key-ul public** (nu-l pune pe GitHub)
- Fișierul `.env` este ignorat de Git (verifică `.gitignore`)
- Consideră restricționarea API key-ului la domeniile tale

### Troubleshooting

**Problema:** API key nu funcționează
- **Soluție:** Așteaptă câteva minute după creare (propagarea poate dura)
- Verifică că ai activat ambele API-uri (Maps JavaScript API și Geocoding API)

**Problema:** Erori de billing
- **Soluție:** Trebuie să activezi billing în Google Cloud (dar creditul gratuit lunar ar trebui să fie suficient)

**Problema:** Serverul nu vede noua valoare
- **Soluție:** Repornește serverul Django după modificarea fișierului `.env`

## Link-uri utile:
- Google Cloud Console: https://console.cloud.google.com/
- Documentație Google Maps: https://developers.google.com/maps/documentation
- Pricing: https://mapsplatform.google.com/pricing/

## Suport
Dacă întâmpini probleme, verifică:
1. API key-ul este corect copiat în `.env` (fără spații)
2. Ai activat ambele API-uri necesare
3. Serverul a fost repornit după modificarea `.env`

