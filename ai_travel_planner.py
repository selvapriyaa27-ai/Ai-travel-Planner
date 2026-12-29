import streamlit as st
import pandas as pd
from datetime import date, timedelta

st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="🧭",
    layout="wide"
)

# Sample Destinations
DESTINATIONS = {
    "Ooty": {
        "area": "Ooty Town Centre",
        "distance": 280,
        "local_km": 25,
        "places": [
            ("Botanical Garden", "Nature", "09:00 AM", 250),
            ("Ooty Lake", "Nature", "11:30 AM", 200),
            ("Doddabetta Peak", "Nature", "02:30 PM", 300),
            ("Tea Museum", "History", "10:00 AM", 250),
            ("Rose Garden", "Nature", "02:00 PM", 200),
            ("Local Market", "Shopping", "04:30 PM", 300),
        ],
    },

    "Kodaikanal": {
        "area": "Kodaikanal Town Centre",
        "distance": 460,
        "local_km": 22,
        "places": [
            ("Kodai Lake", "Nature", "09:00 AM", 150),
            ("Coaker's Walk", "Nature", "11:30 AM", 100),
            ("Bryant Park", "Nature", "02:00 PM", 150),
            ("Pillar Rocks", "Nature", "09:30 AM", 200),
            ("Local Chocolate Shops", "Shopping", "04:00 PM", 300),
        ],
    },

    "Madurai": {
        "area": "Madurai City Centre",
        "distance": 160,
        "local_km": 18,
        "places": [
            ("Meenakshi Amman Temple", "Temple", "08:00 AM", 100),
            ("Thirumalai Nayakkar Palace", "History", "11:00 AM", 150),
            ("Gandhi Memorial Museum", "History", "02:30 PM", 100),
            ("Local Market", "Shopping", "05:00 PM", 300),
        ],
    },

    "Rameswaram": {
        "area": "Rameswaram Town",
        "distance": 230,
        "local_km": 30,
        "places": [
            ("Ramanathaswamy Temple", "Temple", "08:00 AM", 100),
            ("Pamban Bridge Viewpoint", "Nature", "11:00 AM", 100),
            ("Dhanushkodi", "Nature", "02:00 PM", 250),
            ("Agni Theertham", "Nature", "04:30 PM", 0),
        ],
    },

    "Chennai": {
        "area": "Central Chennai",
        "distance": 350,
        "local_km": 25,
        "places": [
            ("Marina Beach", "Nature", "06:30 AM", 0),
            ("Government Museum", "History", "10:00 AM", 100),
            ("Kapaleeshwarar Temple", "Temple", "02:00 PM", 50),
            ("T. Nagar Shopping", "Shopping", "05:00 PM", 500),
        ],
    },
}


def money(amount):
    return f"₹{amount:,.0f}"


# Itinerary Generation
def build_itinerary(destination, start_date, days, interests, travelers):

    places = DESTINATIONS[destination]["places"]

    if interests:
        selected = [
            p for p in places if p[1] in interests
        ]
    else:
        selected = places

    if len(selected) < 2:
        selected = places

    rows = []

    for day_index in range(days):

        trip_date = start_date + timedelta(days=day_index)

        first = (day_index * 2) % len(selected)

        todays_places = [
            selected[first],
            selected[(first + 1) % len(selected)]
        ]

        if len(selected) > 2:
            todays_places.append(
                selected[(first + 2) % len(selected)]
            )

        rows.append({
            "Date": trip_date.isoformat(),
            "Day": f"Day {day_index + 1}",
            "Time": "08:00 AM",
            "Place / Activity": "Breakfast",
            "Estimated Group Cost (₹)": travelers * 150
        })

        for place, category, time, ticket in todays_places:

            rows.append({
                "Date": trip_date.isoformat(),
                "Day": f"Day {day_index + 1}",
                "Time": time,
                "Place / Activity": place,
                "Estimated Group Cost (₹)": ticket * travelers
            })

        rows.append({
            "Date": trip_date.isoformat(),
            "Day": f"Day {day_index + 1}",
            "Time": "01:00 PM",
            "Place / Activity": "Lunch and Rest",
            "Estimated Group Cost (₹)": travelers * 200
        })

    return pd.DataFrame(rows)


# Main Title
st.title("🧭 AI Travel Planner")

st.write(
    "Plan your dates, destinations, hotels, transport and budget."
)

st.info(
    "This is a student prototype. Distances, hotel rates and transport "
    "prices are estimates, not live booking information."
)


# Sidebar
with st.sidebar:

    st.header("Plan Your Trip")

    start_city = st.text_input(
        "Starting City",
        "Salem"
    ).strip().title()

    # Destination: User can enter any city
    destination = st.text_input(
        "Destination",
        value="Ooty",
        placeholder="Enter any city name"
    ).strip().title()

    # Distance for destination
    default_distance = DESTINATIONS.get(
        destination, {}
    ).get("distance", 100)

    distance = st.number_input(
        "Estimated One-way Distance (km)",
        min_value=1,
        value=int(default_distance),
        step=10
    )

    start_date = st.date_input(
        "Start Date",
        value=date.today() + timedelta(days=7),
        min_value=date.today()
    )

    end_date = st.date_input(
        "End Date",
        value=date.today() + timedelta(days=9),
        min_value=date.today()
    )

    travelers = st.number_input(
        "Number of Travelers",
        min_value=1,
        max_value=30,
        value=2
    )

    budget = st.number_input(
        "Total Budget (₹)",
        min_value=1000,
        value=15000,
        step=500
    )

    interests = st.multiselect(
        "Travel Interests",
        ["Nature", "Temple", "History", "Shopping"],
        default=["Nature", "History"]
    )

    transport_preference = st.selectbox(
        "Preferred Transport",
        ["Budget Friendly", "Bus", "Train", "Car"]
    )

    hotel_category = st.selectbox(
        "Hotel Category",
        ["Budget", "Standard", "Premium"]
    )

    room_capacity = st.selectbox(
        "People Per Room",
        [1, 2, 3, 4],
        index=1
    )

    food_per_person = st.number_input(
        "Food Budget Per Person / Day (₹)",
        min_value=100,
        value=400,
        step=50
    )

    generate = st.button(
        "✨ Generate My Trip",
        type="primary"
    )


# Validation
if not destination:
    st.error("Please enter a destination city.")
    st.stop()

if not start_city:
    st.error("Please enter a starting city.")
    st.stop()

if end_date < start_date:
    st.error("End date must be on or after the start date.")
    st.stop()


# Trip Calculations
days = (end_date - start_date).days + 1

travelers = int(travelers)

nights = max(days - 1, 0)

rooms = (
    travelers + room_capacity - 1
) // room_capacity


# Existing destination or new destination
trip = DESTINATIONS.get(destination, {
    "area": destination + " City Centre",
    "distance": distance,
    "local_km": 20,
    "places": [
        ("Popular Nature Spot", "Nature", "09:00 AM", 100),
        ("Local Museum", "History", "11:30 AM", 100),
        ("City Park", "Nature", "02:00 PM", 50),
        ("Shopping Centre", "Shopping", "04:00 PM", 100),
        ("Famous Temple", "Temple", "05:00 PM", 50),
    ]
})

# Update distance
trip["distance"] = int(distance)

# Add new destination to dictionary
DESTINATIONS[destination] = trip


# Transport Cost Calculation
transport_costs = {

    "Bus": distance * 2 * 1.35 * travelers,

    "Train": distance * 2 * 0.85 * travelers,

    "Car": distance * 2 * 14 + nights * 500,

}

if transport_preference == "Budget Friendly":

    chosen_transport = min(
        transport_costs,
        key=transport_costs.get
    )

else:

    chosen_transport = transport_preference


transport_cost = round(
    transport_costs[chosen_transport]
)


# Hotel Cost Calculation
hotel_rates = {

    "Budget": 1800,

    "Standard": 3000,

    "Premium": 5500

}

hotel_rate = hotel_rates[hotel_category]

hotel_cost = hotel_rate * rooms * nights


# Food and Local Transport
food_cost = food_per_person * travelers * days

local_cost = trip["local_km"] * nights * 15


# Itinerary Generation
itinerary = build_itinerary(
    destination,
    start_date,
    days,
    interests,
    travelers
)

entry_cost = int(
    itinerary["Estimated Group Cost (₹)"].sum()
)

misc_cost = travelers * days * 150


# Total Budget
total_cost = (
    transport_cost
    + hotel_cost
    + food_cost
    + local_cost
    + entry_cost
    + misc_cost
)

remaining = budget - total_cost


# Main Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "🗓️ Itinerary",
    "🚌 Transport",
    "🏨 Hotels",
    "💰 Budget & Guide"
])


# TAB 1 - ITINERARY
with tab1:

    st.subheader(f"{destination} Travel Schedule")

    c1, c2, c3 = st.columns(3)

    c1.metric("Trip Duration", f"{days} days")

    c2.metric("Travelers", travelers)

    c3.metric("Rooms Required", rooms)

    st.write(f"**Route:** {start_city} → {destination}")

    st.write(
        f"**Suggested hotel area:** {trip['area']}"
    )

    st.write(
        f"**Estimated one-way distance:** {distance} km"
    )

    for day_number in range(days):

        current_date = start_date + timedelta(
            days=day_number
        )

        day_data = itinerary[
            itinerary["Day"] == f"Day {day_number + 1}"
        ]

        with st.expander(
            f"Day {day_number + 1} — "
            f"{current_date.strftime('%d %b %Y')}",
            expanded=(day_number == 0)
        ):

            st.dataframe(
                day_data[["Time", "Place / Activity"]],
                use_container_width=True,
                hide_index=True
            )

    st.download_button(
        "📥 Download Itinerary CSV",
        itinerary.to_csv(index=False).encode("utf-8-sig"),
        file_name="travel_itinerary.csv",
        mime="text/csv"
    )


# TAB 2 - TRANSPORT
with tab2:

    st.subheader("Transport Cost Comparison")

    transport_df = pd.DataFrame([

        {
            "Transport": name,
            "Estimated Round Trip Cost (₹)": round(cost),
            "Cost Per Person (₹)": round(cost / travelers),
            "One-way Distance (km)": distance
        }

        for name, cost in transport_costs.items()

    ])

    st.dataframe(
        transport_df,
        use_container_width=True,
        hide_index=True
    )

    st.success(
        f"Selected option: {chosen_transport} — "
        f"estimated cost {money(transport_cost)}."
    )

    st.caption(
        "Actual ticket fares, journey times and routes must be checked "
        "with transport providers."
    )


# TAB 3 - HOTELS
with tab3:

    st.subheader("Hotel and Room Suggestions")

    hotel_df = pd.DataFrame([

        {
            "Category": category,
            "Sample Room Type": room_type,
            "Rate per Room / Night (₹)": rate,
            "Rooms": rooms,
            "Nights": nights,
            "Estimated Total (₹)": rate * rooms * nights,
            "Area": trip["area"]
        }

        for category, room_type, rate in [
            ("Budget", "Basic Room", 1800),
            ("Standard", "Standard Room", 3000),
            ("Premium", "Premium Room", 5500)
        ]

    ])

    st.write(
        f"Suggested area: **{trip['area']}**"
    )

    st.write(
        f"{travelers} travelers, {room_capacity} people per room: "
        f"**{rooms} room(s) suggested.**"
    )

    st.dataframe(
        hotel_df,
        use_container_width=True,
        hide_index=True
    )

    st.warning(
        "Hotel prices are illustrative sample rates, not real hotel offers. "
        "Check room availability, taxes and capacity before booking."
    )


# TAB 4 - BUDGET AND GUIDE
with tab4:

    st.subheader("Trip Budget Summary")

    costs = pd.DataFrame([

        {"Expense": "Transport", "Cost (₹)": transport_cost},

        {"Expense": "Hotel", "Cost (₹)": hotel_cost},

        {"Expense": "Food", "Cost (₹)": food_cost},

        {"Expense": "Local Transport", "Cost (₹)": local_cost},

        {"Expense": "Activities and Meals", "Cost (₹)": entry_cost},

        {"Expense": "Miscellaneous", "Cost (₹)": misc_cost},

    ])

    a, b, c = st.columns(3)

    a.metric(
        "Estimated Total",
        money(total_cost)
    )

    b.metric(
        "Your Budget",
        money(budget)
    )

    c.metric(
        "Per Person",
        money(total_cost / travelers)
    )

    st.dataframe(
        costs,
        use_container_width=True,
        hide_index=True
    )

    st.bar_chart(
        costs.set_index("Expense")
    )

    if remaining >= 0:

        st.success(
            f"Estimated budget remaining: {money(remaining)}"
        )

    else:

        st.error(
            f"Over budget by {money(abs(remaining))}"
        )

        st.write(
            "Try a budget hotel, compare bus and train fares, "
            "visit nearby attractions together, and reduce extra spending."
        )

    st.divider()

    st.subheader("🧭 Travel Guide Assistant")

    question = st.selectbox(
        "Choose a question",
        [
            "How can I reduce my budget?",
            "Which transport is cheaper?",
            "Where should I stay?",
            "How many rooms do I need?",
            "How should I plan each day?"
        ]
    )

    if st.button("Get Travel Advice"):

        if question == "How can I reduce my budget?":

            st.info(
                "Choose a budget room, compare real transport fares, "
                "group nearby attractions together and set a daily food budget."
            )

        elif question == "Which transport is cheaper?":

            cheapest = min(
                transport_costs,
                key=transport_costs.get
            )

            st.info(
                f"The sample calculation estimates {cheapest} as the cheapest. "
                "Verify real fares before booking."
            )

        elif question == "Where should I stay?":

            st.info(
                f"Compare hotels around {trip['area']}. Check reviews, "
                "room capacity, distance and taxes."
            )

        elif question == "How many rooms do I need?":

            st.info(
                f"For {travelers} travelers, the estimate is {rooms} room(s), "
                f"assuming {room_capacity} people per room."
            )

        else:

            st.info(
                "Plan nearby places on the same day, leave time between visits, "
                "and check opening hours before travelling."
            )


# Footer
st.divider()

st.caption(
    "AI Travel Planner prototype | Sample estimates only | "
    "No bookings or payments are made."
)
