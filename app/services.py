import math
from datetime import date, datetime, time

import ephem
from fastapi import HTTPException
from geopy.geocoders import Nominatim

from app.constants import DETAILED_INTERPRETATIONS, ZODIAC_SIGNS
from app.models import BirthChartRequest


class BirthChartService:
    def deg_to_zodiac(self, degrees: float):
        degrees = degrees % 360
        sign_idx = int(degrees // 30)
        sign_deg = degrees % 30
        return ZODIAC_SIGNS[sign_idx], round(sign_deg, 2)

    def generate_birth_chart(self, payload: BirthChartRequest) -> dict:
        try:
            parsed_birth_date = date(payload.year, payload.month, payload.day)
            parsed_birth_time = time(payload.hour, payload.minute)
        except ValueError:
            raise HTTPException(
                status_code=400,
                detail="Geçersiz tarih veya saat değeri girdiniz."
            )

        lat = payload.latitude
        lon = payload.longitude

        if lat is None or lon is None:
            if not payload.city:
                raise HTTPException(
                    status_code=400,
                    detail="Lütfen 'city' (şehir adı) veya 'latitude' / 'longitude' koordinatlarını girin.",
                )
            geolocator = Nominatim(user_agent="astro_flutter_backend_app")
            location = geolocator.geocode(payload.city)
            if not location:
                raise HTTPException(
                    status_code=404,
                    detail="Belirtilen şehir konumu bulunamadı. Lütfen geçerli bir şehir yazın.",
                )
            lat = location.latitude
            lon = location.longitude

        obs = ephem.Observer()
        obs.lat = str(lat)
        obs.lon = str(lon)
        obs.elevation = 0

        dt_local = datetime.combine(parsed_birth_date, parsed_birth_time)
        dt_utc = ephem.Date(dt_local) - (3.0 / 24.0)
        obs.date = dt_utc

        celestial_bodies = {
            "Güneş": ephem.Sun(obs),
            "Ay": ephem.Moon(obs),
            "Merkür": ephem.Mercury(obs),
            "Venüs": ephem.Venus(obs),
            "Mars": ephem.Mars(obs),
            "Jüpiter": ephem.Jupiter(obs),
            "Satürn": ephem.Saturn(obs),
            "Uranüs": ephem.Uranus(obs),
            "Neptün": ephem.Neptune(obs),
            "Plüton": ephem.Pluto(obs),
        }

        planet_results = []
        for planet_name, body in celestial_bodies.items():
            ecl = ephem.Ecliptic(body)
            lon_deg = math.degrees(ecl.lon)
            sign, deg = self.deg_to_zodiac(lon_deg)
            planet_results.append(
                {
                    "planet": planet_name,
                    "sign": sign,
                    "degree": deg,
                    "total_ecliptic_longitude": round(lon_deg, 2),
                }
            )

        sidereal_time = float(obs.sidereal_time())
        lat_rad = math.radians(float(obs.lat))
        eps = math.radians(23.4392911)
        y = -math.cos(sidereal_time)
        x = math.sin(sidereal_time) * math.cos(eps) + math.tan(lat_rad) * math.sin(eps)
        asc_rad = math.atan2(y, x)

        asc_deg = (math.degrees(asc_rad) + 360) % 360
        asc_sign, asc_deg_in_sign = self.deg_to_zodiac(asc_deg)
        sun_data = planet_results[0]
        moon_data = planet_results[1]

        return {
            "name": payload.name,
            "input_summary": {
                "birth_date": parsed_birth_date.strftime("%d.%m.%Y"),
                "birth_time": parsed_birth_time.strftime("%H:%M"),
                "location_used": {
                    "city": payload.city,
                    "latitude": round(lat, 4),
                    "longitude": round(lon, 4),
                },
            },
            "core_placements": {
                "sign": sun_data["sign"],
                "degree": sun_data["degree"],
                "total_degree": sun_data["total_ecliptic_longitude"],
                "analysis": DETAILED_INTERPRETATIONS.get(sun_data["sign"], {}),
            },
            "rising": {
                "sign": asc_sign,
                "degree": asc_deg_in_sign,
                "total_degree": round(asc_deg, 2),
                "analysis": DETAILED_INTERPRETATIONS.get(asc_sign, {}),
            },
            "moon": {
                "sign": moon_data["sign"],
                "degree": moon_data["degree"],
                "total_degree": moon_data["total_ecliptic_longitude"],
                "analysis": DETAILED_INTERPRETATIONS.get(moon_data["sign"], {}),
            },
            "all_planets": planet_results,
            "raw_ascending_degree": round(asc_deg, 2),
        }
