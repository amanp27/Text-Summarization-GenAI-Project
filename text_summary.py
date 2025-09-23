import torch
import gradio as gr
# Use a pipeline as a high-level helper
from transformers import pipeline

model = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6", 
                torch_dtype=torch.bfloat16) #(it compresss thr model without drgrading the model performance)


# text = """Narendra Damodardas Modi[a] (born 17 September 1950) is an Indian politician who has served as the prime minister of India since 2014. Modi was the chief minister of Gujarat from 2001 to 2014 and is the member of parliament (MP) for Varanasi. He is a member of the Bharatiya Janata Party (BJP) and of the Rashtriya Swayamsevak Sangh (RSS), a right-wing Hindutva paramilitary volunteer organisation. He is the longest-serving prime minister outside the Indian National Congress."""

# print(model(text))

def summary(input):
    output = model(input)
    return output[0]['summary_text']

gr.close_all()

# demo = gr.Interface(fn = summary, inputs = 'text', outputs = 'text')
demo = gr.Interface(fn = summary,
                    inputs = [gr.Textbox(label = "Input text to Summarize", lines = 6)],
                    outputs = [gr.Textbox(label = "Summarized Text", lines = 4)],
                    title = "Text Summarization",
                    description = "THIS APPLICATION IS USED TO SUMMARIZE THE TEXT")
demo.launch()