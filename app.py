# # import streamlit as st
# # import pandas as pd

# # df = pd.read_csv("enriched_feedback.csv")

# # st.title("Customer Feedback Intelligence System")

# # st.metric("Total Feedback", len(df))

# # st.dataframe(df)

# # st.bar_chart(df["category"].value_counts())

# import streamlit as st
# import pandas as pd

# st.set_page_config(
#     page_title="Customer Feedback Portal",
#     layout="wide"
# )

# st.title("🚀 Customer Feedback Intelligence Portal")

# uploaded_files = st.file_uploader(
#     "Upload Multiple CSV Files",
#     type=["csv"],
#     accept_multiple_files=True
# )

# if uploaded_files:

#     all_data = []

#     for file in uploaded_files:

#         df = pd.read_csv(file)

#         # preprocessing
#         df.drop_duplicates(inplace=True)
#         df.dropna(subset=["feedback_text"], inplace=True)

#         if "timestamp" in df.columns:
#             df["timestamp"] = pd.to_datetime(
#                 df["timestamp"],
#                 errors="coerce"
#             )

#         # simple sentiment
#         def sentiment(text):

#             text = str(text).lower()

#             if any(word in text for word in
#                    ["bad","late","delay",
#                     "issue","refund",
#                     "failed","error"]):
#                 return "Negative"

#             if any(word in text for word in
#                    ["good","great",
#                     "excellent","happy"]):
#                 return "Positive"

#             return "Neutral"

#         df["sentiment"] = (
#             df["feedback_text"]
#             .apply(sentiment)
#         )

#         all_data.append(df)

#     master_df = pd.concat(
#         all_data,
#         ignore_index=True
#     )

#     # KPIs
#     c1, c2, c3, c4 = st.columns(4)

#     c1.metric(
#         "Total Feedback",
#         len(master_df)
#     )

#     c2.metric(
#         "Positive",
#         len(
#             master_df[
#                 master_df["sentiment"]
#                 == "Positive"
#             ]
#         )
#     )

#     c3.metric(
#         "Negative",
#         len(
#             master_df[
#                 master_df["sentiment"]
#                 == "Negative"
#             ]
#         )
#     )

#     c4.metric(
#         "Sources",
#         master_df["source"]
#         .nunique()
#     )

#     st.subheader(
#         "Category Distribution"
#     )

#     st.bar_chart(
#         master_df["source"]
#         .value_counts()
#     )

#     st.subheader(
#         "Sentiment Distribution"
#     )

#     st.bar_chart(
#         master_df["sentiment"]
#         .value_counts()
#     )

#     st.subheader(
#         "Processed Data"
#     )

#     st.dataframe(
#         master_df,
#         use_container_width=True
#     )

#     st.download_button(
#         "Download Processed Data",
#         master_df.to_csv(
#             index=False
#         ),
#         "processed_feedback.csv"
#     )

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from collections import Counter

# ====================================
# PAGE CONFIG
# ====================================

st.set_page_config(
    page_title="Customer Feedback Intelligence System",
    page_icon="📊",
    layout="wide"
)

# ====================================
# CUSTOM CSS
# ====================================

st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}

[data-testid="stMetricValue"]{
    font-size:30px;
    font-weight:bold;
    color:#1f77b4;
}

h1,h2,h3{
    color:#0f172a;
}
</style>
""", unsafe_allow_html=True)

# ====================================
# TITLE
# ====================================

st.title("🚀 Customer Feedback Intelligence Portal")

# ====================================
# SIDEBAR
# ====================================

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Analysis",
        "Visual Analytics",
        "Report & Download"
    ]
)

uploaded_file = st.file_uploader(
    "Upload Customer Feedback CSV",
    type=["csv"]
)

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    # ====================================
    # PREPROCESSING
    # ====================================

    df.drop_duplicates(
        subset=["feedback_text"],
        inplace=True
    )

    df.dropna(
        subset=["feedback_text"],
        inplace=True
    )

    df = df[
        df["feedback_text"].str.strip() != ""
    ]

    df["feedback_text"] = (
        df["feedback_text"]
        .astype(str)
        .str.strip()
    )

    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(
            df["timestamp"],
            errors="coerce"
        )

    # ====================================
    # SENTIMENT
    # ====================================

    def get_sentiment(text):

        text = str(text).lower()

        positive = [
            "good","great","excellent",
            "awesome","happy","love",
            "best"
        ]

        negative = [
            "bad","late","delay",
            "refund","issue",
            "problem","failed",
            "error","worst",
            "crash"
        ]

        if any(word in text for word in negative):
            return "Negative"

        if any(word in text for word in positive):
            return "Positive"

        return "Neutral"

    # ====================================
    # CATEGORY
    # ====================================

    def get_category(text):

        text = str(text).lower()

        if any(word in text for word in
               ["payment","refund",
                "charged","billing"]):
            return "Billing"

        elif any(word in text for word in
                 ["bug","crash",
                  "error","checkout"]):
            return "App Bug"

        elif any(word in text for word in
                 ["delivery","driver",
                  "order","rider"]):
            return "Delivery"

        elif any(word in text for word in
                 ["support","staff",
                  "agent"]):
            return "Staff/Support"

        return "Other"

    # ====================================
    # SUMMARY
    # ====================================

    def get_summary(text):
        return " ".join(
            str(text).split()[:10]
        )

    df["sentiment"] = (
        df["feedback_text"]
        .apply(get_sentiment)
    )

    df["category"] = (
        df["feedback_text"]
        .apply(get_category)
    )

    df["summary"] = (
        df["feedback_text"]
        .apply(get_summary)
    )

    # ====================================
    # KPI VALUES
    # ====================================

    total = len(df)

    positive = len(
        df[df["sentiment"]=="Positive"]
    )

    negative = len(
        df[df["sentiment"]=="Negative"]
    )

    neutral = len(
        df[df["sentiment"]=="Neutral"]
    )

    # ====================================
    # PAGE 1 DASHBOARD
    # ====================================

    if page == "Dashboard":

        st.header("📊 Executive Dashboard")

        c1,c2,c3,c4 = st.columns(4)

        c1.metric(
            "Total Feedback",
            total
        )

        c2.metric(
            "Positive",
            positive
        )

        c3.metric(
            "Negative",
            negative
        )

        c4.metric(
            "Neutral",
            neutral
        )

        st.divider()

        col1,col2 = st.columns(2)

        with col1:

            st.subheader(
                "Sentiment Distribution"
            )

            st.bar_chart(
                df["sentiment"]
                .value_counts()
            )

        with col2:

            st.subheader(
                "Category Distribution"
            )

            st.bar_chart(
                df["category"]
                .value_counts()
            )

    # ====================================
    # PAGE 2 ANALYSIS
    # ====================================

    elif page == "Analysis":

        st.header("🔍 Feedback Analysis")

        category_filter = st.multiselect(
            "Select Category",
            df["category"].unique(),
            default=df["category"].unique()
        )

        filtered_df = df[
            df["category"]
            .isin(category_filter)
        ]

        st.dataframe(
            filtered_df,
            use_container_width=True
        )

        st.subheader(
            "Sample Feedback"
        )

        st.write(
            filtered_df[
                ["feedback_text",
                 "category",
                 "sentiment"]
            ].head(20)
        )

    # ====================================
    # PAGE 3 VISUAL ANALYTICS
    # ====================================

    elif page == "Visual Analytics":

        st.header("📈 Visual Analytics")

        # Pie Chart

        fig1, ax1 = plt.subplots()

        df["sentiment"].value_counts().plot(
            kind="pie",
            autopct="%1.1f%%",
            ax=ax1
        )

        ax1.set_ylabel("")

        st.pyplot(fig1)

        # Word Cloud

        text = " ".join(
            df["feedback_text"]
            .astype(str)
        )

        wordcloud = WordCloud(
            width=800,
            height=400,
            background_color="white"
        ).generate(text)

        fig2, ax2 = plt.subplots(
            figsize=(10,5)
        )

        ax2.imshow(
            wordcloud,
            interpolation="bilinear"
        )

        ax2.axis("off")

        st.subheader(
            "Keyword Word Cloud"
        )

        st.pyplot(fig2)

        # Top Words

        words = text.split()

        top_words = (
            Counter(words)
            .most_common(10)
        )

        word_df = pd.DataFrame(
            top_words,
            columns=["Word","Count"]
        )

        st.subheader(
            "Top 10 Frequent Words"
        )

        st.bar_chart(
            word_df.set_index("Word")
        )

    # ====================================
    # PAGE 4 REPORT
    # ====================================

    elif page == "Report & Download":

        st.header(
            "📄 Executive Summary Report"
        )

        top_category = (
            df["category"]
            .value_counts()
            .idxmax()
        )

        report = f"""
Customer Feedback Summary

Total Feedback Processed : {total}

Positive Feedback : {positive}

Negative Feedback : {negative}

Neutral Feedback : {neutral}

Top Complaint Category :
{top_category}

Key Findings:
1. Most complaints belong to {top_category}.
2. Negative feedback dominates customer responses.
3. Delivery, Billing and App Bug issues require attention.

Recommendations:
1. Improve delivery operations.
2. Speed up refund processing.
3. Fix recurring application bugs.
4. Improve support quality.
"""

        st.text_area(
            "Summary",
            report,
            height=350
        )

        st.download_button(
            "⬇ Download Processed CSV",
            df.to_csv(index=False),
            "processed_feedback.csv",
            "text/csv"
        )

        st.download_button(
            "⬇ Download Summary Report",
            report,
            "summary_report.txt",
            "text/plain"
        )

else:

    st.info(
        "Upload a CSV file to start analysis."
    )