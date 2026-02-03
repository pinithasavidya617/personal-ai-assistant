from app import run_agent
import gradio as gr

def chat(user_query):
    return run_agent(user_query)

ui = gr.Interface(
    fn=chat,
    inputs=[gr.Textbox(lines=2, placeholder="Ask questions about News")],
    outputs=gr.Textbox(lines=15),
    title="Personal AI Assistant",
    description="Type anything you like"
)

ui.launch(share=True)