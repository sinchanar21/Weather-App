from flask import Flask, request, jsonify, render_template_string
import requests
from config import API_KEY

app = Flask(__name__)

HTML = '''
<!doctype html>
<title>Weather API</title>
<h1>Weather (JSON)</h1>
<form action="/weather">
  <label>City: <input name="city"></label>
  <input type="submit" value="Get">
</form>
<p>Example: <a href="/weather?city=London">/weather?city=London</a></p>
'''


@app.route('/')
def index():
    return render_template_string(HTML)


@app.route('/weather')
def weather():
    city = request.args.get('city')
    if not city:
        return jsonify({'error': 'missing city parameter'}), 400
    url = 'https://api.openweathermap.org/data/2.5/weather'
    params = {'q': city, 'appid': API_KEY, 'units': 'metric'}
    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        return jsonify(resp.json())
    except requests.RequestException as e:
        return jsonify({'error': 'request failed', 'detail': str(e)}), 502


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
