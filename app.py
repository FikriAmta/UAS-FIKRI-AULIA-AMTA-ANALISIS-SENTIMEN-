from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

# Load database
df = pd.read_csv("ulasan_mypertamina_UAS.csv")

# Fungsi klasifikasi sentimen
def klasifikasi(score):
    if score <= 2:
        return "Negatif"
    elif score == 3:
        return "Netral"
    else:
        return "Positif"

# Tambah kolom sentimen
df["sentimen"] = df["score"].apply(klasifikasi)

@app.route("/")
def index():
    total = df["sentimen"].value_counts().to_dict()
    data = df[["content", "score", "sentimen"]].head(20)
    return render_template("index.html", data=data, total=total)

if __name__ == "__main__":
    app.run(debug=True)
