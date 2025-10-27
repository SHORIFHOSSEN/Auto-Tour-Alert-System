import time

import requests
import selectorlib
import smtplib, ssl
import os
import time

"INSERT INTO events VALUES ('Tigers','Tiger City','2088.10.14')"
"SELECT * FROM events WHERE date = '2088.10.15'"
"DELETE FROM events WHERE band = 'Tigers'"

URL = "https://programmer100.pythonanywhere.com/tours/"
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) '
                  'AppleWebKit/537.36 (KHTML, like Gecko) '
                  'Chrome/39.0.2171.95 Safari/537.36'
}

def scrape(url):
    """Scrape the page source from the URL"""
    response = requests.get(url, headers=HEADERS)
    source = response.text
    return source

def extract(source):
    extractor = selectorlib.Extractor.from_yaml_file("extract.yaml")
    value = extractor.extract(source)["tours"]
    return value

def send_email(subject, message):
    host = "smtp.gmail.com"
    port = 465

    username = "shorifhossain248@gmail.com"
    password = "mlnq juhl cxya mfbn"

    receiver = "shorifhossain248@gmail.com"
    context = ssl.create_default_context()


    # --- Add Subject and From/To headers here ---
    email_message = f"Subject: {subject}\n"
    email_message += f"From: {username}\n"
    email_message += f"To: {receiver}\n\n"
    email_message += message

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, email_message.encode("utf-8"))


def store(extracted):
    with open("data.txt", "a") as file:
        file.write(extracted + "\n")

def read(extracted):
    with open("data.txt", "r") as file:
        return file.read()

if __name__ == "__main__":
    while True:
        scraped = scrape(URL)
        extracted = extract(scraped)
        print(extracted)

        content = read(extracted)

        if extracted != "No upcoming tours":
            if extracted not in content:
                store(extracted)
                send_email(
                    subject="New Tour Alert!",
                    message=f"Hey! A new event was found:\n\n{extracted}"
                )
        time.sleep(2)



