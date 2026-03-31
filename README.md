# Internshala Bot

This project is a simple Selenium script that logs into Internshala, opens the Python internships listing page, and attempts to apply to each internship one by one.

## What The Current Script Does

- Opens Chrome with Selenium.
- Visits `https://internshala.com/login/user`.
- Enters the email and password hardcoded inside `internshala_bot.py`.
- Waits 15 seconds for you to solve CAPTCHA manually, if it appears.
- Opens `https://internshala.com/internships/python-internship/`.
- Loops through internship cards on that page.
- Opens each internship, clicks `Apply now`, and tries to continue the application flow.
- Fills the first visible textarea with the hardcoded cover letter text `"your cover letter"`.
- Clicks the final submit button if it is found.

## Requirements

- Python 3
- Google Chrome
- Selenium 4.18.1

Install dependencies with:

```bash
pip install -r requirements.txt
```

## Before Running

Update these values in [internshala_bot.py](/c:/Users/ASUS/Desktop/INTENSHIP_BOT/internshala_bot.py):

- Replace the hardcoded email in the login section.
- Replace the hardcoded password in the login section.
- Replace the cover letter text if you want a custom message.
- Change the internship URL if you want a category other than Python internships.

## Run

```bash
python internshala_bot.py
```

## Important Notes

- The script currently contains plain-text credentials in code, so you should change or remove them before sharing the project.
- CAPTCHA is not automated. The script pauses for 15 seconds so you can solve it manually.
- The script uses fixed `time.sleep()` waits, so it may fail if the page loads slowly or Internshala changes its layout.
- The script currently clicks the final submit button, so it can send real applications.
- Error handling is basic: if one internship fails, the script skips it and continues with the next one.

## Disclaimer

Use this only for learning and with caution. Automating job applications can violate platform rules or submit incomplete applications if the page flow changes.
