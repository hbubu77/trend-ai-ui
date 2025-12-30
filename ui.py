import streamlit as st
import requests
API_URL = "https://trend-ai-backend-7a9j.onrender.com/trend"

st.set_page_config(
    page_title="AI Trend Analyzer",
    page_icon="📈",
    layout="centered"
)

st.title("📈 AI Trend Analyzer")
st.subheader("Discover what’s trending in real time")

topic = st.text_input(
    "Enter a topic",
    placeholder="Enhypen"
)

if st.button("Get Trends"):
    if topic.strip() == "":
        st.warning("Please enter a topic")
    else:
        with st.spinner("Fetching recent news and analyzing trends..."):
            try:
                response = requests.post(
                    "http://127.0.0.1:5000/trend",
                    json={"topic": topic},
                    timeout=25
                )
                response.raise_for_status()
                data = response.json()

                # -------------------------
                # 📰 RECENT NEWS (FIRST)
                # -------------------------
                st.markdown("## 📰 Recent News")
                recent_news = data.get("recent_news", [])

                if recent_news:
                    for article in recent_news:
                        st.markdown(
                            f"""
                            **{article['title']}**  
                            _Source: {article['source']}_  
                            [Read full article]({article['url']})
                            """
                        )
                else:
                    st.info("No recent English news articles found for this topic.")

                # -------------------------
                # 🧠 SUMMARY (BOTTOM)
                # -------------------------
                st.markdown("---")
                st.markdown("## 🧠 Summary")
                st.write(
                    data.get(
                        "trend_summary",
                        "No summary available for this topic."
                    )
                )

            except requests.exceptions.RequestException as e:
                st.error("❌ Backend not reachable. Make sure Flask is running.")
                st.caption(str(e))
