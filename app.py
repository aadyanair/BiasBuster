from flask import Flask, render_template, request
from newspaper import Article
from transformers import pipeline

# ✅ Force PyTorch backend
generator = pipeline("text-generation", model="gpt2", framework="pt")

app = Flask(__name__)

def analyze_bias(text):
    prompt = f"""
    Analyze the following text for bias, tone, and emotionally charged language.
    Highlight any biased or laoded phrases. Then rewrite the content in a neutral tone.

    Text:
    {text}

    Output:
    """
    result = generator(prompt, max_length=512, do_sample=True, temperature=0.7)[0]['generated_text']
    return result

@app.route('/', methods=['GET', 'POST'])
def home():
    extracted_text = ""
    analysis = ""
    
    if request.method == 'POST':
        url = request.form.get('url')
        manual_text = request.form.get('manual_text')

        if manual_text:  # If user pasted text manually
            extracted_text = manual_text

        elif url:  # If user provided a URL
            try:
                article = Article(url)
                article.download()
                article.parse()
                extracted_text = article.text
            except Exception as e:
                extracted_text = f"Error extracting article: {str(e)}"
        
        if extracted_text and "Error" not in extracted_text:
            analysis = analyze_bias(extracted_text)

    return render_template('index.html', extracted_text=extracted_text)

if __name__ == '__main__':
    app.run(debug=True)
