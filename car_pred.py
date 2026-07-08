
# "Present_Price":10.2,
#     "Kms_Driven": 2000,
#     "Fuel_Type": 0,
#     "Seller_Type":0,
#     "Transmission": 0,
#     "Owner": 0,
#     "Age": 10
import streamlit as st
import numpy as np
from xgboost import XGBRegressor as xgb

st.set_page_config(page_title="Car Price Prediction", page_icon="🏎️", layout="wide")
from datetime import datetime as dt
st.title("Car Prediction Model")
st.write("You get the price of yout car with atmost Acurracy")
yourname=st.text_input("Enter Your Name")
name=st.text_input("Enter Your Car Name")
if name:
    st.write(f"Hello {name}")
present_price=st.number_input("Enter Your Present Price of the Car")

kms_driven=st.number_input("Enter how much kms your car walked till now")

fuel_type=st.selectbox('Cars Meal',['Petrol','Diesel','C.N.G'])
fuelmap={'Petrol':0,'Diesel':1,"C.N.G":2}

seller_type=st.selectbox("Whos the seller",['Dealer','Individual'])
seller={'Dealer':0,'Individual':1}

transmission=st.selectbox('Meachanism of Car working',['Automatic','Manual'])
transm={'Automatic':1,'Manual':0}

owner=st.selectbox("Select onwer number",[0,1,2,3])

p_year=st.date_input("Year of ownership",
                     min_value=dt(1990,1,1))
p_year=dt.now().year -p_year.year

model=xgb()
model.load_model('carpredictor.json')
x=np.array([[
present_price,
kms_driven,
fuelmap[fuel_type],
seller[seller_type],
transm[transmission],
owner,
p_year
]])
prediction=model.predict(x)
prediction=round(prediction[0],3)*100000
if st.button("Predict Price"):
    st.success(f"{yourname} You can sell your {name} for ₹ {prediction}")
