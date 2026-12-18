import os
import streamlit as st
from analytics import get_markets, score_markets, allocate_budget
from agent import ask_claude, ACTIVE_SYSTEM_PROMPT

st.set_page_config(page_title='AudienceIQ | AI Campaign Intelligence', page_icon='🎧', layout='wide')
st.title('🎧 AudienceIQ')
st.caption('AI-powered audience intelligence • Fictional record label • 100% synthetic demonstration data')

with st.sidebar:
    st.header('Campaign controls')
    budget = st.number_input('Marketing budget (USD)', min_value=1000, max_value=10000000, value=100000, step=5000)
    cap = st.slider('Maximum allocation per city', min_value=10, max_value=100, value=35, step=5) / 100
    api_key = st.text_input('Anthropic API key (optional)', type='password', value=os.getenv('ANTHROPIC_API_KEY',''))
    st.caption('Without an API key, the deterministic dashboard still works. Your key is used only for Claude requests.')

try:
    ranked = score_markets(get_markets())
    allocation = allocate_budget(budget, cap)
except ValueError as exc:
    st.error(str(exc))
    st.stop()

c1,c2,c3 = st.columns(3)
c1.metric('Markets analyzed', len(ranked))
c2.metric('Highest opportunity score', f"{ranked.iloc[0]['opportunity_score']:.1f}/100")
c3.metric('Proposed campaign budget', f'${budget:,.0f}')

t1,t2,t3 = st.tabs(['Market intelligence','Budget recommendation','Ask AudienceIQ'])
with t1:
    st.subheader('Emerging audience opportunities')
    st.bar_chart(ranked.set_index('city')['opportunity_score'])
    st.dataframe(ranked, hide_index=True, use_container_width=True)
    st.caption('Scores are illustrative weighted heuristics using normalized growth, saves, engagement and historical ROAS. Not predictions of incremental revenue.')
with t2:
    st.subheader('Proposed budget allocation')
    st.bar_chart(allocation.set_index('city')['allocation_usd'])
    st.dataframe(allocation[['city','opportunity_score','allocation_pct','allocation_usd']], hide_index=True, use_container_width=True)
    st.info('Recommendation only. No spending or campaign changes are executed.')
with t3:
    st.subheader('Talk to your campaign intelligence assistant')
    question = st.text_area('Your question', value=f'How should we allocate ${budget:,.0f} across our markets? Explain the top three cities using actual metrics and flag limitations.')
    if st.button('Analyze with Claude', type='primary'):
        if not api_key:
            st.warning('Add an Anthropic API key in the sidebar to enable Claude. The dashboard works without one.')
        else:
            with st.spinner('Claude is analyzing approved tools...'):
                try:
                    answer, log = ask_claude(question, api_key)
                    st.markdown(answer)
                    with st.expander('Tool-call audit log'):
                        st.json(log)
                except Exception as exc:
                    st.error(f'Claude request failed: {exc}')
    with st.expander('View refined system prompt'):
        st.code(ACTIVE_SYSTEM_PROMPT)
