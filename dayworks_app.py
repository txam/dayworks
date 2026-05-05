import streamlit as st
import math

st.set_page_config(page_title="Dayworks Hours Calculator", layout="wide")

st.title("Dayworks Hours Calculator")
st.write("Estimate working hours for Bush Clearing and Load & Haul dayworks.")

work_type = st.sidebar.selectbox(
    "Select type of work",
    ["Bush Clearing", "Load and Haul"]
)

# -----------------------------
# BUSH CLEARING
# -----------------------------
if work_type == "Bush Clearing":
    st.header("Bush Clearing with Bulldozer")

    area_ha = st.slider("Affected area (ha)", 0.1, 100.0, 0.1, 0.1)

    vegetation = st.radio(
        "Vegetation density",
        ["Very dense vegetation", "Not very dense vegetation"]
    )

    productivity = 0.2  # ha/h

    if vegetation == "Very dense vegetation":
        density_factor = 1.1
    else:
        density_factor = 0.9

    base_hours = area_ha / productivity
    adjusted_hours = base_hours * density_factor

    st.subheader("Results")
    st.metric("Daywork hours", f"{adjusted_hours:.1f} h")

# -----------------------------
# LOAD AND HAUL
# -----------------------------
elif work_type == "Load and Haul":
    st.header("Load and Haul with Excavator and Trucks")

    bcm = st.slider("Volume to move (BCM)", 100, 100000, 1000, 100)
    excavator_productivity = st.slider("Excavator productivity (BCM/h)", 50, 3000, 20, 10)
    haul_distance_km = st.slider("Haul distance one way (km)", 0.1, 15.0, 0.1, 0.1)
    truck_capacity = st.slider("Truck capacity (BCM)", 5.0, 60.0, 1.0, 1.0)

    # Fixed assumptions
    dumping_time_min = 2
    truck_speed_kmh = 32
    excavator_waiting_time_min = 1

    # Calculations
    loading_time_min = (truck_capacity / excavator_productivity) * 60
    travel_time_min = ((haul_distance_km * 2) / truck_speed_kmh) * 60

    truck_cycle_time_min = (
        loading_time_min
        + travel_time_min
        + dumping_time_min
        + excavator_waiting_time_min
    )

    required_trucks = truck_cycle_time_min / loading_time_min
    required_trucks_rounded = math.ceil(required_trucks)

    excavator_hours = bcm / excavator_productivity
    total_truck_hours = required_trucks_rounded * excavator_hours

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("Production")
        st.metric("Excavator hours", f"{excavator_hours:.1f} h")
        st.metric("Excavator productivity", f"{excavator_productivity} BCM/h")

    with col2:
        st.subheader("Truck Cycle")
        st.metric("Loading time", f"{loading_time_min:.1f} min")
        st.metric("Travel time round trip", f"{travel_time_min:.1f} min")
        st.metric("Total cycle time", f"{truck_cycle_time_min:.1f} min")

    with col3:
        st.subheader("Fleet Requirement")
        st.metric("Required trucks", f"{required_trucks:.2f}")
        st.metric("Rounded trucks", f"{required_trucks_rounded}")
        st.metric("Total truck hours", f"{total_truck_hours:.1f} h")

    st.info(
        "Assumptions: 2 min dumping time, 32 km/h average round-trip speed, "
        "1 min waiting time at excavator."
    )
