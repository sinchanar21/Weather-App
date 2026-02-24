import tkinter as tk
from tkinter import ttk
from io import BytesIO
import requests
from PIL import Image, ImageTk
from config import API_KEY
from datetime import datetime, timedelta


def get_weather(city: str):
    """Fetch current weather for `city` from OpenWeatherMap.

    Returns parsed JSON on success, or None on failure.
    """
    if not city:
        print('get_weather: empty city')
        return None
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        print(f'get_weather error for city={city}:', repr(e))
        # attempt to return any JSON error body if available
        try:
            return resp.json()
        except Exception:
            return None


def fetch_icon(icon_code: str):
    try:
        if not icon_code:
            print('fetch_icon: no icon code provided')
            return None
        url = f"https://openweathermap.org/img/wn/{icon_code}@2x.png"
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        img = Image.open(BytesIO(resp.content)).convert("RGBA")
        photo = ImageTk.PhotoImage(img)
        return photo
    except Exception as e:
        # Print the exception so users can see why the image failed to load
        print(f'fetch_icon error for code={icon_code}:', repr(e))
        return None


class WeatherApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Weather App")
        # increased window size for better layout of details
        self.geometry("360x360")
        self.resizable(False, False)

        self.columnconfigure(0, weight=1)

        frm = ttk.Frame(self, padding=12)
        frm.grid(sticky="NSEW")

        self.city_var = tk.StringVar()
        ttk.Label(frm, text="City:").grid(column=0, row=0, sticky="W")
        self.city_entry = ttk.Entry(frm, textvariable=self.city_var, width=30)
        self.city_entry.grid(column=1, row=0, sticky="W")

        self.search_btn = ttk.Button(frm, text="Get Weather", command=self.on_search)
        self.search_btn.grid(column=2, row=0, padx=6)

        self.result_lbl = ttk.Label(frm, text="", font=(None, 12))
        self.result_lbl.grid(column=0, row=1, columnspan=3, pady=(12, 0))

        self.icon_label = ttk.Label(frm)
        self.icon_label.grid(column=0, row=2, columnspan=3)

        self.status_lbl = ttk.Label(frm, text="", foreground="red")
        self.status_lbl.grid(column=0, row=3, columnspan=3, pady=(8, 0))

        # additional weather details area
        details_frame = ttk.Frame(frm)
        details_frame.grid(column=0, row=4, columnspan=3, pady=(8, 0), sticky="W")

        self.humidity_lbl = ttk.Label(details_frame, text="")
        self.humidity_lbl.grid(column=0, row=0, sticky="W")
        self.pressure_lbl = ttk.Label(details_frame, text="")
        self.pressure_lbl.grid(column=0, row=1, sticky="W")
        self.wind_lbl = ttk.Label(details_frame, text="")
        self.wind_lbl.grid(column=1, row=0, sticky="W", padx=(12, 0))
        self.coords_lbl = ttk.Label(details_frame, text="")
        self.coords_lbl.grid(column=1, row=1, sticky="W", padx=(12, 0))
        self.sun_lbl = ttk.Label(details_frame, text="")
        self.sun_lbl.grid(column=0, row=2, columnspan=2, sticky="W")

    def on_search(self):
        city = self.city_var.get().strip()
        if not city:
            self.status_lbl.config(text="Please enter a city name.")
            return

        # show loading state
        self.status_lbl.config(text="Loading...")
        self.update_idletasks()

        data = get_weather(city)

        # OpenWeatherMap sometimes returns cod as int or string; normalize to int when possible
        code = data.get("cod") if data else None
        try:
            code_int = int(code) if code is not None else 0
        except Exception:
            code_int = 0

        if not data or code_int != 200:
            msg = data.get("message", "Could not get weather.") if data else "Network error."
            self.result_lbl.config(text="")
            self.icon_label.config(image="")
            self.status_lbl.config(text=msg.capitalize())
            return

        name = data.get("name")
        temp = data.get("main", {}).get("temp")
        desc = data.get("weather", [{}])[0].get("description", "").capitalize()
        icon = data.get("weather", [{}])[0].get("icon")

        self.result_lbl.config(text=f"{name}: {temp}°C — {desc}")
        img = fetch_icon(icon)
        if img:
            # keep a persistent reference on the app instance to avoid garbage collection
            self._icon_image = img
            self.icon_label.config(image=self._icon_image)
        else:
            # clear any previous image
            self._icon_image = None
            self.icon_label.config(image="")

        # additional fields
        humidity = data.get("main", {}).get("humidity")
        pressure = data.get("main", {}).get("pressure")
        wind = data.get("wind", {}).get("speed")
        coord = data.get("coord", {})
        lon = coord.get("lon")
        lat = coord.get("lat")
        sys = data.get("sys", {})
        sunrise = sys.get("sunrise")
        sunset = sys.get("sunset")
        tz_offset = data.get("timezone", 0)

        self.humidity_lbl.config(text=f"Humidity: {humidity}%" if humidity is not None else "Humidity: N/A")
        self.pressure_lbl.config(text=f"Pressure: {pressure} hPa" if pressure is not None else "Pressure: N/A")
        self.wind_lbl.config(text=f"Wind: {wind} m/s" if wind is not None else "Wind: N/A")
        self.coords_lbl.config(text=f"Coords: {lat}, {lon}" if lat is not None and lon is not None else "Coords: N/A")

        def fmt_time(ts):
            try:
                dt = datetime.utcfromtimestamp(ts) + timedelta(seconds=tz_offset)
                return dt.strftime('%H:%M')
            except Exception:
                return 'N/A'

        sun_text = f"Sunrise: {fmt_time(sunrise)}       Sunset: {fmt_time(sunset)}"
        self.sun_lbl.config(text=sun_text)

        # clear loading state
        self.status_lbl.config(text="")


if __name__ == "__main__":
    app = WeatherApp()
    app.mainloop()
