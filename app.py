# app.py

import streamlit as st
import re
import nltk
from nltk.tokenize import word_tokenize
from bias_words import male_coded_words, female_coded_words

# Make sure to have the bias_words.py file with your lists
# male_coded_words = ["assertive", "competitive", "dominant", "leader"]
# female_coded_words = ["supportive", "nurture", "collaborative", "harmony"]

# Download NLTK data if not already present
try:
    nltk.data.find('tokenizers/punkt')
except nltk.downloader.DownloadError:
    nltk.download('punkt')

st.set_page_config(page_title="JD Gender Bias Detector", layout="centered")

st.title("👩‍💼 Gender Bias Detector in Job Descriptions")
st.markdown("""
This tool scans job descriptions for gender-coded words based on established linguistic studies. 
**Goal:** Promote inclusive and unbiased hiring practices aligned with **SDG 5 - Gender Equality**.
""")

# Input
jd_text = st.text_area("📄 Paste the Job Description Here:", height=300)

# Process
def detect_bias(text):
    tokens = word_tokenize(text.lower())
    
    male_patterns = [w.lower() for w in male_coded_words]
    female_patterns = [w.lower() for w in female_coded_words]
    
    male_found = set([word for word in tokens if word in male_patterns])
    female_found = set([word for word in tokens if word in female_patterns])
    
    return male_found, female_found

# Function to highlight words
def highlight_words(text, male_words, female_words):
    highlighted_text = text
    
    # Sort words by length in descending order to avoid issues with substrings
    all_words = sorted(list(male_words | female_words), key=len, reverse=True)
    
    for word in all_words:
        # Use regex to find and replace whole words (case-insensitive)
        pattern = r'\b(' + re.escape(word) + r')\b'
        
        if word in male_words:
            # Use HTML and CSS for highlighting
            highlighted_text = re.sub(pattern, r'<span style="background-color: #d1e2f3; padding: 2px; border-radius: 3px;">\1</span>', highlighted_text, flags=re.IGNORECASE)
        elif word in female_words:
            highlighted_text = re.sub(pattern, r'<span style="background-color: #f7d1e8; padding: 2px; border-radius: 3px;">\1</span>', highlighted_text, flags=re.IGNORECASE)
            
    return highlighted_text

if st.button("🔍 Analyze"):
    if jd_text.strip() == "":
        st.warning("Please paste a job description.")
    else:
        male_words, female_words = detect_bias(jd_text)
        total_found = len(male_words) + len(female_words)

        st.subheader("🔎 Results:")
        
        if total_found == 0:
            st.success("✅ No strongly gender-coded words detected. Looks neutral!")
        else:
            highlighted_output = highlight_words(jd_text, male_words, female_words)
            st.markdown(f"**Original Job Description with highlights:**")
            st.markdown(highlighted_output, unsafe_allow_html=True)
            
            st.markdown("---")
            st.subheader("Summary of Findings:")
            if male_words:
                st.error(f"👨‍💼 **Male-coded words found:** {', '.join(sorted(male_words))}")
            if female_words:
                st.warning(f"👩‍💼 **Female-coded words found:** {', '.join(sorted(female_words))}")
            
            st.markdown("👉 Consider using more neutral terms to promote inclusivity.")

st.markdown("---")
st.markdown("Made with ❤️ for SDG 5 - Gender Equality")