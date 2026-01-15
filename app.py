import os
import gradio as gr
from google import genai
from dotenv import load_dotenv

# 1. Setup
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=api_key)

# 2. The AI Logic Function
def generate_story(topic, style):
    if not topic:
        return "Please enter a topic!"
    
    prompt = f"Write a {style} about: {topic}. Keep it under 4 sentences."
    
    try:
        response = client.models.generate_content(
            model="gemini-flash-latest", 
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Error: {e}"

# 3. The Web UI Layout
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# ✍️ My First GenAI Creative Suite")
    gr.Markdown("Type a topic below and let Gemini write for you!")
    
    with gr.Row():
        user_input = gr.Textbox(label="What should I write about?", placeholder="e.g. A space-traveling cat")
        style_choice = gr.Dropdown(label="Choose a Style", choices=["Funny Story", "Serious Poem", "Technical Fact"], value="Funny Story")
    
    output_text = gr.Textbox(label="AI Response", lines=5)
    submit_btn = gr.Button("Generate Magic ✨")

    # Link the button to the function
    submit_btn.click(fn=generate_story, inputs=[user_input, style_choice], outputs=output_text)

# 4. Launch!
if __name__ == "__main__":
    demo.launch()