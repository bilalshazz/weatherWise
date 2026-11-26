# WeatherWise 🌦️

A desktop weather application written in Python. Enter a city and it shows the current temperature and conditions, using live data from WeatherAPI.

## What it does

* **Start screen** with a custom image and a button to get going
* **Current weather** for any city, showing the temperature in °C and the conditions
* **Input validation**, so empty entries, invalid cities and connection problems each show a clear message
* **Enter key support**, so you can press Enter instead of clicking the button
* **Reset button** to clear the search and start again
* **Custom black and orange theme** built with CustomTkinter

## How to use it

1. Install the required libraries:

```
pip install requests
pip install customtkinter
pip install pillow
```

2. Get a free API key from [weatherapi.com](https://www.weatherapi.com/).
3. Open the script and replace `YOUR_OWN_API_KEY` with your key:

```python
API_KEY = "YOUR_OWN_API_KEY"
```

4. Make sure `weatherWise.png` is in the same folder as the script. If the image is missing, the start screen shows a text title instead.
5. Run the script with Python 3, click **Check the Weather**, type in a city and press **Get Weather**.

## Built with

* Python 3
* Tkinter and CustomTkinter for the interface
* Requests for talking to the API
* Pillow for loading the start screen image
* WeatherAPI for the weather data
