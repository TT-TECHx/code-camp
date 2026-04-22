import streamlit as st

# ---------------- BACKGROUND + GLOBAL STYLE ----------------
def set_army_style():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Black+Ops+One&family=Oswald:wght@700&family=Rajdhani:wght@400;600;700&display=swap');

        .stApp {
            background-color: #000000;
        }

        /* ---------------- TITLES ---------------- */
        .custom-title {
            font-family: 'Black Ops One', system-ui;
            color: #FF6B6B;
            font-size: 60px;
            text-align: center;
            text-transform: uppercase;
            letter-spacing: 2px;
            margin-top: 10px;
        }

        .custom-subtitle {
            font-family: 'Rajdhani', sans-serif;
            color: white;
            font-size: 22px;
            text-align: center;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        /* ---------------- COLUMN TEXT STYLE ---------------- */
        h3 {
            font-family: 'Rajdhani', sans-serif !important;
            color: #ffffff !important;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        .stMarkdown, .stWrite {
            font-family: 'Rajdhani', sans-serif !important;
            color: #cfcfcf !important;
        }

        /* ---------------- BUTTON STYLE ---------------- */
        .stButton > button {
            font-family: 'Rajdhani', sans-serif !important;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 2px;

            background-color: #111;
            color: #ff6b6b;

            border: 1px solid #ff6b6b;
            border-radius: 6px;

            padding: 10px;
            transition: 0.2s ease-in-out;
        }

        .stButton > button:hover {
            background-color: #ff6b6b;
            color: black;
            transform: scale(1.03);
        }
        </style>
        """,
        unsafe_allow_html=True
    )

set_army_style()

# ---------------- HEADER ----------------
st.markdown('<p class="custom-subtitle">WELCOME TO THE</p>', unsafe_allow_html=True)
st.markdown('<p class="custom-title">LEGACY OF THE AIR FLEETS</p>', unsafe_allow_html=True)

st.markdown(
    '<p class="custom-subtitle">A MILITARY AVIATION FLEET WEBSITE EXPLORING THE HISTORY OF RUSSIAN AND EGYPTIAN FIGHTER AIRCRAFT</p>',
    unsafe_allow_html=True
)

st.image(
    "https://www.defensenews.com/resizer/c7hQSPdnyTBHjb4-CZSQT-OMTOQ=/arc-photo-archetype/arc3-prod/public/YDU76G5F6FEN3GASQIVKK27EK4.jpg",
    use_container_width=True
)

st.divider()

# ---------------- TITLE ----------------
st.markdown(
    """
    <h1 style="
        font-family: 'Black Ops One', system-ui;
        color: red;
        text-align: center;
        text-transform: uppercase;
        letter-spacing: 2px;
    ">
       EARLY PLANES WWII
    </h1>
    """,
    unsafe_allow_html=True
)

# ---------------- WW2 PLANES ----------------
col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.subheader("Polikarpov I-16 🛩️")
        st.write("Early Soviet monoplane fighter used in the 1930s–WWII era.")
        st.image("https://www.militaryaviationmuseum.org/wp-content/uploads/I-16-being-readied-in-the-field.jpg")

        if st.button("Explore I-16", use_container_width=True, key="i16"):
            st.switch_page("Polikarpov I-16")

with col2:
    with st.container(border=True):
        st.subheader("Yakovlev Yak-3 🛩️")
        st.write("Soviet WWII air superiority fighter.")
        st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQB03xoPlhvs5PLc_35UvjvJYt-zdCpeRuOb89mjiyVH1kqHtnyjr91Vbe0rhOwQw4qHRhmOqtihZXrZ-vjCaMQ2jhpy04EuCPQ9qbjCA&s=10")

        if st.button("Explore Yak-3", use_container_width=True, key="yak3"):
            st.switch_page("Yakovlev Yak-3")

with col3:
    with st.container(border=True):
        st.subheader("Lavochkin La-5 🛩️")
        st.write("Soviet WWII fighter aircraft.")
        st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRpTozLDS5sUEhkgH_LrGqVAsumeQB-DkM-xA&s")

        if st.button("Explore La-5", use_container_width=True, key="la5"):
            st.switch_page("Lavochkin La-5")

st.divider()

# ---------------- JET AGE ----------------
st.markdown(
    """
    <h1 style="
        font-family: 'Black Ops One', system-ui;
        color: red;
        text-align: center;
        text-transform: uppercase;
        letter-spacing: 2px;
    ">
      EARLY JET AGE
    </h1>
    """,
    unsafe_allow_html=True
)

col4, col5, col6 = st.columns(3)

with col4:
    with st.container(border=True):
        st.subheader("MiG-15 ✈️")
        st.write("Early Soviet jet fighter.")
        st.image("https://images.openai.com/static-rsc-4/RPn_5pjMvpi2xRnLtc3ErNiKSMEpMl10CQNtB0VxUCX6sRn12KWQeESfnVaE452h6gDZXiVjoREN0jnq40j0-BvTIlMGzxZclOzEhn91fGQzMt7VVg1L68se6S2jqYwly7jru3cQ4OD-6PU9zWSxho8pchX2UG5nVxvfMsE4KOg8zTWjc0vxh3Eq7vVtHcJN?purpose=fullsize")

        if st.button("Explore MiG-15", use_container_width=True, key="mig15"):
            st.switch_page("Mikoyan-Gurevich MiG-15")

with col5:
    with st.container(border=True):
        st.subheader("MiG-17 ✈️")
        st.write("Improved Soviet jet fighter.")
        st.image("https://images.openai.com/static-rsc-4/Xp6aPjnQliLq2kIa8WOBx1V2m3wGAqpWri9A6Prt8DpelgD7KjTVMqqWUx9LGZvRapkj-AELWkCAkqOk2-Olot5O4TQFpZRmox3R6nDqEUUB0FZim-ASUmBM3w06mN384zy8Ub6cOrTr_RzJHI8Ep26ZbO7GbDg4ItS5aJjmiPGiGrjx1Sh7p7pLxeIeKNhl?purpose=fullsize")

        if st.button("Explore MiG-17", use_container_width=True, key="mig17"):
            st.switch_page("Mikoyan-Gurevich MiG-17")

with col6:
    with st.container(border=True):
        st.subheader("MiG-19 ✈️")
        st.write("First Soviet supersonic fighter.")
        st.image("https://www.aviationmegastore.com/img/clear-prop-cp72055-mikoyan-gurevich-mig-19p-farmer-b-xf8-210090_0.jpg")

        if st.button("Explore MiG-19", use_container_width=True, key="mig19"):
            st.switch_page("Mikoyan-Gurevich MiG-19")

st.divider()

# ---------------- COLD WAR ----------------
st.markdown(
    """
    <h1 style="
        font-family: 'Black Ops One', system-ui;
        color: red;
        text-align: center;
        text-transform: uppercase;
        letter-spacing: 2px;
    ">
      COLD WAR ERA
    </h1>
    """,
    unsafe_allow_html=True
)

col7, col8, col9 = st.columns(3)

with col7:
    with st.container(border=True):
        st.subheader("MiG-25")
        st.write("High-speed interceptor.")
        st.image("https://upload.wikimedia.org/wikipedia/commons/a/a4/Russian_Air_Force_MiG-25.jpg")

        if st.button("Explore MiG-25", use_container_width=True, key="mig25"):
            st.switch_page("Mikoyan MiG-25")

with col8:
    with st.container(border=True):
        st.subheader("Su-24")
        st.write("Soviet attack aircraft.")
        st.image("https://images.openai.com/static-rsc-4/9KUM4BV3bKcglJ4Jg72ocgx_Us-ROjldO3Xi_Wfce2oOZbeYdDDPPAlE6D82sMWw6VfhgVtQH88_iYmWDjJHjeHdoJ_RnNJAGLXLYly7NE9rDoB34uwcWLH3Hy6bNClmhdiyt61PTvJbpd9_t6n-SgIFsMTHK9Xph-qKzTz5h0wv66SLKQKePTeQI4rYCtYy?purpose=fullsize")

        if st.button("Explore Su-24", use_container_width=True, key="su24"):
            st.switch_page("Sukhoi Su-24")

with col9:
    with st.container(border=True):
        st.subheader("Su-27")
        st.write("Air superiority fighter.")
        st.image("https://upload.wikimedia.org/wikipedia/commons/0/04/Sukhoi_Su-27SKM_at_MAKS-2005_airshow.jpg")

        if st.button("Explore Su-27", use_container_width=True, key="su27"):
            st.switch_page("Sukhoi Su-27")

st.divider()


st.markdown(
    """
    <h1 style="
        font-family: 'Black Ops One', system-ui;
        color: red;
        text-align: center;
        text-transform: uppercase;
        letter-spacing: 2px;
    ">
      MODERN RUSSIAN ERA (5th gen beauty)
    </h1>
    """,
    unsafe_allow_html=True
)


col10, col11, col12 = st.columns(3)

with col10:
    with st.container(border=True):
        st.subheader("Sukhoi Su-34✈️")
        st.write("The Sukhoi Su-34 is a Russian twin-seat, twin-engine strike fighter developed by the Sukhoi design bureau. It is designed for tactical deployment against ground and naval targets while retaining air-to-air combat capability.")
        st.image("https://images.openai.com/static-rsc-4/ZwGMpVerrhpOUteQNSyDbytBBB8r4DgQVHqWJkDGulhu4PKLDs-9e2KPfep8hMGudyAXShYQXn7rSOM9nrsjLqLAXTgSoHqZQcLuacAx6y-IBe3LfrfIMTxqGiaBXmp6TQi8xwQqyW7bEVQspBRSKzQVrwyVHhOvdrnEh_OvbRifBFDSaVMrFUq7DySZVKt8?purpose=fullsize")
        if st.button("Explore su-34", use_container_width=True, key="su 34"):
            st.switch_page("Sukhoi Su-34.py")


with col11:
    with st.container(border=True):
        st.subheader("Sukhoi Su-35✈️")
        st.write("The Sukhoi Su-35 is a single-seat, twin-engine, supermaneuverable multirole fighter developed by Russia’s Sukhoi Design Bureau. A heavily modernized derivative of the Su-27 “Flanker,”")
        st.image("https://www.ainonline.com/cdn-cgi/image/width%3D3840%2Cformat%3Dwebp%2Cquality%3D95/https%3A//backend.ainonline.com/sites/default/files/styles/fpsc_1200x630/public/uploads/2019/11/polet_su-35_pilotazhnoi_gruppy_russkie_vityazi.jpg?h=c0c304e1&itok=d2BrnwHw")
        if st.button("Explore su-35", use_container_width= True, key="su 35"):
            st.switch_page("Sukhoi Su-35.py")



with col12:
    with st.container(border=True):
        st.subheader("Sukhoi Su-57✈️")
        st.write("The Sukhoi Su-57 (NATO reporting name: Felon) is a Russian fifth-generation, single-seat, twin-engine stealth multirole fighter developed by the Sukhoi Design Bureau under the United Aircraft Corporation. Designed for air superiority and strike roles, it is Russia’s most advanced combat aircraft and the first operational stealth fighter outside the United States.")
        st.image("https://images.openai.com/static-rsc-4/fc1V3j1O3mow9DdIfADdoE9mup5Cti5qiJDK_vx_XHUwJH1vp_KJNG58IaiOgANojCp_Y9TmSHaA6Slyux9ZMWrLkh6LxwnAdzS7ls0rRZqbUHseGfNGBowK7Xteh32phnpMdUP2Wn_HAEjr06rQyYieCgSyTjCVG8G839RDH2hAsnDZojM6-L6N0jlRKnQ6?purpose=fullsize")
        if st.button("Explore su-57", use_container_width= True, key="su 57"):
            st.switch_page("Sukhoi Su-57.py")







    

