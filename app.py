import streamlit as st  # Import the app library.
st.title('UCREL discourse')  # Display the title.
text = st.text_area("Enter passage", 'Ali bought a book. He read it.')  # Store the passage.
mode = st.radio("Mode", ["Manual", "Automatic"])  # Choose annotation mode.
tags = ['REF: Reference', 'REL: Relation', 'Unknown']  # Store the available categories.
first = st.text_input("Source span", "Ali")  # Enter the source span.
span = st.text_input("Target span", "He")  # Enter the target span.
def predict(text, span):  # Define a simple prediction function.
    t = text.lower().strip()  # Normalize the passage.
    s = span.lower().strip()  # Normalize the selected span or cue.
    if not s:  # Check for empty input.
        return "Unknown"  # Do not predict without input.
    if s in ["he", "she", "it", "they", "this", "that"]:  # Look for a reference cue.
        return "REF: Reference"  # Suggest a reference link, not verified coreference.
    if any(w in s.split() for w in ["because", "but", "however", "therefore", "and"]):  # Look for a relation cue.
        return "REL: Relation"  # Suggest a discourse relation.
    return "Unknown"  # Mark unsupported patterns.
tag = predict(text, span) if mode == "Automatic" else st.selectbox("Category", tags, index=len(tags)-1)  # Predict or select a category.
if st.button("Show annotation"):  # Wait for the user to request results.
    st.table([{"Source": first, "Target": span, "Category": tag}])  # Display the annotation dictionary.
