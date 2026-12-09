from tkinter import Image

import streamlit as st
import cv2
import numpy as np
import csv
import os
import pandas as pd
from PIL import Image 

from src.image_processing import process_image
from src.text_extraction import extract_text
from src.contact_extraction import extract_contact_details

st.set_page_config(
    page_title="Business Card Scanner",
    page_icon="📇",
    layout="wide"
)

st.title("📇 Business Card Scanner")
st.caption("Smart Contact Extraction & Management System")

csv_file = "output/contacts.csv"

if os.path.exists(csv_file):
    df = pd.read_csv(csv_file, dtype=str).fillna("")
    total_contacts = len(df)
else:
    total_contacts = 0

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Saved Contacts", total_contacts)

with col2:
    st.metric("Project Status", "Active")
    
    st.divider()

st.subheader("🔍 Search Contact")

search_name = st.text_input(
    "Search by Name or Mobile Number"
)

if os.path.exists(csv_file):

    df = pd.read_csv(csv_file, dtype=str).fillna("")

    if search_name:

        results = df[
            df["Name"].str.contains(search_name, case=False, na=False) |
            df["Mobile"].str.contains(search_name, case=False, na=False)
        ]

        st.dataframe(results, use_container_width=True)

        if results.empty:
            st.warning("No matching contact found.")

    else:
        st.info("Enter a name or mobile number to search.")

uploaded_file = st.file_uploader(
    "Upload Business Card",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file is not None:

    uploaded_image = Image.open(uploaded_file).convert("RGB")

    image = cv2.cvtColor(
        np.array(uploaded_image),
        cv2.COLOR_RGB2BGR
    )

    st.image(uploaded_image, caption="Uploaded Business Card")

    if st.button("Extract Details"):
        
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        text = extract_text(gray)

        details = extract_contact_details(text)

        st.session_state["raw_text"] = text
        st.session_state["email"] = (
            details["email"][0] if details["email"] else ""
        )
        st.session_state["phone"] = (
            details["phone"][0] if details["phone"] else ""
        )

        st.success("Text extraction completed!")

if "raw_text" in st.session_state:

    st.subheader("Extracted Text")
    st.text(st.session_state["raw_text"])

    st.subheader("Edit Contact Details")

    name = st.text_input("Name", "Mit Makwana")

    phone = st.text_input(
        "Mobile Number",
        st.session_state.get("phone", "")
    )

    email = st.text_input(
        "Email Address",
        st.session_state.get("email", "")
    )

    website = st.text_input("Website", "")

    if st.button("Save Details"):

        os.makedirs("output", exist_ok=True)

        file_exists = os.path.isfile("output/contacts.csv")

        with open(
            "output/contacts.csv",
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "Name",
                    "Mobile",
                    "Email",
                    "Website"
                ])

            writer.writerow([
                name,
                phone,
                email,
                website
            ])

        st.success("Contact saved successfully!")
        

        
        
        st.divider()

st.subheader("Saved Contacts")

csv_file = "output/contacts.csv"

if os.path.exists(csv_file):

    df = pd.read_csv(csv_file, dtype=str).fillna("")

    st.dataframe(df, use_container_width=True)

    with open(csv_file, "rb") as file:
        st.download_button(
            label="Download Contacts CSV",
            data=file,
            file_name="contacts.csv",
            mime="text/csv"
        )

else:
    st.info("No contacts saved yet.")
        
st.divider()

st.subheader("Edit Saved Contact")

csv_file = "output/contacts.csv"

if os.path.exists(csv_file):

    df = pd.read_csv(csv_file, dtype=str).fillna("")

    if not df.empty:

        selected_index = st.selectbox(
            "Select Contact",
            df.index,
            format_func=lambda i: df.loc[i, "Name"]
        )

        selected_contact = df.loc[selected_index]

        edit_name = st.text_input(
            "Edit Name",
            str(selected_contact["Name"]),
            key=f"edit_name_{selected_index}"
        )

        edit_phone = st.text_input(
            "Edit Mobile",
            str(selected_contact["Mobile"]),
            key=f"edit_phone_{selected_index}"
        )

        edit_email = st.text_input(
            "Edit Email",
            str(selected_contact["Email"]),
            key=f"edit_email_{selected_index}"
        )

        edit_website = st.text_input(
            "Edit Website",
            str(selected_contact["Website"]),
            key=f"edit_website_{selected_index}"
        )

if st.button("Update Contact"):

    df.loc[selected_index, "Name"] = edit_name
    df.loc[selected_index, "Mobile"] = edit_phone
    df.loc[selected_index, "Email"] = edit_email
    df.loc[selected_index, "Website"] = edit_website

    df.to_csv(csv_file, index=False)

    st.session_state["update_success"] = True

    st.rerun()

if st.session_state.get("update_success", False):
    st.success("Contact updated successfully!")
    
    st.divider()

st.subheader("Delete Saved Contact")

if os.path.exists(csv_file):

    df = pd.read_csv(csv_file, dtype=str).fillna("")

    if not df.empty:

        delete_index = st.selectbox(
            "Select Contact to Delete",
            df.index,
            format_func=lambda i: df.loc[i, "Name"],
            key=f"delete_contact_{selected_index}"
        )

        if st.button("Delete Contact"):

            df = df.drop(delete_index)

            df.to_csv(csv_file, index=False)

            st.success("Contact deleted successfully!")

            st.rerun()

    else:
        st.info("No contacts available.")

else:
    st.info("Contacts file not found.")