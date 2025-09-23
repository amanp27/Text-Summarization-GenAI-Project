# 📝 Text Summarizer with DistilBART & Gradio
## 📌 Overview

This project is a Text Summarization Web App built using Hugging Face’s DistilBART model
and Gradio for an interactive user interface.
It allows users to input long passages of text and quickly generate concise, meaningful summaries.

## 🚀 Features

* ✨ Summarizes long text into short, readable sentences.

* ⚡ Powered by DistilBART, a faster and lighter variant of BART.

* 🖥️ Interactive and user-friendly Gradio UI.

* 🔄 Supports real-time text summarization.

## 🛠️ Tech Stack

* Python 3.10+

* Transformers (Hugging Face)

* PyTorch

* Gradio

## 📂 Project Structure
```
text-summarizer/
│── app.py               # Main Gradio app
│── requirements.txt     # Dependencies
│── README.md            # Project documentation
```

## ⚙️ Installation

1. Clone the repository:
```
git clone https://github.com/your-username/text-summarizer.git
cd text-summarizer
```

2. Create and activate environment (Conda recommended):
```
conda create -n text python=3.10 -y
conda activate text
```

3. Install dependencies:
```
pip install -r requirements.txt
```

## 📌 Example

Input:
```
Artificial Intelligence (AI) is transforming industries by automating tasks, 
enhancing decision-making, and enabling new innovations...
```

Output Summary:
```
AI is revolutionizing industries through automation, better decisions, and innovation.
```