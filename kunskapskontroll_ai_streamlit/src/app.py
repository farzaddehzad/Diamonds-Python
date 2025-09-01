import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Diamantanalys – Farzad Dehzad", layout="wide")

# --- SIDEBAR MENY ---
st.sidebar.title("Meny")
st.set_page_config(page_title="Diamantanalys – Farzad Dehzad", layout="wide", initial_sidebar_state="expanded")
page = st.sidebar.radio(
    "Gå till:",
    [
        "Inledning & Teori",
        "Programmeringsuppgifter",
        "Dataanalys",
        "Executive Summary"
    ]
)

# --- DATAFÖRBEREDELSER ---
@st.cache_data
def load_data():
    df = pd.read_csv("diamonds/diamonds.csv")
    df = df[(df.x != 0) & (df.y != 0) & (df.z != 0)]
    cut_order = ['Fair','Good','Very Good','Premium','Ideal']
    color_order = ['J','I','H','G','F','E','D']
    clarity_order = ['I1','SI2','SI1','VS2','VS1','VVS2','VVS1','IF']
    df['cut'] = pd.Categorical(df['cut'], cut_order, ordered=True)
    df['color'] = pd.Categorical(df['color'], color_order, ordered=True)
    df['clarity'] = pd.Categorical(df['clarity'], clarity_order, ordered=True)
    df['price_per_carat'] = df['price'] / df['carat']
    df['cut_ord'] = df['cut'].cat.codes + 1
    df['color_ord'] = df['color'].cat.codes + 1
    df['clarity_ord'] = df['clarity'].cat.codes + 1
    return df

df = load_data()

# --- SID 1: TEORI ---
if page == "Inledning & Teori":
    st.title("Kunskapskontroll – Python och AI")
    st.markdown("""
    **Syfte:** Analysera diamantdata och visa förståelse för Python, dataanalys och Streamlit.

    ### Teorifrågor
    **1. Skillnaden mellan tuple och list**  
    Tuple är flera värden i en fast låda som man ej kan ändra på (immutable) medan en list är flera värden i en låda som man kan ändra på (mutable). Vill man ändra innehållet på något är list bättre medans en tuple är bättre ifall man vill skydda datan från att ändras och använda den som nyckel. De är bra på olika saker så inget är bättre än den andra.  
    
    **2. Vad är en funktion?**  
    Funktion är ett kodblock som du alltid kan återanvända, det är hjälpmedel för att skriva clean code och ej upprepa kod. Den definieras genom utrycket def samt funktionens namn följd av dess parametrar inom () och oftast returnerar den något. Den funkar alltså som en maskin som gör något du vill, den får in något, gör något med det och kan ge ut något.  
    
    **3. Vad är en klass?**  
    En klass är som en ritning som man kan skapa objekt ifrån. KLassen bestämmer vilka egenskaper och funktioner objekten ska ha. Till exempel kan en klass 'Bil' säga att alla bilar har en färg och kan köra. När man gör en bil utifrån klassen får man ett eget objekt. Det är en representation av ett objekt, med attribut som beskriver objektets status, och metoder som kan modifiera attributen. 
    
    **4. Vad är Streamlit och hur används det?**  
    Ett Python-ramverk för att snabbt bygga interaktiva webbappar för dataanalys. Streamlit är ett verktyg i Python som gör det lätt att bygga enkla webbappar.  
    Man kan använda det för att visa data, grafer eller skapa interaktiva funktioner utan att behöva kunna mycket om webbutveckling. Till exempel kan man snabbt göra en app där användaren väljer filter och ser hur datan ändras.
    
                """)
    st.markdown("""
    ### Visualiseringsfrågor
    **8. Storkar och barnafödsel – Kausalitet**  
    - Grafen visar att antal storkar och antal födda barn samvarierar, men **korrelation är inte samma sak som kausalitet**.
    - För att påstå att storkar orsakar barnafödsel krävs bevis på **orsak–verkan**, vilket grafen inte ger.
    - En möjlig **lurande variabel** kan vara t.ex. geografi (landsbygd har både fler storkar och fler födslar) eller säsong.
    - **Slutsats:** Påståendet stämmer inte – grafen visar korrelation, inte kausalitet.

    **9. Medelvärde vs Median**  
    Medelvärde är bra när datan är jämnt fördelad utan extrema värden, till exempel när man räknar ut snittåldern i en klass.  
    Median är bättre när det finns stora avvikelser, till exempel löner, där några få väldigt höga värden kan dra upp medelvärdet.  
    Så jag håller inte alltid med Kim – ibland är median ett mer rättvist mått än medelvärde.
    
    **10. Cirkeldiagram**  
    Cirkeldiagram används för att visa hur något är fördelat i olika delar av en helhet.  
    Till exempel kan Spotify använda ett cirkeldiagram för att visa hur stor andel av lyssningarna som kommer från olika musikgenrer.

    **11. Linjediagram**  
    Linjediagram används för att visa förändring över tid, till exempel trender.  
    Spotify kan till exempel använda ett linjediagram för att visa hur många aktiva användare de haft månad för månad under ett år.

    **12. Lådagram**  
    Ett lådagram visar spridningen i data, medianen och om det finns avvikande värden (outliers).  
    Spotify skulle kunna använda ett lådagram för att visa hur länge olika användare lyssnar på musik per dag, och upptäcka om det finns några som lyssnar extremt mycket mer än andra.
    """)

# --- SID 2: PROGRAMMERINGSUPPGIFTER ---
elif page == "Programmeringsuppgifter":
    st.title("Programmeringsuppgifter")
    st.markdown("#### Uppgift 5 – BankAccount")
    st.code("""
class BankAccount:
    def __init__(self, account_holder, initial_balance=10000):
        self.account_holder = account_holder
        self.balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew: {amount}. New balance: {self.balance}")

konto = BankAccount(100)
print("Startsaldo:", konto.balance)
konto.deposit(50)
print("Efter insättning:", konto.balance)
konto.withdraw(30)
print("Efter uttag:", konto.balance)
konto.withdraw(200)
    """, language="python")

    st.markdown("#### Uppgift 6 – Vokaler")
    st.code("""
def vowel_checker(text):
    vowels = "aeiouyåäöAEIOUYÅÄÖ"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

print(vowel_checker("hej"))       # 1
print(vowel_checker("hjärna"))    # 2
print(vowel_checker("PYTHON"))    # 2
    """, language="python")

    st.markdown("#### Uppgift 7 – Gemensamma element")
    st.code("""
def common_elements(lista1, lista2):
    resultat = []
    redan_sedda = set()
    for element in lista1:
        if element in lista2 and element not in redan_sedda:
            resultat.append(element)
            redan_sedda.add(element)
    return resultat

print(common_elements([4, "apple", 10, "hi", 3], [23, "apple", 5, 9, 3]))
# ['apple', 3]
    """, language="python")

# --- SID 3: DATAANALYS ---
elif page == "Dataanalys":
    st.title("Diamantanalys")
    st.markdown("**Filtrera på carat:**")
    carat_range = st.slider("Carat", min_value=float(df['carat'].min()), max_value=float(df['carat'].max()), value=(0.5, 2.5), step=0.01)
    dff = df[(df['carat'] >= carat_range[0]) & (df['carat'] <= carat_range[1])]

    st.subheader("Dataöversikt")
    st.dataframe(dff.head(100))

    st.subheader("Korrelationsmatris")
    corr = dff[['price','carat','cut_ord','color_ord','clarity_ord','price_per_carat']].corr()
    fig, ax = plt.subplots(figsize=(6,4))
    im = ax.imshow(corr.values, cmap="coolwarm", vmin=-1, vmax=1)
    ax.set_xticks(range(corr.shape[1]))
    ax.set_yticks(range(corr.shape[1]))
    ax.set_xticklabels(corr.columns, rotation=45, ha='right')
    ax.set_yticklabels(corr.columns)
    plt.title('Korrelationsmatris')
    plt.colorbar(im, ax=ax)
    plt.tight_layout()
    st.pyplot(fig)

    st.subheader("Carat vs Price")
    fig2, ax2 = plt.subplots()
    ax2.scatter(dff['carat'], dff['price'], s=3, alpha=0.5)
    ax2.set_xlabel("Carat")
    ax2.set_ylabel("Price (USD)")
    ax2.set_title("Carat vs Price")
    st.pyplot(fig2)

    st.markdown("**Medianpris per Cut**")
    med_cut = dff.groupby('cut')['price'].median()
    fig3, ax3 = plt.subplots()
    med_cut.plot(kind='bar', color='red', edgecolor='green', ax=ax3)
    ax3.set_title('Medianpris per Cut')
    ax3.set_xlabel('Cut')
    ax3.set_ylabel('Median price')
    ax3.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    st.pyplot(fig3)

    st.markdown("**Medianpris per Color**")
    med_color = dff.groupby('color')['price'].median()
    fig4, ax4 = plt.subplots()
    med_color.plot(kind='bar', color='orange', edgecolor='black', ax=ax4)
    ax4.set_title('Medianpris per Color')
    ax4.set_xlabel('Color')
    ax4.set_ylabel('Median price')
    plt.tight_layout()
    st.pyplot(fig4)
    diff_DJ = med_color.loc['D'] - med_color.loc['J']
    st.write(f"Medianprisskillnad D − J: {int(diff_DJ)} USD")

    st.markdown("**Medianpris per Clarity**")
    med_clarity = dff.groupby('clarity')['price'].median()
    fig5, ax5 = plt.subplots()
    med_clarity.plot(kind='bar', color='green', edgecolor='black', ax=ax5)
    ax5.set_title('Medianpris per Clarity')
    ax5.set_xlabel('Clarity')
    ax5.set_ylabel('Median price')
    plt.tight_layout()
    st.pyplot(fig5)

    st.markdown("**Kombinationseffekter (0.70–1.20 ct)**")
    band = dff[(dff['carat'] >= 0.70) & (dff['carat'] <= 1.20)]
    combo = (band.groupby(['cut','color','clarity'])['price']
                  .median()
                  .sort_values(ascending=False)
                  .head(10))
    st.dataframe(combo)

    st.markdown("""
    **Slutsatser från analysen:**
    - Carat är största prisdrivaren (R² ≈ {:.2f}).
    - Cut/Color/Clarity påverkar prisnivåer; Ideal/D/VVS1 ligger högst i median, men intervall överlappar.
    - I bandet 0.70–1.20 ct hittas kombinationer som ger hög `price_per_carat` utan extrem totalprisnivå (”sweet spots”).
    """.format(corr.loc['carat','price']**2))

# --- SID 4: EXECUTIVE SUMMARY ---
elif page == "Executive Summary":
    st.title("Executive Summary")
    st.markdown("""
**Syfte & upplägg**
- Dokumentet består av två delar:
1. Teori och Python-övningar (bl.a. BankAccount, vokalräknare, gemensamma element)
2. Dataanalys av Diamonds med fokus på prisdrivare

**Data & förberedelser (Diamonds)**
- Data läses in från `diamonds/diamonds.csv`.
- Rader med noll i geometrimått (x, y, z) filtreras bort.
- Nya fält skapas, bl.a. `price_per_carat`, samt ordnade kategorier för cut, color, clarity med motsvarande numeriska index (`*_ord`) för korrelationsöversikt.

**Carat ↔ Price**
- Korrelation r och R² = r² beräknas samt en linjär approx med np.polyfit.
- Visualisering (scatter) visar tydligt att carat dominerar priset.
- Notebooken undersöker också om/där priset stiger oproportionerligt (”prissprång”).

**Cut/Color/Clarity**
- Medianpris per kategori visar förväntad riktning (bättre kvalitet → högre nivå), men intervallen överlappar – ”Ideal” är inte alltid dyrast överallt.
- Färgeffektens storlek kvantifieras genom D–J-skillnad separat för ≤ 1.0 ct och > 1.0 ct (visar hur effektens storlek kan växa med större stenar).
- Clarity analyseras via medianpris och stapeldiagram.

**Kombinationseffekter**
- I ett ”normalband” (0.70–1.20 ct) rankas (cut, color, clarity) på medianpris.
- Ett exempel som hamnar i toppen är Very Good / D / IF. Detta ger en praktisk ”short-list” för attraktiva kombinationer.

**Korrelationsmatris**
- En enkel korrelationskarta sammanfattar samvariation för price, carat, ordningsindex och price_per_carat som underlag för slutsatserna.

**Slutsats & rekommendation**
- Carat är största prisdrivaren, men kvalitetsegenskaper skiftar prisnivåer.
- ”Sweet spots” inom 0.70–1.20 ct ger ofta god price-per-carat utan orimligt totalpris.
- Rekommendation: prioritera ett fåtal topp-kombinationer i detta band.
    """)
    

st.markdown("---")
st.markdown("""
**Självutvärdering**

**Styrkor**
- Bra struktur: tydliga frågor i början av analysdelen → svaras upp med medianer, grupperingar och visuella stöd.
- Korrekt feature engineering: `price_per_carat` + ordnade kategorier för cut/color/clarity och numeriska index för korrelation.
- Metodik som tål outliers bättre (medianer) och konkret kvantifiering av t.ex. D–J-skillnad för olika carat-storlekar.
- Kodmässigt: Python-övningarna (klass BankAccount, funktioner för vokaler och gemensamma element) visar grepp om grundläggande OOP, funktioner, set-logik m.m.

**Begränsningar**
- Analysen är primärt univariat/bivariat (grupperingar och enkel linjär approx). Den fångar inte fulla interaktioner mellan variabler i en gemensam modell.
- Breakpoints/prissprång identifieras visuellt snarare än med formell metod (t.ex. piecewise regression).
- Reproducerbarhet hade kunnat stärkas med exakta versionskrav (requirements) och en kort ”hur man kör”-sektion.

**Förbättringar / Nästa steg**
- Kör en multivariat modell (t.ex. log(price) ~ carat + C(cut)+C(color)+C(clarity)), ev. med interaktioner och/eller icke-linjära termer (splines) för carat.
- Testa robusta metoder eller kvantil-regression för att fånga prisspread bättre.
- Formell breakpoint-analys eller segmentering (≤ 1.0 ct, 1.0–1.5 ct, > 1.5 ct) + jämför koefficienter.
- Paketera körningen: requirements.txt och kort README (datafilens relativa sökväg, hur grafer genereras).
- (Valfritt) Gör en enkel Streamlit-vy av resultaten (filtrering per cut/color/clarity, bandval för carat, topp-10-kombinationer).
""")

st.sidebar.markdown("---")
st.sidebar.info("Farzad Dehzad – MAI24MA\n\nDiamonds-Python 2025")