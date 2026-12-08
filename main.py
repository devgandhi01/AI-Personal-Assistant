from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
from openai import OpenAI

# import mysql.connector

load_dotenv()


# def get_db_connection():
#     return mysql.connector.connect(
#         host=os.getenv("DB_HOST"),
#         user=os.getenv("DB_USER"),
#         password=os.getenv("DB_PASSWORD"),
#         port=int(os.getenv("DB_PORT")),
#         database=os.getenv("DB_NAME")
#     )



app = Flask(__name__)
api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key = api_key)

@app.route("/")
def hello_world() :
    return render_template("index.html")

@app.route("/ask", methods = ["POST"])
def ask() :
    question = request.form.get("question")
    response = client.responses.create(
        model = "gpt-6-luna",
        input = [
            {"role" : "system" , "content" : "Act like a helpful personal assistant"},
            {"role" : "user", "content" : question}
        ],
        # We can pass other parameters as well in responses api
        # temperature = 0.7,
        max_output_tokens = 1024
    )

    answer = response.output_text.strip()

    # db = get_db_connection()
    # cursor = db.cursor()

    # try:
    #     query = f"INSERT INTO chat_history (question, answer) VALUES {question , answer}"
    #     cursor.execute(query)
    #     db.commit()
    # finally:
    #     cursor.close()
    #     db.close()
    return jsonify({"response" : answer}), 200
       

@app.route("/summarize", methods = ["POST"])
def summarize() :
    email_text = request.form.get("email")
    prompt = f"summarize the following email in 2-3 sentences : {email_text} "

    response = client.responses.create(
        model = "gpt-6-luna",
        input = [
            {
                "role" : "system",
                "content" : "Act like an expert email assistant"
            },
            {
                "role" : "user",
                "content" : prompt
            }
        ],
        # temperature = 0.3,
        max_output_tokens = 512
    )

    summary = response.output_text.strip()
    return jsonify({"response" : summary}), 200

if __name__ == "__main__" :
 app.run(debug = True)


