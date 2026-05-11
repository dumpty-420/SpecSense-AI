import streamlit as st
from product_matcher import build_specsense_chain
from internet_search import internet_search

st.set_page_config(page_title="SpecSense AI", page_icon="🛍️", layout="centered")

st.title("🛍️ SpecSense AI")
st.subheader("Intelligent Product Recommendation Engine")
st.write(
    "Describe what you're looking for in plain language. "
    "SpecSense AI will match you with the best products from our catalog."
)

user_query = st.text_area(
    "What are you looking for?",
    height=120,
    placeholder='Example: "Looking for a lightweight laptop under ₹50000, good for coding and long battery backup"',
)

news_limit = st.slider("Related product news articles", min_value=1, max_value=10, value=3)

if st.button("Find Best Matches"):
    if not user_query.strip():
        st.warning("Please enter your product requirements.")
    else:
        with st.spinner("Analyzing your query and matching products..."):
            try:
                chain = build_specsense_chain()
                result = chain.invoke({"user_query": user_query})

                # Query Understanding
                st.markdown("### 🔍 Query Understanding")
                constraints = result.query_understanding.hard_constraints
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("**Hard Constraints:**")
                    if constraints.budget:
                        st.write(f"• Budget: ₹{constraints.budget:,.0f}")
                    if constraints.weight_kg:
                        st.write(f"• Max weight: {constraints.weight_kg}kg")
                    if constraints.ram_gb:
                        st.write(f"• Min RAM: {constraints.ram_gb}GB")
                    if constraints.storage_gb:
                        st.write(f"• Min storage: {constraints.storage_gb}GB")
                    if constraints.other:
                        for k, v in constraints.other.items():
                            st.write(f"• {k}: {v}")
                with col2:
                    st.markdown("**Soft Preferences:**")
                    for pref in result.query_understanding.soft_preferences:
                        st.write(f"• {pref}")

                st.divider()

                # Recommendations
                st.markdown("### 🏆 Top Product Matches")
                if not result.recommendations:
                    st.warning("No matching products found.")
                else:
                    for i, rec in enumerate(result.recommendations, 1):
                        with st.expander(
                            f"#{i} {rec.product_name} — ₹{rec.price:,.0f} | Match: {rec.match_score}/100",
                            expanded=(i == 1),
                        ):
                            col_a, col_b = st.columns(2)
                            with col_a:
                                st.markdown("**✅ Hard Matches:**")
                                for hm in rec.hard_matches:
                                    st.write(f"• {hm}")
                                st.markdown("**💡 Soft Matches:**")
                                for sm in rec.soft_matches:
                                    st.write(f"• {sm}")
                            with col_b:
                                st.markdown("**⚖️ Trade-offs:**")
                                for to in rec.trade_offs:
                                    st.write(f"• {to}")
                                st.markdown("**❌ Unmet Needs:**")
                                for un in rec.unmet_needs:
                                    st.write(f"• {un}")
                            st.markdown(f"**📝 Why this product?** {rec.recommendation_reason}")

                # Gap Detection
                if not result.gap_detection.perfect_match_found:
                    st.warning(f"⚠️ {result.gap_detection.message}")

                # Insights
                st.divider()
                st.markdown("### 💬 Overall Insights")
                st.info(result.insights)

            except Exception as e:
                st.error(f"Something went wrong: {str(e)}")

        # Product News
        st.markdown("### 📰 Related Product News & Deals")
        with st.spinner("Fetching latest product news..."):
            search_query = f"{user_query} best deals India 2025"
            news_response = internet_search(query=search_query, max_results=news_limit)
            news_items = news_response.get("results", [])
            if not news_items:
                st.write("No related news found. Configure SERPER_API_KEY for live news.")
            else:
                for item in news_items:
                    st.markdown(
                        f"- **{item.get('title', 'No title')}**  \n"
                        f"  {item.get('snippet', '')}  \n"
                        f"  [{item.get('source', '')}]({item.get('url', '')})"
                    )
