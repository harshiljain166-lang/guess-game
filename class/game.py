# import random
# def play_game():
#     number = random.randint(1,100)
#     attempts=0

#     while True:
#         guess = int(input('enter number   :   '))
#         attempts+=1

#         if guess<number:
#             print('too low')
#         elif guess>number:
#             print('too high')
#         else:
#             print('golu won')
#             print(attempts)
#             break
# play_game()        
        


# # import random
# # import tkinter as tk

# # # random number
# # number = random.randint(1, 100)
# # attempts = 0

# # def check_guess():
# #     global attempts
# #     guess = entry.get()

# #     if not guess.isdigit():
# #         result_label.config(text="Enter a valid number")
# #         return

# #     guess = int(guess)
# #     attempts += 1

# #     if guess < number:
# #         result_label.config(text="Too Low ❌")
# #     elif guess > number:
# #         result_label.config(text="Too High ❌")
# #     else:
# #         result_label.config(
# #             text=f"🎉 Golu Won 🎉\nAttempts: {attempts}"
# #         )
# #         guess_button.config(state="disabled")

# # # main window
# # root = tk.Tk()
# # root.title("Number Guessing Game")
# # root.geometry("350x300")

# # # heading
# # title_label = tk.Label(root, text="Guess the Number (1-100)", font=("Arial", 14))
# # title_label.pack(pady=10)

# # # entry box
# # entry = tk.Entry(root, font=("Arial", 14))
# # entry.pack(pady=10)

# # # button
# # guess_button = tk.Button(
# #     root, text="Guess", font=("Arial", 12), command=check_guess
# # )
# # guess_button.pack(pady=10)

# # # result label
# # result_label = tk.Label(root, text="", font=("Arial", 12))
# # result_label.pack(pady=20)

# # # run app
# # root.mainloop()




# import random
# import tkinter as tk

# # ---------------- Game Logic ----------------
# number = random.randint(1, 100)
# attempts = 0

# def check_guess(event=None):   # event=None → Enter key support
#     global attempts

#     guess = entry.get().strip()

#     if guess == "":
#         result_label.config(text="⚠️ Please enter a number", fg="#e74c3c")
#         return

#     if not guess.isdigit():
#         result_label.config(text="⚠️ Only numbers allowed", fg="#e74c3c")
#         entry.delete(0, tk.END)
#         return

#     guess = int(guess)
#     attempts += 1

#     if guess < number:
#         result_label.config(text="⬇️ Too Low!", fg="#f1c40f")
#     elif guess > number:
#         result_label.config(text="⬆️ Too High!", fg="#f1c40f")
#     else:
#         result_label.config(
#             text=f"🎉 GOLU WON 🎉\nAttempts: {attempts}",
#             fg="#2ecc71"
#         )
#         guess







import streamlit as st
import random

# ---------- Page config ----------
st.set_page_config(
    page_title="Number Guessing Game",
    page_icon="🎯",
    layout="centered"
)

st.title("🎯 Number Guessing Game")
st.subheader("Guess a number between 1 and 100")

# ---------- Session State ----------
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_over = False

# ---------- Input ----------
guess = st.number_input(
    "Enter your guess",
    min_value=1,
    max_value=100,
    step=1
)

# ---------- Guess Button ----------
if st.button("GUESS 🔍", disabled=st.session_state.game_over):
    st.session_state.attempts += 1

    if guess < st.session_state.number:
        st.warning("⬇️ Too Low!")
    elif guess > st.session_state.number:
        st.warning("⬆️ Too High!")
    else:
        st.success(
            f"🎉 GOLU WON 🎉\n\nAttempts: {st.session_state.attempts}"
        )
        st.session_state.game_over = True

# ---------- Restart ----------
if st.button("RESTART 🔄"):
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts =_
