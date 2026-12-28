import streamlit as st
import joblib
import numpy as np
st.title("california model")

# a=st.number_input("enter the MedInc value" )
# b=st.number_input("enter the HouseAge value" )
# c=st.number_input("enter the AveRooms value" )
# d=st.number_input("enter the AveBedrm value" )
# e=st.number_input("enter the Population value" )
# f=st.number_input("enter the AveOccup value" )
# g=st.number_input("enter the Latitude value" )
# h=st.number_input("enter the Longitude value" )
# if st.button("click"):
#     loaded_model=joblib.load("california.joblib")
#     p=loaded_model["model"].predict([[a,b,c,d,e,f,g,h]])
#     st.write(f"the predicted value is {p}")

#-------------------------
obj=joblib.load("california.joblib")
model=obj["model"]
cols=obj["columns"]
#------------------------
In=[]
for i in cols:
    v=st.number_input(f"enter {i} values :")
    In.append(v)
if st.button("click"):
    # Input=np.array([In])# [[1,2,3,4,5,6,7]]
    # out=model.predict(Input)
    out=model.predict([In])
    st.success(f"The median house value is :{out}")
    