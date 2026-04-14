import streamlit as st
import pandas as pd
import pickle

# Teams
teams = ['Sunrisers Hyderabad',
         'Mumbai Indians',
         'Royal Challengers Bangalore',
         'Kolkata Knight Riders',
         'Kings XI Punjab',
         'Chennai Super Kings',
         'Rajasthan Royals',
         'Delhi Capitals']

# Cities
cities = ['Hyderabad', 'Bangalore', 'Mumbai', 'Kolkata', 'Delhi',
          'Chennai', 'Jaipur', 'Pune', 'Ahmedabad']

# Load model
pipe = pickle.load(open('pipe.pkl', 'rb'))

st.title('IPL Winner Predictor 🏏')

# Inputs
team1 = st.selectbox('Select Team 1', sorted(teams))
team2 = st.selectbox('Select Team 2', sorted(teams))
city = st.selectbox('Select City', sorted(cities))

# Prediction
if st.button('Predict Winner'):

    input_df = pd.DataFrame({
        'team1': [team1],
        'team2': [team2],
        'city': [city]
    })

    result = pipe.predict(input_df)

    st.success(f"🏆 Predicted Winner: {result[0]}")