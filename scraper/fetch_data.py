import requests
import sqlite3
import time

API_KEY = 'API_KEY' # for safety reasons this key was removed after fetching data, and before pushing to repo
SEARCH_URL = "https://maps.googleapis.com/maps/api/place/textsearch/json"
DETAILS_URL = "https://maps.googleapis.com/maps/api/place/details/json"

DISTRICTS = ["Mokotów", "Wola", "Śródmieście", "Ursynów", "Praga-Południe", "Bielany", "Targówek"]
QUERIES = ["salon fryzjerski", "salon kosmetyczny"]

def fetch_salons():
    conn = sqlite3.connect('salons.db')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS salons (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        address TEXT NOT NULL,
        district TEXT NOT NULL,
        phone TEXT,
        website TEXT,
        services TEXT,
        price_range TEXT,
        rating REAL,
        reviews_count INTEGER
    )
    ''')

    total_fetched = 0

    for district in DISTRICTS:
        for query in QUERIES:
            search_query = f"{query} {district} Warszawa"

            params = {
                'query': search_query,
                'key': API_KEY,
                'language': 'pl'
            }

            while True:
                response = requests.get(SEARCH_URL, params=params).json()
                results = response.get('results', [])

                for place in results:
                    name = place.get('name')
                    address = place.get('formatted_address')
                    rating = place.get('rating')
                    reviews_count = place.get('user_ratings_total')
                    place_id = place.get('place_id')

                    price_level = place.get('price_level')
                    price_range = "$" * price_level if price_level else None

                    phone = None
                    website = None
                    services_str = None

                    if place_id:
                        details_params = {
                            'place_id': place_id,
                            'key': API_KEY,
                            'fields': 'formatted_phone_number,website,types', # Prosimy tylko o te 3 konkretne pola
                            'language': 'pl'
                        }
                        try:
                            details_response = requests.get(DETAILS_URL, params=details_params).json()
                            details_result = details_response.get('result', {})

                            phone = details_result.get('formatted_phone_number')
                            website = details_result.get('website')

                            types = details_result.get('types', [])
                            clean_types = [t.replace('_', ' ') for t in types if t not in ['point_of_interest', 'establishment']]
                            if clean_types:
                                services_str = ", ".join(clean_types)
                        except Exception as e:
                            print(f"Błąd podczas pobierania szczegółów dla {name}: {e}")

                    try:
                        cursor.execute('''
                            INSERT INTO salons (name, address, district, phone, website, services, price_range, rating, reviews_count)
                            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                        ''', (name, address, district, phone, website, services_str, price_range, rating, reviews_count))
                        total_fetched += 1
                    except sqlite3.Error as e:
                        print(f"Błąd bazy danych dla salonu {name}: {e}")

                next_page_token = response.get('next_page_token')
                if not next_page_token:
                    break

                time.sleep(2)
                params['pagetoken'] = next_page_token

    # Deduplikacja
    cursor.execute('''
        DELETE FROM salons
        WHERE id NOT IN (
            SELECT MIN(id)
            FROM salons
            GROUP BY name, address
        )
    ''')

    conn.commit()
    conn.close()

if __name__ == '__main__':
    fetch_salons()