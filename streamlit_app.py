import streamlit as st
import requests

st.title("🎬 Movie Success Prediction")

budget = st.slider("Budget (₹ Crores)", 10, 300, 50)
duration = st.slider("Duration (minutes)", 80, 200, 120)

genre = st.selectbox("Genre", ["Drama", "Action", "Comedy"])
genre_map = {"Drama":0, "Action":1, "Comedy":2}
genre_val = genre_map[genre]

star_power = st.slider("Star Power (1-10)", 1, 10, 5)
marketing = st.slider("Marketing Spend (₹ Crores)", 5, 100, 20)

if st.button("Predict"):
    url = "https://movie-succeess.onrender.com//predict"
    
    data = {
        "budget": budget,
        "duration": duration,
        "genre": genre_val,
        "star_power": star_power,
        "marketing": marketing
    }
    
    response = requests.post(url, json=data)
    
    if response.status_code == 200:
        prediction = response.json()['prediction']
        
        if prediction == 1:
            st.success("🎉 Movie will be a HIT!")
        else:
            st.error("❌ Movie may FLOP!")
    else:
        st.error("Error in prediction")
        
