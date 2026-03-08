import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime, timedelta

# --- Configuration ---
st.set_page_config(page_title="Digital Farm Management Portal", page_icon="🌾", layout="wide", initial_sidebar_state="expanded")

# --- Custom Styling ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Outfit', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Ultimate Premium Light Green Background */
    .stApp {
        background-color: #F0FDF4; /* Base Light Green */
        background-image: 
            radial-gradient(circle at 15% 50%, rgba(34, 197, 94, 0.1), transparent 25%),
            radial-gradient(circle at 85% 30%, rgba(134, 239, 172, 0.15), transparent 25%);
        background-attachment: fixed;
    }

    /* Premium Light Glassmorphism Cards */
    [data-testid="stForm"] {
        background: rgba(255, 255, 255, 0.85);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border-radius: 16px;
        box-shadow: 0 4px 20px -1px rgba(22, 101, 52, 0.08); /* Soft green shadow */
        border: 1px solid rgba(134, 239, 172, 0.6); /* Soft green border */
        border-top: 4px solid #166534; /* Dark green accent line */
        padding: 2.5rem 2rem;
        transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);
    }
    [data-testid="stForm"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 12px 30px -5px rgba(22, 101, 52, 0.12);
        background: rgba(255, 255, 255, 0.95);
    }

    /* Vibrant Metrics Cards */
    [data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(12px);
        padding: 24px;
        border-radius: 16px;
        box-shadow: 0 4px 15px -2px rgba(22, 101, 52, 0.06);
        border: 1px solid rgba(187, 247, 208, 0.8);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
        border-left: 5px solid #22C55E;
    }
    [data-testid="stMetric"]:hover {
        transform: translateY(-4px);
        box-shadow: 0 10px 25px -5px rgba(22, 101, 52, 0.15);
        border: 1px solid rgba(34, 197, 94, 0.4);
        background: #FFFFFF;
        border-left: 5px solid #166534;
    }
    [data-testid="stMetricValue"] {
        font-weight: 700;
        color: #064E3B !important; /* Extremely dark green */
    }

    /* Smooth Typography Animations */
    @keyframes fadeInUp {
        0% {
            opacity: 0;
            transform: translateY(15px);
        }
        100% {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Typography & Headers - Sleek & Modern */
    h1 {
        font-weight: 700 !important;
        letter-spacing: -0.02em;
        background: linear-gradient(135deg, #064E3B, #15803D);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
        animation: fadeInUp 0.8s ease-out forwards;
        transition: all 0.5s ease;
    }
    h1:hover {
        transform: scale(1.01) translateY(-2px);
        filter: drop-shadow(0 5px 15px rgba(34, 197, 94, 0.2));
    }
    h2, h3, h4 {
        color: #14532D !important;
        font-weight: 600 !important;
        letter-spacing: -0.01em;
        animation: fadeInUp 0.8s ease-out forwards;
        animation-delay: 0.1s;
        opacity: 0; /* Starts hidden to let animation fade it in */
    }
    
    /* Vibrant Green Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #15803D 0%, #166534 100%); /* Deep Green */
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 8px;
        padding: 0.6rem 1.5rem;
        font-weight: 600;
        box-shadow: 0 4px 12px rgba(21, 128, 61, 0.2);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275); /* Bouncy float transition */
    }
    .stButton > button:hover {
        transform: translateY(-5px) !important;
        box-shadow: 0 12px 24px rgba(21, 128, 61, 0.45) !important;
        background: linear-gradient(135deg, #166534 0%, #14532D 100%);
        filter: brightness(1.1);
    }
    .stButton > button:active {
        transform: translateY(0px) scale(0.95);
    }
    
    /* Elegant Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: transparent;
        border-bottom: 2px solid #BBF7D0;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: transparent;
        border-radius: 6px 6px 0 0;
        padding: 12px 24px;
        border: none;
        color: #166534;
        font-weight: 500;
        transition: all 0.2s ease;
    }
    .stTabs [data-baseweb="tab"]:hover {
        color: #064E3B;
        background: rgba(187, 247, 208, 0.4);
    }
    .stTabs [aria-selected="true"] {
        color: #064E3B !important;
        background: #DCFCE7; /* Pale green active tab */
        border-bottom: 3px solid #15803D !important;
        font-weight: 700;
    }
    
    /* Professional Tables */
    [data-testid="stDataFrame"] {
        background: #FFFFFF !important;
        border-radius: 12px;
        overflow: hidden;
        border: 1px solid #BBF7D0;
        box-shadow: 0 4px 15px rgba(22, 101, 52, 0.05);
    }
    
    /* Sidebar Styling - Dark Mode */
    [data-testid="stSidebar"] {
        background: #064E3B !important; /* Extremely Dark Green */
        color: #FFFFFF !important;
        border-right: 1px solid #166534;
    }
    
    /* Sidebar Text and Icons */
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] span,
    [data-testid="stSidebar"] label {
        color: #ECFDF5 !important; /* Very Light Green/White */
    }

    /* Sidebar Radio Buttons - Interactive Hover */
    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        transition: all 0.3s ease;
        padding: 5px 10px;
        border-radius: 6px;
        cursor: pointer;
    }
    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
        background: rgba(255, 255, 255, 0.1);
        transform: translateX(5px);
        color: #FFFFFF !important;
    }

    /* Sidebar Headings Override & Hover */
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3 {
        background: none !important;
        -webkit-text-fill-color: #ECFDF5 !important;
        color: #ECFDF5 !important;
        opacity: 1 !important;
        text-shadow: none !important;
        transition: all 0.4s ease;
    }
    [data-testid="stSidebar"] h1:hover, 
    [data-testid="stSidebar"] h2:hover, 
    [data-testid="stSidebar"] h3:hover {
        transform: scale(1.02);
        filter: brightness(1.2);
    }

    /* Sidebar Toggle Button Visibility & Interaction */
    [data-testid="stSidebarCollapseButton"] button,
    [data-testid="stSidebarHeader"] button {
        fill: #FFFFFF !important;
        color: #FFFFFF !important;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
    }
    
    [data-testid="stSidebarCollapseButton"] button:hover,
    [data-testid="stSidebarHeader"] button:hover {
        background: rgba(255, 255, 255, 0.15) !important;
        transform: scale(1.15) !important;
        box-shadow: 0 0 15px rgba(255, 255, 255, 0.2) !important;
    }
    
    /* Target the floating expand button when sidebar is closed */
    [data-testid="stSidebarHeader"] button svg {
        fill: #FFFFFF !important;
    }

    /* Moving Leaves Animation */
    @keyframes fall {
        0% {
            top: -10%;
            transform: translateX(0) rotate(0deg);
            opacity: 0;
        }
        10% {
            opacity: 0.8;
        }
        90% {
            opacity: 0.8;
        }
        100% {
            top: 110%;
            transform: translateX(100px) rotate(360deg);
            opacity: 0;
        }
    }

    @keyframes sway {
        0%, 100% {
            transform: translateX(0);
        }
        50% {
            transform: translateX(50px);
        }
    }

    .leaf {
        position: fixed;
        width: 40px;
        height: 40px;
        background-image: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="%2322C55E" opacity="0.4"><path d="M17,8C8,10 5.9,16.17 3.82,21.34L5.71,22L6.66,19.7C7.14,19.87 7.64,20 8,20C19,20 22,3 22,3C21,5 14,5.25 9,6.25C4,7.25 2,11.5 2,13.5C2,15.5 3.75,17.25 3.75,17.25C7,8 17,8 17,8Z"/></svg>');
        background-size: contain;
        background-repeat: no-repeat;
        z-index: -1;
        pointer-events: none;
        animation: fall 10s linear infinite, sway 3s ease-in-out infinite alternate;
    }
</style>
""", unsafe_allow_html=True)

# --- Leaf Animation Particles ---
leaves_html = "".join([
    f'<div class="leaf" style="left: {i*5}%; animation-delay: {i*0.5}s; animation-duration: {8+i%5}s;"></div>'
    for i in range(1, 20)
])
st.markdown(leaves_html, unsafe_allow_html=True)

# --- Database Connection and Setup ---
def get_db_connection():
    conn = sqlite3.connect('farm_portal.db', check_same_thread=False)
    # Enable row factory to access columns by name
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    c = conn.cursor()
    # Users Table
    c.execute('''CREATE TABLE IF NOT EXISTS users (
                    username TEXT PRIMARY KEY,
                    password TEXT)''')
    # Default admin
    c.execute("INSERT OR IGNORE INTO users (username, password) VALUES ('admin', 'admin123')")
    
    # Animals Table
    c.execute('''CREATE TABLE IF NOT EXISTS animals (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    animal_id TEXT UNIQUE,
                    type TEXT,
                    age INTEGER,
                    health_status TEXT,
                    date_added TEXT)''')
                    
    # Vaccinations Table
    c.execute('''CREATE TABLE IF NOT EXISTS vaccinations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    animal_id TEXT,
                    vaccine_name TEXT,
                    date_administered TEXT,
                    next_due_date TEXT)''')
                    
    # Biosecurity Events
    c.execute('''CREATE TABLE IF NOT EXISTS biosecurity_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    event_type TEXT,
                    description TEXT,
                    status TEXT,
                    score INTEGER,
                    date_logged TEXT)''')
                    
    # Activity Log
    c.execute('''CREATE TABLE IF NOT EXISTS activity_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    activity TEXT,
                    date_logged TEXT)''')
    
    conn.commit()
    conn.close()

def log_activity(activity_desc):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("INSERT INTO activity_logs (activity, date_logged) VALUES (?, ?)", 
             (activity_desc, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()

# --- Authentication Bypass (Login Page Removed) ---
def check_login():
    st.session_state["logged_in"] = True
    if "username" not in st.session_state:
        st.session_state["username"] = "Admin"
    return True

# --- Helper Functions ---
def get_animal_counts():
    conn = get_db_connection()
    total_pigs_row = conn.execute("SELECT COUNT(*) FROM animals WHERE type='Pig'").fetchone()
    total_poultry_row = conn.execute("SELECT COUNT(*) FROM animals WHERE type='Poultry'").fetchone()
    sick_animals_row = conn.execute("SELECT COUNT(*) FROM animals WHERE health_status='Sick'").fetchone()
    
    total_pigs = total_pigs_row[0] if total_pigs_row else 0
    total_poultry = total_poultry_row[0] if total_poultry_row else 0
    sick_animals = sick_animals_row[0] if sick_animals_row else 0
    conn.close()
    return total_pigs, total_poultry, sick_animals

# --- Pages ---
def dashboard_page():
    st.markdown("<h1 style='text-align: center; color: #064E3B;'>📊 Executive Farm Dashboard</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #166534; font-size: 1.1rem; margin-bottom: 2rem;'>Real-time overview of farm statistics, health metrics, and biosecurity compliance.</p>", unsafe_allow_html=True)
    
    total_pigs, total_poultry, sick_animals = get_animal_counts()
    
    conn = get_db_connection()
    avg_score_row = conn.execute("SELECT AVG(score) FROM biosecurity_events").fetchone()[0]
    avg_score = round(avg_score_row, 1) if avg_score_row else 100.0
    conn.close()
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Pigs 🐖", total_pigs)
    with col2:
        st.metric("Total Poultry 🐔", total_poultry)
    with col3:
        st.metric("Animals in Care 🏥", sick_animals, delta_color="inverse")
    with col4:
        st.metric("Biosecurity Rating 🛡️", f"{avg_score}%")
        
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    left_col, right_col = st.columns([1.5, 1])
    
    with left_col:
        st.markdown("<h3 style='color: #14532D;'>Livestock Distribution</h3>", unsafe_allow_html=True)
        if total_pigs > 0 or total_poultry > 0:
            df_counts = pd.DataFrame({"Type": ["Pigs", "Poultry"], "Count": [total_pigs, total_poultry]})
            st.bar_chart(df_counts.set_index("Type"), color="#22C55E")
        else:
            st.info("No livestock data available yet. Head to Animal Management to add animals.")
            
    with right_col:
        st.markdown("<h3 style='color: #14532D;'>Biosecurity Health</h3>", unsafe_allow_html=True)
        
        score_color = "#16A34A" if avg_score >= 80 else "#D97706" if avg_score >= 60 else "#DC2626"
        st.markdown(f"""
        <div style="background-color: white; padding: 20px; border-radius: 12px; border: 1px solid #BBF7D0; text-align: center; box-shadow: 0 4px 10px rgba(22, 101, 52, 0.05); margin-bottom: 2rem;">
            <h4 style="margin-bottom: 5px; color: #14532D;">Compliance Score</h4>
            <h1 style="color: {score_color}; font-size: 3.5rem; margin: 0; text-shadow: 2px 2px 4px rgba(0,0,0,0.1);">{avg_score}%</h1>
            <p style="color: #6B7280; font-size: 0.9rem; margin-top: 5px;">Target: &gt; 90%</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<h3 style='color: #14532D;'>Active Health Alerts 🚨</h3>", unsafe_allow_html=True)
        conn = get_db_connection()
        df_sick = pd.read_sql_query("SELECT animal_id as 'ID', type as 'Category', health_status as 'Status' FROM animals WHERE health_status != 'Healthy'", conn)
        conn.close()
        
        if not df_sick.empty:
            st.dataframe(
                df_sick, 
                width="stretch",
                hide_index=True,
                column_config={
                    "Status": st.column_config.TextColumn("Status", help="Current animal state")
                }
            )
        else:
            st.success("✨ All operations normal. Zero health alerts.")

def animal_management_page():
    st.markdown("<h1 style='text-align: center; color: #064E3B; border-bottom: 2px solid #22C55E; padding-bottom: 10px; margin-bottom: 20px;'>🐖🐔 Animal Management</h1>", unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["View Animals", "Add New Animal", "Update Health Status"])
    
    conn = get_db_connection()
    
    with tab1:
        st.markdown("<h3 style='color: #14532D; margin-top: 1rem;'>Animal Records</h3>", unsafe_allow_html=True)
        df_animals = pd.read_sql_query("SELECT id, animal_id as 'ID', type as 'Category', age AS 'Age (Mo/Wk)', health_status as 'Health Status', date_added as 'Added On' FROM animals", conn)
        st.dataframe(
            df_animals, 
            width="stretch", 
            hide_index=True,
            column_config={
                "id": None,
                "Health Status": st.column_config.TextColumn("Health Status", help="Current animal state")
            }
        )
        
    with tab2:
        st.markdown("<h3 style='color: #14532D; margin-top: 1rem;'>Add New Animal</h3>", unsafe_allow_html=True)
        with st.form("add_animal_form"):
            a_id = st.text_input("Animal ID (e.g., PG-001, PT-100)")
            a_type = st.selectbox("Animal Type", ["Pig", "Poultry"])
            a_age = st.number_input("Age (in months for pigs, weeks for poultry)", min_value=0, max_value=200)
            a_health = st.selectbox("Initial Health Status", ["Healthy", "Sick", "Observation"])
            
            if st.form_submit_button("Add Animal"):
                if a_id:
                    try:
                        c = conn.cursor()
                        c.execute("INSERT INTO animals (animal_id, type, age, health_status, date_added) VALUES (?, ?, ?, ?, ?)",
                                  (a_id, a_type, a_age, a_health, datetime.now().strftime("%Y-%m-%d")))
                        conn.commit()
                        log_activity(f"Added new {a_type} with ID: {a_id}")
                        st.success(f"Animal {a_id} added successfully!")
                    except sqlite3.IntegrityError:
                        st.error("Animal ID already exists!")
                else:
                    st.error("Animal ID is required!")
                    
    with tab3:
        st.markdown("<h3 style='color: #14532D; margin-top: 1rem;'>Update Health Status</h3>", unsafe_allow_html=True)
        animal_list = [row['animal_id'] for row in conn.execute("SELECT animal_id FROM animals").fetchall()]
        if animal_list:
            with st.form("update_animal_form"):
                u_id = st.selectbox("Select Animal ID", animal_list)
                u_health = st.selectbox("New Health Status", ["Healthy", "Sick", "Observation", "Deceased", "Sold"])
                
                if st.form_submit_button("Update Status"):
                    c = conn.cursor()
                    if u_health in ["Deceased", "Sold"]:
                        c.execute("DELETE FROM animals WHERE animal_id=?", (u_id,))
                        log_activity(f"Removed animal {u_id} due to status: {u_health}")
                    else:
                        c.execute("UPDATE animals SET health_status=? WHERE animal_id=?", (u_health, u_id))
                        log_activity(f"Updated health status of {u_id} to {u_health}")
                    conn.commit()
                    st.success(f"Status updated successfully for {u_id}!")
        else:
            st.info("No animals available to update.")
            
    conn.close()

def vaccination_tracker_page():
    st.markdown("<h1 style='text-align: center; color: #064E3B; border-bottom: 2px solid #22C55E; padding-bottom: 10px; margin-bottom: 20px;'>💉 Vaccination Tracker</h1>", unsafe_allow_html=True)
    
    conn = get_db_connection()
    animal_list = [row['animal_id'] for row in conn.execute("SELECT animal_id FROM animals").fetchall()]
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("<h3 style='color: #14532D; margin-top: 1rem;'>Record Vaccination</h3>", unsafe_allow_html=True)
        with st.form("vaccine_form"):
            v_animal = st.selectbox("Target Animal", animal_list) if animal_list else st.selectbox("Target Animal", ["No animals available"])
            v_name = st.text_input("Vaccine Name")
            v_date = st.date_input("Date Administered", datetime.today())
            v_next = st.date_input("Next Due Date", datetime.today() + timedelta(days=90))
            
            if st.form_submit_button("Save Record"):
                if animal_list and v_name:
                    c = conn.cursor()
                    c.execute("INSERT INTO vaccinations (animal_id, vaccine_name, date_administered, next_due_date) VALUES (?, ?, ?, ?)",
                              (v_animal, v_name, v_date.strftime("%Y-%m-%d"), v_next.strftime("%Y-%m-%d")))
                    conn.commit()
                    log_activity(f"Administered {v_name} to {v_animal}")
                    st.success("Vaccination recorded successfully!")
                else:
                    st.error("Please fill required fields and ensure animals exist.")
                    
    with col2:
        st.markdown("<h3 style='color: #14532D;'>Upcoming / Overdue Vaccinations</h3>", unsafe_allow_html=True)
        today_str = datetime.today().strftime("%Y-%m-%d")
        df_upcoming = pd.read_sql_query(f"SELECT animal_id as 'Animal ID', vaccine_name as 'Vaccine', next_due_date as 'Due Date' FROM vaccinations WHERE next_due_date >= '{today_str}' ORDER BY next_due_date ASC", conn)
        df_overdue = pd.read_sql_query(f"SELECT animal_id as 'Animal ID', vaccine_name as 'Vaccine', next_due_date as 'Due Date' FROM vaccinations WHERE next_due_date < '{today_str}' ORDER BY next_due_date DESC", conn)
        
        if not df_overdue.empty:
            st.error("🚨 Overdue Vaccinations!")
            st.dataframe(df_overdue, width="stretch", hide_index=True)
            
        st.success("📅 Upcoming Vaccinations")
        st.dataframe(df_upcoming, width="stretch", hide_index=True)
        
        st.markdown("<h3 style='color: #14532D; margin-top: 2rem;'>Full Vaccination History</h3>", unsafe_allow_html=True)
        df_history = pd.read_sql_query("SELECT animal_id as 'Animal ID', vaccine_name as 'Vaccine', date_administered as 'Administered On', next_due_date as 'Next Due' FROM vaccinations ORDER BY date_administered DESC", conn)
        st.dataframe(df_history, width="stretch", hide_index=True)

    conn.close()

def biosecurity_checklist_page():
    st.markdown("<h1 style='text-align: center; color: #064E3B; border-bottom: 2px solid #22C55E; padding-bottom: 10px; margin-bottom: 20px;'>🛡️ Biosecurity Checklist</h1>", unsafe_allow_html=True)
    
    st.markdown("<p style='text-align: center; color: #166534; font-size: 1.1rem;'>Ensure strict adherence to farm hygiene and biosecurity protocols.</p>", unsafe_allow_html=True)
    conn = get_db_connection()
    c = conn.cursor()
    
    tab1, tab2, tab3 = st.tabs(["Routine Checklists", "Visitor Log", "History Logs"])
    
    with tab1:
        st.markdown("<h3 style='color: #14532D; margin-top: 1rem;'>Farm Sanitation & Quality Control</h3>", unsafe_allow_html=True)
        with st.form("checklist_form"):
            st.write("Mark completed tasks for today:")
            eq_sanitation = st.checkbox("Equipment sanitation completed")
            farm_hygiene = st.checkbox("Sheds and farm perimeter cleaned")
            feed_water = st.checkbox("Feed and water quality inspected")
            isolation = st.checkbox("Sick animals isolated effectively")
            
            notes = st.text_area("Additional Notes (Optional)")
            
            if st.form_submit_button("Submit Daily Checklist"):
                score = (eq_sanitation + farm_hygiene + feed_water + isolation) * 25
                desc = f"Eq: {eq_sanitation}, Hyg: {farm_hygiene}, FW: {feed_water}, Iso: {isolation}. Notes: {notes}"
                c.execute("INSERT INTO biosecurity_events (event_type, description, status, score, date_logged) VALUES (?, ?, ?, ?, ?)",
                          ("Daily Checklist", desc, "Completed", score, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
                conn.commit()
                log_activity(f"Submitted daily biosecurity checklist. Score: {score}")
                st.success(f"Checklist submitted! Compliance Score: {score}%")
                
    with tab2:
        st.markdown("<h3 style='color: #14532D; margin-top: 1rem;'>Visitor Entry Log</h3>", unsafe_allow_html=True)
        with st.form("visitor_form"):
            vis_name = st.text_input("Visitor Name/Company")
            vis_reason = st.text_input("Reason for Visit")
            vis_sanitized = st.radio("Did visitor go through sanitation protocol (e.g. boot dip)?", ["Yes", "No"])
            
            if st.form_submit_button("Log Visitor"):
                if vis_name:
                    score = 100 if vis_sanitized == "Yes" else 0
                    desc = f"Visitor: {vis_name}, Protocol Followed: {vis_sanitized}. Reason: {vis_reason}"
                    c.execute("INSERT INTO biosecurity_events (event_type, description, status, score, date_logged) VALUES (?, ?, ?, ?, ?)",
                              ("Visitor Log", desc, "Logged", score, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
                    conn.commit()
                    log_activity(f"Logged visitor: {vis_name}")
                    if vis_sanitized == "No":
                        st.warning("Warning: Visitor bypassed sanitation.")
                    else:
                        st.success("Visitor logged successfully with sanitation protocols followed.")
                else:
                    st.error("Visitor Name is required.")
                    
    with tab3:
        st.subheader("Biosecurity Event History")
        df_events = pd.read_sql_query("SELECT date_logged as 'Date', event_type as 'Event', status as 'Status', score as 'Score', description as 'Details' FROM biosecurity_events ORDER BY id DESC", conn)
        st.dataframe(
            df_events, 
            width="stretch", 
            hide_index=True,
            column_config={
                "Score": st.column_config.ProgressColumn("Score", format="%f%%", min_value=0, max_value=100)
            }
        )
        
    conn.close()

def disease_alert_page():
    st.markdown("<h1 style='text-align: center; color: #064E3B; border-bottom: 2px solid #22C55E; padding-bottom: 10px; margin-bottom: 20px;'>🚨 Disease Alert System</h1>", unsafe_allow_html=True)
    
    total_pigs, total_poultry, sick_animals = get_animal_counts()
    total_animals = total_pigs + total_poultry
    
    if total_animals > 0:
        sick_percentage = (sick_animals / total_animals) * 100
    else:
        sick_percentage = 0.0
        
    st.markdown("<h3 style='color: #14532D; margin-top: 1rem;'>Farm Risk Level Analysis</h3>", unsafe_allow_html=True)
    if sick_percentage >= 15:
        st.error(f"🔴 HIGH RISK LEVEL (Sick Rate: {sick_percentage:.1f}%)")
        st.markdown("Immediate veterinary intervention is recommended. Check isolation protocols.")
    elif sick_percentage >= 5:
        st.warning(f"🟡 MODERATE RISK LEVEL (Sick Rate: {sick_percentage:.1f}%)")
        st.markdown("Monitor sick animals closely and review feed/water quality.")
    else:
        st.success(f"🟢 LOW RISK LEVEL (Sick Rate: {sick_percentage:.1f}%)")
        st.markdown("Farm health is stable. Maintain standard biosecurity measures.")
        
    st.markdown("---")
    
    st.markdown("<h3 style='color: #14532D;'>Currently Sick / Under Observation Animals</h3>", unsafe_allow_html=True)
    conn = get_db_connection()
    df_sick = pd.read_sql_query("SELECT animal_id as 'ID', type as 'Category', age as 'Age', health_status as 'Status', date_added as 'Date Added' FROM animals WHERE health_status IN ('Sick', 'Observation')", conn)
    conn.close()
    
    if not df_sick.empty:
        st.dataframe(df_sick, width="stretch", hide_index=True)
    else:
        st.info("No sick animals or animals under observation currently.")

def activity_log_page():
    st.markdown("<h1 style='text-align: center; color: #064E3B;'>📋 Farm Activity Log</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #166534;'>Immutable record of all portal actions.</p>", unsafe_allow_html=True)
    
    conn = get_db_connection()
    df_logs = pd.read_sql_query("SELECT date_logged as 'Timestamp', activity as 'Action Performed' FROM activity_logs ORDER BY id DESC LIMIT 100", conn)
    conn.close()
    
    st.dataframe(df_logs, width="stretch", hide_index=True)

# --- Main Application Runner ---
def main():
    init_db()
    check_login()
    
    # Global App Heading
    st.markdown("""
        <h1 style='
            text-align: center; 
            margin-bottom: 30px; 
            font-size: 4.5rem; 
            font-weight: 800;
            background: linear-gradient(135deg, #064E3B 0%, #22C55E 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-shadow: 3px 6px 15px rgba(34, 197, 94, 0.25);
            padding: 20px 0;
            line-height: 1.2;
            letter-spacing: -0.03em;
        '>🌾 Digital Farm Management</h1>
    """, unsafe_allow_html=True)
        
    st.sidebar.markdown("<h1 style='color: #ECFDF5; text-align: center;'>🌾 Biosecurity Portal</h1>", unsafe_allow_html=True)
    st.sidebar.markdown(f"<p style='text-align: center; color: #BBF7D0;'>Logged in as: <b>{st.session_state['username']}</b></p>", unsafe_allow_html=True)
    st.sidebar.markdown("<h3 style='color: #D1FAE5; text-align: center; margin-bottom: 1rem;'>Navigation</h3>", unsafe_allow_html=True)
    pages = {
        "📊 Dashboard": dashboard_page,
        "🐖🐔 Animal Management": animal_management_page,
        "💉 Vaccination Tracker": vaccination_tracker_page,
        "🛡️ Biosecurity Checklist": biosecurity_checklist_page,
        "🚨 Disease Alerts": disease_alert_page,
        "📋 Activity Log": activity_log_page
    }
    
    selection = st.sidebar.radio("Go to", list(pages.keys()))
    
    # Run the selected page
    pages[selection]()

if __name__ == "__main__":
    main()
