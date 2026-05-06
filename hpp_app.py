import joblib
import streamlit as st
import pandas as pd

st.set_page_config(page_icon='*',page_title="House Price Prediction",layout="wide")

with open('RF_model.joblib','rb') as file:
    model=joblib.load(file)
df=pd.read_csv('cleaned_data.csv')
df1=pd.read_csv('with location.csv')
with st.sidebar:
    st.title("House Price Prediction App")
    st.image('img.jpeg',width=300)
st.header("Welcome to the House Price Prediction App!")
st.image('img.jpeg',width=500)
with st.container(border=True):
    col1,col2=st.columns(2)
    with col1:
        location=st.selectbox("location",options=df1['location'].unique())
        sqrt=st.number_input('sq.ft:',min_value=300)
    with col2:
        bath=st.selectbox('Bathroom:',options=sorted(df['bath'].unique()))
        bhk=st.selectbox('BHK:',options=sorted(df['size'].unique()))
        balcony=st.selectbox('Balcony:',options=sorted(df['balcony'].unique()))
def get_encoded_location(location):
    for loc,encoded in zip(df1['location'],df['encoder_loc']):
        if location==loc:
            return encoded
encoded_loc=get_encoded_location(location)

if st.button('Predict'):
    inp_data=[[bhk,sqrt,bath,balcony,encoded_loc]]
    pred=model.predict(inp_data)
    pred=float(f'{pred[0]:.2f}')
    st.subheader(f"The predicted price Rs:  {pred*10000} ")


