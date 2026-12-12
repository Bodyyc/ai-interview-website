import os
import streamlit as st
from interview import Interview
from gemini import evaluate_answers

st.set_page_config(page_title='AI Job Interview', page_icon='💬', layout='centered')
st.title('AI Job Interview Simulator')
st.caption('AI in Accounting · Entry-level business interview')
st.write('Answer two questions, one at a time. Gemini will assess your answers after the second question.')
st.caption('Your answers are sent to Gemini for evaluation. Do not include private or confidential data.')


def setting(name, default=''):
    value = os.getenv(name)
    if value:
        return value
    try:
        return str(st.secrets.get(name, default))
    except (FileNotFoundError, KeyError):
        return default


api_key = setting('GEMINI_API_KEY')
model = setting('GEMINI_MODEL', 'gemini-3.1-flash-lite')
if not api_key:
    st.warning('The website needs a Gemini API key configured in Streamlit secrets or the environment.')
    st.stop()

if 'interview' not in st.session_state:
    if st.button('Start interview', type='primary'):
        st.session_state.interview = Interview()
        st.rerun()
    st.stop()

session = st.session_state.interview
st.progress(len(session.answers) / 2, text=f'{len(session.answers)} of 2 answers submitted')
for i, answer in enumerate(session.answers):
    with st.chat_message('assistant'):
        st.write(session.questions[i])
    with st.chat_message('user'):
        st.text(answer)

if session.current_question is not None:
    with st.chat_message('assistant'):
        st.write(session.current_question)
    with st.form(f'answer_{len(session.answers)}', clear_on_submit=False):
        answer = st.text_area('Your answer', height=150, max_chars=5000)
        submitted = st.form_submit_button('Submit answer', type='primary')
    if submitted:
        try:
            session.answer(answer)
            st.rerun()
        except ValueError as exc:
            st.warning(str(exc))
else:
    if not session.feedback:
        if not st.session_state.get('evaluation_attempted') or st.button('Retry AI feedback', type='primary'):
            st.session_state.evaluation_attempted = True
            with st.spinner('Evaluating your two answers…'):
                try:
                    session.evaluate(lambda pairs: evaluate_answers(pairs, api_key, model))
                except (RuntimeError, ValueError) as exc:
                    st.error(str(exc))
    if session.feedback:
        st.subheader('Interview feedback')
        st.markdown(session.feedback)
        st.download_button('Download complete interview transcript', session.transcript(), file_name='website_interview.md', mime='text/markdown')

if st.button('Start a new interview'):
    st.session_state.pop('interview', None)
    st.session_state.pop('evaluation_attempted', None)
    st.rerun()
