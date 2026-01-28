print("\n     INTERNATIONAL TICKET BOOKING SERVICE     \n")

def flight_data():
    return{
        "australia": {
            "sydney": {
                "Plane": "PIA",
                "Flight_Date": "28 Jan 2026",
                "Flight_Time": "03:15 pm",
                "Seat_No": "034B",
                "Price": "$2500 USD"
            },
            "melbourne": {
                "Plane": "PIA",
                "Flight_Date": "29 Jan 2026",
                "Flight_Time": "09:45 pm",
                "Seat_No": "0104D",
                "Price": "$2550 USD"
            }
        },
        "uae": {
            "dubia": {
                "Plane": "Emirates",
                "Flight_Date": "30 Jan 2026",
                "Flight_Time": "04:30 am",
                "Seat_No": "A078",
                "Price": "$1250 USD"
            },
            "abu dubia": {
                "Plane": "Emirates",
                "Flight_Date": "31 Jan 2026",
                "Flight_Time": "12:30 pm",
                "Seat_No": "A118",
                "Price": "$1300 USD"
            }
        },
        "germany": {
            "berlin": {
                "Plane": "Air Blue",
                "Flight_Date": "03 Feb 2026",
                "Flight_Time": "06:45 pm",
                "Seat_No": "0134G",
                "Price": "$2250 USD"
            },
            "bremen": {
                "Plane": "Air Blue",
                "Flight_Date": "02 Feb 2026",
                "Flight_Time": "10:15 am",
                "Seat_No": "201J",
                "Price": "$2300 USD"
            }
        }
    }
    

def select_country(flight):
    print("\n     AVALIBLE COUNTRIES     \n")
    
    for country in flight:
        print("→", country.title())
        
    country = input("\nSelect a Country: ").lower()
    if country in flight:
        return country
    else:
        print("\nInvalid Country❌")
        return None
    
def select_city(flight, country):
    print("\n     AVALIBLE CITIES     \n")
    
    for city in flight[country]:
        print("→", city.title())
        
    city = input("\nSelect a City: ").lower()
    if city in flight[country]:
        return city
    else:
        print("\nInvalid City❌")
        return None
    
def show_flight_datail(flight_info):
    print("\n     FLIGHT DETAILS     \n")
    for key, value in flight_info.items():
        print(f"{key}: {value}")
        
def passenger_info(country, city, flight_info):
    print("\n     PASSENGER DETAILS     \n")
    name = input("Enter your Name: ")
    passport = input("Enter your Passport_No: ")
    
    print("\n✅ TICKET BOOKED SUCCESSFULLY     \n")
    print("     BOOKING DETAILS     \n")
    print(f"Passenger Name  : {name}")
    print(f"Passport No     : {passport}")
    print(f"Country         : {country.title()}")
    print(f"City            : {city.title()}")
    
    print("\n     FLIGHT INFORMATION     \n")
    for key, value in flight_info.items():
        print(f"{key}: {value}")

    print("    THANK YOU FOR BOOKING WITH US     ")
    

def main():
    flight = flight_data()
    country = select_country(flight)
    if not country:
        return
    
    city = select_city(flight, country)
    if not city:
        return
    
    flight_info = flight[country][city]
    show_flight_datail(flight_info)
    passenger_info(country, city, flight_info)
    
main()