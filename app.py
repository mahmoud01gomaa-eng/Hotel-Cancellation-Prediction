import streamlit as st
import pandas as pd
import joblib

# ==========================
# Load Model
# ==========================

model = joblib.load("hotel_cancellation_model.pkl")
model_columns = joblib.load("model_columns.pkl")

st.set_page_config(page_title="Hotel Booking Cancellation Prediction", page_icon="🏨")

st.title("🏨 Hotel Booking Cancellation Prediction")
st.write("Fill in the booking information below.")

# ==========================
# Booking Information
# ==========================

lead_time = st.number_input("Lead Time", 0, 365, 30)






weekend = st.number_input(
    "Weekend Nights",
    0,
    10,
    1
)

week = st.number_input(
    "Week Nights",
    0,
    20,
    2
)

adults = st.number_input(
    "Adults",
    1,
    10,
    2
)

children = st.number_input(
    "Children",
    0,
    10,
    0
)


adr = st.number_input(
    "ADR",
    0.0,
    1000.0,
    100.0
)

special_requests = st.number_input(
    "Special Requests",
    0,
    5,
    0
)

hotel = st.selectbox(
    "Hotel",
    ["City Hotel", "Resort Hotel"]
)

meal = st.selectbox(
    "Meal",
    ["BB","FB","HB","SC","Undefined"]
)
market_segment = st.selectbox(
    "Market Segment",
    [
        "Online TA",
        "Offline TA/TO",
        "Groups",
        "Direct",
        "Corporate"
    ]
)

customer_type = st.selectbox(
    "Customer Type",
    [
        "Transient",
        "Transient-Party",
        "Group"
    ]
)

deposit_type = st.selectbox(
    "Deposit Type",
    [
        "No Deposit",
        "Non Refund",
        "Refundable"
    ]
)

previous_cancellations = st.number_input(
    "Previous Cancellations",
    0,
    20,
    0
)

booking_changes = st.number_input(
    "Booking Changes",
    0,
    20,
    0
)


# ==========================
# Market Segment
# ==========================
predict = st.button("Predict")

if predict:

    # إنشاء DataFrame بنفس أعمدة التدريب
    input_df = pd.DataFrame(0, index=[0], columns=model_columns)

    # ==========================
    # Numerical Features
    # ==========================

    input_df["lead_time"] = lead_time
    input_df["stays_in_weekend_nights"] = weekend
    input_df["stays_in_week_nights"] = week
    input_df["adults"] = adults
    input_df["children"] = children
    input_df["adr"] = adr
    input_df["total_of_special_requests"] = special_requests
    input_df["previous_cancellations"] = previous_cancellations
    input_df["booking_changes"] = booking_changes

    # ==========================
    # Feature Engineering
    # ==========================

    input_df["total_nights"] = weekend + week
    input_df["room_changed"] = 0

    # ==========================
    # Hotel
    # ==========================

    if hotel == "Resort Hotel":
        input_df["hotel_Resort Hotel"] = 1

    # ==========================
    # Meal
    # ==========================

    if meal == "FB":
        input_df["meal_FB"] = 1
    elif meal == "HB":
        input_df["meal_HB"] = 1
    elif meal == "SC":
        input_df["meal_SC"] = 1
    elif meal == "Undefined":
        input_df["meal_Undefined"] = 1

    # ==========================
    # Market Segment
    # ==========================

    if market_segment == "Online TA":
        input_df["market_segment_Online TA"] = 1
    elif market_segment == "Offline TA/TO":
        input_df["market_segment_Offline TA/TO"] = 1
    elif market_segment == "Groups":
        input_df["market_segment_Groups"] = 1
    elif market_segment == "Direct":
        input_df["market_segment_Direct"] = 1
    elif market_segment == "Corporate":
        input_df["market_segment_Corporate"] = 1

    # ==========================
    # Customer Type
    # ==========================

    if customer_type == "Transient":
        input_df["customer_type_Transient"] = 1
    elif customer_type == "Transient-Party":
        input_df["customer_type_Transient-Party"] = 1
    elif customer_type == "Group":
        input_df["customer_type_Group"] = 1

    # ==========================
    # Deposit Type
    # ==========================

    if deposit_type == "Non Refund":
        input_df["deposit_type_Non Refund"] = 1
    elif deposit_type == "Refundable":
        input_df["deposit_type_Refundable"] = 1

    # ==========================
    # Prediction
    # ==========================

prediction = model.predict(input_df)[0]
probability = model.predict_proba(input_df)[0]

if prediction == 1:
    confidence = probability[1] * 100
    st.error("❌ Booking Will Be Cancelled")
    st.write(f"### Confidence: {confidence:.2f}%")
else:
    confidence = probability[0] * 100
    st.success("✅ Booking Will NOT Be Cancelled")
    st.write(f"### Confidence: {confidence:.2f}%")