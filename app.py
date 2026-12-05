
import streamlit as st
import json
from pathlib import Path
from ai_agent import get_ai_response, explain_document
from document_reader import extract_pdf_text
from database import (
    create_table,
    add_application,
    get_applications,
    update_application,
    delete_application
)
from streamlit_mic_recorder import speech_to_text
from gtts import gTTS
import io
# ---------- PAGE CONFIGURATION ----------

st.set_page_config(
    page_title="SevaSaathi AI",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)
create_table()
# ---------- CUSTOM CSS ----------

st.markdown("""
<style>

/* Main application background */
.stApp {
    background: #F4F8FF;
    color: #172B4D;
}

/* Main content */
section[data-testid="stMain"] {
    background: #F4F8FF;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #123B70;
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

/* Main headings */
h1, h2, h3 {
    color: #123B70 !important;
}

/* Normal text */
.stApp p,
.stApp label,
.stApp li {
    color: #263B59;
}

/* Cards and containers */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #D8E6F8;
    border-radius: 14px;
}

/* Buttons */
.stButton > button,
.stLinkButton > a {
    background: #2563EB;
    color: #FFFFFF !important;
    border: none;
    border-radius: 9px;
    font-weight: 600;
}

.stButton > button:hover,
.stLinkButton > a:hover {
    background: #123B70;
    color: #FFFFFF !important;
}

/* Search boxes and input fields */
.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    background: #FFFFFF;
    color: #172B4D;
    border: 1px solid #B8CDEB;
    border-radius: 9px;
}

/* AI chat messages */
div[data-testid="stChatMessage"] {
    background: #FFFFFF;
    border: 1px solid #D8E6F8;
    border-radius: 14px;
    padding: 15px;
}

div[data-testid="stChatMessage"] p,
div[data-testid="stChatMessage"] li,
div[data-testid="stChatMessage"] strong {
    color: #172B4D !important;
}

div[data-testid="stChatMessage"] h1,
div[data-testid="stChatMessage"] h2,
div[data-testid="stChatMessage"] h3 {
    color: #123B70 !important;
}

div[data-testid="stChatMessage"] a {
    color: #2563EB !important;
}

/* Chat input */
div[data-testid="stChatInput"] textarea {
    background: #FFFFFF;
    color: #172B4D;
}

/* Info messages */
div[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Horizontal separators */
hr {
    border-color: #D8E6F8;
}
/* Voice assistant text visibility */
.stAlert {
    background-color: #EAF3FF !important;
    color: #12345A !important;
}

.stAlert p {
    color: #12345A !important;
    font-weight: 600 !important;
}

/* General text visibility */
.stMarkdown p {
    color: #1E293B;
}

</style>
""", unsafe_allow_html=True)




# ---------- SIDEBAR ----------

with st.sidebar:

    st.title("🏛️ SevaSaathi AI")

    st.caption("Your AI Government Services Assistant")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Home",
            "AI Assistant",
            "Find Services",
            "Eligibility Checker",
            "Document Assistant",
            "My Applications" ,
            "Smart Recommendations"
        ]
    )

    st.divider()

    st.caption("Citizen-friendly government service guidance")


# ---------- HOME PAGE ----------

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to SevaSaathi AI </h1>
        <p>
        Your intelligent assistant for discovering government services,
        understanding requirements and organizing applications.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Explore Government Services")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="service-card">
        <h3>🎓 Education</h3>
        <p>Explore education-related government services.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="service-card">
        <h3>📄 Certificates</h3>
        <p>Discover certificates and their requirements.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="service-card">
        <h3>🤝 Social Welfare</h3>
        <p>Explore available welfare services.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    col4, col5, col6 = st.columns(3)

    with col4:
        st.markdown("""
        <div class="service-card">
        <h3>💼 Employment</h3>
        <p>Discover employment-related services.</p>
        </div>
        """, unsafe_allow_html=True)

    with col5:
        st.markdown("""
        <div class="service-card">
        <h3>🏥 Healthcare</h3>
        <p>Find healthcare-related government services.</p>
        </div>
        """, unsafe_allow_html=True)

    with col6:
        st.markdown("""
        <div class="service-card">
        <h3>📋 Applications</h3>
        <p>Organize your application tasks.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.info("Select Find Services from the sidebar to search government services.")


# ---------- FIND GOVERNMENT SERVICES ----------

elif page == "Find Services":

    st.title("🔎 Find Government Services")

    st.write(
        "Search for government services and understand "
        "their general eligibility and document requirements."
    )

    st.divider()

    # Load services from JSON file

    services_file = Path(__file__).parent / "services.json"

    try:

        with open(services_file, "r", encoding="utf-8") as file:
            services = json.load(file)

        # Search box

        search = st.text_input(
            "Search for a government service",
            placeholder="Example: Income certificate, Birth certificate..."
        )

        # Category filter

        categories = ["All"] + sorted(
            set(service["category"] for service in services)
        )

        selected_category = st.selectbox(
            "Filter by category",
            categories
        )

        # Filter services

        filtered_services = []

        for service in services:

            search_text = search.strip().lower()

            matches_search = (
                search_text in service["name"].lower()
                or search_text in service["description"].lower()
                or search_text in service["category"].lower()
                or search_text in service["department"].lower()
            )

            matches_category = (
                selected_category == "All"
                or service["category"] == selected_category
            )

            if matches_search and matches_category:
                filtered_services.append(service)

        st.divider()

        st.subheader(
            f"📌 {len(filtered_services)} Government Services Found"
        )

        # Display results

        if filtered_services:

            for service in filtered_services:

                with st.container(border=True):

                    st.subheader(f"📄 {service['name']}")

                    st.caption(
                        f"{service['category']} | {service['department']}"
                    )

                    st.write(service["description"])

                    with st.expander("View eligibility and required documents"):

                        st.markdown("**General eligibility information**")
                        st.write(service["eligibility"])

                        st.markdown("**Documents to check**")

                        for document in service["documents"]:
                            st.write(f"• {document}")

                        st.warning(
                            "These are general guidance details. "
                            "Confirm the latest requirements with the "
                            "official department before applying."
                        )

                    col1, col2 = st.columns(2)

                    with col1:
                        st.link_button(
                            "🌐 Open Official Portal",
                            service["portal"],
                            use_container_width=True
                        )

                    with col2:
                        st.link_button(
                            "📚 View Official Source",
                            service["source"],
                            use_container_width=True
                        )

        else:

            st.warning(
                "No matching services found. Try a different search."
            )

    except FileNotFoundError:

        st.error(
            "services.json was not found. "
            "Place it in the same folder as app.py."
        )

    except (json.JSONDecodeError, KeyError, TypeError) as error:

        st.error(f"Please check your services.json file: {error}")


# ---------- OTHER MODULES ----------


elif page == "AI Assistant":

    import json
    from pathlib import Path

    st.title("🤖 SevaSaathi AI Assistant")
    st.write("Ask questions about Andhra Pradesh government services.")

    # Create chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display previous messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # Citizen enters a question
   
    st.subheader("🎤 Ask SevaSaathi by Voice")

    voice_language = st.selectbox(
        "Choose your speaking language",
        ["en-US", "te-IN"],
        format_func=lambda x: "English" if x == "en-US" else "Telugu"
    )

    voice_question = speech_to_text(
        language=voice_language,
        start_prompt="🎤 Start Speaking",
        stop_prompt="⏹️ Stop Recording",
        just_once=True,
        key="seva_voice_input"
    )

    if voice_question:
        st.success("Recognized speech:")
        st.write(voice_question)

    typed_question = st.chat_input(
        "Or type your question here..."
    )

    question = voice_question or typed_question


    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        # Read services from services.json
        with open(Path(__file__).parent / "services.json",
                  "r", encoding="utf-8") as file:
            services = json.load(file)

        # Get Gemini response
        with st.chat_message("assistant"):
           with st.spinner("SevaSaathi is thinking..."):
            answer = get_ai_response(question, services)
            st.write(answer)

        # Convert AI response into speech
        try:
            language_code = "te" if voice_language == "te-IN" else "en"
  
            speech = gTTS(
                text=answer,
                lang=language_code
            )

            audio_buffer = io.BytesIO()
            speech.write_to_fp(audio_buffer)
            audio_buffer.seek(0)

            st.audio(audio_buffer, format="audio/mp3")

        except Exception as error:
            st.warning(f"Voice response unavailable: {error}")

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })


elif page == "Eligibility Checker":

    st.title("✅ Government Service Eligibility Checker")

    st.write(
        "Select a government service to understand its "
        "general eligibility requirements."
    )

    services_file = Path(__file__).parent / "services.json"

    try:
        with open(services_file, "r", encoding="utf-8") as file:
            services = json.load(file)

        service_names = [service["name"] for service in services]

        selected_service = st.selectbox(
            "Choose a government service",
            service_names
        )

        service = next(
            item for item in services
            if item["name"] == selected_service
        )

        st.divider()

        st.subheader(f"📄 {service['name']}")

        st.markdown("### General Eligibility Requirements")
        st.write(service["eligibility"])

        st.markdown("### Documents to Check")

        for document in service["documents"]:
            st.checkbox(document, key=f"eligibility_{service['name']}_{document}")

        st.divider()

        st.info(
            "This checker provides general guidance only. "
            "It does not make an official eligibility decision. "
            "Confirm the current rules with the relevant government department."
        )

    except FileNotFoundError:
        st.error("services.json was not found.")

    except (KeyError, TypeError, json.JSONDecodeError) as error:
        st.error(f"Please check services.json: {error}")


# ---------------------------------
# DOCUMENT ASSISTANT
# ---------------------------------


if "uploader_key" not in st.session_state:
    st.session_state.uploader_key = 0

uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"],
    key=f"document_upload_{st.session_state.uploader_key}"
)

if uploaded_file is not None:

    if st.button("🗑️ Clear Uploaded Document"):
        st.session_state.uploader_key += 1
        st.rerun()

    if uploaded_file is not None:

        st.success("PDF uploaded successfully!")

        if st.button("Extract and Explain Document"):

            with st.spinner("Reading your document..."):

                document_text = extract_pdf_text(uploaded_file)

            if (
                not document_text.strip()
                or document_text.startswith("Unable to read PDF")
                or document_text.startswith("No readable text")
            ):

                st.error(document_text)

            else:

                st.subheader("Document Text")

                with st.expander("View extracted text"):
                    st.text(document_text[:5000])

                with st.spinner("AI is explaining your document..."):

                    explanation = explain_document(document_text)

                st.subheader("🤖 AI Explanation")

                st.markdown(explanation)

                st.download_button(
                    label="📥 Download Explanation",
                    data=explanation,
                    file_name="SevaSaathi_Document_Explanation.txt",
                    mime="text/plain"
                )

                st.info(
                    "This is AI-generated general guidance. "
                    "Confirm important requirements with the official department."
                )



elif page == "My Applications":

    st.title("📋 My Applications")

    st.write("Save and track your government service application tasks.")

    services_file = Path(__file__).parent / "services.json"

    with open(services_file, "r", encoding="utf-8") as file:
        services = json.load(file)

    service_names = [service["name"] for service in services]

    st.subheader("➕ Add New Application")

    with st.form("application_form"):

        selected_service = st.selectbox(
            "Select Government Service",
            service_names
        )

        status = st.selectbox(
            "Application Status",
            ["Not Started", "Documents Prepared",
             "Ready to Apply", "Submitted"]
        )

        submitted = st.form_submit_button("Add Application")

        if submitted:
            add_application(selected_service, status)
            st.success("Application saved successfully!")
            st.rerun()

    st.divider()

    st.subheader("📂 Saved Applications")

    applications = get_applications()

    total_applications = len(applications)

    submitted_count = sum(
        1 for app in applications if app[2] == "Submitted"
    )

    pending_count = total_applications - submitted_count

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("📋 Total Applications", total_applications)

    with col2:
        st.metric("⏳ In Progress", pending_count)

    with col3:
        st.metric("✅ Submitted", submitted_count)

    st.divider()


    if applications:

        for application in applications:

            app_id = application[0]
            service = application[1]
            current_status = application[2]

            with st.container(border=True):

                st.write(f"**{service}**")

                statuses = [
                    "Not Started",
                    "Documents Prepared",
                    "Ready to Apply",
                    "Submitted"
                ]

                new_status = st.selectbox(
                    "Update Status",
                    statuses,
                    index=statuses.index(current_status),
                    key=f"status_{app_id}"
                )

                if new_status != current_status:
                    update_application(app_id, new_status)
                    st.rerun()

                if st.button("🗑️ Delete Application", key=f"delete_{app_id}"):
                    delete_application(app_id)
                    st.success("Application deleted.")
                    st.rerun()

    else:
        st.info("No applications saved yet. Add your first application above.")


elif page == "Smart Recommendations":

    st.title("🧠 Smart Government Service Recommendations")

    st.write(
        "Describe your problem, and SevaSaathi AI will "
        "suggest relevant Andhra Pradesh government services."
    )

    citizen_problem = st.text_area(
        "Describe your problem",
        placeholder="Example: I need an income certificate for my scholarship..."
    )

    if st.button("🔍 Find Recommended Services"):

        if citizen_problem.strip():

            with st.spinner("Finding relevant government services..."):

                try:
                    with open(
                        Path(__file__).parent / "services.json",
                        "r",
                        encoding="utf-8"
                    ) as file:
                        services = json.load(file)

                    recommendation_prompt = f"""
                    You are SevaSaathi AI, an Andhra Pradesh government
                    services guidance assistant.

                    Citizen's problem:
                    {citizen_problem}

                    Available government service catalogue:
                    {json.dumps(services, ensure_ascii=False)}

                    Tasks:
                    1. Recommend only relevant services from the catalogue.
                    2. Explain why each service is relevant.
                    3. Mention eligibility and documents only if available.
                    4. Include portal links only if present in the catalogue.
                    5. Never invent services or requirements.
                    6. Respond in the same language as the citizen.
                    7. Explain that recommendations are guidance, not approval.
                    """

                    from ai_agent import client, MODEL_NAME

                    response = client.models.generate_content(
                        model=MODEL_NAME,
                        contents=recommendation_prompt
                    )

                    st.markdown("---")
                    st.subheader("💡 Your Recommended Services")

                    if response.text:
                        st.markdown(response.text)
                    else:
                        st.warning("No recommendations were returned.")

                    st.info(
                        "These recommendations are AI-generated guidance. "
                        "Please verify requirements through official portals."
                    )

                except Exception as error:
                    st.error(f"Unable to generate recommendations: {error}")

        else:
            st.warning("Please describe your problem first.")

