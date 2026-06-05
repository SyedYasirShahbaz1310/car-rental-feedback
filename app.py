import streamlit as st
import smtplib
from email.mime.text import MIMEText
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# 1. NLTK Lexicon Download (Sentiment check karne ke liye zaroori hai)
@st.cache_resource
def download_nltk_data():
    nltk.download('vader_lexicon')

download_nltk_data()
sia = SentimentIntensityAnalyzer()

# 2. Alert Email Function (Manager ko foran call karne ke liye)
def send_alert_to_manager(customer_name, phone, car_model, rating, review_text):
    # Sender Information (Aapka system email)
    sender_email = "official.syedyasirshahbaz@gmail.com" 
    sender_password = "etyj dnix yroo crhd"  # Gmail se generate hone wala Security App Password
    
    # Receiver Information (Dubai Car Rental ke Manager ka Email)
    manager_email = "yasirshahbaz0843@gmail.com" 
    
    # Email ka body message (Highly professional format)
    # Anti-Spam Subject Line (Clean and Professional)
    subject_line = f"Internal Feedback Notification: {car_model} - Rating: {rating}/5"
    
    # Professional HTML Body Design (Brings email out of Spam)
    html_content = f"""
    <html>
        <body style="font-family: Arial, sans-serif; color: #333333; line-height: 1.6;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #eeeeee; border-radius: 10px;">
                
                <h2 style="color: #d9534f; border-bottom: 2px solid #d9534f; padding-bottom: 10px; margin-top: 0;">
                    🚗 Low Customer Rating Notification
                </h2>
                <p style="font-size: 15px;">Dear Manager,</p>
                <p style="font-size: 14px; color: #555555;">
                    A customer has just submitted feedback via the QR system that requires your attention. Please find the details below:
                </p>
                
                <table style="width: 100%; border-collapse: collapse; margin: 20px 0;">
                    <tr style="background-color: #f9f9f9;">
                        <td style="padding: 10px; border: 1px solid #dddddd; font-weight: bold; width: 35%;">Customer Name:</td>
                        <td style="padding: 10px; border: 1px solid #dddddd;">{customer_name}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; border: 1px solid #dddddd; font-weight: bold;">WhatsApp / Phone:</td>
                        <td style="padding: 10px; border: 1px solid #dddddd;">{phone}</td>
                    </tr>
                    <tr style="background-color: #f9f9f9;">
                        <td style="padding: 10px; border: 1px solid #dddddd; font-weight: bold;">Rented Vehicle:</td>
                        <td style="padding: 10px; border: 1px solid #dddddd;">{car_model}</td>
                    </tr>
                    <tr>
                        <td style="padding: 10px; border: 1px solid #dddddd; font-weight: bold;">Score Given:</td>
                        <td style="padding: 10px; border: 1px solid #dddddd; color: #d9534f; font-weight: bold;">{rating} / 5 Stars</td>
                    </tr>
                </table>
                
                <div style="background-color: #fff3f3; border-left: 4px solid #d9534f; padding: 15px; margin: 20px 0; border-radius: 4px;">
                    <h4 style="margin: 0 0 10px 0; color: #d9534f;">Customer Remarks:</h4>
                    <p style="margin: 0; font-style: italic; color: #555555;">"{review_text}"</p>
                </div>
                
                <p style="font-size: 13px; color: #777777; margin-top: 30px; border-top: 1px solid #eeeeee; padding-top: 10px;">
                    *Action Required: Please review this internally and contact the client directly if needed to prevent a public review.
                </p>
            </div>
        </body>
    </html>
    """
    
    # Anti-Spam Headers Integration
    from email.mime.multipart import MIMEMultipart
    msg = MIMEMultipart('alternative')
    msg['Subject'] = subject_line
    msg['From'] = f"Rental Feedback System <{sender_email}>" # Display Name add kiya
    msg['To'] = manager_email
    
    # HTML content attach karein
    msg.attach(MIMEText(html_content, 'html'))
    
    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, manager_email, msg.as_string())
        return True
    except Exception as e:
        return False

# 3. Streamlit UI (Frontend Dashboard Design)
st.set_page_config(page_title="Luxury Car Rental Feedback", page_icon="🚗", layout="centered")

# Company Logo Space / Header
st.title("🚗 Luxury Car Rental Dubai")
st.subheader("Help Us Improve Your Driving Experience")
st.write("Thank you for choosing us. Please share your valuable feedback below.")

st.markdown("---")

# Input Form Fields
name = st.text_input("Full Name *")
phone = st.text_input("WhatsApp / Phone Number (with Country Code) *")
car_model = st.selectbox(
    "Which car did you rent?",
    ["Lamborghini Huracan", "Ferrari F8", "Rolls Royce Cullinan", "Range Rover SVR", "Mercedes G63 AMG", "Other / Economy Class"]
)

rating = st.slider("Rate your overall experience (1 = Poor, 5 = Excellent) ⭐", 1, 5, 5)
review_text = st.text_area("Tell us about your experience (Car condition, staff behavior, delivery time, etc.) *")

# Submit Button Logic
if st.button("Submit Feedback"):
    if not name or not phone or not review_text:
        st.error("Please fill in all the required fields marked with *")
    else:
        # Sentiment Analysis check karein background mein
        sentiment_score = sia.polarity_scores(review_text)
        
        # GATEKEEPER LOGIC: Agar rating 4-5 hai aur review positive hai
        if rating >= 4 and sentiment_score['compound'] >= 0.05:
            st.success(f"Thank you, {name}! We are thrilled to hear you had a great experience with the {car_model}!")
            
            # Client ke asli Google Maps ka Link yahan aega (E.g., Diamond Lease Car Rental, Sphinx, etc.)
            google_maps_review_url = "https://maps.google.com" 
            
            st.markdown("### 🎉 Claim Your Reward!")
            st.write("Since you loved our service, please take 10 seconds to share it on Google Maps. Show the next screen to the counter agent to get **10% OFF** on your current or next rental!")
            st.markdown(f"[👉 Click Here to Post on Google Maps]({google_maps_review_url})")
            
        # GATEKEEPER LOGIC: Agar customer naraz hai (1-3 stars ya negative text)
        else:
            st.warning("Thank you for your feedback. We regret that your experience did not meet your expectations.")
            
            with st.spinner("Connecting with the manager..."):
                # Backend par manager ko email chali jayegi bina customer ko pta chale
                email_sent = send_alert_to_manager(name, phone, car_model, rating, review_text)
                
            st.info("ℹ️ Our Customer Relations Manager has been flagged on this issue. We are reviewing the details and someone will contact you on WhatsApp within 10-15 minutes to resolve this and offer compensation.")