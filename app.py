from flask import Flask, render_template, request
from weather import get_current_weather
from waitress import serve

app = Flask(__name__)

@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/weather', methods=['GET', 'POST'])
def get_weather():
    # Accept both GET and POST for flexibility
    city = request.form.get('city') if request.method == 'POST' else request.args.get('city')

    if not city or not city.strip():
        city = "Nagpur"

    weather_data = get_current_weather(city)

    # Defensive: API might return non-JSON on errors
    if not isinstance(weather_data, dict) or str(weather_data.get('cod')) != "200":
        return render_template('city-not-found.html', city=city)
    try:
        return render_template(
            "weather.html",
            title=weather_data["name"],
            status=weather_data["weather"][0]["description"].capitalize(),
            temp=f"{weather_data['main']['temp']:.1f}",
            feels_like=f"{weather_data['main']['feels_like']:.1f}"
        )
    except Exception as e:
        # Extra fallback for unforeseen errors
        return render_template('city-not-found.html', city=city)


if __name__ == "__main__":
    serve(app, host="0.0.0.0", port=5000)