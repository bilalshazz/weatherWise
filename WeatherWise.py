# WeatherWise

import os
import requests
import tkinter as tk
import customtkinter as ctk

try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True

except ImportError:
    PIL_AVAILABLE = False

API_KEY = "YOUR_OWN_API_KEY"
base_url = "https://api.weatherapi.com/v1"

ctk.set_window_scaling(1.0)
ctk.set_widget_scaling(1.0)

# Colour scheme

BLACK = "#000000"
ORANGE = "#FF8C00"
ORANGE_HOVER = "#FFA733"
WHITE = "#FFFFFF"
WHITE_HOVER = "#DDDDDD"
GREY = "#1A1A1A"

class WeatherApp:

    def __init__(self, master):

        self.master = master

        # Adjusting the window

        self.master.title("WeatherWise")
        self.master.geometry("800x500")
        self.master.resizable(False, False)
        self.master.configure(fg_color = BLACK)

        self.show_start_page()

    # Function to clear the window before showing a new page

    def clear_page(self):

        for widget in self.master.winfo_children():
            widget.destroy()

    def show_start_page(self):

        self.clear_page()

        self.start_frame = tk.Frame(self.master, width = 800, height = 500, bg = BLACK)
        self.start_frame.pack(fill = "both", expand = True)
        self.start_frame.pack_propagate(False)

        # Loading the image

        image_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "weatherWise.png")

        try:

            if PIL_AVAILABLE:
                image = Image.open(image_path).resize((800, 500), Image.LANCZOS)
                self.start_image = ImageTk.PhotoImage(image)

            else:
                self.start_image = tk.PhotoImage(file = image_path)

            self.image_label = tk.Label(self.start_frame, image = self.start_image, bd = 0)
            self.image_label.place(x = 0, y = 0, relwidth = 1, relheight = 1)

        except Exception:

            self.image_label = tk.Label(self.start_frame, text = "WeatherWise", font = ("Arial", 48, "bold"), fg = ORANGE, bg = BLACK)
            self.image_label.place(relx = 0.5, rely = 0.4, anchor = "center")

        # Adding a button

        self.start_button = ctk.CTkButton(self.start_frame, text = "Check the Weather", command = self.show_weather_page, fg_color = ORANGE, hover_color = ORANGE_HOVER, text_color = BLACK, font = ("Arial", 14, "bold"), width = 180, height = 40, corner_radius = 8)
        self.start_button.place(relx = 0.5, rely = 0.92, anchor = "center")

    # Weather window

    def show_weather_page(self):

        self.clear_page()

        self.main_frame = tk.Frame(self.master, bg = BLACK)
        self.main_frame.pack(fill = "both", expand = True)

        # Adding a title

        self.title_label = tk.Label(self.main_frame, text = "WeatherWise", font = ("Arial", 32, "bold"), fg = ORANGE, bg = BLACK)
        self.title_label.pack(pady = (30, 5))

        # Adding a label

        self.city_label = tk.Label(self.main_frame, text = "Location: ", font = ("Arial", 20), fg = WHITE, bg = BLACK)
        self.city_label.pack(pady = 5)

        # Adding an entry field

        self.city_entry = tk.Entry(self.main_frame, justify = "center", font = ("Arial", 16), width = 30, bg = GREY, fg = WHITE, insertbackground = ORANGE, relief = "flat", highlightthickness = 2, highlightbackground = WHITE, highlightcolor = ORANGE)
        self.city_entry.pack(pady = 5, ipady = 5)
        self.city_entry.focus_set()
        self.city_entry.bind("<Return>", lambda event: self.get_weather())

        # Displaying weather result

        self.weather_result = tk.Label(self.main_frame, text = "", justify = "center", font = ("Arial", 20), fg = WHITE, bg = BLACK)
        self.weather_result.pack(pady = 40)

        # Adding buttons

        self.frame = tk.Frame(self.main_frame, bg = BLACK)
        self.frame.pack(side = "bottom", pady = 20)

        self.weather_button = ctk.CTkButton(self.frame, text = "Get Weather", command = self.get_weather, fg_color = ORANGE, hover_color = ORANGE_HOVER, text_color = BLACK, font = ("Arial", 14, "bold"), width = 150, height = 40, corner_radius = 8)
        self.weather_button.pack(side = "left", padx = 5)

        self.reset_button = ctk.CTkButton(self.frame, text = "Reset", command = self.reset, fg_color = WHITE, hover_color = WHITE_HOVER, text_color = BLACK, font = ("Arial", 14, "bold"), width = 150, height = 40, corner_radius = 8)
        self.reset_button.pack(side = "left", padx = 5)

    # Function to get current weather

    def get_weather(self):

        city = self.city_entry.get().strip()

        if not city:
            self.weather_result.config(text = "Please enter a city!", fg = ORANGE)
            return

        try:
            url = f"{base_url}/current.json"
            response = requests.get(url, params = {"key": API_KEY, "q": city}, timeout = 10)

        except requests.exceptions.RequestException:
            self.weather_result.config(text = "Connection error!", fg = ORANGE)
            return

        if response.status_code == 200:
            weather_data = response.json()

            if "error" in weather_data or "location" not in weather_data:
                msg = weather_data.get("error", {}).get("message", "Invalid city!")
                self.weather_result.config(text = f"Error: {msg}", fg = ORANGE)
                return

            returned_city = weather_data["location"]["name"].lower()

            if returned_city != city.lower():
                self.weather_result.config(text = "Invalid city!", fg = ORANGE)
                return

            temp_c = round(weather_data["current"]["temp_c"])
            condition = weather_data["current"]["condition"]["text"]

            self.weather_result.config(text = f"{temp_c}°C\n{condition}", fg = WHITE)

        else:
            self.weather_result.config(text = f"Error fetching data: {response.status_code}", fg = ORANGE)

    def reset(self):
        self.city_entry.delete(0, tk.END)
        self.weather_result.config(text = "")

if __name__ == "__main__":
    window = ctk.CTk()
    app = WeatherApp(window)
    window.mainloop()

