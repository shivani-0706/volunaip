import requests

url = "http://localhost:8080/submit_report"
data = {
    "raw_text": "Test report",
    "report_file": ""
}
# But we need to simulate a logged-in session, which is hard.
# Let's just create a test route in app.py that doesn't need login, or I'll just look at app.py directly.
