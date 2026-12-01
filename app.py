import streamlit as st
import random

# --- Конфигурация и структуры данных (как в оригинале) ---
VALID_CHOICES = {'rock', 'paper', 'scissors'}
WINNING_COMBINATIONS = {
    'rock': 'scissors',
    'paper': 'rock',
    'scissors': 'paper'
}
CHOICE_SYMBOLS = {
    'rock': '🪨',
    'paper': '📄',
    'scissors': '✂️'
}

# --- Инициализация сессии (аналог переменных экземпляра класса) ---
if 'user_score' not in st.session_state:
    st.session_state.user_score = 0
    st.session_state.computer_score = 0
    st.session_state.ties = 0
    st.session_state.last_result = "Make your choice!"
    st.session_state.user_choice = "?"
    st.session_state.comp_choice = "?"

# --- Логика игры ---
def get_computer_choice():
    return random.choice(tuple(VALID_CHOICES))

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        st.session_state.ties += 1
        return "It's a tie!"
    if WINNING_COMBINATIONS[user_choice] == computer_choice:
        st.session_state.user_score += 1
        return "You win this round!"
    st.session_state.computer_score += 1
    return "Computer wins this round!"

def play_round(user_choice):
    computer_choice = get_computer_choice()
    result = determine_winner(user_choice, computer_choice)
    
    st.session_state.last_result = result
    st.session_state.user_choice = CHOICE_SYMBOLS[user_choice]
    st.session_state.comp_choice = CHOICE_SYMBOLS[computer_choice]

def reset_score():
    st.session_state.user_score = 0
    st.session_state.computer_score = 0
    st.session_state.ties = 0
    st.session_state.last_result = "Make your choice!"
    st.session_state.user_choice = "?"
    st.session_state.comp_choice = "?"

# --- Интерфейс (GUI) ---
st.title("Rock, Paper, Scissors")
st.markdown("---")

# Отображение результатов
st.subheader(st.session_state.last_result)
st.write(f"**You:** {st.session_state.user_choice}   vs   **Computer:** {st.session_state.comp_choice}")

st.markdown("---")

# Кнопки выбора
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("🪨 Rock", use_container_width=True):
        play_round('rock')
        st.rerun()
with col2:
    if st.button("📄 Paper", use_container_width=True):
        play_round('paper')
        st.rerun()
with col3:
    if st.button("✂️ Scissors", use_container_width=True):
        play_round('scissors')
        st.rerun()

st.markdown("---")

# Счет
st.write(f"**Score:** You {st.session_state.user_score} | Computer {st.session_state.computer_score} | Ties {st.session_state.ties}")

if st.button("Reset Score"):
    reset_score()
    st.rerun()
