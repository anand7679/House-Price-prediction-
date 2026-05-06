import streamlit as st
import pandas as pd 


st.set_page_config(page_title="My Streamlit App", page_icon="*",layout="wide")

st.title("My Streamlit App")
st.header("Welcome to my Streamlit app!")
st.subheader("This is a subheader")
st.text("this is the very first app that we are building.")


# To run the file --> streamlit run app.py

# Display

a=1000
st.write(a)
df=pd.read_csv("Bengaluru_House_Data.csv")
df


#widgets --> components of the web application----
# input widgets
tab1,tab2,tab3,tab4=st.tabs(['Input widets','other widgets','columns','output widgets'])

with tab1:
    st.subheader('input widgets')
    st.text_input("NAME:",placeholder="Enter your name")
    pwd=st.text_input("PASSWORD :",placeholder="Enter your password")
    content=st.text_area("content:",placeholder="Enter your content here......")
    num=st.number_input("NUMBER:",min_value=0,max_value=100,step=2)
    date=st.date_input("DATE:")
    time=st.time_input("TIME:")
    # slider
    st.slider('select:', min_value=0, max_value=100) # we can also use array
    st.slider('select:', min_value=0, max_value=100,step=5)
with tab2:
    st.selectbox('select country',options=['abc','india','usa','uk','canada'])
    gender=st.radio('select gender',options=['male','female','other'],horizontal=True)
    page=st.pills('Menu: ',options=['page 1','page 2','page 3'],selection_mode='multi')
    if page=='page 1':
        st.write(" you have selected ",page)
    elif page=='page 2':
        st.write(" you have selected ",page)
    else:
        st.write(" you have selected ",page)
    pages=st.segmented_control('pages:',options=['HOME','PREDICATION','ABOUT','CONTACT'])
    
    #windows+ --> emoji
    if st.button('CLICK ME'):
        st.text("button clicked")
    st.image('sumesh_cheruvathur-20240207-0001 - Copy.jpg',width=800)
    st.file_uploader('upload',type=['csv','xlsx','jpg','png'])
with tab3:
    col1,col2=st.columns([2,1],border=2)
    col3,col4=st.columns([2,2],border=2)

    with col1:
        st.text_input("name:",placeholder="Enter your name")
        st.text_input('old',placeholder='Enter your old')
        st.text_input('young',placeholder='Enter your young')
    with col2:
        st.slider('select:',min_value=0,max_value=100,key=1)
    with col3:
        st.image('sumesh_cheruvathur-20240207-0001 - Copy.jpg',width=200)
    with col4:
        st.file_uploader('upload',type=['excel','csv','jpg','png'])
with st.sidebar:
    st.title("my first app")
    st.logo("https://static.streamlit.io/examples/dice.jpg")
    st.write("ANANDN HERE")
    st.write("MCA-A")
    st.write('DATA-ANALYTICS')    
import streamlit as st

st.markdown("<h1 style='text-align: center;'>THANK YOU FOR VISITING MY APP</h1>",unsafe_allow_html=True)

