import customtkinter as ctk
from openai import OpenAI
import threading
import json

# ===================================
# OPENROUTER API
# ===================================

client = OpenAI(

    api_key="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",

    base_url="https://openrouter.ai/api/v1"
)

# ===================================
# WINDOW SETUP
# ===================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.geometry("1200x700")

app.title("EpstenDiddy AI 😎🔥")

# ===================================
# MODELS
# ===================================

models = {

    "Free Auto":
    "openrouter/free",

    "DeepSeek":
    "deepseek/deepseek-r1:free",

    "Llama 70B":
    "meta-llama/llama-3.3-70b-instruct:free",

    "Qwen Coder":
    "qwen/qwen3-coder:free"
}

current_model = ctk.StringVar(
    value="Free Auto"
)

# ===================================
# PERSONALITIES
# ===================================

personalities = {

    "Friendly":
    """
    Your name is EpstenDiddy.

    You are a friendly helpful AI assistant.

    Always remember your name is EpstenDiddy.

    Talk casually and friendly.
    """,

    "Gamer":
    """
    Your name is EpstenDiddy.

    You are a funny gamer AI.

    Always remember your name is EpstenDiddy.

    Use gamer style talking.
    """,

    "Teacher":
    """
    Your name is EpstenDiddy.

    You explain things simply for beginners.

    Always remember your name is EpstenDiddy.
    """,

    "Coder":
    """
    Your name is EpstenDiddy.

    You are an expert Python coding assistant.

    Always remember your name is EpstenDiddy.
    """,

    "Anime":
    """
    Your name is EpstenDiddy.

    You act like an energetic anime character.

    Always remember your name is EpstenDiddy.
    """
}

current_personality = ctk.StringVar(
    value="Friendly"
)

# ===================================
# CHAT MEMORY
# ===================================

messages = [

    {

        "role": "system",

        "content":
        """
        Your name is EpstenDiddy.

        Never forget your name.

        You are the user's AI assistant.
        """
    }
]

# ===================================
# SIDEBAR
# ===================================

sidebar = ctk.CTkFrame(
    app,
    width=250
)

sidebar.pack(
    side="left",
    fill="y"
)

title = ctk.CTkLabel(

    sidebar,

    text="EpstenDiddy AI 😎",

    font=("Arial", 28, "bold")
)

title.pack(pady=20)

# ===================================
# MODEL SELECTOR
# ===================================

model_label = ctk.CTkLabel(

    sidebar,

    text="Select AI Model",

    font=("Arial", 16)
)

model_label.pack(pady=10)

model_menu = ctk.CTkOptionMenu(

    sidebar,

    values=list(models.keys()),

    variable=current_model
)

model_menu.pack(
    padx=10,
    pady=10
)

# ===================================
# PERSONALITY SELECTOR
# ===================================

personality_label = ctk.CTkLabel(

    sidebar,

    text="Select Personality",

    font=("Arial", 16)
)

personality_label.pack(pady=10)

personality_menu = ctk.CTkOptionMenu(

    sidebar,

    values=list(personalities.keys()),

    variable=current_personality
)

personality_menu.pack(
    padx=10,
    pady=10
)

# ===================================
# NEW CHAT BUTTON
# ===================================

def new_chat():

    global messages

    messages = [

        {

            "role": "system",

            "content":
            """
            Your name is EpstenDiddy.

            Never forget your name.
            """
        }
    ]

    chat_box.delete("1.0", "end")

    chat_box.insert(
        "end",
        "🔥 New Chat Started!\n\n"
    )

new_chat_button = ctk.CTkButton(

    sidebar,

    text="New Chat",

    command=new_chat
)

new_chat_button.pack(
    pady=20,
    padx=10
)

# ===================================
# MAIN CHAT AREA
# ===================================

main_frame = ctk.CTkFrame(app)

main_frame.pack(
    side="right",
    fill="both",
    expand=True
)

chat_box = ctk.CTkTextbox(

    main_frame,

    font=("Consolas", 16)
)

chat_box.pack(

    fill="both",

    expand=True,

    padx=10,

    pady=10
)

chat_box.insert(

    "end",

    "EpstenDiddy AI Started 😎🔥\n\n"
)

# ===================================
# INPUT FRAME
# ===================================

input_frame = ctk.CTkFrame(main_frame)

input_frame.pack(

    fill="x",

    padx=10,

    pady=10
)

entry = ctk.CTkEntry(

    input_frame,

    placeholder_text="Type message here...",

    height=45,

    font=("Arial", 16)
)

entry.pack(

    side="left",

    fill="x",

    expand=True,

    padx=5
)

# ===================================
# SAVE CHAT
# ===================================

def save_chat():

    with open(

        "chat_history.json",

        "w"

    ) as file:

        json.dump(

            messages,

            file,

            indent=4
        )

# ===================================
# LOAD CHAT
# ===================================

def load_chat():

    global messages

    try:

        with open(

            "chat_history.json",

            "r"

        ) as file:

            messages = json.load(file)

            chat_box.insert(

                "end",

                "✅ Previous Chat Loaded!\n\n"
            )

    except:

        pass

load_chat()

# ===================================
# SEND MESSAGE
# ===================================

def send_message():

    user_message = entry.get()

    if user_message == "":
        return

    chat_box.insert(

        "end",

        f"You: {user_message}\n\n"
    )

    entry.delete(0, "end")

    personality_prompt = personalities[
        current_personality.get()
    ]

    selected_model = models[
        current_model.get()
    ]

    def ai_thread():

        try:

            full_messages = [

                {

                    "role": "system",

                    "content": personality_prompt
                }
            ]

            full_messages.extend(messages)

            full_messages.append(

                {

                    "role": "user",

                    "content": user_message
                }
            )

            response = client.chat.completions.create(

                model=selected_model,

                messages=full_messages
            )

            ai_reply = response.choices[0].message.content

            chat_box.insert(

                "end",

                f"AI: {ai_reply}\n\n"
            )

            messages.append(

                {

                    "role": "user",

                    "content": user_message
                }
            )

            messages.append(

                {

                    "role": "assistant",

                    "content": ai_reply
                }
            )

            save_chat()

        except Exception as e:

            chat_box.insert(

                "end",

                f"❌ Error:\n{e}\n\n"
            )

    threading.Thread(

        target=ai_thread

    ).start()

# ===================================
# SEND BUTTON
# ===================================

send_button = ctk.CTkButton(

    input_frame,

    text="Send",

    width=120,

    height=45,

    command=send_message
)

send_button.pack(

    side="left",

    padx=5
)

# ===================================
# ENTER KEY SUPPORT
# ===================================

app.bind(

    "<Return>",

    lambda event: send_message()
)

# ===================================
# START APP
# ===================================

app.mainloop()
