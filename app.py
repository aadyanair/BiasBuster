from flask import Flask, render_template, request
from newspaper import Article

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    extracted_text = ""
    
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

    return render_template('index.html', extracted_text=extracted_text)

if __name__ == '__main__':
    app.run(debug=True)
