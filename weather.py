import requests
from PIL import Image, ImageDraw, ImageFont

URL = ("https://api.open-meteo.com/v1/forecast?latitude=-29.86&longitude=31.02"
       "&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,"
       "uv_index_max,weather_code&timezone=Africa%2FJohannesburg&forecast_days=1")
d = requests.get(URL, timeout=30).json()["daily"]

hi = round(d["temperature_2m_max"][0])
lo = round(d["temperature_2m_min"][0])
rain = d["precipitation_probability_max"][0]
uv = round(d["uv_index_max"][0])
code = d["weather_code"][0]

if code == 0: sky = "Clear skies"
elif code <= 3: sky = "Partly cloudy"
elif code in (45, 48): sky = "Foggy"
elif code < 70 or 80 <= code <= 82: sky = "Rainy"
elif code >= 95: sky = "Thunderstorms"
else: sky = "Mixed weather"

tip = ("Rain likely: try a museum, market or mall." if rain >= 50
       else "Great day for the beachfront!" if hi >= 22
       else "Mild day: perfect for a walk or a coffee spot.")

# Image (1080x1350)
img = Image.new("RGB", (1080, 1350), "#0b6e99")
dr = ImageDraw.Draw(img)
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
dr.text((540, 170), "EXPLORE DURBAN", font=ImageFont.truetype(B, 64), fill="white", anchor="mm")
dr.text((540, 270), "Today's Weather", font=ImageFont.truetype(R, 48), fill="#cfeaf5", anchor="mm")
dr.text((540, 560), f"{hi}°C", font=ImageFont.truetype(B, 260), fill="white", anchor="mm")
dr.text((540, 770), sky, font=ImageFont.truetype(B, 80), fill="#ffd166", anchor="mm")
dr.text((540, 900), f"Low {lo}°C  |  Rain {rain}%  |  UV {uv}", font=ImageFont.truetype(R, 48), fill="white", anchor="mm")
dr.text((540, 1100), tip, font=ImageFont.truetype(R, 40), fill="white", anchor="mm")
dr.text((540, 1260), "Find more at exploredurban.co.za", font=ImageFont.truetype(R, 36), fill="#cfeaf5", anchor="mm")
img.save("latest.jpg", quality=92)

caption = (f"☀️ Durban today: {sky}, high {hi}°C, low {lo}°C, {rain}% chance of rain, UV {uv}.\n"
           f"{tip}\n\nPlan your day: exploredurban.co.za\n\n"
           "#Durban #ExploreDurban #KZN #DurbanWeather #SouthAfrica")
open("caption.txt", "w", encoding="utf-8").write(caption)
